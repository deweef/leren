# BOUW: paginanaam = quantum-h3.html | titel = "Quantum: de race"
# Wie bouwt quantumcomputers (Google, IBM, IonQ, Quantinuum, China en meer), met welke techniek, hoe ver ze zijn en hoe je tijdlijnen eerlijk leest.

Stand: december 2026. Roadmaps zijn **plannen van bedrijven** (claims), geen feiten. Waar iets uit een persbericht komt, staat dat erbij.

## Leerdoelen
Na dit hoofdstuk kun je…
1. de vier à vijf technieken noemen (supergeleidend, ionen, neutrale atomen, fotonen, topologisch) met één sterkte en één zwakte;
2. een aantal spelers aan hun techniek koppelen;
3. het verschil uitleggen tussen een roadmap, een demonstratie en een werkende nuttige machine;
4. uitleggen waarom vergelijken lastig is (qubit-aantal, foutkans, snelheid, verbindingen);
5. een tijdlijn-uitspraak ("quantumcomputer die RSA breekt in 2030") kritisch wegen: wat is feit, schatting, mening.

## Leerpad (kaartjes)

### Kaartje 1 — Vijf manieren om een qubit te maken
**Uitleg.** Er is nog geen winnaar, dus meerdere technieken strijden:
1. **Supergeleidende circuits** (Google, IBM, Rigetti, China's USTC en China Telecom, Origin Quantum). Sterk: snel (nanoseconden per stap), te maken met chipfabrieken. Zwak: moet extreem koud, qubits verbinden alleen met buren, fouten.
2. **Gevangen ionen** (IonQ, Quantinuum). Sterk: zeer nauwkeurige poorten (hoogste kwaliteit), alle qubits kunnen met elkaar praten. Zwak: langzamer (microseconden-milliseconden), schalen naar grote aantallen is lastig.
3. **Neutrale atomen** in laserpincetten (QuEra, Atom Computing, Pasqal, ook onderzoek bij Google sinds maart 2026). Sterk: makkelijk duizenden atomen, flexibele verbindingen. Zwak: langzaam, atomen gaan verloren bij uitlezen.
4. **Fotonen (licht)** (PsiQuantum, Xanadu). Sterk: werkt bij minder koude temperaturen, past op chips. Zwak: fotonen "praten" slecht met elkaar; veel verlies.
5. **Topologisch** (Microsoft, Majorana-chip, 2025). Sterk (als het werkt): ingebouwde foutbescherming. Zwak: nog omstreden wetenschappelijk bewijs.
**Beeld.** Autotechniek rond 1900: stoom, benzine, elektrisch. Nu weet niemand welke het wordt, en misschien worden het meerdere.
**Snap je het zo?** Welke twee technieken gebruiken ionen of atomen als qubit? → Gevangen ionen en neutrale atomen. Supergeleidende circuits zijn stroomlusjes op een chip en fotonen zijn lichtdeeltjes, dus geen atomen.
**Kies.** Goed: Gevangen ionen en neutrale atomen | Fout: Supergeleidende circuits en fotonen | Fotonen en topologische qubits | Supergeleidende circuits en gevangen ionen
**Ga dieper.** Qubits vergelijken: (a) fysieke foutkans per tweequbitpoort (ionen 99,9%+, supergeleiders ~99,5-99,9%); (b) kloktijd (supergeleiders ~µs per foutcorrectiecyclus, ionen/atomen ms); (c) connectiviteit (alle-met-alle vs. rooster). Een snelle, matig nauwkeurige machine en een trage, nauwkeurige kunnen even ver komen op andere manieren.

### Kaartje 2 — De grote spelers (met bronnen, stand dec 2026)
**Google Quantum AI.** Supergeleidend. Willow (105 qubits) liet eind 2024 foutcorrectie "onder de drempel" zien (Nature). Oktober 2025: "Quantum Echoes" op Willow, een "verifieerbaar quantumvoordeel" volgens Google (claim, Nature okt 2025). Maart 2026: Google kondigde aan ook aan neutrale atomen te werken, naast supergeleidende qubits, en zette een migratietijdlijn voor eigen versleuteling op 2029 (Google-blog, 25 maart 2026). Oktober 2026: "magic state cultivation" op Willow (Science, 15 okt 2026): een lastig soort quantumbewerking werd ongeveer 40 keer minder foutgevoelig, nog wel op kleine schaal. Een opvolger van Willow was op 5 dec 2026 niet aangekondigd (niets gevonden bij zoeken).
**IBM.** Supergeleidend, en transparant over zijn roadmap: Nighthawk en Loon (2025), Kookaburra (2026, eerste module met qLDPC-geheugen en logische verwerking), en **Starling** (2029, doel: 200 logische qubits, 100 miljoen poorten), daarna Blue Jay (2033+). Juli 2026: experiment met 70 logische qubits, door IBM "quantumvoordeel op een logisch circuit" genoemd (IBM Newsroom, 30 juli 2026). November 2026 (ontwikkelaarsconferentie QDC): nieuwe Nighthawk-processorplannen (vakmedia). Of Kookaburra in 2026 echt is gedemonstreerd, kon ik op 5 dec 2026 niet bevestigen: op de roadmap staat het voor 2026.
**Quantinuum.** Gevangen ionen (Honeywell-afsplitsing). Helios (98 qubits, nov 2025), 48 foutgecorrigeerde logische qubits gemeld; doel Apollo (2029, volledig fouttolerant). Oktober 2026: 99,9995% logische betrouwbaarheid gemeld op Helios, tien keer beter dan hun vorige record (bedrijfsclaim; HPCwire, 19 okt 2026). Quantinuum zegt er zelf bij dat dit niet vanzelf opschaalt. Waardering ~10 miljard dollar bij een financieringsronde in 2025 (media).
**IonQ.** Gevangen ionen; nam Oxford Ionics over (aankondiging juni 2025, afgerond sept 2025, ~1,075 miljard dollar). Roadmap: 256 fysieke qubits met 99,99% nauwkeurigheid in 2026; >10 000 in 2027; ~2 miljoen fysieke / ~80 000 logische in 2030 (eigen roadmap). Let op: dit is het meest ambitieuze plan van de markt; commentatoren noemen het sprongetje 256 → 10 000 in één jaar zeer ambitieus. IonQ is beursgenoteerd en gevoelig voor nieuws (hoofdstuk 6).
**QuEra, Atom Computing, Pasqal** (neutrale atomen): veel experimenten met logische qubits en continu bijladen van atomen (o.a. QuEra met Harvard, Atom Computing met Microsoft). Atom Computing kwam in oktober 2026 in de laatste fase van DARPA's programma (zie Ga dieper). Precieze aantallen logische qubits verschillen per bericht en zijn moeilijk onafhankelijk te toetsen.
**PsiQuantum.** Fotonen; bouwt grote faciliteiten voor een miljoen-qubit-machine (doel eerste half decennium). Nog geen openbaar bewezen logische qubits.
**Microsoft.** Topologisch; "Majorana 1" (feb 2025) is omstreden: veel natuurkundigen vinden het bewijs onvoldoende. Werkt ook samen met Atom Computing en Quantinuum.
**China.** Supergeleidend: USTC's Zuchongzhi 3.0 (105 qubits, 2025) en het daarop lijkende cloudsysteem Tianyan-287 van China Telecom (let op: ondanks de naam 105 qubits); China Telecom meldde eerder Tianyan-504 (504 qubits, 2024, onafhankelijk niet geverifieerd); Origin Quantum lanceerde Origin Wukong-180 (180 qubits op één chip, mei 2026; het bedrijf meldt 99,9% nauwkeurigheid per tweequbitpoort, niet onafhankelijk getoetst; People's Daily, The Quantum Insider, mei 2026). Het 15e vijfjarenplan (2026-2030) noemt quantum bovenaan de "toekomstindustrieën". Let op: bronnen zijn vooral staatsmedia en bedrijfsberichten; het kwalitatieve niveau is lastig onafhankelijk te toetsen. Het aantal qubits zegt weinig over kwaliteit.
**Snap je het zo?** Welke twee bedrijven werken met gevangen ionen? → IonQ en Quantinuum. Google en IBM werken met supergeleidende circuits, QuEra en Pasqal met neutrale atomen.
**Kies.** Goed: IonQ en Quantinuum | Fout: Google en IBM | QuEra en Pasqal | PsiQuantum en Microsoft
**Ga dieper.** Overheidsgeld speelt een grote rol: de VS, de EU, het VK, Japan, China. Een voorbeeld is DARPA's Quantum Benchmarking Initiative (QBI), dat toetst of een bedrijf rond 2033 een nuttige machine kan bouwen. Stand okt 2026 (DARPA): in de laatste fase (Stage C) zitten Microsoft, PsiQuantum, Atom Computing, Diraq, IBM en IonQ; o.a. Quantinuum, QuEra en Xanadu zaten in Stage B. Een bedrijf in zo'n programma is een signaal, geen garantie.

