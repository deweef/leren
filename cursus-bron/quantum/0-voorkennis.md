# BOUW: paginanaam = quantum-h0.html | titel = "Quantum: voorkennis"
# Bits, kansen, amplitudes en "complexe getallen" in gewone taal: alles wat je nodig hebt om hoofdstuk 1 te snappen, zonder formules te hoeven rekenen.

Dit hoofdstuk is erbij gekomen omdat hoofdstuk 1 meteen woorden als "amplitude" en "2ⁿ" gebruikt. Hier leggen we die rustig uit, met steeds het antwoord op de vraag: **waarom is dat zo?** Rekenen hoeft niet: je moet het idee snappen.

## Leerdoelen
Na dit hoofdstuk kun je…
1. uitleggen wat een bit en een byte zijn, en waarom elk extra knopje het aantal standen verdubbelt (2ⁿ);
2. zeggen wat een kans is (tussen 0 en 1, alles samen 1);
3. uitleggen wat een amplitude is: een pijltje waarvan de lengte in het kwadraat de kans geeft;
4. uitleggen waarom het handig is dat amplitudes negatief mogen zijn (uitdoven), iets wat kansen niet kunnen;
5. in gewone taal zeggen wat een "complex getal" is: een pijltje dat alle kanten op mag wijzen;
6. de formule α|0⟩ + β|1⟩ woord voor woord voorlezen, en snappen waarom n qubits 2ⁿ amplitudes hebben;
7. twee echte proeven noemen die laten zien dat de natuur zo werkt (twee spleten, zilveratomen), en in drie zinnen uitleggen wat een qubit anders maakt dan een bit.

## Leerpad (kaartjes)

### Kaartje 1 — Bits en bytes: een rij lichtknopjes
**Uitleg.** Een computer onthoudt alles met knopjes die aan of uit staan. Eén knopje heet een **bit**: uit = 0, aan = 1. Acht bits naast elkaar heten een **byte**. Met één byte kun je bijvoorbeeld één letter opslaan: de A is 01000001. Een foto van je telefoon is een paar miljoen bytes (megabytes).
**Beeld.** Denk aan een rij lichtschakelaars in een gang. Elke schakelaar is een bit. De hele rij samen vormt één "stand", zoals aan-uit-uit-aan.
**Snap je het zo?** Hoeveel bits zitten er in 1 byte? → 8.
**Kies.** Goed: 8 | Fout: 2 | 10 | 256
**Ga dieper.** Kilo, mega, giga: 1 kilobyte is ongeveer duizend bytes, 1 megabyte ongeveer een miljoen, 1 gigabyte ongeveer een miljard. Je telefoon met 128 GB heeft dus ruim een biljoen bits.

### Kaartje 2 — Waarom 2ⁿ? Elk knopje verdubbelt
**Uitleg.** Hoeveel verschillende standen heeft een rij knopjes? Eén knopje: 2 (0 of 1). Twee knopjes: 4 (00, 01, 10, 11). Drie: 8. **Waarom verdubbelt het steeds?** Neem alle standen die je al had. Zet er een nieuw knopje naast. Dat knopje kan uit staan (alle oude standen met een 0 ervoor) of aan (alle oude standen met een 1 ervoor). Je hebt dus twee keer zoveel. Met n knopjes is dat 2 × 2 × … × 2, n keer: dat schrijven we als **2ⁿ** ("2 tot de macht n").
**Beeld.** 1 knopje: 2 standen. 2 knopjes: 4. 3: 8. 4: 16. 8 (een byte): 256. 10: 1024. 20: ruim een miljoen. 300: meer dan er atomen in het heelal zijn. Verdubbelen gaat heel snel.
**Snap je het zo?** Hoeveel standen heeft een rij van 5 knopjes? → 32 (2 × 2 × 2 × 2 × 2).
**Kies.** Goed: 32 | Fout: 10 | 25 | 16
**Ga dieper.** Het is net als het verhaal van het schaakbord en de rijstkorrels: 1 korrel op het eerste vakje, 2 op het tweede, 4 op het derde… Op het laatste vakje liggen er 2⁶³, meer dan alle rijst op aarde.

