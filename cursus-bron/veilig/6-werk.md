# BOUW: paginanaam = veilig-h6.html | titel = "Veilig online: zwakke plekken op het werk"
# Hoe je in een organisatie naar zwakke plekken kijkt: phishing en MFA, rechten, patches, back-ups en ransomware, leveranciers, schaduw-IT, logging, incidentrespons, de Cyberbeveiligingswet, en welke vragen je aan IT stelt.

Stand van zaken: begin december 2026. Dit hoofdstuk is algemeen: het gaat niet over één bepaald bedrijf, en het is geen juridisch advies. Wat er in jouw organisatie geldt, check je bij IT, de securityverantwoordelijke of de jurist.

## Leerdoelen
Na dit hoofdstuk kun je…
1. als een aanvaller naar een organisatie kijken: wat zijn de meest gebruikte ingangen, en hoe zet je risico's in een tabel van kans × impact;
2. uitleggen waarom phishingbestendige MFA, least privilege en snel patchen de grootste winst geven;
3. uitleggen hoe ransomware werkt en wat een back-up "ransomwarebestendig" maakt;
4. de zwakke plekken buiten de eigen muren benoemen: leveranciers, schaduw-IT en eigen gebruik van AI-diensten;
5. in grote lijnen uitleggen wat de Cyberbeveiligingswet (de Nederlandse NIS2) vraagt, en goede vragen stellen aan IT.

## Leerpad (kaartjes)

### Kaartje 1 — Kijk als een aanvaller, weeg als een manager
**Uitleg.** Een aanvaller zoekt de **makkelijkste ingang**, niet de spannendste. In onderzoek naar echte incidenten komen steeds dezelfde drie ingangen bovenaan: (1) **gestolen of gephishte inloggegevens**, (2) **onbijgewerkte systemen die aan internet hangen** (zoals VPN-kastjes, firewalls, mailservers), en (3) **via een leverancier** die toegang heeft. Daarna zoekt hij binnen naar meer rechten, de back-ups en de gegevens. Wie zwakke plekken zoekt, loopt die route na. En dan weeg je: zet elk risico in een **tabel van kans × impact** en pak rechtsboven eerst aan.

| | Kleine impact | Middel | Grote impact |
|---|---|---|---|
| **Grote kans** | spam | gephishte medewerker zonder MFA | onbijgewerkte VPN aan internet |
| **Middel** | zoekgeraakte usb-stick met openbare info | laptop gestolen (versleuteld) | ransomware zonder offline back-up |
| **Kleine kans** | stroomstoring van een uur | storing bij een kleine leverancier | inbraak via de IT-leverancier met beheertoegang |

**Beeld.** Een inbreker loopt eerst een rondje om het huis: welke ramen staan open, waar staat de ladder, wie heeft er een reservesleutel? Doe dat rondje zelf, vóór hij het doet.
**Snap je het zo?** Welke cel in de tabel pak je als eerste aan? → Rechtsboven: grote kans én grote impact, zoals een onbijgewerkt systeem dat aan internet hangt.
**Kies.** Goed: Rechtsboven: grote kans en grote impact | Fout: Linksboven: grote kans, kleine impact | Rechtsonder: kleine kans, grote impact | Het midden: daar staan de meeste risico's
**Ga dieper.** De tabel is een hulpmiddel om te praten, geen wiskunde. Spreek af wat "groot" betekent (bijvoorbeeld: impact groot = de organisatie ligt langer dan een dag stil, of er lekken persoonsgegevens). Voor elk risico kies je dan: **verminderen** (maatregel nemen), **overdragen** (verzekeren, uitbesteden), **vermijden** (stoppen met die activiteit) of **accepteren** (bewust, door iemand die daarover gaat). Het woord "bewust" is het belangrijkste: een risico dat niemand kent, is niet geaccepteerd maar vergeten.

