"""
Canalul de Telegram cu reduceri la cadouri.

De cateva ori pe zi (GitHub Actions, .github/workflows/telegram.yml):
  1. descarca feed-urile (Profitshare + 2Performant), la fel ca idei_cadouri.py
  2. compara pretul de acum cu pretul de la verificarea anterioara (idei/telegram_preturi.json)
  3. posteaza pe canal cel mult MAX_POSTARI oferte: intai produsele la care pretul chiar a scazut,
     apoi cele cu reducere mare in feed
  4. nu reposteaza acelasi produs timp de ZILE_FARA_REPETARE zile (idei/telegram_postat.json)

Secrete necesare (Settings -> Secrets and variables -> Actions):
  TELEGRAM_TOKEN  - tokenul botului, de la @BotFather
  TELEGRAM_CHAT   - numele canalului, ex. @reduceri_cadouri (botul trebuie sa fie admin pe canal)
  FEED_URL, FEED_URL_2 - aceleasi ca la restul botului

Fara TELEGRAM_TOKEN ruleaza „de proba”: afiseaza postarile si nu salveaza nimic.
Rulare: FEED_URL=... python telegram_reduceri.py
"""

import hashlib
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

from idei_cadouri import BUN_DE_CADOU, EXCLUDE, incarca_produse, norm

# ---------------- SETARI (le poti modifica) ----------------
PRET_MIN, PRET_MAX = 30, 400   # lei
MAX_POSTARI = 3                # pe rulare (workflow-ul ruleaza de 3 ori pe zi -> max 9/zi)
SCADERE_MIN = 15               # % - scadere reala fata de verificarea anterioara
REDUCERE_FEED_MIN = 30         # % - reducere afisata de magazin, daca nu avem scaderi reale
REDUCERE_MAX = 75              # peste 75% de obicei e „pret vechi” umflat
ZILE_FARA_REPETARE = 14
CANAL = "🎁 Reduceri la cadouri"   # semnatura de la finalul postarii
# ------------------------------------------------------------

PRETURI = Path("idei/telegram_preturi.json")
POSTAT = Path("idei/telegram_postat.json")
LINKURI = Path("idei/linkuri.json")
LINK_STRICAT = ("stricat", "stoc", "inactiv")


def citeste_json(cale, implicit):
    try:
        return json.loads(cale.read_text(encoding="utf-8"))
    except Exception:
        return implicit


def cheie(p):
    """Cheie scurta si stabila (linkul de afiliere se poate schimba, numele + magazinul nu)."""
    return hashlib.md5(f"{norm(p['nume'])}|{norm(p['magazin'])}".encode()).hexdigest()[:12]


def lei(n):
    return f"{n:.2f}".replace(".", ",").replace(",00", "") + " lei"


def produse_bune(urls):
    stari = citeste_json(LINKURI, {}).get("rezultate", {})
    vazute, lista = set(), []
    for p in incarca_produse(urls):
        n = norm(p["nume"] + " " + p["categorie"])
        if (not p["link"].startswith("http") or not p["nume"] or not p["pret"]
                or not PRET_MIN <= p["pret"] <= PRET_MAX
                or any(norm(w) in n for w in EXCLUDE)
                or stari.get(p["link"], {}).get("stare") in LINK_STRICAT):
            continue
        k = cheie(p)
        if k in vazute:
            continue
        vazute.add(k)
        p["cheie"] = k
        p["cadou"] = sum(1 for w in BUN_DE_CADOU if norm(w) in n)
        lista.append(p)
    return lista


def alege(produse, preturi, postat, azi):
    recente = {k for k, d in postat.items() if (azi - date.fromisoformat(d)).days < ZILE_FARA_REPETARE}
    scaderi, reduceri = [], []
    for p in produse:
        if p["cheie"] in recente or not p["imagine"]:
            continue
        inainte = preturi.get(p["cheie"])
        if inainte and p["pret"] <= inainte * (1 - SCADERE_MIN / 100):
            p["scadere"] = round((1 - p["pret"] / inainte) * 100)
            p["pret_inainte"] = inainte
            if p["scadere"] <= REDUCERE_MAX:
                scaderi.append(p)
        elif REDUCERE_FEED_MIN <= p["discount"] <= REDUCERE_MAX:
            reduceri.append(p)
    scaderi.sort(key=lambda p: -(p["scadere"] + 5 * p["cadou"]))
    reduceri.sort(key=lambda p: -(p["discount"] + 5 * p["cadou"]))

    # cel mult un produs de la acelasi magazin pe rulare
    alese, magazine = [], set()
    for p in scaderi + reduceri:
        if len(alese) >= MAX_POSTARI:
            break
        if p["magazin"] in magazine:
            continue
        magazine.add(p["magazin"])
        alese.append(p)
    return alese


