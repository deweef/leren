# BOUW: paginanaam = quantum-h4.html | titel = "Quantum: wat staat er open? Crypto en banken"
# Welke versleuteling door quantum bedreigd wordt (en welke niet), hoeveel er "openligt", en waarom repareren zo traag gaat.

Stand: december 2026. Geen beleggingsadvies. Schattingen zijn gemarkeerd.

## Leerdoelen
Na dit hoofdstuk kun je…
1. het verschil uitleggen tussen versleuteling met één sleutel (symmetrisch) en met een sleutelpaar (publieke sleutel), en welke door Shor bedreigd wordt;
2. uitleggen waar publieke-sleutelcryptografie in het dagelijks leven zit (https, bankapp, handtekeningen, updates, crypto-wallets);
3. het verschil uitleggen tussen "geheimen kraken" (versleuteling) en "handtekeningen vervalsen", en waarom beide ertoe doen;
4. uitleggen waarom repareren jaren duurt (inventaris, apparaten, standaarden, afhankelijkheden);
5. met een eerlijk plaatje uitleggen welk deel van een systeem wel en niet "openligt".

## Leerpad (kaartjes)

### Kaartje 1 — Twee soorten slot
**Uitleg.** Er zijn twee soorten versleuteling:
- **Symmetrisch** (AES): dezelfde sleutel sluit en opent. Snel, voor de eigenlijke gegevens (je video, je bestanden, de data in een verbinding). Door Grover maar kwadratisch bedreigd: sleutel van 256 bits blijft goed.
- **Publieke sleutel** (RSA, elliptische curves): een openbare sleutel om dicht te doen, een geheime om open te maken. Handig om met onbekenden iets af te spreken, en voor **handtekeningen** (bewijs dat iets van jou komt). Dit is wat Shor kraakt.
**Beeld.** Symmetrisch = een huissleutel die je moet doorgeven. Publiek = een brievenbus: iedereen mag er post in doen, alleen de eigenaar kan hem openen.
**Snap je het zo?** Welke soort wordt door Shor gekraakt? → Publieke sleutel (RSA, elliptische curves). Symmetrische sloten zoals AES worden alleen door Grover wat zwakker, en dat los je op met een langere sleutel.
**Kies.** Goed: Publieke sleutel (RSA, elliptische curves) | Fout: Symmetrisch (AES) | Allebei evenveel | Geen van beide, alleen wachtwoorden
**Ga dieper.** In de praktijk gebruikt een verbinding (TLS) publieke-sleutelcrypto alleen om samen een geheime sleutel af te spreken (sleuteluitwisseling, ECDH) en om de website te bewijzen (certificaat met handtekening). Daarna doet AES het zware werk. Daarom ligt het "kwetsbare deel" vooral bij het afspreken van de sleutel en bij de handtekeningen.

### Kaartje 2 — Waar zit het allemaal in?
**Uitleg.** Je ziet het nooit, maar publieke-sleutelcryptografie zit onder:
- het slotje in je browser (https): sleuteluitwisseling en certificaten;
- bankieren: de verbinding van de bankapp, betaalpassen (chip-authenticatie), betaalverkeer tussen banken;
- softwareupdates (de handtekening dat een update echt van de maker komt);
- digitale handtekeningen (contracten, overheid, identiteit);
- VPN's en e-mailbeveiliging;
- crypto: de handtekening waarmee je een transactie goedkeurt (de privésleutel van je wallet).
**Snap je het zo?** Noem drie plekken waar je publieke-sleutelcrypto tegenkomt. → Bijv. https, updates, bankapp, wallet. Het zit bijna overal waar iets veilig verbindt of ondertekend wordt, niet alleen bij crypto.
**Kies.** Goed: Https, software-updates en je bankapp | Fout: Alleen in bitcoin en andere cryptomunten | Alleen in computers van leger en overheid | Alleen in wachtwoorden die je zelf typt

