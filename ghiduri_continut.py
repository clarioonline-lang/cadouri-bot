"""
Continutul ghidurilor de cadouri (blog-ul de pe cadouripebuget.online/ghiduri/).

Fiecare ghid = text scris de mana (amuzant + util) + produse.
Produsele sunt de doua feluri:
  - "feed": ("Magazin.ro", "cod produs") -> pretul, poza si linkul se iau ZILNIC din feed-urile
    de afiliere (daca produsul dispare sau nu mai e pe stoc, cardul nu mai apare);
  - "manual": magazine fara feed (ex. Perfectbijoux) -> pret verificat la data scrisa in "verificat".
Textul poate contine HTML simplu (<strong>, <em>, <a>).
"""

GHID_MOS_NICOLAE = {
        "slug": "cadouri-mos-nicolae-sub-50-lei",
        "titlu": "Cadouri de Moș Nicolae sub 50 de lei (care încap în ghetuță și nu par de la benzinărie)",
        "titlu_scurt": "Cadouri de Moș Nicolae sub 50 lei",
        "titlu_seo": "Cadouri de Moș Nicolae sub 50 lei – 23 de idei care încap în ghetuță",
        "descriere": "Idei de cadouri de Moș Nicolae sub 50 de lei pentru copii, iubită, iubit, colegi și părinți: "
                     "mici, haioase și utile, care chiar încap în ghetuță. Plus până când comanzi ca să ajungă pe 6 decembrie.",
        "publicat": "2026-11-28",
        "eticheta": "Moș Nicolae",
        "pret_max": 50,
        "intro": """
<p>Moș Nicolae e cel mai subestimat personaj al lui decembrie. Moș Crăciun are reni, sanie, reclame la Coca-Cola.
Moș Nicolae are… o ghetuță. Și o nuieluță. Și un buget care, sincer, rar trece de 50 de lei.</p>
<p>Dar exact asta e frumusețea lui: <strong>cadoul de Moș Nicolae nu trebuie să impresioneze, trebuie să surprindă.</strong>
Ceva mic, pus în ghetuță cu o seară înainte, care să-l facă pe cel care se trezește să zâmbească înainte de cafea.
Mai jos ai 23 de idei sub 50 de lei, împărțite pe cine ce găsește în ghetuță dimineață.</p>
""",
        "test_titlu": "Pentru cine pregătești ghetuța?",
        "sectiuni": [
            {
                "id": "copii",
                "titlu": "Pentru copilul care verifică ghetuța la 6 dimineața",
                "subtitlu": "Și care a lustruit ghetuța pentru prima și ultima dată anul ăsta.",
                "intro": "<p>Pentru copii, regula e simplă: <strong>să facă ceva</strong>. Să lumineze, să se rotească, "
                         "să se poată construi. O jucărie care doar „stă” pierde în fața ambalajului în maximum 4 minute.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "3681"), "nume": "Lună magică fosforescentă pentru camera copilului",
                     "text": "O lună care strălucește pe tavan. Ziua e decor, seara e motivul pentru care merge de bunăvoie la culcare. "
                     "(Rezultatele pot varia. Dar merită încercat.)"},
                    {"feed": ("Mindblower.ro", "3679"), "nume": "Cub magic infinit „Galaxii”, puzzle 3D",
                     "text": "Un cub care se pliază la nesfârșit. Ține mâinile ocupate în mașină, la bunici și la masa de Crăciun, "
                     "când adulții vorbesc despre prețul la gaze."},
                    {"feed": ("Giftspot.ro", "124128"), "nume": "Mini lampă în formă de cățel",
                     "text": "Pentru copilul care vrea un cățel. Nu e același lucru, dar nici nu trebuie plimbat la 7 dimineața."},
                    {"feed": ("Giftspot.ro", "16487"), "nume": "Set creativ origami",
                     "text": "Hârtie colorată și instrucțiuni: o după-amiază întreagă fără ecrane. Bonus: îți face și ție o broască."},
                ],
            },
            {
                "id": "pentru-ea",
                "titlu": "Pentru ea (și ghetuța ei cu toc)",
                "subtitlu": "Ți-a spus că „nu e nevoie”. Ai înțeles, sperăm, că e nevoie.",
                "intro": "<p>Moș Nicolae e repetiția generală pentru Crăciun. Un cadou mic și bine ales acum îți "
                         "cumpără puncte prețioase pentru 25 decembrie. <em>Strategie, nu romantism. Dar arată a romantism.</em></p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "4552.Pink"), "nume": "Încălzitor de mâini pufos, roz",
                     "text": "Pufos, cald și roz. Practic, i-ai dăruit o îmbrățișare portabilă pentru stația de autobuz."},
                    {"feed": ("Mindblower.ro", "4321"), "nume": "Mască de dormit „Somn de Diva”",
                     "text": "Pentru că orice divă are nevoie de 8 ore de somn. Sau de 10, duminica. Nu judecăm."},
                    {"feed": ("Mindblower.ro", "4559"), "nume": "Cutie muzicală „Merry Christmas”",
                     "text": "Învârți manivela, cântă colinda. E genul de obiect pe care îl păstrează 20 de ani "
                     "și îl scoate în fiecare decembrie."},
                    {"feed": ("Mindblower.ro", "4036"), "nume": "Suport bijuterii „Căprioara albă”",
                     "text": "O căprioară elegantă pe care atârnă inelele și cerceii. Decor de noptieră care, întâmplător, "
                     "pune ordine în bijuterii."},
                    {"feed": ("Mindblower.ro", "3631"), "nume": "Kit de broderie DIY, siluetă de fată",
                     "text": "Pentru cea care a descoperit că lucrul de mână e noul yoga. Totul e în cutie, inclusiv răbdarea (aproape)."},
                ],
            },
            {
                "id": "pentru-el",
                "titlu": "Pentru el, care „nu are nevoie de nimic”",
                "subtitlu": "Are portofelul din 2014 și o brichetă care merge din a treia încercare.",
                "intro": "<p>Bărbații spun că nu vor nimic, apoi folosesc zilnic, cu mândrie, cel mai mic gadget primit. "
                         "Alege <strong>ceva ce încape în buzunar</strong>: va fi cu el peste tot și te va pomeni de fiecare dată.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "706"), "nume": "Wallet Ninja – unealtă cu 18 funcții, cât un card",
                     "text": "Cât un card bancar, cu 18 funcții: șurubelniță, desfăcător, riglă. Va spune „n-o să-l folosesc”, "
                     "apoi îl va folosi a doua zi și se va lăuda."},
                    {"feed": ("Mindblower.ro", "4349"), "nume": "Portofel slim pentru carduri, maro",
                     "text": "Pentru portofelul gros cât o carte de bucate. Subțire, elegant, fără bonuri din 2019."},
                    {"feed": ("Mindblower.ro", "4148"), "nume": "Brichetă electrică cu plasmă",
                     "text": "Se încarcă la USB, nu are flacără, face un arc electric care arată SF. Pentru grătar, lumânări sau doar pentru efect."},
                    {"feed": ("Mindblower.ro", "4252"), "nume": "Pahar de whiskey „Luxury Layers”",
                     "text": "Un pahar frumos face orice băutură să pară mai scumpă. Inclusiv sucul de mere, dacă e duminică dimineața."},
                    {"feed": ("Mindblower.ro", "4597"), "nume": "Set 2 chei multifuncționale „Fulg de nea”",
                     "text": "Arată ca un fulg de nea, ascunde chei, desfăcător și șurubelniță. Cel mai festiv instrument de pe listă."},
                ],
            },
            {
                "id": "colegi",
                "titlu": "Pentru colegi și prieteni (categoria „să râdem un pic”)",
                "subtitlu": "Pentru biroul unde ghetuțele apar misterios pe pervaz.",
                "intro": "<p>La colegi, umorul bate valoarea. Un cadou de 20 de lei care provoacă râsete în open-space "
                         "e mai memorabil decât unul de 50 care pare „cumpărat din obligație”. "
                         "Regula de aur: <strong>glumește cu situația, nu cu persoana.</strong></p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "1388"), "nume": "Hârtie igienică „500 de euro”",
                     "text": "Primul lui milion. Sau, mă rog, primele 200 de foi. Cel mai sigur cadou-glumă din istoria birourilor."},
                    {"feed": ("Mindblower.ro", "4045"), "nume": "Șosete „If you love me, bring me coffee”",
                     "text": "Comunicare non-verbală eficientă. Le poartă la ședința de luni și nimeni nu mai trebuie să întrebe nimic."},
                    {"feed": ("Mindblower.ro", "4067"), "nume": "Pendul pentru indeciși „Alegeri trăsnite”",
                     "text": "Pentru colegul care durează 20 de minute să aleagă unde comandăm prânzul. Problema rezolvată în 3 secunde."},
                    {"feed": ("Mindblower.ro", "4386"), "nume": "Curățător pentru microunde „Angry Mom”",
                     "text": "O mamă furioasă care curăță microundele cu abur. Pentru bucătăria biroului, unde cineva încă încălzește pește."},
                    {"feed": ("Giftspot.ro", "M16079A"), "nume": "Notițe adezive „Câine în cutie”",
                     "text": "Post-it-uri care arată ca un cățel ce iese din cutie. Pentru colega cu 47 de taburi deschise și 12 liste."},
                ],
            },
            {
                "id": "pentru-toti",
                "titlu": "Pentru părinți, bunici și oricine iubește Crăciunul",
                "subtitlu": "Pentru cei care au bradul pregătit din noiembrie și nu-și cer scuze.",
                "intro": "<p>Pentru ei, cadoul de Moș Nicolae e <strong>startul oficial al sărbătorilor</strong>. "
                         "Ceva cald, ceva festiv, ceva care să stea la vedere până după Bobotează.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "4740"), "nume": "Cană termosensibilă „Renul vesel”",
                     "text": "Torni ceaiul fierbinte și apare renul. Magie de bucătărie, garantat să fie arătată tuturor musafirilor."},
                    {"feed": ("Mindblower.ro", "4535"), "nume": "Felicitare de Crăciun 3D „Oraș de poveste”",
                     "text": "O felicitare care se deschide într-un oraș întreg. Bunicile o pun pe bufet și o păstrează mai mult decât pe tine la telefon."},
                    {"feed": ("Mindblower.ro", "3584"), "nume": "Șosete Grinch de Crăciun",
                     "text": "Pentru cel care se plânge de colinde din 1 noiembrie. Ironia e cadoul. Șosetele sunt bonusul."},
                    {"feed": ("Mindblower.ro", "4149"), "nume": "Cană de cafea cu pereți dubli, 150 ml",
                     "text": "Pentru espressoul de dimineață: cafeaua pare că plutește, iar mâna nu se arde. Mică, elegantă, utilă zilnic."},
                ],
            },
        ],
        "sectiuni_utile": [
            {
                "id": "regula-ghetutei",
                "titlu": "Regula ghetuței: cum alegi un cadou care chiar încape",
                "html": """
<p>Pare evident, dar ghetuța are dimensiuni fixe și o lungă istorie de cadouri care „stăteau lângă ea”. Pe scurt:</p>
<ol>
  <li><strong>Lungime sub 25 cm</strong> pentru ghetuța de adult, sub 18 cm pentru copii. Ce depășește, stă rezemat, și se pierde efectul.</li>
  <li><strong>Fără sticlă direct în gheată.</strong> Cănile și paharele merg în cutia lor sau învelite într-un fular. Nimeni nu vrea cioburi la 7 dimineața.</li>
  <li><strong>Umple golurile cu clasicele:</strong> o mandarină, câteva nuci, o ciocolată. Costă 10 lei și transformă cadoul în tradiție.</li>
  <li><strong>Pune cadoul seara de 5 decembrie</strong>, după ce s-a culcat toată lumea. Dacă îl pui pe 6 dimineața, nu e Moș Nicolae, e curier.</li>
</ol>
""",
            },
            {
                "id": "cand-comanzi",
                "titlu": "Până când comanzi ca să ajungă pe 6 decembrie?",
                "html": """
<p>Moș Nicolae cade într-o <strong>duminică</strong> anul acesta, deci seara de 5 decembrie e sâmbătă. Ce înseamnă:</p>
<ul>
  <li><strong>Comandă până luni, 30 noiembrie.</strong> Marți, 1 Decembrie, e zi liberă, iar mulți curieri nu livrează. Plus că e vârful comenzilor de sărbători.</li>
  <li><strong>Miercuri, 2 decembrie</strong>, e ultima zi rezonabilă pentru livrare standard.</li>
  <li><strong>Joi și vineri</strong> alege doar produse „în stoc” cu livrare în 24 de ore și verifică dacă se livrează și sâmbăta.</li>
  <li><strong>Ultima soluție:</strong> ridicare personală sau easybox. Termenul exact e pe pagina fiecărui produs, la livrare.</li>
</ul>
<p>Dacă ai ratat termenul: pune în ghetuță o „scrisoare de la Moș Nicolae” care anunță că cadoul e „reținut la vamă la Polul Nord”. Funcționează la copiii sub 8 ani și la adulții cu simțul umorului.</p>
""",
            },
            {
                "id": "nuieluta",
                "titlu": "Și nuieluța? Ghid de bune maniere",
                "html": """
<p>Tradiția spune că cei care n-au fost cuminți primesc o nuieluță. Câteva reguli moderne:</p>
<ul>
  <li><strong>Copiilor:</strong> nuieluța vine <em>împreună</em> cu cadoul, ca o glumă și un mic „anul viitor mai bine”, niciodată în locul lui.</li>
  <li><strong>Adulților:</strong> o nuieluță cu fundă roșie, lângă cadou, e cea mai bună glumă de 0 lei a lui decembrie.</li>
  <li><strong>Colegilor:</strong> doar dacă știi sigur că râd. În caz de dubiu, mandarina e mereu o alegere neutră.</li>
</ul>
""",
            },
        ],
        "faq": [
            ("Ce se pune în ghetuță de Moș Nicolae?",
             "Tradițional: dulciuri, mandarine, nuci și un cadou mic. Pentru copii, o jucărie sau ceva luminos; pentru adulți, un obiect mic și util "
             "sau amuzant. Important e să încapă în ghetuță."),
            ("Cât costă, în medie, un cadou de Moș Nicolae?",
             "Cele mai multe cadouri de Moș Nicolae sunt simbolice, între 20 și 50 de lei. E un cadou-surpriză, nu un cadou mare: cel mare vine de Crăciun."),
            ("Ce cadou de Moș Nicolae le iau colegilor?",
             "Ceva amuzant și neutru: șosete cu mesaj, notițe adezive haioase, o cană sau hârtia igienică „de lux”. Evită cosmeticele și "
             "glumele despre persoană."),
            ("Până când comand ca să ajungă de Moș Nicolae?",
             "Ideal până pe 30 noiembrie (1 Decembrie e zi liberă), cel târziu pe 2 decembrie. După aceea, alege produse cu livrare în 24 de ore și verifică termenul pe pagina magazinului."),
        ],
        "biletele": [
            "Am verificat lista. Ai fost destul de cuminte. La limită, dar destul. — Moș Nicolae",
            "Ghetuța a fost lustruită? Nu. Primești totuși cadou. Asta e iubire. — M.N.",
            "Nuieluța am lăsat-o acasă anul ăsta. Nu te obișnui. — Moș Nicolae",
            "Pentru cel mai bun coleg: ca să ai ce face în ședințele care puteau fi un e-mail.",
            "Moș Nicolae a zis că meriți ceva mic. Eu am zis că meriți tot. Am negociat la ăsta.",
            "Mandarina e de la Moș Nicolae. Cadoul e de la mine. Pupicul e la cerere.",
            "Știu că ești mare de-acum. Dar Moș Nicolae nu verifică buletinul.",
            "Instrucțiuni: zâmbește, mănâncă mandarina, nu spune nimănui că ai primit înaintea lor.",
            "Pentru mama, care punea dulciuri în ghetuța mea și se prefăcea surprinsă. Acum e rândul meu.",
            "Avans pentru Crăciun. Restul vine pe 25, dacă te porți frumos până atunci.",
        ],
        "manual": {},
        "emag": ("Mai multe idei de Moș Nicolae pe eMAG", "https://l.profitshare.ro/l/17585460"),
}