### Kaartje 3 — Kansen: een getal tussen 0 en 1
**Uitleg.** Een kans zeggen we vaak in procenten, maar wiskundigen schrijven hem als getal tussen 0 en 1. Kans 0 = gebeurt nooit, kans 1 = gebeurt zeker, kans 0,5 = de helft van de keren (50%). **Alle mogelijkheden samen hebben altijd kans 1**, want er gebeurt altijd wel iets.
**Beeld.** Een eerlijke munt: kop 0,5 en munt 0,5. Samen 1. Een dobbelsteen: elke kant 1/6, zes kanten samen 6/6 = 1. Of het weerbericht: 70% kans op regen is 0,7, dus 0,3 kans dat het droog blijft. Regen of droog, één van de twee gebeurt altijd: samen 1. (Samen 0 kan bij kansen nooit. Dat "tegen elkaar wegvallen" komt pas bij pijltjes, kaartje 5.)
**Snap je het zo?** Een oneerlijke munt valt in 70% van de keren op kop. Wat is de kans op munt? → 0,3 (30%), want samen moet het 1 zijn.
**Kies.** Goed: 0,3 (30%) | Fout: 0,7 (70%) | 0,5 (50%) | Dat kun je niet weten
**Ga dieper.** Kansen zijn altijd 0 of groter. Een negatieve kans bestaat niet: "−20% kans op regen" betekent niets. Onthoud dit, want bij het volgende kaartje komt daar een verrassing.

### Kaartje 4 — Wat is een amplitude? Een pijltje
**Uitleg.** Bij een qubit rekent de natuur niet direct met kansen, maar met **amplitudes**. Zie een amplitude als een **pijltje**. Elke mogelijke uitkomst (0 of 1) krijgt een eigen pijltje. De kans op die uitkomst is: **de lengte van het pijltje, keer zichzelf** (in het kwadraat). Een pijltje van lengte 0,6 geeft kans 0,6 × 0,6 = 0,36. Een pijltje van 0,8 geeft 0,64. Samen 0,36 + 0,64 = 1. Klopt.
**Beeld.** Denk aan de volumeknop op een oude radio, maar dan met een wijzer. Hoe verder de wijzer uitslaat (de lengte), hoe groter de kans dat je die uitkomst krijgt als je meet.
**Snap je het zo?** Een pijltje heeft lengte 0,5. Wat is de kans? → 0,25 (0,5 × 0,5), dus 25%.
**Kies.** Goed: 0,25 (25%) | Fout: 0,5 (50%) | 1 (100%) | 0,05 (5%)
**Waarom in het kwadraat?** Eerlijk antwoord: **omdat de natuur zo werkt.** Natuurkundigen hebben het honderd jaar lang gemeten en het klopt elke keer. Waarom de natuur het zo doet, weet niemand precies. Een handig gevolg: een pijltje dat de andere kant op wijst (een negatief getal) geeft toch een gewone, positieve kans, want −0,6 × −0,6 = 0,36.

### Kaartje 5 — Waarom mogen amplitudes negatief zijn? Uitdoven
**Uitleg.** Hier zit de hele truc van quantumcomputers. Kansen kun je alleen optellen: 0,25 + 0,25 is altijd meer. Maar **pijltjes kunnen elkaar opheffen.** Komen twee "routes" bij dezelfde uitkomst uit, dan worden hun pijltjes opgeteld. Wijzen ze dezelfde kant op, dan wordt het pijltje langer (versterken). Wijzen ze tegengesteld (+0,5 en −0,5), dan blijft er niets over: die uitkomst krijg je **nooit** (uitdoven).
**Beeld.** Golven in een badkuip. Komen twee golftoppen samen, dan krijg je een hoge golf. Komt een top samen met een dal, dan is het water daar vlak. Koptelefoons met ruisonderdrukking doen precies dit met geluid: ze maken een tegengolf, en het lawaai dooft uit. Of nog simpeler: geld op je rekening. Er komt 50 euro bij (+50) en er gaat 50 euro af (−50): samen 0, alsof er niets gebeurd is. Een kans is zoals "hoe vaak gebeurt het", dat kan nooit minder dan niets zijn. Een pijltje is zoals geld erbij of eraf: dat kan wel tegen elkaar wegvallen.
**Snap je het zo?** Twee routes naar dezelfde foute uitkomst hebben pijltjes +0,5 en −0,5. Hoe groot is de kans op die foute uitkomst? → 0: de pijltjes heffen elkaar op.
**Kies.** Goed: 0: ze heffen elkaar op | Fout: 0,5: dat is gewoon één route | 1: de kansen tellen op | 0,25: elk pijltje in het kwadraat
**Ga dieper.** Een quantumalgoritme is zo bedacht dat de routes naar foute antwoorden elkaar uitdoven en de routes naar het goede antwoord elkaar versterken. Dat noemen we **interferentie**. Met gewone kansen kan dat niet, want die kunnen niet negatief zijn. Daarom kan een gewone computer dit niet nadoen.