### Kaartje 2 — Phishing en MFA: de voordeur
**Uitleg.** De meeste inbraken beginnen bij een inlog. Daarom is **MFA** (meerstapsverificatie, zoals tweestap bij jou thuis) op alle accounts de basis, vooral op mail, VPN en alles wat van buiten bereikbaar is. Maar niet elke MFA is gelijk: aanvallers gebruiken tegenwoordig **nepsites die als tussenpersoon werken** en zowel je wachtwoord als je code doorsturen, of ze bestoken je met pushmeldingen tot je op "Ja" tikt. Het doel is dus **phishingbestendige MFA**: passkeys of fysieke sleutels (hoofdstuk 2). Daarnaast: een makkelijke **meldknop** voor verdachte mail, en een cultuur waarin melden wordt beloond, ook als je al geklikt hebt.
**Beeld.** Een slot op de voordeur is goed. Een slot dat alleen opengaat voor de echte sleutel, en niet voor een kopie die iemand net bij de deur heeft gemaakt, is beter.
**Snap je het zo?** Waarom stopt een sms- of app-code niet elke phishingaanval? → Omdat een nepsite die als tussenpersoon werkt de code die jij intypt direct kan doorsturen naar de echte site.
**Kies.** Goed: Een nepsite stuurt je code direct door naar de echte site | Fout: Codes zijn te kort en dus te raden | De code komt te laat aan | MFA werkt alleen op de werkcomputer
**Ga dieper.** Een tweede klassieker op het werk is **factuur- of directeursfraude**: een "leverancier" meldt een nieuw rekeningnummer, of de "directeur" vraagt een spoedbetaling, tegenwoordig soms met een nagemaakte stem of zelfs een nep-videogesprek (bij een multinational in Hongkong ging het begin 2024 zo om tientallen miljoenen). De maatregel is geen techniek maar een **proces**: wijzigingen van rekeningnummers en grote betalingen altijd laten bevestigen via een bekend nummer, met vier ogen.

### Kaartje 3 — Accounts en rechten: least privilege
**Uitleg.** **Least privilege** betekent: iedereen krijgt alleen de rechten die nodig zijn voor zijn werk, en niet meer. Waarom? Als een account wordt overgenomen, kan de aanvaller precies doen wat dat account mag. Een gewone medewerker met beheerrechten op alles is dus een groot risico. Aandachtspunten:
- **Beheeraccounts apart** van het dagelijkse account (waarmee je mailt en surft), met de sterkste MFA.
- **Vertrekkers en wisselaars**: wie weggaat of van functie verandert, raakt oude rechten kwijt. In de praktijk stapelen rechten zich vaak op.
- **Gedeelde accounts** ("receptie@", "admin") vermijden: dan weet niemand wie wat deed.
- **Periodiek nalopen**: elke manager kijkt een paar keer per jaar wie waar bij kan.
**Beeld.** In een hotel opent de kamersleutel van een gast alleen zijn eigen kamer, niet die van de buren en niet de kluis. De schoonmaker heeft een passe-partout, maar alleen tijdens zijn dienst.
**Snap je het zo?** Waarom is een oud-medewerker met een nog werkend account gevaarlijk, ook als hij te vertrouwen is? → Omdat zijn account kan worden overgenomen (bijvoorbeeld via een oud gelekt wachtwoord) zonder dat iemand het merkt, want niemand gebruikt het nog.
**Kies.** Goed: Zijn account kan ongemerkt worden overgenomen | Fout: Oud-medewerkers worden vaak boos op het bedrijf | Het account kost licentiegeld | Hij kan zijn wachtwoord vergeten
**Ga dieper.** Hetzelfde principe geldt voor software, koppelingen en AI-agents die namens iemand werken: die krijgen ook alleen wat nodig is. Hoe dat bij AI-assistenten werkt, staat in AI 3 en AI 5. Een moderne aanpak is **zero trust**: niet automatisch vertrouwen omdat iemand "binnen" het netwerk zit, maar bij elke toegang opnieuw kijken wie het is, vanaf welk apparaat, en of dat logisch is.

