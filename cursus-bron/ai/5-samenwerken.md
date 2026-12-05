# BOUW: paginanaam = ai-h5.html | titel = "AI: twee AI's laten samenwerken"
# Maker en criticus, en het idee van een AI die een browser bestuurt om een andere AI te bedienen: kansen en risico's.

*Stand: december 2026. "Agents" en browser-besturende AI ontwikkelen zich snel; de principes hieronder zijn stabiel, de producten niet.*

## Leerdoelen
Na dit hoofdstuk kun je:
1. uitleggen waarom een tweede AI als **criticus** een eerste AI's werk kan verbeteren;
2. de grenzen daarvan noemen (dezelfde blinde vlekken, ja-knikken);
3. uitleggen wat een **agent** is en wat het betekent dat een AI een **browser bestuurt**;
4. de risico's benoemen als AI A een andere AI B bedient: toegang, toestemming, data, prompt injection;
5. een veilige werkwijze beschrijven: mens in de lus, kleine rechten, vastleggen wat er gebeurde.

## Leerpad

### Kaartje 1 — Maker en criticus
Een bekende werkwijze van mensen: eerst schrijft de een, dan leest een ander kritisch. Dat kan met twee AI's (of twee gesprekken met dezelfde AI) ook:
1. **Maker** schrijft een tekst, een stuk code of een plan.
2. **Criticus** krijgt de opdracht: "Zoek fouten, gaten, risico's. Wees streng. Geef geen herschrijving, alleen bevindingen."
3. Jij (of de maker) verwerkt de bevindingen. Eventueel een tweede ronde.
Waarom helpt het? Een model dat zijn **eigen** tekst herleest, is geneigd die mooi te vinden. Een criticus met een andere opdracht (of van een andere aanbieder) kijkt met andere ogen, en het is makkelijker om fouten te **zien** dan om ze foutloos te **voorkomen**.

**Snap je het zo?** Waarom schrijf je bij de criticus "zoek fouten" en niet "is dit goed?" (Bij "is dit goed" zegt het model vaak ja; een opdracht om fouten te zoeken stuurt anders.)