### Kaartje 6 — Een "complex getal": een pijltje dat alle kanten op mag
**Uitleg.** Gewone getallen liggen op een lijn: de negatieve links, de positieve rechts. Een pijltje op die lijn kan dus maar twee kanten op wijzen: links of rechts. Een **complex getal** is een pijltje dat in **elke richting** mag wijzen, als de wijzer van een klok of een kompasnaald. Het heeft een **lengte** en een **richting**. Meer hoef je er niet van te weten.
**Beeld.** Een kompasnaald. Noord, oost, zuid, west, of alles daartussen. Bij een qubit geldt: de lengte van de naald bepaalt de kans (zie kaartje 4), en de richting bepaalt of twee pijltjes elkaar versterken (zelfde kant), uitdoven (tegengestelde kant), of een beetje van allebei (schuin).
**Snap je het zo?** Wat bepaalt bij een amplitude de kans: de lengte of de richting van het pijltje? → De lengte. De richting telt pas als pijltjes bij elkaar komen.
**Kies.** Goed: De lengte | Fout: De richting | Allebei evenveel | Geen van beide: dat is toeval
**Waarom heet het "complex"?** Gewoon een ongelukkige naam van een paar honderd jaar oud. Het betekent hier niet "ingewikkeld", maar "samengesteld": een getal dat uit twee stukjes bestaat (een stukje oost-west en een stukje noord-zuid). Je hoeft er voor deze cursus nooit mee te rekenen.
**Ga dieper.** Wiskundigen schrijven zo'n getal als a + b·i, waarbij i "een kwartslag draaien" betekent. Twee keer een kwartslag is een halve slag, en dat is "de andere kant op", dus i × i = −1. Daarom zeggen ze dat i "de wortel uit −1" is. Klinkt raar, maar als draaiing is het logisch.

### Kaartje 7 — De formule ontcijferd: α|0⟩ + β|1⟩
**Uitleg.** In hoofdstuk 1 staat: "De toestand van een qubit is α|0⟩ + β|1⟩". Woord voor woord: **|0⟩** is gewoon een etiket voor "de uitkomst 0" (de rare haakjes zijn een afspraak van natuurkundigen, meer niet). **|1⟩** is het etiket voor "de uitkomst 1". **α** (alfa) en **β** (bèta) zijn de twee pijltjes: α hoort bij 0, β hoort bij 1. Het plusteken betekent hier "en": de qubit heeft een pijltje bij 0 én een pijltje bij 1.
**Beeld.** Lees het als een boodschappenlijstje: "pijltje α bij uitkomst 0, en pijltje β bij uitkomst 1". Voorbeeld: α = 0,6 en β = 0,8. Meet je de qubit, dan krijg je 0 met kans 0,36 en 1 met kans 0,64. Het plusteken is dus geen som: zoals "2 appels + 3 peren" op een boodschappenlijstje ook niet 5 appelperen betekent, maar gewoon "2 appels en 3 peren".
**Snap je het zo?** Wat betekent "|α|² + |β|² = 1"? → De twee kansen samen zijn 1: je krijgt bij het meten altijd óf 0 óf 1. (|α|² betekent: de lengte van α, in het kwadraat.)
**Kies.** Goed: De twee kansen samen zijn 1 | Fout: α en β zijn allebei 1 | De qubit staat altijd op 1 | Alfa plus bèta is 2
**Ga dieper.** De verticale streepjes |α| betekenen "de lengte van het pijltje α", zonder te letten op de richting. Daarom maakt het voor de kans niet uit of α naar links, rechts of schuin wijst.

