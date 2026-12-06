# BOUW: paginanaam = nieuws.html | titel = "Nieuws uitgelegd: haast met quantumveilige sloten"
# Week 49 (2-5 dec 2026): de NSA zegt "begin nu", en twee AI-bedrijven melden zwakke plekken in versleuteling. Wat betekent dat, en wat niet?

Nieuws uitgelegd: een echt bericht van deze week, uitgelegd in gewone taal. Dit nieuws sluit aan op **Quantum hoofdstuk 4 en 5** (wat ligt er open, hoe verdedigen we ons) en **AI hoofdstuk 3** (veiligheid). Stand: 6 december 2026.

## Leerdoelen
Na dit nieuwsbericht kun je…
1. vertellen wat de NSA op 2 december adviseerde en voor wie;
2. uitleggen wat een **crypto-inventaris** is en waarom dat de eerste stap is;
3. uitleggen waarom haast nodig is: **nu oogsten, later ontsleutelen**;
4. vertellen wat Anthropic en OpenAI op 5 december meldden, en wat ze níet zeiden;
5. het dilemma van **verantwoord melden** van een zwakke plek uitleggen.

## Leerpad (kaartjes)

### Kaartje 1 — Wat zei de NSA?
**Uitleg.** Op 2 december publiceerde de **NSA**, de Amerikaanse dienst die onder meer over versleuteling van overheidssystemen gaat, een advies met de titel *"Immediate Actions to Push Toward Post-Quantum"*: direct actie richting quantumveilige versleuteling. Het advies is bedoeld voor eigenaren en leveranciers van **nationale veiligheidssystemen** in de VS, maar wordt wereldwijd gelezen. De kern: wacht niet tot de deadline, begin **nu**.
**Beeld.** De brandweer die niet zegt "er is brand", maar "controleer vandaag je rookmelders en vluchtroutes, want de verbouwing begint volgend jaar".
**Snap je het zo?** Zegt de NSA dat er nu al een quantumcomputer is die versleuteling kraakt? → Nee. De boodschap is: de overstap duurt jaren, dus je moet nu beginnen.
**Kies.** Goed: Nee, maar de overstap duurt jaren, dus begin nu | Fout: Ja, de NSA heeft er zelf een gebouwd | Ja, volgens de NSA heeft China er een | Nee, en overstappen hoeft pas na 2035

### Kaartje 2 — Stap 1: weet wat je hebt (de crypto-inventaris)
**Uitleg.** Je kunt geen sloten vervangen als je niet weet waar ze zitten. De eerste stap in het advies is daarom een **crypto-inventaris**: een lijst van alle plekken waar versleuteling wordt gebruikt. Denk aan beveiligde websiteverbindingen (TLS), VPN's (IPsec), inloggen op servers op afstand (SSH), certificaten (PKI) en **ondertekende software-updates** (code signing). Daarna: nieuwe apparaten en software alleen nog kopen als ze quantumveilig kunnen (de NSA-set heet **CNSA 2.0**, met nieuwe recepten zoals ML-KEM en ML-DSA), en ook de **firmware** en het **vertrouwensanker in de hardware** quantumveilig maken.
**Beeld.** Voordat de slotenmaker komt, loop je door het hele huis en schrijf je elke deur, elk raam en elke kluis op.
**Snap je het zo?** Waarom begint het advies met een lijst maken, en niet meteen met nieuwe versleuteling? → Omdat je pas iets kunt vervangen als je weet waar het overal zit. Vaak zit versleuteling op plekken die niemand meer weet.
**Kies.** Goed: Je kunt pas vervangen als je weet waar het zit | Fout: Nieuwe versleuteling bestaat nog niet | Een lijst maken is goedkoper dan iets doen | Zo kun je oude versleuteling meteen uitzetten
**Ga dieper.** De officiële CNSA 2.0-planning: vanaf 1 januari 2027 moeten nieuwe aankopen voor deze systemen quantumveilig zijn, oude recepten moeten eind 2030 uitgefaseerd zijn en uiterlijk eind 2031 moet alles over zijn. Het nieuwe advies zegt eigenlijk: die data staan, maar wacht er niet op. ML-KEM (sleutels uitwisselen) en ML-DSA (handtekeningen) zijn de NIST-standaarden uit 2024 die je in Quantum hoofdstuk 5 tegenkwam.

