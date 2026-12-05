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
**Snap je het zo?** Welke van de twee draait op je gewone telefoon? → PQC.

### Kaartje 2 — De NIST-standaarden (2024)
**Uitleg.** Na een wedstrijd van 8 jaar (2016-2024) met honderden inzendingen, publiceerde het Amerikaanse NIST in augustus 2024 de eerste standaarden:
- **ML-KEM** (FIPS 203, uit "Kyber"): om een geheime sleutel af te spreken (vervangt RSA/ECDH-sleuteluitwisseling).
- **ML-DSA** (FIPS 204, uit "Dilithium"): digitale handtekeningen (vervangt RSA/ECDSA-handtekeningen).
- **SLH-DSA** (FIPS 205, uit "SPHINCS+"): een tweede handtekening, gebaseerd op hashes (andere wiskunde als reserve; groter en trager).
**Later:**
- **HQC**: in maart 2025 gekozen als reserve-sleuteluitwisseling met andere wiskunde (codes), standaard nog in ontwikkeling (stand eind 2026, volgens vakmedia).
- **FN-DSA** (FIPS 206, uit "Falcon"): handtekening met kleinere handtekeningen; verwacht rond eind 2026 / begin 2027 (niet bevestigd definitief, controleer bij NIST).
- NIST IR 8547 (definitief oktober 2026 volgens vakmedia): quantum-kwetsbare algoritmen uitfaseren na 2030, niet meer toegestaan na 2035.
**Beeld.** Nieuwe sloten met nieuwe sleutelvormen: alle winkels, fabrieken en huizen moeten ze op termijn krijgen.
**Snap je het zo?** Welke standaard is bedoeld om een sleutel af te spreken? → ML-KEM.
**Ga dieper.** De namen: ML = "module-lattice" (rooster), KEM = key-encapsulation mechanism, DSA = digital signature algorithm, SLH = "stateless hash-based". ML-KEM-768 is de meest gebruikte parameterset; publieke sleutels en cijferteksten zijn ruim 1 kB (RSA-2048: 256 bytes), ML-DSA-handtekeningen ruim 2 kB (ECDSA: 64 bytes). Groter betekent: meer bandbreedte en soms problemen bij oude apparaten of kleine chips.

### Kaartje 3 — Waarom is "rooster" moeilijk, ook voor quantum?
**Uitleg.** Stel je een oneindig rooster van punten voor, zoals een gigantisch ruitjespapier, maar dan in honderden dimensies en scheef. Opgave: vind het punt van het rooster dat het dichtst bij een gegeven vreemd punt ligt. In 2 dimensies zie je het zo. In 500 dimensies vindt noch een gewone noch (voor zover bekend) een quantumcomputer het snel. Een kleine afwijking (ruis) in de sleutel maakt het raadsel nog moeilijker ("learning with errors").
**Beeld.** Een stoplichtpatroon in een enorme, scheve stad waarin je blind de dichtstbijzijnde kruising moet raden.
**Wat is de eerlijke status?** Er is geen bewijs dat het onkraakbaar is. Het is "tientallen jaren onderzocht zonder snelle aanval, ook niet met Shor of Grover". Dat is het maximum dat de wetenschap kan zeggen (voor RSA gold hetzelfde tot Shor kwam). Sommige eerdere kandidaten (bijv. SIKE) werden in 2022 alsnog met een gewone laptop gekraakt, toen ze al ver in de NIST-selectie zaten. Dat is waarom NIST meerdere typen wiskunde kiest.
**Snap je het zo?** Betekent "quantumbestendig" dat het bewezen onkraakbaar is? → Nee: het betekent dat geen snelle (quantum)aanval bekend is.
**Ga dieper.** Lattice-problemen (SVP, LWE) hebben een "worst-case naar average-case"-reductie: breken van de sleutels zou betekenen dat het moeilijkste geval in het rooster ook valt. Dat geeft vertrouwen, maar het is een bewijs *relatief aan* de moeilijkheid van het rooster, niet absoluut. Een gemelde nieuwe aanval op de lattice-wiskunde van ML-KEM/ML-DSA (genoemd in NSA-berichtgeving in december 2026) was op het moment van schrijven niet door mij te verifiëren; houd rekening met onzekerheid en volg NIST.

