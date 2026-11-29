"""
Cautarea de pe site: cadouripebuget.online/cautare/

Ia toate produsele din feed-uri (Profitshare + 2Performant), pastreaza ce se potriveste ca preț pentru
cadouri si scrie:
  site/cautare/produse.json  - lista compacta (o descarca browserul vizitatorului cand cauta)
  site/cautare/index.html    - pagina cu bara de cautare (acelasi stil ca prima pagina)

Cautarea se face in browser, fara server: „patura” gaseste si „pătură”, filtre pe bugete.
Ruleaza dupa pagina.py (ia antetul, stilul si subsolul din site/index.html).
Rulare: FEED_URL=... python cautare.py
"""

import json
import os
import re
import sys
from pathlib import Path

from idei_cadouri import EXCLUDE, incarca_produse, norm

SITE = Path("site")
IESIRE = SITE / "cautare"
PRET_MIN, PRET_MAX = 20, 1000
STARE = Path("idei/linkuri.json")


def stare_linkuri():
    try:
        return json.loads(STARE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def produse_pentru_cautare():
    surse = os.environ.get("FEED_URL", "") + "," + os.environ.get("FEED_URL_2", "")
    urls = [u.strip() for u in re.split(r"[,\n]", surse) if u.strip()]
    if not urls:
        sys.exit("Lipseste secretul FEED_URL - nu fac cautarea.")
    stare = stare_linkuri()
    vazute, lista = set(), []
    for p in incarca_produse(urls):
        n = norm(p["nume"] + " " + p["categorie"])
        if (not p["link"].startswith("http") or " " in p["link"] or not p["nume"]
                or not p["pret"] or not PRET_MIN <= p["pret"] <= PRET_MAX
                or any(norm(w) in n for w in EXCLUDE)
                or stare.get(p["link"], {}).get("stare") in ("stricat", "stoc", "inactiv")):
            continue
        cheie = (norm(p["nume"]), norm(p["magazin"]))
        if cheie in vazute:
            continue
        vazute.add(cheie)
        pret = round(p["pret"], 2)
        vechi = round(p["pret_vechi"]) if p["discount"] >= 5 else 0
        # [nume, pret, pret vechi, reducere %, magazin, poza, link, categorie]
        lista.append([p["nume"].strip(), pret, vechi, p["discount"] if vechi else 0,
                      p["magazin"].strip(), p["imagine"], p["link"], p["categorie"].strip()[:60]])
    lista.sort(key=lambda r: -r[3])
    return lista


def bucati_din_index():
    """Stilul, antetul si subsolul primei pagini, cu linkurile refacute pentru /cautare/."""
    html = (SITE / "index.html").read_text(encoding="utf-8")
    stil = re.search(r"<style>.*?</style>", html, re.S).group(0)
    antet = re.search(r"<header>.*?</header>", html, re.S).group(0)
    subsol = re.search(r"<footer.*?</footer>", html, re.S).group(0)

    def relativ(s):
        s = s.replace('url("fonturi/', 'url("../fonturi/')
        s = re.sub(r'href="#', 'href="../#', s)
        s = re.sub(r'href="(?!https?:|mailto:|\.\./|#)', 'href="../', s)
        return s

    antet = relativ(antet).replace('href="../#" ', 'href="../" ').replace('class="logo" href="../#"', 'class="logo" href="../"')
    return relativ(stil), antet, relativ(subsol)


PAGINA = """<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Caută un cadou – Cadouri pe Buget</title>
<meta name="description" content="Caută printre peste {numar} de cadouri din magazine românești, cu prețurile de azi. Scrie ce cauți: pătură, cană, lego, parfum...">
<meta name="theme-color" content="#f7f1e8">
<link rel="canonical" href="https://cadouripebuget.online/cautare/">
<link rel="preload" href="../fonturi/playfair.woff2" as="font" type="font/woff2" crossorigin>
{stil}
<style>
  .cautare {{ padding-top:56px; padding-bottom:30px; }}
  .cautare h1 {{ margin-bottom:12px; }}
  .cautare p.intro {{ margin:0 0 26px; color:var(--text2); font-size:17px; }}
  .bara {{ display:flex; gap:10px; max-width:720px; }}
  .bara input {{ flex:1; min-width:0; font:inherit; font-size:18px; padding:16px 22px; border-radius:999px;
                border:1px solid var(--linie2); background:var(--hartie); color:var(--text); }}
  .bara input:focus {{ outline:2px solid var(--visiniu); outline-offset:2px; }}
  .bara button {{ cursor:pointer; border:0; }}
  .filtre {{ display:flex; flex-wrap:wrap; gap:10px; margin:20px 0 0; }}
  .filtre button {{ cursor:pointer; font:inherit; font-size:14px; padding:9px 18px; border-radius:999px;
                   border:1px solid var(--linie2); background:var(--hartie); color:var(--text); }}
  .filtre button.activ {{ background:var(--visiniu); color:var(--crem); border-color:var(--visiniu); }}
  .sugestii {{ margin-top:18px; font-size:14px; color:var(--text2); }}
  .sugestii a {{ margin-right:12px; text-decoration:underline; text-underline-offset:3px; }}
  .stare {{ margin:30px 0 22px; color:var(--text2); }}
  .rezultate {{ padding-bottom:70px; }}
  .mai-mult {{ display:block; margin:34px auto 0; }}
</style>
</head>
<body>
{antet}

<section class="zona cautare">
  <p class="supra">{numar} de cadouri · prețurile de azi</p>
  <h1>Caută un <i>cadou</i></h1>
  <p class="intro">Scrie ce ai în minte și îți arătăm tot ce avem, de la cele mai mari reduceri în jos.</p>
  <form class="bara" role="search" onsubmit="event.preventDefault(); cauta(true);">
    <input id="q" type="search" name="q" placeholder="ex: pătură, cană, lego, parfum…" autocomplete="off" aria-label="Caută un cadou">
    <button class="buton plin" type="submit">Caută</button>
  </form>
  <div class="filtre" id="filtre">
    <button type="button" data-max="0" class="activ">Orice buget</button>
    <button type="button" data-max="50">Sub 50 lei</button>
    <button type="button" data-max="100">Sub 100 lei</button>
    <button type="button" data-max="200">Sub 200 lei</button>
    <button type="button" data-max="400">Sub 400 lei</button>
  </div>
  <p class="sugestii">Populare:
    <a href="?q=patura">pătură</a><a href="?q=cana">cană</a><a href="?q=lego">lego</a><a href="?q=parfum">parfum</a><a href="?q=lampa">lampă</a><a href="?q=bijuterii">bijuterii</a><a href="?q=joc">joc</a>
  </p>
</section>

<section class="zona rezultate">
  <p class="stare" id="stare">Scrie ce cauți mai sus.</p>
  <div class="grila" id="grila"></div>
  <button class="buton mai-mult" id="mai" type="button" hidden>Arată mai multe</button>
</section>

{subsol}
<script>
(function () {{
  var DATE = null, rezultate = [], afisate = 0, buget = 0, PAS = 30;
  var q = document.getElementById("q"), grila = document.getElementById("grila"),
      stare = document.getElementById("stare"), mai = document.getElementById("mai");

  function norm(s) {{
    return (s || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase()
      .replace(/ş/g, "s").replace(/ţ/g, "t").replace(/[^a-z0-9 ]+/g, " ").replace(/\\s+/g, " ").trim();
  }}
  function lei(n) {{ return (Math.round(n * 100) % 100 ? n.toFixed(2).replace(".", ",") : String(Math.round(n))) + " lei"; }}
  function esc(s) {{ return String(s).replace(/[&<>"]/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]; }}); }}

  function incarca(gata) {{
    if (DATE) return gata();
    stare.textContent = "Se încarcă produsele…";
    fetch("produse.json").then(function (r) {{ return r.json(); }}).then(function (d) {{
      DATE = d.map(function (r) {{ return {{r: r, t: " " + norm(r[0] + " " + r[4] + " " + r[7]) + " "}}; }});
      gata();
    }}).catch(function () {{ stare.textContent = "Nu am putut încărca produsele. Reîncearcă peste un minut."; }});
  }}

  // „patura” gaseste „paturi”, „paturica”: comparam inceputul cuvintelor (cu un pic de toleranta la terminatii)
  function potrivire(t, cuv) {{
    return cuv.every(function (c) {{
      var rad = c.length > 4 ? c.slice(0, c.length - 1) : c;
      return t.indexOf(" " + rad) !== -1;
    }});
  }}

  function card(r) {{
    var vechi = r[2] ? '<span class="vechi">' + lei(r[2]) + "</span>" : "";
    var ins = r[3] ? '<span class="insigna">−' + r[3] + "%</span>" : "";
    var poza = r[5] ? '<img src="' + esc(r[5]) + '" alt="' + esc(r[0]) + '" loading="lazy">' : '<span class="fara-poza">Cadou</span>';
    return '<a class="card" href="' + esc(r[6]) + '" target="_blank" rel="sponsored noopener">' +
      '<span class="poza">' + poza + ins + "</span>" +
      '<span class="info"><span class="magazin">' + esc(r[4]) + '</span><span class="nume">' + esc(r[0]) + "</span>" +
      '<span class="rand"><span class="pret">' + lei(r[1]) + "</span>" + vechi + '<span class="vezi">Vezi →</span></span></span></a>';
  }}

  function arata() {{
    var bucata = rezultate.slice(afisate, afisate + PAS);
    grila.insertAdjacentHTML("beforeend", bucata.map(card).join(""));
    afisate += bucata.length;
    mai.hidden = afisate >= rezultate.length;
  }}

  window.cauta = function (scrieInAdresa) {{
    var text = q.value.trim(), cuv = norm(text).split(" ").filter(function (c) {{ return c.length > 1; }});
    if (scrieInAdresa) history.replaceState(null, "", text ? "?q=" + encodeURIComponent(text) : location.pathname);
    if (!cuv.length) {{ grila.innerHTML = ""; mai.hidden = true; stare.textContent = "Scrie ce cauți mai sus."; return; }}
    incarca(function () {{
      rezultate = DATE.filter(function (x) {{ return (!buget || x.r[1] <= buget) && potrivire(x.t, cuv); }})
                      .map(function (x) {{ return x.r; }});
      grila.innerHTML = ""; afisate = 0;
      stare.textContent = rezultate.length
        ? rezultate.length + (rezultate.length === 1 ? " cadou găsit" : " de cadouri găsite") + " pentru „" + text + "”" + (buget ? ", sub " + buget + " lei" : "") + ". Cele mai mari reduceri sunt primele."
        : "N-am găsit nimic pentru „" + text + "”" + (buget ? " sub " + buget + " lei" : "") + ". Încearcă un cuvânt mai general (ex: „cană” în loc de „cană termos albastră”).";
      arata();
    }});
  }};

  mai.addEventListener("click", arata);
  document.getElementById("filtre").addEventListener("click", function (ev) {{
    var b = ev.target.closest("button"); if (!b) return;
    [].forEach.call(this.children, function (x) {{ x.classList.remove("activ"); }});
    b.classList.add("activ"); buget = +b.dataset.max; cauta(false);
  }});
  var timp; q.addEventListener("input", function () {{ clearTimeout(timp); timp = setTimeout(function () {{ cauta(true); }}, 350); }});
  var start = new URLSearchParams(location.search).get("q");
  if (start) {{ q.value = start; cauta(false); }}
}})();
</script>
<script src="../cookie.js" defer></script>
</body>
</html>
"""


def main():
    lista = produse_pentru_cautare()
    if not lista:
        sys.exit("Niciun produs pentru cautare.")
    IESIRE.mkdir(parents=True, exist_ok=True)
    (IESIRE / "produse.json").write_text(json.dumps(lista, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    stil, antet, subsol = bucati_din_index()
    numar = f"{len(lista) // 100 * 100:,}".replace(",", ".") if len(lista) >= 1000 else str(len(lista))
    (IESIRE / "index.html").write_text(PAGINA.format(stil=stil, antet=antet, subsol=subsol, numar=numar), encoding="utf-8")
    kb = (IESIRE / "produse.json").stat().st_size // 1024
    print(f"Cautare: {len(lista)} produse ({kb} KB) -> {IESIRE}/")


if __name__ == "__main__":
    main()
