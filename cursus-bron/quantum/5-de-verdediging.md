# BOUW: paginanaam = quantum-h5.html | titel = "Quantum: de verdediging"
# Quantumbestendige encryptie (NIST-standaarden 2024), hoe die werkt in gewone taal, hybride overstap, "nu oogsten, later ontcijferen" en waarom crypto-agility telt.

Stand: december 2026. Controleer de status van standaarden altijd bij NIST.

## Leerdoelen
Na dit hoofdstuk kun je…
1. uitleggen wat "post-quantum cryptografie" (PQC) is, en het verschil met "quantumcryptografie";
2. de drie NIST-standaarden uit 2024 noemen (ML-KEM, ML-DSA, SLH-DSA) en waar ze voor dienen;
3. in een beeld uitleggen waarom roosterproblemen ("lattices") moeilijk zijn, ook voor quantumcomputers;
4. uitleggen waarom een hybride aanpak slim is;
5. uitleggen wat crypto-agility is, en wat je als organisatie of als gewone gebruiker nú kunt doen.

## Leerpad (kaartjes)

### Kaartje 1 — Twee dingen met "quantum" in de naam
**Uitleg.** Let op, twee verschillende dingen:
- **Post-quantum cryptografie (PQC)**: gewone software met nieuwe wiskunde die ook een quantumcomputer niet kan kraken. Draait op gewone computers en telefoons. Dit is de hoofdverdediging.
- **Quantumcryptografie (QKD, quantum key distribution)**: sleutels uitwisselen met quantumdeeltjes via speciale glasvezel of satelliet. Bijzondere apparatuur, beperkt bereik, nauwelijks breed inzetbaar; veel overheden (o.a. NSA, NCSC-VK) raden het voor algemeen gebruik af en kiezen PQC.
**Snap je het zo?** Welke van de twee draait op je gewone telefoon? → PQC. Dat is gewone software met nieuwe wiskunde; QKD heeft speciale glasvezel of een satelliet nodig.
**Kies.** Goed: PQC (post-quantum cryptografie) | Fout: QKD (quantumcryptografie) | Allebei | Geen van beide

### Kaartje 2 — De NIST-standaarden (2024)
**Uitleg.** Na een wedstrijd van 8 jaar (2016-2024) met honderden inzendingen, publiceerde het Amerikaanse NIST in augustus 2024 de eerste standaarden:
- **ML-KEM** (FIPS 203, uit "Kyber"): om een geheime sleutel af te spreken (vervangt RSA/ECDH-sleuteluitwisseling).
- **ML-DSA** (FIPS 204, uit "Dilithium"): digitale handtekeningen (vervangt RSA/ECDSA-handtekeningen).
- **SLH-DSA** (FIPS 205, uit "SPHINCS+"): een tweede handtekening, gebaseerd op hashes (andere wiskunde als reserve; groter en trager).
**Later:**
- **HQC**: in maart 2025 gekozen als reserve-sleuteluitwisseling met andere wiskunde (codes). NIST mikte op een conceptstandaard (FIPS 207) in 2026 en een definitieve in 2027; in oktober 2026 was zelfs het concept nog niet verschenen (IETF-document, okt 2026).
- **FN-DSA** (FIPS 206, uit "Falcon"): handtekening met kleinere handtekeningen. Stand 5 dec 2026: nog geen definitieve standaard gevonden; vakmedia verwachten die eind 2026 of in 2027.
- **NIST IR 8547** (definitief 27 oktober 2026): quantum-kwetsbare algoritmen verouderd na 2030, niet meer toegestaan na 2035.
**Beeld.** Nieuwe sloten met nieuwe sleutelvormen: alle winkels, fabrieken en huizen moeten ze op termijn krijgen.
**Snap je het zo?** Welke standaard is bedoeld om een sleutel af te spreken? → ML-KEM. ML-DSA, SLH-DSA en FN-DSA zijn voor handtekeningen, niet om een sleutel af te spreken.
**Kies.** Goed: ML-KEM | Fout: ML-DSA | SLH-DSA | FN-DSA
**Ga dieper.** De namen: ML = "module-lattice" (rooster), KEM = key-encapsulation mechanism, DSA = digital signature algorithm, SLH = "stateless hash-based". ML-KEM-768 is de meest gebruikte parameterset; publieke sleutels en cijferteksten zijn ruim 1 kB (RSA-2048: 256 bytes), ML-DSA-handtekeningen ruim 2 kB (ECDSA: 64 bytes). Groter betekent: meer bandbreedte en soms problemen bij oude apparaten of kleine chips.

