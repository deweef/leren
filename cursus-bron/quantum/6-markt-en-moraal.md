# BOUW: paginanaam = quantum-h6.html | titel = "Quantum: markt en moraal (verloren munten)"
# Van wie zijn stille of verloren munten, mag je ze pakken of bevriezen, waarom is er geen eerlijke route, en hoe reageert een markt op quantumnieuws.

Stand: december 2026. **Dit is geen beleggingsadvies en geeft geen koopsignalen.** Waar het om meningen gaat, staan beide kanten erbij.

## Leerdoelen
Na dit hoofdstuk kun je…
1. uitleggen wat "stille" of "verloren" munten zijn en waarom je nooit zeker weet dat ze verloren zijn;
2. de drie hoofdopties noemen (niets doen, vrijwillig migreren, bevriezen) en per optie een voor- en nadeel geven;
3. uitleggen waarom er geen "eerlijke route naar binnen" is om verloren munten te pakken (wie ze pakt, steelt);
4. uitleggen hoe een markt op quantumnieuws kan reageren, en hoe je nieuws van ruis scheidt (bijv. een koersdaling na een bericht);
5. onderscheid maken tussen een gecontroleerd feit, een schatting, een gerucht en een mening.

## Leerpad (kaartjes)

### Kaartje 1 — Wat zijn "stille" of "verloren" munten?
**Uitleg.** Bij Bitcoin is een munt van wie de privésleutel heeft. Verlies je die (schijf weggegooid, wachtwoord vergeten, eigenaar overleden zonder erfregeling), dan blijft de munt voor altijd op zijn adres staan: **onbereikbaar** voor iedereen. Daarnaast zijn er munten die gewoon lang niet bewogen hebben ("slapende" of dormant coins): onbekend of de eigenaar nog bestaat.
**Het cruciale punt.** Je kunt van buiten niet zien of een munt "verloren" is of "slapend". Dat een adres 12 jaar niet bewoog, bewijst niets: de eigenaar kan een langetermijnbelegger zijn, kan zijn overleden, of kan zijn sleutel kwijt zijn. Schattingen van "verloren" lopen daarom sterk uiteen; behandel ze als gissing.
**Beeld.** Een kluis op een station die al jaren dicht zit: is de sleutel zoek of komt de eigenaar volgend jaar terug?
**Snap je het zo?** Betekent "12 jaar niet bewogen" dat een munt verloren is? → Nee, het kan slapend zijn.
**Ga dieper.** Onderzoekers schatten dat een flink deel van de voorraad nooit meer bewogen wordt. Het aantal munten met openbare publieke sleutel (kwetsbaar voor Shor) is ruim 5 tot 7 miljoen BTC volgens verschillende bronnen (dec 2026); daarvan zijn sommige actief, andere slapend of verloren. Een deel ervan zijn de vroegste, grote voorraden (waaronder een grote voorraad van de anonieme bedenker van Bitcoin). Het is een schatting.

### Kaartje 2 — Waarom quantum dit probleem scherp maakt
**Uitleg.** Zonder quantum zijn verloren munten gewoon weg. Met een voldoende grote quantumcomputer (hoofdstuk 2 en 4) kan iemand uit een openbare publieke sleutel de privésleutel afleiden en de munten verplaatsen. Dan bepaalt niet de eigenaar maar de eerste met de machine wat ermee gebeurt.
**Gevolg.** Ineens is de vraag niet meer technisch maar moreel en economisch: **van wie zijn deze munten?**
**Snap je het zo?** Waarom wordt het een morele vraag? → Als de eigenaar er niet meer is, bepaalt de eerste die de sleutel kan afleiden wat er gebeurt.