### Kaartje 8 — Waarom hebben n qubits 2ⁿ amplitudes?
**Uitleg.** Terug naar kaartje 2. Twee gewone bits hebben 4 mogelijke standen (00, 01, 10, 11), maar staan op elk moment in **één** daarvan. Twee qubits hebben voor **elk** van die 4 standen een eigen pijltje, allemaal tegelijk. Drie qubits: 8 standen, dus 8 pijltjes. Met n qubits zijn er 2ⁿ standen, en dus 2ⁿ pijltjes (amplitudes). **Daarom 2ⁿ:** het is gewoon het aantal mogelijke standen uit kaartje 2.
**Beeld.** Gewone bits: een lichtbord waarop één patroon tegelijk brandt. Qubits: hetzelfde bord, maar elk patroon heeft een eigen wijzertje, en alle wijzertjes staan tegelijk ergens. Bij 300 qubits zijn dat meer wijzertjes dan er atomen in het heelal zijn. Geen gewone computer kan die allemaal bijhouden.
**Snap je het zo?** Hoeveel amplitudes hebben 3 qubits? → 8 (2 × 2 × 2), één voor elke stand van 000 tot 111.
**Kies.** Goed: 8 | Fout: 3 | 6 | 9
**Maar let op.** Meet je de qubits, dan krijg je toch maar **één** stand te zien, met de kansen uit de pijltjes. Je kunt die 2ⁿ pijltjes dus niet uitlezen. De kunst is om met interferentie (kaartje 5) te zorgen dat het goede antwoord een lang pijltje heeft. Dat leer je verder in hoofdstuk 1 en 2.

### Kaartje 9 — Hoe weten we dit? Twee echte proeven
**Uitleg.** "De natuur werkt zo" is geen smoes: het is gemeten. **Proef 1, de twee spleten.** Je schiet losse elektronen één voor één op een plaat met twee smalle spleetjes. Achter de plaat legt een scherm elk elektron vast als één stipje. Met **één** spleet open komen er ook stipjes op een plek X. Met **twee** spleten open ontstaat een patroon van strepen, en op X komt **niets** meer. Een extra weg, en toch kom je er minder vaak: met gewone kansen kan dat niet, want een extra route geeft altijd extra kans. Het kan alleen met pijltjes: op X komen een + en een − pijltje samen en doven uit (kaartje 5). Gedaan met losse elektronen (Japan, 1989) en zelfs met hele moleculen van 60 koolstofatomen (Wenen, 1999). **Proef 2, zilveratomen (Duitsland, 1922).** Zilveratomen door een magneet geven geen uitgesmeerde streep maar precies twee vlekken: omhoog of omlaag, nooit ertussen. Meten geeft altijd een hele uitkomst (kaartje 7).
**Beeld.** Kijk naar het plaatje: links één spleet, één vlek. Rechts twee spleten, strepen. De donkere strepen zijn de plekken waar de pijltjes van de twee routes elkaar opheffen.
**Snap je het zo?** Waarom bewijst de proef met twee spleten dat er pijltjes zijn en niet alleen kansen? → Omdat plek X met een extra route mínder stipjes krijgt; kansen kunnen alleen optellen, pijltjes kunnen uitdoven.
**Kies.** Goed: Plek X krijgt met een extra route minder stipjes, en dat kan alleen als routes elkaar uitdoven | Fout: De elektronen botsen in het midden tegen elkaar | De tweede spleet houdt elektronen tegen | Er komen meer stipjes, dus de kans wordt groter
**Ga dieper.** De elektronen gaan er één voor één doorheen, dus ze kunnen niet tegen elkaar botsen. Elk elektron "voelt" allebei de routes. Waarom de natuur zo werkt weet niemand, net zoals niemand weet waarom massa elkaar aantrekt. Dát het zo werkt is honderd jaar lang gemeten, en de chips in je telefoon, lasers, ledlampen en de MRI-scanner zijn met deze regels ontworpen.

