# BOUW: paginanaam = quantum-h1.html | titel = "Quantum: bits en qubits"
# Wat een qubit is, wat superpositie en verstrengeling wél (en niet) betekenen, en waarom quantumcomputers zo moeilijk te bouwen zijn.

Stand van zaken: begin december 2026. Harde cijfers hebben een bron; schattingen en meningen zijn zo gemarkeerd.

## Leerdoelen
Na dit hoofdstuk kun je…
1. uitleggen wat het verschil is tussen een bit en een qubit, in gewone taal;
2. uitleggen wat superpositie is en waarom "een qubit is tegelijk 0 en 1" een halve waarheid is;
3. uitleggen wat verstrengeling is (en wat het niet is: geen sneller-dan-licht-berichten);
4. uitleggen waarom qubits breekbaar zijn (ruis, decoherentie) en waarom foutcorrectie nodig is;
5. het verschil noemen tussen een fysieke en een logische qubit, en waarom een aantal qubits op zich weinig zegt.

## Leerpad (kaartjes)

### Kaartje 1 — De gewone bit: een lichtknopje
**Uitleg.** Elke computer die je kent rekent met bits. Een bit is een knopje dat aan (1) of uit (0) staat. Je foto's, je spelletjes, je bankapp: alles is een heel lange rij van die nulletjes en eentjes. Een telefoon heeft er tientallen miljarden.
**Beeld.** Een rij van 3 lichtknopjes kan 8 standen hebben (000, 001, … 111), maar op één moment staat er maar één stand aan. Wil je alle 8 uitproberen, dan doe je dat na elkaar.
**Snap je het zo?** Hoeveel verschillende standen heeft een rij van 4 knopjes? → 16 (2×2×2×2). Op één moment is het er altijd maar één.
**Kies.** Goed: 16 | Fout: 8 | 4 | 32
**Ga dieper.** Een rij van n bits heeft 2ⁿ standen. Bij 300 bits zijn dat meer standen dan er atomen in het zichtbare heelal zijn (ongeveer 10⁸⁰). Een gewone computer kan er die toch niet allemaal tegelijk "vasthouden": hij heeft per moment één stand.

### Kaartje 2 — De qubit: een munt die draait
**Uitleg.** Een qubit ("quantumbit") is een heel klein deeltje of circuitje (een atoom, een ion, een piepklein supergeleidend lusje) dat zich gedraagt volgens de regels van de quantummechanica. Net als een bit heeft hij twee "standen" die we |0⟩ en |1⟩ noemen. Maar zolang je niet kijkt, hoeft hij niet in één van de twee te zitten.
**Beeld.** Een munt die op tafel ligt is kop of munt. Een munt die ronddraait is nog geen van beide. Pas als je hem grijpt, krijg je kop óf munt. Een draaiende munt is een grove vergelijking, geen exact plaatje.
**Snap je het zo?** Wat is het verschil tussen een munt op tafel en een draaiende munt? → Op tafel ligt het vast; draaiend is het nog open tot je kijkt.
**Kies.** Goed: Op tafel ligt het vast, draaiend is het nog open | Fout: Op tafel is het open, draaiend ligt het vast | Draaiend is hij kop én munt tegelijk | Er is geen verschil tot hij stilligt
**Ga dieper.** De toestand van een qubit is α|0⟩ + β|1⟩, met α en β "amplitudes" (getallen die ook negatief of complex mogen zijn) en |α|² + |β|² = 1. Meten geeft 0 met kans |α|² en 1 met kans |β|². Je kunt dat plaatsen op een bol (de Blochbol): de noordpool is 0, de zuidpool is 1, alles daartussen is een superpositie.

