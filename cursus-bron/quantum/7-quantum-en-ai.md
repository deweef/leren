# BOUW: paginanaam = quantum-h7.html | titel = "Quantum × AI"
# Hoe AI helpt bij het bouwen van quantumcomputers (foutcorrectie, besturing, algoritmes), of quantum AI kan helpen, en wat daar overdreven in wordt beweerd.

Stand: december 2026. Veel van dit gebied is onderzoek in beweging; claims zijn gemarkeerd.

## Leerdoelen
Na dit hoofdstuk kun je…
1. drie manieren noemen waarop AI helpt bij quantumcomputers (decoders voor foutcorrectie, kalibratie/besturing, algoritme- en circuitontwerp);
2. uitleggen wat een decoder is en waarom snelheid daar zo belangrijk is;
3. uitleggen waarom "quantum maakt AI sneller" voorlopig vooral een belofte is (datainvoer, geen bewezen voordeel voor typische AI);
4. het verschil uitleggen tussen "AI voor quantum" en "quantum voor AI";
5. de twee nieuwsfeiten van december 2026 in perspectief plaatsen (gerucht P = BQP, nieuws over AI en cryptografie).

## Leerpad (kaartjes)

### Kaartje 1 — Twee richtingen
**Uitleg.** Twee verschillende vragen:
- **AI voor quantum:** gebruiken we AI om quantumcomputers te bouwen en te besturen? Hier is echte voortgang.
- **Quantum voor AI:** kan een quantumcomputer AI sneller of beter maken? Hier is de bewijslast nog vooral belofte.
Een derde richting raakt de beveiliging: **AI om crypto te analyseren** (kaartje 6).
**Snap je het zo?** Welke richting heeft nu het meeste echte bewijs? → AI voor quantum. Daar is echte voortgang (zoals decoders en kalibreren); dat quantum AI beter maakt, is nog vooral belofte.
**Kies.** Goed: AI voor quantum | Fout: Quantum voor AI | Allebei evenveel | Geen van beide

