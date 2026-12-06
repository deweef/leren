# BOUW: paginanaam = ai-h2.html | titel = "AI: de spelers vergeleken"
# Eerlijke, evenwichtige vergelijking van Claude, ChatGPT, Gemini, Grok en Copilot: wie is eigenaar, waar zijn ze goed in, en hoe kies je.

*Stand: december 2026. Dit is het snelst verouderende hoofdstuk: modelnamen, prijzen en ranglijsten veranderen om de paar maanden. Leer de **vragen om te stellen**, niet de ranglijst uit je hoofd.*

> **Belangenverklaring (leest de lezer eerst):** deze cursus is geschreven met hulp van Claude, het product van Anthropic. Dat is een belang. Er is daarom bewust gekozen voor neutrale criteria, voor "dit kun je zelf testen" in plaats van "dit is de beste", en voor het benoemen van sterktes van de concurrenten. Lees dit hoofdstuk kritisch, en check claims op de sites van de aanbieders en bij onafhankelijke tests.

## Leerdoelen
Na dit hoofdstuk kun je:
1. de vijf spelers noemen met wie erachter zit (eigenaar) en wat voor soort product het is;
2. onderscheid maken tussen **het model** (de motor) en **de app** (de auto eromheen);
3. uitleggen waarom ranglijsten en "de beste AI" snel verouderen en deels marketing zijn;
4. een eigen kiezen-en-testen-aanpak toepassen (taak, privacy, kosten, integratie);
5. benoemen waarom de bron van een vergelijking (inclusief deze) een belang kan hebben.

## Leerpad

### Kaartje 1 — Motor en auto
Een **model** is de motor (bijvoorbeeld een Claude-, GPT-, Gemini- of Grok-model). Een **app of product** is de auto eromheen: chatvenster, zoekfunctie, bestanden uploaden, geheugen, koppelingen met je mail of documenten, prijs, privacy-instellingen. Twee auto's kunnen dezelfde motor hebben (Copilot gebruikt modellen van meerdere aanbieders) en toch heel anders rijden.
Dus: "welke AI is het beste?" is eigenlijk drie vragen: welk model, welke app, en welke **afspraken** (kosten, gegevens).

**Snap je het zo?** Wat is een voorbeeld van iets dat bij de "auto" hoort, niet bij de "motor"? (Bijvoorbeeld: bestanden uploaden, een zoekknop, een koppeling met je agenda.)
**Kies.** Goed: Bestanden uploaden of een zoekknop | Fout: Hoe goed het model tekst voorspelt | De training op heel veel tekst | Hoeveel tokens het model aankan

### Kaartje 2 — De vijf op een rij (stand eind 2026, grof)
| Speler | Eigenaar / maker | Soort product | Waar bekend om |
|---|---|---|---|
| **Claude** | Anthropic (zelfstandig bedrijf; grote investeerders o.a. Amazon en Google, sinds nov 2025 ook Microsoft en Nvidia) | Chat-app, zakelijke omgeving, code-assistent (Claude Code), API | Schrijven, lange documenten, programmeren en "agent"-werk; nadruk op veiligheid in het ontwerp |
| **ChatGPT** | OpenAI (grote partner/investeerder: Microsoft) | Chat-app, zakelijke varianten, API, ook beeld/spraak/video | Meest gebruikte chatbot voor consumenten; breed aanbod functies |
| **Gemini** | Google (Alphabet) | Chat-app, ingebouwd in Google-diensten, Android, API | Sterke integratie met Google-spullen (Docs, Gmail, Zoeken), lange context, beeld en video |
| **Grok** | xAI (Elon Musk), nauw verbonden met het platform X | Chat-app, ingebouwd in X | Directe toegang tot gesprekken op X; eigen toon; aanbieder was meerdere keren onderwerp van discussie over gedrag en inhoud (zie ook hoofdstuk 3) |
| **Copilot** | Microsoft | Assistent ingebouwd in Windows, Edge, Microsoft 365 (Word, Outlook, Teams), en GitHub Copilot voor code | Werkt "binnen" kantoorsoftware en gebruikt modellen van meerdere aanbieders (o.a. OpenAI en ook Anthropic-modellen); stand per product verschilt |

