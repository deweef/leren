# BOUW: paginanaam = veilig-h2.html | titel = "Veilig online: je sleutels"
# Wachtwoorden, een wachtwoordmanager, tweestapsverificatie en passkeys: hoe je de deuren naar je accounts op slot doet, waarom sms-codes zwakker zijn, en hoe je checkt of je e-mailadres gelekt is.

Stand van zaken: begin december 2026.

## Leerdoelen
Na dit hoofdstuk kun je…
1. uitleggen waarom hetzelfde wachtwoord op meerdere plekken het grootste wachtwoordprobleem is;
2. uitleggen wat een wachtwoordmanager doet en waarom dat veiliger is dan alles onthouden;
3. tweestapsverificatie uitleggen en de vormen rangschikken: sms, app-code, pushmelding, passkey of beveiligingssleutel;
4. in gewone taal uitleggen hoe een passkey werkt en waarom hij niet te phishen is;
5. uitleggen waarom je e-mail de hoofdsleutel is, en met Have I Been Pwned checken of je adres in een datalek zit.

## Leerpad (kaartjes)

### Kaartje 1 — Het echte probleem: één sleutel voor alle deuren
**Uitleg.** Het grootste wachtwoordprobleem is niet dat wachtwoorden te kort zijn, maar dat mensen **hetzelfde wachtwoord** op veel plekken gebruiken. Lekt een kleine webwinkel uit (en dat gebeurt aan de lopende band), dan proberen criminelen dat e-mailadres plus wachtwoord automatisch uit bij duizenden andere sites: je mail, je sociale media, je webwinkels. Dat heet **credential stuffing**: inloggegevens "proppen" in elke deur die ze vinden.
**Beeld.** Eén sleutel voor je voordeur, je auto, je kluis en je fietsenhok. Verlies je hem bij het fietsenhok, dan staat ook je kluis open.
**Snap je het zo?** Je gebruikt overal hetzelfde sterke wachtwoord. Een oude hobbysite lekt. Waarom is je mail nu in gevaar? → Omdat criminelen je gelekte combinatie automatisch uitproberen bij je mailprovider, en daar past hij ook.
**Kies.** Goed: Je gelekte combinatie wordt ook bij je mail uitgeprobeerd | Fout: De hobbysite stuurt je wachtwoord door naar je mail | Een sterk wachtwoord kan niet uitlekken, dus geen gevaar | Je mail raakt besmet met een virus van die site
**Ga dieper.** Sites slaan wachtwoorden als het goed is niet leesbaar op, maar als **hash**: een soort vingerafdruk waaruit je het wachtwoord niet direct terugrekent. Toch worden zwakke en veelgebruikte wachtwoorden uit gelekte hashes snel teruggevonden, omdat aanvallers miljarden gokpogingen per seconde kunnen doen. Een lang, uniek wachtwoord overleeft dat; "Zomer2026!" niet.

### Kaartje 2 — Een goed wachtwoord: lang wint van ingewikkeld
**Uitleg.** Een goed wachtwoord is vooral **lang en uniek**. Vier of vijf willekeurige woorden achter elkaar ("paraplu-kameel-oktober-friet") zijn sterker én makkelijker te onthouden dan "P@ssw0rd!". Vreemde tekens helpen een beetje, lengte helpt veel meer. Maar eerlijk: voor honderd accounts een uniek, lang wachtwoord verzinnen en onthouden lukt niemand. Daarom het volgende kaartje.
**Beeld.** Een fietsslot met 4 cijfers heeft 10.000 standen. Eén cijfer erbij geeft 100.000. Elke extra positie vermenigvuldigt het aantal mogelijkheden: lengte is een vermenigvuldiger, een uitroepteken aan het eind een klein trucje dat iedereen kent.
**Snap je het zo?** Wat is sterker: "Amsterdam1!" of "lantaarn wolk tandpasta fiets"? → Het tweede: langer, en geen bekend woord met het gebruikelijke cijfer en uitroepteken erachter.
**Kies.** Goed: lantaarn wolk tandpasta fiets | Fout: Amsterdam1!, want het heeft een cijfer en een teken | Ze zijn allebei even sterk | Dat hangt af van de website
**Ga dieper.** Aanvallers gokken niet letter voor letter, maar beginnen met lijsten van gelekte wachtwoorden en veelgebruikte patronen (woord + jaartal + uitroepteken). Alles wat "menselijk logisch" is, staat hoog op die lijst. Echt willekeurig gekozen woorden (met een dobbelsteen of door een programma) vallen daarbuiten. De Amerikaanse standaard NIST raadt sinds 2024 ook af om mensen te dwingen hun wachtwoord elke paar maanden te veranderen: dat leidt alleen tot "Zomer2026!" en daarna "Herfst2026!".