### Kaartje 4 — Hybride: bretels én riem
**Uitleg.** De nieuwe algoritmen zijn jonger dan RSA/ECDH. Bij een hybride aanpak gebruik je **allebei tegelijk**: de oude (bijv. X25519) en de nieuwe (ML-KEM). De gedeelde sleutel is veilig zolang **één** van de twee standhoudt. Een quantumcomputer kraakt dan alleen het oude deel; een slimme wiskundige aanval op de nieuwe kraakt alleen het nieuwe deel.
**In de praktijk (stand 2025-2026).** Grote browsers (Chrome, Firefox, Edge, Safari) en grote CDN's/clouddiensten gebruiken al hybride X25519+ML-KEM voor veel verbindingen; berichtdiensten hebben ook stappen gezet (Signal, Apple iMessage "PQ3"). Het precieze aandeel varieert: kijk bij de aanbieder (bijv. Cloudflare Radar).
**Snap je het zo?** Waarom twee algoritmen tegelijk? → Zolang één standhoudt, blijft de sleutel veilig.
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

### Kaartje 6 — Crypto-agility: wisselen zonder sloop
**Uitleg.** Crypto-agility = je systeem zo bouwen dat je een algoritme kunt vervangen zonder de hele architectuur te slopen. Dat zijn instellingen, bibliotheken en protocollen die meerdere algoritmen kennen. Waarom nodig? Omdat ook de nieuwe algoritmen ooit kunnen worden aangevallen (SIKE-voorbeeld), of omdat NIST ze bijstelt.
**Beeld.** Een stekker-met-adapter in plaats van een draad die in de muur is gesoldeerd.
**Snap je het zo?** Wat levert crypto-agility op? → Je kunt algoritmen wisselen zonder het hele systeem te vervangen.

### Kaartje 7 — Overheden en tijdlijnen (kort)
**Uitleg.** VS: nieuwe regels van 2026 laten federale systemen uiterlijk eind 2030 grotendeels overstappen (sleuteluitwisseling) en 2031 (handtekeningen) voor hoge-impactsystemen (secundaire bronnen; controleer NIST/OMB). NSA's CNSA 2.0 (2022): nationale-veiligheidssystemen quantumbestendig uiterlijk 2035, nieuwe aankopen vanaf 1 januari 2027 (volgens NSA-planning; controleer). Europa: de EU-aanbeveling (2024-2025) vraagt lidstaten een gezamenlijke roadmap, met als streefdata 2030 voor hoogrisico-gebruik en 2035 breed (controleer de actuele tekst). Google zet zijn eigen migratie op 2029 (blog, maart 2026).
**Snap je het zo?** Noem een jaartal waarbij Amerikaanse federale overstap grotendeels klaar moet zijn. → 2030 (sleuteluitwisseling).

## Oefenvragen

**M1** V: Wat is het verschil tussen post-quantum cryptografie (PQC) en quantumcryptografie (QKD)?
A: PQC is gewone software met nieuwe wiskunde die ook tegen quantumcomputers bestand moet zijn; QKD gebruikt quantumdeeltjes en speciale apparatuur.
Fout: Ze zijn hetzelfde | PQC werkt alleen op een quantumcomputer | QKD is de NIST-standaard.
💡 Welke van de twee kan op je telefoon draaien?
U: PQC draait op gewone chips. QKD heeft speciale glasvezel/satelliet nodig.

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
U: Bewijs bestaat niet absoluut; vertrouwen komt uit jarenlang onderzoek. SIKE werd in 2022 alsnog gekraakt.

**M5** V: Wat is een hybride sleuteluitwisseling?
A: Oud (bijv. X25519) en nieuw (ML-KEM) samen: veilig zolang één van de twee standhoudt.
Fout: Een sleutel die half uit papier bestaat | Een sleutel die twee keer wordt verstuurd | Een algoritme dat alleen op oude computers werkt.
💡 Denk aan bretels én riem.
U: De sleutel hangt van beide af.

