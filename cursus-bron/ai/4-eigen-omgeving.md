# BOUW: paginanaam = ai-h4.html | titel = "AI: jouw eigen omgeving en gegevens"
# Wat kan wel en niet in een zakelijke AI-omgeving en code-assistent, waar staan gegevens en hoe lang, en wat is een verwerkersovereenkomst (DPA).

> **Belangrijk, lees dit eerst:** dit hoofdstuk legt **begrippen algemeen** uit. Het is **geen juridisch advies** en geen beschrijving van een bepaald bedrijf of contract. De **echte status** (welke voorwaarden gelden, waar gegevens staan, hoe lang ze bewaard worden, of er een DPA is) **check je bij de aanbieder en bij jouw beheerder** (IT, functionaris gegevensbescherming, juridische zaken). Afspraken en instellingen veranderen vaak. Stand van de uitleg: december 2026.

## Leerdoelen
Na dit hoofdstuk kun je:
1. het verschil uitleggen tussen een privé-AI-account en een zakelijke AI-omgeving;
2. uitleggen wat een code-assistent doet en welke gegevens daar doorheen gaan;
3. de begrippen **bewaartermijn**, **trainen op je gegevens**, **gegevenslocatie** en **verwerker** uitleggen;
4. uitleggen wat een **verwerkersovereenkomst (DPA)** is en waarom "twee aanbieders zonder duidelijke afspraak" een aandachtspunt is;
5. weten welke vragen je stelt aan je beheerder of aanbieder.

## Leerpad

### Kaartje 1 — Privé en zakelijk is niet hetzelfde product
Dezelfde chatbot bestaat vaak in meerdere varianten:
- **Gratis of privé-abonnement:** persoonlijke voorwaarden, instellingen vaak aan jou. Bij sommige aanbieders kunnen gesprekken (standaard of na toestemming) worden gebruikt om modellen te verbeteren; dat is een instelling die je kunt opzoeken en vaak uitzetten.
- **Zakelijk/team/enterprise:** een organisatie sluit een contract, een beheerder regelt toegang en instellingen, en er zijn doorgaans **zakelijke afspraken over gegevens** (zie DPA hieronder). Vaak: geen training op bedrijfsgegevens als standaard, beheer van gebruikers, logboeken, koppelingen met bedrijfsdocumenten.
Het gevaar van "even snel in mijn privé-account" is dat je werkgegevens buiten de afspraken van je organisatie brengt.

**Snap je het zo?** Waarom is "even iets uit mijn werk in mijn privé-chatbot plakken" een risico? (Het valt buiten de zakelijke afspraken; de organisatie weet er niets van; de privé-voorwaarden kunnen anders zijn.)
**Kies.** Goed: Het valt buiten de zakelijke afspraken | Fout: Privé-chatbots zijn trager dan zakelijke | Werkteksten zijn te lang voor een chatbot | Het is alleen verboden voor programmeurs

### Kaartje 2 — Wat kan er in een zakelijke AI-omgeving?
Typisch (afhankelijk van aanbieder én inrichting):
- chatten en documenten samenvatten, schrijven, vertalen;
- **koppelingen** met mail, agenda, documentopslag of chat, zodat de AI jouw bedrijfsgegevens kan gebruiken, **binnen de rechten die jij zelf al hebt** (zo hoort het te werken: de AI mag niet méér zien dan jij);
- **agents**: taken stap voor stap uitvoeren (zie hoofdstuk 5);
- beheer: wie mag wat, welke koppelingen staan aan, welke gegevens worden bewaard.
Wat meestal **niet** hoort in de omgeving: gegevens waarvoor geen toestemming of grondslag is, bijzondere persoonsgegevens (gezondheid enzovoort) zonder duidelijke afspraak, of gegevens die je van een klant onder geheimhouding hebt gekregen, tenzij dat in de afspraken past.
Wat beheerders kunnen **uitzetten**: koppelingen, delen van gesprekken, geheugenfuncties, externe plug-ins, webzoeken.

> **Ga dieper:** het principe is "de AI erft jouw rechten". Dat is handig maar ook een risico: een foutieve instelling bij bestandsrechten (iedereen mag alles lezen) wordt door een AI plotseling zichtbaar, omdat zoeken ineens makkelijk is. Een AI-uitrol is dus ook een goede reden om je rechtenstructuur op te ruimen.