### Kaartje 3 — De wachtwoordmanager: een kluis die onthoudt voor jou
**Uitleg.** Een **wachtwoordmanager** is een app die voor elk account een lang, willekeurig wachtwoord maakt en onthoudt. Jij onthoudt er nog maar één: het **hoofdwachtwoord** van de kluis (en zet daar tweestapsverificatie op). De manager vult je wachtwoord automatisch in, en hij doet dat **alleen op de echte site**. Op een nepsite met een net iets andere naam vult hij niets in. Dat is een gratis waarschuwing.
**Beeld.** Een sleutelkastje met honderd verschillende sleutels, dat alleen opengaat met jouw ene grote sleutel. En het kastje geeft nooit de sleutel van je huis aan een deur die er alleen op lijkt.
**Snap je het zo?** Je wachtwoordmanager vult op een inlogpagina van "je bank" ineens niets in. Wat kan dat betekenen? → Dat je op een nepsite zit: de manager herkent het adres niet als de echte bank.
**Kies.** Goed: Je zit misschien op een nepsite met een ander adres | Fout: De manager is kapot en moet opnieuw worden geïnstalleerd | De bank heeft je wachtwoord gewijzigd | Je moet het wachtwoord dan maar zelf intypen
**Ga dieper.** Er zijn ingebouwde managers (in je telefoon of browser) en losse apps. Beide zijn veel beter dan hergebruik. Losse apps werken vaak makkelijker op verschillende merken apparaten en kunnen ook notities en passkeys bewaren. Goede managers versleutelen de kluis op jouw apparaat, zodat de aanbieder zelf je wachtwoorden niet kan lezen. Is de kluis van een aanbieder ooit gestolen, dan hangt alles af van de sterkte van je hoofdwachtwoord: maak dat dus lang (een zin van vijf woorden of meer). Schrijf het hoofdwachtwoord gerust op papier en leg dat op een veilige plek thuis: een inbreker in je huis is een veel kleiner risico dan een vergeten hoofdwachtwoord.

### Kaartje 4 — Tweestapsverificatie: een tweede slot op de deur
**Uitleg.** Met **tweestapsverificatie** (ook: 2FA of MFA) heb je naast je wachtwoord nog iets anders nodig om in te loggen: meestal iets dat je **hebt** (je telefoon, een sleuteltje) of iets dat je **bent** (vingerafdruk, gezicht). Lekt je wachtwoord uit, dan staat de aanvaller toch nog voor een dicht tweede slot. Dit is de maatregel die het meest oplevert voor de minste moeite. Zet hem als eerste aan op je **e-mail**, daarna op alles waar geld of identiteit aan hangt.
**Beeld.** Een kluis bij de bank met twee sleutels: één van jou en één van de bank. Eén sleutel stelen is niet genoeg.
**Snap je het zo?** Iemand heeft je wachtwoord uit een datalek, maar je hebt tweestapsverificatie aan met een app op je telefoon. Kan hij inloggen? → Meestal niet: hij mist de code uit de app op jouw telefoon (tenzij hij jou overhaalt die code te geven).
**Kies.** Goed: Meestal niet: hij mist de code op jouw telefoon | Fout: Ja, met het wachtwoord kan hij gewoon binnen | Ja, de app-code staat ook in het datalek | Nee, nooit, ook niet als jij de code geeft
**Ga dieper.** De drie "factoren" zijn: iets wat je **weet** (wachtwoord, pincode), iets wat je **hebt** (telefoon, pas, sleutel) en iets wat je **bent** (vingerafdruk). Echte tweestap gebruikt twee verschillende soorten. Twee wachtwoorden achter elkaar is dus geen tweestapsverificatie. Belangrijk: maak bij het aanzetten **herstelcodes** aan en bewaar die (op papier of in je wachtwoordmanager). Zonder die codes kun je jezelf buitensluiten als je telefoon kwijt is.