Marktaandeel (bezoek aan de websites, meting van Similarweb over oktober 2026, gepubliceerd 10 nov 2026): ChatGPT ongeveer 56%, Gemini ongeveer 24%, Claude ongeveer 11-12%, Grok ongeveer 2%. Een jaar eerder (eind 2025) had ChatGPT nog rond de 70% of meer en Claude een paar procent: de verhoudingen verschuiven dus snel. Let op: dit telt alleen **websitebezoek**, niet de apps, niet Copilot in Word of Windows en niet zakelijk gebruik via de API; andere meetbureaus komen op andere getallen (StatCounter mat in dezelfde periode tussen ruim 50% en 80% voor ChatGPT, afhankelijk van wat je telt). **Feit:** aandeel meten is lastig en hangt af van de meetmethode. **Mening:** wat "beter" is.

> **Ga dieper:** de aanbieders verschillen ook in **eigendomsstructuur en financiering**. Dat doet ertoe als je je afvraagt wie jouw gegevens verwerkt en onder welke regels (hoofdstuk 4) en of een bedrijf financieel gezond is (hoofdstuk 6). Anthropic en OpenAI zijn zelfstandige AI-bedrijven met grote investeerders; Google en Microsoft zijn techreuzen die AI als onderdeel van een bredere dienst aanbieden; xAI hoort bij de wereld rond X. Let op de verwevenheid: Microsoft investeert in zowel OpenAI als Anthropic en gebruikt modellen van allebei in Copilot; Amazon en Google investeren in Anthropic én hebben eigen modellen.
>
> **Ook nog:** naast deze vijf zijn er andere spelers die je in het nieuws tegenkomt: **Meta** (Llama-modellen en Meta AI in WhatsApp/Instagram), **Mistral** (Frans, een van de bekendste Europese aanbieders; relevant als je gegevens liefst in Europa houdt), **DeepSeek** en **Qwen** (Chinees; deels "open" modellen die je zelf kunt draaien, maar de app van de aanbieder valt onder Chinese regels) en **Perplexity** (zoekmachine met AI). "Open" modellen (*open weights*) kun je op je eigen computer of server draaien, zodat je gegevens niet naar de aanbieder gaan; dat vraagt wel technische kennis en eigen rekenkracht.

### Kaartje 3 — Sterktes: wat zeggen ze, en wat kun je zelf testen
- **Claude:** wordt veel genoemd voor schrijven in een natuurlijke toon, lange documenten, en vooral voor **programmeren en taken uitvoeren** (code-assistent, "agent"-werk). Zwakte volgens veel gebruikers: soms minder "extra's" (beeld- of videogeneratie) dan concurrenten; sneller bij gebruiksgrenzen voor betaalde plannen (limieten veranderen vaak).
- **ChatGPT:** breedste pakket aan functies voor gewone gebruikers (spraak, beeld, zoeken, geheugen, apps). Zwakte: meer keuzes en varianten kunnen verwarrend zijn; de producten veranderen snel.
- **Gemini:** sterk als je al in Google-diensten leeft (agenda, mail, documenten, YouTube); lange context en beeld/video. Zwakte: de integratie is een voordeel, maar ook een reden om goed op privacy-instellingen te letten.
- **Grok:** actuele gesprekken op X als bron; los ontwerp. Zwakte: gedrag en moderatie lagen meerdere keren onder een vergrootglas; betrouwbaarheid van die bron (sociale media) is wisselend.
- **Copilot:** handig als je werkt in Microsoft-software; het "kennen van je documenten" binnen je organisatie kan een groot voordeel zijn. Zwakte: ervaring hangt sterk af van hoe jouw organisatie het heeft ingericht en welke licentie je hebt.
Let op: bovenstaande zijn **algemene beelden**, geen metingen. Benchmarks en "leaderboards" meten één ding (bijv. wiskundeopgaven of programmeertests) en kunnen worden "gehaald" door modellen speciaal erop te trainen.

