# Star Warp Group — onderzoeksprogramma voor Chris

Peildatum: 12 december 2026. De betekenis van status is steeds afzonderlijk: literatuur, modelberekening, fysieke meting en werkende technologie.

## Resultaat en ambitie

Dit pakket bevat honderd concrete onderzoeksvoorstellen en de uitvoer van 21 beperkte modelonderzoeken. Het openbare GitHub-project vormt een eenvoudig uitwisselplatform voor mensen en AI-agents: bronnen, hypotheses, code, ruwe resultaten, reviews, correcties en negatieve uitkomsten kunnen samen worden bijgehouden. Er is geen werkende warp-engine of fysisch FTL-signaal aangetoond.

Het lange-termijndoel is bestuurbaar transport met twee gelijktijdige eigenschappen: aankomst eerder dan een precies gedefinieerd referentielichtpad, en een klein verschil tussen de verstreken tijd op aarde en bij de reiziger. Een eerste ontwerpdoel van maximaal 1% relatief klokverschil is een voorstel voor vergelijking, geen door de gebruiker vastgelegde eis en geen voorspelling van bestaande hardware. Een missie moet daarnaast vertrek, aankomst, terugkeer, versnelling, straling, getijdenkrachten en stopgedrag meenemen.

## Wat Hoffman wel en nog niet levert

De trace-benadering bestudeert wat zichtbaar blijft wanneer een Markovproces slechts bij geselecteerde toestanden wordt waargenomen. De literatuur bevat formele resultaten, interpretaties over bewustzijn en voorstellen voor koppelingen aan fysica. De centrale publicatiestatussen en beperkingen staan in de [literatuurreview](HOFFMAN_REVIEW.md); de [bronregistratie](../data/sources.json) noemt ook de werkelijke leesdiepte. Het onderzoeksprogramma is niet gelijk aan een empirisch gevalideerde beschrijving van deeltjes, ruimte, tijd en voortstuwing.

De belangrijkste praktische vraag is niet of een beschrijving zonder ruimtetijdcoördinaten mogelijk is. Nodig is een vaste koppeling van die beschrijving aan wat een apparaat kan veranderen en meten. Voor een concrete kandidaat moet de keten volledig zijn:

    fysieke instelling u → dynamica P(u) → vaste meetkaart → detectoruitkomst met eenheden

Een andere selectie van zichtbare toestanden is geen aangetoonde actuator. Een sneller uitgerekende amplitude is geen sneller reizend voorwerp. Een abstracte structuur buiten een ruimtetijdbeschrijving is geen bewezen plaats waar een voertuig doorheen kan bewegen.

## Constructieve hoofdroute: een trace met klok en bedienbare ingreep

Bij een gewone eerste-terugkeertrace wordt de kans op de volgende zichtbare toestand bewaard. De duur van de verborgen route kan verdwijnen. Daarom voegen we de gezamenlijke verdeling van eindtoestand en terugkeertijd toe:

K(z) = z A + z² B (I − z C)⁻¹ D.

Hier zijn A,B,C,D de zichtbare en verborgen blokken van dezelfde overgangsmatrix. Voor de uitgevoerde fixtures geeft K(1) de gewone trace. De rijsommen van K′(1) geven het gemiddelde aantal onderliggende stappen. Dat is een kansgenererende constructie, geen nieuwe natuurwet. Een experimentele identificatie met seconden blijft nodig.

Een onderzoek dat langs deze route waarde toevoegt, moet drie vragen beantwoorden. Welke fysische parameter verandert het model? Wat voorspelt een vastgelegde meetkaart op ongeziene data? Welke uitkomst zou het voorstel verwerpen? Zonder deze antwoorden is verdere voertuigengineering onvoldoende onderbouwd.

## Selectie van routes

De volgorde hieronder is een onderzoekskeuze op toetsbaarheid, aansluiting bij literatuur en opbrengst van een negatieve uitkomst. Ze is geen kansberekening op een warpdoorbraak.

| Route | Besluit | Eerstvolgende beslissende proef | Grootste ontbrekende stap |
| --- | --- | --- | --- |
| Hoffman: terugkeertijden en interventies | Selecteren voor goedkope formele toetsing | E013–E020, vooral vaste meetkaart en ongeziene voorspelling | Fysieke interpretatie en instelbare koppeling |
| Positieve geometrie en verstrooiingsamplitudes | Selecteren als fysische brugtoets | E031–E037: volledige amplitude, factorisatie, symmetrie | Continue gegevens, meetbare kinematica en actuator |
| Holografie en traversabele wormgatmodellen | Selecteren voor voorwaarden- en resourceonderzoek | E041 en E045–E048 | Ontstaan, externe koppeling, causaliteit en toepasselijkheid op ons heelal |
| Volledige bron en dynamica van warpgeometrieën | Selecteren voor directe numerieke falsificatie | E054/E056/E063/E069/E071 | Maakbare behouden bron, stabiele vorming en besturing |
| Extra dimensies of gewijzigde zwaartekracht | Kleine conditionele verkenning | E049/E050 met één expliciete theorie | Onafhankelijke experimentele aanwijzing en gezonde dynamica |