### Kaartje 2 — De decoder: een detective die fouten opspoort
**Uitleg.** Foutcorrectie (hoofdstuk 1) werkt zo: de machine meet voortdurend kleine "controles" ("syndromen") die zeggen óf er iets mis is en waar ongeveer. Een **decoder** is het programma dat uit die controles uitrekent welke fout waarschijnlijk is opgetreden, en wat hij moet herstellen. Dat moet **razendsnel** (in microseconden, anders stapelen fouten zich op) en **precies**, ook als de ruis niet netjes is.
**Beeld.** Een detective die uit een patroon van lichtjes de dader moet raden, honderdduizend keer per seconde.
**Waar komt AI in beeld?** Een neuraal netwerk kan leren fouten te herkennen uit echte (rommelige) ruis, beter dan een vaste regel. Voorbeeld: **AlphaQubit** (Google DeepMind, Nature, nov 2024) deed het beter dan de standaarddecoder op echte Google-chipdata; **AlphaQubit 2** (preprint arXiv 2512.07737, dec 2025, herzien maart 2026) meldt bijna-optimale nauwkeurigheid op grotere codes, en een snelle versie die minder dan een microseconde per ronde nodig heeft op gewone AI-chips (nog niet getoond in een draaiende grote machine). In 2026 verschenen veel meer onderzoeken naar snelle neurale decoders (ook op FPGA's, speciale chips). Let op: sommige nieuws- en blogkoppen noemen dit "het foutcorrectieprobleem opgelost"; dat is overdreven (promotioneel). Snelheid en schaal zijn nog open uitdagingen.
**Snap je het zo?** Wat doet een decoder? → Hij bepaalt uit de controlemetingen welke fout er waarschijnlijk is, zodat die hersteld kan worden.
**Kies.** Goed: Uit controlemetingen afleiden welke fout er waarschijnlijk is | Fout: De qubits uitlezen en het eindantwoord geven | Versleutelde berichten ontcijferen | De koelkast op de goede temperatuur houden
**Ga dieper.** De klassieke standaard is minimum-weight perfect matching (MWPM) of snellere varianten (bijv. union-find). Neurale decoders winnen nauwkeurigheid bij gecorreleerde ruis, maar zijn rekenduur-intensief; real-time uitvoering op GPU's/FPGA's is het onderzoeksgebied. Ook foutcorrectie-hardware en GPU's hangen aan elkaar: bedrijven bouwen verbindingen (bijv. NVIDIA "NVQLink") om quantumchips direct aan GPU-clusters te koppelen voor decoderen.

### Kaartje 3 — Kalibreren en besturen: AI als monteur
**Uitleg.** Een quantumchip met honderden qubits moet voortdurend worden afgesteld (pulsvormen, frequenties, ruisbronnen). Dat is een enorme zoektocht door instellingen. Machine learning en reinforcement learning (leren door proberen) helpen bij het automatisch afstellen en bij het ontwerpen van betere stuurpulsen.
**Beeld.** Een autotechnicus die duizend schroefjes moet afstellen, maar nu een slimme assistent heeft die het snel uitprobeert.
**Eerlijk.** Veel van dit werk is praktisch maar niet spectaculair; het is wel een reden waarom machines sneller betere kwaliteit halen.
**Snap je het zo?** Waarom kan AI nuttig zijn bij het afstellen van een quantumchip? → Er zijn heel veel instellingen en een slimme zoeker vindt de goede combinatie sneller.
**Kies.** Goed: Heel veel instellingen; AI vindt sneller de goede combinatie | Fout: AI kan de qubits kouder maken | AI vervangt de qubits door gewone software | AI zorgt dat er nooit meer fouten ontstaan

### Kaartje 4 — AI voor algoritmes en circuits
**Uitleg.** Een quantumprogramma bestaat uit poorten. Hoe minder en eenvoudigere poorten, hoe minder fouten en hoe minder qubits. AI kan helpen om circuits te **vereenvoudigen** (bijv. AlphaTensor-Quantum, 2024-2025: minder dure "T-poorten") en om slimme manieren te vinden om algoritmes uit te voeren. Daardoor dalen de benodigde middelen, zoals de dalende schattingen voor het kraken van RSA en elliptische curves (hoofdstuk 2 en 4). **Let op:** het is niet goed vast te stellen hoeveel van die dalingen aan AI is toe te schrijven; de grootste verbeteringen kwamen van menselijke onderzoekers met slimme ideeën, soms geholpen door computers.
**AI die nieuwe algoritmen vindt.** Op 30 november 2026 publiceerde Anthropic vier theoretische artikelen waarin interne versies van zijn model Claude een nieuw quantumalgoritme tegen bepaalde roosterproblemen vonden (de wiskunde onder de nieuwe standaarden ML-KEM en ML-DSA, hoofdstuk 5). Dat is een opvallend voorbeeld van AI die meedenkt over quantumalgoritmen, maar het algoritme is volgens Anthropic zelf en onafhankelijke beoordelaars onpraktisch voor echte sleutels. Het is nog vroeg: andere onderzoekers moeten het werk narekenen. (Deze cursus is gemaakt met Claude, een product van Anthropic; daarom noemen we ook onafhankelijke beoordelingen.)
**Snap je het zo?** Welke term voor circuits is "kosten"? → Het aantal poorten (vooral de dure T-poorten) en de benodigde qubits.
**Kies.** Goed: Het aantal (dure T-)poorten en benodigde qubits | Fout: Hoe lang de koelkast nodig heeft om af te koelen | Het aantal regels code van het programma | Hoe vaak de AI opnieuw moet trainen
**Ga dieper.** In fouttolerante machines zijn niet alle poorten even duur: "Clifford"-poorten zijn goedkoop, T/Toffoli-poorten vereisen "magic states" die veel ruimte kosten. Optimalisatie richt zich daarom op het aantal T-poorten. Google publiceerde op 15 oktober 2026 in Science een experiment met "magic state cultivation" op Willow: de fouten in zulke magic states werden ongeveer 40 keer kleiner (Google-blog; preprint dec 2025). De onderzoekers zeggen zelf dat het nog op kleine schaal is.

### Kaartje 5 — Quantum voor AI: wat is de belofte, wat is het probleem?
**Uitleg.** De droom: een quantumcomputer die modellen sneller traint. De bezwaren:
1. **Data erin krijgen is duur.** Een AI-model eet terabytes aan data. Die laden in een quantumcomputer (qRAM) is zelf een bottleneck die de winst vaak opeet.
2. **Geen bewezen voordeel voor typische AI.** Voor grote taalmodellen draait de wereld op GPU's; er is geen bewijs dat quantum daar op korte of middellange termijn een voordeel heeft. Sommige "quantum machine learning"-algoritmes bleken met slimme klassieke methoden te evenaren (dequantisering).
3. **Ruis en schaal.** Huidige quantumcomputers zijn te klein en te foutgevoelig voor grote datasets.
**Waar wel kansen zijn (onzeker):** quantumsystemen simuleren (moleculen, materialen) en daar **data van maken** waarmee AI-modellen leren; of kleine hybride modellen voor speciale problemen. Dat is onderzoek, geen bewezen product.
**Beeld.** Een Formule 1-motor in een tractor: indrukwekkend, maar de bottleneck zit ergens anders (de aanhanger met data).
**Snap je het zo?** Waarom is "quantum maakt AI sneller" nu nog een belofte? → Data laden is duur en er is nog geen bewijs van voordeel voor gangbare AI.
**Kies.** Goed: Data laden is duur en voordeel is niet bewezen | Fout: Quantumcomputers kunnen geen getallen optellen | Het werkt al, maar de bedrijven houden het geheim | AI-modellen zijn te klein voor quantum

### Kaartje 6 — AI en cryptografie: een nieuw gevaar, of nieuws vooral?
**Uitleg.** Los van quantum: AI-systemen worden steeds beter in wiskunde en code. Wat er eind 2026 gebeurde (bevestigd door meerdere vakmedia):
- 30 november: Anthropic meldt dat AI-modellen een theoretische (quantum)aanval op roosterwiskunde vonden; volgens Anthropic en onafhankelijke beoordelaars geen praktische dreiging voor ML-KEM en ML-DSA (kaartje 4, hoofdstuk 5).
- 2 december: de NSA roept op de overstap naar quantumbestendige crypto "onmiddellijk" te versnellen. NSA, CISA en ONCD zeggen er in een gezamenlijke verklaring bij dat de recente vondsten "geen onmiddellijke en wijdverbreide dreiging" zijn.
- Volgens Fortune steunden grote AI- en techbedrijven (o.a. OpenAI, Anthropic, Google) die oproep in een gezamenlijke verklaring.
Let op het verschil tussen de kop ("AI kraakt nieuwe versleuteling") en de inhoud ("theoretische stap, geen praktische aanval").
**Wat het leert, ongeacht de details.** Twee ontwikkelingen versterken elkaar als risico: (1) quantumcomputers (Shor), (2) AI die wiskunde en code onderzoekt. Verdediging blijft hetzelfde: inventaris, hybride, crypto-agility (hoofdstuk 5).
**Het P = BQP-gerucht (4 dec 2026).** Een bekende, omstreden online persoon beweerde zonder bewijs dat OpenAI "P = BQP" had bewezen. Onderzoekers van OpenAI, onder wie de onderzoeksdirecteur, ontkenden dat dezelfde dag; er is geen artikel of bewijs. Het liet de koersen wél bewegen (hoofdstuk 6). Les: **onbevestigd is onbevestigd**. Wat "P = BQP" zou betekenen: alles wat een quantumcomputer snel kan, zou een gewone computer óók snel kunnen. Dat zou vreemd genoeg slecht nieuws zijn voor RSA (factoriseren zou dan ook zonder quantumcomputer snel gaan), maar bijna alle experts denken dat het niet waar is.
**Snap je het zo?** Waarom beweegt een gerucht de koers, ook als het niet klopt? → Mensen handelen op verwachting; controleren komt later.
**Kies.** Goed: Mensen handelen op verwachting; controleren komt later | Fout: Een gerucht is meestal toch waar | Beurzen moeten op elk bericht reageren | Alleen computers handelen op geruchten
**Ga dieper.** BQP = de problemen die een quantumcomputer efficiënt kan oplossen; P = die een gewone computer efficiënt kan. Elk probleem in P zit ook in BQP. Dat BQP echt groter is dan P is niet streng bewezen, maar wordt sterk vermoed (factoriseren zit in BQP via Shor, en er is geen snel klassiek algoritme bekend). "P = BQP" zou betekenen dat quantum principieel geen extra efficiënte rekenkracht geeft: dan zou factoriseren ook klassiek snel kunnen, en vallen RSA en elliptische curves zelfs zonder quantumcomputer. De nieuwe roosterstandaarden zouden daardoor niet vanzelf vallen, omdat van roosterproblemen niet bekend is dat ze in BQP zitten. Zo'n bewijs zou een van de grootste resultaten uit de informatica zijn; een anonieme tip zonder artikel is daarvoor geen bewijs. Voor de basislaag is de theorie niet nodig: de les is controleren.

### Kaartje 7 — Hoe kijk je naar "quantum × AI"-hype?
**Uitleg.** Twee grote verhalen (quantum en AI) bij elkaar maken een aantrekkelijke kop. Stel vragen: (1) Is het AI-voor-quantum (echt, onderzoek) of quantum-voor-AI (belofte)? (2) Gaat het om een experiment of een product? (3) Wie schrijft het: onderzoekers, bedrijf, of een nieuwssite? (4) Wat is er gemeten, op welke schaal? (5) Hoe zou ik dit controleren?
**Snap je het zo?** Welk is het eerlijke antwoord op "gaat quantum AI-modellen binnenkort trainen?" → Niet aangetoond; eerst is de bottleneck data laden en schaal.
**Kies.** Goed: Niet aangetoond; data laden en schaal zijn het probleem | Fout: Ja, dat gebeurt al bij de grote AI-labs | Ja, zodra er 1000 qubits zijn | Nee, quantum en AI hebben niets met elkaar te maken

## Oefenvragen

**M1** V: Wat is een decoder in foutcorrectie?
A: Een programma dat uit de controlemetingen bepaalt welke fout waarschijnlijk is opgetreden.
Fout: Een apparaat dat qubits koelt | Een onderdeel dat qubits kopieert | Een stuk software dat berichten versleutelt.
💡 Wat meet de machine en wat moet er uit worden afgeleid?
U: Hij leest syndromen uit en kiest een herstel. Koelen, kopiëren (verboden) en versleutelen doen andere onderdelen.

**M2** V: Waarom moet een decoder zo snel zijn?
A: Fouten ontstaan voortdurend; wacht je te lang, dan stapelen ze zich op en gaat de berekening mis.
Fout: Omdat de gebruiker ongeduldig is | Omdat snelle decoders goedkoper zijn | Omdat quantumcomputers anders uitvallen door warmte.
💡 Wat gebeurt er in de tijd tussen twee controles?
U: Het gaat om de tijd waarin fouten kunnen groeien. Ongeduld van de gebruiker, kosten of warmte zijn niet de reden: de quantumtoestand wacht niet.

**M3** V: Wat deed AlphaQubit (2024) volgens publicaties?
A: Een neuraal netwerk als decoder dat nauwkeuriger bleek dan de standaarddecoder op echte chipdata.
Fout: Het kraakte RSA | Het bouwde een quantumchip | Het bewees P = BQP.
💡 Het gaat om foutcorrectie.
U: Het was een decoder. De andere opties zijn onwaar of horen bij geruchten.

**M4** V: Waarom is "AlphaQubit heeft foutcorrectie opgelost" een overdrijving?
A: Snelheid, schaal en bewezen betrouwbaarheid bij grote machines zijn nog open uitdagingen.
Fout: Omdat AI geen fouten kan herkennen | Omdat het al in 1990 was opgelost | Omdat het geen netwerk is.
💡 Is een goed resultaat op een kleine code hetzelfde als op een grote machine?
U: Een vooruitgang op kleine proefopstellingen is geen oplossing voor het grote probleem. AI kán fouten herkennen (dat is juist wat AlphaQubit doet), het was in 1990 zeker niet opgelost, en AlphaQubit ís een neuraal netwerk.

**M5** V: Welke is "AI voor quantum"?
A: Een neuraal netwerk dat helpt een quantumchip af te stellen.
Fout: Een quantumcomputer die ChatGPT traint | Een quantumcomputer die AI-modellen vervangt | Quantumdeeltjes die een chatbot laten praten.
💡 Wie helpt wie?
U: Bij "AI voor quantum" helpt AI de quantumbouwer. Bij "quantum voor AI" is het omgekeerd.

**M6** V: Waarom is "quantum maakt AI sneller" nu vooral een belofte?
A: Data in een quantumcomputer krijgen is duur, en er is geen bewezen voordeel voor typische AI.
Fout: Omdat quantumcomputers te groot zijn voor kantoren | Omdat AI geen berekeningen doet | Omdat het is verboden.
💡 Wat heeft een AI-model nodig, in grote hoeveelheden?
U: Data en rekenkracht; de datakant is het probleem. De grootte van de machine is niet de kern, AI doet wel degelijk berekeningen, en het is niet verboden.

**M7** V: Een bericht zegt: "Een AI-lab heeft de grootste quantum-theorievraag bewezen" en het lab ontkent het. Wat is dat?
A: Een onbevestigd gerucht.
Fout: Een bewezen feit | Een peer-reviewed artikel | Een officieel persbericht van het lab.
💡 Wat zegt de bron zelf?
U: Wat de bron zelf ontkent, is geen feit. Er is geen artikel (dus niet peer-reviewed) en geen persbericht van het lab: alleen een bewering van een ander, die het lab tegensprak.

**M8** V: Wat is de beste reactie op "AI en quantum samen kraken alle versleuteling"?
A: Nagaan wat er is gemeten, door wie, en dat verdediging (PQC, hybride, crypto-agility) en voorzichtigheid blijven gelden.
Fout: Alles meteen uitzetten | Niets doen | Het geloven omdat het twee grote woorden bevat.
💡 Kaartje 7.
U: Controleer eerst wat er daadwerkelijk is aangetoond. Uitzetten of negeren helpt niet.

**I1** (invul, woord) V: Het programma dat uit controlemetingen de fout bepaalt, heet een ___. A: decoder.
💡 Denk aan de detective van kaartje 2: hij "ontcijfert" de lampjes. Welk Engels woord gebruikten we daarvoor?
U: Decoder. Hij leest de controlemetingen (syndromen) en bepaalt welke fout er waarschijnlijk is.

**I2** (invul, woord) V: Welke afkorting staat voor de problemen die een quantumcomputer efficiënt kan oplossen? A: BQP.
💡 Kijk naar het P = BQP-gerucht in kaartje 6. Welke van de twee afkortingen hoort bij de quantumcomputer (er zit een Q in)?
U: BQP (bounded-error quantum polynomial time). P hoort bij de gewone computer.

**I3** (invul, getal) V: Een decoder heeft 1 microseconde per cyclus nodig. Hoeveel cycli past er in 1 seconde? A: 1 000 000.
💡 Er gaan een miljoen microseconden in een seconde.
U: 1 s = 1 000 000 µs.

## Spel-ideeën
1. **AI voor quantum of quantum voor AI?** Koppen sorteren in twee richtingen, plus "Onbewezen".
2. **Decoder-detective.** Een rooster met controlelampjes waar de speler de waarschijnlijkste fout moet aanwijzen (simpel, 3×3), dan een versie met twee fouten tegelijk; uitleg waarom snel en precies samen lastig is.
3. **Gerucht of feit?** Nepkoppen met bronetiket ("anoniem account", "lab zelf", "tijdschrift"); de speler kiest hoe betrouwbaar het is.

## Eindcheck ("berg")
Kamp 1 (twee richtingen): M5, M6. Kamp 2 (decoder): M1, M2, M3, M4, I1, I3. Kamp 3 (nieuws): M7, M8, I2. Naam: "Het slimme laboratorium".

## Bronnen en dateringen (stand 5 dec 2026)
- AlphaQubit: Google DeepMind & Google Quantum AI, Nature (nov 2024); AlphaQubit 2: arXiv 2512.07737 ("A scalable and real-time neural decoder for topological quantum codes", dec 2025, v2 maart 2026); neurale decoders: meerdere arXiv-papers 2026 (ook real-time FPGA). Promotionele "opgelost"-berichten: onbetrouwbaar.
- AlphaTensor-Quantum (DeepMind, 2024/2025) voor T-poortoptimalisatie.
- Google magic state cultivation op Willow: Science, 15 okt 2026; Google-blog "Bringing the magic"; preprint arXiv 2512.13908.
- Anthropic, 30 nov 2026 (roosterartikelen); NSA-advies 2 dec 2026 en verklaring NSA/CISA/ONCD (Nextgov, Quantum Computing Report); Fortune 3 dec 2026 (gezamenlijke verklaring techbedrijven).
- P=BQP-gerucht 4 dec 2026 en ontkenning door OpenAI-onderzoekers: The Decoder, CoinCentral, Yahoo Finance.
- Onzekerheid: quantum-voor-AI is onderzoek; claims van voordeel moeten door anderen nagerekend worden.

> LACUNE (review 5 dec 2026): magic state cultivation is bevestigd (Science, okt 2026) en verwerkt. Door AI gevonden quantumalgoritme: Anthropic-artikelen (nov 2026) verwerkt; onafhankelijke peer review daarvan loopt nog, dus later nagaan of het resultaat standhoudt.