### Kaartje 5 — Niet elke tweede stap is even sterk
**Uitleg.** Van zwak naar sterk:
1. **Sms-code:** beter dan niets, maar het zwakst. Een oplichter kan je overhalen de code voor te lezen, je nummer kan via een truc bij de provider naar zijn simkaart worden overgezet (**simswap**), en een nepsite kan de code die jij intypt direct doorsturen.
2. **Code uit een app** (authenticator-app): beter, want niet te onderscheppen via het telefoonnet. Maar een nepsite kan de code nog steeds doorsturen als jij hem daar intypt.
3. **Pushmelding** ("Ben jij dit? Ja / Nee"): handig, maar pas op voor **meldingenbombardement**: een aanvaller stuurt er tientallen tot jij geïrriteerd op "Ja" tikt. Goede apps laten je een getal overtikken.
4. **Passkey of fysieke beveiligingssleutel:** het sterkst, want niet te phishen (volgend kaartje).
**Beeld.** Een sms-code is een briefje dat de postbode bezorgt: meestal goed, maar onderweg kan iemand meekijken of het briefje laten omleiden. Een passkey is een sleutel die alleen in het echte slot past.
**Snap je het zo?** Waarom is een sms-code zwakker dan een code uit een app? → Omdat sms via het telefoonnet gaat en je nummer met een simswap kan worden overgenomen; een app-code blijft op je eigen toestel.
**Kies.** Goed: Je nummer kan met een simswap worden overgenomen | Fout: Sms-codes zijn korter en dus te raden | Een sms komt vaak te laat aan | Apps zijn altijd duurder en dus beter
**Ga dieper.** Bij een **simswap** belt of bezoekt de oplichter je provider, doet zich voor als jou en vraagt een nieuwe simkaart "omdat de oude kwijt is". Lukt dat, dan valt jouw telefoon stil en krijgt hij al je sms'jes en oproepen. Providers zijn hier strenger op geworden, maar het blijft een zwak punt. Teken van een simswap: je telefoon heeft ineens geen bereik meer terwijl anderen dat wel hebben. Bel dan meteen je provider (vanaf een ander toestel) en daarna je bank.

