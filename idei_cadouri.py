"""
Cadouri Bot - descarca feed-ul Profitshare, alege produsele bune de cadou
si scrie un fisier cu idei de postari pentru pagina de Instagram.

Ruleaza zilnic prin GitHub Actions. Link-urile feed-urilor vin din secretele FEED_URL si FEED_URL_2.
Poti pune mai multe feed-uri separate prin virgula sau linie noua.
"""

import csv
import io
import os
import random
import re
import sys
import unicodedata
import urllib.request
from datetime import date
from pathlib import Path

# ---------------- SETARI (le poti modifica) ----------------
PRET_MIN = 30          # lei
PRET_MAX = 200         # lei (bio-ul promite: sub 50 / sub 100 / sub 200)
NR_IDEI = 10           # cate produse pe zi
DISCOUNT_MIN = 0       # % minim de reducere (0 = accepta si fara reducere)
FOLDER_IESIRE = Path("idei")
FISIER_ISTORIC = Path("istoric.txt")  # ca sa nu repete produse
ZILE_FARA_REPETARE = 30
MAX_PE_MAGAZIN = 2     # cate produse de la acelasi magazin, pe zi
ZILE_TIP = 10          # un „tip” de produs (ceas, lampa, cana...) nu revine mai des de atat
# ------------------------------------------------------------


def norm(text: str) -> str:
    """lowercase, fara diacritice, fara spatii in plus"""
    text = unicodedata.normalize("NFKD", str(text or ""))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text).strip().lower()


# Numele coloanelor posibile (Profitshare foloseste nume in romana, uneori in engleza)
COLOANE = {
    # Profitshare (romana) primele, apoi 2Performant (engleza)
    "magazin": ["nume advertiser", "advertiser name", "advertiser",
                "merchant program", "campaign_name", "campaign name", "program"],
    "categorie": ["categorie", "category"],
    "nume": ["nume produs", "product name", "product title", "title", "name"],
    "descriere": ["descriere produs", "product description", "description"],
    "link": ["link afiliere produs", "affiliate link", "product affiliate link",
             "marketer link", "aff_code", "affiliate_link", "aff link"],
    "imagine": ["imagine produs", "product picture", "product image", "image urls", "image_urls", "image"],
    "pret": ["pret cu tva", "price with vat", "price vat", "sale price", "price"],
    "pret_redus": ["pret cu discount, cu tva", "price with discount, with vat",
                   "price discounted with vat", "discounted price with vat",
                   "old price", "old_price"],
    "cod": ["cod produs", "product code", "product id", "product_id", "sku"],
    "stoc": ["disponibilitate", "availability"],
}


def gaseste_coloane(header):
    h = {norm(c): c for c in header}
    rezultat = {}
    for cheie, variante in COLOANE.items():
        for v in variante:
            if v in h:
                rezultat[cheie] = h[v]
                break
    return rezultat


def numar(val):
    if val is None:
        return None
    s = str(val).strip().replace(" ", "")
    if not s:
        return None
    # "1.234,56" -> 1234.56 ; "1234.56" ramane
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    s = re.sub(r"[^0-9.]", "", s)
    try:
        return float(s)
    except ValueError:
        return None


def repara_link(url):
    url = (url or "").strip()
    return "https:" + url if url.startswith("//") else url


def prima_imagine(val):
    # 2Performant poate pune mai multe poze intr-o celula
    parti = re.split(r"[,|\s]+", (val or "").strip())
    return repara_link(next((p for p in parti if p.startswith(("http", "//"))), ""))