### Kaartje 3 — Van wie zijn ze? Drie zienswijzen
**Uitleg.** Over van-wie-zijn-ze zijn de meningen echt verdeeld. Drie argumenten:
1. **"Wie de sleutel heeft, is eigenaar" (code is law).** Een munt is wiskundig van wie de sleutel kan produceren. Als iemand dat later met een quantumcomputer doet, is dat vervelend, maar het systeem werkt volgens zijn regels.
2. **"Eigendom is een afspraak, niet alleen een sleutel."** Het eigendom van de oorspronkelijke eigenaar (of erfgenamen) verdwijnt niet doordat een aanvaller wiskunde loslaat. Pakken is dan diefstal, ook al is het technisch mogelijk.
3. **"Het netwerk is van iedereen."** Verloren munten die plots in handen van één quantum-bezitter komen, kunnen markt en vertrouwen ontwrichten. Dan is de vraag wat het beste is voor het hele netwerk.
**Wat het niet is.** Het is geen juridisch advies; de rechtspositie (is een munt eigendom? van wie? wat bij erfgenamen?) verschilt per land en is onduidelijk.
**Snap je het zo?** Wat is het tegenargument tegen "wie de sleutel heeft is eigenaar"? → Technisch kunnen is nog niet hetzelfde als mogen; de oorspronkelijke eigenaar of erfgenamen kunnen aanspraak hebben.

### Kaartje 4 — Mag je ze pakken? En waarom is er geen eerlijke route naar binnen?
**Uitleg.** Stel iemand vindt een manier om verloren munten te "redden". Wie zou ze mogen pakken?
- **Eigenaar zelf:** kan zich niet meer melden (sleutel weg). Een claim zonder sleutel is niet te controleren: iedereen kan zeggen dat hij de eigenaar was.
- **De finder met een quantumcomputer:** rechtvaardigt niets; het is technisch gelijk aan een inbreker die toevallig eerst een betere dievenset heeft. Hij profiteert van een kwetsbaarheid die iedereen weet.
- **Een gemeenschap die ze "teruggeeft" aan het netwerk:** dan beslist iemand (wie?) wat er met andermans bezit gebeurt: dat is confiscatie.
- **Een veiling of vrijwillige claimprocedure:** lijkt eerlijk, maar iedereen kan zich voordoen als eigenaar; er is geen onafhankelijke manier om het eigendom te bewijzen zonder de sleutel.
**Conclusie.** Er is geen route naar binnen waarbij niemand benadeeld wordt. Elke optie is óf diefstal (door de aanvaller), óf een regelwijziging (door de gemeenschap), óf stilzitten (en de aanvaller wint). Daarom is dit een echt dilemma, geen rekenprobleem.
**Snap je het zo?** Waarom is een "veiling van verloren munten" niet automatisch eerlijk? → Je kunt eigendom zonder sleutel niet bewijzen, dus iedereen kan zich als eigenaar voordoen.
**Ga dieper.** Verwante vraag uit de gewone wereld: wat gebeurt er met een kluis waarvan niemand de sleutel meer heeft? In de gewone wereld bestaat er een instantie (gemeente, rechter) die dat regelt; bij gedecentraliseerde systemen ontbreekt zo'n instantie bewust. Dat is de kern van het conflict.