### Kaartje 3 — Superpositie: niet "alles tegelijk", maar een kansgolf
**Uitleg.** "Een qubit is tegelijk 0 en 1" hoor je vaak, en het klopt maar half. Beter: een qubit zit in een mengsel van beide mogelijkheden, met een bepaalde kans op elk, en je krijgt altijd maar één antwoord als je meet. Een quantumcomputer kan dus niet gewoon "alle antwoorden tegelijk uitlezen".
**Wat wél kan.** Omdat de amplitudes ook negatief kunnen zijn, kunnen goede routes elkaar versterken en foute routes elkaar uitdoven (interferentie, zoals golven in een bad). Een quantumalgoritme is zo ontworpen dat aan het eind het goede antwoord een grote kans heeft. Dat is de truc, niet "alles tegelijk proberen".
**Beeld.** Twee golven in water: valt een top op een top, dan wordt de golf hoger; valt een top op een dal, dan is er niets meer.
**Snap je het zo?** Waarom is "een quantumcomputer probeert alle mogelijkheden tegelijk en pakt de beste" misleidend? → Bij het meten krijg je maar één uitkomst; het ontwerp moet ervoor zorgen dat de goede uitkomst de meeste kans krijgt.
**Kies.** Goed: Je meet maar één uitkomst; het ontwerp moet de goede versterken | Fout: Hij probeert juist maar één mogelijkheid tegelijk | Hij probeert alles, maar dat kost te veel stroom | Hij kan alleen ja/nee-vragen beantwoorden
**Ga dieper.** n qubits hebben 2ⁿ amplitudes. Dat is waarom een gewone computer quantum niet makkelijk kan nabootsen: bij ongeveer 50 tot 60 qubits kost bijhouden van alle amplitudes al een supercomputer, bij 300 is het onmogelijk. Maar uitlezen levert maar n bits op. De kunst is een algoritme waarbij interferentie de rekenkracht omzet in een bruikbaar antwoord. Dat lukt maar voor bepaalde problemen (zie hoofdstuk 2).

### Kaartje 4 — Verstrengeling: twee qubits die één verhaal vormen
**Uitleg.** Twee verstrengelde qubits horen bij elkaar als één geheel. Meet je de ene en krijg je 0, dan weet je meteen dat de andere ook 0 is (bij een bepaald soort verstrengeling), hoe ver ze ook uit elkaar zijn. Vóór het meten hadden ze allebei geen vaste waarde; ze hadden alleen een gezamenlijk verband.
**Beeld.** Twee handschoenen in twee gesloten dozen. Kijk je in de ene en vind je links, dan weet je dat de andere rechts is. Let op: dit plaatje is te zwak, want bij handschoenen lag het al vast vóórdat je keek. Bij verstrengeling is dat bewezen niet zo (Bell-experimenten, Nobelprijs natuurkunde 2022).
**Wat niet kan.** Je kunt er geen bericht sneller dan licht mee sturen: wat jij meet, is zelf willekeurig. Pas als je later je resultaat vergelijkt met dat van de ander (via gewone communicatie) zie je het verband.
**Waarom het ertoe doet.** Verstrengeling is wat qubits samen méér laat doen dan losse qubits: de amplitudes van het hele stel hangen aan elkaar. Zonder verstrengeling kun je quantum goed nabootsen op een gewone computer.
**Snap je het zo?** Kun je met verstrengelde qubits berichten sneller dan licht versturen? → Nee: elke meting is op zich willekeurig; het verband zie je pas bij vergelijken.
**Kies.** Goed: Nee, elke meting is op zich willekeurig | Fout: Ja, de meting verandert de andere qubit direct | Ja, maar alleen over korte afstanden | Nee, want verstrengeling werkt alleen dichtbij
**Ga dieper.** Het standaardvoorbeeld is de Bell-toestand (|00⟩ + |11⟩)/√2. Elke afzonderlijke qubit lijkt volkomen willekeurig, alleen de combinatie is gekoppeld. Een quantumcomputer krijgt zijn kracht uit het opbouwen van uitgebreide verstrengeling over veel qubits.