def text_postare(p):
    e = html.escape
    if "scadere" in p:
        procent, vechi = p["scadere"], p["pret_inainte"]
        nota = "📉 Prețul tocmai a scăzut"
    else:
        procent, vechi = p["discount"], p["pret_vechi"]
        nota = "🏷 Reducere la magazin"
    nume = p["nume"] if len(p["nume"]) <= 160 else p["nume"][:157] + "…"
    return (f"🔥 <b>−{procent}%</b> · {e(p['magazin'])}\n\n"
            f"<b>{e(nume)}</b>\n\n"
            f"<s>{lei(vechi)}</s> → <b>{lei(p['pret'])}</b>\n"
            f"{nota}\n\n"
            f"<i>Prețul se poate schimba oricând. Link de afiliere: dacă cumperi, primim un mic comision, "
            f"fără cost în plus pentru tine.</i>\n{CANAL}")


def telegram(metoda, date_trimise, token):
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/{metoda}",
                                 data=urllib.parse.urlencode(date_trimise).encode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as err:
        return json.loads(err.read() or b"{}") or {"ok": False, "description": str(err)}


def posteaza(p, token, chat):
    buton = json.dumps({"inline_keyboard": [[{"text": "Vezi oferta 🛒", "url": p["link"]}]]})
    text = text_postare(p)
    r = telegram("sendPhoto", {"chat_id": chat, "photo": p["imagine"], "caption": text,
                               "parse_mode": "HTML", "reply_markup": buton}, token)
    if not r.get("ok"):  # poza magazinului nu merge -> postam doar textul
        print("Poza nu a mers:", r.get("description"))
        r = telegram("sendMessage", {"chat_id": chat, "text": text, "parse_mode": "HTML",
                                     "reply_markup": buton, "disable_web_page_preview": "true"}, token)
    if not r.get("ok"):
        print("EROARE Telegram:", r.get("description"))
    return r.get("ok", False)


def main():
    surse = os.environ.get("FEED_URL", "") + "," + os.environ.get("FEED_URL_2", "")
    urls = [u.strip() for u in re.split(r"[,\n]", surse) if u.strip()]
    if not urls:
        sys.exit("Lipseste secretul FEED_URL.")
    token, chat = os.environ.get("TELEGRAM_TOKEN", ""), os.environ.get("TELEGRAM_CHAT", "")
    proba = not token
    if token and not chat:
        sys.exit("Lipseste secretul TELEGRAM_CHAT (ex. @reduceri_cadouri).")

    azi = date.today()
    preturi = citeste_json(PRETURI, {})
    postat = citeste_json(POSTAT, {})
    produse = produse_bune(urls)
    print(f"{len(produse)} produse bune, {len(preturi)} preturi salvate de data trecuta")
    if not preturi:
        print("Prima rulare: salvez preturile. Scaderile reale apar de la rularea urmatoare.")

    alese = alege(produse, preturi, postat, azi)
    reusite = 0
    for p in alese:
        if proba:
            print("\n----- PROBA (nu se posteaza) -----\n" + text_postare(p) + f"\n[poza] {p['imagine']}\n[link] {p['link']}")
        elif posteaza(p, token, chat):
            postat[p["cheie"]] = azi.isoformat()
            reusite += 1
            print("Postat:", p["nume"][:70])

    if proba:
        print(f"\nProba gata: {len(alese)} postari alese. Nu am salvat nimic.")
        return
    if alese and not reusite:
        sys.exit("Nicio postare nu a mers. Verifica TELEGRAM_TOKEN si ca botul e admin pe canal.")
    # preturile de acum devin reperul pentru rularea urmatoare (doar produsele din feed-ul de azi)
    PRETURI.write_text(json.dumps({p["cheie"]: round(p["pret"], 2) for p in produse},
                                  separators=(",", ":")), encoding="utf-8")
    POSTAT.write_text(json.dumps({k: d for k, d in postat.items()
                                  if (azi - date.fromisoformat(d)).days < 60}, indent=0), encoding="utf-8")
    print(f"Gata: {reusite} postari pe {chat}.")


if __name__ == "__main__":
    main()
