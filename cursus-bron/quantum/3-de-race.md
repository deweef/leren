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
**Snap je het zo?** Welke twee technieken gebruiken ionen of atomen als qubit? → Gevangen ionen, neutrale atomen.
**Ga dieper.** Qubits vergelijken: (a) fysieke foutkans per tweequbitpoort (ionen 99,9%+, supergeleiders ~99,5-99,9%); (b) kloktijd (supergeleiders ~µs per foutcorrectiecyclus, ionen/atomen ms); (c) connectiviteit (alle-met-alle vs. rooster). Een snelle, matig nauwkeurige machine en een trage, nauwkeurige kunnen even ver komen op andere manieren.

### Kaartje 2 — De grote spelers (met bronnen, stand dec 2026)
**Google Quantum AI.** Supergeleidend. Willow (105 qubits) liet eind 2024 foutcorrectie "onder de drempel" zien (Nature). Oktober 2025: "Quantum Echoes" op Willow, een "verifieerbaar quantumvoordeel" volgens Google (claim, Nature okt 2025). Maart 2026: Google kondigde aan ook aan neutrale atomen te werken, naast supergeleidende qubits, en zette een migratietijdlijn voor eigen versleuteling op 2029 (Google-blog, 25 maart 2026). Een opvolger van Willow zag ik in december 2026 niet bevestigd.
**IBM.** Supergeleidend, en transparant over zijn roadmap: Nighthawk en Loon (2025), Kookaburra (2026, eerste module met qLDPC-geheugen en logische verwerking), en **Starling** (2029, doel: 200 logische qubits, 100 miljoen poorten), daarna Blue Jay (2033+). Juli 2026: experiment met 70 logische qubits, door IBM "quantumvoordeel op een logisch circuit" genoemd (IBM Newsroom, 30 juli 2026).
**Quantinuum.** Gevangen ionen (Honeywell-afsplitsing). Helios (98 qubits, nov 2025), 48 foutgecorrigeerde logische qubits gemeld; doel Apollo (2029, volledig fouttolerant). Maart 2026: experimenten met tientallen beschermde logische qubits (meldingen in vakmedia). Waardering ~10 miljard dollar bij een financieringsronde in 2025 (media).
**IonQ.** Gevangen ionen; nam Oxford Ionics over (aankondiging juni 2025, afgerond sept 2025, ~1,075 miljard dollar). Roadmap: 256 fysieke qubits met 99,99% nauwkeurigheid in 2026; >10 000 in 2027; ~2 miljoen fysieke / ~80 000 logische in 2030 (eigen roadmap). Let op: dit is het meest ambitieuze plan van de markt; commentatoren noemen het sprongetje 256 → 10 000 in één jaar zeer ambitieus. IonQ is beursgenoteerd en gevoelig voor nieuws (hoofdstuk 6).
**QuEra, Atom Computing, Pasqal** (neutrale atomen): begin 2026 meldingen van ~100 logische qubits (QuEra) en continue foutcorrectie (Atom Computing, met Microsoft). Moeilijk onafhankelijk te toetsen.
**PsiQuantum.** Fotonen; bouwt grote faciliteiten voor een miljoen-qubit-machine (doel eerste half decennium). Nog geen openbaar bewezen logische qubits.
**Microsoft.** Topologisch; "Majorana 1" (feb 2025) is omstreden: veel natuurkundigen vinden het bewijs onvoldoende. Werkt ook samen met Atom Computing en Quantinuum.
**China.** Supergeleidend: USTC's Zuchongzhi 3.0 (105 qubits, 2025) en daarvan afgeleid commercieel Tianyan-287; China Telecom meldde Tianyan-504 (504 qubits, 2024, onafhankelijk niet geverifieerd); Origin Quantum lanceerde Origin Wukong-180 (180 qubits, mei 2026, Chinese staatsmedia). Het 15e vijfjarenplan (2026-2030) noemt quantum bovenaan de "toekomstindustrieën". Let op: bronnen zijn vooral staatsmedia en bedrijfsberichten; het kwalitatieve niveau is lastig onafhankelijk te toetsen. Het aantal qubits zegt weinig over kwaliteit.
**Snap je het zo?** Welke twee bedrijven werken met gevangen ionen? → IonQ en Quantinuum.
**Ga dieper.** Overheidsgeld speelt een grote rol: de VS (DARPA's Quantum Benchmarking Initiative selecteert bedrijven die laten zien dat een nuttige machine rond 2033 haalbaar is), de EU, het VK, Japan, China. Een bedrijf in zo'n programma is een signaal, maar geen garantie.

### Kaartje 3 — Roadmap, demo, product: drie verschillende dingen
**Uitleg.** Drie lagen:
1. **Roadmap**: het plan van een bedrijf voor de volgende jaren (een belofte, ook voor investeerders).
2. **Demonstratie**: een experiment in een publicatie of persbericht (bewijs dat iets kan, niet dat het nuttig is).
3. **Nuttige machine**: iets dat een echt probleem oplost, waar klanten voor betalen en dat niet efficiënt op een gewone computer kan. **Eind 2026 is dit nog niet duidelijk aangetoond.**
**Beeld.** Een bouwtekening, een maquette en een rijdende auto zijn drie verschillende dingen.
**Snap je het zo?** "We bouwen in 2030 een machine met 80 000 logische qubits" is een... → roadmap (plan), geen feit.
**Ga dieper.** Historisch lopen roadmaps in deep tech vaak uit. Er is ook een reëel patroon in quantum: de voortgang in foutcorrectie sinds 2023 is echt sneller gegaan dan de meeste experts verwachtten. Beide kloppen: plannen schuiven, en tegelijk komen onderdelen eerder dan gedacht.

### Kaartje 4 — Tijdlijnen: wat zeggen experts?
**Uitleg.** Hoe lang tot een quantumcomputer die RSA-2048 (of een elliptische curve) kan kraken ("CRQC", cryptographically relevant quantum computer)? Er is geen consensus.
- **Overheden en standaarden** plannen vanaf 2030 (VS: federale systemen in 2030-2031 over naar quantumbestendige crypto, standaarden tot 2035; NIST IR 8547, definitief oktober 2026 volgens vakmedia). Dat is *voorzichtigheid*, geen voorspelling.
- **Google** zet de eigen migratie op 2029 en noemt dit nadrukkelijk geen voorspelling van de CRQC-datum.
- **Expertenpeilingen** (bijv. het jaarlijkse rapport van het Global Risk Institute) geven een brede spreiding: een deel van de experts geeft binnen 10 jaar een niet-verwaarloosbare kans (ruwweg een kwart tot de helft, afhankelijk van de editie en definitie), veel anderen zeggen 15 jaar of langer. Controleer de nieuwste editie.
- **Scepsis.** Sommige onderzoekers wijzen erop dat ruis, schaal en bouwtijd groter blijven dan roadmaps zeggen.
**Eerlijke samenvatting.** Dat het in 2030 al kan, is een staartrisico dat serieus genomen wordt (omdat de gevolgen groot zijn). Dat het nog 15-20 jaar duurt, is ook volkomen mogelijk. **Niemand weet het.** Wie een exacte jaartalvoorspelling geeft, verkoopt iets.
**Snap je het zo?** Waarom beginnen overheden al in 2030, ook al weten we niet wanneer de machine er is? → Vervangen duurt jaren en een te late start is erger dan een te vroege.
**Ga dieper.** Dit heet risicobeheer: kans × gevolg, en kosten van wachten. Een kleine kans met een enorm gevolg (alle versleuteling kapot) en een lange doorlooptijd van de reparatie rechtvaardigt vroeg beginnen. Daarom is "de dreiging is aannemelijk" een andere uitspraak dan "de dreiging is dichtbij".

### Kaartje 5 — Hoe lees je nieuws over "quantum-doorbraken"?
**Uitleg.** Een vuistregel in vijf vragen: (1) Fysiek of logisch? (2) Hoe nauwkeurig? (3) Wat is er mee berekend: nuttig of kunstmatig? (4) Is het door anderen bevestigd/peer-reviewed? (5) Wie meldt het, en wat verdient die ermee (beurskoers, subsidie, werving)?
**Let op** bij "quantumvoordeel": bedrijven kiezen een taak die klassiek lastig is (random circuit sampling), die zelf geen nut heeft; klassieke onderzoekers kunnen het soms later evenaren.
**Snap je het zo?** Waarom is de vraag "wie verdient hieraan?" nuttig bij nieuws? → Beursgenoteerde bedrijven en onderzoeksgroepen hebben belang bij mooi nieuws; het maakt het nog niet onwaar, maar wel iets om te toetsen.

## Oefenvragen

**M1** V: Welke techniek gebruikt Google voor zijn Willow-chip?
A: Supergeleidende circuits.
Fout: Gevangen ionen | Fotonen | Topologische qubits.
💡 Denk aan de extreem koude koelkast.
U: Willow is supergeleidend. Gevangen ionen is IonQ/Quantinuum; fotonen is PsiQuantum/Xanadu; topologisch is Microsoft.

**M2** V: Welke twee bedrijven gebruiken gevangen ionen?
A: IonQ en Quantinuum.
Fout: Google en IBM | PsiQuantum en Microsoft | QuEra en Pasqal.
💡 Welke bedrijven roemen zich om de hoogste poortnauwkeurigheid?
U: Google en IBM zijn supergeleidend; PsiQuantum fotonen; Microsoft topologisch; QuEra en Pasqal neutrale atomen.

**M3** V: Wat is de sterkte van gevangen ionen ten opzichte van supergeleiders?
A: Zeer nauwkeurige poorten en alle qubits kunnen met elkaar praten.
Fout: Veel sneller | Werken bij kamertemperatuur zonder vacuüm | Makkelijk te maken in een chipfabriek.
💡 Wat is een zwakte van ionen: tempo of nauwkeurigheid?
U: Ionen zijn nauwkeurig maar trager. Supergeleiders zijn sneller en passen in chipfabrieken.

**M4** V: IonQ publiceert een plan voor 2 miljoen fysieke qubits in 2030. Wat is dit?
A: Een roadmap: een plan van het bedrijf, geen bewezen prestatie.
Fout: Een gemeten feit | Een onafhankelijk gecontroleerde meting | Een wettelijke verplichting.
💡 Wie schrijft zo'n plan en wie checkt het?
U: Roadmaps zijn beloftes. Bedrijven schuiven soms; beleggers lezen ze als marketing en als informatie.

**M5** V: Welke vraag helpt het meest bij "1000 qubits!"-nieuws?
A: Hoe nauwkeurig zijn ze, en zijn ze fysiek of logisch?
Fout: Hoe groot is de chip? | Hoe lang is het persbericht? | Welke kleur heeft het logo?
💡 Wat maakt qubits bruikbaar: aantal alleen, of kwaliteit?
U: Zonder kwaliteit is het aantal betekenisloos.

**M6** V: Wat is "quantumvoordeel" in de meeste huidige claims?
A: Een gekozen taak (vaak kunstmatig) waarvoor de quantumcomputer sneller is dan de bekende klassieke methoden, zonder direct praktisch nut.
Fout: Een quantumcomputer die iedereen thuis gebruikt | Bewezen kraken van RSA | Een taak die elke computer sneller doet.
💡 Wat kiest een bedrijf als taak om te winnen?
U: De taak is zorgvuldig gekozen en vaak kunstmatig; klassieke teams kunnen het later evenaren.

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
💡 Het woord begint met "topo".
U: Topologisch (omstreden bewijs).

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
- Google Quantum AI: Willow (Nature, dec 2024); Quantum Echoes (okt 2025); neutrale atomen en PQC-2029 (Google-blog, 25 maart 2026). Geen bevestigde Willow-opvolger gezien (dec 2026).
- IBM: roadmap (Starling 2029, juni 2025); persbericht 30 juli 2026 (70 logische qubits met Univ. of Chicago).
- Quantinuum: Helios (nov 2025, arXiv 2511.05465); maart 2026 meldingen.
- IonQ: Oxford Ionics-overname (juni/sept 2025), eigen roadmap; kritiek op de snelheid in commentaren.
- China: staatsmedia en vakmedia (People's Daily, Quantum Insider, mei 2026 Wukong-180); onafhankelijke verificatie ontbreekt grotendeels.
- NIST IR 8547 (finaal okt 2026 volgens vakmedia): controleer bij NIST. Global Risk Institute "Quantum Threat Timeline Report": raadpleeg de laatste editie voor de percentages.
- Onzekerheid: alle roadmaps zijn plannen; qubit-aantallen en benchmarks verschillen per bedrijf en zijn lastig te vergelijken.

> LACUNE: laatste editie Global Risk Institute Quantum Threat Timeline (percentages), Google Willow-opvolger, en onafhankelijke verificatie van Chinese claims (Tianyan-504, Wukong-180) opzoeken.
> LACUNE: DARPA QBI-stand en IBM Kookaburra-status (2026) bevestigen.