### Kaartje 3 — Twee soorten gevaar: meelezen en vervalsen
**Uitleg.**
1. **Meelezen (vertrouwelijkheid).** Iemand tapt versleuteld verkeer af en kan het later lezen (zie kaartje 4). Dat raakt de sleuteluitwisseling.
2. **Vervalsen (echtheid).** Iemand maakt een handtekening na en doet alsof hij jou is: een nep-update, een nep-bank, een transactie "van jou". Dat raakt de digitale handtekeningen. Dit is pas een probleem **op het moment dat de machine bestaat** (je kunt een handtekening niet "met terugwerkende kracht" vervalsen op iets dat al is gecontroleerd), maar wel voor alles wat dan nog vertrouwd wordt.
**Snap je het zo?** Welk gevaar kan al nú "voorbereid" worden en welk pas als de machine er is? → Meelezen kun je nu al voorbereiden door gegevens op te slaan; vervalsen werkt pas als de machine bestaat.
**Kies.** Goed: Meelezen nu (gegevens opslaan), vervalsen pas later | Fout: Vervalsen nu, meelezen pas later | Allebei kan nu al | Allebei pas als de machine er is

### Kaartje 4 — "Nu oogsten, later ontcijferen"
**Uitleg.** Iemand die verkeer afluistert en bewaart (opslagruimte is goedkoop) hoeft het nu niet te kunnen lezen. Hij wacht tot een quantumcomputer bestaat en ontcijfert dan het archief. Dit heet *harvest now, decrypt later* (HNDL). Belangrijk dus voor gegevens die nog **jaren geheim moeten blijven**: medische dossiers, staatsgeheimen, bedrijfsgeheimen, identiteiten. Voor een pizzabestelling niet.
**Beeld.** Iemand fotografeert een kluisdeur, en wacht tot er een sleutel te maken is.
**Rekensom (Mosca):** als *hoe lang het geheim moet blijven* + *hoe lang het duurt om over te stappen* groter is dan *hoe lang het duurt tot de quantumcomputer er is*, dan ben je te laat. De derde term is onbekend, dus begin met overstappen.
**Snap je het zo?** Is HNDL gevaarlijker voor een foto van gisteren of voor medische gegevens die 30 jaar geheim moeten blijven? → Voor de medische gegevens. Die moeten nog geheim zijn als er over jaren een quantumcomputer is; een foto van gisteren maakt dan niemand meer uit.
**Kies.** Goed: Voor de medische gegevens | Fout: Voor de foto van gisteren | Voor allebei precies even gevaarlijk | Voor geen van beide, oude data is veilig
**Ga dieper.** Mosca's ongelijkheid: X + Y > Z → risico. X = bewaartijd, Y = migratietijd, Z = tijd tot CRQC. Als X = 15 jaar en Y = 7 jaar, dan is elke Z onder 22 jaar een probleem. Veel grote organisaties hebben geen inventaris van waar ze publieke-sleutelcrypto gebruiken: dat is stap 1 ("crypto-inventaris" / CBOM).