### Kaartje 3 — Waarom is "rooster" moeilijk, ook voor quantum?
**Uitleg.** Stel je een oneindig rooster van punten voor, zoals een gigantisch ruitjespapier, maar dan in honderden dimensies en scheef. Opgave: vind het punt van het rooster dat het dichtst bij een gegeven vreemd punt ligt. In 2 dimensies zie je het zo. In 500 dimensies vindt noch een gewone noch (voor zover bekend) een quantumcomputer het snel. Een kleine afwijking (ruis) in de sleutel maakt het raadsel nog moeilijker ("learning with errors").
**Beeld.** Een stad met keurige rechte straten is makkelijk: je ziet meteen welke kruising het dichtst bij je staat. Maak de stad nu scheef, met honderden richtingen in plaats van twee, en verschuif je eigen plek een klein beetje willekeurig. Dan is "welke kruising is het dichtstbij?" ineens een gigantische puzzel.
**Wat is de eerlijke status?** Er is geen bewijs dat het onkraakbaar is. Het is "tientallen jaren onderzocht zonder snelle aanval, ook niet met Shor of Grover". Dat is het maximum dat de wetenschap kan zeggen (voor RSA gold hetzelfde tot Shor kwam). Sommige eerdere kandidaten (bijv. SIKE) werden in 2022 alsnog met een gewone laptop gekraakt, toen ze al ver in de NIST-selectie zaten. Dat is waarom NIST meerdere typen wiskunde kiest.
**Nieuws (30 nov 2026).** Anthropic meldde dat interne versies van zijn AI-model Claude een nieuwe *quantum*aanval op bepaalde roosterproblemen vonden. Op papier is dat een stap, maar volgens Anthropic zelf en onafhankelijke beoordelaars is de aanval voor de echte ML-KEM- en ML-DSA-sleutels volkomen onpraktisch ("galactisch": een schatting noemt meer dan 2¹⁰⁰⁰ bewerkingen). De standaarden blijven dus staan, maar het vertrouwen op lange termijn is iets kleiner: precies waarom hybride en crypto-agility (kaartje 4 en 6) verstandig zijn. (Deze cursus is met Claude gemaakt; daarom noemen we ook de onafhankelijke beoordelingen.)
**Snap je het zo?** Betekent "quantumbestendig" dat het bewezen onkraakbaar is? → Nee: het betekent dat geen snelle (quantum)aanval bekend is.
**Kies.** Goed: Nee, er is alleen geen snelle aanval bekend | Fout: Ja, het is wiskundig bewezen onkraakbaar | Nee, het werkt alleen met quantumapparatuur | Ja, NIST heeft het voor altijd goedgekeurd
**Ga dieper.** Lattice-problemen (SVP, LWE) hebben een "worst-case naar average-case"-reductie: breken van de sleutels zou betekenen dat het moeilijkste geval in het rooster ook valt. Dat geeft vertrouwen, maar het is een bewijs *relatief aan* de moeilijkheid van het rooster, niet absoluut. De Anthropic-artikelen van 30 nov 2026 (hoofdartikel: "Galactic quasi-polynomial quantum algorithms for integral and module lattices") beschrijven een quantumalgoritme dat bepaalde module-roosterproblemen, waaronder varianten van Module-LWE, in quasi-polynomiale tijd oplost. Belangrijk voor de reikwijdte (volgens samenvattingen van o.a. Tenable, F5 en een reviewgroep): (1) alleen asymptotisch, niet praktisch voor de NIST-parameters; (2) geen verbetering van *klassieke* aanvallen; (3) geen effect op ongestructureerde roosters. Anthropic adviseert de parameters niet te wijzigen, maar zegt dat het vertrouwen in gestructureerde roosters op lange termijn daalt. Eerder in 2026 verzwakte een Claude-model al HAWK, een roosterhandtekening die geen NIST-standaard was en daarna werd teruggetrokken. Een officiële NIST-reactie vond ik op 5 dec 2026 nog niet.

