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

PERSOANE = [
    dict(cheie="socru", pret_max=200,
         cuvinte=["whisky", "vin ", "decantor", "pahare", "bere", "gratar", "unelte", "briceag",
                  "cutit", "ceas", "sah", "termos", "portofel", "bricheta", "multifunct", "gentleman"],
         nu=NU_EL + NU_COPII,
         banner=["Socrul tău", "„are de toate”"], titlu=["Pentru", "socru"],
         sub="ca să nu mai primească iar șosete",
         indemn="Pentru socrul care „are de toate” 😅 Mai puțin astea trei 👇",
         voce="Socrul tău are de toate. Mai puțin astea trei.",
         culori=["#4a2a12", "#1d2b3a"]),
    dict(cheie="santa", pret_max=50, cuvinte=None, nu=NU_COPII,
         banner=["Ai tras la Secret Santa", "pe cineva necunoscut?"], titlu=["Secret", "Santa"],
         sub="mai bune decât o cană „Best boss”",
         indemn="Ai tras la Secret Santa pe cineva cu care ai vorbit de 2 ori? 🎅 Uite 3 idei sub 50 de lei 👇",
         voce="Ai tras la Secret Santa pe cineva cu care ai vorbit de două ori? Uite trei idei sub cincizeci de lei.",
         culori=["#7a1010", "#0f3b2a"]),
    dict(cheie="colega", pret_max=150,
         cuvinte=["lumanar", "ceai", "agenda", "planner", "jurnal", "pix", "termos", "aroma",
                  "difuzor", "planta", "suport", "organizator", "lampa", "papetar", "pled", "rama"],
         nu=NU_EA + NU_COPII + ["cana", "cani"],
         banner=["Pentru colega", "care are deja 10 căni"], titlu=["Pentru", "colegă"],
         sub="a 11-a cană nu mai impresionează",
         indemn="Pentru colega care are deja 10 căni ☕ Iată ce să-i iei în loc 👇",
         voce="Colega ta are deja zece căni. Iată ce să-i iei în loc.",
         culori=["#3b1f4a", "#14363a"]),
    dict(cheie="ea", pret_max=200,
         cuvinte=["femei", "dama", "bijuter", "bratar", "colier", "cercei", "inel", "manichiur",
                  "parfum", "cosmetic", "lumanar", "beauty", "ruj", "machiaj", "geanta", "esarf",
                  "pijama", "halat", "flori", "trandafir", "pandantiv", "unghii", "pentru ea"],
         nu=NU_EA + NU_COPII,
         banner=["Băieți, salvați asta.", "Nu mai luați prosoape."], titlu=["Pentru", "ea"],
         sub="ca să nu mai primească un set de prosoape",
         indemn="Băieți, salvați asta 👀 Ca să nu mai primească iar un set de prosoape 💝",
         voce="Băieți, salvați asta. Ca să nu mai primească iar un set de prosoape.",
         culori=["#611c15", "#3a1430"]),
    dict(cheie="adolescent", pret_max=200,
         cuvinte=["gamer", "gaming", "rgb", "casti", "controller", "joc", "lego", "puzzle", "anime",
                  "manga", "boardgame", "carti de joc", "proiector", "boxa", "led"],
         nu=["bebe", "bebelus", "0-3", "3 ani", "4 ani", "5 ani", "shot", "alcool", "bere", "whisky",
             "pentru adulti", "18+"],
         banner=["Pentru nepotul care", "răspunde doar cu „ok”"], titlu=["Pentru", "nepot"],
         sub="poate zice și „mersi”, nu doar „ok”",
         indemn="Pentru nepotul care răspunde doar cu „ok” 🙄 Poate de data asta zice și „mersi” 👇",
         voce="Pentru nepotul care răspunde doar cu ok. Poate de data asta zice și mersi.",
         culori=["#10264a", "#3a1050"]),
    dict(cheie="mama", pret_max=200,
         cuvinte=["pled", "halat", "papuci", "ceai", "lumanar", "rama foto", "perna", "termos",
                  "bijuter", "pandantiv", "aroma", "difuzor", "set cosmetic", "manusi", "fular", "planta"],
         nu=NU_EA + NU_COPII,
         banner=["Mama zice:", "„nu-mi lua nimic”"], titlu=["Pentru", "mama"],
         sub="minte. Vrea ceva. Uite ce.",
         indemn="Mama zice „nu-mi lua nimic” 🙃 Minte. Uite 3 idei 👇",
         voce="Mama zice: nu-mi lua nimic. Minte. Uite trei idei.",
         culori=["#5a2433", "#2b3a1d"]),
    dict(cheie="el", pret_max=200,
         cuvinte=["barbat", "tata", "whisky", "bere", "gadget", "carti de joc", "portofel", "ceas",
                  "brichet", "unelte", "gentleman", "gamer", "sofer", "masina", "gratar", "bucatar",
                  "sah", "pentru el", "briceag", "multifunct"],
         nu=NU_EL + NU_COPII,
         banner=["Fetelor, trimiteți-i", "asta iubitului. Pe față."], titlu=["Pentru", "el"],
         sub="gata cu șosetele și deodorantul",
         indemn="Fete, salvați asta 😏 Gata cu șosetele și setul de deodorant 🎁",
         voce="Fete, salvați asta. Gata cu șosetele și setul de deodorant.",
         culori=["#16283a", "#183521"]),
]


def persoana_zilei(zi=None):
    zi = zi or date.today()
    return PERSOANE[zi.toordinal() % len(PERSOANE)]


def potriveste(p, pers):
    """p are cel puțin "nume" și "pret". Tema se verifică doar pe NUME (categoria „Gadgeturi” prinde orice)."""
    if p["pret"] > pers["pret_max"]:
        return False
    if pers["nu"] and are(p["nume"] + " " + p.get("categorie", ""), pers["nu"]):
        return False
    return pers["cuvinte"] is None or are(p["nume"], pers["cuvinte"])