**M6** V: Waarom loopt PQC bij handtekeningen vaak achter op sleuteluitwisseling?
A: Handtekeningen en certificaatketens zijn groter en ingewikkelder, en veel afhankelijke systemen moeten mee; er is ook minder directe haast door HNDL.
Fout: Omdat handtekeningen niet kwetsbaar zijn voor quantum | Omdat NIST geen handtekeningen heeft gestandaardiseerd | Omdat handtekeningen geen sleutels gebruiken.
💡 Kaartje 4 en 5.
U: Handtekeningen zijn wél kwetsbaar (Shor) en NIST heeft ze gestandaardiseerd; ze zijn alleen lastiger in te voeren.

**M7** V: Wat is crypto-agility?
A: Systemen zo bouwen dat je algoritmen kunt wisselen zonder alles te herbouwen.
Fout: Snel typen van wachtwoorden | Een nieuwe quantumchip | Het verkorten van sleutels.
💡 Stekker met adapter.
U: Het is een ontwerpeigenschap.

**M8** V: Welke eerste stap past bij een organisatie die aan PQC wil beginnen?
A: Inventariseren waar publieke-sleutelcryptografie wordt gebruikt en welke gegevens lang geheim moeten blijven.
Fout: Alle versleuteling uitzetten | Wachten tot een quantumcomputer bestaat | Alle wachtwoorden verdubbelen in lengte.
💡 Je kunt niet vervangen wat je niet kent.
U: Zonder inventaris weet je niet waar te beginnen. Uitzetten of wachten is geen plan.

**I1** (invul, woord) V: Het hybride-idee komt neer op "bretels én ___" (wat draag je naast bretels?). A: riem.
💡 Een kledingstuk.
U: Riem.

**I2** (invul, getal) V: NIST publiceerde de eerste PQC-standaarden in augustus van welk jaar? A: 2024.
💡 Het jaar voor 2025.
U: 2024 (FIPS 203, 204, 205).

**I3** (invul, woord) V: Welk algoritme (kandidaat voor sleuteluitwisseling) werd in 2022 ondanks zijn status in de NIST-wedstrijd met een gewone laptop gekraakt? A: SIKE.
💡 Vier letters, begint met S.
U: SIKE (2022); daarom is diversificatie slim.

## Spel-ideeën
1. **Welk slot past?** Sleep standaard naar taak: ML-KEM → sleutel afspreken; ML-DSA → handtekening; SLH-DSA → reserve-handtekening; AES-256 → data versleutelen; hybride → bretels én riem.
2. **De migratie-stapelaar.** Een bedrijfsplaatje met laagjes (web, apps, apparaten, firmware); de speler kiest een volgorde en ziet welke risico's (oogsten, vervalsen) overblijven.
3. **Wie is het eerst?** Een tijdlijn waarbij de speler data (2024, 2030, 2035…) bij gebeurtenissen zet (NIST, FIPS, OMB, CNSA 2.0).

## Eindcheck ("berg")
Kamp 1 (PQC vs QKD): M1. Kamp 2 (standaarden): M2, M3, I2. Kamp 3 (vertrouwen): M4, I3. Kamp 4 (hybride en agility): M5, M7, I1. Kamp 5 (aanpak): M6, M8. Naam: "De nieuwe sloten".

## Bronnen en dateringen (stand 5 dec 2026)
- NIST FIPS 203/204/205 (13 aug 2024); HQC gekozen maart 2025; FN-DSA (FIPS 206): verwacht, niet bevestigd definitief; NIST IR 8547 (definitief okt 2026 volgens vakmedia).
- SIKE gekraakt door Castryck & Decru (2022).
- Google-blog 25 maart 2026 (PQC-migratie 2029).
- NSA CNSA 2.0 (2022); December 2026: NSA/ONCD/CISA-berichten (gemeld door vakmedia; originele tekst niet door mij gelezen). De bewering over "nieuwe onderzoeksresultaten tegen lattice-standaarden" is onbevestigd door mij.
- EU-roadmap: controleer de actuele tekst.
- Onzekerheid: aandelen browser/CDN-verkeer met hybride PQC veranderen snel; kijk bij de aanbieder.

> LACUNE: status FIPS 206 (FN-DSA) en HQC-standaard eind 2026 bij NIST nagaan; NSA-bericht dec 2026 in origineel lezen.
> LACUNE: controleren of de gemelde lattice-aanval (dec 2026) bestaat en wat de reikwijdte is.
