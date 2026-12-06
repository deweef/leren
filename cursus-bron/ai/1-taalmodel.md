# BOUW: paginanaam = ai-h1.html | titel = "AI: wat is een taalmodel?"
# Uitleg in gewone taal van wat een taalmodel doet: voorspellen, trainen, en waarom het soms "hallucineert".

*Stand: eind 2026 (december; review 5 dec 2026). De kern van dit hoofdstuk verandert nauwelijks; modelnamen en cijfers wel. Waar iets snel veroudert, staat de datum erbij.*

## Leerdoelen
Na dit hoofdstuk kun je:
1. in eigen woorden uitleggen dat een taalmodel het volgende stukje tekst voorspelt;
2. vertellen wat "trainen" is en waarom een model niet "opzoekt" zoals Google;
3. uitleggen wat hallucineren is en waarom het ontstaat;
4. tokens, context en "kennis tot een datum" herkennen en gebruiken;
5. weten wanneer je een antwoord moet nakijken.

## Leerpad

### Kaartje 1 — Het automatisch aanvullen, maar dan gigantisch
Op je telefoon stelt het toetsenbord het volgende woord voor: "Ik ben onderweg naar…" → *huis*, *school*, *jou*. Een taalmodel (in het Engels *LLM*, large language model) doet in de kern hetzelfde, alleen is het niet getraind op jouw appjes maar op een enorme hoeveelheid tekst, en kijkt het naar een hele pagina vooraf, niet naar drie woorden.
- Je typt een vraag. Het model kiest een stukje antwoord. Dat stukje wordt aan de tekst vastgeplakt. Dan kiest het het volgende stukje. Zo ontstaat een heel antwoord, stuk voor stuk.
- Het kiest niet altijd het meest waarschijnlijke stuk. Een beetje toeval (de "temperatuur") maakt antwoorden gevarieerder; daarom krijg je bij dezelfde vraag meestal niet twee keer exact dezelfde tekst.

**Snap je het zo?** Waarom kun je dezelfde vraag twee keer stellen en twee verschillende antwoorden krijgen? (Antwoord: er zit toeval in het kiezen van het volgende stukje. Het model pakt niet altijd het meest waarschijnlijke stukje, dus elk antwoord loopt net anders.)
**Kies.** Goed: Er zit toeval in het kiezen van het volgende stukje | Fout: Het model leert van jouw eerste vraag | Het model zoekt elke keer andere bronnen op | De eerste keer was het antwoord fout

> **Ga dieper:** het model geeft voor elk mogelijk volgend stukje een kans (bijvoorbeeld *huis* 40%, *school* 25%, rest verspreid). Een instelling heet *temperature*: laag = bijna altijd het meest waarschijnlijke, hoog = ook de gekke opties. Bij "redeneermodellen" schrijft het model eerst een tussenstap-tekst (denkstappen) voordat het antwoordt; het mechanisme blijft hetzelfde: stuk voor stuk voorspellen.

### Kaartje 2 — Tokens: de legosteentjes van tekst
Het model leest geen letters of hele woorden maar **tokens**: stukjes van gemiddeld ongeveer een woord of kleiner (korte woorden = één token, lange of zeldzame woorden = meerdere). Dat verklaart rare dingen, zoals dat modellen soms moeite hebben met "hoeveel letters r zitten er in aardbei": ze zien stukjes, geen letters.
- **Contextvenster** = hoeveel tokens het model tegelijk "voor zich" heeft: jouw vraag, het gesprek tot nu toe, en bijgevoegde documenten. Wat daarbuiten valt, is voor het model weg. Stand eind 2026: bij de grote aanbieders gaat het om honderdduizenden tot ongeveer een miljoen tokens (een dik boek is grofweg 150.000 tokens); de precieze limiet verschilt per model en per abonnement. Groot betekent niet dat het model alles even goed gebruikt: informatie midden in een heel lange tekst wordt vaker over het hoofd gezien.
- Een gesprek is dus geen geheugen: bij elk antwoord leest het model de hele tekst-tot-nu-toe opnieuw. (Sommige apps voegen daarnaast een apart "geheugen" toe; dat is een extra functie, zie hoofdstuk 4.)

**Snap je het zo?** Je plakt een heel lang document in een gesprek en het model "vergeet" het begin. Wat is er waarschijnlijk gebeurd? (Het past niet meer helemaal in het contextvenster, of belangrijke stukken worden minder goed gebruikt.)
**Kies.** Goed: Het past niet meer helemaal in het contextvenster | Fout: Het model slaat lange teksten expres over | Het document wordt na een paar minuten gewist | Het model kan alleen korte zinnen lezen