### Kaartje 5 — De opties die op tafel liggen (stand dec 2026)
**Uitleg.** Voor Bitcoin zijn de discussies concreet:
- **Niets doen / vrijwillig migreren.** Elke eigenaar verplaatst zijn munten zelf naar nieuwe, quantumbestendige adressen zodra die bestaan. Wie dat niet doet (slapend of verloren) blijft kwetsbaar. Voorstander o.a. Adam Back (voorstander van vrijwillig upgraden zonder dwang).
- **Nieuw adrestype (BIP-360)** dat de publieke sleutel verbergt. Concept (dec 2026).
- **Overgang met bevriezing (BIP-361, concept, voorgesteld april 2026).** Stapsgewijs: eerst nieuw adrestype; later nieuwe uitgaven vanaf kwetsbare adressen onmogelijk maken (bevriezen via een "flag day"-softfork), zodat een quantumdief ze niet kan afromen. Voorstanders (o.a. Jameson Lopp en medeauteurs; in december 2026 sprak ook Michael Saylor steun uit voor bevriezen van verloren munten): beter bevroren dan gestolen en weggezet op de markt. Tegenstanders (o.a. Adam Back, en Tether's CEO riep op 4 dec 2026 "No freeze"): bevriezen is confiscatie en breekt het principe dat niemand je munten kan afnemen.
- **Splitsing van twee vragen.** Meerdere ontwikkelaars (o.a. Mike Schmidt en Bryan Bishop, volgens berichten van 5-6 dec 2026) willen de technische upgrade (nieuwe handtekening) los zien van de politieke beslissing over bevriezen, om het besluit over de upgrade niet te vertragen.
**Waar ethisch om te strijden valt:** is "geen verandering" ook een keuze (de aanvaller wint), is "bevriezen" ook een keuze (de gemeenschap beslist over andermans munten)? Beide hebben verliezers.
**Snap je het zo?** Welke twee vragen worden nu los van elkaar gezien? → De technische upgrade (nieuwe handtekening) en de beslissing over bevriezen.
**Ga dieper.** Een soft fork is een regelwijziging die oude software nog accepteert; een hard fork splitst het netwerk. Voor bevriezen is een soft fork genoeg (nodes weigeren simpelweg transacties van oude adressen), maar ook die vraagt brede steun van miners/nodes/gebruikers. Bitcoin heeft geen centrale baas; veranderingen vergen consensus, en de geschiedenis (de blokgroottegrens-oorlog van 2015-2017) laat zien dat dat jaren kan duren.

### Kaartje 6 — Hoe reageert een markt op quantumnieuws? (voorbeeld: week van 1-5 december 2026)
**Uitleg.** Markten reageren op wat mensen *denken dat het betekent*, niet op bewezen feiten. In de week van 1 tot 5 december 2026 zagen we twee dingen in tegenovergestelde richting (volgens persberichten en financiële media; precieze percentages verschillen per bron en kunnen later bijgesteld zijn):
- **Donderdag 3 december:** berichten over een oproep van de NSA om sneller over te stappen op quantumbestendige versleuteling. Aandelen van quantumbedrijven (bijv. IonQ, D-Wave, Rigetti) stegen sterk (volgens media 9% tot ruim 20% op één dag, afhankelijk van bedrijf) terwijl bitcoin tegelijk daalde (volgens media >10%).
- **Vrijdag 4 december:** een niet-bevestigd gerucht (afkomstig van een bekende online persoon) dat een AI-lab een fundamentele quantumdoorbraak had bewezen ("P = BQP"), werd door een medewerker van dat lab ontkend. Quantumaandelen daalden meer dan 10% (gaven een deel van een week-rally van ~40% terug); bitcoin zakte verder.
**Wat je hieruit leert (analyse, geen advies):**
1. **Nieuws en koers hangen aan verwachting.** Een oproep om te migreren is voor beveiligers een voorzorgsbericht, maar voor beleggers klonk het als "quantum komt dichterbij": goed voor quantumaandelen, slecht voor een munt die erdoor bedreigd wordt.
2. **Een gerucht is geen feit.** Een niet-bevestigde claim bewoog de koers voordat er iets gecontroleerd was. Dat is normaal bij onzekerheid: de markt prijst eerst en checkt later.
3. **Dezelfde stap, tegengestelde effecten.** Wat goed is voor de ene partij (quantumbedrijven) kan slecht zijn voor een andere (bitcoin, gevoelig voor quantumrisico).
4. **Aandelen met een verhaal bewegen hard.** Kleine bedrijven met hoge verwachtingen maar weinig omzet reageren overdreven op nieuws. Een week van +40% gevolgd door -10% in een dag is normaal voor dit soort aandelen en zegt niets over de technische voortgang.
5. **Nieuws is niet automatisch een signaal.** Dit is geen advies om te kopen of te verkopen.
**Beeld.** Een emmer water op een rand: een kleine duw kan hem laten schommelen, maar zegt niets over de hoeveelheid water.
**Snap je het zo?** Waarom kunnen quantumaandelen stijgen en bitcoin dalen op hetzelfde bericht? → Het bericht betekent "quantum komt dichterbij": goed voor wie quantum bouwt, slecht voor wie ermee bedreigd wordt.
**Ga dieper.** Vragen die je jezelf kunt stellen bij een koersdaling na een bericht: wat is er precies aangekondigd (feit/gerucht/mening)? Is dit nieuw of al bekend? Zijn er partijen met een financieel belang bij het verhaal (het bedrijf, de verkoper, een influencer)? Hoe vaak daalde dezelfde koers de maand ervoor zonder nieuws? Verwarring tussen *correlatie* en *oorzaak* is het meest voorkomende denkfout.

### Kaartje 7 — Een eerlijke bril: vijf stappen bij quantumnieuws
**Uitleg.**
1. Wat is er exact gemeld, en door wie (primaire bron)?
2. Is het een **feit** (gecontroleerd), **schatting**, **gerucht** of **mening**?
3. Wat is het ergste en het beste dat er volgens de bron uit kan volgen, en hoe lang duurt dat?
4. Wie verdient eraan als jij het gelooft?
5. Wat zou ik zien als het niet waar was?
**Snap je het zo?** Bij een bericht "AI-lab bewijst P = BQP": welke stap gebruik je als eerste? → Wat is er gemeld en door wie (en is het bevestigd door het lab zelf)?

## Oefenvragen

**M1** V: Wat is het verschil tussen "slapende" en "verloren" munten?
A: Verloren = de sleutel is weg en de munt is onbereikbaar; slapend = al lang niet bewogen, maar de eigenaar kan er nog zijn. Van buiten zie je het verschil niet.
Fout: Ze zijn hetzelfde | Slapend zijn gestolen munten | Verloren munten zijn altijd van de uitgever.
💡 Wat zie je van buiten: alleen of iets beweegt, of ook waarom niet?
U: Je ziet alleen beweging; de reden niet.

**M2** V: Waarom maakt een toekomstige quantumcomputer verloren munten een probleem?
A: Hij kan uit een openbare publieke sleutel de privésleutel afleiden, waardoor iemand anders de munten kan verplaatsen.
Fout: Hij zou munten bijmaken | Hij zou de blockchain wissen | Hij maakt het netwerk sneller.
💡 Welke sleutel moet je kennen om munten te verplaatsen?
U: Shor kraakt het verband tussen publieke en privésleutel.

**M3** V: Welk argument hoort bij "bevriezen is confiscatie"?
A: Het netwerk beslist over andermans bezit, terwijl niemand je munten zou mogen afnemen.
Fout: Bevriezen maakt Bitcoin sneller | Bevriezen is verboden door quantum | Bevriezen is gratis.
💡 Wie beslist bij bevriezen, en over wiens munten?
U: Dat is het kernargument van tegenstanders van BIP-361-achtige plannen.

**M4** V: Welk argument hoort bij "bevriezen is beter dan laten stelen"?
A: Als niets gebeurt, pakt de eerste met een quantumcomputer de munten en kan hij de markt overspoelen; bevriezen voorkomt dat.
Fout: Bevriezen geeft de munten aan de bevriezers | Bevriezen is altijd populair | Quantum kan niet stelen.
💡 Wat gebeurt er als niemand ingrijpt?
U: Niets doen is ook een keuze, met een winnaar.

**M5** V: Waarom is een "veiling van verloren munten" niet vanzelf eerlijk?
A: Zonder sleutel kun je eigendom niet bewijzen; iedereen kan zich als eigenaar voordoen.
Fout: Omdat veilingen verboden zijn | Omdat de munten niets waard zijn | Omdat een veiling altijd te lang duurt.
💡 Hoe bewijs je dat het jouw munt was?
U: Geen sleutel = geen bewijs.

**M6** V: In de week van 1-5 dec 2026 stegen quantumaandelen op een NSA-bericht, terwijl bitcoin daalde. Wat is de beste verklaring?
A: Het bericht werd gelezen als "quantum komt dichterbij": goed voor wie quantum bouwt, slecht voor wat ermee bedreigd wordt.
Fout: Bitcoin was ineens technisch kapot | Quantumaandelen zijn altijd goedkoper op donderdag | De NSA kocht bitcoin.
💡 Wat betekent het bericht voor een quantumbouwer, wat voor een munt met kwetsbare handtekening?
U: Het is verwachting, geen feit. Let op: dit is een verklaring (analyse) en geen bewezen oorzaak.

**M7** V: Een niet-bevestigd gerucht beweegt de koers. Wat is de verstandigste eerste stap?
A: Vragen wie het zegt, of het door de bron wordt bevestigd of ontkend, en wie belang heeft.
Fout: Direct kopen | Direct verkopen | Het gerucht doorsturen.
💡 Gerucht ≠ feit.
U: De markt prijst eerst en checkt later. Wie het gerucht rondstuurt kan er zelf aan verdienen.

**M8** V: Welk deel is een feit, geen mening? ("Bitcoin daalde op donderdag", "bevriezen is onrechtvaardig", "de quantumbedreiging is overdreven", "quantum komt in 2029")
A: "Bitcoin daalde op donderdag" (te controleren in koersdata).
Fout: "Bevriezen is onrechtvaardig" | "De quantumbedreiging is overdreven" | "Quantum komt in 2029".
💡 Welke uitspraak kun je met data controleren?
U: De rest zijn meningen of voorspellingen. Let op: ook de koersbeweging moet je met een betrouwbare bron controleren; bij kleine details lopen bronnen uiteen.

**I1** (invul, woord) V: Een regelwijziging die oude software nog accepteert, heet een ___ fork (zacht). A: soft.
💡 Het tegenovergestelde van hard.
U: Soft fork.

**I2** (invul, woord) V: Munten die lang niet bewogen zijn en waarvan we niet weten of de eigenaar bestaat, noemen we ... (Engels, dormant) of "slapende" munten. Vul het Nederlandse woord in. A: slapende.
💡 Denk aan een winterslaap.
U: Slapende munten.

## Spel-ideeën
1. **Feit, schatting, gerucht, mening.** Uitspraken uit een nepnieuwsbericht over quantum en munten sorteren in vier bakken.
2. **Het dilemma.** Drie opties (niets, vrijwillig, bevriezen); per optie kiest de speler wie er wint of verliest (eigenaar, quantumdief, gemeenschap, markt). Er is geen optie zonder verliezer.
3. **Nieuws-bril.** De speler loopt de 5 vragen van kaartje 7 af bij een fictief bericht (zonder echte namen of koersen) en krijgt punten voor goede vragen.

## Eindcheck ("berg")
Kamp 1 (wat zijn ze): M1, I2. Kamp 2 (probleem en dilemma): M2, M5. Kamp 3 (argumenten): M3, M4, I1. Kamp 4 (markt en nieuws): M6, M7, M8. Naam: "Het dilemma".

## Bronnen en dateringen (stand 5 dec 2026)
- CoinDesk 22 nov 2026 (Bitcoin quantum: custodians, bridges, ~6 miljoen munten) en 26 apr 2026 (bevriezing 5,6 miljoen BTC); Forbes 2 aug 2026; CryptoTimes 6 dec 2026 (Mike Schmidt); aantallen kwetsbare BTC verschillen per bron (5,6 tot ~7 miljoen).
- BIP-360 en BIP-361: concepten, niet geactiveerd (dec 2026).
- Markt: Yahoo Finance/247WallSt/TechTimes/CoinCentral, 3-5 dec 2026. Percentages en bitcoinkoersen verschillen per bron; behandel ze als ruwe orde van grootte. Het P=BQP-gerucht: niet bevestigd, door het lab ontkend.
- Geen beleggingsadvies; geen koopsignalen. Rechtspositie van crypto-eigendom verschilt per land.
- Onzekerheid: de aantallen "verloren" munten zijn gissingen; de oorzaak van een koersbeweging is zelden met zekerheid vast te stellen.

> LACUNE: koersdata en percentages van 3-5 dec 2026 uit primaire koersbron halen; stand BIP-360/361 bij de BIP-repo nagaan.