GHID_SECRET_SANTA = {
        "slug": "cadouri-secret-santa-sub-50-lei",
        "titlu": "Cadouri de Secret Santa sub 50 de lei (pentru colegul pe care abia îl știi)",
        "titlu_scurt": "Cadouri de Secret Santa sub 50 lei",
        "titlu_seo": "Cadouri Secret Santa sub 50 lei – 21 de idei pentru colegi",
        "descriere": "Idei de cadouri de Secret Santa sub 50 de lei pentru colegi: pentru cel pe care nu-l cunoști, "
                     "dependentul de cafea, glumețul biroului și fanul Crăciunului. Plus regulile nescrise și ce să nu iei.",
        "publicat": "2026-11-29",
        "eticheta": "Secret Santa",
        "pret_max": 50,
        "intro": """
<p>Ai tras un bilețel. Pe bilețel e un nume. Numele aparține cuiva cu care ai vorbit exact de două ori:
o dată despre imprimantă și o dată în lift, despre vreme. Bugetul: 50 de lei. Termenul: „până la petrecere”.</p>
<p>Respiră. <strong>Secret Santa nu e despre cadoul perfect, e despre cadoul care nu e penibil.</strong>
Ceva util, puțin amuzant și imposibil de luat ca pe o aluzie. Mai jos ai 21 de idei sub 50 de lei,
împărțite pe tipul de coleg care ți-a ieșit.</p>
""",
        "test_titlu": "Pe cine ai tras la Secret Santa?",
        "sectiuni": [
            {
                "id": "nu-il-cunosti",
                "titlu": "Colegul pe care nu-l cunoști deloc",
                "subtitlu": "Știi doar cum îl cheamă. Și nici asta sigur.",
                "intro": "<p>Când nu știi nimic despre persoană, alegi <strong>ceva ce folosește oricine, zilnic</strong>. "
                         "Fără mărimi, fără gusturi, fără riscuri. Plictisitor? Puțin. Dar nimeni n-a fost vreodată supărat pe o cană bună.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "4151"), "nume": "Cană de cafea cu pereți dubli, 350 ml",
                     "text": "Cafeaua pare că plutește, iar cana nu frige mâna. Arată de trei ori mai scump decât e și se folosește din prima dimineață."},
                    {"feed": ("Mindblower.ro", "4552.Grey"), "nume": "Încălzitor de mâini pufos, gri",
                     "text": "Pentru biroul unde caloriferul e mereu „pe la 2”. Neutru, moale și util până în martie."},
                    {"feed": ("Mindblower.ro", "4147"), "nume": "Mini lanternă reîncărcabilă",
                     "text": "Mică, puternică, se încarcă la USB. Genul de obiect pe care nu-l cumperi singur, dar îl folosești des."},
                    {"feed": ("Mindblower.ro", "4568"), "nume": "Calendar-puzzle 3D din lemn",
                     "text": "Îl asamblezi o dată, apoi îl schimbi zilnic pe birou. Decor, joc și calendar într-unul. Pasul sigur pentru oricine."},
                ],
            },
            {
                "id": "cafea",
                "titlu": "Colegul care trăiește pe cafea",
                "subtitlu": "Recunoști tipul: a treia cafea până la 10, cu fața de „nu-mi vorbi încă”.",
                "intro": "<p>Cel mai ușor de rezolvat. <strong>Orice îi face cafeaua mai bună sau mai amuzantă e un câștig sigur.</strong></p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "3643"), "nume": "Șosete „If you love me, bring me coffee”",
                     "text": "Comunicare clară, fără cuvinte. Le poartă la ședința de luni, iar cineva va înțelege mesajul."},
                    {"feed": ("Mindblower.ro", "4155"), "nume": "Pahar de cafea cu pereți dubli, 350 ml",
                     "text": "Pentru cafeaua luată la pachet de acasă. Ține cald, nu frige degetele și arată elegant pe orice birou."},
                    {"feed": ("Mindblower.ro", "4162"), "nume": "Pahar cu pereți dubli „Black Cat”",
                     "text": "O pisică neagră care „stă” în pahar. Pentru colegul care e mai degrabă om de pisici decât de oameni."},
                    {"feed": ("Mindblower.ro", "4293"), "nume": "Cană de Crăciun din sticlă transparentă",
                     "text": "Cafea, ceai sau ciocolată caldă, cu brăduți. Face din pauza de cafea un mic moment de sărbătoare."},
                ],
            },
            {
                "id": "glumetul",
                "titlu": "Glumețul biroului",
                "subtitlu": "Cel care trimite meme-uri pe grupul echipei la 23:47.",
                "intro": "<p>Aici ai voie să te distrezi. Regula de aur rămâne: <strong>râzi cu situația, nu cu persoana.</strong> "
                         "Un cadou-glumă bun e cel pe care îl arată tuturor, nu cel pe care îl ascunde în sertar.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "4911"), "nume": "Set 3 boluri „Ctrl, Alt, Del”",
                     "text": "Trei boluri ca tastele de restart. Pentru colegul de la IT sau pentru oricine are nevoie de un reset după ședințe."},
                    {"feed": ("Mindblower.ro", "4069"), "nume": "Magic 8 Ball, mingea adevărului",
                     "text": "Întrebi, scuturi, primești răspunsul. Mai rapid decât un e-mail către șef și, sincer, la fel de precis."},
                    {"feed": ("Giftspot.ro", "GR450073"), "nume": "Gumă de șters „Dictator”",
                     "text": "Șterge greșelile cu autoritate. Ideală pentru colegul care corectează tot. Sau pentru cel care ar trebui."},
                    {"feed": ("Mindblower.ro", "4011"), "nume": "Pușculiță „lingou de aur”",
                     "text": "Pentru economiile pentru vacanță. Sau pentru banii de la Secret Santa de anul viitor. Strălucește pe birou."},
                    {"feed": ("Mindblower.ro", "4068"), "nume": "Breloc spinner „Now I'm going to…”",
                     "text": "Îl învârți și află ce urmează: muncă, cafea sau somn. Decizia zilei, delegată unui breloc."},
                ],
            },
            {
                "id": "fanul-craciunului",
                "titlu": "Fanul Crăciunului",
                "subtitlu": "A pus bradul pe 15 noiembrie și are playlist de colinde din octombrie.",
                "intro": "<p>Pentru el nu există „prea festiv”. <strong>Mergi pe tema sărbătorilor</strong> și ai câștigat din start.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "3586"), "nume": "Șosete „Watching Christmas Movies”",
                     "text": "Uniforma oficială pentru maratonul de filme de Crăciun. Cel mai ieftin cadou de pe listă și unul dintre cele mai purtate."},
                    {"feed": ("Mindblower.ro", "4767"), "nume": "Breloc-cheie multifuncțional „Fulg de nea”",
                     "text": "Arată ca un fulg de nea, ascunde un desfăcător și o șurubelniță. Festiv tot anul, util tot anul."},
                    {"feed": ("Mindblower.ro", "4537"), "nume": "Felicitare 3D „Cerbul și pădurea fermecată”",
                     "text": "Se deschide într-o pădure întreagă, cu cerb. Merge singură sau pe lângă un cadou mic. Ajunge pe birou, nu în coș."},
                    {"feed": ("Mindblower.ro", "4557"), "nume": "Set 6 brățări de Crăciun",
                     "text": "Șase brățări festive. Le poartă la petrecere și le împarte, la nevoie, cu restul biroului."},
                ],
            },
            {
                "id": "birou",
                "titlu": "Colegul cu biroul perfect organizat",
                "subtitlu": "Are dosare pe culori, iar capsatorul lui nu dispare niciodată.",
                "intro": "<p>Omul ordinii apreciază <strong>obiectele de birou care arată bine</strong>. "
                         "Nu-i lua „încă un pix”. Ia-i pixul de care o să vorbească tot etajul.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "4898"), "nume": "Suport de birou metalic, rose gold",
                     "text": "Pixuri, foarfecă, rigla, totul la locul lui. Arată ca din revista de amenajări, nu ca din magazinul de papetărie."},
                    {"feed": ("Giftspot.ro", "M16094A"), "nume": "Separatoare autoadezive pentru foi „Pisici”",
                     "text": "Semne de carte care arată ca niște pisici ieșind din pagini. Funcționale, dar și imposibil să nu zâmbești când le vezi."},
                    {"feed": ("Giftspot.ro", "SKDRUMPEN1"), "nume": "Set 2 pixuri „bețe de tobe”",
                     "text": "Scrie cu ele, apoi cântă la tobe pe marginea biroului în timpul call-urilor lungi. Doar cu camera oprită."},
                    {"feed": ("Mindblower.ro", "4134"), "nume": "Cutie de prânz portabilă, cu compartimente",
                     "text": "Pentru colegul care își aduce mâncarea de acasă în caserole asortate. Acum le poate asorta și pe compartimente."},
                ],
            },
        ],
        "sectiuni_utile": [
            {
                "id": "reguli",
                "titlu": "Regulile nescrise ale Secret Santa",
                "html": """
<p>Nimeni nu le spune cu voce tare, dar toată lumea le știe. Pe scurt:</p>
<ol>
  <li><strong>Bugetul e sfânt.</strong> Nici mult sub (pare că nu-ți pasă), nici mult peste (îi pui pe ceilalți într-o situație jenantă).</li>
  <li><strong>Nimic personal.</strong> Fără parfum, haine pe mărimi, cosmetice sau produse „de slăbit”. Orice poate fi citit ca o aluzie, va fi citit ca o aluzie.</li>
  <li><strong>Alcoolul doar dacă știi sigur.</strong> Un pahar de whisky e o idee bună doar dacă știi că persoana bea whisky.</li>
  <li><strong>Ambalează-l.</strong> Un cadou de 30 de lei bine ambalat arată ca unul de 60. Hârtie, fundă, gata.</li>
  <li><strong>Păstrează secretul.</strong> Nu întreba prin birou „ce-i place lui Andrei?”. Toată lumea va ști că tu l-ai tras pe Andrei.</li>
</ol>
""",
            },
            {
                "id": "ce-sa-nu-iei",
                "titlu": "Ce să NU iei (chiar dacă e la reducere)",
                "html": """
<ul>
  <li><strong>Lumânări parfumate „la întâmplare”.</strong> Au devenit cadoul pe care îl dai când n-ai avut timp. Și se vede.</li>
  <li><strong>Cana cu „Cel mai bun coleg”.</strong> E drăguță prima dată. A cincea cană de acest fel nu mai e.</li>
  <li><strong>Dulciuri simple.</strong> Doar ca bonus, pe lângă cadou. Singure par cumpărate din benzinărie în drum spre birou.</li>
  <li><strong>Cadouri-glumă cu subînțeles.</strong> Tot ce ține de vârstă, greutate, chelie sau viața personală. Râde doar cel care l-a cumpărat.</li>
</ul>
""",
            },
            {
                "id": "organizare",
                "titlu": "Tu organizezi? Cum faci tragerea fără bătăi de cap",
                "html": """
<ol>
  <li><strong>Stabilește bugetul și data de la început,</strong> în scris, pe grupul echipei. 50 de lei e bugetul cel mai comun.</li>
  <li><strong>Tragerea:</strong> bilețele într-un bol, la cafea, sau un generator online de Secret Santa, care trimite fiecăruia numele pe e-mail. Varianta online e bună dacă lucrați și de acasă.</li>
  <li><strong>Regula „mi-am tras numele”:</strong> se pune bilețelul înapoi și se trage din nou. Simplu.</li>
  <li><strong>Lista de dorințe (opțional):</strong> fiecare scrie 2–3 lucruri care i-ar plăcea. Salvează pe cei care au tras un coleg nou.</li>
</ol>
""",
            },
            {
                "id": "cand-comanzi",
                "titlu": "Până când comanzi?",
                "html": """
<p>Majoritatea petrecerilor de Crăciun cu Secret Santa sunt în a doua și a treia săptămână din decembrie. Ca să nu alergi în ultima zi:</p>
<ul>
  <li><strong>Comandă cu cel puțin 5 zile lucrătoare înainte</strong> de petrecere. În decembrie, curierii au cel mai mult de lucru din tot anul.</li>
  <li><strong>Atenție la transport:</strong> la multe magazine, comenzile mici au transport scump (la Mindblower, sub 60 de lei transportul e 25 de lei). Ia 2–3 cadouri odată (Secret Santa + Moș Nicolae + ceva pentru tine) și treci de prag.</li>
  <li>Termenul exact de livrare e pe pagina fiecărui produs, în magazin.</li>
</ul>
""",
            },
        ],
        "faq": [
            ("Care e bugetul obișnuit la Secret Santa?",
             "În România, cel mai des se stabilește un buget de 50 de lei. La echipele mai mici sau între prieteni apare și 100 de lei. Important e ca toată lumea să respecte același buget."),
            ("Ce cadou de Secret Santa iau unui coleg pe care nu-l cunosc?",
             "Ceva util, folosit zilnic și fără mărime: o cană sau un pahar de cafea bun, un încălzitor de mâini, o lanternă mică sau un obiect de birou frumos."),
            ("Ce nu e potrivit la Secret Santa la birou?",
             "Parfumul, cosmeticele, hainele pe mărimi și glumele despre vârstă, greutate sau viața personală. Alcoolul doar dacă știi sigur că persoanei îi place."),
            ("Ce fac dacă l-am tras pe șef?",
             "Respiri și alegi din categoria „colegul pe care nu-l cunoști”: ceva elegant și util, fără glume. Un pahar de cafea cu pereți dubli sau un suport de birou frumos nu dau greș."),
        ],
        "biletele": [
            "Nu-ți spun cine sunt. Îți spun doar că ai fost un coleg pe cinste anul ăsta.",
            "Pentru ședințele care puteau fi un e-mail. Rezistă. — Secret Santa",
            "Am întrebat prin birou ce-ți place. Glumesc, n-am întrebat pe nimeni. Sper că am ghicit.",
            "Cadou oficial de supraviețuire pentru decembrie. Folosește-l cu încredere.",
            "Dacă nu-ți place, ți-l schimb. Doar că trebuie să afli întâi cine sunt.",
            "Pentru cafeaua de la 9, de la 11 și de la 15. Nu judec.",
            "Ho-ho-ho din partea cuiva care stă mai aproape decât crezi.",
            "Mulțumesc că n-ai furat niciodată pixul meu. Sau cel puțin nu te-am prins.",
            "Bugetul a fost 50 de lei. Simpatia, nelimitată.",
            "Anul viitor tragem din nou. Până atunci, ăsta e de la mine. Cine-o fi „mine”…",
        ],
        "manual": {},
        "emag": ("Mai multe idei de Secret Santa pe eMAG", "https://l.profitshare.ro/l/17585461"),
}