**Snap je het zo?** Waarom is "model X scoort 3% hoger op test Y" geen goede reden om je hele werkwijze te veranderen? (De test meet maar één taak; jouw taak kan anders zijn; het verschil kan binnen de meetfout vallen; volgende maand is het anders.)
**Kies.** Goed: Eén test zegt weinig over jouw eigen taak | Fout: Testscores zijn altijd verzonnen | Modellen veranderen nooit meer na een test | Alleen de duurste modellen worden getest

### Kaartje 4 — Hoe kies je? Vijf vragen
1. **Taak:** wat wil je ermee? (Schrijven, samenvatten, programmeren, zoeken, beeld.) Test dezelfde taak bij twee of drie aanbieders.
2. **Gegevens:** wat ga je invoeren, en wat doet de aanbieder daarmee (hoofdstuk 4)? Gevoelige gegevens horen niet in een privé-account.
3. **Integratie:** past het in de tools die je al gebruikt (Microsoft, Google, code-editor)?
4. **Kosten en limieten:** gratis, abonnement, of per gebruik; wat gebeurt er als de limiet bereikt is?
5. **Afhankelijkheid:** wat als de aanbieder prijzen verhoogt, het product wijzigt of stopt? Gebruik je liever twee in plaats van alles op één?

> **Ga dieper:** wil je het echt eerlijk vergelijken, maak dan een **eigen mini-test**: vijf echte taken (geen gevoelige gegevens), dezelfde opdracht aan elke assistent, beoordeel blind (verberg welke antwoord van wie komt) op juistheid, bruikbaarheid en toon. Doe dat ongeveer elk half jaar opnieuw.

### Kaartje 5 — Het belang achter dit vergelijk
Alle bronnen hebben een belang: de aanbieders (marketing), journalisten (kliks), bloggers (affiliate-links), en deze cursus (gemaakt met Claude). Een goede lezer vraagt: **wie profiteert als ik dit geloof?** en zoekt altijd minstens één bron buiten de aanbieder.

**Snap je het zo?** Noem één reden waarom je deze cursus niet blind zou moeten geloven bij de vergelijking. → Hij is geschreven met hulp van een van de vijf aanbieders.
**Kies.** Goed: Hij is geschreven met hulp van een van de aanbieders | Fout: Hij is betaald door alle vijf de aanbieders | Hij vergelijkt alleen de prijzen | Hij noemt geen enkele aanbieder bij naam

## Oefenvragen

**V1 (meerkeuze)** Wat is het verschil tussen een model en een app?
- A. Het model is de motor, de app het product eromheen met functies en afspraken ✅
- B. Ze zijn hetzelfde
- C. Een model is altijd gratis, een app niet
- D. Een app bestaat alleen op telefoons
💡 *Hint:* denk aan motor en auto.
*Uitleg:* A. B: één model kan in verschillende apps zitten. C en D hebben niets met het onderscheid te maken.

**V2 (meerkeuze)** Welk bedrijf zit achter Gemini?
- A. Google (Alphabet) ✅ B. Microsoft C. xAI D. Anthropic
💡 *Hint:* denk aan de zoekmachine en Android.
*Uitleg:* A. Microsoft maakt Copilot (met modellen van meerdere partners), xAI maakt Grok, Anthropic maakt Claude.

**V3 (meerkeuze)** Copilot in Microsoft 365 is vooral sterk omdat…
- A. het binnen kantoorsoftware werkt en (als beheerder het toestaat) je eigen bestanden kan gebruiken ✅
- B. het altijd het slimste model heeft
- C. het niets opslaat
- D. het onafhankelijk is van elk ander bedrijf
💡 *Hint:* wat is het aan Copilot dat een losse chatbot niet heeft?
*Uitleg:* A. B: modelkwaliteit wisselt per periode en per taak. C: wat er wordt bewaard hangt van de afspraken af (hoofdstuk 4). D: onjuist; het is van Microsoft.