### Kaartje 10 — Je snapt het als… (samenvatting)
**Uitleg.** Je kunt dit hoofdstuk in drie zinnen navertellen. **1.** Een gewone bit is óf 0 óf 1, en je kunt hem gewoon aflezen. **2.** Een qubit heeft een pijltje bij 0 en een pijltje bij 1. Kijk je, dan is hij altijd **helemaal** 0 of 1; het pijltje bepaalt alleen de kans (lengte in het kwadraat). **3.** Komen twee routes bij dezelfde uitkomst, dan tellen de pijltjes op: dezelfde kant versterkt, tegengesteld doet uitdoven (kans 0). Met gewone kansen kan dat niet, en de proef met twee spleten laat zien dat de natuur het echt doet.
**Beeld.** Een dimmer lijkt op een qubit, maar klopt maar half. **Wat klopt:** een dimmer heeft standen tussen uit en aan, zoals een pijltje tussen 0 en 1. **Wat niet klopt:** een dimmer op de helft geeft half licht, en dat zie je. Een qubit zie je nooit half: de lamp springt bij het kijken helemaal aan of uit, met een kans die van de knop afhangt. En twee dimmers kunnen elkaar nooit donker maken; twee pijltjes wel.
**Snap je het zo?** Een qubit staat "op de helft". Wat zie je als je meet? → Óf 0 óf 1, elk met kans 0,5. Nooit "half".
**Kies.** Goed: Óf 0 óf 1, elk met kans 0,5 | Fout: Een half lichtje: 0,5 | Allebei tegelijk | Niets, want hij staat tussenin
**Ga dieper.** Vind je het ingewikkeld? Dat is logisch: het gaat tegen alles in wat je dagelijks ziet. Natuurkundigen vonden het honderd jaar geleden ook absurd. Het helpt om het niet te "zien", maar de drie regels te onthouden: pijltjes, kijken = 0 of 1, pijltjes kunnen uitdoven.

## Oefenvragen

**M1** V: Hoeveel bits zitten er in één byte?
A: 8
Fout: 2 | 10 | 256
💡 Een byte is een vast rijtje knopjes. Denk aan de letter A: 01000001. Tel de cijfers.
U: Een byte is 8 bits. 256 is het aantal standen dat een byte kan hebben (2⁸), niet het aantal bits. 2 en 10 zijn gewoon geen byte.

**M2** V: Waarom verdubbelt het aantal standen bij elk extra knopje?
A: Het nieuwe knopje kan uit of aan staan, en dat kan bij elke stand die je al had: dus twee keer zoveel.
Fout: Omdat elk knopje twee draadjes heeft | Omdat computers altijd in paren werken | Het verdubbelt niet: er komen er steeds 2 bij.
💡 Schrijf de standen van 2 knopjes op. Zet er een derde knopje vóór: wat kan dat knopje doen bij elke oude stand?
U: Alle oude standen komen twee keer terug: één keer met het nieuwe knopje uit, één keer aan. "Er komen er 2 bij" klopt niet: van 4 naar 8 is er 4 bij. Draadjes en paren hebben er niets mee te maken.

**M3** V: Een rij van 10 knopjes. Hoeveel standen zijn er ongeveer?
A: Ongeveer duizend (1024)
Fout: 20 | 100 | 10
💡 Verdubbel tien keer, beginnend bij 1: 2, 4, 8, 16, …
U: 2¹⁰ = 1024. 20 is 10 × 2 (optellen in plaats van verdubbelen), 100 is 10 × 10, en 10 is het aantal knopjes, niet het aantal standen.

**M4** V: Een oneerlijke munt valt in 80% van de keren op kop. Wat is de kans op munt, als getal tussen 0 en 1?
A: 0,2
Fout: 0,8 | 1,2 | 0,5
💡 Alle mogelijkheden samen hebben kans 1.
U: Kop en munt samen moeten 1 zijn: 1 − 0,8 = 0,2. 0,8 is de kans op kop, 0,5 geldt alleen voor een eerlijke munt, en 1,2 kan niet: een kans is nooit groter dan 1.

**M5** V: Wat is een amplitude, in gewone taal?
A: Een soort pijltje bij een uitkomst; de lengte ervan in het kwadraat is de kans op die uitkomst.
Fout: Gewoon een ander woord voor kans | Het aantal qubits in een computer | Hoe hard een qubit trilt, in decibel.
💡 Kijk naar kaartje 4: hoe kom je van het pijltje bij de kans?
U: Een amplitude is géén kans: je moet hem eerst kwadrateren, en hij mag negatief zijn, een kans niet. Het aantal qubits en decibellen hebben er niets mee te maken (amplitude wordt bij geluid wel gebruikt voor de grootte van een golf, maar hier gaat het om kansen).

**M6** V: Een pijltje (amplitude) heeft lengte 0,6. Hoe groot is de kans op die uitkomst?
A: 0,36
Fout: 0,6 | 1,2 | 0,3
💡 Kans = lengte keer zichzelf.
U: 0,6 × 0,6 = 0,36. 0,6 is de lengte zelf (vergeten te kwadrateren), 1,2 is 0,6 + 0,6 en 0,3 is de helft: allebei niet het kwadraat.