### Kaartje 5 — Waarom is het zo moeilijk? Ruis en decoherentie
**Uitleg.** Qubits zijn extreem gevoelig. Een verdwaald atoom, een beetje warmte, een trilling of straling uit de ruimte kan de fragiele toestand verstoren: dat heet **decoherentie**. De qubit "raakt zijn quantum-eigenschappen kwijt" en gedraagt zich als een gewone, onbruikbare bit.
**Daarom:** supergeleidende qubits (Google, IBM) draaien in een koelkast die kouder is dan de ruimte (ongeveer 0,01 graden boven het absolute nulpunt). Ionen en atomen (IonQ, Quantinuum, QuEra, Atom Computing) hangen in een vacuüm, vastgehouden met lasers of elektrische velden.
**Beeld.** Bouwen met een kaartenhuis tijdens een aardbeving: elke bewerking is een stapel erbij, en elke trilling kan alles laten instorten.
**Cijfers (orde van grootte).** Goede quantumpoorten hebben nu een foutkans van ongeveer 1 op 1000 tot 1 op 10 000 per stap (bronnen: Quantinuum meldt ruim 99,9% voor twee-qubitpoorten op zijn Helios-systeem, november 2025). Een nuttig algoritme heeft miljarden stappen nodig, dus zonder correctie gaat het altijd mis.
**Snap je het zo?** Waarom staan veel quantumcomputers in een extreem koude koelkast of in een vacuüm? → Om de qubits te beschermen tegen warmte, trillingen en botsingen die ze verstoren.
**Kies.** Goed: Om warmte, trillingen en botsingen weg te houden | Fout: Omdat de chips anders smelten door het rekenen | Zodat de qubits sneller kunnen rekenen | Om ze af te schermen tegen hackers

### Kaartje 6 — Foutcorrectie: veel domme qubits maken één slimme
**Uitleg.** Je kunt een qubit niet zomaar kopiëren om te controleren (dat verbiedt de quantummechanica, "no-cloning"). Maar je kunt de informatie van één **logische qubit** verstoppen in de verstrengeling van veel **fysieke qubits**, en steeds kleine controlemetingen doen die alleen zeggen óf er een fout is, niet wat er in de qubit zit. Wordt een fout gevonden, dan herstel je hem.
**Beeld.** Een geheim in een groep: vertel je het aan 9 mensen en één fluistert het verkeerd door, dan wint de meerderheid. Het geheim is veilig zolang de meeste mensen het goed hebben.
**Belangrijk.** Als de fysieke qubits goed genoeg zijn, maakt een grotere groep de logische qubit steeds betrouwbaarder. Dat is de "drempel". Google liet dit eind 2024 met zijn Willow-chip zien: grotere codes gaven minder fouten (Google Quantum AI, Nature, 2024).
**Wat het kost.** Tot nu toe 100 tot 1000 fysieke qubits (of meer) per logische qubit, afhankelijk van de techniek. Nieuwere codes (qLDPC, zie Ga dieper) willen dat flink omlaag brengen.
**Snap je het zo?** Wat is het verschil tussen een fysieke en een logische qubit? → Fysiek = het echte, foutgevoelige onderdeel. Logisch = één betrouwbare qubit die uit veel fysieke bestaat.
**Kies.** Goed: Logisch = één betrouwbare qubit gemaakt van veel fysieke | Fout: Fysiek = één betrouwbare qubit gemaakt van veel logische | Logisch = een qubit van licht, fysiek = van metaal | Er is geen verschil, het zijn twee namen
**Ga dieper.** De bekendste code is de surface code (qubits op een rooster, buren controleren elkaar). Een nieuwere familie, qLDPC-codes, heeft veel minder fysieke qubits per logische nodig maar vraagt dat qubits ook met verder weg gelegen qubits kunnen verbinden. IBM bouwt hierop (de "bivariate bicycle"-code). Het uitlezen van de controles én het bepalen van de fout gebeurt in een **decoder** die razendsnel moet zijn (microseconden).