### Kaartje 3 — Waarom nu al? Nu oogsten, later ontsleutelen
**Uitleg.** Een quantumcomputer die onze huidige versleuteling kraakt, bestaat nog niet. Waarom dan haast? Omdat iemand **nu** versleutelde berichten kan opslaan en ze **later** openmaakt, zodra die computer er wel is. Dat heet **"harvest now, decrypt later"**: nu oogsten, later ontsleutelen. Voor geheimen die over tien jaar nog geheim moeten zijn (medische gegevens, staatsgeheimen, bedrijfsplannen) is het risico dus nu al echt. En een overstap van een hele organisatie duurt al snel vijf tot tien jaar.
**Beeld.** Een dief die nu je kluis meeneemt en hem in zijn schuur zet, wachtend op een boor die over een paar jaar te koop is.
**Snap je het zo?** Welke gegevens lopen het meeste risico door "nu oogsten, later ontsleutelen"? → Gegevens die lang geheim moeten blijven, zoals medische dossiers of staatsgeheimen. Een berichtje dat morgen niet meer uitmaakt, loopt weinig risico.
**Kies.** Goed: Gegevens die lang geheim moeten blijven, zoals medische dossiers | Fout: Korte berichtjes die morgen niet meer uitmaken | Gegevens die al openbaar op internet staan | Wachtwoorden die je elke maand wijzigt

### Kaartje 4 — Drie dagen later: de AI-bedrijven
**Uitleg.** Op 5 december kwamen **Anthropic** (de maker van Claude, waarmee deze cursus gemaakt is) en **OpenAI** (de maker van ChatGPT) met een gezamenlijke verklaring. Wat ze zeiden: tijdens het testen van nog niet uitgebrachte AI-modellen vonden ze, los van elkaar, **zwakke plekken in een deel van de versleuteling** die het internet beschermt. Ze meldden dat direct aan de Amerikaanse overheid. Volgens hen is het **geen directe dreiging voor het publiek**, en het raakt **niet** de nieuwe quantumveilige NIST-standaarden. Ze vervroegen wel hun eigen overstap naar quantumveilige versleuteling, naar de eerste helft van 2027.
**Wat ze níet zeiden:** welke versleuteling het precies is, hoe het werkt en hoe snel het misbruikt zou kunnen worden. Dat houden ze bewust geheim.
**Beeld.** Twee slotenmakers die allebei merken dat een bepaald slot te openen is met een nieuw soort gereedschap. Ze vertellen het aan de politie, maar niet aan iedereen hoe het moet.
**Snap je het zo?** Gaat het hier om een quantumcomputer? → Nee. Het gaat om AI-modellen die zwakke plekken vonden. Wel wijst het dezelfde kant op: snel overstappen naar de nieuwe, quantumveilige recepten.
**Kies.** Goed: Nee, om AI-modellen die zwakke plekken vonden | Fout: Ja, de AI-bedrijven bouwden een quantumcomputer | Ja, AI draait voortaan op quantumchips | Nee, om een gewoon datalek bij een bank

### Kaartje 5 — Het dilemma van verantwoord melden
**Uitleg.** Wie een gat in de beveiliging vindt, zit met een dilemma. Vertel je alles, dan kunnen verdedigers het snel dichten, maar ook aanvallers ermee aan de slag. Zeg je niets, dan blijft iedereen kwetsbaar. De gebruikelijke middenweg heet **verantwoord melden** (responsible disclosure): eerst stil melden bij wie het kan oplossen, pas later details publiceren. Daar kwam ook kritiek op: het techblog Gizmodo noemde de verklaring vaag ("vagueposting"), omdat je zonder details niet kunt controleren hoe ernstig het is.
**Beeld.** Een lekke dijk: je waarschuwt eerst het waterschap, en roept niet op het plein precies waar de zwakke plek zit.
**Snap je het zo?** Waarom kun je de verklaring van de AI-bedrijven niet zelf controleren? → Omdat ze de details geheim houden. Je moet hun woord en dat van de overheid voorlopig vertrouwen, en dat is precies waar de kritiek over gaat.
**Kies.** Goed: Ze houden de details bewust geheim | Fout: De verklaring is alleen in het Engels | De wiskunde is te moeilijk voor wie dan ook | Het staat alleen in betaalde vakbladen
**Ga dieper.** Let op de belangen. De bedrijven laten zien hoe krachtig hun nieuwe modellen zijn, en dat is ook goede reclame. Dat maakt het nieuws niet onwaar, maar het is een reden om op onafhankelijke bevestiging te wachten. En eerlijk: deze cursus is gemaakt met Claude, van een van de twee bedrijven. Amerikaanse overheidsdiensten zeiden in dezelfde week dat er geen directe, grootschalige dreiging is.