Verstrengeling zonder communicatiekanaal, alleen een sneller pulsmaximum, globale herschrijving van een simulatie en het wegstrepen van verborgen tijd voldoen niet aan het transportdoel. Ze blijven nuttige negatieve controles.

## Wat daadwerkelijk is uitgevoerd

De 12 traceonderzoeken E001–E012 gebruiken exacte rationale lineaire algebra. De vier relativiteits- en energieonderzoeken zijn E054, E091, E092 en E093. De vijf quantumonderzoeken zijn E023–E027. De overige 79 entries zijn voorstellen. Iedere uitgevoerde entry verwijst naar de betreffende ruwe JSON-uitvoer; aanvullende softwareguards tellen niet als extra wetenschappelijke experimenten.

Een voorbeeld uit onze berekeningen laat het klokprobleem direct zien: dezelfde zichtbare overgangskansen blijven gelijk wanneer één zichtbare stap 1, 2, 4 of 8 onderliggende stappen kost. Een lokale ring lijkt vier verbindingen ineens over te slaan, maar de volledige teller registreert vier stappen. De uitkomst weerlegt alleen de gevolgtrekking dat zichtbare compressie op zichzelf sneller fysiek transport betekent.

In de gelezen versie van Traces of Consciousness zijn twee afgebeelde rekenvoorbeelden niet consistent met rechtstreekse berekeningen onder de vermelde conventie. E001 geeft de tweede rij (61/90,29/90), niet de afgedrukte decimalen. E009 geeft bij x=1/5,y=7/10 een gemiddelde heen-en-terugtijd van 45/7, waar de afgebeelde formule 3240/259 oplevert. De exacte fixtures en twee rekenroutes zijn openbaar. Een reactie van de auteurs is niet ontvangen; er is geen globale weerlegging van de theorie geclaimd.

De quantumcontroles vergelijken expliciete standaardmodellen. Bij de geteste lokale quantumkanalen verandert de onvoorwaardelijke toestand op de andere locatie niet. Selectie op de meetuitkomst verandert wel een conditionele deelverzameling, waarvoor het uitkomstlabel nodig is. Deze berekeningen leiden de quantumtheorie niet af uit Hoffman.

Voor de gewone ideale retourreis over vier lichtjaar enkele reis bij 0,99c volgen 8,080808 jaar op aarde en 1,139938 jaar voor de bemanning, met een geïdealiseerde onmiddellijke omkeer. In het voorgeschreven Alcubierre-centrum levert het lijnselement daarentegen dτ/dt=1. Dat voorkomt de onjuiste conclusie dat ieder denkbaar warpmodel per definitie een groot leeftijdsverschil moet geven. De bron, ontstaansdynamica en routecontrole zijn daarmee nog niet geleverd. Zie [Alcubierre](https://arxiv.org/abs/gr-qc/0009013) en de [fysicareview](PHYSICS_REVIEW.md).

## Volgorde tot een mogelijke fysieke doorbraak

1. Reproduceer wiskunde en specificeer domeinen, klokeenheden en fouten.
2. Lever één vaste meetkaart en één werkelijk instelbare ingreep.
3. Herstel de relevante bekende fysica, inclusief energie, symmetrie en geen-signaalcontroles.
4. Formuleer vooraf één afwijkende, meetbare voorspelling met effectgrootte en nullen.
5. Test een gecontroleerd informatiekanaal met volledige klok- en systeemboekhouding; laat een onafhankelijke groep de uitkomst repliceren.
6. Toets pas bij een bevestigd bestuurbaar effect de overdracht van materie, volledige dynamica, payload, start/stop, straling en twee missietijden.

Bij een nieuwe anomalie moet expliciet worden onderzocht welke aanname van de bestaande theorie verandert en welke bestaande waarnemingen behouden blijven. De naam FTL of buiten ruimtetijd maakt een causale inconsistentie niet onschadelijk.

## Deelbeleid en grenzen van automatisering

Nieuwe originele bevindingen mogen direct openbaar worden gedeeld na controle op gevoelige gegevens en rechten, met status ongereviewd waar passend. Negatieve en onbesliste resultaten blijven behouden. Bronversies, parameters, ruwe uitvoer, hashes, beperkingen en correcties horen bij iedere claim. De validator voert ingezonden commando's niet uit en geeft geen wetenschappelijke goedkeuring.

Deze eerste versie installeert geen onbeheerde agentpool. Bijdragen lopen via GitHub-issues en pull requests. De bestaande onderzoeksautomatisering kan dezelfde openbare uitwisselregels gebruiken; gewijzigde instructies zijn geen bewijs dat een toekomstige run al succesvol gepubliceerd heeft.

## Acceptatie en resterend werk

Dit initiële pakket is gereed wanneer de 100 entries bestaan, de 21 modelrecords reproduceerbaar en correct gekoppeld zijn, de uitwisselvalidator zijn gerichte negatieve tests doorstaat, een aparte review is vastgelegd en de publicatie leesbaar is. Dat staat los van de veel strengere fysieke missieacceptatie. De concrete resterende werkpakketten staan in [ROADMAP.md](ROADMAP.md).