### Kaartje 3 — Trainen: oefenen met gaten invullen
Hoe komt het model aan zijn "kennis"? Door **trainen**:
1. **Vooraf trainen (pre-training):** het model krijgt enorme hoeveelheden tekst (boeken, websites, code) met telkens een stukje weggelaten, en moet raden wat er stond. Miljarden keren. Elke fout past kleine "knoppen" in het model aan. Die knoppen heten **parameters**. Bij de grote modellen gaat het om honderden miljarden tot meer dan een biljoen (duizend miljard); de makers van de bekendste gesloten modellen maken het precieze aantal niet bekend, bij open modellen is het wel openbaar.
2. **Bijschaven (fine-tuning, feedback):** mensen en software beoordelen antwoorden (behulpzaam, eerlijk, veilig). Het model leert zich als een bruikbare assistent te gedragen in plaats van alleen tekst te vervolgen.
3. Daarna staat het **vast**: het model leert niet vanzelf bij tijdens jouw gesprek. Wat het weet, is de stand tot de **kennisgrens** (de datum waarop de trainingsdata ophield). Nieuwer nieuws kent het alleen als de app het via internet zoekt of als jij het meegeeft.

Vergelijking: een student die één keer een enorme bibliotheek heeft doorgelezen, daarna het boek dichtdoet, en nu uit zijn hoofd antwoordt. Zoeken in de bibliotheek mag alleen als de app hem een "internet-opzoekknop" geeft.

**Snap je het zo?** Het model werd getraind tot begin dit jaar. Kan het zonder zoekfunctie iets zeggen over nieuws van vorige week? (Nee, dan raadt het of zegt het dat het dit niet weet.)
**Kies.** Goed: Nee: het raadt, of zegt dat het dit niet weet | Fout: Ja, het leert elke dag automatisch bij | Ja, het onthoudt wat andere gebruikers vertellen | Ja, als het nieuws maar groot genoeg was

> **Ga dieper:** de techniek erachter heet een *transformer* (2017). Kern is *attention*: bij elk token bekijkt het model welke andere tokens in de tekst nu het belangrijkst zijn (in "De hond beet de man omdat hij boos was" bepaalt attention of *hij* de hond of de man is). De parameters zijn getallen in grote tabellen (matrices) die door *gradient descent* worden bijgesteld: na elke gok wordt elk getal een heel klein beetje verschoven in de richting die de fout kleiner maakt. Trainen kost enorm veel rekenkracht (gespecialiseerde chips, GPU's/TPU's, in datacenters); gebruiken ("inference") is per vraag veel goedkoper. Sinds 2024-2025 komt er een extra trainingsstap bij voor **redeneermodellen**: het model oefent op opgaven waarvan je het antwoord kunt controleren (wiskunde, code) en wordt beloond als het via tussenstappen op het goede antwoord uitkomt.

### Kaartje 4 — Hallucineren: overtuigend, soms onzin
Een **hallucinatie** is een antwoord dat zeker klinkt maar niet klopt: een verzonnen bron, een niet-bestaand wetsartikel, een fout jaartal.
Waarom? Het model is gebouwd om **aannemelijke** tekst te maken, niet om **gecontroleerde feiten** op te halen. Een gat in zijn "kennis" vult het met iets dat past, net zoals jij een zin afmaakt zonder het zeker te weten.
Wanneer extra oppassen:
- Heel specifieke details (exacte cijfers, titels, citaten, bronvermeldingen, namen van kleine organisaties);
- Dingen na de kennisgrens;
- Als je vraag al een foute aanname bevat ("Waarom won land X in 2010 de Wereldbeker?");
- Rekenwerk en tellen zonder rekenhulp.
Wat helpt: vraag om bronnen en **klik ze na**; laat de app zoeken op internet; geef zelf het document mee en vraag "antwoord alleen op basis hiervan"; vraag "hoe zeker ben je?" (let op: ook die zekerheid kan misleiden); controleer belangrijke dingen op een tweede plek.
Stand eind 2026: nieuwere modellen hallucineren minder, vooral mét zoekfunctie en bronnen, maar **niet nul**. Wie het als feit presenteert dat het probleem "opgelost" is, overdrijft.