### Kaartje 6 — Passkeys: inloggen zonder wachtwoord, en niet te phishen
**Uitleg.** Een **passkey** vervangt het wachtwoord door een sleutelpaar dat je telefoon of computer zelf maakt. Het **geheime deel** blijft op jouw apparaat (of in je wachtwoordmanager) en verlaat dat nooit. De website krijgt alleen het **openbare deel**. Bij het inloggen stuurt de site een raadseltje; je apparaat lost het op met het geheime deel, nadat jij je vingerafdruk, gezicht of pincode van het toestel hebt gegeven. De site controleert het antwoord met het openbare deel. Er is dus **geen wachtwoord dat kan uitlekken of dat je kunt voorlezen**.
**Waarom niet te phishen?** Een passkey is vastgeknoopt aan het **echte webadres** van de site. Op "mijnbank-veilig.com" heeft je telefoon gewoon geen passkey, dus er valt niets te stelen of door te sturen, hoe echt de nepsite er ook uitziet.
**Beeld.** Een sleutel die alleen in één slot ter wereld past, en die je nooit uit handen geeft: je steekt hem zelf in het slot en draait. Een nepdeur heeft dat slot niet, dus je sleutel doet daar niets.
**Snap je het zo?** Je komt op een perfecte nepsite van je webwinkel. Waarom kan de oplichter je passkey niet buitmaken? → Omdat de passkey alleen werkt voor het echte adres en het geheime deel nooit je apparaat verlaat.
**Kies.** Goed: De passkey werkt alleen voor het echte adres | Fout: De nepsite kan de passkey wel kopiëren | Hij werkt alleen als je je pincode deelt | Passkeys zijn langer dan wachtwoorden
**Ga dieper.** Passkeys zijn gebouwd op de open standaarden FIDO2 en WebAuthn. Er zijn **gesynchroniseerde** passkeys (via je Apple-, Google- of Microsoft-account of je wachtwoordmanager, zodat ze op al je apparaten staan) en **apparaatgebonden** passkeys (bijvoorbeeld op een fysieke beveiligingssleutel die je in de usb-poort steekt). Gesynchroniseerd is handiger; dan is wel je Apple/Google/Microsoft-account of wachtwoordmanager de hoofdsleutel geworden, dus beveilig die extra goed. De Amerikaanse NIST rekent gesynchroniseerde passkeys sinds 2025 ook tot phishingbestendige inlogmethoden. Volgens de FIDO Alliance (de industrie zelf, dus met een belang) waren er in 2026 miljarden passkeys in gebruik. Nadeel: nog niet elke site biedt ze aan, en sommige sites laten naast de passkey ook nog het oude wachtwoord bestaan.

### Kaartje 7 — Je e-mail is de hoofdsleutel
**Uitleg.** Bijna elk account heeft een knop "wachtwoord vergeten". Die stuurt een link naar je **mail**. Wie je mail heeft, kan dus overal je wachtwoord resetten: webwinkels, sociale media, soms zelfs je wachtwoordmanager-account of je Apple/Google-account. Daarom krijgt je mailaccount de beste bescherming die je hebt: een uniek lang wachtwoord, tweestapsverificatie (liefst passkey of app), en een actueel **herstelnummer en hersteladres** dat van jou is.
**Beeld.** Het sleutelkastje van een hotel: daar hangen de reservesleutels van alle kamers. Wie het kastje opent, komt overal binnen.
**Snap je het zo?** Waarom heb je weinig aan een sterk wachtwoord bij je webwinkel als je mail slecht beveiligd is? → Omdat iemand met toegang tot je mail via "wachtwoord vergeten" toch dat webwinkelwachtwoord kan veranderen.
**Kies.** Goed: Via 'wachtwoord vergeten' verandert iemand dat wachtwoord toch | Fout: Webwinkels sturen je wachtwoord altijd in de mail mee | Een sterk wachtwoord is na een jaar verlopen | Je mail en webwinkel delen hetzelfde wachtwoord
**Ga dieper.** Kijk af en toe in je mailinstellingen naar **doorstuurregels** en **gekoppelde apparaten**. Een slimme aanvaller die even binnen was, zet soms stil een regel aan die al je mail ook naar hem doorstuurt. Dan kan hij meelezen, ook nadat jij je wachtwoord hebt veranderd. Kijk ook welke apps toegang hebben tot je account ("verbonden apps") en haal weg wat je niet kent.

