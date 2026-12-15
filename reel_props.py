"""
Pregateste datele pentru Reel-ul animat (Remotion, folderul video/).

Alege aceleasi produse ca reel.py (formatul zilei: lista / ea / el / ghiceste), descarca pozele in
video/public/azi/ si scrie video/public/azi/props.json. Apoi:
    cd video && npx remotion render Reel ../imagini/reel.mp4 --props=public/azi/props.json

Scrie si idei/reel.json (textele pentru Facebook / Instagram), exact ca reel.py.

Rulare: python reel_props.py [format]
"""

import json
import shutil
import sys
from datetime import date
from pathlib import Path

import persoane
import reel
from facebook_post import citeste_idei
from imagine_postare import descarca_poza

AICI = Path(__file__).resolve().parent
PUBLIC = AICI / "video" / "public"
AZI_DIR = PUBLIC / "azi"


def rotunjeste_sus(lei):
    """131 -> 150, 233 -> 250, 87 -> 90, 612 -> 700 (sume rotunde, mereu în sus)."""
    import math
    pas = 10 if lei < 100 else 50 if lei < 500 else 100
    return int(math.ceil(lei / pas) * pas)


def salveaza_poza(img, nume):
    """Poza produsului pe fundal alb, patrata, 900x900 (multe poze au fundal transparent)."""
    from PIL import Image, ImageOps
    img = ImageOps.contain(img, (860, 860))
    patrat = Image.new("RGB", (900, 900), (255, 255, 255))
    patrat.paste(img, ((900 - img.width) // 2, (900 - img.height) // 2))
    patrat.save(AZI_DIR / nume, quality=92)
    return f"azi/{nume}"


def produs(p, poza):
    v = reel.pret_vechi(p)
    return {"nume": reel.nume_scurt(p["nume"]), "pret": round(p["pret"]), "pretVechi": v,
            "reducere": p["discount"] if v else 0, "poza": poza}


def main(forteaza_format=None):
    produse = citeste_idei(reel.AZI_MD.read_text(encoding="utf-8"))
    azi = date.today()
    fmt = forteaza_format or reel.FORMAT[azi.weekday()]
    # din 12 dec.: în fiecare zi alt destinatar, cu titlu cu umor (persoane.py); „lista” rămâne rezerva
    pers, potrivite = None, []
    # 15 dec.: formatul „persoana” (12–14 dec.) a dus Reel-urile IG la 4–22 vizualizări (față de 61–103 cu lista/ghicește) -> oprit
    PERSOANA_IN_REEL = False
    if not forteaza_format and PERSOANA_IN_REEL:
        pers = persoane.persoana_zilei(azi)
        potrivite = [p for p in produse if p.get("poza") and persoane.potriveste(p, pers)]
        fmt = "persoana" if len(potrivite) >= 3 else "lista"
    if AZI_DIR.exists():
        shutil.rmtree(AZI_DIR)
    AZI_DIR.mkdir(parents=True)

    melodii = sorted((AICI / "muzica").glob("*.m4a"))
    muzica = melodii[azi.toordinal() % len(melodii)] if melodii else None
    if muzica:
        shutil.copy(muzica, AZI_DIR / "muzica.m4a")

    if fmt == "ghiceste":
        cu_poza = sorted([p for p in produse if p.get("poza") and p["discount"] >= 10],
                         key=lambda p: p["discount"], reverse=True)
        img = descarca_poza(cu_poza[0]["poza"]) if cu_poza else None
        if img is None:
            fmt = "lista"
        else:
            p = cu_poza[0]
            alese = [p]
            props = {"format": "ghiceste", "banner": ["Ghicește prețul", "înainte să apară"],
                     "titlu": ["Cât crezi", "că costă?"], "subtitlu": "Scrie în comentarii 👇",
                     "produse": [produs(p, salveaza_poza(img, "p1.jpg"))]}
            indemn = "Ghicește prețul înainte să apară 👀 Scrie în comentarii cât crezi că costă!"
            voce = "Ghicește cât costă. Scrie în comentarii, apoi uită-te până la final."
            corp = (f"🎁 {p['nume']}\n💸 Răspunsul: {p['pret']} lei în loc de {reel.pret_vechi(p)} lei "
                    f"(-{p['discount']}%)")

    if fmt in ("ea", "el") and not reel.alege_trei(produse, reel.CUVINTE_EA if fmt == "ea" else reel.CUVINTE_EL):
        fmt = "lista"
    if fmt != "ghiceste":
        if fmt == "persoana":
            trei = reel.ordoneaza(sorted(potrivite, key=lambda p: p["discount"], reverse=True)[:3])
            banner, titlu, sub = list(pers["banner"]), list(pers["titlu"]), pers["sub"]
            indemn, voce = pers["indemn"], pers["voce"]
        elif fmt == "ea":
            trei = reel.alege_trei(produse, reel.CUVINTE_EA)
            banner = ["Trimite-i asta", "iubitului. Acum."]
            titlu, sub = ["3 cadouri", "pentru ea"], f"sub {reel.plafon(trei)} lei, care par scumpe"
            indemn = "Trimite-i asta iubitului 👀💝 (sau ia-ți singură unul)"
            voce = f"Trei cadouri pentru ea, sub {reel.plafon(trei)} de lei, care par mult mai scumpe."
        elif fmt == "el":
            trei = reel.alege_trei(produse, reel.CUVINTE_EL)
            banner = ["Trimite-i asta", "iubitei. Pe față."]
            titlu, sub = ["3 cadouri", "pentru el"], f"sub {reel.plafon(trei)} lei, care chiar îi plac"
            indemn = "Trimite-i asta iubitei 😏🎁 Ca să nu mai primești șosete"
            voce = f"Trei cadouri pentru el, sub {reel.plafon(trei)} de lei. Gata cu șosetele."
        else:
            trei = reel.alege_trei(produse)
            i = azi.toordinal()
            banner = list(reel.INDEMNURI[i % len(reel.INDEMNURI)][:2])
            titlu, sub = ["3 cadouri", f"sub {reel.plafon(trei)} lei"], reel.SUBTITLURI[i % len(reel.SUBTITLURI)]
            indemn = reel.INDEMNURI[i % len(reel.INDEMNURI)][2]
            voce = f"Trei cadouri sub {reel.plafon(trei)} de lei, care par mult mai scumpe."
            # cârlig preț-contrast pe produsul cu cea mai mare reducere: „Arată a 250 de lei. Dar costă mult mai puțin.”
            # Regula lui Eugen (12 dec.): prețul vechi se rotunjește în sus și nu spunem prețul nou în cârlig
            # (altfel „costă doar 46” se bate cap în cap cu celelalte produse, mai scumpe)
            reduse = [p for p in trei if reel.pret_vechi(p) and p["discount"] >= 40]
            if reduse:
                top = max(reduse, key=lambda p: p["discount"])
                vechi = rotunjeste_sus(reel.pret_vechi(top))
                titlu, sub = ["Arată a", f"{vechi} lei."], "Dar costă mult mai puțin 👀 (și încă 2 idei)"
                voce = f"Arată a {vechi} de lei. Dar costă mult mai puțin. Și mai am două idei."
        if len(trei) < 3:
            sys.exit("Sub 3 produse cu poza - nu fac Reel.")
        poze = [descarca_poza(p["poza"]) for p in trei]
        if any(x is None for x in poze):
            sys.exit("Nu am putut descarca toate pozele - nu fac Reel.")
        alese = trei
        props = {"format": fmt, "culori": pers["culori"] if fmt == "persoana" else None,
                 "chat": pers["chat"] if fmt == "persoana" else None, "banner": banner, "titlu": titlu, "subtitlu": sub,
                 "produse": [produs(p, salveaza_poza(img, f"p{k + 1}.jpg"))
                             for k, (p, img) in enumerate(zip(trei, poze))]}
        corp = reel.lista_text(trei)

    # Seria „X zile până la Crăciun” (5–24 decembrie): numărătoarea rămâne doar în text;
    # din 12 dec. bannerul e cârligul cu umor (numărătoarea nu oprea pe nimeni din scroll)
    zile = (date(azi.year, 12, 25) - azi).days
    if 1 <= zile <= 20:
        if zile == 1:
            props["banner"] = ["Mâine e Crăciunul.", "Ultima zi!"]
            serie = "🎄 Ultima zi din serie · Mâine e Crăciunul!"
        else:
            nr = f"{zile} de zile" if zile >= 20 else f"{zile} zile"
            if fmt != "persoana":
                props["banner"] = [f"Mai sunt {nr}", "până la Crăciun"]
            serie = f"🎄 Mai sunt {nr} până la Crăciun"
        indemn = f"{indemn}\n{serie}"
        corp = f"{corp}\n\n🔔 Urmărește-ne: în fiecare zi, până pe 24, 3 cadouri noi sub buget."

    # Urgență de livrare (oamenii se plâng de livrarea lentă): până pe 18 dec. „ajunge sub brad”
    if azi.month == 12 and 6 <= azi.day <= 18:
        corp = f"{corp}\n🚚 Comandă până pe 18 decembrie, ca să ajungă sigur sub brad."
    elif azi.month == 12 and 19 <= azi.day <= 23:
        corp = f"{corp}\n🚚 Mai e timp: alege livrarea rapidă și verifică termenul pe pagina produsului."

    props["muzica"] = "azi/muzica.m4a" if muzica else None
    (AZI_DIR / "props.json").write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")

    fb, ig = reel.texte(indemn, corp)
    reel.INFO.write_text(json.dumps({"data": azi.isoformat(), "format": fmt, "fisier": str(reel.IESIRE),
                                     "muzica": muzica.name if muzica else None,
                                     "voce": voce,
                                     "text_facebook": fb, "text_instagram": ig,
                                     "produse": [p["nume"] for p in alese],
                                "linkuri": [{"nume": p["nume"], "pret": p["pret"], "link": p["link"]} for p in alese]},
                                    ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Props Reel ({fmt}): {', '.join(p['nume'] for p in alese)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
