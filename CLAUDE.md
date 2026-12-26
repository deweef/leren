# Leerhoek – instructies voor Claude Code

## Wat dit is
Een oefensite voor Ben en Dana (havo/vwo), gehost via GitHub Pages op https://deweef.github.io/leren/.
Doel: leren makkelijker en leuker maken. Alles in het Nederlands, kort en vriendelijk. Marcel (de ouder)
bouwt het samen met Claude; hij wil ook zelf kunnen meeleren (scheikunde: hij begon met 0 voorkennis).

- `index.html`: wachtwoord (SHA-256 in `H`, alleen een drempel: de repo is openbaar), daarna "Wie ben jij?"
  (`leren-wie` = `ben`, `dana`, `marcel`, `anja` of `gast`) en per persoon eerst de **vakken** (kaarten gebundeld op de vaknaam vóór ' · ' in de titel, zoals ‘Scheikunde · H1 …’;
  tik = alleen de opdrachten van dat vak, met ‹ Alle vakken; laatst geopende vak in `sessionStorage['leren-vak-<wie>']`; bij Marcel/Anja (Ben en Dana onder elkaar) verbergt een open vak het blok van de ander, klasse `vakdicht`). Nieuwe opdracht: kaart in de juiste
  `<section data-who>` met titel ‘Vak · onderwerp’, dan komt hij vanzelf onder het goede vak. Marcel en Anja zien
  alles en zitten achter een pincode (SHA-256 in `PIN`, drempel). "Ik ben een vriend(in)" = gast: naam + klas in
  `leren-gast` ({naam, klas: 'havo4' = vakken van Ben, 'vwo3' = vakken van Dana}). Het oude `alle` (Ouder) wordt
  overal één keer `marcel`, met de opslag `@alle` → `@marcel` (`wie()` in index.html, `lerenWie()` in leerlog.js). Elke vakpagina stuurt
  zonder `leren-ok` terug naar `index.html`.
- Elk vak is één los HTML-bestand (geen build, geen CDN behalve Google Fonts), met voortgang in localStorage:
  `engels.html` (Ben, `unit3-trainer-v1`), `biologie.html` (Ben, `bio-thema1-v1`), `wiskunde.html` (Ben, H2
  statistiek, `wis-h2-v1`), `scheikunde-h1.html` (H1 chemisch rekenen, `chem-h1-v1`), `scheikunde.html` (H2
  bindingen, `chem-h2-v1`), `duits.html` (Ben, Duits op 5 havo-niveau: Briefhelfer, `duits-brief-v1`), `nederlands.html` (Ben, Taalverzorging, `ned-taal-v1`), `nlt.html` (Ben, NLT Forensisch onderzoek, `nlt-foren-v1`), `natuurkunde.html` (Dana, Newton 3 vwo H1 Elektrische apparaten, `nat-h1-v1`), `geschiedenis.html` (Dana, Geschiedeniswerkplaats 3 vwo H1-H2, `gesch-h12-v1`), Frans voor Dana: `frans.html`, `frans-copilot.html`, `frans-combi.html`,
  `frans-spel.html` (spelletjes), `frans-5.html` (versie 5, zie onder).
- **Voortgang per persoon**: `leerlog.js` (eerste script in de head van elke vakpagina) zet stil `@<wie>` achter elke
  localStorage-sleutel behalve `leren-*` (`chem-h1-v1@ben`, `@dana`, `@marcel`, `@anja`, `@gast-<naam>`), zodat iedereen op hetzelfde apparaat
  eigen voortgang heeft. Pagina's gebruiken gewoon hun KEY (alleen `getItem`/`setItem`/`removeItem`; ga niet zelf door
  `localStorage.key(i)` lopen). Oude sleutels zonder `@` (van vóór de splitsing) krijgen Ben, Dana en Marcel één keer als
  beginstand (Anja en gasten beginnen leeg); wissen kan per persoon via "Zo pak je het aan" → Voortgang wissen.
- **Synchroniseren tussen apparaten** (ook in `leerlog.js`; niet voor gasten, en gasten komen ook niet in het logboek):
  online als `v2-<sleutel>` (tabblad 'Leerhoek opslag'; oudere regels zonder `v2-` tellen niet). Tijdstempels in
  `leren-tijd2@<wie>`: een **echte wijziging** (na het ophalen én na een tik/toets, `aangeraakt`) krijgt `Date.now()`; wat
  de pagina zelf bij het openen opslaat telt niet als echt. Een stand die nog nooit gesynchroniseerd is krijgt als tijd
  `1 + score` (`score`: opgaven, XP/10, leerpaden, reeksen `tr`, oefenrondes `pr`, toetsen, bergkampen `klim.m`,
  woordniveaus `.l`), dus de eerste keer wint de meeste voortgang en daarna altijd een echte wijziging. Het script bewaart
  per sleutel alleen een hogere tijd. Bij openen: `?actie=stand&naam=..` (pagina tot max. 3 s half doorzichtig en niet aan
  te raken, `html.leren-laden`), nieuwere standen overnemen (vergelijk met `tijd0` = vóór het openen) en één keer herladen;
  wat online ontbreekt of ouder is gaat meteen mee (niet pas bij weggaan: `sendBeacon` mag maar ~64 kB).
  Google antwoordt vaak pas na 2-10 s: een laat antwoord wordt nog verwerkt (versturen altijd; overnemen alleen als er
  nog niets aangeraakt is). Na overnemen is de oude pagina `bevroren` (mag niets meer opslaan) tot het herladen, anders
  overschrijft zijn laatste `save()` de nieuwe stand. **Sinds 8 dec** (Bens Engels zakte van ± 24 naar 10%: een Chromebook/telefoon met een oude stand
  tikte vóór Google antwoordde, kreeg `Date.now()` en overschreef de nieuwe online stand): er wordt **niets verstuurd vóór het antwoord binnen is**
  (`opgehaald`), een nieuwere online stand wint **altijd**, ook als het antwoord laat komt (een paar tikken kwijt is beter), en een tabblad dat ≥ 60 s
  op de achtergrond stond haalt bij terugkomen eerst opnieuw op (vergelijkt met `tijd` van dat moment, versturen staat zolang stil).
  `window.lerenEcht()` = de pagina meldt zelf een echte wijziging (gebruikt door het herstel in Engels). Marcel/Anja hebben op index.html "Synchronisatie controleren"
  (`#synk`): antwoordtijd, wat er online staat en wat er op het apparaat staat.
- Het leerlogboek zet in de stand ook `afgerond: 0, 1.1, ...` (delen van `ROUTE` waarvan alle stappen met gewicht
  gehaald zijn, via `rDone`) en in "wat gedaan" `deel X afgerond ✓`.
- `sw.js`: service worker (eerst netwerk, anders bewaarde kopie). **Hoog `leerhoek-vN` op bij elke wijziging.**
- Elke pagina begint zijn `<style>` met `*{touch-action:manipulation}`: anders zoomt de iPad in bij twee keer snel
  tikken. Tekenvlakken e.d. houden hun eigen `touch-action:none` (specifieker).
- `rekenmachine.js` (in de head van scheikunde-h1, scheikunde, wiskunde en natuurkunde, `defer`): zet bij elke vraag met een
  invulvak (`#nf`/`#ni`) een knop 🧮 met een rekenmachientje (×10ˣ, x², haakjes; "→ antwoord" zet de uitkomst in het vak).
  Werkt vanzelf via een MutationObserver; open/dicht blijft gelijk tussen vragen. Op een laptop (`pointer:fine`) kun je ook **typen** in het
  bovenste regeltje `.rk-som` (een input; * / x : ^ mogen ook, Enter = uitrekenen, Esc = wissen; Bens wens); op iPad/telefoon `inputmode=none`, dus geen
  schermtoetsenbord. Typen werkt ook zonder focus: `toets()` vangt cijfers/tekens op zolang de rekenmachine open is en je niet in een ander
  vakje staat (Bens Dell met aanraakscherm telde niet als laptop). Script staat als `rekenmachine.js?v=N` in de pagina's: hoog N op bij een wijziging. Nieuwe pagina met invulvragen: script erbij zetten.
- "‹ Alle vakken" staat bovenaan het hoofdmenu (`<main id="home">`) van elk vak, niet zwevend: tijdens een spel
  ga je met Stoppen/Terug linksboven eerst naar het menu.

## Opbouw van een vakpagina (scheikunde, wiskunde)
`SECS` (paragrafen), `TH` (theorie per onderwerp), `LP` (leerpad: kaartjes `[titel, html, [vraag, goed,
'fout|fout', uitleg]?]`), `MC` (meerkeuze), `GENS` (sommengeneratoren, `SECGENS` per paragraaf), spellen, en de
schermen `show('home'|'play')`, `goHome()`, `ask()`, `practice(sec)` (oefenronde), `trainer(k)` (snel oefenen),
`toets()` (proeftoets, cijfer in `S.best`).

## Vaste onderdelen (zo doen we het overal)
- **Leerroute** (`ROUTE`, kaart bovenaan in `#lpbox`, `routeScreen()`): één logische volgorde voor iemand zonder
  voorkennis. Per paragraaf: leerpad → direct het spel of snel-oefenen over precies dat stukje → oefenronde →
  het kamp van de berg als eindcheck. Stap = `[id, deel, titel, waarom nu, gewicht, type, arg, doel]`.
  **De gewichten tellen op tot precies 100** (dat is het %). Een stap telt pas als het doel gehaald is
  (bijv. oefenronde 80% in één keer goed, snel oefenen 5 op rij, proeftoets een 7). Vanuit de route gestart
  (`RT.on`) gaat `goHome()` terug naar de route, met "Gehaald: … +x%". `window.leerVoortgang` geeft het % door
  aan het leerlogboek.
- **Berg** (`klimHome`, `KCAMPS`, `KGEN`): alle vragen van het hoofdstuk, één kamp per paragraaf, 100% = alles
  één keer goed. Wiskunde: Statistiekberg, scheikunde H1: Molberg, H2: Bindingsberg, biologie: Celberg (eigen
  versie: kennisvragen en begrippen als meerkeuze, 7 kampen), Engels: Woordenberg (alle woorden, kamp per blok
  van 3 bladzijden, `S.klim.m[woord]`). Engels heeft een woordjespad (`ROUTE` per blok: inprenten, spelletje, kamp). Elk vak met een route
  eindigt met een berg (kampen in de route na de oefenronde). Klassenaam `bkamp` (niet `kc`: dat is de
  Kolommentabel in H1).
- **Nalezen** na een oefenronde: `LEES` koppelt `th`/`gen` aan leerpad-kaartjes; de knop "Nalezen" toont alleen
  die kaartjes (`leesStart`, `G.sel`), daarna "Nog een oefenronde". Nieuwe kaartjes of vragen: houd `LEES` bij.
- **Samenvatting voor de toets** (`samenvatting()`, inhoud in `SAMENV()`): leespagina zonder vragen, met inleiding
  (waar gaat het over) en per paragraaf "Hier leer je" + kernpunten. Knop `#samen` bij Toets; laatste routestap
  `samen` met gewicht 0 (telt niet mee voor het %). Biologie en Frans hebben een eigen Samenvatting
  (`sumView`), ook met een inleiding bovenaan. Leerpad-eindscherm (`lpKlaar`): "Kijk hier nog even naar" toont
  alleen dat ene kaartje (`G.sel===2`) en gaat dan terug naar het eindscherm (✓ bij nagekeken kaartjes).