### Kaartje 8 — Check: is mijn e-mailadres gelekt?
**Uitleg.** **Have I Been Pwned** (haveibeenpwned.com, "ben ik gepakt?") is een gratis, al jaren bestaande dienst van een bekende beveiligingsonderzoeker. Hij verzamelt bekende datalekken. Je typt je e-mailadres in en ziet in welke lekken het voorkomt, en **welke gegevens** daar bij lekten (wachtwoord, telefoonnummer, adres, geboortedatum). Je kunt je ook aanmelden voor een melding bij een nieuw lek.
**Wat doe je met de uitkomst?**
- Wachtwoord gelekt bij een site? Verander dat wachtwoord, en overal waar je hetzelfde gebruikte.
- Telefoonnummer of adres gelekt? Je kunt het niet "terughalen", maar wees extra alert op berichten die je naam en gegevens noemen (zie hoofdstuk 1, kaartje 4).
- Niets gevonden? Fijn, maar geen garantie: niet elk lek is bekend.
**Beeld.** Een lijst van alle gestolen sleutelbossen die de politie ooit vond. Staat jouw sleutel erop, dan vervang je dat slot.
**Snap je het zo?** Have I Been Pwned zegt dat je adres in drie lekken zit, met wachtwoorden. Wat doe je als eerste? → De wachtwoorden van die accounts veranderen, en overal waar je hetzelfde wachtwoord gebruikte; en tweestapsverificatie aanzetten.
**Kies.** Goed: Die wachtwoorden veranderen, overal waar je ze gebruikte | Fout: Een nieuw e-mailadres aanmaken en het oude laten | Niets: het lek is al voorbij | Op de link in de waarschuwingsmail klikken
**Ga dieper.** Er is ook een onderdeel **Pwned Passwords**: daarmee checkt bijvoorbeeld een wachtwoordmanager of een wachtwoord in een lek voorkomt, zonder het wachtwoord te versturen. Je apparaat rekent de vingerafdruk (hash) uit en stuurt alleen de eerste vijf tekens daarvan. De dienst geeft alle gelekte vingerafdrukken terug die zo beginnen, en jouw apparaat kijkt zelf of de jouwe erbij zit. Die truc heet **k-anonimiteit**. Veel wachtwoordmanagers hebben zo'n check ingebouwd ("gelekte wachtwoorden" of "wachtwoordcontrole").

## Oefenvragen

**M1** V: Wat is het grootste risico van hetzelfde wachtwoord op veel sites?
A: Lekt één site, dan kunnen criminelen met die combinatie ook bij je andere accounts.
Fout: Je vergeet het sneller | Sites blokkeren je als ze het merken | Het wachtwoord slijt na een tijd.
💡 Denk aan één sleutel voor al je deuren. Wat gebeurt er als je hem bij één deur verliest?
U: Bij credential stuffing proberen criminelen gelekte combinaties automatisch op veel sites. Vergeten is juist minder waarschijnlijk bij één wachtwoord, sites merken hergebruik niet, en "slijten" bestaat niet.

**M2** V: Welk wachtwoord is het sterkst?
A: kameel paraplu oktober friet
Fout: Amsterdam2026! | P@ssw0rd | Welkom123
💡 Wat telt meer: een paar vreemde tekens, of veel meer lengte zonder herkenbaar patroon?
U: Vier willekeurige woorden zijn lang en volgen geen bekend patroon. "Amsterdam2026!" is woord + jaartal + uitroepteken, precies wat aanvallers eerst proberen. "P@ssw0rd" en "Welkom123" staan bovenaan elke lijst met gelekte wachtwoorden.

**M3** V: Wat doet een wachtwoordmanager?
A: Hij maakt en onthoudt voor elk account een uniek, lang wachtwoord; jij onthoudt alleen het hoofdwachtwoord.
Fout: Hij verandert elke dag automatisch al je wachtwoorden | Hij maakt tweestapsverificatie overbodig | Hij stuurt je wachtwoorden per mail als je ze vergeet.
💡 Wat is het probleem dat hij oplost: sterke wachtwoorden maken, of ze onthouden?
U: Allebei: hij maakt sterke, unieke wachtwoorden en onthoudt ze. Dagelijks veranderen doet hij niet (en is niet nodig), tweestap blijft nuttig (ook op de manager zelf), en wachtwoorden per mail versturen zou juist onveilig zijn.