### Kaartje 6 — Wat betekent dit voor jou?
**Uitleg.** Thuis hoef je bijna niets te doen: houd je apparaten, browser en apps **up-to-date**, want de overstap naar nieuwe versleuteling komt via updates. Op je werk is de vraag groter: weet de organisatie (of de IT-leverancier) waar overal versleuteling zit, en staat quantumveiligheid al in de inkoopeisen? Dat zijn precies de stappen uit het NSA-advies, en ook de Cyberbeveiligingswet vraagt dat je je digitale risico's beheerst.
**Beeld.** Nieuwe sloten komen bij jou thuis vanzelf mee met de updates. Op het werk moet iemand de lijst met deuren bijhouden.
**Snap je het zo?** Wat is het belangrijkste dat je thuis kunt doen? → Updates installeren. Dan komen de nieuwe, quantumveilige recepten vanzelf binnen.
**Kies.** Goed: Updates installeren | Fout: Een nieuwe telefoon kopen | Alle versleuteling uitzetten | Je wachtwoorden elke week wijzigen

## Oefenvragen

**M1** V: Wat was de kern van het NSA-advies van 2 december?
A: Begin nu met de overstap naar quantumveilige versleuteling, niet pas bij de deadline.
Fout: Er is een quantumcomputer die alles kraakt, zet alles uit | Stop met versleutelen, het helpt toch niet | Wacht tot 2031 en vervang dan alles tegelijk.
💡 Kijk naar de titel: "Immediate Actions…".
U: De boodschap is: nu beginnen, want het duurt jaren. Er is (nog) geen kraakmachine, stoppen met versleutelen is het slechtste wat je kunt doen, en tot 2031 wachten is precies wat het advies afraadt.

**M2** V: Wat is een crypto-inventaris?
A: Een lijst van alle plekken in een organisatie waar versleuteling wordt gebruikt.
Fout: Een kluis met cryptomunten | Een lijst van alle wachtwoorden van medewerkers | Een nieuw soort quantumcomputer.
💡 Inventaris = lijst van wat je hebt.
U: Je schrijft op waar versleuteling zit (websites, VPN, servers, certificaten, updates), zodat je weet wat er vervangen moet. Het gaat niet over cryptomunten, niet over wachtwoorden en het is geen computer.

**M3** V: Waarom is "nu oogsten, later ontsleutelen" een reden voor haast?
A: Aanvallers kunnen versleutelde gegevens nu opslaan en ze openen zodra er een sterke quantumcomputer is.
Fout: Omdat quantumcomputers al je gegevens nu meteen kunnen lezen | Omdat oogsten in de winter niet kan | Omdat oude gegevens vanzelf onversleuteld raken.
💡 De dief met de kluis in zijn schuur.
U: Wat nu wordt onderschept, kan later alsnog open. Een quantumcomputer leest nu nog niets, het gaat niet om landbouw, en gegevens raken niet vanzelf onversleuteld.

**M4** V: Wat meldden Anthropic en OpenAI op 5 december?
A: Dat hun nog niet uitgebrachte AI-modellen zwakke plekken vonden in een deel van de internetversleuteling, gemeld aan de Amerikaanse overheid.
Fout: Dat ze samen een quantumcomputer hebben gebouwd | Dat de nieuwe NIST-standaarden gekraakt zijn | Dat ze precies hebben gepubliceerd hoe je de versleuteling kraakt.
💡 Wie vond het: een machine van ijzer en kou, of een AI-model?
U: AI-modellen vonden zwakke plekken. Er is geen quantumcomputer gebouwd, de NIST-standaarden zijn volgens hen juist níet geraakt, en de details zijn bewust geheim gehouden.

**M5** V: Raakt het nieuws van de AI-bedrijven de nieuwe quantumveilige NIST-standaarden?
A: Nee, volgens hun verklaring niet.
Fout: Ja, die zijn nu onbruikbaar | Ja, maar alleen in Europa | Dat weet niemand, het staat er niet in.
💡 Lees kaartje 4 nog eens: wat zeiden ze over NIST?
U: De verklaring zegt uitdrukkelijk dat de NIST-standaarden niet geraakt zijn. Ze zijn dus niet onbruikbaar, er is geen Europese uitzondering, en het staat er wel degelijk in.

