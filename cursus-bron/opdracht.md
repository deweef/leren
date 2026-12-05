# Opdracht: cursus Quantum & AI (voor de Leerhoek)

Dit is de gedeelde opdracht voor twee onderzoeks-agenten (een **quantum-agent** en een
**AI-agent**) en voor de **Leerhoek-bouwer**. De agenten schrijven lesstof als bronmarkdown
in deze map; de Leerhoek-chat bouwt daar de pagina's uit, in het vaste format van dit repo.

## Voor wie en waarom
- Hoofdpubliek: een volwassen zelfstudent (hierna "de lezer"), geïnteresseerd maar zonder
  voorkennis van quantum of de techniek achter AI.
- Ook te bekijken door twee tieners, Ben (havo 4) en Dana (vwo 3). Ze mogen zelf kiezen of ze
  hem doen. Houd de basislaag dus begrijpelijk voor een slimme 15-16-jarige.
- Doel: snappen wat er speelt, en nieuws (zoals een koersdaling na een quantum-bericht) zelf
  kunnen plaatsen. Geen beleggingsadvies, geen koopsignalen.

## Niveau: twee lagen
- **Basislaag "slimme beginner":** gewone taal, beeldende voorbeelden, niets valt uit de lucht.
- **Verdiepingslaag "Ga dieper":** per uitlegkaart een uitklapbaar blok voor wie meer wil
  (meer wiskunde, meer techniek, nuance). De lezer bepaalt zelf het tempo en de diepte.
- Bouw elk hoofdstuk zo dat je het prima kunt doen met alleen de basislaag.

## Privacy (BELANGRIJK — dit repo staat openbaar op internet)
- Nooit echte bedragen, namen, rekeningnummers, adressen, contract- of ordergegevens.
- Voorbeelden algemeen en anoniem houden: "stel je gebruikt twee AI-assistenten naast elkaar",
  niet "bij ons bedrijf". De situatie mag herkenbaar zijn voor de lezer, maar een buitenstaander
  mag er niets persoonlijks uit kunnen afleiden.
- Bij twijfel: algemener maken.

## Actualiteit en bronnen
- AI en quantum veranderen snel. De modelkennis loopt tot begin 2026: **zoek recente
  ontwikkelingen op via internet** (eind 2026) en dateer elke claim ("stand eind 2026").
- Scheid feit van schatting en van mening. Benoem onzekerheid eerlijk (bv. tijdlijnen).
- Noem een bron bij harde cijfers. Geen giswerk als feit presenteren.

## Werkwijze per agent
1. Lees eerst `/home/user/leren/CLAUDE.md` en één voorbeeldpagina (`engels-u45.html` of
   `biologie-t3.html`) om het Leerhoek-format te begrijpen (leerroute, leerpad, oefenronde met
   de 💡-knop "Hoe pak ik dit aan?", spelletjes, de "berg" als eindcheck).
2. Schrijf per hoofdstuk één bronbestand: `cursus-bron/quantum/<nr>-<naam>.md` of
   `cursus-bron/ai/<nr>-<naam>.md`.
3. Begin elk bestand met een **bouw-kop** voor de Leerhoek:
   ```
   # BOUW: paginanaam = quantum-h1.html | titel = "Quantum: bits en qubits"
   # Korte omschrijving van de pagina in één zin.
   ```
4. Commit en push per afgerond hoofdstuk (klein en vaak), zodat werk niet verloren gaat.
5. Werk je eigen deel af; kom niet aan het deel van de andere agent.

## Inhoud per bronbestand (zo kan de Leerhoek bouwen)
- **Leerdoelen:** 3-5 punten "na dit hoofdstuk kun je…".
- **Leerpad:** korte uitlegkaartjes in stappen, elk met een beeld of voorbeeld, een
  "snap je het zo?"-check, en waar nuttig een "Ga dieper"-blok.
- **Oefenvragen:** meerkeuze én invul. Per vraag een 💡-aanpak-hint (de denkstap, nóóit het
  antwoord) en ná het antwoord uitleg, inclusief waarom de foute opties fout zijn.
- **Spel-ideeën:** 1-2 korte ideeën om het in te slijpen (bv. sorteren, matchen).
- **Eindcheck ("berg"):** een setje waarin alle doelen één keer langskomen.

## Deel A — Quantum (quantum-agent)
1. Bits en qubits: superpositie en verstrengeling, waarom het zo moeilijk te bouwen is.
2. De twee recepten: Shor en Grover, wat ze wél en niet kunnen.
3. De race: wie bouwt eraan (Google, IBM, IonQ, Quantinuum, China…), hoe ver, welke tijdlijnen.
4. Bedreiging voor crypto en banken: welke versleuteling, hoeveel ligt "open", waarom
   repareren traag is.
5. De verdediging: quantumbestendige encryptie (NIST 2024), "nu oogsten, later ontcijferen".
6. Markt en moraal: stille/verloren munten — van wie zijn ze, mag je ze pakken, waarom is er
   geen eerlijke route naar binnen; hoe reageert een markt op zulk nieuws.
7. Quantum × AI: hoe AI quantum helpt (algoritmes, foutcorrectie) en andersom.

## Deel B — AI (AI-agent)
1. Wat een taalmodel is, in gewone taal (voorspellen, trainen, "hallucineren").
2. De spelers en hun verschillen: Claude, ChatGPT, Gemini, Grok, Copilot — sterktes, eigenaar,
   waar ze goed in zijn. Wees eerlijk en evenwichtig; deze cursus wordt met Claude gemaakt, dus
   geef concurrenten een faire behandeling en benoem dat belang.
3. Veiligheid en beveiliging: wat gaat er mis (verkeerde info, misbruik, lekken) en hoe
   bescherm je je.
4. Jouw eigen omgeving (algemeen gehouden): wat kan wél en niet in een zakelijke AI-omgeving en
   in een code-assistent; waar staan gegevens en hoe lang; wat is een verwerkersovereenkomst
   (DPA) en waarom is "twee aanbieders zonder duidelijke afspraak" een aandachtspunt. Zeg er
   duidelijk bij: de echte status check je bij de aanbieder/beheerder; dit hoofdstuk legt de
   begrippen uit, het is geen juridisch advies.
5. Twee AI's laten samenwerken: één laten maken, de ander kritisch laten reviewen; en het idee
   van een AI die een browser bestuurt om een andere AI (bv. een office-assistent) te
   bedienen — kansen én risico's (toegang, toestemming, data).
6. Quantum × AI en "bubbel of niet": de analytische bril (waarderingen, kringfinanciering,
   uitgaven vs. omzet, echt gebruik), met de vergelijking met de internetzeepbel rond 2000.
   Geen advies; leer de lezer zelf wegen.

## Attributie voor commits
Sluit commitberichten af met:
```
Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MdjaQNtPazGtYtqkLJ75hr
```