**M4** V: Je wachtwoordmanager vult op de inlogpagina van "je bank" niets in. Wat is de verstandigste gedachte?
A: Misschien zit ik op een nepsite; ik ga zelf naar de echte site of app.
Fout: De manager is kapot, ik typ het wachtwoord met de hand in | Dat is normaal bij banken, gewoon kopiëren en plakken | Ik zet de manager uit en probeer opnieuw.
💡 De manager vult alleen in op het adres dat hij kent. Wat zegt het als hij niets herkent?
U: Een manager koppelt je wachtwoord aan het echte webadres. Vult hij niets in, dan kan het een nepsite zijn. Met de hand intypen of plakken geeft je wachtwoord dan juist aan de oplichter. Soms is het een onschuldige wijziging, maar controleer eerst.


**M5** V: Welke vorm van tweestapsverificatie is het zwakst?
A: Een code per sms
Fout: Een passkey | Een fysieke beveiligingssleutel | Een code uit een authenticator-app
💡 Welke van deze gaat via het telefoonnet, waar een simswap je nummer kan overnemen?
U: Sms is het zwakst: simswap, voorlezen aan een oplichter, en doorsturen via een nepsite. Een app-code is beter (niet via het telefoonnet). Passkeys en fysieke sleutels zijn het sterkst, want ze werken alleen op de echte site.

**M6** V: Wat is een simswap?
A: Een oplichter laat jouw telefoonnummer op zijn simkaart zetten, zodat hij jouw sms'jes en oproepen krijgt.
Fout: Twee mensen die van telefoon ruilen | Een update waarbij je simkaart sneller wordt | Een app die je simkaart versleutelt.
💡 "Swap" betekent omwisselen. Wat wordt er omgewisseld, en wie heeft daar baat bij?
U: Bij een simswap overtuigt de oplichter je provider dat hij jou is en krijgt hij een nieuwe simkaart met jouw nummer. Daarmee ontvangt hij je sms-codes. Ruilen, sneller maken of versleutelen heeft er niets mee te maken.

**M7** V: Je krijgt 's nachts tien keer een melding "Wil je inloggen? Ja/Nee", terwijl je niets doet. Wat is er aan de hand?
A: Iemand heeft je wachtwoord en hoopt dat je uit irritatie op Ja tikt.
Fout: De app heeft een storing, tik op Ja om hem te stoppen | Je telefoon controleert of hij nog werkt | Dat is een normale beveiligingscheck van 's nachts.
💡 Wie probeert in te loggen als jij dat niet bent? En wat wil diegene dat jij doet?
U: Dit is een meldingenbombardement: iemand heeft je wachtwoord al en hoopt op een "Ja". Tik op Nee, verander je wachtwoord en meld het (op het werk bij IT). Op Ja tikken laat de aanvaller binnen.

**M8** V: Hoe werkt een passkey, in gewone taal?
A: Je apparaat bewaart een geheime sleutel die nooit weggaat en bewijst daarmee wie je bent; de site heeft alleen het openbare deel.
Fout: Het is een extra lang wachtwoord dat de site voor je onthoudt | Het is een sms-code die langer geldig is | Het is een foto van je gezicht die naar de site wordt gestuurd.
💡 Bij een passkey is er geen geheim dat over het internet gaat. Waar blijft het geheim dan?
U: Een passkey is een sleutelpaar: het geheime deel blijft op je apparaat, de site controleert met het openbare deel. Het is geen wachtwoord, geen sms-code, en je gezicht of vingerafdruk ontgrendelt alleen je eigen toestel; dat gaat niet naar de site.

**M9** V: Waarom kun je een passkey niet "phishen" op een nepsite?
A: De passkey is vastgeknoopt aan het echte webadres en werkt op een ander adres gewoon niet.
Fout: Omdat nepsites geen vingerafdrukscanner hebben | Omdat passkeys elke minuut veranderen | Dat kan wel, als de nepsite er echt genoeg uitziet.
💡 Je telefoon kijkt bij een passkey niet naar hoe de site eruitziet. Waar kijkt hij dan wel naar?
U: Je apparaat checkt het webadres, niet het uiterlijk. Op een nepadres is er geen passkey, dus er valt niets te stelen. De vingerafdruk zit op je eigen telefoon, passkeys veranderen niet elke minuut, en hoe echt de site eruitziet maakt niet uit.

