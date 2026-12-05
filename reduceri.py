"""
Pagina de reduceri: cadouripebuget.online/reduceri/

Doua sectiuni:
  1. Coduri de reducere si promotii (din promotii.json, scrise de mana dupa ce magazinul le publica
     in 2Performant / Profitshare). Promotiile expirate dispar singure, dupa data „pana_la”.
  2. Cele mai mari reduceri de azi la cadouri sub 200 de lei (din site/cautare/produse.json).

Ruleaza dupa cautare.py (are nevoie de produse.json) si dupa pagina.py (stilul din site/index.html).
Rulare: python reduceri.py
"""

import html
import json
from datetime import date
from pathlib import Path

from cautare import bucati_din_index

SITE = Path("site")
IESIRE = SITE / "reduceri"
PROMOTII = Path("promotii.json")
PRET_MAX = 200
REDUCERE_MIN, REDUCERE_MAX = 20, 75   # peste 75% de obicei e „pret vechi” umflat
PE_MAGAZIN = 6                         # sa nu fie toata pagina de la un singur magazin
TOTAL = 48
LUNI = ["ian.", "feb.", "mar.", "apr.", "mai", "iun.", "iul.", "aug.", "sept.", "oct.", "nov.", "dec."]


def e(s):
    return html.escape(str(s), quote=True)


def zi(d):
    return f"{d.day} {LUNI[d.month - 1]}"


def lei(n):
    return (f"{n:.2f}".replace(".", ",") if round(n * 100) % 100 else str(round(n))) + " lei"


def promotii_active(azi):
    try:
        lista = json.loads(PROMOTII.read_text(encoding="utf-8"))
    except Exception:
        return []
    active = []
    for p in lista:
        de, pana = date.fromisoformat(p["de_la"]), date.fromisoformat(p["pana_la"])
        if de <= azi <= pana:
            active.append({**p, "pana": pana})
    return sorted(active, key=lambda p: p["pana"])


def card_promotie(p, azi):
    zile = (p["pana"] - azi).days
    termen = "ultima zi azi" if zile == 0 else ("mai e o zi" if zile == 1 else f"până pe {zi(p['pana'])}")
    if p.get("cod"):
        cod = (f'<div class="cod"><span>Cod:</span><b>{e(p["cod"])}</b>'
               f'<button type="button" class="copiaza" data-cod="{e(p["cod"])}">Copiază</button></div>')
        buton = "Mergi la magazin →"
    else:
        cod = '<div class="cod fara">Fără cod: reducerea apare direct pe site</div>'
        buton = "Vezi oferta →"
    return (f'<article class="promo"><p class="promo-sus"><span class="magazin">{e(p["magazin"])}</span>'
            f'<span class="termen{" urgent" if zile <= 3 else ""}">{termen}</span></p>'
            f'<h3>{e(p["titlu"])}</h3><p class="detalii">{e(p["detalii"])}</p>{cod}'
            f'<a class="buton plin" href="{e(p["link"])}" target="_blank" rel="sponsored noopener">{buton}</a></article>')


def top_reduceri():
    try:
        rows = json.loads((SITE / "cautare" / "produse.json").read_text(encoding="utf-8"))
    except Exception:
        return []
    bune = [r for r in sorted(rows, key=lambda r: -r[3])
            if r[2] and r[1] <= PRET_MAX and REDUCERE_MIN <= r[3] <= REDUCERE_MAX and r[5]]
    # intai cel mult PE_MAGAZIN de la fiecare magazin, apoi completam pana la TOTAL
    alese, pe_magazin = [], {}
    for r in bune:
        if pe_magazin.get(r[4], 0) < PE_MAGAZIN:
            pe_magazin[r[4]] = pe_magazin.get(r[4], 0) + 1
            alese.append(r)
    for r in bune:
        if len(alese) >= TOTAL:
            break
        if r not in alese:
            alese.append(r)
    return sorted(alese[:TOTAL], key=lambda r: -r[3])


def card_produs(r):
    return (f'<a class="card" href="{e(r[6])}" target="_blank" rel="sponsored noopener">'
            f'<span class="poza"><img src="{e(r[5])}" alt="{e(r[0])}" loading="lazy"><span class="insigna">−{r[3]}%</span></span>'
            f'<span class="info"><span class="magazin">{e(r[4])}</span><span class="nume">{e(r[0])}</span>'
            f'<span class="rand"><span class="pret">{lei(r[1])}</span><span class="vechi">{lei(r[2])}</span>'
            f'<span class="vezi">Vezi →</span></span></span></a>')