### Kaartje 3 — Roadmap, demo, product: drie verschillende dingen
**Uitleg.** Drie lagen:
1. **Roadmap**: het plan van een bedrijf voor de volgende jaren (een belofte, ook voor investeerders).
2. **Demonstratie**: een experiment in een publicatie of persbericht (bewijs dat iets kan, niet dat het nuttig is).
3. **Nuttige machine**: iets dat een echt probleem oplost, waar klanten voor betalen en dat niet efficiënt op een gewone computer kan. **Eind 2026 is dit nog niet duidelijk aangetoond.**
**Beeld.** Een bouwtekening, een maquette en een rijdende auto zijn drie verschillende dingen.
**Snap je het zo?** "We bouwen in 2030 een machine met 80 000 logische qubits" is een... → roadmap (plan), geen feit. Het gaat over wat een bedrijf wil bouwen; er is nog niets gemeten of getoond.
**Kies.** Goed: Een roadmap: een plan, geen feit | Fout: Een demonstratie: het is al getoond | Een nuttige machine: je kunt hem kopen | Een bewezen doorbraak uit een publicatie
**Ga dieper.** Historisch lopen roadmaps in deep tech vaak uit. Er is ook een reëel patroon in quantum: de voortgang in foutcorrectie sinds 2023 is echt sneller gegaan dan de meeste experts verwachtten. Beide kloppen: plannen schuiven, en tegelijk komen onderdelen eerder dan gedacht.