**M10** V: Waarom moet je e-mailaccount de best beveiligde van allemaal zijn?
A: Via "wachtwoord vergeten" komt wie je mail heeft bij bijna al je andere accounts.
Fout: Omdat mail het duurste abonnement is | Omdat je bank je saldo per mail stuurt | Omdat mailproviders het wettelijk verplichten.
💡 Waar komen de resetlinks van al je accounts terecht?
U: Je mail is de hoofdsleutel: resetlinks komen daar binnen. Prijs, saldo per mail (doen banken niet) of een wettelijke plicht zijn niet de reden.

**M11** V: Have I Been Pwned zegt: je e-mailadres zit in geen enkel bekend lek. Wat betekent dat?
A: Fijn, maar geen garantie: niet elk lek is bekend of aan de dienst gemeld.
Fout: Je bent voor altijd veilig | Je wachtwoorden zijn sterk genoeg | Niemand kent je e-mailadres.
💡 Kan een dienst lekken tonen die nog niemand heeft ontdekt?
U: De dienst kent alleen gevonden en verwerkte lekken. Over de sterkte van je wachtwoorden zegt de uitslag niets, en je mailadres kan best bekend zijn zonder in een lek te staan.

**I1** (invul, woord) V: Een inlogmethode zonder wachtwoord, met een geheime sleutel op je apparaat die alleen op de echte site werkt, heet een … A: passkey (ook goed: toegangssleutel).
💡 Het Engelse woord is een samenvoeging van "pass" (zoals in password) en "key".
U: Een passkey: een sleutelpaar waarvan het geheime deel je apparaat nooit verlaat.

**I2** (invul, woord) V: Een app die voor elk account een uniek wachtwoord maakt en onthoudt, heet een … A: wachtwoordmanager (ook goed: password manager, wachtwoordkluis).
💡 Het is een soort beheerder (manager) voor je wachtwoorden.
U: Een wachtwoordmanager. Jij onthoudt alleen het hoofdwachtwoord.

**I3** (invul, woord) V: De truc waarbij een oplichter jouw telefoonnummer op zijn eigen simkaart laat zetten, heet een … A: simswap (ook goed: sim swap, simkaartfraude).
💡 Engels voor "simkaart omwisselen".
U: Een simswap. Daardoor krijgt de oplichter jouw sms-codes.

## Spel-ideeën
- **Sterk of zwak?** Sorteer inlogmethoden van zwak naar sterk: hetzelfde wachtwoord, uniek wachtwoord, + sms, + app, passkey.
- **Wat lekte er?** Een nagemaakte (fictieve) uitslag van een lekcheck; kies de juiste actie bij elk gelekt gegeven.

## Eindcheck ("berg"): alle doelen één keer
Alle vragen één keer goed. Aanbevolen bergnaam: "De sleutelbos".

## Bronnen en dateringen (stand 6 dec 2026)
- FIDO Alliance, uitleg passkeys en *Passkey Index* (oktober 2026); persbericht World Passkey Day 2026 (schatting van miljarden passkeys in gebruik; cijfer van de industrie zelf).
- NIST SP 800-63-4, *Digital Identity Guidelines* (definitief juli 2025): synced passkeys toegestaan op AAL2 en phishingbestendig bij juiste inzet; geen verplichte periodieke wachtwoordwissel; lengte boven complexiteitsregels.
- Have I Been Pwned (haveibeenpwned.com) en de uitleg van Pwned Passwords met k-anonimiteit (eerste 5 tekens van de SHA-1-hash). In 2026 werden nog steeds grote nieuwe lekken toegevoegd (o.a. "stealer logs", juni 2026).
- Simswap en meldingenbombardement (MFA-fatigue): voorlichting NCSC en Veiligbankieren.nl.
> LACUNE: hoe streng Nederlandse providers eind 2026 controleren bij het aanvragen van een vervangende simkaart (en of er een extra pincode/eSIM-check is) is niet per provider nagezocht.