**M7** V: Waarom is het zo belangrijk dat amplitudes negatief mogen zijn?
A: Dan kunnen twee routes naar dezelfde uitkomst elkaar uitdoven, zodat foute antwoorden weinig kans krijgen.
Fout: Dan kan een kans negatief worden | Dan rekent de computer sneller met min-getallen | Het is niet belangrijk, het is alleen een notatie.
💡 Wat gebeurt er als je +0,5 en −0,5 optelt? En kan dat met kansen?
U: Pijltjes die tegengesteld wijzen heffen elkaar op (interferentie), en daar draait elk quantumalgoritme om. Een kans wordt nooit negatief: die komt pas na het kwadrateren. Sneller rekenen met min-getallen bestaat niet, en "alleen notatie" mist de kern.

**M8** V: Wat is een "complex getal", zoals bedoeld bij amplitudes?
A: Een pijltje met een lengte en een richting, dat alle kanten op mag wijzen.
Fout: Een heel lang getal met veel cijfers | Een getal dat te ingewikkeld is om uit te rekenen | Een getal dat alleen negatief kan zijn.
💡 Gewone getallen liggen op een lijn (links of rechts). Wat mag een complex getal extra?
U: Complex betekent hier "samengesteld": een pijltje in het vlak, als een kompasnaald. Het heeft niets met lengte in cijfers of moeilijkheid te maken, en het kan alle kanten op, niet alleen negatief.

**M9** V: Bij twee amplitudes: wat doet de richting van de pijltjes?
A: Die bepaalt of de pijltjes elkaar versterken (zelfde kant) of uitdoven (tegengestelde kant) als ze samenkomen.
Fout: De richting bepaalt direct de kans | De richting zegt hoeveel qubits er zijn | De richting doet niets, alleen de lengte telt altijd.
💡 Kaartje 6: wat bepaalt de lengte, en wat bepaalt de richting?
U: De lengte geeft de kans; de richting telt pas als pijltjes bij elkaar komen (interferentie). "Doet niets" is dus fout, en met het aantal qubits heeft het niets te maken.

**M10** V: Wat betekent |0⟩ in de formule α|0⟩ + β|1⟩?
A: Een etiket voor "de uitkomst 0"
Fout: Het getal nul tussen haakjes, dus niets | De kans op 0 | Een qubit die kapot is.
💡 Natuurkundigen zetten een uitkomst tussen | en ⟩. Wat staat er dan eigenlijk?
U: De haakjes zijn een afspraak: |0⟩ is "de stand 0". De kans op 0 is |α|² (de lengte van het pijltje α, in het kwadraat). Met "niets" of een kapotte qubit heeft het niets te maken.

**M11** V: α = 0,6 en β = 0,8. Klopt dat, en wat krijg je bij het meten?
A: Het klopt (0,36 + 0,64 = 1): je krijgt 0 met kans 0,36 en 1 met kans 0,64.
Fout: Het klopt niet, want 0,6 + 0,8 is meer dan 1 | Je krijgt 0,6 en 0,8 tegelijk | Je krijgt altijd 1, want β is groter.
💡 Je moet niet de pijltjes optellen, maar de kansen. Hoe kom je van pijltje naar kans?
U: De kwadraten moeten samen 1 zijn, niet de pijltjes zelf: 0,36 + 0,64 = 1. Meten geeft altijd één uitkomst, nooit allebei. β is groter, dus 1 is waarschijnlijker, maar niet zeker.

**M12** V: Waarom hebben 3 qubits 8 amplitudes?
A: 3 knopjes hebben 8 mogelijke standen (2 × 2 × 2), en elke stand krijgt een eigen pijltje.
Fout: Omdat elke qubit 8 kanten heeft | Omdat 3 + 5 = 8 | Dat klopt niet: 3 qubits hebben 6 amplitudes (2 per qubit).
💡 Schrijf alle standen op van 000 tot 111. Hoeveel zijn het er?
U: Er is één amplitude per mogelijke stand: 000, 001, 010, 011, 100, 101, 110, 111 = 8. "2 per qubit" (6) is de klassieke denkfout: de pijltjes horen bij de hele stand, niet bij elke qubit apart. Daarom groeit het zo snel.

