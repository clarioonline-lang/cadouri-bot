"""
Ghidurile de Valentine's Day (scrise pe 2 ian. 2027). Sunt importate la finalul ghiduri_continut.py.
Produsele 2Performant sunt indicate prin linkul lor din feed (cheia (magazin, link)); cele Mindblower prin cod.
Pe prima pagina apar intre 26 dec. si 14 feb. (vezi pagina.py); paginile raman online tot anul.
"""

def _l(magazin, unique, campanie):
    return (magazin, f"https://event.2performant.com/events/click?ad_type=product_store&unique={unique}"
                     f"&aff_code=3dece1a07&campaign_unique={campanie}")


_3G, _CA, _GL, _SA, _TB = "d7287555a", "07b5f0fed", "0099d91f4", "39849df4a", "58a5c4d0e"

_PERSONALIZATE = {'id': 'personalizate', 'titlu': 'Comandă cadourile personalizate din timp',
    'html': '\n<p>Rama cu poza voastră, cana cu mesaj sau lănțișorul cu inițială se fac <strong>după ce trimiți poza sau textul</strong>, '
            'deci durează mai mult decât un produs din stoc. Pentru 14 februarie, comandă-le <strong>până pe 5–7 februarie</strong> '
            'și verifică termenul scris pe pagina produsului.</p>\n'}

_GRESELI = {'id': 'greseli', 'titlu': '3 greșeli de Valentine\'s pe care le facem toți',
    'html': '\n<ul>\n'
            '  <li><strong>Cumpărat pe 13 februarie seara.</strong> Rămâi cu ce a mai rămas pe raft și plătești curierul rapid.</li>\n'
            '  <li><strong>Ceva „pentru casă”.</strong> Un set de tigăi e util. Nu e romantic. Păstrează-l pentru altă ocazie.</li>\n'
            '  <li><strong>Fără bilețel.</strong> Două rânduri scrise de mână valorează mai mult decât jumătate din preț. Ai mai jos câteva idei.</li>\n'
            '</ul>\n'}