> **Ga dieper:** waarom gokken modellen in plaats van "weet ik niet" te zeggen? Onderzoekers van OpenAI legden het in september 2025 uit met een toets-vergelijking: bij een meerkeuzetoets zonder strafpunten voor fout is gokken slimmer dan niets invullen. Veel trainingen en ranglijsten belonen modellen net zo: een goede gok levert punten op, "weet ik niet" levert nul op. Zo leert het model dat zelfverzekerd raden loont. Hun voorstel: zekerheid belonen en een zelfverzekerd fout antwoord zwaarder bestraffen dan eerlijk twijfelen. (Bron: OpenAI, "Why language models hallucinate", sept 2025.)

**Snap je het zo?** Het model geeft een bronvermelding met titel, auteur en jaartal. Is die daarmee betrouwbaar? (Nee: bronvermeldingen kunnen verzonnen zijn. Zoek de bron zelf op.)
**Kies.** Goed: Nee: die bron kan verzonnen zijn, zoek hem zelf op | Fout: Ja, een verzonnen bron heeft nooit een jaartal | Ja, het model kopieert bronnen altijd letterlijk | Alleen als de auteur bekend klinkt

### Kaartje 5 — Wat kan een taalmodel dan wél goed?
Goed in: samenvatten, herschrijven, vertalen, uitleggen op jouw niveau, ideeën bedenken, code schrijven en uitleggen, structuur aanbrengen in rommelige tekst.
Minder goed in: exacte feiten uit het hoofd, actueel nieuws zonder zoeken, lange precieze rekensommen, en weten wat het *niet* weet.
Handige vuistregel: gebruik het als een **snelle, belezen, maar soms overmoedige assistent**: je blijft zelf verantwoordelijk voor wat je ermee doet.

> **Ga dieper:** moderne assistenten zijn geen kaal model: er zit omheen *gereedschap* (zoeken, rekenen met code, bestanden lezen). Het model beslist dan zelf: "dit moet ik opzoeken" of "dit reken ik met een stukje code". Dat verklaart waarom dezelfde vraag in een app met en zonder zoekfunctie een ander (en vaak beter) antwoord geeft.

## Oefenvragen
(Alle antwoordopties door elkaar tonen; het goede staat hier steeds eerst.)

**V1 (meerkeuze)** Wat doet een taalmodel in de kern?
- A. Het voorspelt stuk voor stuk het meest passende volgende tekststukje ✅
- B. Het zoekt het antwoord op in een grote database met feiten
- C. Het begrijpt alles precies zoals een mens
- D. Het kopieert een antwoord van een website
💡 *Hint:* denk aan het automatisch aanvullen op je telefoon, maar dan groot.
*Uitleg:* A klopt. B: dat doet een zoekmachine (of een app die extra zoekt); het kale model haalt niets op, het "vult aan". C: het maakt taal die lijkt op begrip; of dat hetzelfde is, is een open discussie, en voor gebruik is vooral belangrijk dat het kan missen. D: het genereert nieuwe tekst, al kan het soms stukken uit trainingsdata bijna letterlijk herhalen.

**V2 (meerkeuze)** Wat is een token?
- A. Een stukje tekst (woord of deel van een woord) waar het model mee rekent ✅
- B. Een wachtwoord om in te loggen
- C. Een betaalmunt voor AI
- D. Een foutmelding
💡 *Hint:* het model leest geen letters. Waar leest het wél mee?
*Uitleg:* A. B en C: in andere werelden (beveiliging, crypto) heet iets ook "token", hier niet. D: geen foutmelding. Wel handig: aanbieders rekenen vaak af per token.

**V3 (meerkeuze)** Waarom weet een model zonder zoekfunctie niets van gebeurtenissen na zijn kennisgrens?
- A. Na het trainen staat het model vast; het leert niet vanzelf bij ✅
- B. Het wordt elke avond gewist
- C. Het mag van de wet niets over nieuws zeggen
- D. Het begrijpt nieuws niet
💡 *Hint:* wanneer leert het model: tijdens het trainen of tijdens jouw gesprek?
*Uitleg:* A. B: het model wordt niet gewist; de gespreksgeschiedenis wel soms. C: nee, het is een technische beperking. D: begrip is niet het probleem; het heeft de informatie simpelweg nooit gezien.

**V4 (meerkeuze)** Je vraagt "Waarom won Nederland het WK voetbal van 2010?" en het model legt dat gedetailleerd uit. Wat is hier gebeurd?
- A. Het ging mee in een foute aanname in de vraag: een soort hallucinatie ✅
- B. Het model heeft gelijk
- C. Het model heeft de vraag niet gelezen
- D. Het model heeft dit opgezocht
💡 *Hint:* wat is de feitelijke waarheid over die uitslag? Check eerst de vraag zelf.
*Uitleg:* A. Een vraag met een fout in de aanname lokt een aannemelijk klinkend (maar fout) antwoord uit. B en D kloppen niet met de feiten (Nederland verloor de finale). C: het las de vraag wel, en volgde haar te goed.