GHID_EL = {'slug': 'cadouri-craciun-barbati-sub-100-lei',
 'titlu': 'Cadouri de Crăciun pentru bărbați sub 100 de lei (pentru iubitul, soțul sau tatăl care „nu vrea nimic”)',
 'titlu_scurt': 'Cadouri de Crăciun pentru bărbați sub 100 lei',
 'titlu_seo': 'Cadouri de Crăciun pentru bărbați sub 100 lei – 22 de idei ieftine pentru iubit, soț sau tată',
 'descriere': 'Cadouri de Crăciun ieftine pentru bărbați, sub 100 de lei: idei pentru iubit, soț, tată sau frate. Gadgeturi utile, '
              'pahare de whiskey, accesorii de grătar, tehnologie și cadouri amuzante, cu prețurile de azi.',
 'publicat': '2026-12-03',
 'eticheta': 'Pentru bărbați',
 'pret_max': 100,
 'intro': '\n'
          '<p>L-ai întrebat ce își dorește de Crăciun. A ridicat din umeri și a zis „nimic, am tot ce-mi trebuie”.\n'
          'Apoi a continuat să folosească portofelul rupt din 2015 și să deschidă berea cu bricheta.</p>\n'
          '<p><strong>Bărbații nu „nu vor nimic”. Bărbații nu știu ce vor până nu primesc.</strong> Secretul e să alegi\n'
          'ceva ce va folosi zilnic sau ceva ce poate arăta prietenilor cu mândrie. Mai jos ai 22 de idei sub 100 de lei,\n'
          'împărțite pe tipul de bărbat pe care îl ai acasă.</p>\n',
 'test_titlu': 'Ce fel de bărbat e el?',
 'sectiuni': [{'id': 'practic',
               'titlu': 'Pentru cel practic, care repară tot cu bandă adezivă',
               'subtitlu': 'Are o cutie cu „chestii care s-ar putea să-mi trebuiască” și nu aruncă nimic.',
               'intro': '<p>Pentru el, un cadou e bun dacă <strong>rezolvă o problemă</strong>. Nu trebuie să fie frumos, trebuie să '
                        'meargă. (Dacă e și frumos, cu atât mai bine. Dar nu-i spune asta.)</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Funealta-multifunctionala-ciocan-12-in-1.html'),
                            'nume': 'Unealtă multifuncțională ciocan 12 în 1',
                            'text': 'Ciocan, clește, cuțit, șurubelnițe, totul într-o singură unealtă. Va spune că are deja trusă de '
                                    'scule. Pe asta o va folosi.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Flanterna-multifunctionala-de-supravietuire.html'),
                            'nume': 'Lanternă multifuncțională de supraviețuire',
                            'text': 'Pentru portbagaj, cort sau pana de curent de la bloc. Bărbații adoră să fie pregătiți pentru '
                                    'apocalipsă.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fportofel-carbon-din-piele-ecologica-protectie-rfid.html'),
                            'nume': 'Portofel cu protecție RFID',
                            'text': 'Pentru portofelul gros cât o carte de bucate. Bonus: protejează cardurile contactless de cititoarele '
                                    '„curioase”.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fportofel-carduri-rfid-xl.html'),
                            'nume': 'Portofel compact pentru 14 carduri',
                            'text': 'Pentru cel care are card de fidelitate de la toate benzinăriile din țară. Acum încap toate, '
                                    'organizat.'}]},
              {'id': 'whiskey',
               'titlu': 'Pentru cel care își toarnă un whiskey vineri seara',
               'subtitlu': 'Spune „doar un deget”. Are degete mari.',
               'intro': '<p>Accesoriile de băut sunt cel mai sigur cadou pentru el: <strong>le folosește, le arată musafirilor și se simte '
                        'un pic James Bond</strong>. Chiar dacă bea suc de mere.</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fcuburi-de-granit-pentru-whiskey.html'),
                            'nume': 'Set 9 cuburi de piatră pentru whiskey',
                            'text': 'Răcesc băutura fără să o dilueze. Le ții în congelator și scoți „gheața” care nu se topește '
                                    'niciodată.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fset-4-pahare-whiskey-rotating-vertical.html'),
                            'nume': 'Set 4 pahare de whiskey care se rotesc',
                            'text': 'Pahare care se învârt pe masă ca un titirez. Nu știm de ce e atât de satisfăcător, dar e.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fpahar-whiskey-cu-suport-trabuc.html'),
                            'nume': 'Pahar de whiskey cu suport pentru trabuc',
                            'text': 'Pentru momentele „mă simt ca într-un film cu mafioți”. Funcționează și fără trabuc.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fset-2-pahare-whiskey-costumul-lui-mos-craciun.html'),
                            'nume': 'Set 2 pahare de whiskey „costumul lui Moș Crăciun”',
                            'text': 'Cel mai festiv mod de a bea un pahar în seara de Ajun. Moș Crăciun ar aproba.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fcarti-de-joc-aurite.html'),
                            'nume': 'Cărți de joc placate cu aur, în cutie de lemn',
                            'text': 'Pentru jocul de poker cu băieții. Pierde la fel de mult, dar cu mult mai mult stil.'}]},
              {'id': 'gratar',
               'titlu': 'Pentru maestrul grătarului',
               'subtitlu': 'Iarna e doar o pauză între două grătare.',
               'intro': '<p>Dacă are o părere fermă despre cărbune versus brichete, ai găsit categoria. <strong>Ustensilele de grătar se '
                        'strică, se pierd și se „împrumută” la vecini</strong>, deci un set nou e mereu binevenit.</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fset-gratar-7-ustensile-cu-husa-textila.html'),
                            'nume': 'Set ustensile pentru grătar, 7 piese, cu husă',
                            'text': 'Clește, spatulă, furculiță și restul, într-o husă care se închide. Gata cu căutatul spatulei prin '
                                    'sertare în iulie.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fsort-bbq-soldatul-gratarului.html'),
                            'nume': 'Șorț de grătar „Soldatul grătarului”',
                            'text': 'Uniforma oficială a celui care stă lângă grătar și dă sfaturi. Protejează și tricoul, nu doar '
                                    'reputația.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fsort-de-bucatarie-amuzant-king-of-the-grill.html'),
                            'nume': 'Șorț amuzant „King of the Grill”',
                            'text': 'Pentru regele grătarului, coroana nu e suficientă. Are nevoie și de șorț.'},
                           {'feed': ('3gifts.ro',
                                     'https://event.2performant.com/events/click?ad_type=product_store&unique=aqRmblpBUOPJ&aff_code=3dece1a07&campaign_unique=d7287555a'),
                            'nume': 'Centură pentru beri cu desfăcător',
                            'text': 'Mâinile libere pentru clește, berea la brâu. Inginerie aplicată.'}]},
              {'id': 'tehnologie',
               'titlu': 'Pentru gamer și pasionatul de gadgeturi',
               'subtitlu': 'Are mai multe cabluri decât șosete. Și le știe pe toate pe nume.',
               'intro': '<p>Aici regula e simplă: <strong>orice se încarcă la USB și luminează are șanse mari</strong>. Nu-ți face griji '
                        'că nu înțelegi ce face. El va înțelege și îți va explica. De două ori.</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fcasti-wireless-in-ear-cu-afisaj-led-s42.html'),
                            'nume': 'Căști wireless Bluetooth cu afișaj LED',
                            'text': 'Căști fără fir cu ecran care arată bateria. Pentru sală, autobuz sau „lasă-mă, joc”.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fbricheta-gamer-retro-cu-incarcare-usb.html'),
                            'nume': 'Brichetă retro de gamer, cu încărcare USB',
                            'text': "Arată ca un controller de consolă și se încarcă la USB. Nostalgie anilor '90 în buzunar."},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fincarcator-wireless-mouse-pad.html'),
                            'nume': 'Mouse pad cu încărcare wireless',
                            'text': 'Pui telefonul pe mouse pad și se încarcă. Un cablu mai puțin pe birou, o ceartă mai puțin acasă.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fbig-enter-tasta-antistres.html'),
                            'nume': 'Tasta „Big Enter” antistres',
                            'text': 'Un buton Enter uriaș, care chiar funcționează. Pentru e-mailurile trimise cu satisfacție maximă.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fceas-led-cu-incarcare-wireless.html'),
                            'nume': 'Ceas LED cu încărcare wireless',
                            'text': 'Ceas de noptieră care încarcă și telefonul. Dimineața nu mai are scuza „mi s-a descărcat alarma”.'}]},
              {'id': 'amuzant',
               'titlu': 'Cadouri amuzante de Crăciun pentru bărbați',
               'subtitlu': 'Pentru cel care râde la propriile glume. Cineva trebuie să o facă.',
               'intro': '<p>Un cadou amuzant e perfect pentru frate, prieten sau iubitul care deja are tot. Regula: <strong>glumește cu '
                        'Crăciunul, nu cu el</strong>.</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Flenjerie-amuzanta-de-craciun-pentru-barbati.html'),
                            'nume': 'Lenjerie amuzantă de Crăciun pentru bărbați',
                            'text': 'Cadoul pe care îl deschide în fața familiei și se înroșește. Recomandăm deschiderea în privat.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fset-3-perechi-sosete-amuzante-hamburger.html'),
                            'nume': 'Set 3 perechi de șosete „hamburger”',
                            'text': 'Vin împachetate ca un hamburger. Nimeni nu a fost vreodată trist primind un hamburger.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fjoc-de-baut-mini-golf.html'),
                            'nume': 'Joc de petrecere mini golf cu shoturi',
                            'text': 'Pentru seara cu prietenii de după Crăciun, când toată lumea a mâncat prea mult ca să mai danseze.'},
                           {'feed': ('3gifts.ro',
                                     'https://event.2performant.com/events/click?ad_type=product_store&unique=3267d919b&aff_code=3dece1a07&campaign_unique=d7287555a'),
                            'nume': 'Halbă de bere cu sonerie',
                            'text': 'Sună clopoțelul, vine berea. În teorie. În practică, depinde de cine e în bucătărie.'}]}],
 'sectiuni_utile': [{'id': 'cum-alegi',
                     'titlu': 'Cum alegi un cadou pentru el, în 3 întrebări',
                     'html': '\n'
                             '<ol>\n'
                             '  <li><strong>Ce folosește zilnic și e vechi sau stricat?</strong> Portofelul, căștile, cana de cafea. Un '
                             'înlocuitor mai bun e cel mai sigur cadou.</li>\n'
                             '  <li><strong>Ce face în timpul liber?</strong> Grătar, jocuri, whiskey cu prietenii, mașină. Alege un '
                             'accesoriu pentru pasiunea lui, nu pentru a ta.</li>\n'
                             '  <li><strong>Îi place să râdă de el însuși?</strong> Dacă da, un cadou amuzant e perfect. Dacă nu, rămâi la '
                             'cele practice. Sigur.</li>\n'
                             '</ol>\n'},
                    {'id': 'cand-comanzi',
                     'titlu': 'Până când comanzi ca să ajungă de Crăciun?',
                     'html': '\n'
                             '<p>Fiecare magazin are propriile termene, scrise pe pagina produsului, la livrare. Ca regulă de bun-simț:\n'
                             '<strong>comandă până pe 15–18 decembrie</strong> pentru livrare prin curier, iar după 20 decembrie alege\n'
                             'produsele marcate „în stoc” cu livrare în 24–48 de ore. Pentru produsele personalizate, mai devreme e mai '
                             'bine.</p>\n'}],
 'faq': [('Ce cadou de Crăciun pentru iubit să aleg sub 100 de lei?',
          'Ceva ce folosește zilnic (un portofel slim, căști wireless, un ceas cu încărcare wireless) sau ceva legat de pasiunea lui: '
          'pahare de whiskey, ustensile de grătar, accesorii de gaming.'),
         ('Ce cadou de Crăciun îi iau tatălui?',
          'Taților le plac cadourile practice: o unealtă multifuncțională, o lanternă bună, un set de grătar sau pahare de whiskey. Dacă '
          'are simțul umorului, adaugă un mic cadou amuzant.'),
         ('Ce să nu-i iei unui bărbat de Crăciun?',
          'Parfum ales la întâmplare, haine fără să știi mărimea și „ceva pentru casă” care e de fapt pentru tine. Și orice care sugerează '
          'că ar trebui să slăbească.'),
         ('Până când comand ca să ajungă de Crăciun?',
          'Ideal până pe 15–18 decembrie pentru livrare prin curier. După 20 decembrie, alege produse în stoc cu livrare în 24–48 de ore '
          'și verifică termenul pe pagina magazinului.')],
 'biletele': ['Ai zis că nu vrei nimic. Am ignorat. Cu drag.',
              'Pentru bărbatul care repară tot. Acum ai cu ce.',
              'Moș Crăciun a zis că ai fost cuminte. Eu am zis că exagerează. Am negociat la ăsta.',
              'Ca să nu mai deschizi berea cu bricheta. Te rog.',
              'Pentru cel mai bun tată: a fost greu să găsesc ceva la fel de bun ca glumele tale. Glumesc.',
              'Instrucțiuni: deschide, zâmbește, spune „nu trebuia”. Apoi folosește-l zilnic.',
              'Pentru frate-meu, care mi-a stricat jucăriile în 1998. Te-am iertat. Aproape.',
              'Un mic cadou pentru omul care face grătarul, duce gunoiul și găsește telecomanda.'],
 'manual': {},
 'emag': ('Mai multe idei pentru el pe eMAG', 'https://l.profitshare.ro/l/17585458')}


