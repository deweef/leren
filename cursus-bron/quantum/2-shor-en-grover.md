# BOUW: paginanaam = quantum-h2.html | titel = "Quantum: de twee recepten (Shor en Grover)"
# Wat Shor en Grover doen, waarom Shor versleuteling bedreigt, waarom Grover veel minder dreigt, en waar quantumcomputers niet goed in zijn.

Stand: december 2026.

## Leerdoelen
Na dit hoofdstuk kun je…
1. uitleggen dat een quantumcomputer niet "alles sneller" doet, maar voor bepaalde problemen een slim recept heeft;
2. uitleggen wat het algoritme van Shor doet (factoriseren, discrete logaritme) en waarom dat versleuteling raakt;
3. uitleggen wat het algoritme van Grover doet (zoeken met een kwadratische versnelling) en waarom dat veel minder gevaarlijk is;
4. het verschil tussen "exponentieel" en "kwadratisch" sneller in een beeld uitleggen;
5. noemen waar quantum waarschijnlijk niet helpt (bijv. gewone rekenwerk, video's, de meeste AI-training).

## Leerpad (kaartjes)

### Kaartje 1 — Een quantumcomputer is geen supersnelle laptop
**Uitleg.** Een quantumcomputer is geen snellere versie van wat je al hebt. Hij is goed in een paar heel specifieke soorten problemen waar de quantumregels een snelle route openen. Voor je mail, je spelletjes, je foto's of het meeste rekenwerk bij bedrijven verandert er niets.
**Beeld.** Een speciale sleutel die één soort slot heel snel opent. Voor andere sloten is hij nutteloos.
**Snap je het zo?** Maakt een quantumcomputer je spelletjes sneller? → Nee: alleen voor bepaalde problemen is er een slim quantumrecept.
**Kies.** Goed: Nee, alleen bepaalde problemen hebben een quantumrecept | Fout: Ja, alles gaat ongeveer duizend keer sneller | Ja, maar alleen met heel veel qubits | Nee, want hij kan geen beeld tonen
**Ga dieper.** Er bestaat nog geen bewijs dat quantumcomputers alle "moeilijke" problemen (NP-volledig) snel oplossen; waarschijnlijk niet. De klasse problemen die quantumcomputers efficiënt kunnen oplossen heet BQP. Eind 2026 is BQP ≠ P nog niet streng bewezen; wel is voor een paar problemen een groot voordeel bewezen of sterk aannemelijk (Shor, bepaalde simulaties).

### Kaartje 2 — Factoriseren: makkelijk vermenigvuldigen, moeilijk terugdraaien
**Uitleg.** 7 × 13 = 91 is zó gedaan. Maar vraag: "welke twee priemgetallen geven 91?" is al lastiger, en bij getallen van 600 cijfers kan geen gewone computer het in redelijke tijd. Heel veel versleuteling (RSA) leunt op precies die moeilijkheid. Een slot is makkelijk dicht te doen, het is bijna niet open te krijgen zonder de sleutel (de twee priemgetallen).
**Snap je het zo?** Waarom is 91 → 7 × 13 moeilijker dan 7 × 13 → 91? → Terugrekenen vraagt zoeken; vermenigvuldigen is één stap.
**Kies.** Goed: Terugrekenen vraagt zoeken, vermenigvuldigen is één stap | Fout: Ze zijn even moeilijk, het lijkt maar zo | 91 is een priemgetal, dus lastig | Vermenigvuldigen vraagt juist meer stappen
**Ga dieper.** RSA-2048 gebruikt een getal van 2048 bits (ongeveer 617 cijfers). Het beste klassieke algoritme (number field sieve) heeft ongeveer ~2¹¹² stappen nodig. Dat is buiten bereik; er is bij RSA-factoring geen record in de buurt van 2048 bits. Het record voor factoren van een getal in de klassieke wereld is RSA-250 (829 bits, 2020).

### Kaartje 3 — Shor: een recept dat het raam niet breekt maar een golfpatroon leest
**Uitleg.** Peter Shor liet in 1994 zien hoe een quantumcomputer dit snel kan. Het idee: factoriseren is te herleiden tot het vinden van een **herhalingspatroon** (een periode) in een reeks. Quantumcomputers zijn juist briljant in het vinden van herhaling, via interferentie. Het vinden van de periode levert de priemgetallen op.
**Beeld.** Je hoort een toon in een rumoerige ruimte. Een quantumcomputer is als een afgestemde microfoon die de ene toon eruit pikt.
**Resultaat.** Een quantumcomputer die groot en betrouwbaar genoeg is, kan RSA én elliptische-curve-cryptografie kraken. Dat zijn de systemen die onder bijna alle beveiligde verbindingen, digitale handtekeningen en crypto-wallets zitten.
**Snap je het zo?** Wat zoekt Shor eigenlijk? → Een herhalingspatroon (periode); daaruit volgen de priemgetallen.
**Kies.** Goed: Een herhalingspatroon (periode) | Fout: Alle delers tegelijk, door ze te proberen | Het wachtwoord van de gebruiker | Een fout in de software
**Ga dieper.** Shor geeft een versnelling van "bijna onmogelijk" (superpolynomiaal, ~exp(n^(1/3))) naar "praktisch haalbaar" (polynomiaal, ongeveer n³ stappen). Dezelfde techniek lost het **discrete-logaritmeprobleem** op, waaronder elliptische curves (ECDSA, gebruikt door Bitcoin en Ethereum) vallen. Belangrijk detail: voor een sleutel van vergelijkbare sterkte heeft een elliptische curve (256 bit) volgens recente schattingen minder qubits nodig dan RSA-2048 (zie hoofdstuk 4).

### Kaartje 4 — Hoeveel is "groot genoeg"? Het verschil tussen een demo en een bedreiging
**Uitleg.** Shor draaien voor 15 = 3 × 5 is al gedaan, en dat bewijst vooral dat het werkt. Voor RSA-2048 heb je volgens de nieuwste schattingen ruim duizend foutgecorrigeerde logische qubits nodig (oudere schattingen: enkele duizenden), die dagen tot weken achter elkaar foutloos moeten draaien. Dat is orders van grootte meer dan de machines van eind 2026.
**Beeld.** Het verschil tussen een modelvliegtuigje dat vliegt en een Boeing 747 die een oceaan oversteekt: hetzelfde principe, een compleet andere bouwopgave.
**Cijfers (schattingen, dateer ze):**
- 2012: ruwweg een miljard fysieke qubits voor RSA-2048 (oude schatting, Fowler e.a.).
- 2019: ~20 miljoen fysieke qubits, 8 uur (Gidney & Ekerå).
- Mei 2025: minder dan 1 miljoen fysieke qubits, minder dan een week (Gidney, Google; arXiv 2505.15917).
- Feb 2026: een voorstel van het bedrijf Iceberg Quantum (de "Pinnacle-architectuur", Webster e.a., arXiv 2602.11457) claimt minder dan 100 000 fysieke qubits (~1 maand rekentijd), met nieuwere qLDPC-codes. Aannames: 0,1% foutkans per poort, 1 µs per foutcorrectieronde, en qubits die ook met verder weg gelegen qubits verbonden zijn. Een vervolgstuk (sept 2026, arXiv 2609.21249) komt voor vaste chipverbindingen op ~120 000. Rekenontwerpen op papier, geen bewezen machine.
- Maart 2026: Google Quantum AI (Babbush e.a., arXiv 2603.28846) schat voor een 256-bit elliptische curve (die van Bitcoin) minder dan 1200 logische qubits en minder dan een half miljoen fysieke qubits, met een rekentijd van **minuten** in plaats van dagen. Google publiceerde de schakelingen bewust niet, alleen een zero-knowledge-bewijs ("we kunnen bewijzen dat we het hebben zonder het te laten zien"). Kanttekening: het beveiligingsbedrijf Trail of Bits liet in april 2026 zien dat het zo'n bewijs kon namaken; het bewijs alleen garandeert de getallen dus niet (Trail of Bits-blog, 17 april 2026; IEEE Spectrum).
**Trend.** De geschatte benodigde omvang daalt snel (van een miljard naar honderdduizend in ruim tien jaar) door slimmere algoritmen en betere foutcorrectie. Dat is de echte reden dat beveiligers nu haast maken. Wat niemand weet: wanneer de hardware die omvang haalt.
**Snap je het zo?** Waarom schrikken beveiligers van papieren schattingen, ook al bestaat de machine nog niet? → De benodigde omvang daalt steeds; vervangen kost jaren, dus je begint vóór de dreiging er is.
**Kies.** Goed: De benodigde omvang daalt en overstappen kost jaren | Fout: Een kleine demo kraakt nu al echte sleutels | De machine staat stiekem al bij geheime diensten | Papieren schattingen zijn altijd te optimistisch
**Ga dieper.** Het verschil tussen logische en fysieke qubits (hoofdstuk 1): "1200 logische qubits" klinkt klein maar betekent honderdduizenden fysieke bij een code met een overhead van ~100-1000. Daarnaast tellen de duur (hoe lang blijven de qubits goed?) en de snelheid van de foutcorrectie-decoder mee.

### Kaartje 5 — Grover: zoeken in een stapel zonder kopjes
**Uitleg.** Lov Grover vond in 1996 een tweede recept. Stel je zoekt één naam in een ongeordende stapel van 1 miljoen kaartjes. Een gewone computer moet gemiddeld ~500 000 kaartjes bekijken. Grover doet het in ongeveer √1 000 000 = **1000** stappen. Een **kwadratische** versnelling.
**Beeld.** Je zoekt in een donker bos naar een verstopt vlaggetje. Grover is als steeds iets harder "roepen" in de goede richting (interferentie versterkt het goede antwoord), tot je het vlaggetje bijna zeker vindt.
**Snap je het zo?** Hoeveel stappen kost Grover bij 100 miljoen kaartjes? → √100 000 000 = 10 000. Grover kost ongeveer de wortel van het aantal kaartjes; 50 miljoen is wat een gewone computer gemiddeld nodig heeft.
**Kies.** Goed: 10 000 | Fout: 50 miljoen | 1000 | 100 miljoen
**Ga dieper.** Grover is optimaal voor ongestructureerd zoeken: sneller dan √N kan niet, dat is bewezen. Het werkt ook bij heel veel problemen die als "zoek de goede oplossing" zijn te formuleren. In de praktijk is de versnelling vaak minder indrukwekkend: elke Grover-stap bevat een volledige controle van een kandidaat, die in een foutgecorrigeerde quantumcomputer veel langzamer is dan op een gewone chip (een klassieke chip heeft een kloksnelheid van gigahertz; een logische qubit-poort vaak kilohertz tot megahertz). Veel studies vinden daarom dat Grover pas bij gigantische zoekruimtes echt wint.

### Kaartje 6 — Exponentieel versus kwadratisch: het is een groot verschil
**Uitleg.** Shor is *exponentieel* sneller: een tijd die met de grootte van het getal explodeert, wordt bescheiden. Grover is maar *kwadratisch* sneller: de wortel. Bij een zoekruimte van 2¹²⁸ (een 128-bit sleutel) heeft Grover nog 2⁶⁴ stappen nodig. Dat blijft onbereikbaar groot.
**Praktijk voor versleuteling.** Tegen Grover helpt de simpele oplossing: de sleutel verdubbelen. AES-256 is "quantumveilig genoeg": 2²⁵⁶ → 2¹²⁸ stappen. Tegen Shor helpt verdubbelen niet; je moet een ander soort wiskunde gebruiken (hoofdstuk 5).
**Snap je het zo?** Waarom is Grover voor AES een kleine dreiging en Shor voor RSA een grote? → Grover halveert alleen het aantal "bits" aan veiligheid (te repareren met een langere sleutel); Shor breekt het probleem zelf.
**Kies.** Goed: Grover halveert de veiligheid, Shor breekt het probleem zelf | Fout: AES gebruikt geen wiskunde, RSA wel | Grover is ouder en daardoor beter verdedigd | Shor werkt alleen op korte sleutels
**Ga dieper.** Hashfuncties (zoals SHA-256, die Bitcoin gebruikt voor mining) worden door Grover ook "gehalveerd" bij het terugzoeken van een invoer (2²⁵⁶ → 2¹²⁸ stappen). Voor het zoeken naar twee invoeren met dezelfde uitkomst (een "botsing") bestaat op papier een quantumalgoritme van ongeveer 2^(n/3) stappen (Brassard-Høyer-Tapp), maar dat vraagt zoveel quantumgeheugen dat het in de praktijk niet beter is dan de beste klassieke methode (analyse van o.a. Bernstein, 2009). Voor mining betekent dit dat een quantumcomputer in theorie wat voordeel kan halen, maar de overhead van foutcorrectie maakt dat eind 2026 niet concurrerend met speciale chips (ASIC's). Dat is een mening/analyse, geen bewezen feit; de meeste experts zien mining niet als het eerste probleem.

### Kaartje 7 — Waar quantum waarschijnlijk niet helpt, en waar wel
**Uitleg.** Waarschijnlijk geen voordeel: je gewone programma's, websites, video, de meeste databanken, en het trainen van grote AI-modellen (daar is "data erin en eruit" zelf de bottleneck). Waarschijnlijk wel voordeel: het simuleren van quantumsystemen (moleculen, materialen, katalysatoren), sommige optimaliseringsproblemen (onzeker!), en dus Shor.
**Beeld.** Een quantumcomputer is een apparaat voor een paar problemen die zelf "quantum" zijn of een verborgen herhaling hebben.
**Snap je het zo?** Noem een taak waar quantum waarschijnlijk niet helpt. → Bijv. video afspelen, een webpagina laden, AI-model trainen op gewone data.
**Kies.** Goed: Bijv. video afspelen of een webpagina laden | Fout: Moleculen en materialen nabootsen | Grote getallen ontbinden in priemfactoren | Quantumsystemen simuleren
**Ga dieper.** De "dequantisering" van sommige algoritmes (bijv. aanbevelingssystemen, Tang 2018) liet zien dat een aantal beloofde quantumvoordelen met slimme klassieke algoritmes ook te halen is. Dat is een patroon: elke claim van voordeel wordt gecontroleerd door klassieke onderzoekers die proberen die te evenaren. Het eerlijke antwoord op "waar is nuttig quantumvoordeel?" is eind 2026: onzeker, behalve voor Shor en voor simulatie van quantumsystemen.

## Oefenvragen

**M1** V: Wat doet het algoritme van Shor in één zin?
A: Het factoriseert grote getallen (en lost discrete logaritmen op) door een herhalingspatroon te vinden, veel sneller dan gewone computers.
Fout: Het zoekt snel in een ongesorteerde lijst | Het maakt elke computer tien keer sneller | Het versleutelt berichten onkraakbaar.
💡 Denk: welk wiskundig probleem hangt aan RSA?
U: Zoeken in een lijst is Grover. Shor maakt niet "elke computer tien keer sneller": het werkt alleen voor dit soort wiskundige problemen. En het versleutelt niets: het breekt versleuteling juist.

**M2** V: Wat doet het algoritme van Grover?
A: Het zoekt een oplossing in een ongeordende verzameling in ongeveer √N stappen in plaats van N.
Fout: Het factoriseert getallen exponentieel sneller | Het kopieert qubits | Het meet qubits sneller.
💡 Hoeveel kaartjes kijk je door in een stapel van een miljoen?
U: Factoriseren is Shor. Kopiëren is verboden (no-cloning). Meten gebeurt aan het eind van elk algoritme, maar "sneller meten" is niet wat Grover doet.

**M3** V: Een versleuteling heeft een sleutel van 128 bits en wordt alleen bedreigd door Grover. Hoeveel "bits veiligheid" houd je dan ongeveer over?
A: ongeveer 64
Fout: 128 | 256 | 0
💡 Grover pakt de wortel van het aantal mogelijkheden: wat gebeurt er met de exponent?
U: 2¹²⁸ mogelijkheden → √ = 2⁶⁴. Dus verdubbel de sleutel (256 bits) voor ongeveer 128 bits veiligheid. "128" zou betekenen dat Grover niets doet; "256" is meer dan je had; "0" geldt alleen bij Shor tegen RSA/curves, niet bij Grover.

**M4** V: Waarom is AES-256 volgens de gangbare opvatting "quantumbestendig genoeg", maar RSA niet?
A: Tegen Grover helpt een langere sleutel (AES-256), tegen Shor niet: dat breekt het wiskundige probleem achter RSA zelf.
Fout: Omdat AES nieuwer is dan RSA | Omdat quantumcomputers alleen RSA kunnen zien | Omdat AES geen sleutel gebruikt.
💡 Welk recept is exponentieel, welk kwadratisch?
U: De leeftijd maakt niet uit. Het gaat om het soort wiskunde: AES is "schudden en zoeken" (Grover-achtig), RSA is "factoriseren" (Shor).

**M5** V: Wat is het verschil tussen "exponentieel sneller" (Shor) en "kwadratisch sneller" (Grover)?
A: Exponentieel maakt een onmogelijke taak haalbaar; kwadratisch (wortel) maakt een taak veel korter, maar een gigantische zoekruimte blijft gigantisch.
Fout: Er is geen verschil | Kwadratisch is sneller dan exponentieel | Exponentieel betekent twee keer zo snel.
💡 Probeer het met een tabel: N = 100, 10 000, 1 000 000 → √N.
U: √1 000 000 = 1000 is mooi, maar bij N = 2¹²⁸ blijft √N = 2⁶⁴ enorm. Er is wél verschil; kwadratisch is juist de kleinere winst; en "exponentieel" betekent niet "twee keer", maar dat de winst zelf explosief groeit met de grootte van het probleem.

**M6** V: Waarom schatten onderzoekers steeds opnieuw "minder qubits nodig om RSA-2048 te kraken"?
A: Slimmere algoritmes en betere foutcorrectie verlagen de benodigde omvang.
Fout: Omdat quantumcomputers steeds sneller zijn gaan draaien | Omdat RSA zwakker is geworden | Omdat bedrijven de aantallen verzinnen.
💡 Het gaat om de rekenopgave (software), niet de machine zelf.
U: Het zijn rekenontwerpen op papier (Gidney 2019 → 2025, Pinnacle 2026). De machines zelf zijn niet ineens sneller geworden; RSA zelf is niet veranderd; en "verzinnen" is te kort door de bocht: de berekeningen staan in openbare artikelen. Let op: het blijven schattingen met aannames; de nieuwste (2026) zijn nog niet door veel anderen nagerekend.

**M7** V: Welke taak is waarschijnlijk níet geschikt voor een quantumcomputer?
A: Een video streamen.
Fout: Een molecuul simuleren | Een grote getal factoriseren | Zoeken in een ongeordende lijst (Grover).
💡 Welke taken hebben iets quantum-achtigs of een verborgen herhaling?
U: Streamen is gewoon gegevens verschuiven. Molecuulsimulatie is van nature quantum; factoriseren heeft Shor; zoeken heeft Grover (maar met beperkte winst).

**M8** V: Een koptekst luidt: "Quantumcomputer kraakt RSA-2048 in een minuut." Wat is de eerste vraag die je stelt?
A: Op welke machine, met hoeveel logische qubits en is het gedaan of uitgerekend op papier?
Fout: Welke kleur heeft de computer? | Wie is de uitgever? | Hoe duur is de krant?
💡 Onderscheid demo, schatting en bewezen machine.
U: Eind 2026 is geen enkele quantumcomputer in de buurt van RSA-2048; een kop die het zo brengt is bijna zeker fout of gaat over een schatting of een veel kleiner getal.

**I1** (invul, getal) V: Grover zoekt in een lijst van 10 000 elementen. Ongeveer hoeveel stappen? A: 100.
💡 Grover kost ongeveer de wortel van het aantal elementen. Welk getal keer zichzelf geeft 10 000?
U: √10 000 = 100. Een gewone computer heeft er gemiddeld 5000 nodig.

**I2** (invul, getal) V: Een gewone computer heeft gemiddeld 500 stappen nodig om iets te vinden in 1000 kaartjes. Grover heeft er ongeveer √1000. Rond af: hoeveel? A: 32 (31,6 → 32; ook 31 accepteren).
💡 √1000 ligt tussen 31 en 32.
U: Bij kleine lijsten is de winst klein; de kracht komt bij heel grote lijsten.

**I3** (invul, woord) V: Het algoritme dat grote getallen opbreekt in priemgetallen, heet het algoritme van … A: Shor.
💡 Er zijn in dit hoofdstuk twee recepten; welk van de twee hoort bij factoriseren en welk bij zoeken?
U: Shor (1994). Grover (1996) is het zoekrecept; dat breekt geen getallen op.

## Spel-ideeën
1. **Shor of Grover?** Kaartjes met situaties ("zoek een naam in een ongesorteerde lijst", "breek een RSA-slot", "raad een wachtwoord met brute kracht", "vind de periode in een reeks"). Speler sleept naar Shor, Grover of Geen van beide.
2. **De wortel-race.** Een slider voor N (10 → 10²⁰); twee balken (klassiek N, Grover √N) en een derde (Shor); de speler ziet wanneer het "kwadratisch" echt wint en waar het nog altijd te groot blijft.
3. **Aannames-detective.** Krantenkoppen over "X qubits voor RSA-2048"; de speler markeert welke aannames (fysieke foutkans, kloksnelheid, decoder) erbij horen.

## Eindcheck ("berg")
Kamp 1 (wat quantum wel/niet kan): M7, I3. Kamp 2 (Shor): M1, M6, M8. Kamp 3 (Grover): M2, M3, I1, I2. Kamp 4 (vergelijken): M4, M5. Naam: "De twee recepten".

## Bronnen en dateringen (stand 5 dec 2026)
- Shor 1994; Grover 1996 (klassiek).
- Gidney & Ekerå 2019 (arXiv 1905.09749); Gidney, mei 2025: "How to factor 2048 bit RSA integers with less than a million noisy qubits" (arXiv 2505.15917).
- Webster e.a., "The Pinnacle Architecture", feb 2026 (arXiv 2602.11457, herzien mei 2026): ~100 000 fysieke qubits onder gunstige aannames, claim, niet bevestigd.
- Babbush e.a., maart 2026, elliptische curves (arXiv 2603.28846): schatting; circuits niet gepubliceerd, zero-knowledge-bewijs.
- Chevignard, Fouque, Schrottenloher (2024): RSA met ongeveer de helft van het aantal bits aan logische qubits (~0,5n); Gidney 2025 bouwt hierop voort.
- Trail of Bits, 17 april 2026: zero-knowledge-bewijs van Google nagemaakt; IEEE Spectrum (2026) over de discussie.
- Iceberg Quantum, "Frozen Pinnacle" (arXiv 2609.21249, sept 2026): ~120 000 fysieke qubits bij vaste verbindingen.
- Onzekerheid: alle qubit-schattingen zijn rekenontwerpen met aannames; of de hardware die omvang haalt, en wanneer, is onbekend.