### Kaartje 4 — Tijdlijnen: wat zeggen experts?
**Uitleg.** Hoe lang tot een quantumcomputer die RSA-2048 (of een elliptische curve) kan kraken ("CRQC", cryptographically relevant quantum computer)? Er is geen consensus.
- **Overheden en standaarden** plannen vanaf 2030. NIST IR 8547 (definitief 27 oktober 2026, NIST): quantum-kwetsbare algoritmen "verouderd" na 2030 en niet meer toegestaan na 2035; de belangrijkste Amerikaanse federale systemen moeten eind 2030 (sleutels afspreken) en eind 2031 (handtekeningen) over zijn (volgens vaksites die de tekst samenvatten). Dat is *voorzichtigheid*, geen voorspelling.
- **Google** zet de eigen migratie op 2029 en noemt dit nadrukkelijk geen voorspelling van de CRQC-datum.
- **Expertenpeilingen.** Het jaarlijkse Quantum Threat Timeline Report (Global Risk Institute en evolutionQ) vraagt een paar dozijn experts (2025-editie: 26) naar de kans op zo'n machine. In de 2025-editie ligt de gemiddelde kans binnen 10 jaar ergens tussen ongeveer 28% en 49%, afhankelijk van hoe je de antwoorden telt; medeauteur Michele Mosca noemde ongeveer een derde kans vóór 2035. Dat is het hoogste getal tot nu toe, maar het blijft een peiling van meningen, geen meting. Een editie van 2026 vond ik op 5 dec 2026 niet.
- **Scepsis.** Sommige onderzoekers wijzen erop dat ruis, schaal en bouwtijd groter blijven dan roadmaps zeggen.
**Eerlijke samenvatting.** Dat het in 2030 al kan, is een staartrisico dat serieus genomen wordt (omdat de gevolgen groot zijn). Dat het nog 15-20 jaar duurt, is ook volkomen mogelijk. **Niemand weet het.** Wie een exacte jaartalvoorspelling geeft, verkoopt iets.
**Snap je het zo?** Waarom beginnen overheden al in 2030, ook al weten we niet wanneer de machine er is? → Vervangen duurt jaren en een te late start is erger dan een te vroege.
**Kies.** Goed: Vervangen duurt jaren, en te laat beginnen is erger | Fout: Experts weten zeker dat de machine er in 2030 is | Pas in 2030 zijn de nieuwe standaarden klaar | In 2030 verdwijnen de oude computers vanzelf
**Ga dieper.** Dit heet risicobeheer: kans × gevolg, en kosten van wachten. Een kleine kans met een enorm gevolg (alle versleuteling kapot) en een lange doorlooptijd van de reparatie rechtvaardigt vroeg beginnen. Daarom is "de dreiging is aannemelijk" een andere uitspraak dan "de dreiging is dichtbij".

