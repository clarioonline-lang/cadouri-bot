"""Reel-ul zilei e pentru o PERSOANĂ anume, cu titlu cu umor (Eugen, 12 dec. 2026).

Formatul „3 cadouri sub X lei” repetat zilnic a obosit (TikTok: 596 -> ~80 vizualizări).
Au mers titlurile cu un unghi clar („Pentru cine are deja tot”, „Băieți, salvați asta”),
deci fiecare zi are alt destinatar, alt cârlig și alte culori de fundal.

idei_cadouri.py pune primele în lista zilei produsele potrivite persoanei;
reel_props.py face Reel-ul din ele. Dacă nu sunt 3 potrivite, Reel-ul trece pe lista generală.
"""
import re
import unicodedata
from datetime import date


def norm(text):
    text = unicodedata.normalize("NFKD", str(text or ""))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text).strip().lower()


def are(text, cuvinte):
    """Cuvântul trebuie să înceapă un cuvânt din text (altfel „ea” prinde „cafea”)."""
    t = " " + norm(text) + " "
    return any(re.search(r"(?<![a-z])" + re.escape(norm(c).strip()), t) for c in cuvinte)


# produse care nu se potrivesc NICIUNEI persoane „pentru ea / el” (vezi și reel.NU_EA / NU_EL)
NU_EA = ["barbat", "barba", "pentru el", "baieti", "whisky", "bere", "tata", "aftershave",
         "brichet", "gnom"]
NU_EL = ["dama", "femei", "bijuter", "cercei", "colier", "ruj", "machiaj", "unghii", "manichiur",
         "pentru ea", "fete", "iubita", "sotie", "mama", "gnom"]
NU_COPII = ["bebe", "bebelus", "copii", "copil", "jucarie"]

EL = ["barbat", "tata", "whisky", "bere", "gadget", "carti de joc", "portofel", "ceas", "brichet",
      "unelte", "gentleman", "gamer", "sofer", "masina", "gratar", "bucatar", "sah", "pentru el",
      "briceag", "multifunct", "decantor", "termos"]
EA = ["femei", "dama", "bijuter", "bratar", "colier", "cercei", "inel", "manichiur", "parfum", "cosmetic",
      "lumanar", "beauty", "ruj", "machiaj", "geanta", "esarf", "pijama", "halat", "flori", "trandafir",
      "pandantiv", "unghii", "pentru ea"]
RASFAT = ["lumanar", "ceai", "aroma", "difuzor", "set cosmetic", "crema", "pled", "papuci", "halat",
          "rama", "planta", "flori", "ciocolat", "termos", "manusi", "fular"]


def P(cheie, nume, mesaje, poanta, indemn, voce, culori, cuvinte=None, nu=None, pret_max=200):
    """mesaje: textele primite de la persoana; cele care incep cu „> ” sunt raspunsurile tale.
    Pe ecran fara emoji (pot iesi patratele pe serverul care face clipul); in descriere sunt ok."""
    return dict(cheie=cheie, pret_max=pret_max, cuvinte=cuvinte, nu=nu if nu is not None else NU_COPII,
                chat=dict(nume=nume, poanta=poanta,
                          mesaje=[dict(eu=m.startswith("> "), text=m[2:] if m.startswith("> ") else m)
                                  for m in mesaje]),
                indemn=indemn, voce=voce, culori=culori,
                # pentru rezerva fara chat (si pentru caruselul de imagini)
                banner=[nume, ""], titlu=["Pentru", cheie], sub="")