GHID_VAL_EA = {
    'slug': 'cadouri-valentines-day-pentru-ea-sub-100-lei',
    'titlu': 'Cadouri de Valentine\'s Day pentru ea sub 100 de lei (care spun „m-am gândit la tine”, nu „am trecut pe la benzinărie”)',
    'titlu_scurt': 'Cadouri de Valentine\'s Day pentru ea sub 100 lei',
    'titlu_seo': 'Cadouri de Valentine\'s Day pentru ea sub 100 lei – idei romantice pentru iubită sau soție',
    'descriere': 'Idei de cadouri de Valentine\'s Day sub 100 de lei pentru iubită sau soție: romantice, personalizate cu poza voastră, '
                 'de răsfăț sau de făcut împreună. Cu prețurile de azi și până când comanzi ca să ajungă pe 14 februarie.',
    'publicat': '2027-01-02',
    'eticheta': 'Valentine\'s Day',
    'pret_max': 100,
    'intro': '\n<p>Valentine\'s Day e singura zi din an în care un trandafir din benzinărie e considerat, oficial, un efort minim. '
             'Vestea bună: <strong>nu trebuie să cheltui mult ca să pară că te-ai gândit mult.</strong></p>\n'
             '<p>Trebuie doar să alegi ceva care <em>o privește pe ea</em>: o amintire de-a voastră, o seară de răsfăț sau un joc '
             'la care vorbiți despre voi. Mai jos ai idei sub 100 de lei, împărțite pe ce fel de cadou vrei să fie.</p>\n',
    'test_titlu': 'Ce fel de cadou vrei să fie?',
    'sectiuni': [
        {'id': 'romantic', 'titlu': 'Clasic romantic, dar nu banal',
         'subtitlu': 'Pentru când vrei să fie clar, din prima secundă, ce zi e.',
         'intro': '<p>Regula e simplă: <strong>ceva care rămâne după 14 februarie.</strong> Florile se ofilesc în patru zile. '
                  'Astea stau pe noptieră și îi aduc aminte de tine mult după aceea.</p>',
         'produse': [
             {'feed': ('Mindblower.ro', '3060'), 'nume': 'Buchet romantic cu 7 trandafiri de săpun',
              'text': 'Trandafiri care nu se ofilesc și nici nu trebuie udați. Arată a buchet, miros a baie bună.'},
             {'feed': ('Mindblower.ro', '3889'), 'nume': 'Lampă glob de cristal cu inimă',
              'text': 'O inimă care se aprinde seara pe noptieră. Subtil? Nu. Eficient? Foarte.'},
             {'feed': _l('3gifts.ro', 'PzMWdzs1rRAq', _3G), 'nume': 'Set cadou „Lots of Love”: cană roșie cu mâner inimă și breloc',
              'text': 'Cana de dimineață devine cana „de la tine”. Fiecare cafea e un mic reminder. Brelocul e bonus.'},
             {'feed': _l('3gifts.ro', 'YyPbTI6DFiBi', _3G), 'nume': 'Set 2 pahare de șampanie „Love”',
              'text': 'Două pahare pentru seara de 14 februarie. Șampania o aduci tu. Sau sucul, nu judecăm.'},
         ]},
        {'id': 'amintiri', 'titlu': 'Personalizate, cu poza sau povestea voastră',
         'subtitlu': 'Pentru ea, care păstrează biletele de la primul film văzut împreună.',
         'intro': '<p>Un cadou personalizat e greu de greșit: <strong>nimeni altcineva nu-l mai are</strong>. '
                  'Alegi poza, scrii textul, iar restul îl face magazinul. (Comandă din timp, vezi mai jos de ce.)</p>',
         'produse': [
             {'feed': _l('3gifts.ro', 'a97af4b8b', _3G), 'nume': 'Ramă foto personalizată „Valentine\'s Day”',
              'text': 'Poza voastră preferată, cu un design de Valentine\'s. Iese de pe telefon și ajunge, în sfârșit, pe perete.'},
             {'feed': _l('3gifts.ro', 'd79061feb', _3G), 'nume': 'Tablou personalizat „Melodia noastră”',
              'text': 'Melodia voastră, cu poza voastră, în stilul unui player de muzică. Pentru cuplurile care au „o melodie”.'},
             {'feed': _l('3gifts.ro', '3c37bd79c', _3G), 'nume': 'Lănțișor cu medalion personalizat „Love”',
              'text': 'O bijuterie pe care o poartă aproape de inimă. La propriu.'},
             {'feed': _l('3gifts.ro', '40d43966e', _3G), 'nume': 'Cană personalizată „Love you”, cu 2 poze',
              'text': 'Cel mai ieftin mod de a fi prezent la fiecare cafea. Alegi două poze și gata.'},
         ]},
        {'id': 'rasfat', 'titlu': 'Răsfăț, pentru ea care merită o seară liberă',
         'subtitlu': 'Are 14 taburi deschise în cap. Cadoul ăsta le închide pe toate.',
         'intro': '<p>Uneori cel mai romantic cadou e <strong>o oră fără grijă</strong>. Un set de îngrijire bun spune exact asta: '
                  '„relaxează-te, m-am ocupat eu”.</p>',
         'produse': [
             {'feed': _l('sabon.ro', 'DYwJbIxtqMQd', _SA), 'nume': 'Set cadou Sabon Travel „Green Rose”',
              'text': 'Produse de îngrijire Sabon, cu parfum de trandafir, în format de călătorie. Potrivit și pentru geanta ei.'},
             {'feed': _l('sabon.ro', 'szt-u0vZB94I', _SA), 'nume': 'Set cadou Sabon Travel „Lavandă Măr”',
              'text': 'Aceeași idee, cu lavandă și măr, pentru ea care preferă ceva mai fresh decât trandafirii.'},
             {'feed': ('Mindblower.ro', '4486'), 'nume': 'Pătură fosforescentă cu fazele Lunii, roz',
              'text': 'Pentru serile de film sub pătură. Stinge lumina și o să vedeți Luna. Pe pătură, dar tot romantic.'},
             {'feed': ('Mindblower.ro', '3501'), 'nume': 'Cutie pentru bijuterii „My love” + brățară 7 Chakre',
              'text': 'O cutiuță pentru bijuteriile ei și o brățară înăuntru, ca să nu fie goală de la început.'},
         ]},
        {'id': 'impreuna', 'titlu': 'De făcut împreună',
         'subtitlu': 'Pentru cuplurile care au văzut deja tot Netflixul.',
         'intro': '<p>Cel mai bun cadou de Valentine\'s e <strong>o seară petrecută chiar împreună</strong>, nu doar în aceeași cameră, '
                  'cu telefoanele în mână. Jocurile de mai jos fac asta fără efort.</p>',
         'produse': [
             {'feed': _l('carturesti.ro', 'lXt8t3nhRkLV', _CA), 'nume': 'Joc de cărți pentru cupluri „Conexiune”',
              'text': 'Întrebări pentru cupluri, ca să vorbiți despre altceva decât cine scoate gunoiul. Ideal pentru seara de 14.'},
             {'feed': _l('carturesti.ro', '8h6eHGYgIXxM', _CA), 'nume': 'Joc de societate „Love Letter”',
              'text': 'Un joc de cărți rapid, cu temă de scrisori de dragoste. Tematic, nu?'},
             {'feed': _l('glowmania.ro', '-y9KuHe1sVc6', _GL), 'nume': 'Cană termică cu interior în formă de inimă, 240 ml',
              'text': 'Pereți dubli, iar înăuntru, o inimă. O vede de fiecare dată când își bea ceaiul.'},
         ]},
    ],
    'sectiuni_utile': [
        {'id': 'cum-alegi', 'titlu': 'Cum alegi un cadou de Valentine\'s pentru ea, în 3 întrebări',
         'html': '\n<ol>\n'
                 '  <li><strong>E la început sau sunteți împreună de ani buni?</strong> La început: ceva mic și drăguț, fără presiune. '
                 'Cu ani în spate: ceva personalizat, cu o amintire de-a voastră.</li>\n'
                 '  <li><strong>Ce face ea seara, după o zi lungă?</strong> Baie, pătură, film? Alege din răsfăț. Iese, râde, socializează? Alege un joc.</li>\n'
                 '  <li><strong>Ce a pomenit în treacăt în ultima lună?</strong> Acolo e, de obicei, cadoul perfect. Doar că trebuia să fii atent.</li>\n'
                 '</ol>\n'},
        _PERSONALIZATE,
        _GRESELI,
    ],
    'faq': [
        ('Ce cadou de Valentine\'s Day îi iau iubitei sub 100 de lei?',
         'Ceva care rămâne după 14 februarie: o ramă sau o cană personalizată cu poza voastră, trandafiri de săpun, o lampă cu inimă '
         'sau un set de îngrijire. Alege după ce face ea seara, nu după ce e la reducere.'),
        ('Ce cadou de Valentine\'s aleg dacă abia ne-am cunoscut?',
         'Ceva mic și fără presiune: o cană cu inimă, un joc de cărți pentru cupluri sau un set mic de îngrijire. '
         'Bijuteriile și cadourile cu poze le lași pentru mai târziu.'),
        ('Până când comand ca să ajungă pe 14 februarie?',
         'Produsele din stoc ajung de obicei în 1–3 zile lucrătoare. Cadourile personalizate durează mai mult: comandă-le până pe 5–7 februarie.'),
        ('Prețurile din ghid sunt actuale?',
         'Da. Prețurile se actualizează zilnic din magazinele partenere, iar produsele care nu mai sunt pe stoc dispar automat din listă.'),
    ],
    'biletele': [
        'Pentru tine, pentru că faci ca orice zi de marți să pară 14 februarie.',
        'Nu știam ce să-ți iau, așa că am ales ceva care să-ți aducă aminte de mine. Zilnic.',
        'Știu, ai zis „nu-mi lua nimic”. Am ales să nu te cred.',
        'Tu ești cadoul meu. Ăsta e doar ambalajul pentru ce simt.',
        'Cu dragoste, de la persoana care îți fură pătura în fiecare noapte.',
    ],
    'manual': {},
}