- **Uitleg voor beginners**: Marcel leert scheikunde zonder voorkennis. Leerpad 0 (H1) begint daarom met "Wat is een
  atoom?" en "Atoom, molecuul en stof" (Lego: atoom = steentje, molecuul = bouwwerkje, stof = bak vol dezelfde),
  leerpad 1.1 heeft "Molecuulmassa: tel de steentjes op". Plaatjes zijn inline SVG met de helpers `zoomFig()`,
  `legoFig()`, `elementFig()`, `massaFig()`, `steen()`, `h2o()` (scheikunde-h1.html). In 1.2-1.4 hangen plaatjes
  aan bestaande kaartjes via `voegToe(sec, titel, fig)` (`figDozijn`, `figWeeg`, `figDicht`, `figTaart`, `figPpm`,
  `figMolair`, `figBehoud`, `figTosti`; klasse `.lpfig`). De mol is een **telwoord, net als een dozijn** (niet "de mol is
  een dozijn"); kaartje "De mol: een telwoord, net als een dozijn" (titel komt ook voor in `legBij`, `voegToe`, `naKaart`
  en `LEES`: wijzig alle vijf samen). Voorbeeldkaartjes met goud in 1.2 ("Voorbeeld: goud tellen",
  "Voorbeeld: de gouden ketting", `figKetting`): gram → mol → atomen, en de notatie 12,04·10²³ = 1,204·10²⁴. "Van gram naar mol" (CO₂, 33 g) doet alle drie de stappen: M uitrekenen (12,01 + 2 × 16,00), gram → mol, mol → moleculen, met "De n is de brug" (n zit in m = n × M én N = n × N_A) en "Moleculen of atomen?" (tel de deeltjes waar de stof uit bestaat). Leerpad 1.2 eindigt met "De drie formules op een rij" (N = n × N_A, m = n × M, ρ = m ÷ V; tabel `.frm`; ze haken in elkaar via n en m = het rekenschema). Ook 1.3 ("De formules van 1.3 op een rij": massa%, ppm, molariteit; `.frm.lang`) en 1.4 ("Alles samen: het stappenplan met formules") eindigen zo. Regel: elk voorbeeld laat zien waar de molaire massa vandaan komt (atoommassa's optellen), niets valt uit de lucht. "Gehaltes" legt ppm/ppb uit (parts per million/billion, 10⁶ = 1&#8239;000&#8239;000) met het lood-voorbeeld, "Ppm in de klas" waarom 1 ppm gas = 1 mL per m³. Grote getallen met smalle vaste spaties (`&#8239;`), anders breken ze over de regel. Reacties in bouwsteentjes: `reactieSteen({r:[[formule, coëf], ...], p:[formule, coëf]})` (steentjes per atoom, `STEENKL`-kleuren, telt links/rechts na); kaartje "Getal vóór of getal onderaan?" (coëfficiënt vs index, 3 Mg + N₂: verhouding 3 : 1) en in de Reactiekeuken bij een fout antwoord. Reactiekeuken: de stof in ondermaat gaat altijd precies op. Formules en N_A instampen: de **Formuleblitz**
  (`BLITZ.form`), ook als routestap in 1.2. Formules moet je kennen; N_A staat in Binas (tabel 7) maar is handig om
  te weten. Onder elke formule staat "Wat betekent wat?" (`leg(keys)`, `SYM`: symbool,
  betekenis, eenheid), op de theorie (`TH.*.h`) en via `legBij` op leerpad-kaartjes. Stel bij een vraag van Marcel
  over de stof eerst vast of het al ergens uitgelegd staat; ontbreekt het, stel dan een kaartje voor.
- **Hintknop** (scheikunde-h1, ook scheikunde.html H2 met `HINT[th]` per theorie-onderwerp; generatoren via `GENS[k].th`): onder elke vraag "💡 Hoe pak ik dit aan?" (`hintVan(q)` = `q.hint` of anders `HINT[q.th]`): de aanpak,
  nooit het antwoord. Niet in de proeftoets; verdwijnt na nakijken. Nieuwe generator of theorie-onderwerp: geef een `hint` mee of vul `HINT` aan.
- **Kleuren op het hoofdscherm** (alle vakken met een route): **donker** (`mode main`) alleen voor de kaart van de
  leerroute; **wit** = nog te doen; **groen met "✓ gehaald"** (klasse `gehaald`) = gehaald volgens hetzelfde doel als
  in de route. `GEHAALD()` per pagina (helpers `stp`, `alleKlaar`, `zetG`), aangeroepen via `markeer` vanuit
  `routeBox`. Nieuwe knop op het hoofdscherm? Zet hem in `GEHAALD()`, en geef hem geen `main`.
- Opgeslagen voor de route: `S.tr[gen]` (beste reeks), `S.pr[sec]` (beste oefenronde, fractie), `S.flits`.
- **Frans versie 5** (`frans-5.html`): kopie van de combi (zelfde opslag `frans-ch1-combi`) met woordjespad en
  blok Spelletjes. Spelletjes openen `frans-spel.html#v5=<spel>&set=<pagina's>`; die gaat daarna terug naar
  `frans-5.html` (via `sessionStorage['v5-rt']` weer naar het pad). "Gekend" = niveau ≥ 3 in de combi (`S.w[id]`)
  óf in de spelletjes (`frans-spel-v1`, `S.w[Franse tekst]`). Wijzig je de combi, kijk of versie 5 mee moet.

- **Engels Unit 4 & 5** (`engels-u45.html`, Ben, `engels-u45-v1`; toets wo 9 dec): kopie van de engine van `engels.html` (woordjespad, Woordenberg, Blitz,
  Schiettent, Vliegroute, Stroomdraad) met nieuwe data. Toetsstof volgens de opgave: **Word lists Unit 4 en 5 (incl. Word Stores)** + grammatica articles,
  4 manieren van toekomst (+ shall bij aanbod, present simple na if/when), future continuous/perfect, question tags, defining/non-defining relative clauses.
  Bron: Focus on the Wider World havo 4, scans OneDrive `Leren/Engels` (SB-woordenlijsten blz 57 en 71, alleen Engels: NL is eigen vertaling). Alleen woorden uit
  die woordenlijsten (+ `tasty` uit Word Store 4B); **niets uit werkboek-glossaries, Speaking Bank of teksten** (Ben: "dit moesten we niet leren"). Grammatica volgt
  wat de school behandelt (SB Grammar Reference, werkbladen): geen articles bij maaltijden/sport/instrumenten, geen tags met nobody/everything, geen `when`/`which`
  voor een hele zin. Woorden per stukje van ~20 (`PLAB`: § 4.1a …), `GITEMS` 141 zinnen (ook Verbeter-/Combineer-items) met `mc` voor kies-vragen (q mag HTML bevatten), `GTOP` met `hint`
  (💡-uitklapper onder elke grammaticavraag, weg na nakijken). **Proeftoets** `toets()` (20 grammatica + 10 woorden, cijfer in `S.toets`, routestap 9%). Na een controle door een aparte agent (dec): elke werkwoordsvorm helemaal in het gat (niet 'It ___ rain. (rain)'), geen 'had better', items met maar één goed antwoord; woorden met dezelfde betekenis via `ALT` (broad/wide, crispy/crunchy). **Tijdsinschatting** (`RMIN` minuten per staptype: inprenten 20, spelletje 10, kamp 10, grammatica 20, proeftoets 25, lastig 10, samenvatting 10; ruim, Marcels wens) +
  `planTekst()` = alleen de tijd voor het stuk waar je nu bent (blok = inprenten + spelletje + kamp, ± 40 min; anders de stap) op de routekaart en het
  routescherm, ± min per stap. **Geen totaal en geen ‘per dag’** (Marcel: ‘vandaag 2,5 uur’ demotiveert). **Procenten naar rato** (`rPct`: elke stap telt gewicht × min(1, waarde/doel), afgerond; 100 pas als alles gehaald; routescherm ‘Goed bezig: +x%’ via `RT.p0`; Ben kreeg eerst pas procenten bij een hele stap). **Het % zakt niet** door een fout bij inprenten (woord gaat een niveau omlaag): per stap telt het beste ooit (`S.rb`). **Sneller procenten** (8 dec, Ben: ‘zo langzaam’): inprenten klaar bij 0,4 (was 0,5; ± 4 van de 5 woorden één keer goed), spelletje bij 60% gekend (was 80%; Lastige woorden blijft 80%), RMIN inprenten 15; na een inprent-rondje ‘+x% erbij in de leerroute’ (`PCT0` = % bij binnenkomen in `#play`, gezet in `show`). Eenmalig herstel `herstel24()` voor Ben (8 dec, `S.herstel24`): blok 1-2 helemaal en blok 3 inprenten + spelletje weer gekend, alleen als hij onder 20% staat; verlaagt niets. **Voorlezen aan/uit** (`#stemSeg` onder Richting, `S.stem` 0 = uit, per persoon; Bens wens): `speak(t)` zwijgt dan, een tik op een 🔊-knop (`data-say` → `speak(t,1)`) spreekt wel. Brondata en
  bouwscript stonden in de scratchpad (`en45/build.py`): wijzig voortaan direct in de html.
- **Natuurkunde H1** (`natuurkunde.html`, Dana, Newton 3 vwo deel A): zelfde opbouw als wiskunde (SECS 1.2-1.5, `GENS`, `MC` met
  theorie-sleutel als 6e veld voor `LEES`, `LP`, `ROUTE`). Toetsstof volgens Marcel: § 1.1 t/m 1.5 plus de **verdieping van 1.2, 1.4 en 1.5**
  (rendementsformule; super-/halfgeleiders en R = ρ·l/A; combinatieschakelingen en wetenschappelijke notatie). § 1.1 Starten zit in het eerste
  kaartje van 1.2, § 1.6 Veiligheid hoort er niet bij. "De tabel van 1.4 hoeft ze niet te leren": geef ρ-waarden altijd in de vraag, vraag nooit
  naar de weerstanden uit de apparatentabel; bij kleurcodevragen staat de kleurentabel erbij (`kleurTabel()`). Uitleg per paragraaf = alle
  leerpad-kaartjes onder elkaar (geen aparte `UITLEG`). Schakelschema's met `kring(spec, sw, opt)` (batterij links, `rail` = onderdelen vóór de
  splitsing, `br` = takken; 'LA' lampje, 'S1' schakelaar, 'A'/'V'/'?' meters, 'R1' weerstand) en `stroom()` (welke lampjes branden, kortsluiting).
  Spellen: **Lampjespuzzel** (`LAMP`, `S.lampj`, routestap type `lamp`), blitzes `BLITZ` (form, kleur, voor; `S.blitz`, type `blitz`) en de berg
  is hier **Beklim de hoogspanningsmast** (`KCAMPS` 4 verdiepingen, `KTOP` 60 m). De berg bewaart per som alleen een zaadje (`seeded`, `RNG`),
  niet de som zelf, want de sommen bevatten plaatjes. Toets waarschijnlijk wo 28 oktober (proefwerkweek).