### Kaartje 3 — Code-assistenten
Een **code-assistent** (bijvoorbeeld GitHub Copilot, of Claude Code) helpt bij programmeren: code voorstellen, fouten zoeken, bestanden aanpassen, soms commando's uitvoeren in je computer of ontwikkelomgeving.
Wat gaat er doorheen? De code die je opent, de vragen die je stelt, soms de uitvoer van commando's. Dat kan **geheimen** bevatten (wachtwoorden, API-sleutels) als die in bestanden staan.
Punten om te weten:
- Waar draait het: lokaal, of op een server van de aanbieder?
- Welke bestanden en commando's mag het zien en uitvoeren? Veel tools vragen **toestemming** per actie of laten je een lijst van toegestane acties instellen. Hoe ruimer, hoe riskanter (kaartje 5 van hoofdstuk 3).
- Wordt jouw code gebruikt om te trainen, en hoe lang wordt het bewaard? (Per aanbieder en per abonnement verschillend.)
- Bij **openbare code** (zoals open-source projecten) is vertrouwelijkheid minder een zorg; bij **bedrijfscode** wel.
Goede gewoonte: **geheimen niet in code**, een apart geheimenbeheer gebruiken, en de assistent geen bredere rechten geven dan de taak vraagt.

**Snap je het zo?** Waarom hoort een wachtwoord niet in een codebestand als je een code-assistent gebruikt? (Het bestand wordt gelezen en verwerkt; het kan zo bij de aanbieder terechtkomen of worden getoond.)
**Kies.** Goed: Het bestand kan bij de aanbieder terechtkomen | Fout: Het wachtwoord maakt de code trager | Code-assistenten slaan wachtwoorden altijd over | Het wachtwoord verandert dan vanzelf

### Kaartje 4 — Waar staan gegevens, en hoe lang?
Vier begrippen:
1. **Gegevenslocatie:** in welk land of welke regio worden gegevens verwerkt en opgeslagen? Dat is van belang voor Europese regels (AVG/GDPR). Sommige aanbieders bieden keuze voor een Europese regio, vaak voor zakelijke klanten.
2. **Bewaartermijn (retention):** hoe lang blijft een gesprek of bestand bewaard? Kan jij of een beheerder het verwijderen? Is er een korte vaste termijn voor veiligheidscontrole (bijvoorbeeld om misbruik op te sporen), en kan de organisatie dat inkorten? Dat verschilt per aanbieder, abonnement en instelling.
3. **Trainen op je gegevens:** worden jouw gesprekken gebruikt om modellen te verbeteren? Bij zakelijke varianten is dat vaak standaard uit, bij privévarianten verschilt het, en het is meestal een instelling.
4. **Verwerker en onderaannemers:** de aanbieder kan zelf weer andere bedrijven inschakelen (bijvoorbeeld een cloudbedrijf voor de computers). Die staan meestal in een lijst met **sub-verwerkers**.
Let op: **bewaren voor jou** (de geschiedenis die jij ziet) is iets anders dan **bewaren door de aanbieder** (logs, back-ups). "Verwijderd" wil niet altijd zeggen "meteen overal weg".

> **Ga dieper (gegevens buiten Europa):** veel AI-aanbieders zijn Amerikaans. Gegevens mogen onder de AVG alleen naar een land buiten de EU met passende waarborgen. Voor de VS is dat sinds 2023 meestal het *EU-US Data Privacy Framework* (een aanbieder moet zich daarvoor certificeren); het Gerecht van de EU liet dat kader in september 2025 overeind, maar er kan nog hoger beroep of een nieuwe rechtszaak volgen (de twee eerdere regelingen werden door het Hof vernietigd). Daarom bieden aanbieders voor zakelijke klanten vaak ook verwerking in een Europese regio aan. Check per aanbieder: gecertificeerd, of een andere waarborg (standaardcontractbepalingen)?

> **Ga dieper:** onder de AVG heeft de organisatie die de gegevens beheert (de **verwerkingsverantwoordelijke**) plichten, ook als een aanbieder het werk doet. Je kunt niet zeggen "de aanbieder regelt dat wel": je moet kunnen aantonen dat de afspraken er zijn. Daarom bestaat de DPA.