### Kaartje 2 — Hoe stel je een goede criticus in?
- **Rol en opdracht:** "Je bent een kritische reviewer. Zoek: feitelijke fouten, tegenspraken, ontbrekende stappen, risico's."
- **Eén ding per keer:** liever drie aparte reviews (feiten, structuur, risico's) dan één alles-in-één.
- **Context:** geef de criticus de opdracht en het doel, niet alleen de tekst, anders weet hij niet waar hij tegen toetst.
- **Bewijs eisen:** "Citeer de zin waar het fout is."
- **Anders zijn:** gebruik een ander model of een andere aanbieder als dat kan; dan zijn de blinde vlekken minder gelijk.
- **Jij beslist:** een bevinding is een hypothese. Controleer of de kritiek klopt (de criticus kan ook hallucineren of zeuren).

> **Ga dieper:** in de onderzoekswereld heet dit onder meer "LLM-as-judge" of "self-critique". Bekende valkuilen: een rechter-model geeft vaak de voorkeur aan **langere** antwoorden en aan antwoorden van **de eigen modelfamilie**. Maak daarom de beoordeling blind en geef een duidelijke beoordelingsschaal.

### Kaartje 3 — De grenzen van AI die AI nakijkt
- **Gedeelde blinde vlekken:** twee modellen getraind op vergelijkbare data maken soms dezelfde fout; "twee van de twee zeggen ja" is dus geen bewijs.
- **Ja-knikken:** een criticus die de maker prijst, helpt niet.
- **Neppe kritiek:** het model verzint problemen om "nuttig" te lijken.
- **Verantwoordelijkheid:** een AI-review vervangt geen mens bij zaken met echte gevolgen (geld, recht, gezondheid, veiligheid).
Goede vuistregel: laat AI **zoeken**, laat een mens **beslissen**.

**Snap je het zo?** Beide AI's zeggen dat een bewering klopt. Is hij dan zeker waar? (Nee: gedeelde blinde vlekken; controleer een belangrijk feit in een echte bron.)

### Kaartje 4 — Wat is een agent?
Een gewone chatbot **praat**. Een **agent** kan ook **handelen**: stappen plannen, gereedschap gebruiken (zoeken, bestanden lezen, code uitvoeren, mails opstellen) en doorgaan tot de taak klaar is, met tussendoor terugkoppeling. Het blijft hetzelfde type model (hoofdstuk 1), maar met handen eraan.
Hoe meer een agent mag, hoe groter de kans op nut — én op schade (hoofdstuk 3: te veel rechten, prompt injection).

### Kaartje 5 — Een AI die een browser bestuurt
Sommige producten laten een AI een **browser** bedienen: de AI ziet de pagina (als beeld of als tekst), beweegt de muis, klikt en typt, net als een mens. Waarom? Veel software heeft geen koppeling ("API") voor AI, maar wél een website. Via de browser kan de AI dus bij bijna alles.
**Het idee waar deze cursus op let:** AI **A** bestuurt een browser om AI **B** te bedienen. Bijvoorbeeld: een code-assistent opent de webversie van een kantoor-assistent, typt een opdracht in het chatvenster, wacht op het antwoord en gebruikt dat. Dat kan nuttig zijn: bijvoorbeeld om een kantoor-assistent die bij bedrijfsdocumenten kan, te vragen iets op te zoeken, terwijl de code-assistent het resultaat verwerkt.
**Kansen:**
- Taken die twee tools samen kunnen, maar die niet aan elkaar gekoppeld zijn.
- Tijdwinst bij herhaalwerk en bij tools zonder koppeling.
- Een tweede AI als reviewer (kaartje 1) zonder zelf te kopiëren en plakken.

**Risico's, per laag:**
1. **Toegang:** de AI die de browser bestuurt gebruikt **jouw ingelogde sessie**. Alles wat jij mag, mag hij. Is er een fout, dan is het jóuw naam onder de actie.
2. **Toestemming:** heeft jouw organisatie goedgekeurd dat een AI namens jou in de andere tool werkt? Staat dat in de gebruiksvoorwaarden van die tool? (Sommige diensten verbieden geautomatiseerd gebruik van hun website of beperken het.)
3. **Data:** wat de AI A in het venster van AI B plakt, gaat naar aanbieder B. Wat B teruggeeft, gaat naar aanbieder A. Er zijn dan **twee** verwerkers (hoofdstuk 4): is voor beide duidelijk wat er mag?
4. **Prompt injection:** de AI leest wat B terugschrijft, of wat er op de pagina staat. Staat daar een verborgen instructie, dan kan A die volgen (hoofdstuk 3). Een browser-agent leest véél tekst van anderen, dus het risico is groter.
5. **Onzichtbare acties:** een browser-agent kan op knoppen klikken (verzenden, verwijderen, delen) die je niet wilde. Zonder logboek weet je niet wat er gebeurd is.
6. **Breekbaarheid:** websites veranderen; een agent die vandaag werkt kan morgen iets anders klikken.
7. **Verantwoordelijkheid:** wie is aansprakelijk voor een fout? Dat is niet altijd duidelijk (stand eind 2026: de regelgeving en contracten lopen achter op de praktijk).

> **Ga dieper:** er bestaan standaarden (zoals het "Model Context Protocol", MCP) waarmee AI-tools **rechtstreeks** met andere software kunnen praten, zonder dat een browser nagebootst wordt. Dat is meestal **veiliger en stabieler**, omdat je precies kunt instellen wat mag. Browser-besturing is dan een noodoplossing voor als er geen koppeling is.

### Kaartje 6 — Een veilige werkwijze
1. **Mens in de lus:** laat de agent vragen vóór onomkeerbare dingen (verzenden, verwijderen, betalen, delen).
2. **Kleine rechten:** een apart account of werkgebied met alleen wat nodig is; geen toegang tot alles.
3. **Geen geheimen in zicht:** wachtwoorden en sleutels niet op het scherm of in de pagina's waar de agent doorheen loopt.
4. **Eerst proberen met nep- of testgegevens.**
5. **Logboek:** zorg dat je achteraf ziet wat de agent deed.
6. **Eerst kijken wat er mag:** staat het in de afspraken van jouw organisatie en in de voorwaarden van beide tools?
7. **Liever een officiële koppeling** dan browser-besturing als die bestaat.

**Snap je het zo?** Je laat AI A een chatvenster van AI B bedienen met jouw inlog. Noem twee dingen die je eerst wilt weten. (Mag dat volgens afspraken/voorwaarden; welke gegevens gaan naar welke aanbieder; kan ik achteraf zien wat er gedaan is.)

## Oefenvragen

**V1 (meerkeuze)** Wat is het idee achter "maker en criticus"?
- A. De ene AI maakt iets, een andere kijkt er kritisch naar, daarna beslis jij ✅
- B. Twee AI's praten elkaar na
- C. De criticus schrijft alles opnieuw
- D. De criticus vervangt de mens
💡 *Hint:* wie doet wat in volgorde: maken, nakijken, beslissen?
*Uitleg:* A. B: geen controle. C: de criticus moet bevindingen geven, geen herschrijving (anders verlies je de controle). D: de mens beslist.

**V2 (meerkeuze)** Welke opdracht aan de criticus werkt het beste?
- A. "Zoek fouten en tegenspraken; citeer de zin waar het misgaat." ✅
- B. "Is dit goed?"
- C. "Maak het mooier."
- D. "Zeg dat het klopt."
💡 *Hint:* je wilt een criticus die zoekt, niet een die bevestigt.
*Uitleg:* A. B nodigt uit tot ja-knikken. C en D laten kritiek weg.

**V3 (meerkeuze)** Twee AI's zeggen allebei dat een feit klopt. Wat is waar?
- A. Dat is geen bewijs; ze kunnen dezelfde fout maken ✅
- B. Het is zeker waar
- C. Het is zeker fout
- D. Dan is controleren niet meer nodig
💡 *Hint:* zijn de twee modellen echt onafhankelijk van elkaar?
*Uitleg:* A. B en D: gedeelde blinde vlekken. C: ook niet.

**V4 (meerkeuze)** Wat is het verschil tussen een chatbot en een agent?
- A. Een agent kan ook acties uitvoeren met gereedschap, stap voor stap ✅
- B. Een agent is altijd een mens
- C. Een agent heeft geen model
- D. Een agent is een andere naam voor een zoekmachine
💡 *Hint:* praten versus doen.
*Uitleg:* A. B, C en D kloppen niet: een agent gebruikt een model en kan handelingen doen.

**V5 (meerkeuze)** AI A bestuurt een browser waarin jij bent ingelogd bij tool B. Wiens rechten gebruikt A?
- A. De jouwe ✅ B. Die van de aanbieder van A C. Eigen rechten van A D. Geen
💡 *Hint:* in wiens naam ben je ingelogd?
*Uitleg:* A. De sessie is van jou, dus alles wat jij mag, mag de agent. Dat is waarom kleine rechten belangrijk zijn.

**V6 (meerkeuze)** Wat is een extra risico als AI A tekst leest die AI B teruggeeft?
- A. Er kan een verborgen instructie in staan (prompt injection) ✅
- B. De tekst is te kort
- C. Het wordt altijd duurder
- D. Er is geen risico, het is tekst
💡 *Hint:* denk aan hoofdstuk 3: wat zijn bronnen die de AI leest?
*Uitleg:* A. B en C zijn geen beveiligingsrisico's. D: tekst kan instructies bevatten.

**V7 (meerkeuze)** Wat is een goede veilige werkwijze bij een browser-agent?
- A. Mens bevestigt onomkeerbare acties; kleine rechten; logboek ✅
- B. Alle rechten geven voor gemak
- C. Niet meekijken
- D. Altijd alles doen met echte gegevens bij de eerste poging
💡 *Hint:* hoe beperk je de schade als er iets misgaat?
*Uitleg:* A. B, C en D vergroten risico's.

**V8 (invul)** Een AI die niet alleen praat maar ook handelt noemen we een ______ (Nederlands/Engels woord).
Antwoord: *agent*.
💡 *Hint:* het woord staat in kaartje 4.
*Uitleg:* agent.

**V9 (invul)** Het principe dat een AI alleen de rechten krijgt die nodig zijn heet "least ______" (Engels).
Antwoord: *privilege*.
💡 *Hint:* hoofdstuk 3, kaartje 5.
*Uitleg:* least privilege.

## Spel-ideeën
1. **Maker of criticus?** Aantal korte opdrachten; de speler kiest welke een goede criticus-opdracht is en waarom (zoekt fouten / bewijs / één ding tegelijk).
2. **Welke stap mag zonder mens?** Een lijst agentacties (zoeken, samenvatten, concept maken, versturen, verwijderen, delen): de speler zet ze in "mag zelf" of "eerst bevestigen" en krijgt feedback over onomkeerbaarheid.

## Eindcheck ("berg")
- Doel 1: V1, V2
- Doel 2: V3
- Doel 3: V4, V8
- Doel 4: V5, V6 + *Noem drie risico's van AI A die AI B bedient* (toegang, toestemming, data, injection)
- Doel 5: V7, V9

*Bronnen / stand:* OWASP Top 10 voor LLM-toepassingen 2026 ("excessive agency", prompt injection); algemene documentatie over agents en over het Model Context Protocol (modelcontextprotocol.io). Producten voor browser-besturing verschillen sterk per aanbieder; check de actuele status en de gebruiksvoorwaarden van beide tools. Dit is geen juridisch advies.