### Kaartje 7 — Hoe ver zijn we? Eerlijk lezen van "aantal qubits"
**Uitleg.** Headlines zeggen "1000 qubits!". Maar het getal alleen zegt weinig. Vraag altijd: (1) fysiek of logisch? (2) hoe goed zijn de poorten (foutkans)? (3) hoe goed zijn ze verbonden? (4) hoe lang blijven ze goed? (5) wat is er mee uitgerekend?
**Stand eind 2026 (gedateerde voorbeelden, uit bedrijfsberichten; onafhankelijk nog niet altijd bevestigd):**
- Quantinuum: Helios, 98 fysieke qubits (gevangen ionen), november 2025; daarop 48 foutgecorrigeerde logische qubits gemeld (2 fysieke per logische). In oktober 2026 meldde Quantinuum een logische betrouwbaarheid van 99,9995% (ongeveer 5 fouten per miljoen bewerkingen) met een andere code die tot 37 fysieke qubits per logische gebruikt (HPCwire en The Quantum Insider, 19 okt 2026; eigen claim van het bedrijf). Zie je het patroon? Minder fysieke qubits per logische = meer logische qubits, maar minder bescherming.
- IBM en Univ. of Chicago: een experiment met 70 logische qubits dat volgens hen niet klassiek na te bootsen is (IBM-persbericht, 30 juli 2026). "Quantumvoordeel" bij een kunstmatige taak, niet bij een praktisch probleem.
- Google: Willow (105 fysieke qubits, 2024); in maart 2026 kondigde Google aan ook aan neutrale-atomen-quantumcomputing te gaan werken naast supergeleidende qubits (Google-blog, maart 2026).
**Belangrijk.** Dit zijn demonstraties, geen machines die iets nuttigs doen dat een gewone computer niet kan. Een quantumcomputer die versleuteling kraakt vraagt veel meer (hoofdstuk 4).
**Snap je het zo?** Waarom zegt "1000 qubits" op zich weinig? → Niet duidelijk of ze fysiek of logisch zijn, en niet hoe foutgevoelig; zonder foutcorrectie zijn veel qubits nog onbruikbaar voor lange berekeningen.
**Kies.** Goed: Onduidelijk of ze fysiek of logisch zijn, en hoe foutgevoelig | Fout: 1000 qubits is te weinig voor elke berekening | Bedrijven tellen hun qubits altijd dubbel | Meer qubits maakt een computer altijd trager
**Ga dieper.** Er zijn twee uitleggen van "voordeel": (a) een taak die een quantumcomputer sneller doet dan welke bekende klassieke methode ook (vaak daarna door theoretici met slimme klassieke trucs deels ingehaald), en (b) nuttig voordeel. Nuttig voordeel (bijv. in scheikunde of materialen) is eind 2026 nog niet overtuigend aangetoond. Wees dus kritisch bij "een supercomputer zou er 10 septiljoen jaar over doen" (Googles claim bij Willow, december 2024, op een random-circuit-benchmark: een taak zonder praktisch nut).

## Oefenvragen

Formaat: V = vraag, A = goed antwoord (eerste optie), fout = andere opties, 💡 = hint (denkstap, nooit het antwoord), U = uitleg (inclusief waarom fout fout is).

**M1** V: Wat is het belangrijkste verschil tussen een bit en een qubit?
A: Een bit is 0 of 1; een qubit kan in een superpositie zitten, een mengsel met een kans op 0 en een kans op 1, totdat je meet.
Fout: Een qubit is gewoon een kleinere bit | Een qubit is altijd tegelijk 0 én 1, met allebei de antwoorden uitleesbaar | Een qubit heeft drie standen: 0, 1 en 2.
💡 Denk aan de draaiende munt: wat is hij vóór je kijkt, en wat krijg je als je hem grijpt?
U: Een qubit zit vóór de meting in een superpositie, maar de meting geeft altijd één uitkomst (0 of 1). "Kleinere bit" en "drie standen" zijn simpelweg niet wat een qubit is. "Allebei uitleesbaar" is de beroemde misvatting.

**M2** V: Waarom is "een quantumcomputer probeert alle antwoorden tegelijk" misleidend?
A: Bij het meten krijg je maar één uitkomst; het algoritme moet ervoor zorgen dat het goede antwoord de meeste kans krijgt.
Fout: Omdat een quantumcomputer helemaal niets sneller kan | Omdat quantumcomputers alleen één antwoord tegelijk kunnen berekenen, net als gewone | Omdat de antwoorden worden uitgedoofd door het koelen.
💡 Wat levert uitlezen op? Hoeveel bits krijg je er uit?
U: Het uitlezen levert n bits op, niet 2ⁿ. Interferentie moet het goede antwoord versterken. "Niets sneller" klopt niet: voor sommige problemen (hoofdstuk 2) is quantum veel sneller. Het koelen heeft er niets mee te maken.