def descarca(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 cadouri-bot"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    for enc in ("utf-8-sig", "utf-8", "cp1250", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def citeste_csv(text):
    mostra = text[:5000]
    try:
        dialect = csv.Sniffer().sniff(mostra, delimiters=",;|\t")
    except csv.Error:
        dialect = csv.excel
    return list(csv.DictReader(io.StringIO(text), dialect=dialect))


# Magazine pe care NU le promovam deloc (site-ul are pagina de coduri de reducere, iar ei nu accepta asta):
# eMAG (cerinta Profitshare, dec. 2026) si Evrik (interzice site-urile de cupoane)
MAGAZINE_EXCLUSE = ("emag.ro", "evrik.ro")

# Profitshare a respins site-ul (4 si 8 dec. 2026) pana la confirmarea in scris despre eMAG; pana la
# reaprobare, clickurile Profitshare de pe site nu aduc comision, asa ca folosim doar produsele
# 2Performant. Cand Profitshare aproba cadouripebuget.online, pune False.
PROFITSHARE_PAUZA = False  # site-urile aprobate de Profitshare pe 11 dec. 2026


def incarca_produse(urls):
    produse = []
    for nr, url in enumerate(urls, 1):
        try:
            text = descarca(url)
        except Exception as e:  # un feed picat nu opreste restul
            print(f"EROARE la feedul nr. {nr}: {type(e).__name__}")
            continue
        randuri = citeste_csv(text)
        if not randuri:
            print(f"Feed gol: feedul nr. {nr}")
            continue
        col = gaseste_coloane(randuri[0].keys())
        print("Header feed:", list(randuri[0].keys()))
        print("Coloane gasite:", col)
        lipsa = [k for k in ("nume", "link", "pret") if k not in col]
        if lipsa:
            print("ATENTIE: lipsesc coloanele", lipsa, "| header:", list(randuri[0].keys()))
            continue
        for r in randuri:
            # o coloana e pretul, cealalta pretul redus (Profitshare) sau vechi (2Performant):
            # pretul final = cel mai mic, pretul vechi = cel mai mare
            preturi = [x for x in (numar(r.get(col["pret"])),
                                   numar(r.get(col["pret_redus"])) if "pret_redus" in col else None)
                       if x]
            if not preturi:
                continue
            pret, pret_final = max(preturi), min(preturi)
            discount = round((1 - pret_final / pret) * 100) if pret_final < pret else 0
            # date gresite in feed (ex. bicicleta la 26 lei, pret ~0): reducere >90% nu e reala
            if discount > 90 or pret_final < 5:
                continue
            produse.append({
                "magazin": r.get(col.get("magazin", ""), "") if "magazin" in col else "",
                "categorie": r.get(col.get("categorie", ""), "") if "categorie" in col else "",
                "nume": (r.get(col["nume"]) or "").replace(" - Default Title", "").strip(),
                "descriere": r.get(col.get("descriere", ""), "") if "descriere" in col else "",
                "link": repara_link(r.get(col["link"])),
                "imagine": prima_imagine(r.get(col["imagine"])) if "imagine" in col else "",
                "pret_vechi": pret,
                "pret": pret_final,
                "discount": discount,
                "cod": r.get(col.get("cod", ""), "") if "cod" in col else "",
            })
    if PROFITSHARE_PAUZA:
        produse = [p for p in produse if "profitshare" not in p["link"].lower()]
    return [p for p in produse
            if not any(m in p["magazin"].lower() or m in p["link"].lower() for m in MAGAZINE_EXCLUSE)]


# Cuvinte care arata ca produsul e potrivit / nepotrivit pentru cadou
BUN_DE_CADOU = ["cadou", "gift", "set", "kit", "lampa", "lampă", "puzzle", "joc", "cana", "cană",
                "personalizat", "decor", "lumina", "led", "gadget", "breloc", "ceas", "parfum",
                "cutie", "box", "proiector", "difuzor", "aroma", "plus", "plush", "lego", "mini"]
EXCLUDE = ["piesa schimb", "piesă", "cablu", "adaptor", "filtru", "garantie", "garanție",
           "rezerva", "rezervă", "baterie de schimb", "surub", "șurub",
           # Startdecor are si mobila/covoare: nu sunt cadouri
           "covor", "resigilat", "mobilier", "dulap", "canapea", "scaun", "fotoliu", "saltea",
           "perdea", "draperie", "tapet", "comoda", "noptiera", "corp de iluminat", "plafoniera",
           "exterior", "friteuz", "aspirator", "periuta de dinti", "tocator"]


# magazinele care chiar vand (clasamentul 2Performant pe sezon, 19 dec. 2026: Noriel #2 cu ~8.000 vanzari,
# Carturesti #5, Ozone #7; Profitshare: Mindblower aduce cele mai multe clickuri) urca in lista zilei
MAGAZINE_CARE_VAND = {"noriel": 20, "carturesti": 15, "ozone": 12, "mindblower": 10}


def scor(p):
    n = norm(p["nume"] + " " + p["categorie"])
    s = p["discount"] * 1.5
    mag = norm(p.get("magazin", ""))
    s += max([v for k, v in MAGAZINE_CARE_VAND.items() if k in mag] or [0])
    s += sum(8 for w in BUN_DE_CADOU if norm(w) in n)
    s -= sum(50 for w in EXCLUDE if norm(w) in n)
    if p["imagine"]:
        s += 5
    s += random.random() * 10  # putina varietate de la o zi la alta
    return s


def incarca_istoric():
    if not FISIER_ISTORIC.exists():
        return {}
    ist = {}
    for linie in FISIER_ISTORIC.read_text(encoding="utf-8").splitlines():
        if "|" in linie:
            d, k = linie.split("|", 1)
            ist[k] = d
    return ist


def salveaza_istoric(ist):
    azi = date.today()
    pastrate = {k: d for k, d in ist.items()
                if (azi - date.fromisoformat(d)).days <= ZILE_FARA_REPETARE}
    FISIER_ISTORIC.write_text("\n".join(f"{d}|{k}" for k, d in sorted(pastrate.items())) + "\n",
                              encoding="utf-8")


CUVINTE_GOALE = {"set", "pachet", "cadou", "mini", "kit", "joc", "pentru", "din", "cu", "si",
                 "de", "la", "nou", "noua", "original", "personalizat", "personalizata"}


def tip_produs(p):
    """primul cuvant cu sens din nume (ceas, lampa, cana...) - ca sa nu apara 3 ceasuri pe zi"""
    for w in norm(p["nume"]).split():
        if len(w) > 2 and w.isalpha() and w not in CUVINTE_GOALE:
            return w
    return norm(p["nume"])[:12]


def caption(p):
    pret = f"{p['pret']:.0f} lei"
    if p["discount"] >= 10:
        oferta = f"Acum la {pret} (redus cu {p['discount']}% de la {p['pret_vechi']:.0f} lei)."
    else:
        oferta = f"Costă {pret}."
    deschideri = [
        "Nu știi ce să-i iei? 🎁",
        "Idee de cadou care chiar se folosește 👇",
        "Cadou sub radar, efect garantat ✨",
        "Pentru cine are deja tot 😄",
    ]
    return (f"{random.choice(deschideri)}\n\n{p['nume']}\n{oferta}\n\n"
            f"Link în bio 🔗\n\n#ideicadouri #cadouri #cadou #cadouperfect #romania")


def main():
    # FEED_URL (feed-urile initiale) + FEED_URL_2 (feed-uri adaugate ulterior, ex. Perfectbijoux)
    surse = os.environ.get("FEED_URL", "") + "," + os.environ.get("FEED_URL_2", "")
    urls = [u.strip() for u in re.split(r"[,\n]", surse) if u.strip()]
    if not urls:
        sys.exit("Lipseste secretul FEED_URL.")

    produse = incarca_produse(urls)
    print(f"Total produse in feed: {len(produse)}")

    istoric = incarca_istoric()
    candidati = [
        p for p in produse
        # rand stricat in feed (ghilimele gresite) -> link-ul nu incepe cu http, il sarim
        if p["link"].startswith("http") and " " not in p["link"]
        and p["pret"] and PRET_MIN <= p["pret"] <= PRET_MAX
        and p["discount"] >= DISCOUNT_MIN
        and (p["cod"] or p["nume"]) not in istoric
        and not any(norm(w) in norm(p["nume"] + " " + p["categorie"]) for w in EXCLUDE)
    ]
    print(f"Candidati dupa filtre: {len(candidati)}")
    candidati.sort(key=scor, reverse=True)
    # persoana zilei (persoane.py): primele idei sunt pentru ea, ca Reel-ul sa aiba din ce alege
    import persoane
    pers = persoane.persoana_zilei()
    # (13 dec.: cu doar 5 in fata, regulile de varietate lasau 2 -> Reel-ul cadea pe „lista”;
    #  acum se aleg pana la 4 din toate potrivirile, cu aceleasi reguli)
    ai_persoanei = [p for p in candidati if persoane.potriveste(p, pers)]
    print(f"Persoana zilei: {pers['cheie']} ({len(ai_persoanei)} produse potrivite)")

    # variatie: maxim MAX_PE_MAGAZIN produse de la acelasi magazin, un singur produs din acelasi
    # „tip” pe zi, iar un tip folosit recent (ZILE_TIP) e lasat deoparte; daca nu ajung produse,
    # a doua trecere ignora tipurile recente
    zi = date.today()
    tip_recent = {k[4:] for k, d in istoric.items()
                  if k.startswith("tip:") and (zi - date.fromisoformat(d)).days <= ZILE_TIP}
    alese, pe_magazin, tipuri = [], {}, set()

    def alege(lista, pana_la):
        for ignora_recente in (False, True):
            for p in lista:
                if len(alese) >= pana_la:
                    return
                t = tip_produs(p)
                if p in alese or pe_magazin.get(p["magazin"], 0) >= MAX_PE_MAGAZIN or t in tipuri:
                    continue
                if t in tip_recent and not ignora_recente:
                    continue
                alese.append(p)
                tipuri.add(t)
                pe_magazin[p["magazin"]] = pe_magazin.get(p["magazin"], 0) + 1

    alege(ai_persoanei, 4)   # primele 4 idei sunt pentru persoana zilei (Reel-ul ia 3 dintre ele)
    print(f"Pentru {pers['cheie']}: {len(alese)} idei")
    alege(candidati, NR_IDEI)

    if not alese:
        print("Niciun produs nou azi - pastrez fisierul existent.")
        return

    azi = date.today().isoformat()
    FOLDER_IESIRE.mkdir(exist_ok=True)
    linii = [f"# Idei de cadouri - {azi}\n",
             f"{len(alese)} produse alese din {len(produse)} (pret {PRET_MIN}-{PRET_MAX} lei).\n"]
    for i, p in enumerate(alese, 1):
        reducere = f" · **-{p['discount']}%**" if p["discount"] else ""
        linii += [
            f"\n---\n\n## {i}. {p['nume']}\n",
            f"**{p['pret']:.0f} lei**{reducere} · {p['magazin']} · {p['categorie']}\n",
            f"\n![poza]({p['imagine']})\n" if p["imagine"] else "",
            f"\n🔗 Link afiliat: {p['link']}\n",
            f"\n**Caption propus:**\n\n```\n{caption(p)}\n```\n",
        ]
        istoric[p["cod"] or p["nume"]] = azi
        istoric["tip:" + tip_produs(p)] = azi

    (FOLDER_IESIRE / f"{azi}.md").write_text("".join(linii), encoding="utf-8")
    (FOLDER_IESIRE / "AZI.md").write_text("".join(linii), encoding="utf-8")
    salveaza_istoric(istoric)
    print(f"Scris: idei/{azi}.md")


if __name__ == "__main__":
    main()