**M13** V: 300 qubits hebben meer amplitudes dan er atomen in het heelal zijn. Kun je die allemaal uitlezen?
A: Nee: meten geeft één stand; het algoritme moet zorgen dat het goede antwoord een lang pijltje heeft.
Fout: Ja, dat is precies waarom quantumcomputers zo snel zijn | Ja, als je maar lang genoeg meet | Nee, want quantumcomputers kunnen helemaal niets uitlezen.
💡 Wat krijg je te zien als je meet: alle pijltjes, of één uitkomst?
U: Je ziet bij elke meting één stand van 300 bits. "Alles uitlezen" is de grote misvatting. Wel kun je iets uitlezen: één uitkomst per keer, en interferentie maakt het goede antwoord waarschijnlijk.

**M14** V: In de proef met twee spleten komt op plek X niets meer als beide spleten open zijn. Wat bewijst dat?
A: Dat de routes pijltjes meebrengen die elkaar kunnen uitdoven.
Fout: Dat de elektronen tegen elkaar botsen | Dat de tweede spleet de elektronen tegenhoudt | Dat de kansen van de twee routes optellen.
💡 Met één spleet kwamen er wél stipjes op X. Kan een extra route met gewone kansen de kans kleiner maken?
U: Kansen kunnen alleen optellen: een extra route zou meer stipjes geven. Minder kan alleen als een + en een − pijltje elkaar opheffen. Botsen kan niet: de elektronen gaan er één voor één doorheen.

**M15** V: Zilveratomen door een magneet gaven precies twee vlekken, nooit iets ertussen. Wat laat dat zien?
A: Meten geeft altijd een hele uitkomst (zoals 0 of 1), nooit iets halfs.
Fout: Dat zilver magnetisch is en verder niets | Dat atomen altijd omhoog gaan | Dat de kans altijd 0,5 is.
💡 Denk aan kaartje 10: wat zie je als je een qubit meet die "op de helft" staat?
U: Je verwachtte een uitgesmeerde streep (elk atoom een beetje anders), maar er kwamen maar twee standen uit. Zo werkt meten bij een qubit ook: altijd 0 of 1.

**M16** V: Waarin gaat de vergelijking "een qubit is een dimmer" mank?
A: Een dimmer op de helft geeft half licht; een qubit geeft bij het kijken altijd helemaal 0 of 1.
Fout: Een dimmer heeft geen tussenstanden | Een qubit heeft geen tussenstanden | Er is geen verschil: een qubit is gewoon een dimmer.
💡 Wat zie je bij een dimmer op de helft, en wat zie je bij een qubit op de helft?
U: De tussenstand bij een qubit zie je nooit: hij bepaalt alleen de kans. Daarnaast kunnen twee dimmers elkaar niet uitdoven, twee pijltjes wel.

**I1** (invul, getal) V: Hoeveel standen heeft een rij van 4 knopjes? A: 16.
💡 2 × 2 × 2 × 2.
U: Elk knopje verdubbelt: 2, 4, 8, 16.

**I2** (invul, getal) V: Een amplitude heeft lengte 0,5. Hoe groot is de kans, als getal tussen 0 en 1? A: 0,25.
💡 Lengte keer zichzelf.
U: 0,5 × 0,5 = 0,25, dus 25%.

**I3** (invul, woord) V: Als pijltjes van routes naar dezelfde uitkomst elkaar versterken of uitdoven, heet dat … A: interferentie.
💡 Kaartje 5, Ga dieper: welk woord gebruikten we voor versterken en uitdoven, zoals golven in het bad?
U: Interferentie: golven (en amplitudes) kunnen elkaar versterken of uitdoven.

## Eindcheck ("berg"): alle doelen één keer
Alle vragen één keer goed. Aanbevolen bergnaam: "Het basiskamp".

## Bronnen en dateringen (stand 6 dec 2026)
- Geen nieuws, alleen basiskennis: binair tellen, kansrekening, en de standaarduitleg van amplitudes en interferentie zoals in elke inleiding in de quantummechanica (bijvoorbeeld Feynman, *QED*, en de cursussen van IBM Quantum Learning).
- Proeven: dubbele spleet met losse elektronen (Tonomura e.a., Hitachi, 1989), met C60-moleculen (Arndt, Zeilinger e.a., Wenen, 1999); Stern-Gerlach-proef met zilveratomen (Frankfurt, 1922).
- Dit hoofdstuk is toegevoegd op verzoek van een cursist die bleef hangen bij "amplitude", "2ⁿ" en "complex getal" in hoofdstuk 1.