- **Geschiedenis H1-H2** (`geschiedenis.html`, Dana, Geschiedeniswerkplaats 3 vwo, Noordhoff): toetsstof 1.2, 1.3, 1.4, 2.1, 2.2 (1.1, 1.5 en 2.3-2.5
  niet). Geen leerpad maar een **verhaal met twee stemmen** (`POD[sec]` = 3 delen, regels `['E'|'D', tekst]`: Eva en Daan, met checkvragen `q`):
  luisteren via `speechSynthesis` (`stemmen()` kiest een Nederlandse vrouwen- en mannenstem, anders één stem op twee toonhoogtes; `TEMPO` =
  langzaam t/m sneller, `S.tempo`; gedownloade iPad-stemmen (voiceURI met premium/enhanced) gaan voor, `stemKw`; "Stemmen kiezen" in de speler
  bewaart een eigen keuze per apparaat in `leren-stem` (niet per persoon, niet gesynchroniseerd; `een` = voiceURI voor **één voorlezer**: alles met
  dezelfde stem en toonhoogte, knoppen 👥 Twee stemmen / 👤 Eén voorlezer, Dana's wens); zin voor zin met `spreek()`, gemarkeerd met `.z.nu`; `stilte()` stopt, ook in `show()`) of lezen (`S.podMode`).
  **Alles achter elkaar**: `podAlles(parts, titel)` (zelfde speler en stemkeuze, kopjes per deel `.vkop`, geen checkvragen, telt niet als gehaald):
  knop `#alles` op het hoofdscherm (alle 15 delen) en `#palles` in het paragraafmenu (3 delen).
  De letterlijke boektekst zetten we er **niet** op (auteursrecht, openbare repo; ook niet versleuteld): voor het boek zelf
  iPad → Spreek selectie aan → foto van de bladzijde → Selecteer alles → Spreek uit.
  `LP`/`LEES` worden uit `POD` gemaakt (Nalezen toont het deel van het verhaal). **Strip** per paragraaf (`STRIP[sec]`, eigen SVG-poppetjes `pop()`,
  ballonnen `bal()`, jaartal linksonder). MC = checkvragen + `MCX` (6e veld = deel 0-2), `BEGR` (begrippen uit het boek), `EVT` (tijdlijn), `PERS`
  (Wie ben ik?), `KA`. De berg heet hier **de Tijdreis**: stations met een vervoermiddel uit die tijd (`KCAMPS`, `VOERTUIG`: tank, trein van Lenin,
  stoomschip, T-Ford, tractor; stations op volgorde van de tijd: Westfront 1916, Petrograd 1917, Versailles 1919, New York 1929, Moskou 1930). Spellen: Tijdlijnpuzzel (`S.tl`, doel 3 op rij), Wie ben ik? (`S.wie`, doel 20), blitzes `beg` en `jaar`.
  **Open vragen** (`OPEN` in `g_open.js`: [sec, vraag, modelantwoord, [[punt, regex]]], 29 vragen): `openMenu` (knop `#open`), Proefwerk = 8 gemengd
  (`openProefwerk`) of per paragraaf (`openSet`). Dana typt (bewaard in `S.open.a`), Nakijken (`openNakijk`) = haar tekst met gemarkeerde
  kernwoorden (`oMarkeer`; let op: `markeer` bestaat al voor GEHAALD), daaronder het goede antwoord en vinkjes per punt (regex vinkt vooraf aan,
  zij past aan). Score in `S.open.best` / `S.open.per[sec]`; routestap `open` 2% (doel 60%), proeftoets daarvoor van 6 naar 4%.
  1.4 volgt het boek: vredesconferentie (Wilson, Clemenceau, Lloyd George; Duitsland mocht niet meepraten), Versailles, Volkenbond (geen lid:
  Duitsland, Sovjet-Unie, VS), zelfbeschikkingsrecht, "vastgebonden aan een lijk", Joegoslavië zelf weer multi-etnisch.
- **Geschiedenis 2.3 en 3.4** (`geschiedenis-h23.html`, Dana, `gesch-h23-v1`; toets begin januari 2027; Geschiedeniswerkplaats 3 vwo, scans OneDrive `Leren/Geschiedenis` 'Informatieboek/Werkboek H2-H3 NN.jpg'; dec): engine van `geschiedenis.html`, maar
  **geen podcast** (Dana vond die niet leuk): het verhaal (`POD`, 4 delen per §, Eva/Daan) is een **groepschat** met vier: Eva en Daan vertellen deel 1 en 3, Sara en Philip deel 2 en 4, de andere twee doen af en toe mee met een vraag of reactie (Marcels idee; `SPK` E/D/S/P, `G.AB` = wie dit deel vertelt en de poll stelt); **Dana doet mee**: `DANA[sec][deel]` = {na: tekst van het bericht waarna de vraag komt, w, v (leeg = de vraag staat al in dat bericht), o: 3 antwoorden, g (-1 = mening), r: reactie per antwoord, rw}; ze tikt een antwoord dat als haar eigen berichtje verschijnt, telt niet mee voor de score; ‘Alles tonen’ stopt bij een open vraag (`chatMenu`, `chatStart`, `chatDraw`; tik = volgend bericht, `CHATFOTO` = stripplaatjes als foto aan het eind van een deel, checkvragen als poll in de chat, fout = later opnieuw; telt als `S.pod`). **Geen begrippendrill** (Dana leert begrippen met StudyGo): de begrippen van de schoollijst zitten
  ‘slinks’ in het verhaal, de krantenkoppen en de spellen (`BEGR` staat alleen als ‘Woorden uit het verhaal’ op het spiekbriefje). Verdieping en begrippenopdrachten doen niet mee. **Uit je werkboek**: alleen de opgaven die Dana zelf invulde
  (2.3: 1a, 1c, 1e, 2a-c, 6; 3.4: 4b-c, 8a-b, 9b; 4a, 9a als MC/rekenen) staan in `OPEN` met 5e veld `wb=1` (vraag + bron in eigen woorden, modelantwoord met de verbeterpunten: 1a parlementaire democratie, 1c regering kon geweld niet stoppen,
  6 prent is uit 1930 = vóór de machtsovername). Haar eigen antwoorden staan er niet in (openbare repo). Beleven: **De winkel, 1923** (`inflStart`, prijzen ×1,18 per s, daarna de nieuwe mark; `S.infl`), **De Rijksdag** (`RD`, `zaal(jaar, o)` halfrond 100 zetels,
  `ZETELS` juli 1932/maart 1933; `S.rd`, doel 7/8), **Steeds kleiner** (`CIRKEL` de/nl, maatregelen op volgorde, cirkel krimpt; ingetogen: geen punten of geluid; `S.cirkel[k]` = minste missers, gehaald ≤ 1). Generatoren: Uit de krant (`KRANT`, zelf geschreven koppen/bordjes),
  Bronnenlab (`BRON`, oefenbronnen), Rekenen met bronnen (`LANDEN`, `pct`). Tijdreis: 2 stations (Berlijn 1933, Amsterdam 4 mei; `klimMtn` werkt nu met `NK` stations). Route: chat 4 × 3% per §, beleven, krant, bron, oefenronde, werkboek (`osec`, 60%), station; blitz `krant`, toets 9%.
- **Aardrijkskunde H1 Cultuur en identiteit** (`aardrijkskunde.html`, Dana, `ak-h1-v1`; 3 vwo, scans OneDrive `Leren/Aardrijkskunde`; toetsstof § 1.2-1.6, niet 1.1, de online opdrachten en §3 opdr 2b; dec):
  **gebouwd** met `scratchpad`-bouwscript `ak/bouw.py` uit `geschiedenis-h23.html` (zelfde chat-engine: `POD` 3 delen per §, deel 1 en 3 Eva/Daan, deel 2 Sara/Philip, `DANA` 2 vragen per deel, `CHATFOTO`, `STRIP`), maar het bouwscript staat niet in de repo: wijzig voortaan direct in de html.
  Eigen woorden, geen boektekst. Boekfout: de Amish wonen in het noordoosten/Midwesten van de VS. **Wereldkaart** `WK` (178 landen, vereenvoudigd uit Natural Earth, publiek domein; x = lengte + 180, y = 84 − breedte, helper `ll(lon,lat)`),
  `WKC` middelpunten, `WKD` fijne randen voor NL/BE/ES/MA e.d., `CG` = cultuurgebied 1-10 per land (`CGN` namen, `CGK` kleuren), `wereld({hl, gebied, kleur, nrs, pt, extra, vb})`, `detailG`, `cgLegenda()`.
  Spellen: **Materieel of immaterieel?** (`MATIM`, `S.matim`, doel 10/12), **Cultuurgebieden** (`LAND` [iso, naam, godsdienst, schrift, indiv], `landVraag(soort)`; lokkers nooit uit dezelfde geloofsfamilie, `GFAM`; `S.cult`), **De wijk** (Schelling-model 10×10, alleen rondjes en driehoekjes,
  3 stappen `WSTAP`: 45/45 met wens 30%; 65/25 met wens 70% (vraag over de minderheid, meter `G.min`); 45/45 met wens 30% + spreidingsbeleid (alleen naar een huis met ≤ 50% eigen buren; gemeten: eigen buren ± 53% tegen ± 75% zonder beleid, na 1 ronde rust), daarna vrij; `S.wijk`), **Grenswachter** (`GRENS` alleen boekvoorbeelden, vakken A-D van `grensSchema()`; `S.grens`), **Baarle-puzzel** (eigen schematisch kaartje `BSTUK`, niet op schaal, België geel/gearceerd zodat het niet op water lijkt; tik- en MC-taken `BTAAK`, `S.baarle`, doel 7/8),
  **Conflictdetective** (knop `#condet`: `#conf` is het confetti-canvas; `CONF` 6 dossiers × 3 vragen, opgelost bij ≥ 2/3, `S.conf`, doel 5). Generatoren `mi id cg cgg ia gr en ds as af`. Berg = **De Wereldreis** (`KCAMPS` Peking, Accra, Singapore, Wagah, Nicosia op de wereldkaart, `klimMtn`).
  Open vragen: `OPEN` met wb=1 (‘Uit je boek’: dit boek heeft geen apart werkboek, de opdrachten staan in het boek) alleen voor §2 4a (twee woorden per taal), §4 4, §4 5a(+b), §5 1b, §5 4a (Oder/Neisse = Polen-Duitsland); `osecQs(sec)` = werkboek eerst, dan de rest. Route: per § chat 3 × 2 + spel + oefenronde 4 + open 2 + station 2; spellen 3/4/4/3+3/5, blitz mix 2, toets 6 (25 vragen); procenten naar rato (`rDeel`).
- **Duits Briefhelfer** (`duits.html`): schrijfhulp, geen hoofdstuk, dus geen leerroute of berg. Opdracht (zelf verzonnen,
  `OPDRACHT`): brief aan Jonas uit Keulen (uitwisseling), 60-80 woorden, 5 inhoudspunten, du-vorm, weil/dass. `DELEN` = de
  onderdelen (aanhef, 1-5, groet) met tip en bouwstenen (tik = invoegen); tekst per onderdeel in `S.t`. `checks()` kijkt
  automatisch na (lengte, aanhefkomma, kleine letter erna, Perfekt, weil + komma, 2 vragen, geen Sie, groet zonder komma,
  zelfstandige naamwoorden uit `NOMEN` met kleine letter), `ZELF` = zelf afvinken. Spelletjes: Bouwstenen (NL → DE,
  gehaald bij 10/12, `S.bs`) en Woordvolgorde (`ZINNEN`, tegels; `ook` = andere goede volgordes; gehaald bij 6/7, `S.wv`).
  **Drie opdrachten** (`OPS`: jonas = eigen, job = Anja's ‘Bewerbung um einen Ferienjob’ (formeel, Sie, Mit freundlichen Grüßen), lukas = Anja's
  ‘Ferien mit einem Freund’ (informeel)), elk met eigen `OPDRACHT_x`, `DELEN_x`, `checks_x`, `ZELF_x`; `zetOp`/`kiesOp` wisselen, tekst per opdracht in
  `S.tt[id]` (huidige in `S.t`/`S.zelf`, `S.cur`). Formeel checkt o.a. Sehr geehrte…, geen du, Sie/Ihnen/Ihr met hoofdletter, eigenschappen, vraag
  naar Arbeitszeiten. Voorbeeld voor formeel: `voorbeeldF` (taalcursus Berlijn). Bouwstenen-spel volgt de gekozen opdracht.
  Voorbeeldbrief over een ander onderwerp (niet overschrijfbaar). We schrijven de brief niet voor Ben: tips, geen
  verbeterde versie (ook niet als Marcel zijn tekst in de chat plakt).

- **Wiskunde soorten variabelen**: `figVar()` (wiskunde.html) = boomschema variabelen → kwantitatief (discreet, continu) / kwalitatief
  (nominaal, ordinaal), naar Bens plaatje; staat in de theorie van 2.2, op het kaartje "Het stroomschema" en op de spiekbrief.

- **Wiskunde frequentietabel** (Ben maakte fouten bij gemiddelde/mediaan in lange tabellen): `freqVraag(xs, fs, k)` en `medStappen(xs, fs)` geven
  de uitleg in stappen (totaal → (N+1)÷2 of N÷2 en de volgende → doortellen 'nummer 1 t/m 6 is een 5' → mediaan; bij N ≤ 30 de rij uitgeschreven met
  de middelste gekleurd; gemiddelde met waarde × frequentie). Makkelijke generator `freq0` (3-4 waarden, frequentie 1-4) vóór `freq` in `SECGENS` en
  de route (elk 1%). Leerpad 2.3 heeft "Mediaan in een frequentietabel" en "Gemiddelde in een frequentietabel" (met Bens tabel 6×5 … 3×10).
  `.ft`-cellen hebben `white-space:nowrap` (getallen als 10 braken eerder in tweeën).

- **Biologie begrippen inprenten** (`biologie.html`, `learnNext`): geen typen (Bens wens). Stap 1 = kiezen (begrip of uitleg),
  stap 2 = uitleg → begrip kiezen uit 5 opties; pas stap 2 goed telt als geleerd, fout = terug naar stap 1. Rekenvragen houden een invulvak.

- **Armpjes-plaatjes** (scheikunde.html, H2 leerpad 2.1): `figArmpjes()` (H, O, N, C met 1-4 armpjes), `molFig(mols, h, w)` met
  `atoomBol` (kleuren `AKL`): moleculen waarin armpjes elkaar vasthouden (geel bolletje per binding), `figWaterEnz()` (H₂O, NH₃, CH₄) en
  `figDubbel()` (O₂, N₂, CO₂). Op de kaartjes Armpjes: covalentie, Structuurformules en Dubbel en driedubbel. In 2.2 "Lang of bolletje": `figSliert()`
  (twee pentaanketens met veel gele contactstreepjes, twee bolletjes met één). In 2.4: `figOvergeven(M, kleur, nE, X, kleur, k, regel)`
  (metaal geeft nE elektronen weg aan k niet-metaalatomen) bij "Elektronen overgeven" (Na/Cl) en "De formule van een zout" (Ca + 2 Cl,
  met uitleg waarom twee Cl: Ben snapte het weggeven niet).

- **Nederlands Taalverzorging** (`nederlands.html`, Ben): oefenpagina met leerroute (geen berg). Toetsstof: theorie 86-105 (spelling,
  leestekens) plus de losse pagina's 112-113 (verwarde woorden, contaminatie), 123-131 (zinsbouwfouten) en 132 (verwijswoorden), scans in OneDrive
  `Leren/Nederlands`. `T` = onderwerpen `{id, nr, t, ic, regel, q:[[vraag, goed, 'fout|fout', uitleg]]}`; regels in eigen woorden (geen boektekst).
  Per onderwerp: regel → 10 vragen (fout = herkansing aan het eind), gehaald bij 8/10 (`S.b[id]`). Proeftoets 20 vragen met cijfer (`S.toets`),
  snelle ronde 60 s (`S.blitz`), foutenlijst (`S.mis`), Alle regels. **Leerroute** (`ROUTE`, `DELEN` A-E + Eindsprint F, `routeScreen`, `rGo`, `RT`):
  17 onderwerpen × 5% (regel + 8/10), snelle ronde ≥ 15 punten 5%, proeftoets ≥ 7 10%; foutenlijst leeg en Alle regels (`S.spiek`) tellen niet mee.
  Vanuit de route gaat `goHome()` terug naar de route met "Gehaald! +x%". Donkere routekaart bovenaan (`#rtbox`).

- **NLT Forensisch onderzoek** (`nlt.html`, Ben, toets vr 30 okt): bron = NLT-module ‘Forensisch onderzoek’ (SLO, havo, pdf in OneDrive
  `Leren/module forensisch onderzoek.pdf`), in eigen woorden. `H` = 7 hoofdstukken `{id, nr, t, ic, lp:[[titel, html, check?]], q:[[vraag, goed, 'fout|fout', uitleg]]}`
  (fo 1-2, vs 3, ha 4, bl 5, dna 6, bay 7, sim 8-9). Spellen: Vingerafdruk-detective (`spel('min')`, SVG `ruggen(type)` minutiae en `patroon()`
  boog/lus/kring, `S.sp`), Methodekiezer (`METH`), Rekenlab DNA en Bayes (`RG` generatoren: het 2pq, hom p², prof product, aantal, lr, apri 1/(M−1),
  post, kans r/(1+r), leug; `LABS`, doel 5 op rij, `S.tr`, met hintknop en rekenmachine.js), Begrippenblitz (`BEGR`), proeftoets 14 MC + 6 rekenen.
  Leerroute: per hoofdstuk leerpad 4% + oefenronde 6% (8/10), spellen 4 × 5%, blitz ≥ 15 3%, toets ≥ 7 7%; Alles nalezen (`samen`) 0%.

- **BSM** (`bsm.html`, Ben, `bsm-h12-v1`): Be Sports-Minded (Boom), toetsstof § 1.1 gezonde leefstijl, 1.2 warming-up/cooling-down, § 2.1 communicatie,
  2.2 begeleiden (rollen), 2.3 leren lesgeven, plus de modules padel, softbal en discus/groene spelen (scans in OneDrive `Leren/BSM`; de scans hebben
  geen boekvragen, alle vragen zijn zelf gemaakt, in eigen woorden). Opbouw als `nlt.html`: `H` = 8 onderdelen `{id, nr, t, ic, lp, q}` (ids 1.1, 1.2,
  2.1, 2.2, 2.3, pad, sof, gro). Plaatjes: `figWho`, `figBravo`, `figRicht`, `figBoog`, `figComm`, `figTuckman`, `figSandwich`, `figLeider`, `figMaslow`,
  `figDida`, `figPPD`, `figPadel(o)`, `figVeld(hl, {lopers})` (softbalveld, `POS` = veldposities). Spellen in `SPEL` (doel per spel): Wat is dit? (`ROL`),
  Softbal-scheids (`SCHEIDS` + posities), Padel-teller (`padTel()` generator), Op volgorde (`VOLG`, tegels, 8 per keer, doel 6/8). Route: per onderdeel
  leerpad 4% + oefenronde 6% (8/10), 4 spellen × 3%, blitz ≥ 15 3%, toets ≥ 7 5%. Let op: praatje-plaatje-daadje (boek § 2.3) vs plaatje-praatje-daadje
  (module groene spelen), allebei genoemd. Padelregels volgen de module (return onderhands, tiebreak tot 7). Discustechniek en softbal blz. 2-6 ontbraken in de scans.
  Softbal-lijnen (op de toets tekenen): `LIJN` (12 lijnen/vakken naar de plattegrond blz. 9: foutlijnen, 1-meterlijn, slagperk, vangersperk,
  werpcirkel, helpersvak, wachtcirkel, backstop, zijveld-/verreveldafrastering, warningtrack, eindpalen), `figLijnen(hl)` (genummerd, of één oranje
  voor de vraag 'hoe heet de oranje lijn?', 2× in Softbal-scheids), `legLijnen()`; kaartje "Lijnen en vakken op het veld" met tekentip.

- **Judo** (`judo.html`, Ben, `judo-v1`; BSM-module judo, kaart ‘BSM · Judo’ zodat hij onder BSM valt, reader als pdf-bijlage van Marcel, dec; toets ± 10 dec): opbouw als `bsm.html` (`H` = 6 onderdelen ter, wed, tech,
  grond, ach, kle met `lp`/`q`, eigen woorden). Puntentelling volgens de **reader** (koka billen, yuko zijkant, waza-ari, ippon; 2× waza-ari = ippon; houdgreep 25 s), met een
  kaartje dat het topjudo nu andere regels heeft. Plaatjes `figScore`, `figIndeling`, `figJudogi`, `figBanden`, `obi(kleur)`. De berg = **de bandenberg** (Marcels idee):
  `KCAMPS` = de 7 banden uit `BAND`, wit = onderdeel 1 … bruin = onderdeel 6, zwart = `ZWART` (situatievragen uit alles); een band = alle vragen één keer goed
  (`S.klim['band|vraag']`, `klimPct`), de volgende band gaat pas open als de vorige gehaald is (`kOpen`). Spellen: Jij bent de scheids (`SCHEIDS`), Op volgorde (`VOLG`),
  Termenblitz (`BEGR`). Route: per onderdeel lp 4 + oefenronde 5 + band 3; scheids 6, volg 5, zwart 4, blitz 4, toets 9.
- **Google Spreadsheets** (`spreadsheet.html`, `spreadsheet-v1`, wiskunde 4 havo, volgend hoofdstuk van Ben; geen boek, zelf opgezet): staat sinds 1 nov
  bij **Ben** (eerst even onder Marcel). Eigen rekenkern (`Blad`, `tokens`, `FN`, `schuif`
  voor doortrekken, `Fout` met #DEEL/0!, #NAAM?, #WAARDE!, #VERW!, #FOUT!): Nederlandse én Engelse functienamen (SOM/SUM, GEMIDDELDE, MEDIAAN, MODUS,
  MIN, MAX, AANTAL, AANTAL.ALS, KWARTIEL (= QUARTILE.INC, kan afwijken van de handmethode), STDEV.P/STDEV, SOMPRODUCT, AFRONDEN, ALS), `;` of `,`
  tussen argumenten, komma als decimaal, `$` vastzetten; cellen buiten het blad zijn leeg. `L` = 7 lessen {id, lp, blad?, q} (cel, som, gmm, freq, spr,
  vast, graf). Oefenblad `blad(id)`: opdrachten `taken` [{cel (ook bereik), t, opl (machine-oplossing = deel vóór ', dan' / ' ('), fn, must, dollar,
  alt, hint}] worden live nagekeken tegen `oplossing(B)` (formule verplicht, met celverwijzing); 💡 = hint, 2e keer de formule. Formulebalk `#fx`,
  knoppen voor tekens/functies (`CHIPS`), tik op een cel tijdens een formule = celnaam invoegen, ⤓ Doortrekken (tot waar links vaste gegevens staan),
  Ben's invoer in `S.cel[id]`. Vrij rekenblad `blad('vrij')`. Spellen: Wat komt eruit? (`watKomtEruit()`), Welke formule is goed? (`WELKE`).
  Route: per les leerpad 4% + oefenblad 6% (graf: vragen 6%, 7/8), spellen 2 × 8%, proeftoets ≥ 7 14%, spiekbrief 0%.

- **De penningmeester** (`spreadsheet.html`, Ben, dec): groepschat van een padeltoernooi (verzonnen: Ricardo, Noor, Sem, Lotte; `WIE`), per les 1-6 één klus in `KLUS` [{id, les, t, ic, voor, B, na}]. Na de berichtjes deelt Ricardo een blad: dezelfde blad-engine via `blad(id, K)` (K = {sid:'k-'+id, B, titel, chips, stop, klaar}), met `B.start` = foute formules die Ben moet verbeteren (puntkomma in SOM, bereik te kort, delen door een lege cel, procenten zonder $), daarna de reacties van de groep (`na`, functies van de oplossing `o`, dus de bedragen kloppen altijd). Overal 12 spelers / 6 teams, inschrijfgeld 12 × € 25 = € 300 = precies de uitgaven; kwartielen: de chat zegt dat het blad (KWARTIEL) iets anders rekent dan de handmethode. Gehaald = `S.klus[id]`. Routestap `klus` 4% na het oefenblad van die les; route: lp 3, blad/pr 4, klus 6 × 4, uit 6, welke 6, toets 15. Duel: knop `#pduel`, `duelVragen()` (4 MC uit L.q, 3 Wat komt eruit? met `alle` als lokkers, 3 Welke formule?).
- **Duel tegen Marcel** (`duel.js?v=N` in de head na leerlog.js; nu in spreadsheet en scheikunde-h3; Marcels idee om Ben te motiveren): `Duel.open({vak, el, titel, vragen, terug})`. Elke ISO-week dezelfde 10 vragen voor iedereen (Math.random is tijdens `vragen()` geseed met vak + week; opties ook geseed), meeste goed wint, gelijk = snelste. Alleen de **eerste poging** van de week telt; bij de start wordt al {goed:0, bezig:1} opgeslagen, dus stoppen/herladen = 0 goed (anders kon je eerst de vragen bekijken). Opslag `duel-<vak>` = {w:{'2026-51':{goed,tijd}}} (leerlog synchroniseert hem als v2-duel-<vak>); de score van de ander haalt duel.js op met `?actie=stand&naam=<ander>` (ben ↔ marcel; dana/anja spelen tegen marcel; gasten niet). Knoptekst ‘Duel tegen Ben’ als je Marcel bent. Telt niet in de route. **Wijzig de vragenpool liever niet midden in een week** (anders krijgen ze verschillende vragen).
- **Biologie Thema 2 Voortplanting en seksualiteit** (`biologie-t2.html`, Ben, `bio-thema2-v1`; Biologie voor jou 4 havo, scans OneDrive `Leren/Biologie`
  'Biologie Thema 2 deel 1-4'): `H` = 6 basisstoffen 2.1-2.6 {id, t, kort, ic, lp} (kaartjes met plaatjes; context uit het boek alleen als `VB()`-voorbeeld
  met ‘hoef je niet te leren’: bananen, anabolen, endometriose, Nikkie, mannenpil). **Podcast** `POD[sec]` = 3 delen per basisstof, stemmen Lotte (E) en
  Sem (D), zelfde speler/stemkeuze als geschiedenis (`podMenu`, `podStart`, `podAlles`, `spreek`, `stemmen`, `leren-stem`), daarna checkvragen.
  `MCQ[sec]` (≈30 per basisstof), `BEGR` (= precies de begrippenlijst van school, 62, met die omschrijvingen; Ben, 9 dec: ‘er staan er een paar in die ik niet kan vinden en ik raak in de war’; ook in thema 3, 30 begrippen; blitz zet nooit twee begrippen met dezelfde omschrijving naast elkaar, zoals FSH/LH of genotype/genetische informatie), `OPEN` (38, nakijken als geschiedenis: `openSet`/`openNakijk`/`oMarkeer`, `S.open`), `EXAM` (27
  examenstijl-vragen met gegevens/tabellen, o.a. de 4 MC-examenvragen uit het boek; `examen()`, doel 70%, `S.ex`). Spellen: Cyclus-detective (`CYC`, met
  `figCyclus(dag)`), Chromosomen tellen (`chrVraag()`, invulgetal), Op volgorde (`VOLG`; tegels moeten unieke teksten hebben). Plaatjes: `figCelcyclus`,
  `figMitose`, `figMeiose`, `figBevruchting`, `figBloem`, `figRouteMan/Vrouw`, `figCyclus`, `figRegelMan/Vrouw`, `figZwanger`, `figStam`. Route: per
  basisstof 3 podcastdelen × 1% + leerpad 4% + oefenronde 5% (8/10); volg 3, chr 4, cyc 4; blitz 2, examen 5, open 4, toets 6; samen 0%.

- **Biologie Thema 3 Genetica** (`biologie-t3.html`, Ben, `bio-thema3-v1`; scans OneDrive `Leren/Biologie` 'Biologie Thema 3 deel 1-3', blz 164-227): zelfde opbouw als
  thema 2 (`H` 3.1-3.6, `POD` Lotte/Sem, `MCQ`, `BEGR`, `OPEN`, `EXAM` met de boek-examenopgaven Wilson, varkens, alzheimer, MSUD). Notatie-helpers: `al('XA')` → X<sup>A</sup>,
  `gt(a,b)` genotype, `kruisTabel(man, vrouw, kleur)` (zaadcellen links ♂, eicellen boven ♀, klasse `.kt`, `.mk` = gekleurd vakje), `figStamboom(p, paar, kind)`,
  `figDNA`, `figKaryo(sex, extra)`, `figGenen`, `figXY`. Spellen: **Kruisingslab** (`kruisVraag()`: dominant, intermediair, X-chromosomaal per zonen/dochters/kinderen,
  bloedgroepen, letaal manx 2/3; uitleg in 3 stappen met schema), **Stamboom-detective** (`SB` stambomen + `STAM` vragen), Tel de chromosomen (`telVraag()`, 2ⁿ, syndromen),
  Op volgorde (`VOLG`). Route: per basisstof 3 podcastdelen × 1% + leerpad 4% + oefenronde 5%; tel 2, volg 2 (na 3.2), kruis 6, stam 4 (na 3.3); blitz 2, examen 5, open 3, toets 4.

- **Biologie Begrippentoets (A)** (`biologie-begrippen.html`, Ben, `bio-begr-v1`, 13 dec; Bens begrippentoets: hij wilde niet het hele hoofdstuk, alleen de begrippen): `LIJST` =
  **kopie** van `BEGR` uit biologie-t2 (62) en -t3 (30), dus wijzig je een begrip, doe het op alle plekken. Keuze ‘De toets gaat over’ thema 2/3 (`S.th`, minstens één; route en %
  gaan alleen over de gekozen thema's). Blokjes ≤ 10 per paragraaf (`BLOKKEN`, 3.4 zit bij 3.3). Per blokje: 👀 Bekijken (kaartjes omdraaien, `S.zien`, ook ‘omschrijving eerst’),
  🧠 Inprenten (`leer`: niveau `S.w[id].l` 0→3, l0 begrip→omschrijving, l1 omschrijving→begrip, l2 lastig met lokkers uit hetzelfde blokje; fout = −1 en later opnieuw; voor het %
  telt het beste niveau `.b`), 🔗 Koppelen (`koppel`: alle begrippen van het blokje tegelijk, doel ≤ 2 fouten, `S.kop`). Spellen: 🔤 Husselwoord (letters tikken, 7/10 met ≤ 1 mis),
  ⚡ Blitz (60 s, ook ‘klopt dit?’, doel 15), 🎯 Proeftoets (25 vragen, `S.bestToets`), 🔁 Lastige begrippen (`S.f`), 📄 lijst. **Nooit twee goede opties**: `botst()` = zelfde
  omschrijving (FSH/LH, genotype/genetische informatie), zelfde woord (chromosomen in T2 én T3) of een paar uit `BIJNA` (inhoudelijk allebei goed: oestrogeen/progesteron, geslachtscellen/haploïde, voortplantingsorganen/meeldraad …; bij Koppelen tellen die allebei goed); `NOOT` = ezelsbruggetjes bij verwarrende paren. Route: per blokje zien 1 + koppelen 1 +
  inprenten naar rato van het aantal begrippen (rest), eind husselwoord 4, blitz 5, toets 8, lijst 0; som altijd 100.

- **Hintknop biologie** (`biologie-t2.html`, `biologie-t3.html`): onder elke vraag (niet in de proeftoets) "💡 Hoe pak ik dit aan?" = `hintVan(q)`: `q.hint` (de aanpak, bij
  spellen/generatoren) of een algemene tip, plus het best passende leerpad-kaartje (`kaartVoor(q)`: woorden van vraag + antwoord vergeleken met de kaartjes van die basisstof)
  in een uitklapper `.hkaart`. Verdwijnt na het antwoord.

- **Scheikunde H3 Organische chemie** (`scheikunde-h3.html`, Ben, `chem-h3-v1`; Nova scheikunde havo 4 blz 133-187, scans OneDrive `Leren/Scheikunde` 'Scheikunde H3 deel 1-4'):
  gebouwd op de biologie-engine (zelfde `H`/`quiz`/`ronde`/`OPEN`/`EXAM`/route-opzet, geen podcasts). Delen '0' (Voorkennis = het ‘hoofdstuk 0’ van blz 134-135) en 3.1-3.4.
  Uitstapjes naar eerdere stof: `TERUG(titel, html)` (‘🔙 Weet je het nog?’, klasse `.terug`) in de leerpaden. `MCQ` heeft een 5e veld `hint`, `EXAM` een 6e; `hintVan` = hint +
  passend kaartje (zie Hintknop biologie). Organische helpers in het script: `molSVG(spec)` (volledige structuurformule, alleen onvertakt),
  `naam(spec)` (systematische naam: laagste nummer voor achtervoegsel, dan dubbele binding, dan voorvoegsels, gelijk = alfabetisch), `formule(spec)`, `randMol()`;
  spec = {n, dub, main:{t:'ol'|'amine'|'zuur', p}, hal:[[p,'Cl']]}. Spellen: Naamgever (`naamVraag`), Welke structuur? (`tekenVraag`, opties zijn SVG’s, `.svgopts`),
  Reactiedetective (`reactieVraag`), Verbranding kloppend (`kloppendVraag`, getal). De berg = **destillatietoren** (`KCAMPS` residu → benzine, `S.klim[vraag]`, alle MCQ
  van een deel één keer goed; `quiz` heeft `opGoed`). Route: lp 5/6, spellen naam 6, teken 4, reactie 5, kloppend 4, oefenronde 4/6, toren 1/3; blitz 2, toets-
  vragen 3, open 3, proeftoets 3.

- **Lab-mysterie** (`scheikunde-h3.html`, dec, Marcels idee na de groepschat van geschiedenis): groepschat ‘Forensisch lab’ met Yara (analist, Y) en rechercheur De Vries (V); Ben helpt per deel één zaak oplossen (`ZAAK` z0-z4: twee flessen / brand in de garage / het stinkende vat / de nep-octaan (C₁₄H₃₀ → C₈H₁₈ + C₆H₁₂, hex-1-een + Br₂) / de ananassnoepjes (ethylbutanoaat, hydrolyse)), elk 3 vragen die hij als eigen berichtje beantwoordt (`zaakStart`/`zaakDraw`; fout = hint, foute optie valt af, 2e keer fout = antwoord + uitleg; `zNaamQ`/`zTekenQ` met `opties`/`molSVG`). Gehaald = ≥ 2 van 3 in één keer goed (`S.zaak[id]`, `zaakOk`). Blok `#zaken`; routestap `zaak` 2% na de oefenronde van dat deel (lp en pr 3.1-3.4 6→5, naam 6→5, reactie 5→4). Nieuwe zaak = 3 vragen, alleen stof uit dat deel of eerder; geen gas als ‘bijmenging’ in vloeistof. `uitlegNaam` noemt 2×/3× halogeen expliciet di/tri. Duel: knop `#pduel`, `duelVragen` (4 MCQ zonder rekensommen (`reken`-filter) + 2 naam + 2 teken + 2 reactie).
- **Latijn H14-H15** (`latijn.html`, Dana, `latijn-h1415-v1`; Minerva 3 vwo, scans OneDrive `Leren/Latijn`; toets wo 4 nov): biologie-engine met podcast (Eva/Daan,
  zoals geschiedenis) voor de Nederlandse teksten '14a' Rome/Romeinse religie, '14b' jodendom en christendom, '14c' mysteriegodsdiensten, '15a' Samson en Delilah, '15b'
  Judith en Holofernes (kunstwerken als `VB()`), plus 'gr' Grammatica en 'lt' Latijnse teksten 14A, 14B, 15A (Vulgaat letterlijk mag; relativa `<b class="rel">`,
  abl. abs. `<u class="aa">`, vertaling in `<details>`). **15B: geen grammatica** (niet vertaald in de les). Toetsstof = vooral de Nederlandse teksten, daarnaast
  grammatica (relativum, relatieve aansluiting, ablativus absolutus); woordjes niet. Spellen: tabel qui/quae/quod (`QQQ`, `tabelVraag`, `tabelTabel` = twee tabellen
  .tw), Relativum-detective (`REL` in gram.js-deel: [tekst, zin, vorm, antecedent, naamval, waarom, geslacht/getal, vertaling], `relVraag`), Ablativus absolutus
  (`AA`, `NIETAA`, `aaVraag`). Berg = de zeven heuvels van Rome (`KCAMPS` per deel, vrij te kiezen). Brede tabellen: `.gt` scrollt (display:block).
  Boekfout: ‘wijn in water’ moet water in wijn zijn.

- **Grieks H6 Hades** (`grieks.html`, Dana, `grieks-h6-v1`; Argo Grieks hulpboek 2, grammatica blz 111-127, foto's in OneDrive `Leren/Grieks` 'Grieks Thema 6 Hades grammatica 01-19'; dec):
  het participium, 6.1 t/m 6.9. **Het boek nummert de laatste paragraaf 6.13: dat is 6.9** (Marcel). De uitleg van de leraar is soms matig, dus de leerpaden leggen alles
  stap voor stap uit (eigen woorden en eigen voorbeeldzinnen, geen boektekst). Delen in `H`: '0' Herhaling (stammen, bepaling, lidwoord, uitleg woordenlijst) en 6.1-6.9. Eigen engine
  (afgeleid van latijn.html, zonder podcast). **Rijtjestrainer** (Dana dacht dat ze veel rijtjes moest leren): `TABS` = 9 rijtjes (praesens λύων, ὤν, ποιῶν, νικῶν; aoristus λαβών,
  λύσας, ἀγγείλας, βάς, γνούς; vormen per geslacht in de volgorde nom gen dat acc ev, nom gen dat acc mv, `st` = stamlengte voor de rode uitgang, `kleur`/`splits` met NFD),
  `rijTabel(id, {hl, dek})`, `rijMenu`, `rijStart` (bekijken met kolommen afdekken), `rijBouw` (kolom voor kolom tegels aantikken, 2 lokkers; na 3 fouten op één vakje verschijnt het
  antwoord vaag), score `S.rij[id]` = (24 − fouten)/24, doel 22/24 (`RIJD`). Spellen (`SPEL`, generatoren): Vormendetective (`vormVraag`, alle plekken met dezelfde vorm als
  ‘gen ev m/o’, lokkers delen geen plek met het antwoord; deels praesens of aoristus uit `PAAR`), Maak de vorm (`maakVraag`, `ZNW` + lidwoord `LW`), Zinnenlab (`ZIN`, soort of
  vertaling), Aoristus-kenner (`AOR`, 80% de tien van 6.9, `AORTAB(kern)`). **Woordenlijst van school** (Dana, 13 dec: bijwoorden hoeven niet, wel de woordenlijst uit de bijlage, nr 1-175): `WL` = [nr, grieks, nl] precies zoals op de lijst, Woordjestrainer `woordMenu`/`woordBlok`/`woordOefen` in 7 blokjes van 25 (`WBLOKKEN`), meerkeuze beide kanten op (`woordVraag`, lokkers met dezelfde betekenis eruit via `wLijkt`), gekend = 2 keer goed (`S.w[nr]` niveau 0-2, fout = −1), beste per blok `S.wb`. Berg = **Omhoog uit de Hades** (10 stops van Tartaros naar het daglicht, vrij te
  kiezen). Vertaalzinnen `OPEN` (nakijken als geschiedenis). Route: lp 2 + oefenronde 2 + kamp 1 per paragraaf (Herhaling 2/1/1), woordjesblok 2 vóór het kamp van 0 en 6.1-6.6 (7 × 2), rijtjes 9 × 2 (na 6.2 en 6.5), vorm 3, maak 3,
  zin 3, aor 2, blitz 1, open 3, toets 4 (20 vragen: 1 MCQ per deel + generatoren + 2 woordjes). Mediale participia (-μενος) zijn nog niet behandeld: niet gebruiken.

- **Scheikunde H1 3 vwo** (`scheikunde-h1v.html`, Dana, `chem3v-h1-v1`; Nova 3A vwo/gym, scans OneDrive `Leren/Scheikunde` 'Scheikunde NOVA H1 deel 1-2'; toets ± wo/do
  11-12 nov): biologie-engine met podcast (Eva/Daan, per paragraaf een rode draad: zeppelin, ijsthee, chocolademelk bij het kampvuur, emmer zeewater). § 1.1 Materialen,
  1.2 Deeltjesmodel, 1.3 Zuivere stoffen en mengsels, 1.4 Scheidingsmethoden (+ chromatografie en sublimeren uit de les). **Dana: begrippen niet letterlijk kennen, wel
  snappen** → geen definitie-vragen, blitz = begrip herkennen. Plaatjes `figDeeltjes(vast|vloeibaar|gas|mengsel)`, `figCurve('zuiver'|'mengsel' of {smelt, kook,
  mengsel, punt, labels})`, `figFasen()`. Spellen: Deeltjesdetective (`deeltjesVraag`), Zuiver of mengsel? (`curveVraag`, opwarmcurves), Rekenlab (`rekenVraag`,
  dichtheid/massa%/vol%/g/L; `quiz` kent nu decimalen met `q.tol`, rekenmachine.js), Scheidingsmeester (`SCH`, `METH` = tabel 1). Berg = **van ijs tot stoom**
  (klimmen langs de opwarmcurve, `KCAMPS` 1.1-1.4). Route: per § 3 pod + lp 4 + oefenronde 4 + kamp 2; spellen 5/5/4/6; blitz 3, toetsvragen 8, open 7, toets 10.

- **Profielkeuze** (`profiel.html`, Dana, `profiel-v1`; profielen klas 4 Murmellius 2027-2028): 13 vakken (`VAK`), 26 tweetallen (`maakDuels`: elk vak 4 keer),
  per tweetal twee vragen: leukst en beste in (of ‘even’). Score per vak = gewonnen ÷ duels, totaal = gemiddelde van leuk en goed. Profielscore (`PROF`) = gemiddelde
  van de verplichte vakken plus het beste vak uit elk keuzeblok; NT vraagt wiskunde B (≥ 6,0 in klas 3, melding). Ook Latijn/Grieks, Duits/Frans en vrije deel.
  Startscherm: ‘nog niet gehad’ (`S.nieuw`, standaard economie, filosofie, kunst: alleen ‘lijkt me leuk’, goed-vraag overgeslagen) en optionele cijfers
  (`S.cijfer`, telt 60% mee bij ‘goed in’). Uitslag per profiel alle 11 vakken (`pakket`: gemeenschappelijk, Latijn/Grieks, Duits/Frans, profielvakken, vrije deel)
  met centraal examen / alleen schoolexamen (LO, wiskunde D) / navragen (Cultuur van de oudheid); gelijkspel-melding.

- **Maatschappijleer introductie** (`maatschappijleer.html`, Dana, `msl-intro-v1`; geen boek, algemene kennis van het vak, neutraal, geen partijnamen): biologie-engine,
  delen intro, rs (rechtsstaat), pd (parlementaire democratie), vs (verzorgingsstaat), ps (pluriforme samenleving); per deel 2 podcastdelen (Eva/Daan), uitleg,
  oefenronde, stop van de berg **Op weg naar het Binnenhof**. Podcastdelen tellen overal via `POD[sec].length` (stond eerst vast op 3: ‘Alle podcasts’ en ‘Deel 3’ crashten). Spel **Eens of oneens?** (`STELLING` [stelling, voor, tegen, thema], `stelSpel`, 6 per ronde, toont
  argumenten van beide kanten). Geen proeftoets/open vragen (`OPEN`=`EXAM`=[]). Route: per deel pod 2×2 + lp 6 + pr 6 + kamp 2; stel 6; blitz 4.

- **Wiskunde H3 en H4** (Ben, Getal & Ruimte 4 havo wiskunde A; scans OneDrive `Leren/Wiskunde` 'Wiskunde H3/H4 deel 1-2'): twee aparte pagina's op de biologie-engine
  (zonder podcast), gebouwd uit `scheikunde-h1v.html` als sjabloon (engine + berg-opzet). **H3 Lineaire verbanden** (`wiskunde-h3.html`, `wis-h3-v1`, § 3.1-3.5):
  `figLijn(lijnen, {xmin,xmax,ymin,ymax,pt})` (assenstelsel met lijnen y = ax + b), `figTabel`; spellen Welke formule? (`formuleBijLijn`), Welke lijn? (`lijnBijFormule`),
  Twee punten (`rcTweePunten`), Snijpunten en ongelijkheden (`snijVraag`), Formules in het echt (`contextVraag`); berg = **De stijgende lijn** (trap, een trede per §).
  Boekfouten verbeterd: druk onder water P = 1,015 + 0,1d; regenton 7,5 + b = 25. **H4 Combinatoriek** (`wiskunde-h4.html`, `wis-h4-v1`, § 4.1-4.4): `figRooster(b,h,pad)`,
  `figBoom`, `figWegen`; spellen Hoeveel manieren? (`telVraag`: n^k, nPr, nCr, n!, keer/plus, routes, munt, complement) en Welke formule? (`welkeVraag`); berg =
  **Kraak het combinatieslot** (4 wielen). Boekfout: test 5b = 344 (niet 334). Kaartjes uit het boek nagetekend (na scherpe foto's van Marcel): `figRivier()` (P→Q over twee bruggen = 14), `figWandel(blauw)` (A-B 3, A-D 2, B-D 2, A-C 2, C-D 4; blauw gestippeld = pad langs het meer), `figBad(n, pt)` (schuin stratenplan badplaats, S onderaan; T = 3L+7R, U = 9L+1R, Y = 3L+2R) via de generieke `figGraaf(nodes, edges, o)`. H3: Conconitest nagemeten A(10, 120), B(15, 160) → H = 8v + 40; opgave 30: l: y = ⅓x + 1⅔, m: y = −0,15x + 47,5, n: y = 1,25x + 5. Na een meeleesronde op 4 havo-niveau (twee agents, nov): routes in een rooster altijd O = oost (rechts) en N = noord (omhoog); procentuele afwijking deelt altijd door de **werkelijke** waarde (zoals het kaartje ‘Procentuele afwijking’); H3 3.4 heeft het kaartje ‘Handige truc: invullen’ (y = 52 − x invullen, haakjes wegwerken), oplossingen met twee onbekenden gebruiken gelijkstellen of invullen, geen eliminatie; begrippen uit 4.2 (nCr) niet al in 4.1 gebruiken; deelteken in uitleg ‘:’. Proeftoets voegt generatorvragen toe via `window.TOETSGEN`. rekenmachine.js staat erin.

- **Quantum & AI** (`quantum.html` = Deel A, 8 hoofdstukken q0-q7 (q0 = Voorkennis, `0-voorkennis.md`: bits/bytes, 2ⁿ, kansen, amplitude = pijltje, uitdoven, complex getal = kompasnaald, α|0⟩ + β|1⟩ ontcijferd; erbij gemaakt omdat Marcel bleef hangen bij ‘amplitude’, ‘2ⁿ’ en ‘complex’ in q1: elk kaartje beantwoordt ‘waarom is dat zo?’; kaartje 9 ‘Hoe weten we dit?’ = twee spleten + zilveratomen, kaartje 10 ‘Je snapt het als…’ = 3 zinnen + dimmer (klopt maar half), met plaatjes q0-7/9/10 en M14-M16, Marcels vragen dec), hid = nummer vóór het streepje in de bestandsnaam, `quantum-ai-a-v1`; `ai.html` = Deel B, 6 hoofdstukken a1-a6, `quantum-ai-b-v1`; dec 2026): zelfstudiecursus,
  hoofdpubliek Marcel, Ben en Dana mogen meedoen. Staat op de startpagina in het nieuwe blok **Voor iedereen** (`<section data-who="iedereen">`, zichtbaar voor iedereen incl.
  gasten, met kop). **Gebouwd, niet met de hand geschreven**: de inhoud staat in `cursus-bron/` (opdracht.md, quantum/*.md, ai/*.md, door onderzoeks-agenten geschreven en
  door een review-agent gecontroleerd, stand eind 2026) plus `cursus-bron/spel.json` (Feit/mythe/half waar + begrippen). `python3 cursus-bron/bouw/bouw.py` maakt beide
  pagina's uit `cursus-bron/bouw/sjabloon.html` (engine afgeleid van maatschappijleer.html). **Wijzig de bron of het sjabloon en bouw opnieuw**, nooit de html.
  Parser: kaartjes (`### Kaartje n — titel`; **Uitleg.**, **Beeld.** → `.beeld`, **Snap je het zo?** → `.snap` met uitklap-antwoord, **Ga dieper** of `> **Ga dieper:**` →
  `details.dieper`; **Kies.** `Goed: x | Fout: a | b | c` direct na Snap je het zo? → klikvraag ‘Even checken’ op het kaartje (lp[2]; eerst kiezen, dan pas Verder; uitleg = het antwoord na → van Snap; in ‘Alles nog eens lezen’ weer als uitklap; Marcel vond klikken confronterender dan uitklappen, dec); elk nieuw scherm in `#play` begint bovenaan via een MutationObserver op P (childList), behalve de podcastspeler (`.vl`)), vragen in twee stijlen (quantum `**M1** V: … A: … Fout: a | b` / `**I1** (invul)`; AI `**V1 (meerkeuze)**` met `- A. … ✅`, `**V6 (invul)** … Antwoord: *x*
  (ook geaccepteerd: y)`), `EXTRA` in bouw.py voor lastige invul-antwoorden. Typvragen (`v[5]` = goede antwoorden, `typOk`: hoofdletters/lidwoorden tellen niet, getallen
  met kleine afronding, woorden uit de vraag mogen erbij: ‘least privilege’). Eerste kaartje = leerdoelen, bronnen + LACUNE-regels onder ‘Alles nog eens lezen’. Route: `gw` en `eind` in
  `DELEN` (bouw.py, assert = 100): per hoofdstuk [leerpad, oefenronde, kamp, podcast per deel]: A q0 4/4/2/0, q1-q7 4/3/2/1; B 5/4/2/1; eind [feit, blitz, proeftoets]
  A 5/4/4, B 8/7/7. **Plaatjes**: `cursus-bron/fig/<hid>-<n>.svg` komt bovenaan kaartje n (n = nummer in de bron), gemaakt met `cursus-bron/bouw/maakfig.py`
  (currentColor + vaste kleuren, werkt licht en donker; draai het en daarna bouw.py). **Podcast**: `cursus-bron/podcast/<hid>.json` (2 delen, Eva/Daan, checkvragen;
  route-stap 'pod'), ‘🎧 Alle podcasts’, `uitspraak()` qubit → kjoebit (alleen de stem). **Proeftoets** `toets()`: 20 vragen verdeeld over de hoofdstukken, zonder hints,
  cijfer in `S.toets`, uitslag per hoofdstuk (oranje < 70%). **Naast elkaar leren** (`SAMEN` in bouw.py → `D.samen`, knop `#psamenplan`, `samenScreen()`): één volgorde door A en B (q0, a1, q1, a2, …, q7) met per stap het verband; stap klaar = leerpad + oefenronde 8/10, ook van het andere deel (`andereS(KEY)` leest de opslag van de andere pagina); `samenGo` opent de eerste open routestap van dat hoofdstuk, op de andere pagina via `#h=<hid>`; daarna terug naar het plan (`SAMENON`). Nieuwe cursus op dezelfde bouwer: map in `cursus-bron/<map>/` met eigen `spel.json`, regel in `DELEN`; zonder `gw` verdeelt bouw.py de gewichten zelf (eind feit 6, blitz 6, toets 8 + rest; per hoofdstuk lp/pr/kamp 2/podcast); het samen-plan alleen bij quantum/ai. Quantum-home heeft via `extra` (DELEN, `{{EXTRA}}`) een knop naar het filmpje. Bergen: De koude koelkast (A), De servertoren (B), kampnaam uit de eindcheck van de bron.
  **Proeffilmpje** `film-qubit.html` (los, met de hand gemaakt, `film-qubit-v1`): "Wat is een qubit?", 7 scènes / 21 zinnen (±86 s) uit q1 kaartjes 1-4, geanimeerde
  SVG + ondertitels + voorlezer via speechSynthesis (stemkeuze als geschiedenis, `leren-stem`; volgende zin pas na de stem, zonder stem vaste tijd per zin; "qubit" →
  "kjoebit" voor de stem), knoppen ▶/⏸ ⏮ ⏭ tempo 🔊, 2 checkvragen, terug naar quantum.html. Scène = `{naam, zinnen, teken(z, t)}`: bij meer filmpjes de speler naar een gedeelde film.js.
  **Filmpje 2** `film-taalmodel.html` (`film-taalmodel-v1`, kopie van de speler): "Hoe werkt een taalmodel?", 7 scènes / 19 zinnen (±100 s) uit a1 kaartjes 1-4 (aanvullen, kansen met link naar de qubit-munt, tokens, trainen, hallucineren), knop op ai.html via `extra`; stem zegt "procent"/"kwantum". Nu twee kopieën van de speler: bij een derde filmpje eerst film.js maken.
  q6 kaartje 8 "Wat als het slot breekt? Drie scenario's" (op tijd / te laat / splitsing, bank tegenover bitcoin, Ga dieper ‘crypto is lucht’ = al het geld is vertrouwen; Marcels vraag, dec) met M9-M12.

- **Nieuws uitgelegd** (`nieuws.html`, `nieuws-v1`, blok Voor iedereen; dec 2026): echte nieuwsberichten van de week uitgelegd, op dezelfde bouwer als Quantum & AI
  (`cursus-bron/nieuws/<n>-*.md` + eigen `spel.json`, DELEN `nieuws`, pre `n`, automatische gewichten). Week 49: n1 cadeaukaarten-hack (Intersolve, Deployteq,
  ketenrisico, nepmails, Cyberbeveiligingswet) en n2 NSA-advies post-quantum + verklaring Anthropic/OpenAI (5 dec; meld steeds dat Claude van Anthropic is).
  Regels: **feiten en claims apart** ("volgens het bedrijf"), alleen wat via meerdere bronnen bevestigd is, onbevestigde berichten weglaten of als LACUNE noemen,
  bronnen met datum onderaan. Nieuw bericht = nieuw genummerd md-bestand (of een oud weghalen), titel/sub in DELEN bijwerken (weeknummer) en opnieuw bouwen.

- **Veilig online** (`veilig.html`, `veilig-online-v1`, Voor iedereen): 7 hoofdstukken v1-v7 (aanvallers, sleutels/2FA/passkeys, bankfraude, apparaten/back-up,
  zelfcheck in blokjes van 10 min, werk, draaiboek als het gebeurt), bron `cursus-bron/veilig/`. Privé + werk **generiek**: geen werkgever, bank of echte gegevens
  (openbare repo); bedragen zijn verzonnen voorbeelden. Verwijst naar AI 3-5 en Quantum 4-5 in plaats van te herhalen. Berg De vesting.
- **Beginnetjes** (Voor iedereen, elk 2 hoofdstukken, `cursus-bron/<map>/`): `muziek.html` (m1-m2, plaatjes via `bouw/maakfig_muziek.py`), `schaak.html` (s1-s2,
  `bouw/maakfig_schaak.py` met `bord({'e1':'K'}, pijlen, stippen, ...)`; stukken met U+FE0E zodat iOS er geen emoji van maakt), `italiaans.html` (i1-i2, geen
  plaatjes). Geluidswensen staan als `> LACUNE: GELUID: …` in de bron (komen bij de bronnen); geluid zelf later, met `js/muziek.js` uit de spelletjes-repo.
- **Procenten naar rato** (dec, Bens wens): in het sjabloon (alle cursussen), de biologie-engine-pagina's, nlt, bsm, spreadsheet en nederlands telt een halve stap mee via `rDeel(r)` (oefenronde S.b/doel, spel, blitz/15, examen/0,7, open/0,6, proeftoets (cijfer−1)/6, kamp klimPct; leerpad/podcast alleen heel); `pct()` afgerond, 100 pas als alles gehaald. Routescherm: ‘Gehaald! +x%’ alleen als er een stap bij kwam (`RT.d0`), anders ‘Goed bezig: +x%’. Oude pagina's met afgelopen toetsen (biologie, engels U3, frans-5, geschiedenis, natuurkunde, scheikunde H1/H2, wiskunde H2) tellen nog per hele stap.
- Oefenronde-doel (sjabloon): `rN(id)` = aantal vragen in de ronde (max 10), `rDoel(n)` = 80% naar boven afgerond (7 van 8). Routetekst, eindscherm en de knop ‘Oefenen x/n’ gebruiken die, nooit vast ‘8/10’ (Marcel zag 8 vragen met doel 8/10).
- Oefenronde en kamp putten uit dezelfde vragen: houd per hoofdstuk **± 14 vragen** (AI a1-a4 aangevuld van 8 naar 14, dec; Marcel zag in oefenronde en kamp precies dezelfde 8). Nog te doen: a6 (9) en quantum q1-q7 (10-11). Uitleg bij AI-meerkeuze verwijst naar letters (A., B en C:): `letters_weg()` in bouw.py vervangt die door ‘begin van de optie…’, want opties worden gehusseld; staan er letters als namen in de opties (AI A en AI B), dan niet: schrijf die uitleg zonder letters.
- Stoppen halverwege een ronde (sjabloon, `quiz`): eerst `confirm` ‘Je bent bij i van de n … Toch stoppen?’ (Marcel stopte per ongeluk bij 7 en verloor zijn vinkje).
- `typOk` (sjabloon): extra woorden in een typantwoord tellen alleen als **hele woorden** uit de vraag (eerst gaf 'come stai' goed bij 'come sta').

## Leerlogboek en scores (gedeeld met deweef/spelletjes)
- `leerlog.js` staat in de `<head>` van elke vakpagina (vóór de andere scripts). Per bezoek stuurt het stil één
  regel (wie, vak, actieve minuten, wat erbij kwam, stand) met `sendBeacon` naar het Apps Script van het
  scorebord: `BORD_URL` in `deweef/spelletjes`, code in `extra/scorebord.gs` (`doPost`, `actie=leer`).
  Tabblad 'Leerhoek' in Marcels Google-spreadsheet. Ben en Dana mogen hier niets van merken: geen meldingen.
- Marcel kijkt mee in de **Scores-app**: https://deweef.github.io/spelletjes/scores/ (code in de
  spelletjes-repo, met geheim woord). Lees voor het script en de app de `CLAUDE.md` van deweef/spelletjes.
- Een nieuwe vakpagina: zet `<script src="leerlog.js"></script>` in de head, gebruik een eigen KEY, zet het
  bestand in `VAK` van `scores/index.html` (spelletjes-repo) voor een mooie naam.
- Wijzig je `extra/scorebord.gs`: Marcel moet de code zelf in Apps Script plakken en
  Implementeren → Implementaties beheren → potlood → **Nieuwe versie** kiezen (niet "Nieuwe implementatie",
  dan verandert de URL). Zet de volledige code dan in de chat.

## Werkwijze
- **Werk deze CLAUDE.md bij in dezelfde commit als de wijziging** (nieuw onderdeel, nieuwe afspraak, of een les uit
  een fout), zodat een nieuwe sessie altijd de laatste stand kent.
- **Controle-agent** (Marcels wens, dec): laat bij elk nieuw onderdeel vóór ‘klaar’ een aparte agent alles nalopen (plaatjes renderen en vergelijken met de tekst, feiten, goede/foute opties); die rapporteert alleen, jij verbetert. Eerste ronde op schaak/muziek/italiaans vond o.a. herdersmat-tip ‘paard op f6’ (juist de blunder), ‘grazie’ = 2 lettergrepen, 3/4 vs 6/8. Schaakplaatjes: `licht` = gele ring (veldkleur blijft zichtbaar), `blok` = blauwe ruit (ertussen zetten), pijl met 4e getal = opzij schuiven, `trim` = pijl begint buiten het stuk.
- Wijzigingen direct op `main` (dan staat het binnen een minuut live), maar pas na een test in de browser.
- Testen: start een `http.server.ThreadingHTTPServer` (met `request_queue_size = 128`) in de map en gebruik
  Playwright met Chromium (`executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'`,
  `args: ['--headless=new']`). Zet in `addInitScript` `leren-ok` (de hash uit `index.html`) en `leren-wie`.
  script.google.com is vanuit de cloud niet bereikbaar: vang het af met `context.route` en een nagemaakt
  antwoord. Let op fouten in de console.
- Na een grote wijziging: kort uitleggen wat er te zien is, in gewone taal (Marcel is geen programmeur).
- **Begrippenlijst van school** (afspraak 9 dec): heeft de school een begrippenlijst (Ben stuurde die van biologie T2/T3), dan bevat `BEGR`/de blitz
  **precies** die begrippen met die omschrijvingen. Vraag bij een nieuw hoofdstuk eerst of zo'n lijst er is; zelf begrippen uit het boek halen
  maakte het te ruim en verwarrend.
- Lesstof voor een nieuw vak: Marcel zet foto's of pdf's van het boek in OneDrive onder
  `Documenten/Claude Code/Leren/<vak>/`. Haal ze daar zelf op met de Microsoft 365-connector
  (`sharepoint_folder_search` / `read_resource`) in plaats van om uploads te vragen.

- **Kwistraining 2026**: kaart in hetzelfde blok onder KINK, linkt naar `/spelletjes/kwis/` (staat in de repo deweef/spelletjes, uitleg `kwis/LEESMIJ.md`). Mag weg na 29 dec 2026.
- **KINK-afspeellijst** (`kink.html`, alleen Marcel (en Anja), blok `<section data-who="marcel">`, dec 2026): keuzetool voor een Spotify-afspeellijst. Data `kink-artiesten.json`
  (± 1380 artiesten uit KINK 1500 2010/2019-2025, Album Top 1000, KINK 500, Playlist of the Year, plus Pinguin Radio: Snob 2000 2012-2026 en Top 150 van de IJsberg (nieuwe artiesten alleen uit de IJsberg of ≥ 8 jaargangen Snob); gebouwd in de repo deweef/Muziek, `spotify/kink/scripts/keuzedata.py`).
  Per 5 of 10 artiesten (keuze `per`, door elkaar: elke pagina één per tiende van de ranglijst, vaste hash-hussel) nummers aanvinken, eigen nummer, ‘Niet opnemen’, artiest op Spotify (zoeklink), ▶ per nummer. Opslag `kink-keuzes-v1` = {c:{sleutel:{tr,e,st}}, own, p}
  (leerlog synchroniseert hem).
  **Swipe-modus** (knop 🎧 Swipen, `kink-swipe.js?v=N`, scherm `#sw`; Dana's idee): per band alle nummers langs (rechts = nummer bewaren, links = niet, ‘Klaar met band ⏭’ = door naar de volgende band; voortgang binnen een band in `i`),
  keuzes in dezelfde `kink-keuzes-v1` (st 'ja'/'nee', titel in `tr`; album-artiest: gevonden titel in `e`). A = Spotify Web API met Marcels eigen
  Spotify-app (`SPOTIFY_ID` bovenin kink-swipe.js, PKCE-login, redirect = kink.html, tokens in `leren-spotify` zodat ze niet synchroniseren):
  `PUT /me/player/play`, dan duur uit `/me/player/currently-playing` en `PUT /me/player/seek` naar 45% (eigen dev-app krijgt 403 op `/search`, dus geen catalogus-opvragen; ontbrekende id's vult Claude vooraf in de data), apparaat = iPhone uit `/me/player/devices`. Hoesje (album.images) komt uit diezelfde `currently-playing`-respons, niets opgeslagen. Start: lengte uit `/tracks?ids=` vooraf (vooruit), dan meteen op 45%; anders op 1:00 en daarna seek. Volume-fades alleen als het toestel supports_volume heeft (iPhone niet). Per nummer willekeurig (vaste hash van artiest+nummer) een speler: LP, cd, cassette, oude radio met VU-meter of speakers, met het hoesje erin. ▶ in de gewone lijst speelt met login via dezelfde API (klik-handler in kink-swipe.js), anders de Spotify-link.
  B = reserve zonder inloggen: Spotify Embed IFrame API (iPhone: zelf op ▶ tikken, 30 s-fragment). ‘Keuzes kopiëren’ geeft tekst om in de chat te plakken (reserve). Claude leest de keuzes zelf via `?actie=stand&naam=marcel` (sleutel `v2-kink-keuzes-v1`; script.google.com en script.googleusercontent.com staan sinds 21 dec in het netwerk van de cloudsessie) en maakt de lijst via de Spotify-connector.

## Valkuilen (uit eerdere fouten)
- Meerkeuze-opties altijd husselen. `opt4()` zet het goede antwoord vooraan; `ask()` husselt zelf, maar wie opties
  rechtstreeks met `mcButtons()` toont moet `shuffle()` gebruiken (de Kolommentabel had altijd het goede antwoord
  bovenaan).
- Code die midden in het script draait mag nog geen `$`, `S` of andere `const`'s van verderop gebruiken (dan stopt
  het hele script: "Cannot access '$' before initialization"). Koppel knoppen in `renderHome`/`routeBox`, of zet
  de code onderaan.
- Controleer of een klassenaam al bestaat voordat je hem gebruikt (`.drie`, `.kc` en `.bk` waren al bezet in H1).
  In `engels.html` heeft `.gt` een `min-width:480px`: gebruik voor smalle tabellen een eigen klasse.
- Tabellen in een smalle kolom: de algemene regel `overflow-wrap:anywhere` breekt woorden middendoor; zet hem lokaal
  uit, of zet de tabel buiten de lijst op volle breedte.
- Iets toevoegen aan `TH.*.h` komt ook terecht in kaartjes die die theorie al overnemen (`${TH.schema.h}` in
  "Het rekenschema", `TH.gehalte.h` in "Gehaltes"): voeg het daar dan niet nog eens toe (dubbel).
- Gebruik in een kaartje geen begrip dat pas later uitgelegd wordt ("En M (molair)" in 0b rekende met mol, die pas in
  1.2 komt; Ben snapte het niet). Noem het dan kort ("leer je in 1.2") en houd het bij het rekentrucje. Voorbeelden in
  genummerde stappen met wat je uitrekent ("mL naar liter", "per liter"), plus een "snap je het zo?"-check in gewone taal.
- Een uitleg bij een meerkeuzevraag moet ook zeggen waarom de foute opties fout zijn, vooral als een foute optie "ook
  lijkt te kloppen" (NH₃ → N + H₃ telt goed, maar N en H komen alleen als N₂ en H₂ voor). Kloppend maken = eerst de goede
  formules (de zeven per twee: H₂ N₂ O₂ F₂ Cl₂ Br₂ I₂), dan pas de grote getallen.
- Atoomnotatie zoals in het boek: massagetal en atoomnummer **recht boven elkaar** (³⁷₁₇Cl), niet met `<sup>`+`<sub>` (dat staat
  schuin). Gebruik `isoGetal(A, Z)` / `isoNot(s, A, q)` met klasse `.iso` (scheikunde-h1.html).
- Een rekenvraag geeft alles wat je nodig hebt of zegt waar het staat: atoommassa's erbij ("Atoommassa's (u): Cu 63,55 · O 16,00", Binas
  tabel 99), uitleg in stappen. Massa%-vragen via `massaProcVraag(f)`; `klimInit` werkt eerder opgeslagen bergvragen bij. Een MC-vraag kan
  een 7e veld hebben (extra regel onder de vraag, bijv. atoommassa's) zonder dat de vraag-id (`m[1]`) verandert.
  Noem je een stof bij naam (butaan), zet de formule erbij (7e veld "Butaan = C₄H₁₀"): Marcel wist niet welke formule bij butaan hoorde.
- Gebruik `·` nooit als scheidingsteken tussen getallen: in scheikunde betekent het **keer** (Marcel las "3 g · 10,74 g" als vermenigvuldigen).
  De behoud-van-massa-vragen (`GENS.behoud`) tonen daarom een tabel vóór/na de pijl en een uitleg in stappen (eerst de volle kant optellen,
  dan aftrekken wat er aan de kant van het vraagteken al staat); oude bergvragen met `·` worden in `klimInit` vervangen.
  De helft van de behoud-vragen is een som in een zin (`behoudZin()`, namen in `STOFNAAM`, tabel `kolTab`): gewoon, gas ontsnapt/komt uit
  de lucht (magnesium, kalksteen, roest, vergisting) of er blijft iets over. Kaartje "Een som in een zin: maak twee kolommen" (in `LEES`).
- Edelheid (scheikunde H2): Ca is onedeler dan Mg. Na en Ca wisselen: in de proef met water Na heftiger, in Binas tabel 48 Ca onedeler.
  Daarom staan Na en Ca nooit samen in de Metalenrace (Ben zag het verschil met Binas).
- Zoutnamen zonder di/tri (aluminiumchloride, niet -trichloride): leg steeds uit **waarom** (ladingen leggen de verhouding vast; bij
  moleculen niet, CO/CO₂). Staat in `TH.naam` en in de uitleg van de naamvraag (Ben vroeg "waarom geen trichloride?").
- Opties van ‘Even checken’ op leerpad-kaartjes gingen door `esc()`, waardoor C<sub>3</sub>H<sub>8</sub> als code verscheen (Ben, dec). Nu: opties met `<sub>`/`<sup>`/`<b>`/`<i>` worden als HTML getoond, de rest blijft ge-escaped (in alle pagina's en het sjabloon).
- Bekijk nieuwe schermen altijd op telefoonbreedte (390 px), in licht én donker, voordat je ze live zet.

### Dana-lijst (in opbouw)
`dana-verzamel.html` haalt met Marcels Spotify-login (dev-app, Client ID in kink-swipe.js) per artiest alle nummers op: `/search` (artiest), `/artists/{id}/albums?include_groups=album,single,appears_on`, `/albums/{id}/tracks`. Live/remix/acoustic/demo e.d. eruit, ontdubbeld op titel (albumversie wint), Dolly Parton max. 50 via zoeken. Per artiest bewaard als localStorage `dana-a-NN` = `{a,id,t:[[trackId,titel,meeartiesten,jaar]]}` en dus gesynct (`v2-dana-a-NN`, lees via `?actie=stand&naam=marcel`). Personal-tier: quota per ontwikkelaarsaccount (alle apps samen, limieten geheim; batch-by-ID telt per item), 429 met reason QUOTA_EXCEEDED = stoppen tot later. `spotify-test.html` toont welke Web API-endpoints de dev-app mag (top-tracks: 403).