# Ghid fara sezon (tot anul) – aceleasi produse ca ghidul de Craciun pentru barbati, fara cele tematice de Craciun
import copy as _copy
GHID_EL_AN = _copy.deepcopy(GHID_EL)
GHID_EL_AN.update({
 'slug': 'cadouri-pentru-el-sub-100-lei',
 'titlu': 'Cadouri pentru el sub 100 de lei (pentru iubitul, soțul sau tatăl care „are tot”)',
 'titlu_scurt': 'Cadouri pentru el sub 100 lei',
 'titlu_seo': 'Cadouri pentru el sub 100 lei – 20 de idei ieftine pentru iubit, soț, tată sau prieten',
 'descriere': 'Cadouri ieftine pentru bărbați, sub 100 de lei: idei pentru iubit, soț, tată, frate sau prieten, de ziua lui, '
              'la aniversare sau fără motiv. Gadgeturi utile, accesorii de whiskey și grătar, tehnologie și cadouri amuzante, cu prețurile de azi.',
 'publicat': '2026-12-04',
 'intro': '\n'
          '<p>L-ai întrebat ce își dorește de ziua lui. A ridicat din umeri și a zis „nimic, am tot ce-mi trebuie”.\n'
          'Apoi a continuat să folosească portofelul rupt din 2015 și să deschidă berea cu bricheta.</p>\n'
          '<p><strong>Bărbații nu „nu vor nimic”. Bărbații nu știu ce vor până nu primesc.</strong> Secretul e să alegi\n'
          'ceva ce va folosi zilnic sau ceva ce poate arăta prietenilor cu mândrie. Mai jos ai 20 de idei sub 100 de lei,\n'
          'împărțite pe tipul de bărbat pe care îl ai acasă, bune pentru zi de naștere, aniversare, Ziua Tatălui sau o surpriză fără motiv.</p>\n',
})
for _s in GHID_EL_AN['sectiuni']:
    _s['produse'] = [x for x in _s['produse'] if 'raciun' not in x['nume'] and 'raciun' not in x['feed'][1]]
    if _s['id'] == 'gratar':
        _s['subtitlu'] = 'Pentru el, orice weekend cu soare e un motiv de grătar.'
    if _s['id'] == 'amuzant':
        _s['titlu'] = 'Cadouri amuzante pentru bărbați'
        _s['intro'] = ('<p>Un cadou amuzant e perfect pentru frate, prieten sau iubitul care deja are tot. Regula: <strong>glumește cu '
                       'situația, nu cu el</strong>. Nimeni nu vrea un cadou care îi amintește de burtă sau de chelie.</p>')
    for _x in _s['produse']:
        if _x['nume'].startswith('Joc de petrecere mini golf'):
            _x['text'] = 'Pentru seara cu prietenii, când toată lumea a mâncat prea mult ca să mai danseze.'