**M3** V: Twee qubits zijn verstrengeld. Kun je daar een bericht sneller dan het licht mee sturen?
A: Nee: elke meting is op zich willekeurig; het verband zie je pas als je de resultaten vergelijkt via gewone communicatie.
Fout: Ja, de ene qubit verandert direct de andere en dat is een bericht | Ja, maar alleen over korte afstand | Nee, want verstrengelde qubits gaan niet sneller dan geluid.
💡 Wat meet jij zelf: iets wat jij kiest, of iets willekeurigs?
U: Jij kunt de uitkomst van je meting niet kiezen, dus je kunt er geen informatie mee versturen. Afstand speelt geen rol. De laatste optie noemt geluid; dat is niet het punt.

**M4** V: Wat is decoherentie?
A: Het verlies van de fragiele quantumtoestand door invloed van de omgeving (warmte, trillingen, straling).
Fout: Het aantal qubits dat een chip heeft | Het uitlezen van een qubit | Het kopiëren van een qubit.
💡 Denk aan het kaartenhuis tijdens een aardbeving.
U: Decoherentie is de verstoring door de omgeving. De foute opties: uitlezen heet meten; kopiëren is verboden (no-cloning); het aantal qubits is gewoon de grootte van de chip.

**M5** V: Waarom kun je een qubit niet gewoon kopiëren om fouten te controleren?
A: De quantummechanica verbiedt het kopiëren van een onbekende quantumtoestand (no-cloning); je moet de informatie slim spreiden over veel qubits.
Fout: Omdat kopiëren te duur is | Omdat qubits te klein zijn om aan te raken | Omdat een kopie altijd een fout bevat die even groot is.
💡 Het is een natuurregel, geen kostenvraag.
U: No-cloning is een fundamentele regel. Daarom gebruikt foutcorrectie verstrengeling en controles die alleen "is er een fout?" meten. Het is dus geen kwestie van geld ("te duur"), niet van afmeting ("te klein"), en een kopie "met even grote fout" bestaat niet, want een kopie kan helemaal niet.

**M6** V: Een bedrijf meldt "1000 qubits". Wat vraag je als eerste?
A: Zijn het fysieke of logische qubits, en hoe goed zijn ze (foutkans)?
Fout: Hoe groot is het gebouw? | Welke kleur heeft de chip? | In welke taal is hij geprogrammeerd?
💡 Denk aan de vijf vragen van kaartje 7.
U: Het getal zegt weinig zonder kwaliteit en soort. De andere opties zeggen niets over wat de machine kan.

**M7** V: Wat is een logische qubit?
A: Eén betrouwbare qubit, opgebouwd uit veel samenwerkende fysieke qubits met foutcorrectie.
Fout: Een qubit die alleen logische poorten kan doen | Een qubit in een supergeleidende chip | Een qubit die nooit verstrengeld is.
💡 Denk aan het geheim dat je aan 9 mensen vertelt.
U: Logisch betekent hier "foutgecorrigeerd", niet "van logica" (dus niet "alleen logische poorten"). Het type techniek (supergeleidend) maakt een qubit niet logisch. En "nooit verstrengeld" is juist omgekeerd: een logische qubit bestaat uit verstrengelde fysieke qubits.

**M8** V: Waarom zijn grotere foutcorrectiecodes alleen nuttig als de fysieke qubits goed genoeg zijn?
A: Onder een bepaalde foutkans (de drempel) verbetert een grotere code de logische qubit; boven de drempel maakt meer qubits het juist erger.
Fout: Omdat meer qubits altijd meer ruis geven | Omdat grotere codes alleen werken in het donker | Omdat de drempel bepaalt hoe groot de koelkast moet zijn.
💡 Meer mensen in de groep helpt alleen als de meeste ervan het geheim goed doorgeven.
U: Dat is het drempelidee. Google liet in 2024 zien dat Willow onder de drempel zat. "Altijd meer ruis" is fout: onder de drempel geeft een grotere code juist mínder logische fouten. Het donker en de grootte van de koelkast hebben niets met de drempel te maken; de drempel is een foutkans.