### Kaartje 4 — Patchen, en weten wat je hebt
**Uitleg.** Je kunt alleen bijwerken wat je kent. Daarom begint goed patchen met een **overzicht**: welke apparaten, servers, software en clouddiensten hebben we, wie is eigenaar, en wat hangt er aan internet? Dan prioriteer je: systemen die **van buiten bereikbaar** zijn en gaten die **al actief misbruikt** worden, gaan voor. Die moeten binnen dagen dicht, niet binnen maanden. En systemen die **geen updates meer krijgen** (einde ondersteuning), vervang je of zet je achter extra slot en grendel.
**Beeld.** Een conciërge die alle ramen van een schoolgebouw sluit, heeft eerst een plattegrond nodig. Het raam dat niet op de tekening staat, blijft open.
**Snap je het zo?** Waarom gaat een gat in een VPN-kastje voor op een gat in een programma op één laptop? → Omdat het VPN-kastje vanaf het hele internet bereikbaar is en toegang geeft tot het netwerk: grotere kans én grotere impact.
**Kies.** Goed: Het kastje is vanaf het hele internet bereikbaar | Fout: Een VPN-kastje is duurder dan een laptop | Laptops worden nooit aangevallen | VPN-gaten zijn makkelijker te dichten
**Ga dieper.** Er bestaan openbare lijsten van **actief misbruikte kwetsbaarheden** (bijvoorbeeld de KEV-lijst van de Amerikaanse overheid), en het NCSC publiceert beveiligingsadviezen met een inschatting van kans en schade. Een goede vraag aan IT is: "Hoeveel dagen duurt het gemiddeld voordat een kritiek gat in een systeem aan internet gedicht is?" Wie het antwoord niet weet, meet het niet.

### Kaartje 5 — Ransomware en back-ups
**Uitleg.** Bij **ransomware** dringt een criminele groep binnen, kijkt soms wekenlang rond, **steelt gegevens** en zet daarna alle systemen tegelijk op slot. Dan volgt de afpersing: betaal, anders blijven je systemen plat én publiceren we je gegevens (**dubbele afpersing**). Aanvallers zoeken eerst je **back-ups** om die te wissen, want met een goede back-up hoef je niet te betalen. Een ransomwarebestendige back-up is daarom: **offline of onveranderbaar** (niet te wissen, ook niet door een beheerder), **apart beveiligd** (andere inlog), en **getest**: weet je hoe lang een volledig herstel duurt?
**Beeld.** Een dief die eerst de brandblussers uit het gebouw haalt voordat hij brand sticht. Bewaar daarom één blusser buiten, achter een eigen slot.
**Snap je het zo?** Waarom wissen ransomwaregroepen eerst de back-ups? → Omdat je met een werkende back-up je systemen kunt terugzetten en dan minder reden hebt om te betalen.
**Kies.** Goed: Met een werkende back-up hoef je minder te betalen | Fout: Back-ups nemen te veel opslag in | Zo gaat de versleuteling sneller | Back-ups bevatten de wachtwoorden van de bank
**Ga dieper.** Politie en OM raden af om losgeld te betalen: het financiert de volgende aanval, en je hebt geen garantie dat je gegevens echt gewist worden of dat de sleutel werkt. Het Cybersecuritybeeld Nederland 2026 noemt AI als iets dat aanvallen versnelt en verbreedt, terwijl de weerbaarheid van veel organisaties achterblijft. Het belangrijkste getal is niet "hebben we een back-up?" maar "**hoe snel zijn we weer in de lucht?**" (de hersteltijd). Oefen dat.