### Kaartje 5 — Wat is een verwerkersovereenkomst (DPA)?
Een **verwerkersovereenkomst** (Engels: *Data Processing Agreement*, DPA) is een afspraak tussen:
- de **verwerkingsverantwoordelijke**: de organisatie die bepaalt *waarvoor* persoonsgegevens worden gebruikt (jouw werkgever), en
- de **verwerker**: het bedrijf dat die gegevens in opdracht verwerkt (de AI-aanbieder, of een andere cloudaanbieder).
Daarin staat onder meer: wat de verwerker met de gegevens mag doen (alleen op instructie), beveiligingsmaatregelen, wie sub-verwerkers zijn, wat er bij een datalek gebeurt, hoe lang gegevens bewaard worden, en wat er gebeurt als het contract eindigt. Onder de Europese AVG is zo'n afspraak vereist als een organisatie persoonsgegevens door een andere partij laat verwerken.
**Waarom is "twee aanbieders zonder duidelijke afspraak" een aandachtspunt?** Stel dat een organisatie twee AI-diensten naast elkaar gebruikt (bijvoorbeeld een kantoor-assistent van aanbieder A en een code-assistent of chatomgeving van aanbieder B). Dan zijn er **twee** verwerkers met elk eigen voorwaarden. Vragen:
- Is er met beide een DPA en passen die bij het soort gegevens dat erin gaat?
- Weten medewerkers welke gegevens in welke tool wel en niet mogen?
- Als de ene AI de andere aanstuurt of gegevens doorgeeft (hoofdstuk 5), gaan gegevens dan van A naar B? Wie is dan verantwoordelijk, en staat dat in de afspraken?
- Wat is de bewaartermijn bij elk?
- Wie houdt overzicht (een register, een beheerder)?
Zonder duidelijke afspraak kunnen gegevens ongemerkt een route nemen waar niemand toestemming voor gaf. Dat betekent niet dat het verboden is: het betekent dat je het **moet weten en vastleggen**.

**Snap je het zo?** Wie is wie? Een bedrijf gebruikt een AI-aanbieder voor klantvragen. Welke is de verwerkingsverantwoordelijke en welke de verwerker? (Het bedrijf is verantwoordelijk; de AI-aanbieder is verwerker.)
**Kies.** Goed: Bedrijf: verantwoordelijke. AI-aanbieder: verwerker | Fout: AI-aanbieder: verantwoordelijke. Bedrijf: verwerker | Allebei verwerker, niemand verantwoordelijk | De klant is verwerker, het bedrijf niet

> **Ga dieper (de Europese AI-verordening):** naast de AVG is er de **AI Act** (EU, in werking sinds augustus 2024, gefaseerd van toepassing). Sinds 2 februari 2025 gelden een paar verboden toepassingen en regels over **AI-geletterdheid** (zorgen dat mensen die met AI werken weten wat ze doen); sinds augustus 2025 regels voor de makers van grote "algemene" modellen. De zwaarste regels (voor "hoog-risico"-toepassingen, zoals AI bij sollicitaties of kredietbeoordeling) zouden in augustus 2026 ingaan, maar zijn met het "digitale omnibus"-pakket uitgesteld: dat werd in juli 2026 wet (Verordening (EU) 2026/1744) en verschuift die regels naar december 2027 en augustus 2028. Het pakket wijzigde ook andere details; check bij twijfel de actuele tekst. Voor gewoon kantoorgebruik van een chat-assistent gaat het vooral om AVG-afspraken en verstandig, geïnformeerd gebruik.

### Kaartje 6 — Vragen voor je beheerder of aanbieder
Neem dit lijstje mee:
1. Welke AI-tools zijn goedgekeurd, voor welke soort gegevens?
2. Is er een DPA met elke aanbieder? Kan ik die inzien?
3. Waar worden gegevens verwerkt (land/regio)?
4. Hoe lang worden gesprekken bewaard? Kan dat korter?
5. Worden gegevens gebruikt om te trainen? Is dat uitgezet?
6. Welke koppelingen staan aan (mail, documenten, agenda)?
7. Wat doe ik bij een vermoeden van een lek of een fout?
8. Is er een overzicht van sub-verwerkers?
**Nogmaals:** de antwoorden zijn per organisatie verschillend en veranderen. Dit hoofdstuk geeft je de woorden; de beheerder of aanbieder geeft de feiten; een jurist geeft het advies.

## Oefenvragen

**V1 (meerkeuze)** Wat is een verwerkersovereenkomst (DPA)?
- A. Een afspraak tussen een organisatie en een verwerker over hoe persoonsgegevens worden behandeld ✅
- B. Een abonnement op een AI-dienst
- C. Een bewijs dat een AI-model veilig is
- D. Een handleiding van het model
💡 *Hint:* wie bepaalt waarvoor gegevens gebruikt worden en wie voert het uit?
*Uitleg:* A. B gaat over betalen. C: een DPA zegt niets over de modelkwaliteit. D is geen contract.

**V2 (meerkeuze)** Wat is de "verwerkingsverantwoordelijke"?
- A. De organisatie die bepaalt waarvoor de persoonsgegevens gebruikt worden ✅
- B. Het bedrijf dat de computers verhuurt
- C. De AI zelf
- D. De klant
💡 *Hint:* wie beslist het "waarom" van de gegevensverwerking?
*Uitleg:* A. B is vaak (sub-)verwerker. C: een AI is geen rechtspersoon. D: de klant is meestal de betrokkene (van wie de gegevens zijn).