**V5 (meerkeuze)** Welke aanpak verkleint het risico op een verzonnen antwoord het meest?
- A. Het document zelf meegeven en vragen alleen daarop te antwoorden, en bronnen nakijken ✅
- B. Dezelfde vraag zeven keer stellen en het gemiddelde nemen
- C. Een hogere "temperatuur" kiezen
- D. Heel kort vragen
💡 *Hint:* je wilt dat het model minder hoeft te "raden". Hoe geef je het de feiten?
*Uitleg:* A. B: herhalen geeft geen controle, het kan elke keer hetzelfde of verschillend fout zijn. C: hogere temperatuur = meer toeval, dus eerder fout. D: korte vragen laten juist meer ruimte om in te vullen.

**V6 (invul)** Het deel van het model dat tijdens het trainen wordt bijgesteld, heten ______ (één woord; meervoud).
Antwoord: *parameters* (ook geaccepteerd: gewichten).
💡 *Hint:* denk aan de "knoppen" in het model die na elke fout een klein beetje worden verschoven.
*Uitleg:* parameters (of "gewichten") zijn de getallen in het model. Tokens zijn de invoer, niet iets wat verandert. De context is wat je meegeeft in het gesprek en blijft los van het model.

**V7 (invul)** Het stuk tekst dat het model tegelijk kan overzien, heet het ______ (twee woorden: context…).
Antwoord: *contextvenster*.
💡 *Hint:* het gaat om de hoeveelheid tekst die het model "voor zich" heeft; zie kaartje 2.
*Uitleg:* het contextvenster is begrensd. Past er meer in dan het venster, dan valt iets weg.

**V8 (meerkeuze)** Het model geeft je een verwijzing naar een wetsartikel. Wat doe je?
- A. Het artikel zelf opzoeken en lezen voordat je erop vertrouwt ✅
- B. Het gewoon geloven, het klinkt gedetailleerd
- C. Het model vragen "weet je het zeker?" en dan geloven
- D. De verwijzing negeren, een model kan nooit gelijk hebben
💡 *Hint:* specifieke details zijn juist waar modellen vaak misgaan. Wat is de betrouwbaarste controle?
*Uitleg:* A. B: detail ≠ waar. C: ook die bevestiging kan hallucinatie zijn. D: te stellig de andere kant op; het kán goed zijn, controle is genoeg.

**V9 (meerkeuze)** Je vraagt een model hoeveel letters r er in "aardbei" zitten, en het zit ernaast. Wat is de beste verklaring?
- A. Het model ziet tokens (stukjes woord), geen losse letters ✅
- B. Het model probeert je expres te misleiden
- C. Het woord "aardbei" kwam nooit voor in de trainingsdata
- D. Het woord past niet in het contextvenster
💡 *Hint:* waarmee "leest" een model: letters, of iets groters? Zie kaartje 2.
*Uitleg:* A. Het model rekent met tokens; "aardbei" is voor het één of twee stukjes, de losse letters ziet het niet direct. B: het heeft geen bedoeling om te misleiden. C: zo'n gewoon woord heeft het vaak gezien. D: één woord past makkelijk in het contextvenster, dat gaat om honderdduizenden tokens.

**V10 (meerkeuze)** Wat gebeurt er als je de "temperatuur" van een model heel laag zet?
- A. Het kiest bijna altijd het meest waarschijnlijke stukje, dus antwoorden lijken meer op elkaar ✅
- B. Het model wordt slimmer en maakt geen fouten meer
- C. Het model gaat op internet zoeken
- D. De antwoorden worden altijd korter
💡 *Hint:* temperatuur gaat over toeval bij het kiezen van het volgende stukje.
*Uitleg:* A. Lage temperatuur = weinig toeval. B: minder toeval betekent niet dat het de feiten wél weet; het kan net zo goed steeds hetzelfde foute antwoord geven. C: zoeken is een functie van de app, niet van de temperatuur. D: de lengte hangt niet van de temperatuur af.

**V11 (meerkeuze)** Je praat al een tijdje met een chatbot en hij weet nog wat je in je eerste bericht schreef. Hoe kan dat?
- A. Bij elk antwoord leest het model het hele gesprek tot nu toe opnieuw ✅
- B. Het model heeft je eerste bericht in zijn parameters opgeslagen
- C. Het model traint zichzelf tijdens het gesprek bij
- D. Het model onthoudt alles wat ooit iemand typte
💡 *Hint:* staat het model na het trainen vast, of verandert het nog? Waar zit het gesprek dan?
*Uitleg:* A. Het gesprek zit in het contextvenster en wordt elke keer opnieuw gelezen. B en C: de parameters staan na het trainen vast; jouw gesprek verandert ze niet. D: andere gesprekken ziet het model niet. (Een app kan wel een apart "geheugen" hebben, zie hoofdstuk 4, maar dat is een extra functie.)

