# Star Warp Group — onderzoeksplan naar een werkbaar voertuig, versie 2

**Datum:** 13 december 2026. **Status:** gezamenlijk onderzoeks- en beslisplan; geen werkende aandrijving, geen nieuwe fysieke proef. **Integratie:** Chris / Star Warp Group, met AI-ondersteunde analyse en drie afzonderlijke inhoudelijke reviewers.

## 1. Doel en hoofdkeuze

Het doel blijft een voertuig dat werkelijk sneller op een bestemming aankomt dan een zorgvuldig bepaalde vacuümlichtreferentie, waarbij de verstreken tijd op aarde en aan boord dicht bij elkaar blijft. Een andere natuurkundige route mag hetzelfde doel vervullen. De huidige resultaten bewijzen nog geen dergelijke transportmogelijkheid.

De beste volgende stap is **één toetsbare transportkandidaat identificeren die een fysieke ingreep aan een meetbare, onderscheidende uitkomst koppelt**. Er is in de onderzochte bronnen nog geen voertuiggeschikte FTL-bron aangewezen. Daarom start dit plan geen brede optimalisatie van denkbeeldige motoren.

De hoofdroute wordt: kandidaat beoordelen, onderscheidend effect onderzoeken, effectieve bron en causale dynamica sluiten, transport aantonen en vervolgens een voertuig integreren. Er blijft een empirische zij-ingang: een beperkte ontdekkingsproef mag voorafgaan aan een volledige verklaring. Een positief anomalieresultaat slaat de latere bron-, causaliteits- en voertuigcriteria niet over.

De Schwarzschild-integralen blijven een begrensd fundamenteel onderzoek. Hoffman/trace blijft een begrensde route naar nieuwe voorspellingen. Geen van beide is nu een verplichte voorganger van iedere voertuigtaak.

## 2. Bewijsbasis die dit plan hergebruikt