GHID_EL_AN['sectiuni_utile'] = [
 GHID_EL['sectiuni_utile'][0],
 {'id': 'pe-ocazii', 'titlu': 'Ce cadou alegi, în funcție de ocazie',
  'html': '\n<ul>\n'
          '  <li><strong>De ziua lui:</strong> ceva legat de pasiunea lui (whiskey, grătar, jocuri). Arată că îl cunoști, nu doar că ai ținut minte data.</li>\n'
          '  <li><strong>Aniversare de cuplu:</strong> ceva ce folosește zilnic și îți amintește de tine: un portofel nou, căști, un ceas de noptieră.</li>\n'
          '  <li><strong>Ziua Tatălui sau pentru socru:</strong> cadouri practice, care rezolvă o problemă: unealtă multifuncțională, lanternă, set de grătar.</li>\n'
          '  <li><strong>Pentru un coleg sau prieten:</strong> un cadou amuzant sub 50 de lei. Dacă râde, ai câștigat.</li>\n'
          '  <li><strong>Fără motiv:</strong> cel mai frumos tip de cadou. Orice din lista de mai sus, cu un bilețel scris de mână.</li>\n'
          '</ul>\n'},
 {'id': 'greseli', 'titlu': '5 greșeli la cadourile pentru bărbați',
  'html': '\n<ol>\n'
          '  <li><strong>Parfumul ales la întâmplare.</strong> Mirosul e personal. Dacă nu știi exact ce folosește, sari peste.</li>\n'
          '  <li><strong>Haine fără să știi mărimea.</strong> Se termină cu un drum la retur și un „mulțumesc” forțat.</li>\n'
          '  <li><strong>Un cadou „pentru casă” care e de fapt pentru tine.</strong> El vede asta imediat.</li>\n'
          '  <li><strong>Ceva care sugerează că trebuie să se schimbe:</strong> abonament la sală, carte despre productivitate.</li>\n'
          '  <li><strong>Prețul mare ca scuză.</strong> Un cadou de 50 de lei ales cu grijă bate unul de 300 de lei luat în grabă.</li>\n'
          '</ol>\n'},
 {'id': 'livrare', 'titlu': 'În cât timp ajunge cadoul?',
  'html': '\n<p>Majoritatea magazinelor din listă livrează prin curier în <strong>1–3 zile lucrătoare</strong>. Termenul exact e scris\n'
          'pe pagina fiecărui produs. Dacă ai o dată fixă (o zi de naștere, o aniversare), comandă cu cel puțin o săptămână înainte\n'
          'și alege produsele marcate „în stoc”.</p>\n'},
]
GHID_EL_AN['faq'] = [
 ('Ce cadou pentru iubit să aleg sub 100 de lei?',
  'Ceva ce folosește zilnic (un portofel slim, căști wireless, un ceas cu încărcare wireless) sau ceva legat de pasiunea lui: '
  'pahare de whiskey, ustensile de grătar, accesorii de gaming.'),
 ('Ce cadou îi iau tatălui de ziua lui?',
  'Taților le plac cadourile practice: o unealtă multifuncțională, o lanternă bună, un set de grătar sau pahare de whiskey. Dacă '
  'are simțul umorului, adaugă un mic cadou amuzant.'),
 ('Ce cadou ieftin pentru un bărbat care are tot?',
  'Alege ceva ce nu și-ar cumpăra singur, dar ar folosi: cuburi de piatră pentru whiskey, un mouse pad cu încărcare wireless sau '
  'un cadou amuzant, cum ar fi halba de bere cu sonerie.'),
 ('Ce să nu-i iei unui bărbat cadou?',
  'Parfum ales la întâmplare, haine fără să știi mărimea și „ceva pentru casă” care e de fapt pentru tine. Și orice care sugerează '
  'că ar trebui să slăbească.'),
 ('Prețurile din ghid sunt actuale?',
  'Da. Prețurile se actualizează zilnic din magazinele partenere, iar produsele care nu mai sunt pe stoc dispar automat din listă.'),
]
GHID_EL_AN['biletele'] = [
 'Ai zis că nu vrei nimic. Am ignorat. Cu drag.',
 'Pentru bărbatul care repară tot. Acum ai cu ce.',
 'Ca să nu mai deschizi berea cu bricheta. Te rog.',
 'Pentru cel mai bun tată: a fost greu să găsesc ceva la fel de bun ca glumele tale. Glumesc.',
 'Instrucțiuni: deschide, zâmbește, spune „nu trebuia”. Apoi folosește-l zilnic.',
 'Pentru frate-meu, care mi-a stricat jucăriile în 1998. Te-am iertat. Aproape.',
 'Un mic cadou pentru omul care face grătarul, duce gunoiul și găsește telecomanda.',
 'La mulți ani! Încă un an în care eu am dreptate și tu te prefaci că nu.',
]


GHID_COPII = {'slug': 'cadouri-craciun-copii-sub-100-lei',
 'titlu': 'Cadouri de Crăciun pentru copii sub 100 de lei (care nu ajung sub pat după o oră)',
 'titlu_scurt': 'Cadouri de Crăciun pentru copii sub 100 lei',
 'titlu_seo': 'Cadouri de Crăciun pentru copii sub 100 lei – idei pe vârste, pentru băieți și fete',
 'descriere': 'Cadouri de Crăciun pentru copii sub 100 de lei, pe vârste (3–5, 6–8, 9–12 ani), pentru băieți și fete: pături care '
              'strălucesc în întuneric, jocuri creative, puzzle-uri și jocuri logice, cu prețurile de azi.',
 'publicat': '2026-12-03',
 'eticheta': 'Pentru copii',
 'pret_max': 100,
 'intro': '\n'
          '<p>Orice părinte cunoaște scena: copilul deschide cadoul scump, se uită la el 3 minute, apoi se joacă două ore cu cutia.\n'
          'Nu e vina ta. E legea universului.</p>\n'
          '<p>Totuși, există cadouri care rezistă mai mult decât ambalajul. <strong>Cele care fac ceva: strălucesc, se construiesc,\n'
          'se desenează, se rezolvă.</strong> Mai jos ai 16 idei sub 100 de lei, care țin copilul ocupat după masa de Crăciun\n'
          '(și îți dau ție 20 de minute de liniște).</p>\n',
 'test_titlu': 'Pentru ce copil cauți?',
 'sectiuni': [{'id': 'seara',
               'titlu': 'Pentru copilul care nu vrea să se culce',
               'subtitlu': '„Încă cinci minute” durează, la el, aproximativ o oră și jumătate.',
               'intro': '<p>Ce strălucește în întuneric transformă culcarea din negociere în aventură. <strong>Pături și lămpi care '
                        'luminează seara</strong>: cel mai bun aliat al părinților obosiți.</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fpatura-fosforescenta-cu-dinozauri-flanel-130-x-150-cm.html'),
                            'nume': 'Pătură fosforescentă cu dinozauri',
                            'text': 'Ziua e o pătură moale, seara dinozaurii strălucesc. Copilul merge singur la culcare, „să vadă dacă '
                                    's-au aprins”.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fpatura-fosforescenta-cu-astronauti-flanel-130-x-150-cm.html'),
                            'nume': 'Pătură fosforescentă cu astronauți',
                            'text': 'Pentru viitorul cosmonaut. Stelele de pe pătură strălucesc în întuneric, deci se poate adormi „în '
                                    'spațiu”.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fpatura-fosforescenta-cu-unicorni-flanel-130-x-150-cm.html'),
                            'nume': 'Pătură fosforescentă cu unicorni',
                            'text': 'Unicorni care strălucesc noaptea. Nu cunoaștem copil care să refuze asta.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fsticker-decorativ-luna-n-casa-editie-fosforescenta.html'),
                            'nume': 'Lună magică fosforescentă pentru tavan',
                            'text': 'Se lipește pe tavan și strălucește noaptea. Cel mai ieftin mod de a muta luna în camera copilului.'},
                           {'feed': ('Giftspot.ro',
                                     'https://profitshare.ro/lps/m9H/hU0/?redirect=https%3A%2F%2Fwww.giftspot.ro%2Fcadou%2Fmini-lampa-in-forma-de-caine%2F'),
                            'nume': 'Mini lampă în formă de cățel',
                            'text': 'Lampă de veghe pentru copilul care vrea un cățel. Nu trebuie plimbat, nu roade papucii.'}]},
              {'id': 'creativ',
               'titlu': 'Pentru micul artist',
               'subtitlu': 'Pereții casei tale au fost deja „decorați”. Hai să-i dăm altceva.',
               'intro': '<p>Cadourile creative țin copilul ocupat ore întregi și <strong>nu au nevoie de ecran</strong>. Bonus: rezultatul '
                        'ajunge pe frigider, nu pe tapet.</p>',
               'produse': [{'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Ftableta-pentru-desenat-led-ligh-a4-ultra-subtire.html'),
                            'nume': 'Tabletă luminoasă A4 pentru desen',
                            'text': 'Pui o imagine dedesubt, lumina o face vizibilă prin foaie, iar copilul o desenează. Rezultat: „uite '
                                    'ce-am desenat SINGUR!”.'},
                           {'feed': ('Giftspot.ro',
                                     'https://profitshare.ro/lps/m9H/hU0/?redirect=https%3A%2F%2Fwww.giftspot.ro%2Fcadou%2Ftableta-grafica-pentru-desen%2F'),
                            'nume': 'Tabletă grafică LCD pentru desen',
                            'text': 'Desenează cu un creion pe ecran, apoi ștergi cu un buton. Zero hârtie, zero carioci uscate, zero '
                                    'pereți desenați.'},
                           {'feed': ('Giftspot.ro',
                                     'https://profitshare.ro/lps/m9H/hU0/?redirect=https%3A%2F%2Fwww.giftspot.ro%2Fcadou%2Fset-creativ-origami%2F'),
                            'nume': 'Set creativ de origami',
                            'text': 'Hârtie colorată și instrucțiuni: o după-amiază întreagă fără ecrane. Te învață și pe tine să faci o '
                                    'broască.'},
                           {'feed': ('Giftspot.ro',
                                     'https://profitshare.ro/lps/m9H/hU0/?redirect=https%3A%2F%2Fwww.giftspot.ro%2Fcadou%2Fkit-bratari-de-yoga-diy%2F'),
                            'nume': 'Kit pentru brățări DIY',
                            'text': 'Pentru copilul care vrea să facă brățări pentru toată clasa. Și pentru bunica. Și pentru pisică.'}]},
              {'id': 'minte',
               'titlu': 'Pentru micul geniu (sau cel care întreabă „de ce?” de 200 de ori pe zi)',
               'subtitlu': 'Ți-a explicat deja cum funcționează un vulcan. Corect.',
               'intro': '<p>Puzzle-urile și jocurile logice sunt cadoul preferat al părinților: <strong>copilul se distrează, iar creierul '
                        'lucrează fără să observe</strong>.</p>',
               'produse': [{'feed': ('Hotpick.ro',
                                     'https://profitshare.ro/lps/RlB/hU0/?redirect=https%3A%2F%2Fhotpick.ro%2Flabirint-din-lemn-3d-the-castle-maze'),
                            'nume': 'Labirint 3D „Castelul”',
                            'text': 'Ghidezi bila prin labirintul din interiorul unui cub. Imposibil de lăsat din mână, pentru copii și '
                                    'adulți deopotrivă.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fcub-puzzle-transformabil-3d-cu-mecanism-de-deschidere.html'),
                            'nume': 'Cub puzzle 3D transformabil',
                            'text': 'Se deschide și se transformă în alte forme. Ține mâinile ocupate la drum lung sau la masa cu '
                                    'musafiri.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fjoc-logic-sudoku-din-lemn.html'),
                            'nume': 'Joc Sudoku din lemn',
                            'text': 'Sudoku cu piese de lemn, fără creion și fără gumă. Pentru copilul de peste 6 ani care iubește '
                                    'provocările.'},
                           {'feed': ('Hotpick.ro',
                                     'https://profitshare.ro/lps/RlB/hU0/?redirect=https%3A%2F%2Fhotpick.ro%2Fset-puzzle-300-piese-si-carte-cities-of-the-world'),
                            'nume': 'Puzzle de 300 de piese + carte „Orașele lumii”',
                            'text': 'Puzzle-ul îl construiește, cartea îi spune povestea fiecărui oraș. În engleză, deci învață și limba '
                                    'pe nesimțite.'}]},
              {'id': 'aventura',
               'titlu': 'Pentru micul aventurier',
               'subtitlu': 'Pentru el, curtea blocului e o junglă neexplorată.',
               'intro': '<p>Copiii care nu stau locului au nevoie de <strong>cadouri cu care să plece în misiune</strong>. Funcționează în '
                        'parc, în excursie și, sincer, și în sufragerie.</p>',
               'produse': [{'feed': ('Giftspot.ro',
                                     'https://profitshare.ro/lps/m9H/hU0/?redirect=https%3A%2F%2Fwww.giftspot.ro%2Fcadou%2Fwalkie-talkie-pentru-copii%2F'),
                            'nume': 'Stații walkie-talkie pentru copii',
                            'text': 'Două stații, doi copii, o misiune secretă. Comunicarea din camera de alături devine brusc super '
                                    'importantă.'},
                           {'feed': ('Giftspot.ro',
                                     'https://profitshare.ro/lps/m9H/hU0/?redirect=https%3A%2F%2Fwww.giftspot.ro%2Fcadou%2Flanterna-de-mana-pentru-copii-pisica%2F'),
                            'nume': 'Lanternă de mână pentru copii, în formă de pisică',
                            'text': 'Pentru explorat sub pat, în cort sau în debara. Lumina are formă de pisică, deci monștrii fug '
                                    'instant.'},
                           {'feed': ('Mindblower.ro',
                                     'https://profitshare.ro/lps/c2t/hU0/?redirect=https%3A%2F%2Fmindblower.ro%2Fmini-lanterna-portabila-multifunctionala.html'),
                            'nume': 'Mini lanternă portabilă multifuncțională',
                            'text': 'Mică, puternică și perfectă pentru excursii. Copilul se simte un adevărat explorator.'}]}],
 'sectiuni_utile': [{'id': 'pe-varste',
                     'titlu': 'Cadouri de Crăciun pentru copii, pe vârste: 3–5, 6–8 și 9–12 ani',
                     'html': """
<h3>Copii de 3–5 ani (grădiniță)</h3>
<p>La vârsta asta contează să fie <strong>moale, luminos și sigur</strong>: pături care strălucesc în întuneric, lămpi de veghe,
lună fosforescentă pentru tavan, tablete luminoase de desen. Evită piesele mici. Merg la fel de bine pentru băieți și pentru fete.</p>
<h3>Copii de 6–8 ani</h3>
<p>Vârsta la care vor să facă totul „singuri”: <strong>kituri creative</strong> (origami, brățări), tablete grafice pentru desen,
stații walkie-talkie. Pentru băieții de 7–8 ani, walkie-talkie-ul și lanterna câștigă aproape mereu; fetițele de 6–7 ani
iubesc kiturile de brățări și pătura cu unicorni. (Dar nu-i lua copilului nimic doar pentru că „e de fete” sau „e de băieți”: întreabă-l ce-i place.)</p>
<h3>Copii de 9–12 ani</h3>
<p>Le place provocarea și să-ți arate că au reușit: <strong>puzzle-uri 3D, labirinturi, Sudoku din lemn, puzzle-uri de 300 de piese</strong>.
Pentru un băiat de 10 ani sau o fată de 10 ani, un joc logic bate aproape orice jucărie clasică.</p>
<p>Verifică mereu vârsta minimă scrisă de producător pe pagina produsului, mai ales pentru copiii sub 3 ani.</p>
"""},
                    {'id': 'cand-comanzi',
                     'titlu': 'Până când comanzi ca să ajungă sub brad?',
                     'html': '\n'
                             '<p>Fiecare magazin are propriile termene, scrise pe pagina produsului, la livrare. Ca regulă de bun-simț:\n'
                             '<strong>comandă până pe 15–18 decembrie</strong> pentru livrare prin curier, iar după 20 decembrie alege\n'
                             'produsele marcate „în stoc” cu livrare în 24–48 de ore. Și ascunde coletul bine: copiii găsesc tot.</p>\n'}],
 'faq': [('Ce cadou de Crăciun iau unui copil sub 100 de lei?',
          'Cadourile care fac ceva țin cel mai mult: o pătură care strălucește în întuneric, o tabletă de desen, un puzzle 3D sau stații '
          'walkie-talkie. Alege după ce îi place copilului: să creeze, să rezolve sau să exploreze.'),
         ('Ce cadou de Crăciun iau unui copil de 4–5 ani?',
          'Lămpi de veghe, pături fosforescente, tablete luminoase pentru desen și jocuri simple fără piese mici. Verifică întotdeauna '
          'vârsta minimă recomandată de producător.'),
         ('Ce cadou de Crăciun iau unui băiat de 10 ani?',
          'Jocuri care îl provoacă: un labirint 3D, un cub puzzle transformabil, un Sudoku din lemn sau un puzzle de 300 de piese. '
          'Dacă e mai activ, stațiile walkie-talkie sunt un câștig sigur.'),
         ('Ce cadou de Crăciun iau unei fetițe de 7 ani?',
          'Un kit de brățări DIY, o tabletă luminoasă pentru desen sau o pătură care strălucește în întuneric (cu unicorni sau cu lună). '
          'Cel mai bine e să alegi după ce îi place ei: să creeze, să citească sau să exploreze.'),
         ('Cum aleg un cadou fără ecran pentru copii?',
          'Caută jocuri creative (origami, brățări, desen), puzzle-uri și jocuri logice sau jucării de explorat (lanterne, walkie-talkie). '
          'Țin copilul ocupat la fel de mult și nu ai negocieri pentru „încă un episod”.'),
         ('Până când comand ca să ajungă de Crăciun?',
          'Ideal până pe 15–18 decembrie pentru livrare prin curier. După 20 decembrie, alege produse în stoc cu livrare în 24–48 de '
          'ore.')],
 'biletele': ['Moș Crăciun a citit scrisoarea. A zis că ai fost cuminte. Aproape tot anul.',
              'De la Moș Crăciun, care știe că ai mâncat broccoli. O dată. Dar contează.',
              'Pentru cel mai curajos explorator. Ai grijă la monștrii de sub pat.',
              'Renii au zburat toată noaptea ca să ajungă cadoul la tine. Spune-le mulțumesc.',
              'Pentru micul artist: te rog, desenează pe asta, nu pe perete. Cu drag, mami și tati.',
              'Moș Crăciun a zis că poți să te joci cu el imediat. După ce mănânci.',
              'Pentru copilul care a pus cel mai frumos glob în brad. Și a spart doar unul.',
              'Știm că o să te joci și cu cutia. E inclusă gratuit.'],
 'manual': {},
 'emag': ('Mai multe cadouri pentru copii pe eMAG', 'https://l.profitshare.ro/l/17585459')}