**V3 (meerkeuze)** Waarom is "twee AI-aanbieders zonder duidelijke afspraak" een aandachtspunt?
- A. Gegevens kunnen een route nemen waar niemand toestemming voor gaf, en wie verantwoordelijk is blijft onduidelijk ✅
- B. Twee aanbieders is altijd verboden
- C. Het maakt de AI trager
- D. Het kost altijd meer
💡 *Hint:* wat moet je kunnen aantonen over elke partij die gegevens ziet?
*Uitleg:* A. B: niet verboden, wel te regelen. C en D: gaan over snelheid en kosten, niet over de afspraken.

**V4 (meerkeuze)** Welke bewering is het meest zorgvuldig?
- A. "Hoe lang gegevens bewaard worden verschilt per aanbieder en abonnement; check het bij de beheerder." ✅
- B. "Alle aanbieders bewaren alles precies 30 dagen."
- C. "Zakelijke abonnementen bewaren nooit iets."
- D. "Verwijderd is altijd meteen overal weg."
💡 *Hint:* een algemene regel die voor iedereen en altijd geldt: klopt dat vaak?
*Uitleg:* A. B, C en D zijn algemene stellingen die niet kloppen: termijnen verschillen, zakelijke varianten bewaren ook (vaak instelbaar), en back-ups of logs kunnen langer bestaan.

**V5 (meerkeuze)** Wat is een goede gewoonte met een code-assistent?
- A. Geen geheimen in code zetten en de assistent geen bredere rechten geven dan nodig ✅
- B. Alle wachtwoorden in een bestand zetten voor het gemak
- C. Alles toestaan zodat hij nooit vraagt
- D. Nooit controleren wat hij doet
💡 *Hint:* wat kan de assistent lezen, en wat mag hij uitvoeren?
*Uitleg:* A. B, C en D vergroten het risico op lekken en onbedoelde acties.

**V6 (meerkeuze)** Waarom is "even iets uit mijn werk in mijn privé-account plakken" riskant?
- A. Het valt buiten de zakelijke afspraken en de beheerder weet er niets van ✅
- B. Privé-accounts zijn altijd onveilig
- C. Het model wordt dan trager
- D. Het mag nooit, ook niet zonder gevoelige gegevens
💡 *Hint:* wiens afspraken gelden er in een privé-account?
*Uitleg:* A. B: te stellig; het gaat om de afspraken, niet om "onveilig". C: onzin. D: niet-gevoelige, niet-werkgerelateerde dingen zijn prima.

**V7 (invul)** De afkorting DPA staat voor Data ______ Agreement (Engels woord).
Antwoord: *Processing*.
💡 *Hint:* verwerken in het Engels.
*Uitleg:* Data Processing Agreement = verwerkersovereenkomst.

**V8 (invul)** Hoe lang gesprekken bewaard blijven noemen we de ______ (Nederlands woord, bewaar…).
Antwoord: *bewaartermijn*.
💡 *Hint:* een periode in dagen of maanden.
*Uitleg:* de bewaartermijn (retention). Die verschilt per aanbieder, abonnement en instelling.

**V9 (meerkeuze)** Je verwijdert een gesprek uit je chatgeschiedenis. Wat is de zorgvuldigste conclusie?
- A. Het is uit jouw lijst, maar de aanbieder kan het nog een tijd bewaren (logs, back-ups) ✅
- B. Het is meteen en overal volledig verdwenen
- C. Het is nooit opgeslagen geweest
- D. Het wordt nu juist gebruikt om te trainen
💡 *Hint:* kaartje 4: bewaren voor jou en bewaren door de aanbieder zijn twee dingen.
*Uitleg:* A. "Verwijderd" wil niet altijd zeggen "meteen overal weg"; hoe lang het nog bewaard blijft verschilt per aanbieder en abonnement. B en C: dat weet je niet zonder de voorwaarden te lezen. D: verwijderen zet geen training aan.

**V10 (meerkeuze)** Een AI-aanbieder huurt zijn computers bij een groot cloudbedrijf. Hoe heet dat cloudbedrijf in de afspraken?
- A. Een sub-verwerker ✅
- B. De verwerkingsverantwoordelijke
- C. De beheerder
- D. Een sub-verantwoordelijke
💡 *Hint:* kaartje 4, begrip 4: de aanbieder schakelt zelf weer anderen in.
*Uitleg:* A. Sub-verwerkers staan meestal in een lijst bij de aanbieder. B: dat is de organisatie die bepaalt waarvoor de gegevens worden gebruikt. C: de beheerder regelt de instellingen binnen de organisatie. D: dat begrip bestaat niet.