**V4 (meerkeuze)** Waarom zijn ranglijsten ("leaderboards") met voorzichtigheid te lezen?
- A. Ze meten vaak één soort taak en veranderen snel ✅
- B. Ze zijn altijd gemanipuleerd
- C. Ze meten alleen snelheid
- D. Ze worden alleen door één bedrijf gemaakt
💡 *Hint:* meet een toets voor wiskunde ook hoe goed iets schrijft?
*Uitleg:* A. B en D te stellig; er zijn gedegen leaderboards, maar je moet weten wat ze meten. C klopt niet.

**V5 (meerkeuze)** De cursus is gemaakt met Claude. Wat is de eerlijkste manier om daarmee om te gaan?
- A. Het belang benoemen, neutrale criteria gebruiken en zelf laten testen ✅
- B. Er niets over zeggen, het is niet belangrijk
- C. Alleen Claude behandelen
- D. Concurrenten kleiner voorstellen
💡 *Hint:* wat zou jij willen weten als je een vergelijking leest?
*Uitleg:* A. B, C en D verbergen of verscherpen het belang.

**V6 (meerkeuze)** Je wilt kiezen tussen twee assistenten voor je werk. Wat is het beste startpunt?
- A. Dezelfde echte taken aan beide geven en blind beoordelen ✅
- B. De bekendste kiezen
- C. De goedkoopste kiezen
- D. Kiezen op de mooiste website
💡 *Hint:* hoe kom je met eigen ogen te weten wat voor jóu werkt?
*Uitleg:* A. B en C zijn handig bijkomend, maar zeggen niets over kwaliteit voor jouw taak. D is geen criterium.

**V7 (invul)** De "motor" in een AI-product noemen we het ______ (één woord).
Antwoord: *model*.
💡 *Hint:* het is het deel dat getraind wordt; de app is alleen de verpakking eromheen.
*Uitleg:* model; het product eromheen is de app of het "product".

**V8 (invul)** Welk bedrijf maakt Grok? (naam van het bedrijf, vier letters) ______
Antwoord: *xAI*.
💡 *Hint:* het bedrijf is verbonden met het platform X.
*Uitleg:* xAI. Niet te verwarren met X zelf (het platform).

**V9 (meerkeuze)** Welke van deze dingen hoort bij de "auto" (de app) en niet bij de "motor" (het model)?
- A. Een koppeling met je agenda ✅
- B. De parameters die tijdens het trainen zijn bijgesteld
- C. De kennisgrens van het model
- D. Hoe het model het volgende stukje tekst voorspelt
💡 *Hint:* de motor is het getrainde model zelf; de auto is alles wat eromheen gebouwd is.
*Uitleg:* A. Koppelingen, uploaden, een zoekknop en geheugen zitten in de app. B, C en D horen bij het model zelf.

**V10 (meerkeuze)** Volgens een meting van websitebezoek (eind 2026) is ChatGPT de grootste. Wat zegt dat cijfer **niet**?
- A. Welke assistent het beste is voor jouw taak ✅
- B. Hoeveel mensen de website bezoeken in verhouding tot de andere
- C. Dat de verhoudingen in een jaar flink zijn verschoven
- D. Dat ChatGPT veel gebruikt wordt door consumenten
💡 *Hint:* wat meet een bezoekersteller precies, en wat dus niet?
*Uitleg:* A. Populair is niet hetzelfde als het beste voor jou. Bovendien telt zo'n meting alleen websitebezoek: geen apps, geen Copilot in Word en geen zakelijk gebruik. B, C en D zegt het cijfer wel.

**V11 (meerkeuze)** Iemand werkt de hele dag in Gmail, Google Docs en de Google-agenda. Welke assistent past daar volgens de cursus het meest vanzelf bij?
- A. Gemini ✅
- B. Grok
- C. GitHub Copilot
- D. Dat maakt niets uit, ze zijn allemaal even goed gekoppeld
💡 *Hint:* kijk naar de kolom "eigenaar" in de tabel van kaartje 2.
*Uitleg:* A. Gemini is van Google en zit ingebouwd in Google-diensten. B: Grok is verbonden met X. C: GitHub Copilot is voor code. D: integratie verschilt juist sterk per aanbieder; daarom is het een van de vijf keuzevragen.