PERSOANE = [
    P("mama", "Mama", ["Să nu-mi iei nimic de Crăciun!", "Am de toate.", "> ok mamă"],
      "(minte. uite ce vrea)",
      "Mama: „să nu-mi iei nimic” 🙃 Minte. Uite 3 idei 👇",
      "Mama zice să nu-i iei nimic. Minte.", ["#5a2433", "#2b3a1d"], RASFAT + EA, NU_EA + NU_COPII),
    P("santa", "Grupul biroului", ["Secret Santa: buget 50 de lei!", "Ai tras-o pe Ioana de la contabilitate.",
                                   "> cine e Ioana?"],
      "(nu contează. uite 3 idei sub 50 de lei)",
      "Ai tras la Secret Santa pe cineva cu care ai vorbit de 2 ori? 🎅 3 idei sub 50 de lei 👇",
      "Ai tras la Secret Santa pe cineva necunoscut? Uite trei idei sub cincizeci de lei.",
      ["#7a1010", "#0f3b2a"], None, NU_COPII, 50),
    P("soacra", "Soacra", ["Nu trebuia să vă deranjați...", "Dar dacă tot insistați...", "> spuneți, doamna"],
      "(uite cu ce scapi anul ăsta)",
      "Soacra: „nu trebuia să vă deranjați” 😅 Traducere: trebuia. Uite 3 idei 👇",
      "Soacra zice că nu trebuia să vă deranjați. Traducere: trebuia.", ["#4a1d3a", "#1d3a3a"],
      RASFAT + EA, NU_EA + NU_COPII),
    P("sofer", "Nea Costel, șofer pe 47", ["Te-am văzut alergând după autobuz.", "Am plecat oricum.",
                                          "> știu..."],
      "(iartă-l. e Crăciunul)",
      "Pentru șoferul care te-a văzut alergând și a plecat oricum 🚌 Iartă-l, e Crăciunul 👇",
      "Șoferul te-a văzut alergând după autobuz. A plecat oricum. Iartă-l, e Crăciunul.",
      ["#3a2a0a", "#0f2a3a"], ["termos", "perna", "ochelari", "cana", "ceas", "lanterna", "manusi", "fular",
                               "portofel", "multifunct"], NU_EL + NU_COPII, 150),
    P("tata", "Tata", ["Ce v-ați cheltuit?!", "Nu-mi trebuie nimic.", "> ok tată"],
      "(apoi îl folosește zilnic)",
      "Tata: „ce v-ați cheltuit?!” 🙄 Apoi îl folosește zilnic. Uite 3 idei 👇",
      "Tata zice: ce v-ați cheltuit? Apoi îl folosește zilnic.", ["#16283a", "#2b1d0e"], EL, NU_EL + NU_COPII),
    P("educatoare", "Doamna educatoare", ["Dragi părinți, serbarea e vineri.", "Fără cadouri, vă rog!",
                                          "> sigur, doamna"],
      "(toți părinții iau oricum. uite ce merită)",
      "Educatoarea: „fără cadouri, vă rog!” 🎄 Toți părinții iau oricum. Uite ce merită 👇",
      "Educatoarea zice: fără cadouri. Toți părinții iau oricum.", ["#3b1f4a", "#14363a"],
      RASFAT + ["agenda", "planner", "jurnal", "pix", "set cosmetic", "bijuter", "pandantiv"],
      NU_EA + NU_COPII, 120),
    P("sef", "Șefu'", ["Mâine e ședință la 8.", "Și... vine Crăciunul.", "> am înțeles aluzia"],
      "(3 cadouri care nu par lingușeală)",
      "Șefu': „...și vine Crăciunul” 👀 3 cadouri care nu par lingușeală 👇",
      "Șeful zice că vine Crăciunul. Uite trei cadouri care nu par lingușeală.", ["#1d2b3a", "#3a2a12"],
      ["agenda", "pix", "ceas", "termos", "decantor", "whisky", "portofel", "organizator", "suport", "pahare",
       "cana", "lampa"], NU_COPII),
    P("paine", "Doamna de la pâine", ["Ca de obicei? Una feliată?", "De 6 ani iei la fel.", "> da, mulțumesc"],
      "(e momentul să-i mulțumești)",
      "Pentru doamna de la pâine, care știe că iei mereu „una feliată” 🥖 Uite 3 idei sub 50 de lei 👇",
      "Doamna de la pâine știe că iei mereu una feliată. E momentul să-i mulțumești.",
      ["#4a2a12", "#2b3a1d"], RASFAT + ["cana", "set cosmetic"], NU_EA + NU_COPII, 50),
    P("el", "El", ["Nu vreau nimic de Crăciun.", "Serios.", "> sigur, iubi"],
      "(a mințit. uite ce vrea)",
      "El: „nu vreau nimic de Crăciun” 😏 A mințit. Uite ce vrea 👇",
      "El zice că nu vrea nimic de Crăciun. A mințit.", ["#16283a", "#183521"], EL, NU_EL + NU_COPII),
    P("curier", "Curierul", ["Sunt jos. Coborâți?", "Am sunat de 3 ori.", "> VIN!"],
      "(merită un cadou. serios)",
      "Pentru curierul care a sunat de 3 ori 📦 Merită un cadou, serios 👇",
      "Curierul a sunat de trei ori. Merită un cadou.", ["#3a2a0a", "#3a1010"],
      ["termos", "manusi", "cana", "lanterna", "ceas", "rucsac", "powerbank", "baterie externa", "fular",
       "multifunct"], NU_COPII, 120),
    P("prietena", "Bestie", ["Nu-mi lua nimic, pe bune!", "Doar dacă e ceva drăguț.", "> am înțeles mesajul"],
      "(uite ceva drăguț)",
      "Bestie: „nu-mi lua nimic… doar dacă e ceva drăguț” 💅 Uite ceva drăguț 👇",
      "Prietena ta zice să nu-i iei nimic. Doar dacă e ceva drăguț.", ["#611c15", "#3a1430"], EA + RASFAT,
      NU_EA + NU_COPII),
    P("asistenta", "Asistenta", ["Următorul!", "Și vă rog, fără cadouri.", "> desigur"],
      "(ia-i ceva oricum. merită)",
      "Pentru asistenta care zice „fără cadouri” 🩺 Ia-i ceva oricum, merită 👇",
      "Asistenta zice: fără cadouri. Ia-i ceva oricum. Merită.", ["#14363a", "#3b1f4a"], RASFAT + EA,
      NU_EA + NU_COPII, 150),
    P("morse", "Antrenorul de morse", ["Antrenamentul a mers bine azi.", "Morsele au învățat să stea.",
                                      "> ...ok?"],
      "(adică prietenul care are tot. uite)",
      "Cadou pentru antrenorul de morse 🦭 (adică prietenul ăla care are deja tot) 👇",
      "Cadou pentru antrenorul de morse. Adică prietenul care are deja tot.", ["#0f2a3a", "#10264a"],
      None, NU_COPII, 150),
    P("pilot", "Comandantul", ["Aici vorbește comandantul.", "Aterizăm în 10 minute.", "> și cadoul?"],
      "(3 idei care încap în bagajul de mână)",
      "Pentru cine zboară de sărbători ✈️ 3 idei care încap în bagajul de mână 👇",
      "Aici vorbește comandantul. Uite trei cadouri care încap în bagajul de mână.", ["#10264a", "#1d2b3a"],
      ["rucsac", "geanta", "termos", "perna", "ceas", "organizator", "trusa", "portofel", "casti", "powerbank"],
      NU_COPII),
]