**V11 (meerkeuze)** In een zakelijke AI-omgeving is de AI gekoppeld aan de documenten van het bedrijf. Wat hoort de AI te kunnen zien?
- A. Alleen wat jij zelf ook al mag zien ✅
- B. Alle documenten van het hele bedrijf
- C. Alleen documenten die openbaar op internet staan
- D. Niets, koppelingen bestaan niet
💡 *Hint:* kaartje 2: binnen welke rechten werkt een koppeling?
*Uitleg:* A. Zo hoort het te werken: de AI mag niet méér zien dan jij. B: dan kun je via de AI bij dingen waar je zelf geen toegang toe hebt. C en D kloppen niet met hoe koppelingen werken.

**V12 (meerkeuze)** Waarom is "gegevenslocatie" belangrijk voor een Europese organisatie?
- A. Voor de Europese privacyregels (AVG) maakt het uit in welk land gegevens verwerkt worden ✅
- B. Gegevens in Europa kunnen nooit lekken
- C. Modellen in Europa zijn altijd slimmer
- D. Het bepaalt alleen hoe snel de AI antwoordt
💡 *Hint:* kaartje 4, begrip 1: welke regels gelden er?
*Uitleg:* A. Daarom bieden sommige aanbieders een Europese regio aan, vaak voor zakelijke klanten. B: lekken kan overal. C: de plek zegt niets over hoe goed het model is. D: snelheid kan meespelen, maar is niet de reden.

**V13 (meerkeuze)** Bij welke code maakt het minder uit dat een code-assistent hem leest?
- A. Openbare open-source code die al op internet staat ✅
- B. Bedrijfscode met wachtwoorden erin
- C. Een configuratiebestand met API-sleutels
- D. Code van een klant onder geheimhouding
💡 *Hint:* kaartje 3: wanneer is vertrouwelijkheid minder een zorg?
*Uitleg:* A. Wat al openbaar is, kan niet meer uitlekken. B en C: geheimen horen sowieso niet in code. D: geheimhouding betekent dat het binnen de afspraken moet blijven.

**V14 (meerkeuze)** Een collega wil weten of een nieuwe AI-tool gebruikt mag worden voor klantgegevens. Bij wie hoort welk deel van het antwoord?
- A. Beheerder of aanbieder: de feiten; een jurist: het advies ✅
- B. De AI-tool zelf kan dat het beste beoordelen
- C. Iedereen beslist dat voor zichzelf
- D. De aanbieder beslist dat, de organisatie heeft er niets over te zeggen
💡 *Hint:* lees de laatste zin van kaartje 6 nog eens.
*Uitleg:* A. Deze cursus geeft de woorden; de beheerder of aanbieder geeft de feiten; een jurist geeft het advies. B: een AI kent jullie afspraken niet. C: dan houdt niemand overzicht. D: de organisatie is juist verwerkingsverantwoordelijke en bepaalt.

## Spel-ideeën
1. **Welke tool, welke data?** Sleepspel: kaartjes met soorten gegevens (publieke tekst, interne notitie, klantgegevens, wachtwoord) naar "privé-chat", "goedgekeurde zakelijke AI", "nergens in AI". Altijd met de toevoeging "afhankelijk van jullie afspraken".
2. **Wie is wie?** Matchen: verwerkingsverantwoordelijke, verwerker, sub-verwerker, betrokkene aan korte situaties.

## Eindcheck ("berg")
- Doel 1: V6 + *Wat is het verschil privé/zakelijk?*
- Doel 2: V5 + *Wat kan een code-assistent zien?*
- Doel 3: V4, V8 + *Wat is een sub-verwerker?*
- Doel 4: V1, V2, V3, V7
- Doel 5: *Welke vraag stel je aan je beheerder?* (kies uit lijst van kaartje 6)

*Bronnen / stand (review 5 dec 2026):* algemene begrippen uit de AVG/GDPR (Europese verordening); AI-verordening (EU) 2024/1689 en de wijziging via de "Digital Omnibus on AI" (Verordening (EU) 2026/1744, in werking 27 juli 2026); EU-US Data Privacy Framework (2023) en de uitspraak van het Gerecht van de EU (sept 2025); de actuele voorwaarden per aanbieder staan op hun eigen "trust"- en privacy-pagina's en wijzigen vaak. Voor dit hoofdstuk zijn bewust géén specifieke termijnen of instellingen van aanbieders genoemd: **die moet de lezer op de dag zelf opzoeken.** Dit is geen juridisch advies.