**V12 (meerkeuze)** Waarom is "afhankelijkheid" een van de vijf vragen bij het kiezen van een AI-dienst?
- A. De aanbieder kan prijzen verhogen, het product wijzigen of stoppen ✅
- B. Omdat je na één keer gebruik niet meer kunt overstappen
- C. Omdat AI-diensten verslavend zijn ontworpen
- D. Omdat je per wet maar één AI-dienst mag gebruiken
💡 *Hint:* kaartje 4, vraag 5: wat als het morgen anders is?
*Uitleg:* A. Wie alles op één dienst bouwt, staat zwak als die verandert; daarom gebruiken sommigen er bewust twee. B: overstappen kan, het kost alleen moeite. C: daar gaat deze vraag niet over. D: zo'n wet bestaat niet.

**V13 (meerkeuze)** Een AI-bedrijf meldt: "ons nieuwe model is het beste ter wereld". Wat is de beste eerste vraag?
- A. Wie profiteert als ik dit geloof, en wat zegt een bron buiten het bedrijf? ✅
- B. Hoe snel kan ik overstappen?
- C. Hoeveel parameters heeft het model?
- D. Geen vraag nodig, bedrijven moeten de waarheid vertellen
💡 *Hint:* kaartje 5 gaat over het belang achter elke bron.
*Uitleg:* A. Een aanbieder heeft er belang bij dat je het gelooft (marketing); zoek een onafhankelijke test of bron. B: eerst controleren, dan pas kiezen. C: het aantal parameters zegt weinig over hoe goed het past bij jouw taak, en wordt vaak niet eens bekendgemaakt. D: reclame mag overdrijven.

**V14 (meerkeuze)** Wat bedoelen we met een "open" model (open weights)?
- A. Je kunt het model downloaden en op je eigen computer of server draaien ✅
- B. Het model is gratis te gebruiken in een app
- C. Iedereen kan zien wat andere gebruikers vragen
- D. Het model heeft geen kennisgrens
💡 *Hint:* het gaat om de getallen van het model zelf (de parameters): zijn die openbaar?
*Uitleg:* A. Bij open modellen (zoals die van Meta, Mistral of DeepSeek) zijn de parameters openbaar, dus je kunt ze zelf draaien. B: gratis in een app is iets anders; een gesloten model kan ook gratis te gebruiken zijn. C: gesprekken van anderen zijn nooit bedoeld om openbaar te zijn. D: ook een open model heeft een kennisgrens.

## Spel-ideeën
1. **Wie is van wie?** Match vijf producten aan eigenaar én aan één "motor-of-auto"-eigenschap (sleep-en-match).
2. **Kies de assistent:** korte scenario's ("Ik werk in Word en Teams", "Ik wil code schrijven", "Ik wil mijn Google-agenda gebruiken"); de speler kiest welke criteria belangrijk zijn (niet "de beste", maar de vragen), met uitleg dat er niet één goed antwoord is.

## Eindcheck ("berg")
Alle doelen één keer:
- Doel 1: V2, V8 + *Welk product is van Microsoft?* (Copilot)
- Doel 2: V1, V7
- Doel 3: V4 + *Een blog zegt "Model X is de beste". Wat vraag je je af?* (Op welke test? Wie schreef het? Hoe oud?)
- Doel 4: V6 + V3
- Doel 5: V5 + *Waarom heeft ook een journalist een belang?* (kliks/advertenties/abonnees)

*Bronnen / datering (review 5 dec 2026):* marktaandeel: Similarweb, "Gen AI website traffic share" over oktober 2026 (gepubliceerd 10 nov 2026), met StatCounter als tweede, afwijkende meting; investeringen in Anthropic: aankondigingen van Microsoft, Nvidia en Anthropic (nov 2025); Copilot met modellen van OpenAI én Anthropic: Microsoft (sinds sept 2025, uitgebreid in 2026). Modelnamen zijn hier bewust weggelaten omdat ze om de paar maanden veranderen; controleer actuele modelnamen en prijzen op de officiële sites van Anthropic, OpenAI, Google, xAI en Microsoft. Bouwer: markeer in de pagina welke dingen "stand dec 2026" zijn en maak er een lijstje "check dit" van.