GHIDURI = [
    GHID_MOS_NICOLAE,
    GHID_SECRET_SANTA,
    GHID_EL,
    GHID_EL_AN,
    GHID_COPII,
    {
        "slug": "cadouri-craciun-sub-100-lei-pentru-ea",
        "titlu": "Cadouri de Crăciun sub 100 de lei pentru ea (care nu arată deloc a 100 de lei)",
        "titlu_scurt": "Cadouri de Crăciun sub 100 lei pentru ea",
        "titlu_seo": "Cadouri de Crăciun pentru femei sub 100 lei – 20 de idei pentru ea care par scumpe",
        "descriere": "Idei de cadouri de Crăciun sub 100 de lei pentru iubită, soție, mamă sau colegă: bijuterii, "
                     "răsfăț și lucruri utile, alese pe tipuri de femei. Plus cum afli mărimea inelului fără să te dai de gol.",
        "publicat": "2026-11-28",
        "eticheta": "Pentru ea",
        "pret_max": 100,
        "poza_principala": ("manual", "pb-mira"),
        "intro": """
<p>Ai un buget de 100 de lei și o misiune: să cumperi ceva care să o facă să zâmbească, nu să spună politicos
„a, mersi, e… practic”. Vestea bună: 100 de lei e exact bugetul la care se ascund cele mai bune cadouri.
Destul cât să fie ceva frumos, destul de puțin cât să nu pară că încerci să-ți ceri scuze pentru ceva.</p>
<p>Am împărțit ideile pe <strong>tipuri de femei</strong>, pentru că „cadou pentru ea” e la fel de vag ca
„mâncare pentru cină”. Găsește-o pe a ta mai jos, alege, și ai rezolvat Crăciunul înainte de cafea.</p>
""",
        "test_titlu": "Testul de 10 secunde: ce fel de „ea” e?",
        "sectiuni": [
            {
                "id": "nu-vrea-nimic",
                "titlu": "Cea care spune „nu-mi lua nimic”",
                "subtitlu": "Traducere: „ia-mi ceva mic, frumos și care arată că ai fost atent”.",
                "intro": "<p>Nicio femeie din istorie n-a fost supărată pe o bijuterie mică și bine aleasă. "
                         "Regula de aur: <strong>simplu bate strălucitor</strong>. Un model discret o să-l poarte "
                         "zilnic; unul spectaculos o să stea în cutie „pentru o ocazie”.</p>",
                "produse": [
                    {"manual": "pb-luciana", "text": "Arată ca un inel de zece ori mai scump. Îl poate purta singur sau "
                     "lângă verighetă. Mărimea? Citește trucul de agent secret de mai jos, înainte să comanzi."},
                    {"manual": "pb-mira", "text": "Perlele sunt blugii bijuteriilor: merg cu orice, de la ședința de luni "
                     "la masa de Crăciun cu soacra. Imposibil să greșești cu ele."},
                    {"manual": "pb-floris", "text": "Pentru cea care zice că „nu poartă bijuterii”, dar se uită lung la "
                     "cerceii altora. Mici, luminoși, de purtat zilnic."},
                    {"feed": ("Mindblower.ro", "3501"), "nume": "Cutie pentru bijuterii „My love” + brățară 7 Chakre", "text": "Două cadouri la preț de unul: o cutiuță pentru bijuterii "
                     "(unde vor sta, sperăm, și cele de la tine) plus o brățară. Bun și ca „cadou de rezervă” pentru colega uitată."},
                ],
            },
            {
                "id": "regina-pledului",
                "titlu": "Regina pledului",
                "subtitlu": "Îi e frig din octombrie până în mai și consideră canapeaua un stil de viață.",
                "intro": "<p>Pentru ea, cadoul perfect nu impresionează pe Instagram, ci la 21:30, într-o marți. "
                         "Gândește-te: <em>ce ar face seara ei cu 10% mai bună?</em></p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "4486"), "nume": "Pătură fosforescentă cu fazele Lunii, roz", "text": "O pătură moale care strălucește în întuneric cu fazele Lunii. "
                     "Ziua: pătură. Noaptea: planetariu personal. Câștigă orice concurs de „cel mai comentat cadou”."},
                    {"feed": ("Mindblower.ro", "15033"), "nume": "Set 4 bombe de baie „Răsfăț de Crăciun”", "text": "Bombe de baie cu temă de iarnă. Dacă are cadă, ai câștigat; "
                     "dacă nu, i-ai dat un motiv excelent să-și ia una."},
                    {"feed": ("Mindblower.ro", "4323"), "nume": "Mască de dormit „Five more minutes”", "text": "Pe mască scrie „Five more minutes”. E, practic, un cadou "
                     "și o declarație de principii. Cel mai ieftin lux de pe listă."},
                    {"feed": ("Mindblower.ro", "14620"), "nume": "Infuzor de ceai din sticlă", "text": "Pentru cea care are 14 feluri de ceai și niciunul la plic. "
                     "Pune frunzele, toarnă apa, se uită cum se colorează: terapie gratuită."},
                    {"feed": ("Mindblower.ro", "4222"), "nume": "Cana Flower Blossom", "text": "O cană cu flori, pentru că dimineața are nevoie de ajutor. "
                     "Pune în ea un plic de ciocolată caldă și o fundă, și ai un cadou complet."},
                ],
            },
            {
                "id": "romantica",
                "titlu": "Romantica incurabilă",
                "subtitlu": "Plânge la reclamele de Crăciun și păstrează biletele de la cinema din 2017.",
                "intro": "<p>Aici contează <strong>gestul</strong> mai mult decât obiectul. Orice alegi de mai jos, "
                         "adaugă un bilet scris de mână. Nu ai inspirație? Ai generatorul de bilețele mai jos.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "3060"), "nume": "Buchet romantic cu 7 trandafiri de săpun", "text": "Trandafiri din săpun care nu se ofilesc în trei zile ca "
                     "cei adevărați. Romantici, dar practici. Ca tine, sperăm."},
                    {"feed": ("Mindblower.ro", "3889"), "nume": "Lampă glob de cristal cu inimă", "text": "O lumină mică de noptieră, cu o inimă în glob de cristal. "
                     "Cadou de „m-am gândit la tine” care stă la vedere tot anul."},
                    {"manual": "pb-vanessa", "text": "Placat cu aur roz, cu piatră albastră: arată a cadou ales cu grijă, "
                     "nu a cadou luat în drum spre casă. Exact impresia pe care o vrei."},
                    {"manual": "pb-helena", "text": "Un pandantiv colorat, vesel, cu lănțișor inclus. Perfect dacă stilul ei "
                     "e mai degrabă „artistă” decât „avocată”."},
                    {"manual": "pb-marlene", "text": "Cercei lungi cu perle pentru Revelion. Bonus: îi rezolvi și întrebarea "
                     "„ce port la petrecere?”, care, statistic, apare pe 30 decembrie."},
                ],
            },
            {
                "id": "agenda",
                "titlu": "Cea cu agendă pentru agende",
                "subtitlu": "Are liste pentru liste și un sertar special pentru pungi.",
                "intro": "<p>Pentru femeia organizată, cadoul ideal o ajută să fie <em>și mai</em> organizată. "
                         "Nu-i lua ceva decorativ fără rost: o să-l privească, o să-l catalogheze, o să-l „depoziteze”.</p>",
                "produse": [
                    {"feed": ("Mindblower.ro", "15041"), "nume": "Set cadou vintage: jurnal + pix, „Copacul vieții”", "text": "Jurnal vintage cu pix asortat. O să-l folosească pentru "
                     "rezoluțiile din 2027 și, probabil, pentru lista de cadouri de anul viitor (unde vei fi și tu)."},
                    {"feed": ("Mindblower.ro", "4393"), "nume": "Organizator de cosmetice pentru călătorie", "text": "Organizator de cosmetice pentru călătorii. Dacă are un "
                     "„neceser pentru neceserele mici”, ăsta e upgrade-ul."},
                    {"feed": ("Hotpick.ro", "CR 2169"), "nume": "Oglindă cosmetică cu LED și mărire 5x", "text": "Oglindă cu lumină LED și mărire. Pentru machiaj la ora 7 "
                     "dimineața, când lumina naturală nu s-a trezit încă."},
                ],
            },
            {
                "id": "pe-fuga",
                "titlu": "Cea mereu pe fugă",
                "subtitlu": "Bea cafeaua în mașină și răspunde la mailuri în coadă la supermarket.",
                "intro": "<p>Pentru ea, cel mai bun cadou e ceva care <strong>îi ușurează ziua</strong> și arată bine "
                         "în același timp. Practic, dar nu plictisitor.</p>",
                "produse": [
                    {"feed": ("Watch24.ro", "CEAS-10"), "nume": "Ceas de damă Geneva Crystal, auriu", "text": "Ceas auriu cu cristale, la jumătate de preț. Arată elegant "
                     "la birou și, mai important, o ajută să ajungă la timp la cina cu tine."},
                    {"feed": ("Mindblower.ro", "4152"), "nume": "Cană de cafea cu pereți dubli, 450 ml", "text": "Cană cu pereți dubli: cafeaua stă caldă, mâna stă rece, "
                     "iar ea arată de parcă își face cafeaua de specialitate acasă. Cel mai ieftin cadou bun de pe listă."},
                    {"manual": "pb-elena", "text": "Inel de argint cu piatră albastră: discret pentru birou, dar destul de "
                     "special încât colegele să întrebe „de unde e?”."},
                ],
            },
        ],
        "sectiuni_utile": [
            {
                "id": "marime-inel",
                "titlu": "Cum afli mărimea inelului fără să te dai de gol",
                "html": """
<p>Varianta ideală, demnă de un film cu spioni:</p>
<ol>
  <li><strong>„Împrumută” un inel</strong> pe care ea îl poartă pe <em>același deget</em> pentru care cumperi. Degetele de la cele două mâini pot avea mărimi diferite, deci contează.</li>
  <li>Măsoară cu o riglă <strong>diametrul interior</strong> (de la o margine interioară la cealaltă), în milimetri.</li>
  <li>Pune inelul la loc înainte să observe. Asta e partea grea.</li>
</ol>
<p>Mărimea europeană a inelului e circumferința interioară în milimetri. Orientativ:</p>
<table class="tabel">
  <thead><tr><th>Diametru interior</th><th>Mărime (EU)</th></tr></thead>
  <tbody>
    <tr><td>16 mm</td><td>50</td></tr><tr><td>16,5 mm</td><td>52</td></tr><tr><td>17 mm</td><td>53</td></tr>
    <tr><td>17,5 mm</td><td>55</td></tr><tr><td>18 mm</td><td>56–57</td></tr><tr><td>18,5 mm</td><td>58</td></tr><tr><td>19 mm</td><td>60</td></tr>
  </tbody>
</table>
<p><strong>Dacă ești între două mărimi, alege-o pe cea mai mare.</strong> Un inel puțin larg se poartă; unul strâmt
devine „inelul pe care îl țin în cutie”. Verifică și tabelul de mărimi al magazinului, pentru că modelele diferă.</p>
<p><em>Planul B:</em> cercei sau colier. Nu au mărimi, nu au riscuri, nu au interogatorii.</p>
""",
            },
            {
                "id": "greseli",
                "titlu": "5 greșeli de cadou pe care le vei evita de acum",
                "html": """
<ol class="greseli">
  <li><strong>Aparatul de bucătărie „ca să-i fie mai ușor”.</strong> Doar dacă ți l-a cerut explicit, cu link și model. Altfel, e un mesaj despre cine gătește.</li>
  <li><strong>Cântarul, crema anti-rid sau orice cu „slăbire” în nume.</strong> Nu. Pur și simplu nu.</li>
  <li><strong>Ce ți-ar plăcea ție.</strong> Dacă tu vrei căștile, cumpără-ți căștile. Separat.</li>
  <li><strong>Cumpărat pe 23 decembrie.</strong> Plătești mai mult, alegi din ce a rămas și riști să ajungă după Revelion.</li>
  <li><strong>Fără ambalaj și fără bilet.</strong> Un cadou de 60 de lei bine ambalat, cu trei rânduri scrise de mână, bate unul de 300 de lei dat în punga magazinului.</li>
</ol>
""",
            },
            {
                "id": "ambalaj",
                "titlu": "Ambalajul de 10 lei care arată de 100",
                "html": """
<ul>
  <li><strong>Hârtie kraft maro + sfoară</strong> (le găsești la orice papetărie). Arată „artizanal”, nu „ieftin”.</li>
  <li><strong>O crenguță de brad sau de cimbru</strong> prinsă sub sfoară. Miroase a Crăciun și pare că ai muncit la asta o oră.</li>
  <li><strong>O etichetă scrisă de mână</strong> cu numele ei. Scrisul tău e mai valoros decât orice fundă.</li>
  <li><strong>Pentru bijuterii:</strong> pune cutiuța într-o cutie mai mare, cu hârtie mototolită. Suspansul crește valoarea percepută cu cel puțin 40% (statistică inventată, efect real).</li>
</ul>
""",
            },
            {
                "id": "cand-comanzi",
                "titlu": "Până când comanzi ca să ajungă de Crăciun?",
                "html": """
<p>Fiecare magazin are propriile termene, scrise pe pagina produsului, la livrare. Ca regulă de bun-simț:
<strong>comandă până pe 15–18 decembrie</strong> pentru livrare prin curier, iar după 20 decembrie alege
produsele marcate „în stoc” cu livrare în 24–48 de ore. Pentru bijuterii și cadouri personalizate, mai devreme e mai bine.</p>
""",
            },
        ],
        "faq": [
            ("Ce cadou de Crăciun sub 100 de lei îi iau iubitei?",
             "Bijuteriile mici (cercei cu perle, un inel simplu) și cadourile de răsfăț (pătură, bombe de baie) sunt cele mai sigure. "
             "Alege după ce face ea seara, nu după ce e la reducere."),
            ("Ce îi iau mamei sub 100 de lei?",
             "Ceva practic și frumos: o cană bună, un ceas, o pătură caldă sau un jurnal. Mamele apreciază cadourile pe care le folosesc zilnic."),
            ("Ce cadou îi iau unei colege, fără să fie prea personal?",
             "Cana, infuzorul de ceai, organizatorul sau lampa decorativă sunt alegeri sigure. Bijuteriile și cosmeticele le lași pentru apropiați."),
            ("Ce fac dacă nu-i place cadoul?",
             "La cumpărăturile online ai, în general, 14 zile drept de retur pentru majoritatea produselor. Verifică condițiile magazinului "
             "înainte de comandă, mai ales la bijuterii și produse personalizate."),
        ],
        "biletele": [
            "Am vrut să-ți iau ceva la fel de frumos ca tine, dar n-aveau în stoc. Sper că merge și ăsta.",
            "Crăciunul ăsta, cel mai bun cadou ești tu. Dar am zis să-ți iau și ceva, ca să nu par zgârcit.",
            "Pentru femeia care mă suportă 365 de zile pe an. Asta e doar un avans.",
            "Știu că ai zis să nu-ți iau nimic. Te-am ignorat cu toată dragostea.",
            "Ți-am luat ceva mic, ca să ai loc pentru toate complimentele pe care ți le fac.",
            "Instrucțiuni: deschide, zâmbește, spune-mi că sunt cel mai bun. Ordinea contează.",
            "Dacă îl porți, înseamnă că ți-a plăcut. Dacă nu, eu oricum am dat dovadă de gust.",
            "Moș Crăciun mi-a cerut sfatul. I-am zis că meriți tot. A zis că bugetul e 100 de lei.",
            "Pentru mama mea, care m-a învățat să ofer cadouri. Uite, a funcționat.",
            "Pentru cea mai bună colegă: ca să ai cu ce să-ți bei cafeaua când ședința durează prea mult.",
        ],
        "manual": {
            "pb-luciana": {"nume": "Inel tennis Luciana", "magazin": "Perfectbijoux", "pret": 42, "pret_vechi": 60,
                           "link": "https://l.profitshare.ro/l/17309362",
                           "poza": "https://c.cdnmp.net/129530482/p/m/6/inel-tennis-luciana~8385246.webp", "verificat": "28 noiembrie"},
            "pb-mira": {"nume": "Cercei cu perle Mira", "magazin": "Perfectbijoux", "pret": 59, "pret_vechi": 85,
                        "link": "https://l.profitshare.ro/l/17309366",
                        "poza": "https://c.cdnmp.net/129530482/p/m/8/cercei-cu-perle-mira~8385348.webp", "verificat": "28 noiembrie"},
            "pb-floris": {"nume": "Cercei-floare cu cristale Floris", "magazin": "Perfectbijoux", "pret": 65, "pret_vechi": 95,
                          "link": "https://l.profitshare.ro/l/17519393",
                          "poza": "https://c.cdnmp.net/129530482/p/m/2/cercei-in-forma-de-floare-cu-cristale-albe-floris~8387112.webp", "verificat": "28 noiembrie"},
            "pb-vanessa": {"nume": "Colier Vanessa, placat cu aur roz", "magazin": "Perfectbijoux", "pret": 82, "pret_vechi": 110,
                           "link": "https://l.profitshare.ro/l/17309368",
                           "poza": "https://c.cdnmp.net/129530482/p/m/1/colier-albastru-vanessa-placat-cu-aur-roz~8397131.webp", "verificat": "28 noiembrie"},
            "pb-helena": {"nume": "Pandantiv Helena cu lănțișor", "magazin": "Perfectbijoux", "pret": 93, "pret_vechi": 110,
                          "link": "https://l.profitshare.ro/l/17519396",
                          "poza": "https://c.cdnmp.net/129530482/p/m/7/pandantiv-auriu-cu-cristale-multicolore-helena-cu-lantisor~8397247.webp", "verificat": "28 noiembrie"},
            "pb-marlene": {"nume": "Cercei lungi cu perle Marlene", "magazin": "Perfectbijoux", "pret": 80, "pret_vechi": 115,
                           "link": "https://l.profitshare.ro/l/17519394",
                           "poza": "https://c.cdnmp.net/129530482/p/m/5/cercei-lungi-cu-perle-marlene~8385565.webp", "verificat": "28 noiembrie"},
            "pb-elena": {"nume": "Inel de argint cu piatră albastră Elena", "magazin": "Perfectbijoux", "pret": 84, "pret_vechi": 120,
                         "link": "https://l.profitshare.ro/l/17519395",
                         "poza": "https://c.cdnmp.net/129530482/p/m/3/inel-cu-piatra-albastra-ag925-elena~8385603.webp", "verificat": "28 noiembrie"},
        },
        "emag": ("Mai multe idei pentru ea pe eMAG", "https://l.profitshare.ro/l/17585454"),
    },
]