**V12 (meerkeuze)** Bij welke taak moet je een kaal taalmodel (zonder rekenhulp of zoekfunctie) het minst vertrouwen?
- A. Een lange som met grote getallen precies uitrekenen ✅
- B. Een rommelige e-mail netjes herschrijven
- C. Een lange tekst samenvatten
- D. Iets uitleggen in gewone taal
💡 *Hint:* kaartje 5: waar is een model goed in, en waar minder?
*Uitleg:* A. Precies rekenen is een zwakke plek: het model "voorspelt" cijfers stukje voor stukje. Veel apps laten het daarom met een stukje code rekenen. B, C en D zijn juist taken waar taalmodellen sterk in zijn (al blijft nalezen verstandig).

**V13 (meerkeuze)** Wat gebeurt er in de fase "bijschaven" (fine-tuning) na het vooraf trainen?
- A. Mensen en software beoordelen antwoorden, zodat het model zich als behulpzame assistent gedraagt ✅
- B. Het model leest voor het eerst teksten van internet
- C. Het model leert van elk gesprek dat gebruikers vandaag voeren
- D. Het aantal parameters wordt verdubbeld
💡 *Hint:* kaartje 3, stap 2: na het gaten-invullen moet het model nog iets anders leren.
*Uitleg:* A. B: dat gebeurt juist in de eerste fase, het vooraf trainen. C: daarna staat het model vast; het leert niet live van gesprekken. D: bijschaven verandert de waarden van de parameters, niet hoeveel het er zijn.

**V14 (invul)** De datum waarop de trainingsdata van een model ophield, heet de ______ (één woord).
Antwoord: *kennisgrens* (ook geaccepteerd: knowledge cutoff, cutoff).
💡 *Hint:* tot die grens "weet" het model dingen; zie kaartje 3, stap 3.
*Uitleg:* de kennisgrens. Nieuws van daarna kent het model alleen als de app het opzoekt of als jij het meegeeft.

## Spel-ideeën
1. **Echt of verzonnen?** Toon 10 korte beweringen/bronvermeldingen (een deel echt algemeen bekend, een deel verzonnen met duidelijk nep-klinkende details); de speler kiest "kloppen / nakijken". Gaat om het *gevoel* dat overtuigend ≠ waar. Gebruik alleen onschuldige voorbeelden, geen echte personen.
2. **Maak de zin af:** speler kiest uit drie voorspellingen die het model zou kunnen doen met percentages; leert dat het om kansen gaat.

## Eindcheck ("berg")
Kampen langs de leerdoelen, elk 4-5 vragen; alle vragen V1-V8 plus:
- **Kamp "voorspellen":** V1, V2, V7 + *Welk effect heeft een lagere temperatuur?* (A. Voorspelbaarder ✅; B. Slimmer; C. Altijd waar; D. Sneller)
- **Kamp "trainen en kennisgrens":** V3, V6 + *Wat is het verschil tussen trainen en gebruiken?* (A. Trainen = het model aanpassen, gebruiken = het vast model antwoorden laten maken ✅ …)
- **Kamp "hallucinatie":** V4, V5, V8.
- **Eindbaas:** scenario: *"Je gebruikt een AI voor een werkstuk. Het antwoord bevat een jaartal, een citaat met bron en een samenvatting van een tekst die je zelf hebt meegegeven. Wat controleer je zeker?"* (A. Het jaartal en het citaat met bron, in een echte bron ✅; B. Niets, het klinkt goed; C. Alleen de samenvatting; D. Alleen de spelling. Uitleg: specifieke details en bronnen zijn de klassieke plekken voor hallucinaties; de samenvatting van jouw eigen tekst is minder riskant, al loont een snelle blik ook daar.)

*Bronnen / achtergrond:* algemene uitleg over transformers (Vaswani e.a., "Attention Is All You Need", 2017); OpenAI, "Why language models hallucinate" (Kalai e.a., sept 2025); over informatie midden in lange teksten: Liu e.a., "Lost in the Middle" (2023); documentatie van de aanbieders over tokens en contextvensters (check actuele limieten bij de aanbieder, die veranderen vaak).