### Kaartje 6 — Leveranciers en de keten
**Uitleg.** Je organisatie is zo sterk als de **zwakste partij met toegang**. Denk aan de IT-dienstverlener met beheertoegang op afstand, het softwarepakket dat automatisch updates binnenhaalt, de clouddienst waar je klantgegevens staan, of de kleine leverancier die je facturen mailt. Wordt die partij gehackt, dan kan de aanvaller via hen bij jou binnen (**ketenaanval**). Daarom: weet welke leveranciers toegang hebben en waartoe, beperk die toegang, maak afspraken over beveiliging en melden in het **contract**, en vraag om bewijs (bijvoorbeeld een certificaat of een onafhankelijke toets).
**Beeld.** Je hebt het beste slot op je voordeur, maar de glazenwasser heeft een sleutel en hangt die aan een haakje in zijn busje.
**Snap je het zo?** Waarom is een IT-leverancier met beheertoegang een groter risico dan een leverancier die alleen koffie levert? → Omdat een aanvaller via die beheertoegang direct in je systemen kan, terwijl de koffieleverancier nergens bij kan.
**Kies.** Goed: Via die beheertoegang kan een aanvaller direct je systemen in | Fout: IT-leveranciers zijn vaker oneerlijk | Koffie is goedkoper, dus minder risico | IT-leveranciers zitten in het buitenland
**Ga dieper.** De Cyberbeveiligingswet maakt **ketenbeveiliging** expliciet onderdeel van de zorgplicht (kaartje 9). Dat merken ook kleinere bedrijven die zelf niet onder de wet vallen: hun grote klanten gaan in contracten eisen stellen. Een praktische eerste stap is een lijst met kolommen: leverancier, welke gegevens of systemen, welke toegang, wie is contactpersoon bij een incident, en wanneer is het contract voor het laatst bekeken.

### Kaartje 7 — Schaduw-IT en eigen gebruik van AI
**Uitleg.** **Schaduw-IT** is alles wat medewerkers zelf gebruiken zonder dat IT het weet: een gratis bestandsdeeldienst om iets groots te versturen, een eigen notitie-app, een privé-chatgroep voor werk, of een **AI-dienst op een privéaccount** waarin "even" een document wordt geplakt. Meestal goedbedoeld (mensen willen gewoon hun werk doen), maar de gegevens staan dan buiten zicht, buiten de afspraken en vaak buiten de EU. Verbieden alleen werkt slecht. Beter: **goede, goedgekeurde alternatieven** aanbieden, uitleggen waarom, en zichtbaar maken wat er gebruikt wordt.
**Beeld.** Als het hek naar het grasveld te ver weg is, ontstaat er een olifantenpaadje door de bosjes. Je kunt een bordje "verboden" zetten, of het pad bestraten waar mensen toch al lopen.
**Snap je het zo?** Waarom is "AI-diensten verbieden" meestal geen goede oplossing? → Omdat mensen het dan stiekem toch doen op privéaccounts; beter is een goedgekeurd alternatief met duidelijke afspraken.
**Kies.** Goed: Mensen doen het dan stiekem toch op privéaccounts | Fout: AI-diensten zijn altijd veilig | Verbieden is wettelijk niet toegestaan | AI is dan sneller verouderd
**Ga dieper.** Wat er wél en niet kan in een zakelijke AI-omgeving, waar gegevens dan staan en wat een verwerkersovereenkomst is, staat uitgebreid in AI 4. De risico's van AI die namens jou mails leest of een browser bestuurt (prompt injection) staan in AI 3 en AI 5. Hier is alleen de werkvraag belangrijk: **weet de organisatie welke diensten er gebruikt worden, en met welke gegevens?**