# Ghiduri fara sezon (tot anul) pentru ea si pentru copii – aceleasi produse, fara textele de Craciun
def _fara_sezon(original, campuri, texte=None, scoate=(), subtitluri=None, titluri_sectiuni=None):
    g = _copy.deepcopy(original)
    g.update(campuri)
    for s in g['sectiuni']:
        s['produse'] = [x for x in s['produse'] if not any(k in (x.get('nume') or '') for k in scoate)]
        for x in s['produse']:
            cheie = x.get('nume') or x.get('manual')
            if texte and cheie in texte:
                x['text'] = texte[cheie]
        if subtitluri and s['id'] in subtitluri:
            s['subtitlu'] = subtitluri[s['id']]
        if titluri_sectiuni and s['id'] in titluri_sectiuni:
            s['titlu'] = titluri_sectiuni[s['id']]
    return g


_LIVRARE = {'id': 'livrare', 'titlu': 'În cât timp ajunge cadoul?',
            'html': '\n<p>Majoritatea magazinelor din listă livrează prin curier în <strong>1–3 zile lucrătoare</strong>. Termenul exact e scris\n'
                    'pe pagina fiecărui produs. Dacă ai o dată fixă (o zi de naștere, o aniversare), comandă cu cel puțin o săptămână înainte\n'
                    'și alege produsele marcate „în stoc”.</p>\n'}