GHID_VAL_EL = {
    'slug': 'cadouri-valentines-day-pentru-el-sub-100-lei',
    'titlu': 'Cadouri de Valentine\'s Day pentru el sub 100 de lei (pentru iubitul care zice că „e o sărbătoare comercială”)',
    'titlu_scurt': 'Cadouri de Valentine\'s Day pentru el sub 100 lei',
    'titlu_seo': 'Cadouri de Valentine\'s Day pentru el sub 100 lei – idei pentru iubit sau soț',
    'descriere': 'Idei de cadouri de Valentine\'s Day sub 100 de lei pentru iubit sau soț: personalizate, amuzante, pentru berea sau '
                 'whiskey-ul de vineri și gadgeturi utile. Cu prețurile de azi și până când comanzi ca să ajungă pe 14 februarie.',
    'publicat': '2027-01-02',
    'eticheta': 'Valentine\'s Day',
    'pret_max': 100,
    'intro': '\n<p>El a zis deja că Valentine\'s Day e „o sărbătoare inventată de magazine”. Tot el o să fie cel mai fericit dacă primește ceva. '
             '<strong>Nu-l crede. Ia-i un cadou.</strong></p>\n'
             '<p>Secretul la bărbați: ceva ce <em>folosește</em> sau ceva ce poate <em>arăta prietenilor</em>. Romantismul îl pui în bilețel. '
             'Mai jos ai idei sub 100 de lei, pe tipul de bărbat pe care îl ai.</p>\n',
    'test_titlu': 'Ce fel de bărbat e el?',
    'sectiuni': [
        {'id': 'romantic-amuzant', 'titlu': 'Romantic, dar cu umor',
         'subtitlu': 'Pentru el, care se face că nu-i pasă de cadouri și apoi îl arată la toți.',
         'intro': '<p>Bărbații se feresc de „siropos”. <strong>Umorul e calea de mijloc</strong>: e romantic, dar îl poate pune pe birou '
                  'fără să-și explice alegerea colegilor.</p>',
         'produse': [
             {'feed': _l('3gifts.ro', '5620b085b', _3G), 'nume': 'Cană personalizată „Cel mai bun iubit”',
              'text': 'Titlul oficial, pe cana lui de cafea. Dacă o duce la birou, l-ai câștigat pe viață.'},
             {'feed': _l('3gifts.ro', 'c5aad6b6b', _3G), 'nume': 'Set brelocuri pentru cuplu',
              'text': 'Două jumătăți, câte una pentru fiecare. Ale lui pe cheile de la mașină, ale tale pe cheile de acasă.'},
             {'feed': _l('carturesti.ro', 'lXt8t3nhRkLV', _CA), 'nume': 'Joc de cărți pentru cupluri „Conexiune”',
              'text': 'Întrebări la care o să afli lucruri noi despre el. Poate și el despre tine. Riscant, dar distractiv.'},
         ]},
        {'id': 'vineri-seara', 'titlu': 'Pentru berea sau whiskey-ul de vineri seara',
         'subtitlu': 'Are o părere fermă despre IPA versus lager și o va împărtăși. Nesolicitat.',
         'intro': '<p>Accesoriile de băut sunt cel mai sigur cadou pentru el: <strong>le folosește și le arată musafirilor</strong>. '
                  'Iar cele personalizate au și numele lui pe ele.</p>',
         'produse': [
             {'feed': _l('3gifts.ro', '7a902bc65', _3G), 'nume': 'Set „Gentleman” cu sticluță personalizată',
              'text': 'Un set elegant cu sticluță personalizată „Might be water, might be whiskey”. Numai el știe adevărul.'},
             {'feed': _l('3gifts.ro', '7dc196fb9', _3G), 'nume': 'Pahar de bere în formă de ganteră, personalizabil',
              'text': 'Pentru el, care merge la sală „de luni”. Acum măcar ridică greutăți vineri seara.'},
             {'feed': _l('3gifts.ro', '3267d919b', _3G), 'nume': 'Halbă de bere „Ring for a beer”, cu sonerie',
              'text': 'Vine cu sonerie. Da, ca să sune când vrea încă o bere. Nu, nu te obligă nimeni să răspunzi.'},
             {'feed': ('Mindblower.ro', 'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fcuburi-de-granit-pentru-whiskey.html'),
              'nume': 'Set 9 cuburi de piatră pentru whiskey',
              'text': 'Răcesc băutura fără să o dilueze. Le ține în congelator și scoate „gheața” care nu se topește niciodată.'},
         ]},
        {'id': 'gadget', 'titlu': 'Pentru pasionatul de gadgeturi',
         'subtitlu': 'Orice se încarcă la USB are automat șanse.',
         'intro': '<p>Dacă are mai multe cabluri decât șosete, <strong>un gadget util e cadoul pe care îl va folosi zilnic</strong>. '
                  'Nu trebuie să înțelegi ce face. O să-ți explice el. Detaliat.</p>',
         'produse': [
             {'feed': _l('timebox.ro', 'kiJqljOUojLB', _TB), 'nume': 'Boxă portabilă Bluetooth cu lumini RGB, rezistentă la apă',
              'text': 'Muzică la duș, pe terasă sau la grătar. Cu lumini colorate, pentru că de ce nu.'},
             {'feed': ('Mindblower.ro', 'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fceas-led-cu-incarcare-wireless.html'),
              'nume': 'Ceas LED cu încărcare wireless',
              'text': 'Pe noptieră: arată ora și îi încarcă telefonul peste noapte. Un cablu mai puțin pe jos.'},
             {'feed': _l('3gifts.ro', 'd268260bd', _3G), 'nume': 'Set cană de gamer + mască de dormit',
              'text': 'Cana pentru sesiunea de joc, masca pentru somnul de după. Ciclul complet al gamerului.'},
         ]},
        {'id': 'practic', 'titlu': 'Pentru cel practic, care „are tot ce-i trebuie”',
         'subtitlu': 'Portofelul lui are vechime mai mare decât relația voastră.',
         'intro': '<p>Pentru el, cadoul bun <strong>înlocuiește ceva vechi</strong> pe care nu și-l cumpără singur niciodată.</p>',
         'produse': [
             {'feed': ('Mindblower.ro', 'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fportofel-carbon-din-piele-ecologica-protectie-rfid.html'),
              'nume': 'Portofel cu protecție RFID',
              'text': 'Pentru portofelul gros cât o carte de bucate. Bonus: protejează cardurile contactless.'},
             {'feed': _l('timebox.ro', 'oaIfxzrClirW', _TB), 'nume': 'Cutie pentru 3 ceasuri, din piele ecologică',
              'text': 'Pentru el, care are trei ceasuri și le ține în sertarul cu baterii. Acum au un loc al lor.'},
             {'feed': _l('3gifts.ro', '8101ad4c7', _3G), 'nume': 'Set pix și breloc cu mesaj personalizat',
              'text': 'Pixul de la birou și brelocul de la chei, cu mesajul tău. Îl vede de zece ori pe zi.'},
         ]},
    ],
    'sectiuni_utile': [
        {'id': 'cum-alegi', 'titlu': 'Cum alegi un cadou de Valentine\'s pentru el, în 3 întrebări',
         'html': '\n<ol>\n'
                 '  <li><strong>Ce folosește zilnic și e vechi?</strong> Portofelul, cana, boxa. Un înlocuitor mai bun e cel mai sigur cadou.</li>\n'
                 '  <li><strong>Ce face vineri seara?</strong> Bere cu prietenii, whiskey pe canapea sau jocuri? Acolo e categoria lui.</li>\n'
                 '  <li><strong>Îi place să arate ce a primit?</strong> Atunci alege ceva personalizat, cu numele sau mesajul vostru.</li>\n'
                 '</ol>\n'},
        _PERSONALIZATE,
        _GRESELI,
    ],
    'faq': [
        ('Ce cadou de Valentine\'s Day îi iau iubitului sub 100 de lei?',
         'Ceva ce folosește zilnic (un portofel, o boxă, un ceas cu încărcare wireless) sau ceva personalizat, cu numele sau mesajul vostru: '
         'o cană, un pahar de bere, o sticluță.'),
        ('Ce îi iau dacă zice că nu-i plac cadourile de Valentine\'s?',
         'Ceva util sau amuzant, nu siropos: un accesoriu pentru berea de vineri, un gadget sau o cană cu un mesaj haios. '
         'Romantismul îl pui în bilețel.'),
        ('Până când comand ca să ajungă pe 14 februarie?',
         'Produsele din stoc ajung de obicei în 1–3 zile lucrătoare. Cadourile personalizate durează mai mult: comandă-le până pe 5–7 februarie.'),
        ('Prețurile din ghid sunt actuale?',
         'Da. Prețurile se actualizează zilnic din magazinele partenere, iar produsele care nu mai sunt pe stoc dispar automat din listă.'),
    ],
    'biletele': [
        'Știu că zici că e o sărbătoare comercială. Uite, am susținut economia. Pentru tine.',
        'Pentru cel mai bun iubit. Nu-ți mai spun că e scris și pe cană.',
        'Ca să ai ceva de arătat băieților. Cu drag.',
        'Tu îmi repari toate lucrurile prin casă. Ăsta e pentru tine.',
        'Cu dragoste, de la persoana care îți alege mereu filmul. Și o să-l aleagă și diseară.',
    ],
    'manual': {},
}

GHIDURI_VALENTINE = [GHID_VAL_EA, GHID_VAL_EL]