### Kaartje 4 — Hybride: bretels én riem
**Uitleg.** De nieuwe algoritmen zijn jonger dan RSA/ECDH. Bij een hybride aanpak gebruik je **allebei tegelijk**: de oude (bijv. X25519) en de nieuwe (ML-KEM). De gedeelde sleutel is veilig zolang **één** van de twee standhoudt. Een quantumcomputer kraakt dan alleen het oude deel; een slimme wiskundige aanval op de nieuwe kraakt alleen het nieuwe deel.
**In de praktijk (stand 2025-2026).** Grote browsers (Chrome, Firefox, Edge, Safari) en grote CDN's/clouddiensten gebruiken al hybride X25519+ML-KEM voor veel verbindingen; berichtdiensten hebben ook stappen gezet (Signal, Apple iMessage "PQ3"). Het precieze aandeel varieert: kijk bij de aanbieder (bijv. Cloudflare Radar).
**Snap je het zo?** Waarom twee algoritmen tegelijk? → Zolang één standhoudt, blijft de sleutel veilig.
**Kies.** Goed: Zolang één standhoudt, blijft de sleutel veilig | Fout: Twee keer versleutelen is twee keer zo snel | Eén is voor telefoons, één voor computers | Eén algoritme alleen is wettelijk verboden
**Ga dieper.** Het combineert de twee geheimen met een sleutelafleidingsfunctie. Nadeel: iets meer data en rekentijd. Nadeel van wachten: harvest-now-decrypt-later. Handtekeningen zijn ingewikkelder (groter, trager; certificaatketens), daarom loopt PQC bij handtekeningen achter op sleuteluitwisseling.

### Kaartje 5 — Nu oogsten, later ontcijferen: wat nu al kan
**Uitleg.** HNDL (hoofdstuk 4) is een argument om **nu** de sleuteluitwisseling te vervangen (hybride), omdat afgeluisterde verbindingen van vandaag anders later leesbaar zijn. Handtekeningen hebben minder haast tegen oogsten (je kunt een eerdere handtekening niet "later" gebruiken om een verbinding van gisteren te kraken), maar wel een lange doorlooptijd, omdat alles wat vertrouwd wordt (certificaten, firmware) moet worden vervangen.
**Praktische stappen** voor een organisatie (algemeen):
1. Inventaris maken: waar gebruiken we publieke-sleutelcryptografie (CBOM)?
2. Prioriteren: wat moet jaren geheim blijven? wat zit in apparaten die we moeilijk kunnen updaten?
3. Leveranciers vragen naar hun PQC-plannen.
4. Hybride aanzetten waar het kan.
5. Zorg voor crypto-agility: kunnen we algoritmen wisselen zonder alles te herbouwen?
**Wat kan jij als gewone gebruiker?** Updates installeren, een recente browser en app gebruiken, en sterke wachtwoorden en wachtwoordbeheer (daar is quantum geen probleem). Voor de rest ligt de verantwoordelijkheid bij aanbieders en beheerders.
**Snap je het zo?** Waarom is overstappen op sleuteluitwisseling urgenter dan op handtekeningen voor HNDL? → Omdat afgeluisterd verkeer later gelezen kan worden; een handtekening biedt dat risico niet.
**Kies.** Goed: Opgeslagen verkeer kan later ontcijferd worden | Fout: Handtekeningen zijn al quantumveilig | Sleuteluitwisseling is makkelijker te vervangen | Handtekeningen gebruiken geen publieke sleutel

### Kaartje 6 — Crypto-agility: wisselen zonder sloop
**Uitleg.** Crypto-agility = je systeem zo bouwen dat je een algoritme kunt vervangen zonder de hele architectuur te slopen. Dat zijn instellingen, bibliotheken en protocollen die meerdere algoritmen kennen. Waarom nodig? Omdat ook de nieuwe algoritmen ooit kunnen worden aangevallen (SIKE-voorbeeld), of omdat NIST ze bijstelt.
**Beeld.** Een stekker-met-adapter in plaats van een draad die in de muur is gesoldeerd.
**Snap je het zo?** Wat levert crypto-agility op? → Je kunt algoritmen wisselen zonder het hele systeem te vervangen.
**Kies.** Goed: Algoritmen wisselen zonder het hele systeem te vervangen | Fout: Eén algoritme dat nooit meer vervangen hoeft | Een systeem dat zichzelf repareert na een hack | Snellere versleuteling op oude apparaten

### Kaartje 7 — Overheden en tijdlijnen (kort)
**Uitleg.** VS: volgens NIST IR 8547 (27 okt 2026) en het bijbehorende overheidsbeleid moeten de belangrijkste federale systemen uiterlijk eind 2030 (sleuteluitwisseling) en eind 2031 (handtekeningen) over zijn (deadlines via samenvattingen van vaksites). NSA's CNSA 2.0 (2022): nationale-veiligheidssystemen quantumbestendig uiterlijk 2035, nieuwe aankopen vanaf 2027 quantumbestendig. Op 2 dec 2026 riep de NSA op die overstap "onmiddellijk" te versnellen (hoofdstuk 4). Europa: de EU-aanbeveling (2024-2025) vraagt lidstaten een gezamenlijke roadmap, met als streefdata 2030 voor hoogrisico-gebruik en 2035 breed (controleer de actuele tekst). Google zet zijn eigen migratie op 2029 (blog, maart 2026).
**Snap je het zo?** Noem een jaartal waarbij Amerikaanse federale overstap grotendeels klaar moet zijn. → 2030 (sleuteluitwisseling). Handtekeningen volgen eind 2031; 2027 geldt alleen voor nieuwe aankopen bij de NSA, en 2024 is het jaar van de standaarden.
**Kies.** Goed: 2030 | Fout: 2024 | 2027 | 2045