De bronbaseline staat op [commit 2ba44475b2f2095eb648700b240c3c631e13c19f](https://github.com/SEVENSA-NL/star-warp-group/commit/2ba44475b2f2095eb648700b240c3c631e13c19f), aangeboden in [PR #10](https://github.com/SEVENSA-NL/star-warp-group/pull/10). Bij deze planvorming is die PR open; main staat op 5098454acb059fa28ed7752b7dc608d0c95ed62c. Publicatie en merge zijn verschillende statussen.

| Bestaand resultaat | Betekenis voor de volgende stap | Wat het niet levert |
|---|---|---|
| Herintegratie van 49 kanalen en 10.061 frequenties; R2 circa 1,0726654 | Gegevensverwerking reproduceerbaar; relevante foutposten geïdentificeerd | Onafhankelijke volledige golfoplossing of integraalcertificaat |
| Exacte interpolantintegralen en echte hoge-frequentiedeelgrenzen | Bruikbare componenten voor een mathematisch certificaat | Begrensde interpolatiefout, lage-frequentierest of oneindige kanalenstaart |
| Mechanische bron: 18 controles op behoud, vertraging en kanaalboekhouding | Referentie voor complete pomp-, steun- en reservoirboekhouding | Relativistisch materiaalapparaat of warpveld |
| Na 60 s blijft 39,29% van de energie lokaal | Concreet open vraagstuk voor begrensde besturing en eindtoestand | Bewezen shutdown of reset |
| Vier canonieke velden: volledige tensor binnen die klasse, null-energie niet-negatief | Deze klasse valt af voor een doeltensor die onder dezelfde aannames negatieve null-energie vereist | Algemene uitsluiting van onbekende fysica |
| Trace kan verschillende verborgen duren verbergen | Een klokkaart moet deel van iedere fysieke voorspelling zijn | Sneller transport door zichtbare stappen weg te laten |

De precieze resultaten, negatieve controles en beperkingen staan in [SWG-F-0005](https://github.com/SEVENSA-NL/star-warp-group/blob/2ba44475b2f2095eb648700b240c3c631e13c19f/findings/SWG-F-0005.json), [SWG-F-0006](https://github.com/SEVENSA-NL/star-warp-group/blob/2ba44475b2f2095eb648700b240c3c631e13c19f/findings/SWG-F-0006.json) en de [Hoffman-review](https://github.com/SEVENSA-NL/star-warp-group/blob/2ba44475b2f2095eb648700b240c3c631e13c19f/docs/HOFFMAN_REVIEW.md). Deze ronde heeft de succesvolle campagnes niet opnieuw uitgevoerd.

## 3. Wat het overleg heeft veranderd

Drie reviewers onderzochten respectievelijk natuurkundige prioritering, voertuigarchitectuur en trace/alternatieve causaliteit. Hun bijdragen zijn in dezelfde AI-sessie gemaakt; dit is geen externe wetenschappelijke replicatie.

1. **Integraalreview:** een volledig R2-bewijs is geen materiaalconstructie. Het artikel onderscheidt testmaterie zonder eigen zwaartekracht van effectieve zwartgatrespons. Wij leiden daaruit af dat certificering geen motorinterface oplevert. [S1]
2. **Voertuigreview:** een gekozen geometrie of constante snelheid bevat nog geen voortstuwingsmechanisme, ladingkoppeling of haalbare acceleratie. [S2, S4]
3. **Red-teamcorrectie:** het eisen van een complete theorie vóór iedere lokale proef zou onbekende principes onnodig uitsluiten. Daarom zijn er twee toelatingsniveaus.
4. **Gezamenlijke tweede correctie:** ook bronmodellering kan ongericht worden. Hoogstens één noodzakelijke bekende-fysicareferentie; geen groot driedimensionaal simulatieprogramma zonder inhoudelijk toegelaten kandidaat.
5. **Gezamenlijke prioriteit:** afschakelen, bereikbaarheid van de te besturen bron en middelenboekhouding beginnen bij het model. Ze worden niet uitgesteld tot een laatste voertuigfase.

## 4. Missiecontract: wat moet uiteindelijk werken?

### Gebeurtenissen en klokken

Leg werkelijk vertrek O, bestemming B, aankomst A en hereniging R vast. Vergelijk bij R de lokaal gemeten eigentijden van aarde en voertuig, inclusief voorbereiding tijdens de missie, versnellen, wachten, afremmen en terugkeer. Voor een enkele reis worden synchronisatie, endpointbeweging en klokgeschiedenis expliciet vermeld.

De voorlopige klokmaat is:

\[
\delta_\tau=\frac{|\tau_E-\tau_V|}{\tau_E}.
\]

Een eerste **ontwerpvoorstel** is delta_tau maximaal 1%. Dit is geen door Chris gekozen numerieke specificatie en geen voorspelde haalbaarheid. De absolute aardse missieduur krijgt bovendien een eigen grens: bijna gelijke maar extreem lange reistijden voldoen niet aan het doel.

### Transportwinst

\[
G=\frac{T_{\text{vacuümlichtreferentie}}}{T_{\text{missie}}}.
\]

De referentie gebruikt vooraf vastgelegde endpointwereldlijnen en een operationele vacuümroute in de nulconfiguratie. Toon onzekerheden in teller en noemer en voorkom dat verschillende afstanden, mediumvertraging of een vertraagde comparator het voordeel maken. Vereis een positieve ondergrens boven G=1 voor de relevante missieclaim.

G groter dan 1 is op zichzelf onvoldoende voor een FTL-signaalclaim. Daarvoor moet vrij gekozen informatie of lading het relevante front-/ontvangercriterium halen, met volledige causale en geometrische analyse. Een vervroegde pulsmaximumpositie, postselectie of veranderd coördinatenstelsel voldoet niet. Olums resultaat illustreert waarom een geometrisch correcte sneller-aankomstdefinitie en expliciete hypotheses noodzakelijk zijn. [S5]

**Illustratieve rekenmissie:** één lichtjaar heen en terug in een geïdealiseerde stationaire referentie. De lichtreferentie duurt twee jaar; een kandidaatreis moet dus korter zijn, én de gekozen kloktolerantie halen. Dit is een benchmarkdefinitie, geen tijdsplanning, bestemmingskeuze of fysiek ontwerp.

### Twee architecturen apart beoordelen

- **Zelfstandig voertuig:** alle noodzakelijke vormende middelen vertrekken mee. Een boordbediening kan de benodigde bronregio fysiek bereiken. Payload, energieopslag, afvoer en besturing reizen mee.
- **Voorbereide infrastructuur:** eindpunten, corridor, externe koppeling of energievoorziening staan buiten het voertuig. Plaatsing, eerste bereikbaarheid en voorbereiding worden meegerekend. Een bruikbare terugreisverbinding bewijst niet dat de eerste reis naar een onbekende bestemming mogelijk is.

Beide mogen worden onderzocht; hun missieclaims en kosten worden niet samengevoegd.

## 5. Twee toelatingspoorten

### Poort A — één onderscheidende ontdekkingsproef

Een kandidaat mag worden onderzocht zonder volledige fundamentele verklaring wanneer het dossier bevat:

1. Een uitvoerbare, lokaal gespecificeerde ingreep u, inclusief plaats en tijd.
2. Een meetgrootheid met eenheden, instrumentcalibratie en tijdregistratie.
3. Een vooraf vastgelegde effectvoorspelling of detectiedrempel, met geldig bereik.
4. Een conventionele nulhypothese, positieve instrumentcontrole en systematische-foutenbegroting.
5. Ongebruikte toetsgegevens of een geblindeerde beslisproef; selectie en analyse staan vooraf vast.
6. Een beperkte uitvoeromvang, afwijzingscriterium en bewaarregel voor iedere uitkomst.

Poort A betekent uitsluitend dat een proef inhoudelijk toetsbaar is. Laboratoriumtoegang, apparatuur en middelen moeten daarna concreet beschikbaar zijn; deze strategie doet geen aankoop of uitgave. Een uitslag is een bovengrens, conventionele verklaring of kandidaat-anomalie. Zij is nog geen motor.

### Poort B — promotie tot transportmechanisme

Voor een gericht transport-/voertuigprogramma is aanvullend nodig:

- Een gesloten effectief model dat binnen zijn geteste domein nieuwe omstandigheden voorspelt. Een definitieve theorie van alles is niet vereist.
- Echte bedieningsparameters, eindige actuatorsterkte, vertraging en een begin-/randwaardeprobleem.
- Volledige bron- en middelenboekhouding: veld, materiaal, pomp, steun, reservoir, verliezen, warmte en uitgaande impuls.
- Voor GR een complete energietensor met constitutieve wet en gekoppelde dynamica; voor andere fysica de expliciete vervanging en meetkaart.
- Toepasselijkheid van energievoorwaarden, quantumgrenzen, stabiliteit en bekende experimentele beperkingen.
- Oprichting, veranderen en afbouwen van het effect vanuit voorbereide maar fysiek bereikbare begincondities.
- Een kwantitatieve schaalwet naar het transportdoel, inclusief foutgrenzen en ongeteste regimes.

**Modelwerk en acceptatie hebben een verschillende drempel.** Een voorlopige B-bronscreen mag de kleinste gerichte berekening in VP07 toelaten: er is een expliciete bronhypothese, bedieningsparameter, geldig domein en één benoemde bewijsverplichting die de berekening kan beslissen. Dit is nog geen volledige B-acceptatie. Die volgt uit het gesloten model van VP07 en de relevante fysieke bewijslast van VP08 vóór payloadpromotie. Grotere numerieke opschaling vereist voldoende positief bewijs uit de beperkte berekening; een eerder geldig uitsluitingscriterium stopt de betrokken route.

Een lokale anomalie kan via A worden gevonden en daarna B onderzoeken. Een theoretische kandidaat kan B eerst op modelniveau voorbereiden. Geen van beide routes vervangt onafhankelijke fysieke replicatie vóór voertuigopschaling.

**Stopcriterium:** onbekend wordt niet als nul of geslaagd ingevuld. Een exacte onverenigbaarheid sluit de betrokken klasse; een ontbrekende grootheid houdt de kandidaat open maar blokkeert promotie.

## 6. Routekeuze op basis van literatuur en bestaande uitkomsten

| Route | Huidige betekenis | Eerstvolgende beslisvraag | Besluit |
|---|---|---|---|
| Complete quantumbron met aangepaste energieverdeling | Quantumvelden kunnen onder voorwaarden negatieve energieverwachtingen hebben; quantumongelijkheden begrenzen toegelaten profielen. [S6] | Welke voorbereide toestand, echte bediening en totale apparaattensor leveren welke meetbare afwijking, binnen die grenzen? | Alleen concrete kandidaatkaarten; geen aangenomen voorraad negatieve energie |
| Expliciete andere veldtheorie of zwaartekracht | Potentiële hypotheses buiten sommige GR-uitsluitingen | Welke aanname verandert, welke reeds geteste voorspellingen blijven correct, welke nieuwe afwijking is toetsbaar? | A-route mogelijk; B pas met stabiele effectieve dynamica |
| Hoffman/trace | Wiskundige modellen en voorgestelde fysische projecties; nog geen gekalibreerde transportactuator gevonden. [S7–S9] | Welke vaste ingreep-klok-detectorrelatie voorspelt iets nieuws? | Begrensd foundationspoor |
| Doorkruisbare wormgaten/emergente geometrie | Voorwaardelijke theoretische constructies met voorbereiding en expliciete koppeling. [S10] | Waar bevinden middelen en eindpunten zich en bestaat een bruikbaar transportprotocol in fysieke ruimte? | Afzonderlijke infrastructuurroute; niet als boordmotor tellen |
| Subluminale positieve-energie-schil | GR-vergelijkingsmodel, onder discussie over bron en overgangsgebied. [S2–S4] | Kan één dynamische bron de aangenomen toestand maken en de payload werkelijk versnellen? | Maximaal noodzakelijke referentie; geen actuele FTL-hoofdroute |
| Schwarzschild-momentcertificaat | Toets van effectieve respons en realisatievoorwaarden. [S1] | Sluit een bewezen afwijking een representatie uit en welke nieuwe meetbare voorspelling volgt? | Behouden met beperkt werkbudget; geen voertuigafhankelijkheid |
| Alleen verstrengeling, verborgen-tijdverwijdering of pulsmaximum | Verandert onder bekende aannames geen zelfstandig gekozen FTL-bericht | Is er überhaupt een nieuwe bedienbare voorspelling buiten de bestaande uitsluiting? | Geen verdere voertuigpromotie zonder nieuwe inhoudelijke hypothese |

Fuchs' gepubliceerde voorbeeld beweegt subluminaal en laat efficiënte acceleratie open; het besproken lichtpad heeft nog vertraging tegenover de vlakke referentie. [S2] Een latere studie rapporteert problemen in de overgangszone van onderzochte schillen, maar is beperkt tot bepaalde statische beginwaarden en profielen. Dat is een specifieke waarschuwing, geen universeel onmogelijkheidsbewijs. [S3] De radiatieve-stuurstudie werkt met subluminale fotonrecoil; materiaalbeperkingen, instabiliteiten en uitdempen blijven relevante grenzen. [S4]

## 7. Werkpakketten en harde acceptatie

Dit register voegt een voertuiggerichte volgorde toe. Bestaande I01–I09, M01–M07 en X01–X02 blijven hun oorspronkelijke betekenis en bewijs behouden. Taken worden via de bestaande owning issues uitgevoerd; dit plan vormt geen tweede registratie van experimentele successen.

| ID / eigenaar | Levering | Afhankelijkheid en acceptatie |
|---|---|---|
| **VP00 — #1/#6: missiecontract** | Gebeurtenissen, klokken, vacuümreferentie, payloadvariabelen en beide architecturen | Specificatie ligt in dit plan; numerieke voertuigspecificaties blijven voorlopig. Iedere latere kandidaat vult alle waarden in. |
| **VP01 — #4: kandidaatselectie A/B** | Hoogstens twee nieuwe inhoudelijk verschillende kandidaatkaarten per beslisronde; één actieve promotiekandidaat | A en B apart beoordelen. Geen onderscheidende voorspelling: parkeren. Exact uitgesloten klasse: afsluiten binnen scope. |
| **VP02 — #6: meet- en discriminatieprotocol** | Onzekerheden, blinde/shamcontrole, signaalbesluit, conventionele lekpaden en analyse | Kandidaat bepaalt de effectgrootte. Geen haalbare gevoeligheid of slechts optische herparametrisering: geen transportproef. |
| **VP03 — #4: integraalbewijs** | Bewezen ODE-/rand-, lage-frequentie-, interpolatie- en kanalenstaartgrenzen | Bestaande I05–I09. Eerst de ontbrekende analytische route; geen herhaling van de gesloten campagne. Volledig R2-certificaat pas bij alle positieve momentintervallen. |
| **VP04 — #2: trace-brug** | Eén vaste ingreep-, klok- en detectorkaart met ongebruikte toetsgevallen | Verborgen padding, postselectie en bekende kanalen als controles. Zonder nieuwe fysieke voorspelling blijft dit foundationswerk. |
| **VP05 — #5: alternatieve route en infrastructuur** | Eén concreet model met koppeling, voorbereiding, endpointplaatsing en causaliteitsanalyse | Verklaar eerste bereikbaarheid. Geen voertuigclaim voor uitsluitend een bulkdual of voorgeschreven tunnel. |
| **VP06 — #4: klein besturingsbewijs** | Alleen indien voor een volgende kandidaat nodig: eindige actuator, vertraging, saturatie en start/veranderen/stop in het gereduceerde model | Nieuwe inhoudelijke hypothese en vooraf vastgelegd protocol. Begrensde eindtoestand en impuls-/warmteafvoer; ideaal rangbewijs is onvoldoende. Geen warpclaim. |
| **VP07 — #4: gesloten transportmodel** | Kleinste model dat bron, bedieningsregio, materiaal en geometrie/voorspelling gezamenlijk ontwikkelt | Voorlopige B-bronscreen laat dit gerichte modelwerk toe. Volledige B-acceptatie volgt uit het model en relevante VP08-bewijslast. Begin-/randdata, behoud, constitutieve geldigheid, causaliteit en afbouw; geen groot 3+1-programma als een eerder geldig criterium al faalt. |
| **VP08 — #6: fysieke replicatie** | Kandidaatspecifieke meting met onafhankelijke apparatuur, analyse en herhaling | Poort A en VP02; echt onderscheidend resultaat met systematiekcontrole. Een bekende-fysicareferentie sluit deze anomalietaak niet. |
| **VP09 — #6: koppeling aan lading** | Instrumenteerde niet-levende payload, volledige massa/impuls/energie, aankomst en afremmen | VP07 plus relevante onafhankelijke fysieke replicatie uit VP08. Signaaloverdracht alleen bewijst geen massatransport. |
| **VP10 — #6: voertuigintegratie** | Bron, energie, warmte, draagstructuur, besturing, navigatie, omgeving en herstel gekoppeld | Functionele eisen zijn nu voorbereid; dimensionering pas op gevalideerde kandidaat en schaalwet. Iedere interface heeft een meetbare limiet. |
| **VP11 — #6: herhaalbare missie** | Vertrek, koerswijziging, aankomst, stop, terugkeer, klokken en herstart | VP09/VP10, causale operatieanalyse en onafhankelijke missiereview. Vereiste G en delta_tau inclusief onzekerheid; bemande fase apart. |
| **VP12 — #7: open uitwisseling en review** | Bronversies, hypotheses, gegevens, negatieve uitkomsten en correcties openbaar | Publicatie van dit plan; verdere inhoudelijke uitkomsten via bestaand finding-contract. AI-review, externe replicatie en CI afzonderlijk registreren. |

## 8. De directe uitvoervolgorde

**Nu gereed:** literatuurbeoordeling, missiekader, kandidaattemplate, werkpakketten en gezamenlijk prioriteitsbesluit. **Niet uitgevoerd in deze planronde:** nieuwe modelcampagne, laboratoriumproef, extra API-run, live-installatie of voertuigtest.

De eerstvolgende onafhankelijke werkstromen zijn:

1. **Kandidaat/toetsbaarheid:** vul maximaal twee kaarten met concrete, uit primaire bronnen of eigen expliciete hypotheses afgeleide input-outputvoorspellingen. Geef per kaart A en B een afzonderlijk oordeel. Een lege kaart is geen kandidaat.
2. **Metrologie/missie:** werk de vacuümreferentie, tijdsgebeurtenissen en systematische controles uit voor dezelfde kandidaten. Een algemene interferometerproef zonder transportdiscriminatie is onvoldoende.
3. **Begrensde fundamentele vraag:** kies óf een inhoudelijk ontbrekende integraalgrens óf één trace-meetkaart. Hergebruik geaccepteerde checks; geef geen nieuw nummer aan een uitgeputte proef.
4. **Integratie/review:** één integrator vergelijkt de kaarten en maakt GO voor een specifieke volgende proef, HOLD wegens benoemde ontbrekende informatie of STOP voor de betrokken klasse. GO is geen bewijs dat een effect bestaat.

Geldige afhankelijkheden mogen gelijktijdig worden onderzocht. De voorlopige B-bronscreen laat alleen gericht, begrensd modelwerk toe; een goed gespecificeerde lokale ontdekkingsproef kan via A eerder worden onderzocht. Volledige B-acceptatie en relevante fysieke replicatie gaan vooraf aan payloadpromotie. Alleen de betreffende claim wordt geblokkeerd, niet ieder onafhankelijk onderzoek.

## 9. Onderzoeksaandacht en stopregels

Voorstel voor de volgende inhoudelijke beslisronde:

| Werk | Richtaandeel |
|---|---:|
| Kandidaten, bron, schaal en causaliteit | 45% |
| Metrologie en missiecriteria | 25% |
| Integraalcertificering | maximaal 15% |
| Hoffman/trace en andere fundamentele bruggen | maximaal 10% |
| Integratie en open publicatie | 5% |

Dit is een bestuurlijke startkeuze, geen bewezen optimum, slagingskans, urenraming of nieuwe uitgavenautorisatie. Geen quotum vullen als er geen nieuwe toetsbare vraag bestaat. Een kostbaar numeriek-relativiteitsproject begint pas wanneer het een benoemde beslissing oplost die niet goedkoper analytisch kan worden beslist.

Stop of parkeer een kandidaat wanneer het effect verdwijnt in een operationele meetdefinitie, een bekende koppeling de uitkomst verklaart, een exacte hypothesetoets de vereiste toestand uitsluit, de geldige bovengrens het onderzoeksdoel niet kan halen, of benodigde besturing alleen wereldwijd instantaan in software wordt opgelegd. Een materieel gewijzigde hypothese of nieuw bewijs kan een nieuwe beoordeling rechtvaardigen; extra decimalen of een andere bestandsnaam niet.

## 10. Voertuigarchitectuur: functies vóór onderdelen

Er is nog geen onderbouwde reden om een specifieke motorvorm, spoel, reactor of romp te kiezen. De nuttige architectuur bestaat uit interfaces met eisen:

| Interface | Verplichte grootheden en bewijs |
|---|---|
| Bron naar fysiek effect | Totale bron, daadwerkelijke ingreep, meetkaart, bereik en foutgrenzen |
| Energie en voorbereiding | Totale massa, opslag, piek- en continuvermogen, voorbereiding en herladen |
| Impuls | Voertuig, steun, uitlaat/radiatie, externe ankers en omgeving samen |
| Warmte | Alle verliezen, capaciteit van reservoirs, temperaturen en afvoer |
| Materiaal | Constitutieve wet, druk/afschuiving, faalgrenzen en geldig regime |
| Besturing | Sensoren, begrensde actuatoren, vertraging, bereikbaarheid, saturatie en uitval |
| Payload | Eindige massa en volume; aantoonbare koppeling, versnelling en getijden |
| Navigatie | Bestemmingswereldlijn, waarneming, foutgroei, koerscorrectie en aankomstgebied |
| Omgeving | Inkomende deeltjes/licht, straling, energieopbouw en eventuele vrijgave bij stoppen |
| Klokken en informatie | Lokale gebeurtenissen, eigentijden en vrij gekozen berichten met vooraf vaste decoder |
| Stop en hergebruik | Fouttoestand, causale bereikbaarheid van afbouw, energie/impulsafvoer en meetbare eindtoestand |

De analyse van dynamische warpgeometrieën in [S11] laat zien waarom quantumstabiliteit bij een concrete kandidaat onderzocht moet worden. Het is geen universele uitsluiting van iedere andere theorie.

## 11. Wat van Hoffman concreet wordt gevraagd

De fysieke brug moet uiteindelijk de vorm hebben:

\[
u\;\longrightarrow\;\text{dynamica}\;\longrightarrow\;p(y,\Delta\tau\mid do(u)).
\]

Hier is u een werkelijk uitvoerbare ingreep, y een detectoruitkomst en Delta tau een gekalibreerde fysieke duur. Een tijdgemarkeerde eerste-terugkeerkernel kan de verborgen duurverdeling bewaren; zij bepaalt niet vanzelf de omzetting naar seconden. De gewone trace laat immers identieke zichtbare overgangen met meer verborgen tijd toe. [S8]

De whitepaper benoemt herstel van bekende fysica nog als conjectures. [S7] Dat maakt trace een onderzoeksprogramma. Een eerste onderscheidende lokale proef hoeft niet te wachten op herstel van alle natuurkunde. Wel moeten kaart, parameters en voorspelling vóór de toets vaststaan. Er is geen noodzaak een unieke verborgen ontologie te reconstrueren als de meetvoorspellingen identificeerbaar zijn.

Quantum Interface Theory gebruikt quantum-instrumenten. [S9] Onze gevolgtrekking is dat lokaal toegepaste, tracebehoudende standaardquantumoperaties de ongeconditioneerde verre toestand niet veranderen. Een nieuwe theorie die daarvan afwijkt moet haar gewijzigde dynamica of nieuwe fysieke interactie expliciet maken. Een anders benoemde matrixbewerking is onvoldoende.

## 12. Causaliteit en praktische grenzen

Vergelijkbare kloktijden lossen de globale causaliteitsvraag niet op. Bij een toekomstige sneller-dan-lichtkandidaat moet worden onderzocht welke gecombineerde operaties verschillende bewegende zenders mogen uitvoeren. Een voorkeurstructuur, verboden operaties of gewijzigde dynamica zijn aanvullende toetsbare hypothesen; ze mogen niet stilzwijgend worden verondersteld.

Een boordactuator moet alle noodzakelijke bronregio's kunnen bereiken tijdens vormen, sturen en stoppen. Een wereldwijde update van een metriek of kernel in software is geen lokaal apparaat. Een beschikbare wormgatkoppeling of reeds aangelegde corridor telt als infrastructuur en vereist eigen voorbereiding. GJW beschrijft expliciete grensinteracties en claimt geen causaliteitsschending. [S10]

Hardwareontwerp volgt pas waar een specifieke meet- of bronvraag het rechtvaardigt. De eerste nieuwe fysieke uitkomst kan ook een strengere bovengrens of uitsluiting zijn. Dat resultaat blijft openbaar en voorkomt verdere investering in een ongeschikte klasse.

## 13. Publicatie, hervatten en voltooiing

Dit plan is voltooid als het document, het machineleesbare register, het kandidaattemplate en de reviewconclusies openbaar en onderling consistent zijn. Dat sluit geen open wetenschappelijke taak.

Gebruik de bestaande issues [#1](https://github.com/SEVENSA-NL/star-warp-group/issues/1), [#2](https://github.com/SEVENSA-NL/star-warp-group/issues/2), [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4), [#5](https://github.com/SEVENSA-NL/star-warp-group/issues/5), [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) en [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7). Bestaande campagneledgers, historische W1-holds en bronbewijzen worden behouden. Nieuwe wetenschappelijke uitvoering vereist een echte nieuwe vraag, bevroren protocol en de geldende begrensde uitvoerroute. Geen onderzoekrun wordt door dit document automatisch gestart.

De openbare bronbranch/PR is direct leesbaar. Merge gebruikt de normale bronreview en toepasselijke CI-acceptatie. Documentatiepublicatie bewijst geen draaiende service, communitydeelname of fysieke replicatie.

**De eerstvolgende inhoudelijke doorbraakmaatstaf:** een expliciete kandidaat die een nieuwe gecontroleerde fysieke voorspelling levert, de relevante bron- en causaliteitsvragen doorstaat en onafhankelijke toetsing mogelijk maakt. Het aantal simulaties of documenten is daarvoor geen maatstaf.

## Primaire bronnen en leesbereik

- **S1** Mohsenvand, *Absorption of impulsive gravitational fronts by matter and by black holes*, v1, 10 december 2026. [Artikel](https://arxiv.org/html/2612.16383v1). Gelezen: testmaterieaannames, momenten, zwartgatinterpretatie en numerieke appendix. Preprint; de huidige volledige integraalcertificering is open.
- **S2** Fuchs et al., *Constant Velocity Physical Warp Drive Solution*, 2024. [v1](https://arxiv.org/html/2405.02709v1). Gelezen: constructie en §5.2–5.3. Constant-subluminale oplossing; acceleratie en het genoemde lichtpad afzonderlijk beoordeeld.
- **S3** Le, *On the boundary cost of source-consistent warp shells*, v1, 25 mei 2026. [Artikel](https://arxiv.org/html/2605.25417v1). Gelezen: methode, overgangszonebevindingen en beperkingen; geen eigen nieuwe reproductie van de gerapporteerde scan.
- **S4** Le, *Radiative steering of warp shells*, v4, 13 september 2026. [Artikel](https://arxiv.org/html/2606.22531v4). Gelezen: abstract, bron/impuls, ladingsteun, materiaalbeperkingen en open settlingvraag. Geen volledige proof-audit geclaimd.
- **S5** Olum, *Superluminal travel requires negative energies*, 1998. [Artikelrecord](https://arxiv.org/abs/gr-qc/9805003). Gecontroleerd: precieze sneller-aankomstdefinitie en generic-condition-afhankelijkheid in abstract.
- **S6** Pfenning en Ford, *The unphysical nature of Warp Drive*, 1997. [Artikel](https://arxiv.org/abs/gr-qc/9702026); [verdere quantumongelijkheden](https://arxiv.org/abs/gr-qc/9805037). Abstract en toepassingsscope gecontroleerd; geen universele QEI voor alle onbekende fysica verondersteld.
- **S7** Trace Institute, *A Science of Reality: Observers, Interfaces, and Traces*, 8 oktober 2026. [Whitepaper](https://traceinstitute.org/papers/Trace-Whitepaper.pdf), §5.1/Table 1. Onderzoeksprogramma en conjectures, geen voltooid transportmodel.
- **S8** *Trace Logic and Theory of Computation*, gehost werkdocument. [PDF](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf), §1.2 en §6.5–6.6. Leesdatum 13 december 2026; URL is niet versie-immutabel.
- **S9** Prentner, *Quantum Interface Theory*, 2026. [Auteurs-PDF](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf), §3.2. Quantum-instrumenten gelezen; no-signalling-gevolg expliciet als onze toepassing onder lokale standaardquantumaannames.
- **S10** Gao, Jafferis en Wall, *Traversable Wormholes via a Double Trace Deformation*. [v3](https://arxiv.org/html/1608.05687v3), abstract en §5. Specifieke gekoppelde AdS-constructie, geen aangetoonde fysieke voertuigpoort.
- **S11** Finazzi, Liberati en Barceló, *Semiclassical instability of dynamical warp drives*, 2009. [v2](https://arxiv.org/abs/0904.0141v2). Abstract en modelscope gecontroleerd; geen nieuwe stabiliteitsberekening.
- **S12** Santiago, Schuster en Visser, *Generic warp drives violate the null energy condition*. [v2](https://arxiv.org/html/2105.03079v2). Bronklasse en waarnemerafhankelijkheid gecontroleerd; aannames van de onderzochte metriekfamilie blijven expliciet.
- **S13** Barzegar, Buchert en Vigneron, systematische warp-/bronconsistentieanalyse, 2026. [v1](https://arxiv.org/html/2602.16495v1), §IV.6 en Appendix B door prioriteringsreviewer gelezen. Concrete kritiek blijft een reproductievraag, geen door ons nieuw bewezen weerlegging.

Eigen tekst: Star Warp Group / Sevensa, AI-assisted, onder de tekstlicentie van de repository. Bronpublicaties behouden hun eigen rechten.