### Kaartje 5 — Hoe lees je nieuws over "quantum-doorbraken"?
**Uitleg.** Een vuistregel in vijf vragen: (1) Fysiek of logisch? (2) Hoe nauwkeurig? (3) Wat is er mee berekend: nuttig of kunstmatig? (4) Is het door anderen bevestigd/peer-reviewed? (5) Wie meldt het, en wat verdient die ermee (beurskoers, subsidie, werving)?
**Let op** bij "quantumvoordeel": bedrijven kiezen een taak die klassiek lastig is (random circuit sampling), die zelf geen nut heeft; klassieke onderzoekers kunnen het soms later evenaren.
**Snap je het zo?** Waarom is de vraag "wie verdient hieraan?" nuttig bij nieuws? → Beursgenoteerde bedrijven en onderzoeksgroepen hebben belang bij mooi nieuws; het maakt het nog niet onwaar, maar wel iets om te toetsen.
**Kies.** Goed: Wie belang heeft bij mooi nieuws, moet je extra toetsen | Fout: Wie eraan verdient, liegt altijd | Nieuws met geld erachter mag je negeren | Alleen nieuws zonder geld erachter is waar

## Oefenvragen

**M1** V: Welke techniek gebruikt Google voor zijn Willow-chip?
A: Supergeleidende circuits.
Fout: Gevangen ionen | Fotonen | Topologische qubits.
💡 Denk aan de extreem koude koelkast.
U: Willow is supergeleidend. Gevangen ionen is IonQ/Quantinuum; fotonen is PsiQuantum/Xanadu; topologisch is Microsoft. Sinds maart 2026 werkt Google óók aan neutrale atomen, maar Willow zelf is supergeleidend.

**M2** V: Welke twee bedrijven gebruiken gevangen ionen?
A: IonQ en Quantinuum.
Fout: Google en IBM | PsiQuantum en Microsoft | QuEra en Pasqal.
💡 Welke bedrijven roemen zich om de hoogste poortnauwkeurigheid?
U: Google en IBM zijn supergeleidend; PsiQuantum fotonen; Microsoft topologisch; QuEra en Pasqal neutrale atomen.

**M3** V: Wat is de sterkte van gevangen ionen ten opzichte van supergeleiders?
A: Zeer nauwkeurige poorten en alle qubits kunnen met elkaar praten.
Fout: Veel sneller | Werken bij kamertemperatuur zonder vacuüm | Makkelijk te maken in een chipfabriek.
💡 Wat is een zwakte van ionen: tempo of nauwkeurigheid?
U: Ionen zijn nauwkeurig maar trager, dus "veel sneller" is fout. Ze hangen in een vacuüm (en de apparatuur eromheen wordt gekoeld), dus "kamertemperatuur zonder vacuüm" klopt niet. "Makkelijk in een chipfabriek" is juist een sterkte van supergeleiders.

**M4** V: IonQ publiceert een plan voor 2 miljoen fysieke qubits in 2030. Wat is dit?
A: Een roadmap: een plan van het bedrijf, geen bewezen prestatie.
Fout: Een gemeten feit | Een onafhankelijk gecontroleerde meting | Een wettelijke verplichting.
💡 Wie schrijft zo'n plan en wie checkt het?
U: Roadmaps zijn beloftes. Niemand heeft het nog gemeten of gecontroleerd, en er is geen wet die het verplicht. Bedrijven schuiven soms met data.

**M5** V: Welke vraag helpt het meest bij "1000 qubits!"-nieuws?
A: Hoe nauwkeurig zijn ze, en zijn ze fysiek of logisch?
Fout: Hoe groot is de chip? | Hoe lang is het persbericht? | Welke kleur heeft het logo?
💡 Wat maakt qubits bruikbaar: aantal alleen, of kwaliteit?
U: Zonder kwaliteit is het aantal betekenisloos.

**M6** V: Wat is "quantumvoordeel" in de meeste huidige claims?
A: Een gekozen taak (vaak kunstmatig) waarvoor de quantumcomputer sneller is dan de bekende klassieke methoden, zonder direct praktisch nut.
Fout: Een quantumcomputer die iedereen thuis gebruikt | Bewezen kraken van RSA | Een taak die elke computer sneller doet.
💡 Wat kiest een bedrijf als taak om te winnen?
U: De taak is zorgvuldig gekozen en vaak kunstmatig; klassieke teams kunnen het later evenaren. Thuisgebruik bestaat niet, RSA is niet gekraakt, en "elke computer doet het sneller" is het omgekeerde van voordeel. IBM (juli 2026) probeerde een controleerbaarder soort taak te kiezen, maar ook daar is het oordeel aan anderen.