# 22-23 decembrie: ultimul moment, indiferent de rotatie
ULTIMA_CLIPA = P("ultima", "Calendarul", ["23 decembrie.", "Cadouri luate: 0.", "> nu e panică"],
                 "(uite 3 idei. azi.)",
                 "Crăciunul e la ușă și n-ai luat nimic? 😬 Relaxează-te. Uite 3 idei 👇",
                 "Crăciunul e la ușă și n-ai luat nimic? Relaxează-te.", ["#7a1010", "#3a2a0a"],
                 None, NU_COPII, 150)


# decembrie urmeaza calendarul real: Secret Santa cand sunt petrecerile de birou, educatoarea in saptamana
# serbarilor, curierul pe 18 (ultima zi de comanda), panica pe 22-24; in rest, rotatie
CALENDAR = {"12-13": "mama", "12-14": "santa", "12-15": "educatoare", "12-16": "el", "12-17": "sef",
            "12-18": "curier", "12-19": "soacra", "12-20": "morse", "12-21": "prietena"}


def persoana_zilei(zi=None):
    zi = zi or date.today()
    if zi.month == 12 and 22 <= zi.day <= 24:
        import copy
        p = copy.deepcopy(ULTIMA_CLIPA)
        p["chat"]["mesaje"][0]["text"] = f"{zi.day} decembrie."
        return p
    dupa_cheie = {p["cheie"]: p for p in PERSOANE}
    cheie = CALENDAR.get(zi.strftime("%m-%d"))
    return dupa_cheie[cheie] if cheie else PERSOANE[zi.toordinal() % len(PERSOANE)]


def potriveste(p, pers):
    """p are cel puțin "nume" și "pret". Tema se verifică doar pe NUME (categoria „Gadgeturi” prinde orice)."""
    if p["pret"] > pers["pret_max"]:
        return False
    if pers["nu"] and are(p["nume"] + " " + p.get("categorie", ""), pers["nu"]):
        return False
    return pers["cuvinte"] is None or are(p["nume"], pers["cuvinte"])