### Kaartje 8 — Logging en incidentrespons: zien en handelen
**Uitleg.** **Logging** betekent: systemen schrijven op wie wanneer wat deed (inloggen, bestanden openen, rechten wijzigen). Zonder logs weet je na een incident niet hoe de aanvaller binnenkwam, wat hij zag en of hij er nog zit. Belangrijk: logs moeten **centraal en lang genoeg** bewaard worden (aanvallers zitten soms maanden binnen), en **iemand moet ernaar kijken** of er een alarm op zitten. Daarnaast heb je een **incidentresponsplan**: wie beslist, wie belt wie (ook 's nachts), wanneer haal je systemen van het net, wie praat met klanten en pers, wie meldt bij de toezichthouder. En je **oefent** het, bijvoorbeeld met een tafeloefening ("stel, maandagochtend staat alles op slot…").
**Beeld.** Een beveiligingscamera die niet opneemt, of waar niemand naar kijkt, is decoratie. En een brandoefening doe je niet pas als het brandt.
**Snap je het zo?** Waarom zijn logs die maar een week bewaard blijven vaak te kort? → Omdat aanvallers soms weken of maanden binnen zitten voordat iemand iets merkt; dan zijn de sporen van het begin al weg.
**Kies.** Goed: Aanvallers zitten soms maanden binnen voordat iemand het merkt | Fout: Logs worden na een week onleesbaar | Een week kost al te veel opslag | Aanvallers wissen logs altijd binnen een dag
**Ga dieper.** Het draaiboek voor de eerste uren staat in hoofdstuk 7. Een goede tafeloefening duurt een paar uur, met de echte beslissers aan tafel, en levert altijd verrassingen op: "het telefoonnummer van de IT-leverancier stond in het systeem dat nu plat ligt" is een klassieker. Zet de belangrijkste nummers en het plan dus ook **op papier**.

### Kaartje 9 — De Cyberbeveiligingswet en tien vragen aan IT
**Uitleg.** Op **15 augustus 2026** is in Nederland de **Cyberbeveiligingswet** (Cbw) ingegaan, de Nederlandse uitwerking van de Europese **NIS2**-richtlijn. Ze vervangt de oudere Wbni en geldt voor ruim 8.000 middelgrote en grote organisaties in vitale en belangrijke sectoren (zoals energie, zorg, transport, digitale diensten, afvalwater, voedsel en een deel van de maakindustrie), verdeeld in **essentiële** en **belangrijke** entiteiten. De kern:
1. **Zorgplicht:** passende maatregelen, op basis van een risicoanalyse, inclusief de keten.
2. **Meldplicht:** een significant incident binnen **24 uur** vroegtijdig melden, binnen **72 uur** een melding met eerste beoordeling, en binnen een maand een eindrapport.
3. **Registratieplicht:** de organisatie meldt zich aan bij de overheid.
4. **Bestuurders** keuren de maatregelen goed, houden toezicht, moeten zich laten scholen en kunnen persoonlijk aansprakelijk worden gesteld.
**Tien vragen aan IT (of aan jezelf, als je IT bent):** Vallen we onder de Cbw, en zijn we geregistreerd? Waar zit MFA nog niet op, en is die phishingbestendig? Wie heeft beheerrechten, en wanneer is dat nagelopen? Hoe snel dichten we kritieke gaten in systemen aan internet? Is er een back-up die ransomware niet kan wissen, en wanneer is herstel getest? Hoe lang duurt een volledig herstel? Welke leveranciers hebben toegang, en wat staat er in hun contract over beveiliging en melden? Welke diensten gebruiken medewerkers buiten IT om? Hoe lang bewaren we logs, en wie kijkt ernaar? Wanneer hebben we het incidentplan voor het laatst geoefend?
**Beeld.** Een APK, maar dan voor de digitale kant van een organisatie, met het verschil dat de directie zelf moet tekenen dat de remmen het doen.
**Snap je het zo?** Binnen hoeveel uur moet een organisatie onder de Cbw een significant incident voor het eerst melden? → Binnen 24 uur (een vroegtijdige waarschuwing), en binnen 72 uur volgt een uitgebreidere melding. Zo kan de overheid snel anderen waarschuwen als dezelfde aanval rondgaat.
**Kies.** Goed: Binnen 24 uur | Fout: Binnen 72 uur | Binnen een week | Binnen een maand
**Ga dieper.** Of een organisatie eronder valt, hangt af van de sector en de grootte (vuistregel uit NIS2: vanaf 50 medewerkers of 10 miljoen euro omzet, met uitzonderingen). Voor zorg-, meld- en registratieplicht gold geen overgangstermijn. De Europese richtlijn noemt boetes tot 10 miljoen euro of 2% van de wereldwijde omzet voor essentiële entiteiten, en 7 miljoen of 1,4% voor belangrijke. Banken en verzekeraars hebben daarnaast hun eigen Europese regels (DORA), met nog kortere meldtermijnen. Gebruik de wet niet als afvinklijst, maar als steun in de rug: "dit moet" helpt om budget en aandacht te krijgen voor wat je toch al wilde.

## Oefenvragen

**M1** V: Welke drie ingangen komen bij echte inbraken in organisaties het vaakst voor?
A: Gestolen of gephishte inloggegevens, onbijgewerkte systemen aan internet, en toegang via een leverancier.
Fout: Hackers die de stroom afsluiten, gestolen laptops en virussen op usb-sticks | Alleen geavanceerde aanvallen door andere landen | Zwakke wifi in de kantine, printers en koffieautomaten.
💡 Een aanvaller kiest de makkelijkste ingang. Welke ingangen zijn makkelijk en komen op grote schaal voor?
U: Inloggegevens, onbijgewerkte internetsystemen en leveranciers zijn telkens de top. Usb-sticks, laptops en printers komen voor, maar veel minder. Staatshackers zijn echt, maar ook die gebruiken meestal dezelfde simpele ingangen.

**M2** V: Waar in een risicotabel van kans × impact begin je?
A: Bij risico's met grote kans én grote impact.
Fout: Bij de risico's die het makkelijkst op te lossen zijn | Bij de risico's met de kleinste kans | Bij alle risico's tegelijk, elk evenveel.
💡 Welke hoek van de tabel kan je het meeste schade bezorgen en gebeurt ook nog vaak?
U: Rechtsboven (grote kans, grote impact) eerst. Makkelijke klusjes voelen fijn, maar kunnen onbelangrijk zijn. Kleine kansen komen later, en alles tegelijk betekent niets goed.

**M3** V: Waarom is een code per sms of app op het werk niet genoeg tegen alle phishing?
A: Een nepsite die als tussenpersoon werkt kan de code die je intypt direct doorsturen.
Fout: Omdat codes te kort zijn | Omdat het werk geen telefoons mag gebruiken | Dat is wel genoeg, codes zijn niet te phishen.
💡 Wat gebeurt er met een code die je op een nepsite intypt?
U: Moderne phishingsites werken als tussenpersoon en sturen wachtwoord én code door. Passkeys en fysieke sleutels werken alleen op het echte adres. De lengte van de code is het probleem niet.

**M4** V: Wat betekent least privilege?
A: Iedereen krijgt alleen de rechten die hij voor zijn werk nodig heeft.
Fout: De minst ervaren medewerker krijgt de minste salarisverhoging | Iedereen krijgt dezelfde rechten, dat is eerlijk | Alleen de directeur mag inloggen.
💡 "Privilege" betekent hier "recht" of "toegang". Wat is het minste dat iemand nodig heeft?
U: Least privilege beperkt de schade als een account wordt overgenomen. Salaris heeft er niets mee te maken, dezelfde rechten voor iedereen is juist het tegenovergestelde, en alleen de directeur laten inloggen werkt niet.

**M5** V: Waarom krijgt een beheerder een apart beheeraccount naast zijn dagelijkse account?
A: Zodat een phishingmail of besmette website op het dagelijkse account niet meteen beheerrechten oplevert.
Fout: Omdat beheerders twee keer zoveel werk hebben | Zodat hij twee keer kan inloggen als het eerste niet werkt | Omdat de wet zegt dat iedereen twee accounts moet hebben.
💡 Met welk account lees je mail en surf je op internet? En welk account wil een aanvaller het liefst hebben?
U: Mailen en surfen zijn de risicovolle dingen, dus die doe je met een account zonder beheerrechten. Werkdruk en reserve-inlog zijn niet de reden, en er is geen wettelijke twee-accountsregel.

**M6** V: Welk beveiligingsgat dicht je het eerst?
A: Een gat dat al actief misbruikt wordt in een systeem dat aan internet hangt.
Fout: Het gat dat het langst bekend is, ongeacht waar | Het gat in de computer van de directeur | Het gat waarvoor de update het kleinst is.
💡 Combineer twee vragen: is het van buiten bereikbaar, en wordt het al gebruikt door aanvallers?
U: Internetbereikbaar én actief misbruikt = grootste kans en impact. Hoe lang een gat bekend is, wiens computer het is of hoe groot de update is, bepaalt de prioriteit niet.

**M7** V: Wat maakt een back-up "ransomwarebestendig"?
A: Hij is offline of onveranderbaar, apart beveiligd, en het herstel is getest.
Fout: Hij staat op dezelfde server, zodat herstel snel gaat | Hij wordt één keer per jaar gemaakt | Hij is versleuteld met hetzelfde wachtwoord als de rest.
💡 Wat doet een ransomwaregroep als eerste met back-ups die ze kunnen bereiken?
U: Aanvallers wissen bereikbare back-ups. Een back-up op dezelfde server of met dezelfde inlog is dus kwetsbaar, en één keer per jaar is te weinig om iets aan te hebben.

**M8** V: Wat is dubbele afpersing bij ransomware?
A: De aanvaller zet systemen op slot én dreigt gestolen gegevens te publiceren.
Fout: De aanvaller vraagt twee keer hetzelfde bedrag | Twee aanvallers die tegelijk binnenkomen | De bank en de verzekeraar moeten allebei betalen.
💡 Wat heeft de aanvaller gedaan vóórdat hij de systemen op slot zette?
U: Eerst stelen, dan versleutelen: zelfs met een goede back-up blijft de dreiging van publicatie. De andere opties beschrijven geen bestaande term.

**M9** V: Waarom is een IT-leverancier met beheertoegang op afstand een aandachtspunt?
A: Als die leverancier wordt gehackt, kan de aanvaller via hun toegang bij jou binnenkomen.
Fout: Omdat leveranciers altijd onbetrouwbaar zijn | Omdat het verboden is om IT uit te besteden | Omdat een leverancier nooit updates installeert.
💡 Denk aan de glazenwasser met jouw sleutel in zijn busje.
U: Het gaat om de keten: jouw toegang is zo sterk als hun beveiliging. Leveranciers zijn niet per se onbetrouwbaar, uitbesteden is gewoon toegestaan, en updates zijn juist vaak hun taak.

**M10** V: Een collega plakt een klantcontract in een AI-dienst op zijn privéaccount. Hoe heet dit verschijnsel?
A: Schaduw-IT
Fout: Phishing | Ransomware | Least privilege
💡 IT weet er niets van, het gebeurt "in de schaduw".
U: Schaduw-IT: diensten buiten het zicht en de afspraken van de organisatie. Phishing is een nepbericht, ransomware een gijzelvirus, en least privilege een principe voor rechten. Zie AI 4 voor wat er in een zakelijke AI-omgeving wel kan.

**M11** V: Waarom zijn logs die maar een week bewaard worden vaak niet genoeg?
A: Aanvallers zitten soms weken of maanden binnen voordat iemand iets merkt.
Fout: Omdat logs na een week onleesbaar worden | Omdat de wet verbiedt logs korter te bewaren | Een week is altijd genoeg.
💡 Hoe lang duurt het vaak voordat een inbraak ontdekt wordt?
U: Zonder logs van het begin weet je niet hoe de aanvaller binnenkwam. Logs worden niet onleesbaar, en er is geen algemene wettelijke minimumtermijn van precies één week.

**M12** V: Sinds wanneer geldt de Cyberbeveiligingswet in Nederland?
A: Sinds 15 augustus 2026
Fout: Sinds 1 januari 2020 | Sinds oktober 2024 | Hij moet nog ingaan, waarschijnlijk in 2028
💡 Nederland was te laat met de Europese deadline (oktober 2024). Het werd de zomer van dit jaar.
U: De Cbw ging in op 15 augustus 2026. Oktober 2024 was de Europese deadline voor NIS2, die Nederland niet haalde. 2020 en 2028 kloppen niet.

**I1** (invul, getal) V: Binnen hoeveel uur moet een organisatie onder de Cyberbeveiligingswet een significant incident vroegtijdig melden? A: 24.
💡 Eén dag.
U: Binnen 24 uur een vroegtijdige waarschuwing, binnen 72 uur een melding met een eerste beoordeling, en binnen een maand een eindrapport.

**I2** (invul, woord) V: Het principe dat iedereen alleen de rechten krijgt die nodig zijn heet least … A: privilege.
💡 Engels voor "voorrecht" of "recht".
U: Least privilege: zo min mogelijk rechten, zodat een overgenomen account weinig schade kan doen.

## Spel-ideeën
- **Risicotabel:** sleep situaties naar een vak van kans × impact; het spel geeft uitleg bij elke plek.
- **De tafeloefening:** een kort keuzeverhaal ("maandag 7.30 uur, alle schermen rood…") met beslismomenten.

## Eindcheck ("berg"): alle doelen één keer
Alle vragen één keer goed. Aanbevolen bergnaam: "De serverruimte".

## Bronnen en dateringen (stand 6 dec 2026)
- Rijksoverheid, *Cyberbeveiligingswet en Wet weerbaarheid kritieke entiteiten vanaf vandaag van kracht* (15 augustus 2026); Stb. 2026, 187 en 189; Cyberbeveiligingsbesluit (8 juli 2026). Ruim 8.000 organisaties.
- NCSC, informatiebrochure en infosheet meldplicht Cyberbeveiligingswet (24 uur / 72 uur / één maand); RVO en KVK over registratie- en zorgplicht; berichtgeving over bestuurdersplichten (augustus 2026).
- NIS2-richtlijn (EU) 2022/2555: maximale boetes € 10 mln / 2% (essentieel) en € 7 mln / 1,4% (belangrijk); grootte-vuistregel 50 medewerkers / € 10 mln omzet.
- NCTV, *Cybersecuritybeeld Nederland 2026* (november 2026): AI versnelt, verdiept en verbreedt de dreiging; weerbaarheid blijft achter. NCSC, *Ransomware Jaarbeeld 2025*. Politie en OM, *Cybercrimebeeld 2026* (september 2026): aangifte doen, losgeld niet betalen.
- Directeursfraude met deepfake-videogesprek bij een multinational in Hongkong (begin 2024; breed bericht in de internationale pers).
- Ingangen bij incidenten: terugkerend beeld in jaarlijkse incidentrapporten van beveiligingsbedrijven en overheden (o.a. NCSC-adviezen, Verizon DBIR); de volgorde verschilt per rapport.
- CISA, *Known Exploited Vulnerabilities Catalog* (lijst actief misbruikte kwetsbaarheden).
> LACUNE: of de Nederlandse Cbw de NIS2-maximumboetes één op één overneemt, en hoe het toezicht per sector precies is verdeeld, is niet in de wettekst nagelezen.
> LACUNE: de genoemde volgorde van de drie meest voorkomende ingangen is een samenvatting van meerdere rapporten; een actuele Nederlandse rangorde voor 2026 is niet gevonden.