**M6** V: Wat is verantwoord melden (responsible disclosure)?
A: Een zwakke plek eerst stil melden bij wie het kan oplossen, en pas later details publiceren.
Fout: Een zwakke plek meteen met alle details op internet zetten | Een zwakke plek verkopen aan de hoogste bieder | Een zwakke plek geheimhouden en nooit iemand vertellen.
💡 De lekke dijk: wie waarschuw je eerst?
U: Eerst de verdediger, dan pas het publiek. Alles meteen publiceren helpt aanvallers, verkopen is crimineel, en nooit iets zeggen laat iedereen kwetsbaar.

**M7** V: Wat was de kritiek op de verklaring van de AI-bedrijven?
A: Hij was zo vaag dat niemand kon controleren hoe ernstig het is.
Fout: Hij was te lang en te technisch | Hij gaf aanvallers precies het recept | Hij kwam te laat, pas jaren na de ontdekking.
💡 Wat ontbrak er aan de verklaring?
U: Gizmodo noemde het "vagueposting": zonder details geen controle. De verklaring was niet lang of technisch, gaf juist géén recept, en de ontdekking werd snel gemeld.

**M8** V: Wat is voor gewone thuisgebruikers het belangrijkste?
A: Apparaten, browser en apps up-to-date houden, want nieuwe versleuteling komt via updates.
Fout: Zelf een quantumveilig slot installeren via de terminal | Al je wachtwoorden vandaag veranderen | Stoppen met internetbankieren.
💡 Hoe komen nieuwe sloten bij jou thuis binnen?
U: Updates doen het werk. Zelf iets installeren is niet nodig, wachtwoorden veranderen helpt hier niet (het gaat om versleuteling, niet om je wachtwoord), en stoppen met internetbankieren is overdreven.

**M9** V: Waarom is het goed om bij dit nieuws op onafhankelijke bevestiging te wachten?
A: Omdat de bedrijven ook belang hebben bij laten zien hoe sterk hun AI is, en de details geheim zijn.
Fout: Omdat AI-bedrijven altijd liegen | Omdat de NSA het tegendeel heeft gezegd | Omdat het nieuws al weer is ingetrokken.
💡 Wie heeft er baat bij dit bericht?
U: Belang plus geen details = voorzichtig zijn met conclusies. "Altijd liegen" is net zo onzorgvuldig, de NSA heeft het niet tegengesproken, en het nieuws is niet ingetrokken.

**I1** (invul, woord) V: Nieuwe recepten die bestand zijn tegen quantumcomputers heten …-quantum versleuteling. A: post.
💡 Latijn voor "na".
U: Post-quantum: versleuteling voor ná de komst van de quantumcomputer.

**I2** (invul, getal) V: Vanaf welk jaar moeten nieuwe aankopen voor Amerikaanse nationale veiligheidssystemen quantumveilig zijn volgens CNSA 2.0? A: 2027.
💡 Ga dieper bij kaartje 2: vanaf 1 januari van het komende jaar.
U: Vanaf 1 januari 2027. Eind 2030 moeten oude recepten uitgefaseerd zijn, eind 2031 moet alles over zijn.

## Eindcheck ("berg"): alle doelen één keer
Alle vragen één keer goed. Aanbevolen bergnaam: "De kluisdeur".

## Bronnen en dateringen (stand 6 dec 2026)
- NSA, "Immediate Actions to Push Toward Post-Quantum" (2 dec 2026), besproken door eWeek ("NSA urges post-quantum cryptography migration"), Quantum Computing Report en CSO Online.
- NSA, CNSA 2.0-factsheet (planning 2027 / 2030 / 2031).
- Anthropic, "Joint statement on recent advances in cryptography" (5 dec 2026, anthropic.com/news); OpenAI, dezelfde verklaring (openai.com).
- Gizmodo over de verklaring ("vagueposting"), dec 2026.
- Gecontroleerd via meerdere zoekresultaten; niet elke pagina kon vanuit deze omgeving geopend worden.
> LACUNE: Welke versleuteling de AI-modellen precies raakten en hoe ernstig het is, is niet openbaar. Berichten dat ook andere grote techbedrijven de verklaring steunden, konden we niet bevestigen en staan er daarom niet in.