**I1** (invul, getal) V: Hoeveel verschillende standen heeft een rij van 5 gewone bits (op één moment is er maar één aan)? A: 32.
💡 Elke bit verdubbelt het aantal mogelijkheden: 2 × 2 × …
U: 2⁵ = 32. Bij 5 qubits zijn er ook 32 amplitudes, maar die tellen allemaal tegelijk mee in de berekening.

**I2** (invul, getal) V: Een logische qubit kost in een bepaalde code 100 fysieke qubits. Hoeveel fysieke qubits heb je dan nodig voor 50 logische? A: 5000.
💡 Vermenigvuldig.
U: 100 × 50 = 5000. Daarom is de verhouding fysiek:logisch zo belangrijk.

**I3** (invul, woord) V: Het verlies van quantum-eigenschappen door de omgeving heet … A: decoherentie.
💡 Kijk bij kaartje 5: welk woord gebruikten we voor "de quantumtoestand raakt kwijt door de omgeving"?
U: Decoherentie: de omgeving (warmte, trilling, straling) verstoort de fragiele quantumtoestand.

## Spel-ideeën
1. **Mythe of feit?** Een stelling per ronde ("Een qubit is tegelijk 0 en 1", "Verstrengeling stuurt berichten", "1000 qubits = 1000 bruikbare qubits", "Foutcorrectie kost veel qubits") — sorteer in Mythe / Feit / Half waar. Na elk antwoord de uitleg uit het kaartje.
2. **Headline-detective.** Korte nepkoppen over qubit-aantallen; de speler kiest welke vraag uit kaartje 7 het eerst gesteld moet worden (fysiek/logisch, foutkans, wat is berekend).
3. **Foutcorrectie-meerderheid** (mini): 9 poppetjes fluisteren een bit door; sommige flippen. Speler telt de meerderheid. Uitleg waarom meer helpers meer zekerheid geven.

## Eindcheck ("berg"): alle doelen één keer
Kamp 1 (qubit en superpositie): M1, M2, I1. Kamp 2 (verstrengeling): M3. Kamp 3 (ruis en foutcorrectie): M4, M5, M8, I3. Kamp 4 (fysiek/logisch, lezen van nieuws): M6, M7, I2. Doel: alle vragen één keer goed. Aanbevolen bergnaam: "De koude koelkast".

## Bronnen en dateringen (stand 5 dec 2026)
- Google Quantum AI, "Quantum error correction below the surface code threshold", Nature (dec 2024), Willow 105 qubits.
- Quantinuum Helios: persbericht en arXiv 2511.05465 (nov 2025); 48 logische qubits gemeld. Oktober 2026: 99,9995% logische betrouwbaarheid met een kleurcode (HPCwire, The Quantum Insider, 19 okt 2026; bedrijfsclaim). Let op: tel foutdetectie en foutcorrectie niet door elkaar.
- IBM, 30 juli 2026, samen met Univ. of Chicago: 70 logische qubits, 2415 logische tweequbitpoorten, "quantumvoordeel op logisch circuit" (IBM Newsroom; UChicago News). Eigen claim; circuits staan open op IBM's Quantum Advantage Tracker zodat anderen het klassiek kunnen proberen te evenaren.
- Google-blogs 24 maart 2026 (neutrale atomen naast supergeleiding, team in Boulder) en 25 maart 2026 (eigen PQC-migratie in 2029).
- Review 5 dec 2026: feiten hierboven nagezocht via webzoekopdrachten; het eerdere "maart 2026"-bericht over Quantinuum is vervangen door het beter gedocumenteerde resultaat van oktober 2026.
- Bell-experimenten: Nobelprijs natuurkunde 2022.
- Onzekerheid: "quantumvoordeel"-claims worden vaak later deels klassiek ingehaald; behandel bedrijfsclaims als claim, niet als feit.