## Oefenvragen

**M1** V: Wat is het verschil tussen post-quantum cryptografie (PQC) en quantumcryptografie (QKD)?
A: PQC is gewone software met nieuwe wiskunde die ook tegen quantumcomputers bestand moet zijn; QKD gebruikt quantumdeeltjes en speciale apparatuur.
Fout: Ze zijn hetzelfde | PQC werkt alleen op een quantumcomputer | QKD is de NIST-standaard.
💡 Welke van de twee kan op je telefoon draaien?
U: PQC draait op gewone chips. QKD heeft speciale glasvezel/satelliet nodig. Ze zijn dus niet hetzelfde; PQC werkt juist níet op een quantumcomputer maar op gewone; en de NIST-standaarden zijn PQC, geen QKD.

**M2** V: Welke standaard is bedoeld voor het afspreken van een geheime sleutel?
A: ML-KEM (FIPS 203).
Fout: ML-DSA (FIPS 204) | SLH-DSA (FIPS 205) | AES-256.
💡 DSA staat voor digital signature algorithm.
U: ML-DSA en SLH-DSA zijn handtekeningen; AES is een symmetrische versleuteling.

**M3** V: Waarom heeft NIST ook SLH-DSA gestandaardiseerd naast ML-DSA?
A: Het berust op andere wiskunde (hashes), als reserve als de rooster-wiskunde ooit valt.
Fout: Omdat het sneller en kleiner is | Omdat ML-DSA niet werkt | Omdat het door quantumcomputers gebruikt wordt.
💡 Waarom zou je een tweede, ander slot willen?
U: SLH-DSA is juist groter en trager, maar het is een andere familie en dus een verzekering.

**M4** V: Wat betekent "quantumbestendig" eerlijk gezegd?
A: Geen snelle aanval bekend, ook niet met quantumcomputers, na veel onderzoek (geen absoluut bewijs).
Fout: Bewezen onkraakbaar | Alleen veilig tegen Grover | Veilig zolang het geheim blijft.
💡 Wat kan de wetenschap bij dit soort problemen bewijzen?
U: Bewijs bestaat niet absoluut; vertrouwen komt uit jarenlang onderzoek. SIKE werd in 2022 alsnog gekraakt. "Alleen tegen Grover" is te weinig (het moet ook tegen Shor), en "zolang het geheim blijft" klopt niet: de algoritmen zijn juist openbaar, alleen de sleutel is geheim.

**M5** V: Wat is een hybride sleuteluitwisseling?
A: Oud (bijv. X25519) en nieuw (ML-KEM) samen: veilig zolang één van de twee standhoudt.
Fout: Een sleutel die half uit papier bestaat | Een sleutel die twee keer wordt verstuurd | Een algoritme dat alleen op oude computers werkt.
💡 Denk aan bretels én riem.
U: De sleutel hangt van beide af: een aanvaller moet beide breken. Het heeft niets met papier, twee keer versturen of oude computers te maken.

**M6** V: Waarom loopt PQC bij handtekeningen vaak achter op sleuteluitwisseling?
A: Handtekeningen en certificaatketens zijn groter en ingewikkelder, en veel afhankelijke systemen moeten mee; er is ook minder directe haast door HNDL.
Fout: Omdat handtekeningen niet kwetsbaar zijn voor quantum | Omdat NIST geen handtekeningen heeft gestandaardiseerd | Omdat handtekeningen geen sleutels gebruiken.
💡 Kaartje 4 en 5.
U: Handtekeningen zijn wél kwetsbaar (Shor) en NIST heeft ze gestandaardiseerd; ze zijn alleen lastiger in te voeren.

**M7** V: Wat is crypto-agility?
A: Systemen zo bouwen dat je algoritmen kunt wisselen zonder alles te herbouwen.
Fout: Snel typen van wachtwoorden | Een nieuwe quantumchip | Het verkorten van sleutels.
💡 Stekker met adapter.
U: Het is een ontwerpeigenschap: een systeem dat makkelijk van algoritme kan wisselen. Typen, chips en kortere sleutels (dat is juist onveiliger) hebben er niets mee te maken.