**M7** V: "In 2030 breekt een quantumcomputer RSA-2048." Wat voor uitspraak is dit?
A: Een voorspelling/schatting zonder consensus, geen feit.
Fout: Een feit | Een natuurwet | Een wetsartikel.
💡 Heeft iemand het gezien?
U: Er bestaat geen quantumcomputer in de buurt; expertmeningen lopen uiteen.

**M8** V: Waarom beginnen overheden al rond 2030 met overstappen?
A: Vervangen duurt jaren; een late start is erger dan een vroege (risicobeheer).
Fout: Omdat de machine al staat | Omdat het wetenschappelijk bewezen is dat het in 2030 kan | Omdat alle experts het eens zijn.
💡 Denk aan kans × gevolg, en aan hoe lang het vervangen duurt.
U: Het is voorzorg, niet voorspelling.

**I1** (invul, woord) V: Welk soort qubit gebruikt Microsoft in "Majorana 1"? A: topologisch.
💡 Kijk naar kaartje 1: welke van de vijf technieken hoort bij Microsoft?
U: Topologisch (omstreden bewijs). Microsoft werkt daarnaast samen met bedrijven die andere technieken gebruiken (Atom Computing, Quantinuum).

**I2** (invul, getal) V: IBM wil in 2029 met Starling ongeveer hoeveel logische qubits bereiken (eigen roadmap)? A: 200.
💡 Het is een rond getal onder 500.
U: 200 logische qubits (IBM-roadmap, 2025). Roadmap, geen feit.

## Spel-ideeën
1. **Wie bouwt wat?** Matchen: bedrijf ↔ techniek (Google/IBM → supergeleidend, IonQ/Quantinuum → ionen, QuEra → atomen, PsiQuantum → fotonen, Microsoft → topologisch).
2. **Feit, plan of mening?** Beweringen uit nieuws (met bron-etiket) sorteren in Gemeten / Plan (roadmap) / Voorspelling / Mening.
3. **Tijdlijn-weegschaal.** De speler plaatst een uitspraak ("2029", "2035", "2045") op een schaal van aannemelijk en kijkt wat voor- en tegenargumenten er zijn.

## Eindcheck ("berg")
Kamp 1 (technieken): M1, M2, M3, I1. Kamp 2 (spelers): I2, M4. Kamp 3 (nieuws lezen): M5, M6. Kamp 4 (tijdlijnen): M7, M8. Naam: "De startlijn".

## Bronnen en dateringen (stand 5 dec 2026)
- Google Quantum AI: Willow (Nature, dec 2024); Quantum Echoes (Nature, okt 2025); neutrale atomen (Google-blog, 24 maart 2026) en PQC-2029 (Google-blog, 25 maart 2026); magic state cultivation (Science, 15 okt 2026). Geen Willow-opvolger gevonden (5 dec 2026).
- IBM: roadmap (Starling 2029, juni 2025); persbericht 30 juli 2026 (70 logische qubits met Univ. of Chicago).
- Quantinuum: Helios (nov 2025, arXiv 2511.05465); 99,9995% logische betrouwbaarheid (HPCwire / The Quantum Insider, 19 okt 2026).
- DARPA QBI: persbericht 7 okt 2026 (vier teams naar Stage C; met Microsoft en PsiQuantum zes); Stage B-selectie nov 2025.
- IonQ: Oxford Ionics-overname (juni/sept 2025), eigen roadmap; kritiek op de snelheid in commentaren.
- China: staatsmedia en vakmedia (People's Daily, Quantum Insider, mei 2026 Wukong-180); onafhankelijke verificatie ontbreekt grotendeels.
- NIST IR 8547, definitief 27 okt 2026 (csrc.nist.gov/pubs/ir/8547/final). Global Risk Institute / evolutionQ, Quantum Threat Timeline Report 2025 (26 experts); percentages via postquantum.com en TelecomTV (Mosca).
- Onzekerheid: alle roadmaps zijn plannen; qubit-aantallen en benchmarks verschillen per bedrijf en zijn lastig te vergelijken.

> LACUNE (review 5 dec 2026): onafhankelijke verificatie van Chinese claims (Tianyan-504, Wukong-180) ontbreekt nog; alleen bedrijfs- en staatsmedia gevonden. GRI-rapport 2026 nog niet gevonden (2025-editie verwerkt).
> LACUNE (review 5 dec 2026): IBM Kookaburra-demonstratie in 2026 niet te bevestigen (alleen roadmap gevonden); later bij IBM nagaan. DARPA QBI en Willow-opvolger zijn verwerkt.