### Kaartje 5 — Banken: waarom is dit niet zo makkelijk als een update?
**Uitleg.** Een bank heeft:
- duizenden systemen, vele tientallen jaren oud, onderling gekoppeld;
- hardware-beveiligingsmodules (HSM's), betaalpassen en pinautomaten met chips en firmware die in het veld blijven, vaak jaren, en moeilijk te updaten zijn;
- afspraken met andere banken, betaalnetwerken en toezichthouders: iedereen moet tegelijk dezelfde nieuwe standaard spreken;
- strenge regels: een fout in het nieuwe systeem kan betalingen stilleggen. Overstappen is zelf een risico.
**Beeld.** Het wisselen van de kabels in een stad terwijl het verkeer doorrijdt: je kunt niet de straten afsluiten.
**Wat meestal sneller kan:** verbindingen (https, VPN) bij grote aanbieders; browsers en veel clouddiensten zijn al deels overgestapt (hybride sleuteluitwisseling, zie hoofdstuk 5). **Wat langzaam is:** betaalpassen, embedded apparaten, hardware-vertrouwensankers (firmware-handtekeningen), oude software, afspraken in de keten.
**Snap je het zo?** Waarom is "gewoon een update" bij een bank niet genoeg? → Veel apparaten en partijen moeten tegelijk mee, en een fout kan betalingen stilleggen.
**Kies.** Goed: Veel partijen moeten tegelijk mee; een fout legt betalen stil | Fout: Banken mogen hun software niet zelf aanpassen | De nieuwe quantumveilige sloten bestaan nog niet | Alle klanten moeten eerst een nieuwe pas halen

### Kaartje 6 — Hoeveel ligt er "open"? Een eerlijk plaatje
**Uitleg.** Niet alles ligt open. Dit is de globale indeling (vuistregel, geen meting):
- **Wel kwetsbaar voor Shor:** RSA, ECDH/ECDSA (elliptische curves), Diffie-Hellman → sleuteluitwisseling, certificaten, handtekeningen.
- **Praktisch veilig tegen quantum (met lange sleutel):** AES-256, SHA-256/SHA-3 (hashes), wachtwoordhashing (met sterke wachtwoorden).
- **Hier moet nog iets mee:** de hele keten (certificaten, firmware, opslag van oude gegevens).
**De "kwetsbare hoeveelheid".** Het overgrote deel van het internetverkeer gebruikt nog klassieke sleuteluitwisseling, alleen een groeiend deel (grote browsers en CDN's) gebruikt al hybride post-quantum (bijv. X25519 + ML-KEM). Het exacte percentage verandert snel: kijk bij de aanbieders. Handtekeningen en certificaten lopen achter op sleuteluitwisseling.
**Snap je het zo?** Is "alles ligt open" waar? → Nee: AES en hashes zijn met lange sleutels goed; het gaat om de publieke-sleutelonderdelen.
**Kies.** Goed: Nee, het gaat om de publieke-sleutelonderdelen | Fout: Ja, alle versleuteling valt tegelijk | Nee, alleen AES is in gevaar | Ja, behalve bij banken
**Ga dieper (actueel, december 2026).** Op 2 december 2026 riep de NSA de beheerders en leveranciers van Amerikaanse nationale-veiligheidssystemen op de overstap naar quantumbestendige crypto "onmiddellijk" te versnellen (advies "Immediate Actions to Push Toward Post-Quantum"). Aanleiding volgens vakmedia (Nextgov, Quantum Computing Report): recente onderzoeksresultaten van AI-bedrijven. Twee dagen eerder (30 november) had Anthropic vier theoretische artikelen gepubliceerd waarin interne Claude-modellen een quantumaanval vonden op bepaalde rooster-problemen, de wiskundige familie onder ML-KEM en ML-DSA (hoofdstuk 5). In een gezamenlijke verklaring zeiden NSA, CISA en het Witte Huis-bureau ONCD dat deze vondsten "geen onmiddellijke en wijdverbreide dreiging" vormen. Wat je eruit leert: (1) de oude publieke-sleutelcrypto (RSA, curves) blijft het grote probleem, dus overstappen blijft nodig; (2) ook de nieuwe standaarden zijn jong, dus ontwerp systemen zo dat je ze kunt vervangen (crypto-agility, hoofdstuk 5). Let op het belang: deze cursus is gemaakt met Claude, een product van Anthropic; lees daarom ook onafhankelijke beoordelingen (zie hoofdstuk 5).

### Kaartje 7 — Crypto-munten: waarom zijn ze een speciaal geval?
**Uitleg.** Bij een munt zoals Bitcoin is de privésleutel jouw bezit. Wie hem uit je publieke sleutel kan afleiden, kan je munten uitgeven. Bitcoin gebruikt elliptische curves (ECDSA, en Schnorr bij "Taproot"), dus Shor kan dat in principe.
**Wanneer ligt de publieke sleutel open?**
- Bij **nieuwe adressen** wordt de publieke sleutel pas bekend op het moment dat je uitgeeft. Dan heeft een aanvaller maar een kort venster (een blok van ~10 minuten) om hem af te leiden. Dat is lastig, maar niet onmogelijk voor een snelle machine.
- Bij **oudere adresvormen** en bij **hergebruikte adressen** (en bij Taproot-adressen) staat de publieke sleutel al openbaar op de keten. Die munten zijn bij een voldoende grote quantumcomputer in principe aanvallen "op het gemak".
**Schatting.** Schattingen van het aantal bitcoin met zichtbare publieke sleutels lopen uiteen: ruwweg 5 tot 7 miljoen BTC, dat is grofweg een kwart tot een derde van de maximaal 21 miljoen die er ooit komen. Het hangt af van definitie en bron (berichten in 2026 noemen 5,6 tot ~7 miljoen; CoinDesk, Decrypt). Houd dat als schatting.
**Snap je het zo?** Wanneer ligt een publieke sleutel van een bitcoin-adres open? → Als het adres al eens is gebruikt om uit te geven (of van een oud type is).
**Kies.** Goed: Als het adres al eens uitgaf (of van een oud type is) | Fout: Zodra er bitcoin op een nieuw adres binnenkomt | Nooit, de publieke sleutel blijft altijd geheim | Alleen als de eigenaar zijn wachtwoord deelt
**Ga dieper.** Dit is waarom voorstellen als **BIP-360** (nieuw type adres zonder de kwetsbare route via de publieke sleutel; in februari 2026 opgenomen in de officiële lijst met voorstellen, maar dat is geen goedkeuring en het is niet geactiveerd) en **BIP-361** (concept van april 2026: stapsgewijze overgang, met na ongeveer vijf jaar een "bevriezing" van niet-verplaatste munten) bestaan. Stand 5 dec 2026: geen van beide is in gebruik op het netwerk. Ethereum en andere ketens hebben eigen plannen. In hoofdstuk 6 komt de morele discussie.

## Oefenvragen

**M1** V: Welke soort versleuteling wordt door het algoritme van Shor bedreigd?
A: Publieke-sleutelcryptografie (RSA en elliptische curves).
Fout: AES met een 256-bit sleutel | Hashfuncties zoals SHA-256 | Alle versleuteling, zonder uitzondering.
💡 Welke soort "slot" berust op factoriseren of een curve?
U: AES-256 en hashes zijn tegen Grover goed genoeg met lange sleutels (Grover halveert alleen de veiligheidsbits). "Alles, zonder uitzondering" is dus te sterk.

**M2** V: Wat is "nu oogsten, later ontcijferen"?
A: Versleuteld verkeer nu opslaan om het later te lezen zodra er een quantumcomputer is.
Fout: Een aanval die al werkt op alle verbindingen | Het stelen van sleutels met een virus | Een oogstmethode voor datacenters.
💡 Wie hoeft nu nog niet te kunnen lezen?
U: Het is wachten op de machine. Het raakt gegevens die lang geheim moeten blijven.

**M3** V: Voor welke gegevens is "nu oogsten, later ontcijferen" het gevaarlijkst?
A: Gegevens die nog tientallen jaren geheim moeten blijven (bijv. medische dossiers).
Fout: Een pizzabestelling | Het weerbericht van gisteren | Een openbaar nieuwsartikel.
💡 Hoe lang is het geheim waardevol?
U: Hoe langer het geheim moet blijven, hoe eerder je moet beschermen.

**M4** V: Waarom kan een bank niet "gewoon een update doen"?
A: Veel oude systemen, apparaten met moeilijk te updaten chips, afspraken met andere partijen en het risico dat betalingen stilvallen.
Fout: Omdat banken geen computers gebruiken | Omdat quantum-veilige crypto niet bestaat | Omdat updates verboden zijn.
💡 Denk aan het wisselen van straatkabels terwijl het verkeer rijdt.
U: Quantumbestendige standaarden bestaan (hoofdstuk 5), banken draaien op computers en updates zijn niet verboden. De moeilijkheid zit in de keten.

**M5** V: Waarom is AES-256 "veilig genoeg" tegen quantum, en RSA niet?
A: Grover halveert de veiligheidsbits (verdubbel de sleutel), Shor breekt RSA zelf.
Fout: Omdat AES jonger is | Omdat AES geheim is | Omdat RSA nooit in gebruik is.
💡 Zie hoofdstuk 2: kwadratisch vs. exponentieel.
U: Het gaat om het soort probleem. Leeftijd maakt niet uit; AES is een openbaar algoritme (alleen de sleutel is geheim); en RSA wordt juist heel veel gebruikt.

**M6** V: Wanneer is een bitcoin-adres het meest kwetsbaar voor een toekomstige quantumcomputer?
A: Als de publieke sleutel al openbaar op de keten staat (bij hergebruik of oude adresvormen).
Fout: Als het adres nooit is gebruikt | Als je de privésleutel op papier hebt | Als het adres veel munten heeft maar nooit is uitgegeven en de sleutel nog verborgen is.
💡 Wat moet de aanvaller weten om te beginnen?
U: Hij heeft de publieke sleutel nodig; zolang die verborgen is, is er alleen een kort venster tijdens het uitgeven. Een nooit gebruikt adres (ook met veel munten) verbergt de sleutel nog. Een privésleutel op papier is een ander risico (diefstal of verlies), geen quantumrisico.

**M7** V: Wat is het Mosca-idee?
A: Als bewaartijd + migratietijd groter is dan de tijd tot de quantumcomputer, ben je te laat.
Fout: Dat quantumcomputers elk jaar twee keer zo groot worden | Dat je beter niets kunt doen | Dat je alleen hashes hoeft te vervangen.
💡 Tel twee tijden bij elkaar op en vergelijk.
U: Het is een rekenregel voor planning, geen voorspelling. Het zegt niets over hoe snel quantumcomputers groeien; "niets doen" is juist wat het afraadt; en het gaat om publieke-sleutelcrypto, niet om hashes.

**M8** V: Een kop meldt: "Quantum maakt alle versleuteling waardeloos." Wat klopt er niet?
A: Symmetrische versleuteling en hashes blijven met lange sleutels veilig; het gaat om publieke-sleutelonderdelen, en een machine die dat kan bestaat (eind 2026) niet.
Fout: Niets, dit klopt | Het klopt maar alleen voor banken | Het klopt voor AES maar niet voor RSA.
💡 Kaartje 6.
U: De kop overdrijft twee keer: de reikwijdte en het tijdstip.

**I1** (invul, getal) V: Mosca: gegevens moeten 12 jaar geheim blijven, overstappen duurt 6 jaar. Bij welke tijd tot de quantumcomputer (in jaren) is het precies "niet meer te vroeg"? A: 18.
💡 Tel op.
U: 12 + 6 = 18. Komt de machine eerder dan na 18 jaar, dan is er een probleem.

**I2** (invul, woord) V: Bij "harvest now, decrypt later" slaat de aanvaller nu versleuteld verkeer op en wil hij het later … (werkwoord, begint met "ont"). A: ontcijferen.
💡 Wat doe je met een slot als je de sleutel hebt?
U: Ontcijferen: het opgeslagen archief wordt pas gelezen als de machine er is.

## Spel-ideeën
1. **Kwetsbaar of veilig?** Technologieën sorteren (RSA, ECDH, AES-256, SHA-256, ECDSA, wachtwoordhash, TLS-certificaat, firmware-handtekening).
2. **Mosca-rekenaar.** Schuifregelaars voor bewaartijd en migratietijd; het spel toont tot welke datum van de quantumcomputer je veilig bent.
3. **De keten van de bank.** Een kettingplaatje met schakels (app, server, HSM, pinautomaat, betaalnetwerk); de speler kiest in welke volgorde je vervangt en waarom.

## Eindcheck ("berg")
Kamp 1 (twee slots): M1, M5, M8. Kamp 2 (oogsten): M2, M3, M7, I1, I2. Kamp 3 (keten en banken): M4. Kamp 4 (munten): M6. Naam: "De kluis".

## Bronnen en dateringen (stand 5 dec 2026)
- NIST: FIPS 203/204/205 (aug 2024); NIST IR 8547 definitief 27 okt 2026 (csrc.nist.gov/pubs/ir/8547/final): quantum-kwetsbare algoritmen verouderd na 2030, niet toegestaan na 2035. De NIST-pagina noemt ook Executive Order 14412 en OMB-memo M-26-15; de federale deadlines (eind 2030 sleutels, eind 2031 handtekeningen) komen uit samenvattingen door vaksites.
- NSA-advies "Immediate Actions to Push Toward Post-Quantum" (2 dec 2026) en gezamenlijke verklaring NSA/CISA/ONCD ("no immediate and widespread threat"); via Nextgov, Quantum Computing Report, The Hacker News (dec 2026). Originele NSA-tekst niet zelf ingezien.
- Anthropic, 30 nov 2026: vier theoretische artikelen over rooster-crypto; samengevat door o.a. Tenable en F5 ("geen praktische aanval op ML-KEM/ML-DSA").
- Bitcoin: BIP-360 opgenomen in de BIP-lijst (11 feb 2026, Bitcoin Magazine), niet geactiveerd; BIP-361 concept (april 2026, Cointelegraph/Decrypt); exacte aantallen kwetsbare BTC variëren per bron (ca. 5,6 tot 7 miljoen).
- Onzekerheid: het aandeel "open" verkeer en het aantal kwetsbare munten verandert snel en hangt af van definitie.

> LACUNE (review 5 dec 2026): NSA-advies en AI-bevindingen zijn via meerdere vakmedia bevestigd en verwerkt; een eigen reactie van NIST op de Anthropic-artikelen vond ik nog niet. Het actuele aandeel https-verkeer met hybride PQC (Cloudflare Radar) kon ik niet uitlezen (grafiek laadt dynamisch); bij het bouwen opzoeken of zo laten ("kijk bij de aanbieder").