PAGINA = """<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reduceri la cadouri și coduri de reducere ({luna}) – Cadouri pe Buget</title>
<meta name="description" content="Coduri de reducere verificate și cele mai mari reduceri de azi la cadouri sub 200 de lei, din magazine românești. Actualizat zilnic.">
<meta name="theme-color" content="#f7f1e8">
<link rel="canonical" href="https://cadouripebuget.online/reduceri/">
<meta property="og:type" content="website">
<meta property="og:locale" content="ro_RO">
<meta property="og:url" content="https://cadouripebuget.online/reduceri/">
<meta property="og:title" content="Coduri de reducere la cadouri ({luna})">
<meta property="og:description" content="Coduri active și cele mai mari reduceri de azi la cadouri sub 200 de lei. Codurile expirate dispar singure.">
<meta property="og:image" content="https://cadouripebuget.online/imagini/postare-1.jpg">
<link rel="preload" href="../fonturi/playfair.woff2" as="font" type="font/woff2" crossorigin>
{stil}
<style>
  .reduceri-sus {{ padding-top:56px; padding-bottom:40px; }}
  .reduceri-sus p.intro {{ margin:12px 0 0; color:var(--text2); font-size:17px; max-width:720px; }}
  .promotii {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:22px; margin:30px 0 64px; }}
  .promo {{ display:flex; flex-direction:column; gap:10px; padding:24px; border-radius:18px;
           background:var(--hartie); border:1px solid var(--linie2); }}
  .promo h3 {{ margin:0; font-size:21px; line-height:1.25; }}
  .promo .detalii {{ margin:0; color:var(--text2); font-size:15px; flex:1; }}
  .promo-sus {{ display:flex; justify-content:space-between; align-items:center; margin:0; font-size:13px; }}
  .promo-sus .magazin {{ font-weight:600; letter-spacing:.4px; text-transform:uppercase; }}
  .termen {{ color:var(--text2); }}
  .termen.urgent {{ color:var(--visiniu); font-weight:600; }}
  .cod {{ display:flex; align-items:center; gap:10px; padding:10px 12px; border:1px dashed var(--visiniu);
         border-radius:12px; font-size:14px; }}
  .cod b {{ font-size:18px; letter-spacing:1.5px; flex:1; }}
  .cod.fara {{ border-style:solid; border-color:var(--linie2); color:var(--text2); }}
  .copiaza {{ cursor:pointer; font:inherit; font-size:13px; padding:6px 12px; border-radius:999px;
             border:1px solid var(--visiniu); background:transparent; color:var(--visiniu); }}
  .promo .buton {{ align-self:flex-start; }}
  .gol {{ padding:24px; border-radius:18px; border:1px solid var(--linie2); color:var(--text2); margin:30px 0 64px; }}
  .telegram {{ display:flex; flex-wrap:wrap; align-items:center; gap:14px; margin:22px 0 0; }}
  .telegram span {{ font-size:14px; color:var(--text2); }}
  .nota {{ font-size:13px; color:var(--text2); margin:26px 0 70px; max-width:760px; }}
</style>
</head>
<body>
{antet}

<section class="zona reduceri-sus">
  <p class="supra">Actualizat {azi}</p>
  <h1>Reduceri la <i>cadouri</i></h1>
  <p class="intro">Coduri de reducere de la magazinele cu care lucrăm și cele mai mari reduceri de azi la cadouri sub 200 de lei. Le verificăm zilnic; cele expirate dispar singure.</p>
  <p class="telegram"><a class="buton plin" href="https://t.me/reduceri_cadouri" target="_blank" rel="noopener">Primește reducerile pe Telegram →</a>
    <span>Postăm de 3 ori pe zi cele mai mari scăderi de preț. Gratuit.</span></p>
</section>

<section class="zona">
  <h2>Coduri de reducere și promoții</h2>
  {promotii}
</section>

<section class="zona">
  <h2>Cele mai mari reduceri de azi, sub 200 de lei</h2>
  <div class="grila" style="margin-top:26px">{produse}</div>
  <p class="nota">Prețurile și reducerile sunt cele afișate de magazine azi și se pot schimba. Unele linkuri sunt de afiliere: dacă cumperi prin ele, primim un mic comision, fără niciun cost în plus pentru tine. Codurile se aplică în coșul magazinului, conform condițiilor fiecărei promoții.</p>
  <p style="margin:-40px 0 24px"><a class="buton" href="../cautare/">Caută alt cadou →</a></p>
  <p class="nota" style="margin-top:0">Ghidurile noastre de Crăciun: {ghiduri}</p>
</section>

{subsol}
<script>
document.addEventListener("click", function (ev) {{
  var b = ev.target.closest(".copiaza"); if (!b) return;
  var gata = function () {{ b.textContent = "Copiat ✓"; setTimeout(function () {{ b.textContent = "Copiază"; }}, 2000); }};
  if (navigator.clipboard) navigator.clipboard.writeText(b.dataset.cod).then(gata, gata); else gata();
}});
</script>
<script src="../cookie.js" defer></script>
</body>
</html>
"""


def main():
    azi = date.today()
    promotii = promotii_active(azi)
    produse = top_reduceri()
    bloc_promotii = (f'<div class="promotii">{"".join(card_promotie(p, azi) for p in promotii)}</div>' if promotii
                     else '<p class="gol">Acum nu avem coduri active. Revino curând: le adăugăm imediat ce magazinele le lansează.</p>')
    try:
        from ghiduri_continut import GHIDURI
    except Exception:
        GHIDURI = []
    ghiduri = " · ".join(f'<a href="../ghiduri/{e(g["slug"])}.html">{e(g["titlu_scurt"])}</a>'
                         for g in GHIDURI if "mos-nicolae" not in g["slug"])
    stil, antet, subsol = bucati_din_index()
    IESIRE.mkdir(parents=True, exist_ok=True)
    luni_lungi = ["ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august",
                  "septembrie", "octombrie", "noiembrie", "decembrie"]
    (IESIRE / "index.html").write_text(PAGINA.format(
        stil=stil, antet=antet, subsol=subsol, promotii=bloc_promotii, ghiduri=ghiduri,
        produse="".join(card_produs(r) for r in produse),
        azi=f"{azi.day} {luni_lungi[azi.month - 1]} {azi.year}",
        luna=f"{luni_lungi[azi.month - 1]} {azi.year}"), encoding="utf-8")
    print(f"Reduceri: {len(promotii)} promotii active, {len(produse)} produse -> {IESIRE}/")


if __name__ == "__main__":
    main()