**M8** V: Welke eerste stap past bij een organisatie die aan PQC wil beginnen?
A: Inventariseren waar publieke-sleutelcryptografie wordt gebruikt en welke gegevens lang geheim moeten blijven.
Fout: Alle versleuteling uitzetten | Wachten tot een quantumcomputer bestaat | Alle wachtwoorden verdubbelen in lengte.
💡 Je kunt niet vervangen wat je niet kent.
U: Zonder inventaris weet je niet waar te beginnen. Uitzetten of wachten is geen plan.

**I1** (invul, getal) V: Een publieke sleutel van ML-KEM-768 is 1184 bytes, die van RSA-2048 is 256 bytes. Hoeveel keer zo groot is de ML-KEM-sleutel ongeveer? Rond af op een heel getal. A: 5 (1184 ÷ 256 ≈ 4,6 → 5).
💡 Deel de grote sleutel door de kleine. Rond daarna af.
U: 1184 ÷ 256 ≈ 4,6, dus ongeveer 5 keer zo groot. Daarom kost PQC wat meer dataverkeer; voor een gewone verbinding is dat geen probleem, voor kleine chips soms wel.

**I2** (invul, getal) V: NIST publiceerde de eerste PQC-standaarden in augustus van welk jaar? A: 2024.
💡 De wedstrijd begon in 2016 en duurde volgens kaartje 2 acht jaar.
U: 2024 (FIPS 203, 204, 205, 13 augustus).

**I3** (invul, woord) V: Welk algoritme (kandidaat voor sleuteluitwisseling) werd in 2022 ondanks zijn status in de NIST-wedstrijd met een gewone laptop gekraakt? A: SIKE.
💡 Kijk bij kaartje 3, bij "de eerlijke status": welk voorbeeld van een gevallen kandidaat staat daar?
U: SIKE (2022); daarom is spreiden over verschillende soorten wiskunde slim.

## Spel-ideeën
1. **Welk slot past?** Sleep standaard naar taak: ML-KEM → sleutel afspreken; ML-DSA → handtekening; SLH-DSA → reserve-handtekening; AES-256 → data versleutelen; hybride → oud en nieuw tegelijk (bretels én riem).
2. **De migratie-stapelaar.** Een bedrijfsplaatje met laagjes (web, apps, apparaten, firmware); de speler kiest een volgorde en ziet welke risico's (oogsten, vervalsen) overblijven.
3. **Wie is het eerst?** Een tijdlijn waarbij de speler data (2024, 2030, 2035…) bij gebeurtenissen zet (NIST, FIPS, OMB, CNSA 2.0).

## Eindcheck ("berg")
Kamp 1 (PQC vs QKD): M1. Kamp 2 (standaarden): M2, M3, I1, I2. Kamp 3 (vertrouwen): M4, I3. Kamp 4 (hybride en agility): M5, M7. Kamp 5 (aanpak): M6, M8. Naam: "De nieuwe sloten".

## Bronnen en dateringen (stand 5 dec 2026)
- NIST FIPS 203/204/205 (13 aug 2024); HQC gekozen maart 2025 (NIST-nieuws), FIPS 207-concept per okt 2026 nog niet verschenen (IETF draft-preussmattsson-tls-hqckem); FN-DSA (FIPS 206): geen definitieve versie gevonden per 5 dec 2026; NIST IR 8547 definitief 27 okt 2026 (csrc.nist.gov).
- SIKE gekraakt door Castryck & Decru (2022).
- Google-blog 25 maart 2026 (PQC-migratie 2029).
- NSA CNSA 2.0 (2022); NSA-advies 2 dec 2026 en verklaring NSA/CISA/ONCD (Nextgov, Quantum Computing Report).
- Anthropic, 30 nov 2026: vier theoretische artikelen over roosters; beoordelingen o.a. Tenable, F5, Computing.co.uk (dec 2026). Kop als "AI kraakt PQC" overdrijft volgens die beoordelingen.
- EU-roadmap: controleer de actuele tekst.
- Onzekerheid: aandelen browser/CDN-verkeer met hybride PQC veranderen snel; kijk bij de aanbieder.

> LACUNE (review 5 dec 2026): FIPS 206 (FN-DSA) definitief? Niet gevonden; vlak voor het bouwen nog eens bij csrc.nist.gov kijken. De rooster-aanval en het NSA-advies zijn nagezocht en verwerkt; een officiële NIST-reactie ontbrak nog.