_EA = next(x for x in GHIDURI if x['slug'] == 'cadouri-craciun-sub-100-lei-pentru-ea')
GHID_EA_AN = _fara_sezon(_EA, {
    'slug': 'cadouri-pentru-ea-sub-100-lei',
    'titlu': 'Cadouri pentru ea sub 100 de lei (care nu arată deloc a 100 de lei)',
    'titlu_scurt': 'Cadouri pentru ea sub 100 lei',
    'titlu_seo': 'Cadouri pentru ea sub 100 lei – idei pentru iubită, soție, mamă sau colegă care par scumpe',
    'descriere': 'Idei de cadouri sub 100 de lei pentru iubită, soție, mamă sau colegă: bijuterii, răsfăț și lucruri utile, alese pe '
                 'tipuri de femei, pentru zi de naștere, aniversare sau fără motiv. Plus cum afli mărimea inelului fără să te dai de gol.',
    'publicat': '2026-12-04',
    'intro': _EA['intro'].replace('ai rezolvat Crăciunul înainte de cafea', 'ai rezolvat cadoul înainte de cafea'),
}, texte={
    'pb-mira': 'Perlele sunt blugii bijuteriilor: merg cu orice, de la ședința de luni la masa de duminică cu soacra. Imposibil să greșești cu ele.',
    'pb-marlene': 'Cercei lungi cu perle, pentru nunți, petreceri și orice seară în oraș. Bonus: îi rezolvi întrebarea „ce port?”, care, statistic, apare cu o oră înainte de plecare.',
    'Set cadou vintage: jurnal + pix, „Copacul vieții”': 'Jurnal vintage cu pix asortat. O să-l folosească pentru planuri, liste și idei și, probabil, pentru lista de cadouri de anul viitor (unde vei fi și tu).',
}, scoate=('Crăciun',), subtitluri={
    'romantica': 'Plânge la filmele romantice și păstrează biletele de la cinema din 2017.',
})
GHID_EA_AN['sectiuni_utile'] = [u for u in GHID_EA_AN['sectiuni_utile'] if u['id'] != 'cand-comanzi']
for _u in GHID_EA_AN['sectiuni_utile']:
    if _u['id'] == 'ambalaj':
        _u['html'] = _u['html'].replace(
            '<strong>O crenguță de brad sau de cimbru</strong> prinsă sub sfoară. Miroase a Crăciun și pare că ai muncit la asta o oră.',
            '<strong>O crenguță de cimbru sau de lavandă</strong> prinsă sub sfoară. Miroase frumos și pare că ai muncit la asta o oră.')
    if _u['id'] == 'greseli':
        _u['html'] = _u['html'].replace(
            '<strong>Cumpărat pe 23 decembrie.</strong> Plătești mai mult, alegi din ce a rămas și riști să ajungă după Revelion.',
            '<strong>Cumpărat în ultima zi.</strong> Plătești mai mult, alegi din ce a rămas și riști să ajungă după eveniment.')
GHID_EA_AN['sectiuni_utile'].insert(1, {'id': 'pe-ocazii', 'titlu': 'Ce cadou alegi, în funcție de ocazie',
    'html': '\n<ul>\n'
            '  <li><strong>De ziua ei:</strong> o bijuterie mică și discretă sau ceva pentru răsfăț. Arată că ai fost atent, nu doar că ai ținut minte data.</li>\n'
            '  <li><strong>Aniversare de cuplu:</strong> ceva romantic care rămâne: trandafiri de săpun, un colier, o lampă cu inimă.</li>\n'
            '  <li><strong>Pentru mama:</strong> ceva practic și frumos, folosit zilnic: o cană bună, un ceas, o pătură caldă.</li>\n'
            '  <li><strong>Pentru o colegă:</strong> cana, infuzorul de ceai sau organizatorul. Bijuteriile le lași pentru apropiați.</li>\n'
            '  <li><strong>Fără motiv:</strong> cel mai frumos tip de cadou. Orice mic din listă, cu un bilețel scris de mână.</li>\n'
            '</ul>\n'})
GHID_EA_AN['sectiuni_utile'].append(_LIVRARE)
GHID_EA_AN['faq'] = [
    ('Ce cadou sub 100 de lei îi iau iubitei?',
     'Bijuteriile mici (cercei cu perle, un inel simplu) și cadourile de răsfăț (o pătură, o mască de dormit) sunt cele mai sigure. '
     'Alege după ce face ea seara, nu după ce e la reducere.'),
    ('Ce îi iau mamei de ziua ei sub 100 de lei?',
     'Ceva practic și frumos: o cană bună, un ceas, o pătură caldă sau un jurnal. Mamele apreciază cadourile pe care le folosesc zilnic.'),
    ('Ce cadou îi iau unei colege, fără să fie prea personal?', _EA['faq'][2][1]),
    ('Ce fac dacă nu-i place cadoul?', _EA['faq'][3][1]),
    ('Prețurile din ghid sunt actuale?',
     'Da. Prețurile se actualizează zilnic din magazinele partenere, iar produsele care nu mai sunt pe stoc dispar automat din listă.'),
]
GHID_EA_AN['biletele'] = [b for b in _EA['biletele'] if 'Crăciun' not in b] + [
    'La mulți ani! Încă un an în care ești cea mai frumoasă din cameră. Și cea mai deșteaptă.']

GHID_COPII_AN = _fara_sezon(GHID_COPII, {
    'slug': 'cadouri-pentru-copii-sub-100-lei',
    'titlu': 'Cadouri pentru copii sub 100 de lei (care nu ajung sub pat după o oră)',
    'titlu_scurt': 'Cadouri pentru copii sub 100 lei',
    'titlu_seo': 'Cadouri pentru copii sub 100 lei – idei pe vârste, pentru băieți și fete (3–12 ani)',
    'descriere': 'Idei de cadouri pentru copii sub 100 de lei, pe vârste (3–5, 6–8, 9–12 ani), pentru băieți și fete: jucării creative, '
                 'jocuri logice, pături care strălucesc și jucării de explorat, fără ecrane. Pentru zi de naștere sau orice ocazie.',
    'publicat': '2026-12-04',
    'intro': GHID_COPII['intro'].replace('care țin copilul ocupat după masa de Crăciun', 'care țin copilul ocupat după petrecerea de ziua lui'),
})
GHID_COPII_AN['sectiuni_utile'] = [u for u in GHID_COPII_AN['sectiuni_utile'] if u['id'] != 'cand-comanzi']
for _u in GHID_COPII_AN['sectiuni_utile']:
    if _u['id'] == 'pe-varste':
        _u['titlu'] = 'Cadouri pentru copii, pe vârste: 3–5, 6–8 și 9–12 ani'
GHID_COPII_AN['sectiuni_utile'].insert(1, {'id': 'pe-ocazii', 'titlu': 'Ce cadou alegi, în funcție de ocazie',
    'html': '\n<ul>\n'
            '  <li><strong>Zi de naștere:</strong> ceva cu care se joacă imediat, la petrecere: walkie-talkie, labirint 3D, kit de brățări.</li>\n'
            '  <li><strong>Invitat la ziua unui coleg:</strong> un cadou sigur, care merge la orice copil: set de origami, puzzle, lanternă amuzantă.</li>\n'
            '  <li><strong>Pentru nepoți, de la bunici:</strong> pături care strălucesc sau lămpi de veghe. Îl vor ține minte în fiecare seară.</li>\n'
            '  <li><strong>1 Iunie sau fără motiv:</strong> ceva creativ, care îl ține departe de ecrane o după-amiază întreagă.</li>\n'
            '</ul>\n'})
GHID_COPII_AN['sectiuni_utile'].append(_LIVRARE)
GHID_COPII_AN['faq'] = [(q.replace('cadou de Crăciun', 'cadou'), a) for q, a in GHID_COPII['faq'] if 'ajungă' not in q] + [
    ('Prețurile din ghid sunt actuale?',
     'Da. Prețurile se actualizează zilnic din magazinele partenere, iar produsele care nu mai sunt pe stoc dispar automat din listă.')]
GHID_COPII_AN['biletele'] = [
    'Pentru cel mai curajos explorator. Ai grijă la monștrii de sub pat.',
    'Pentru micul artist: te rog, desenează pe asta, nu pe perete. Cu drag, mami și tati.',
    'Știm că o să te joci și cu cutia. E inclusă gratuit.',
    'La mulți ani! Ai crescut atât de mult, că abia te mai ajungem din urmă.',
    'Poți să te joci cu el imediat. După ce mănânci.',
    'Pentru cel mai bun prieten de joacă. Împarte cu frate-tău. Măcar puțin.',
]

GHIDURI.insert(GHIDURI.index(GHID_COPII) + 1, GHID_COPII_AN)
GHIDURI.insert(GHIDURI.index(_EA) + 1, GHID_EA_AN)

from ghiduri_valentine import GHIDURI_VALENTINE  # noqa: E402  (ghidurile de Valentine's, 2 ian. 2027)
GHIDURI[0:0] = GHIDURI_VALENTINE
