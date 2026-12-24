# Uitvoering voertuigwerkpakketten V2 — 13 december 2026

## Uitkomst en afbakening

De uitvoerbare reken- en beoordelingsronde is voltooid. Vier vooraf geregistreerde berekeningen slaagden in de eerste poging. De hoge-frequentiegrenzen van de integralen zijn aantoonbaar aangescherpt. Twee concrete kandidaten zijn doorgerekend en beoordeeld: een squeezed elektromagnetische modus en een trace-gerelateerd looptijdmodel. Geen van beide levert een toegelaten fysiek mechanisme voor sneller transport. Er is geen motor, voertuig, fysieke anomalie of volledige integraalcertificering aangetoond.

Dat verschil is bepalend voor de vervolgstappen. Deze ronde heeft nieuwe bewijsgrenzen en uitsluitende controles opgeleverd. Zij heeft de ontbrekende lokale bron, meetbare nieuwe interactie en voertuigkoppeling niet ingevuld. Die onbekenden staan in de kandidaatkaarten en de eisenmatrix als onbekend geregistreerd.

De publieke preregistratie staat op [commit 3095dd5](https://github.com/SEVENSA-NL/star-warp-group/tree/3095dd5a254dfd4053855a18a63a243d767e1211). De bijbehorende [GitHub-registratie](https://github.com/SEVENSA-NL/star-warp-group/issues/1#issuecomment-7676968058) is vóór de lokale uitvoerstart aangemaakt. De eerste feitelijke uitkomsten zijn [direct gedeeld](https://github.com/SEVENSA-NL/star-warp-group/issues/1#issuecomment-7676980835). De volledige versiegeschiedenis bewaart zowel het vooraf vastgelegde ontwerp als de werkelijke resultaten.

## Wat daadwerkelijk is uitgevoerd

| Onderdeel | Werkelijke uitvoering | Uitkomst |
|---|---|---|
| Missiecontract | 15 vaste synthetische gevallen; exacte rationale vergelijkingen van tijdsintervallen | 15/15 bedoelde beslissingen: 2 geldige specificaties, 13 afwijzingen |
| Q1, quantumbron | Vier squeeze-instellingen; energie, fase, ruimtelijke integraal, detectorvensters en veldtruncatie | 77/77 model- en scopecontroles; geen transportpromotie |
| T1, trace/looptijd | Drie vooraf ingestelde rates, tien tijdpunten, lokale hold/release-ingreep | 14/14 controles; 30 vaste records; causaal model zonder vroege berichtrespons |
| VP03, integraalstaart | Exacte 32-termenserie, 16-termencontrole, twee restgrenzen, drie cutoffscenario's | 12/12 controles; 432 kanaal/cutoff-getuigen; kleinere huidige grenzen |
| Softwarebeveiligingen | 47 unit-/contracttests, met nep-kindprocessen voor uitvoergrenzen | 47 geslaagd; oude succesvolle budgetten blijven gesloten |
| Kruisreview | Andere agents controleerden code, afleiding, integratie en echte outputbytes | Geen resterende blokkerende fout binnen de gerapporteerde scope |

De aantallen zijn geen aantallen laboratoriumexperimenten of onafhankelijke ontdekkingen. Eén Q1-controle is een expliciete scopeverklaring. De 100-experimentencatalogus houdt zijn eigen eerdere status; deze vier aanvullende studies worden daar niet als honderd nieuwe of fysiek afgeronde experimenten bijgeboekt.

Alle vier suites gebruikten uitsluitend de Python-standaardbibliotheek. De campagne had één eerste poging en hoogstens één gedocumenteerde broncorrectie na een nonzero failure. De eerste poging slaagde; de nieuwe campagne is daarmee gesloten. Er is geen betaalde API, hardware of externe dienst voor een wetenschappelijke run gebruikt. De oude onderzoeksrunners zijn niet opnieuw uitgevoerd.

## 1. VP03: smallere grenzen, en een beslissende grens aan deze methode

### Wat de nieuwe afleiding doet

Het vorige dossier begrensde de hoge-frequentiebijdrage van behouden Schwarzschild-verstrooiingskanalen met een bovengrens voor reflectie. De nieuwe berekening integreert dezelfde bestaande puntgewijze bovengrens nauwkeuriger. Zij lost geen nieuwe verstrooiingsvergelijking op en integreert het oude rooster met transmissiewaarden niet opnieuw.

Voor de expliciete modelvoorwaarden gelden

\[
0\le E_{\ell,p}(b)\le J(q,b,p),\qquad
J=\int_b^\infty\frac{q^2x^{-p}}{(2x^2-q)^2}\,dx,
\]

met \(q=\ell(\ell+1)/27\), \(b^2>q\) en \(p>1\). De fysieke verstrooiingsgrens komt uit Boonserm en Visser, vergelijkingen 15, 23 en 24, onder de voorwaarden van een reële passieve Schwarzschild-potentiaal. [Primaire bron](https://arxiv.org/abs/0806.2209v2)

Onze aanvullende integratiestap gebruikt

\[
A=\frac{q^2}{4}b^{-p-3},\qquad z=\frac{q}{2b^2}<\frac12,
\qquad
J=A\sum_{n=0}^{\infty}\frac{(n+1)z^n}{p+3+2n}.
\]

We behouden 32 positieve termen en begrenzen de rest op twee afzonderlijke manieren: met de som van geometrische gewichten en met een afnemende verhouding tussen opeenvolgende termen. De kleinste van de twee geldige restgrenzen blijft een geldige bovengrens. Alle beslissende berekeningen gebruiken exacte breuken; de accumulatie en de constante pi worden naar buiten begrensd. De tekstafleiding en interne tweede algebra-review staan bij de bron.

Een essentieel onderscheid blijft behouden: de lagere seriesom begrenst de integraal van een **wiskundige bovengrens**, niet de echte fysieke reflectie. De werkelijke reflectie krijgt hier alleen een ondergrens nul. De methode beweert geen strengere fysieke ondergrens dan zij kan bewijzen.

### Gemeten verbetering in de berekening

| Moment | Eerdere staartintervalbreedte | Nieuwe breedte | Relatieve verkleining | Vooraf toegewezen deelbudget |
|---|---:|---:|---:|---:|
| N1 | 0,670409% | 0,548364% | 18,2045% | 0,1% |
| N2 | 1,339253% | 1,122105% | 16,2141% | 0,1% |
| N3 | 1,757262% | 1,500813% | 14,5937% | 0,1% |

Deze percentages zijn ten opzichte van de vooraf vastgelegde **diagnostische momentschattingen**. Het zijn geen gecertificeerde relatieve fouten van de volledige echte momenten. De huidige hoge-frequentiegrenzen blijven bij alle drie de momenten boven hun deelbudget.

De nieuwe seriesom levert bovendien een nuttig negatief resultaat: zelfs de bewezen ondergrens van deze specifieke geïntegreerde bovengrens ligt bij de oorspronkelijke cutoff boven het deelbudget. Alleen meer termen of meer decimalen in dezelfde methode toevoegen kan dit probleem dus niet oplossen. Dat bewijst geen te grote werkelijke reflectie; het bewijst dat deze begrenzingsmethode op die cutoff het gestelde budget niet kan halen.

### Wat een hogere cutoff zou veranderen

| Moment | Berekende breedte voor de staart ná dubbele cutoff | Deelbudget gehaald? | Status |
|---|---:|---|---|
| N1 | 0,00262528% | Ja | Prognose; extra frequentieband nog niet geïntegreerd |
| N2 | 0,00126869% | Ja | Prognose; extra frequentieband nog niet geïntegreerd |
| N3 | 0,000406983% | Ja | Prognose; extra frequentieband nog niet geïntegreerd |

De verdubbeling is een onderbouwde vervolgrichting voor de **staartbegroting**. Om haar werkelijk te benutten moet de tussenliggende band met voldoende foutgrenzen worden berekend. De nieuwe voorspelling mag niet in het oude totale moment worden geplakt alsof die band al bestaat.

Volledige certificering blijft open door vijf eerdere foutklassen: de numerieke verstrooiingsvergelijking, de horizon- en verafrandvoorwaarden, het verschil tussen de echte respons en het interpolatiemodel, de lage-frequentierest en de oneindige som over hoekmodi. De eerdere diagnostische R2-waarde wordt door deze ronde niet tot een bewezen R2-ondergrens gepromoveerd. Een gecertificeerde responsongelijkheid zou bovendien nog geen voertuigbron of voortstuwingsmechanisme leveren.

Bewijs: [afleiding](TAIL_SERIES_PROOF.md), [resultaten](../results/vehicle-v2-execution-20261213/tail_refinement.json), [finding F0009](../findings/SWG-F-0009.json).

## 2. Q1: lokale negatieve energie correct doorgerekend

Een squeezed quantumtoestand kan in dit model een lokale, vacuümafgetrokken negatieve energiedichtheid hebben. De formule en de positieve volledige modusenergie zijn bekend uit Hsiang en Ford, appendix A20–A22. Deze ronde controleert hun toepassing bij vaste parameters en onderzoekt expliciet de boekhoud-, detector- en causaliteitsbeperkingen. [Primaire bron](https://arxiv.org/abs/0806.1512v1)

Bij \(\lambda=1550\,\mathrm{nm}\), \(V=10^{-9}\,\mathrm{m^3}\) en een periodiek normalisatievolume is

\[
u(\phi)=\frac{hc}{\lambda V}
\left[\sinh^2r-\sinh r\cosh r\cos(2\phi)\right],
\qquad E=\frac{hc}{\lambda}\sinh^2r.
\]

| Instelling | Lokale minimumverwachting | Volledige modusenergie | Duur van één negatief interval |
|---|---:|---:|---:|
| r=0,5 | −4,05056 × 10⁻¹¹ J/m³ | +3,48000 × 10⁻²⁰ J | 0,897270 fs |
| r=1 | −5,54068 × 10⁻¹¹ J/m³ | +1,76998 × 10⁻¹⁹ J | 0,580145 fs |
| r=2 | −6,29053 × 10⁻¹¹ J/m³ | +1,68580 × 10⁻¹⁸ J | 0,221382 fs |

Een femtoseconde is \(10^{-15}\) seconde. De kleine tijdvensters zijn uitkomsten van het gekozen ideale model, geen aangetoonde uitleessnelheid van een instrument.

Meer squeezing maakt in deze ene modus de lokale negatieve ondergrens niet onbeperkt diep: zij nadert \(-hc/(2\lambda V)\), terwijl de volledige positieve modusenergie blijft groeien. Vermenigvuldigen van de lokale minimumwaarde met het hele volume zou alle verschillende ruimtelijke fasen vervangen door dezelfde gunstige fase. Dat is een foutieve energiebegroting.

De berekening behandelt de detector ook expliciet. Het gemiddelde over een halve optische periode verwijdert de interferentieterm. Bij r=1 wordt de gemiddelde energiedichtheid dan ongeveer +1,76998 × 10⁻¹⁰ J/m³. Een homodynemeting van een moduskwadratuur is zonder aanvullend detectormodel geen directe meting van de lokale spanning-energietensor. Het tijdvensteronderzoek is evenmin een universeel bewijs over quantumenergie-ongelijkheden.

Een éénmodustruncatie is ook geen volledige lokale veldtheorie: de getrunceerde veldcommutator kan op gelijke tijd tussen verschillende posities niet nul zijn. De overige veldmodi blijven nodig voor de volledige lokale veldalgebra, zelfs als hun vacuümafgetrokken gemiddelde energie nul is. Dit is een waarschuwing tegen het behandelen van een globale toestandparameter als een onmiddellijk over de ruimte werkende actuator.

**Besluit:** Q1 is een afgeronde controle op bekende fysica. De kandidaat krijgt geen promotie naar een nieuwe anomalie of transportmodel. Pomp, kristal, steunspanningen, overige velden, verliezen, warmte, eindige voorbereiding en uitschakeling zijn nog niet als één totale bron gesloten. Er is geen payloadkoppeling.

Bewijs: [bronanalyse](Q1_SOURCE_SCREEN_NL.md), [kandidaatkaart](../data/candidates/Q1.json), [resultaten](../results/vehicle-v2-execution-20261213/quantum_candidate.json), [finding F0007](../findings/SWG-F-0007.json).

## 3. T1: een fysieke looptijd ontbreekt niet vanzelf in een verborgen trace

Het trace-werkdocument onderscheidt formele computationele resultaten van nog te beantwoorden fysieke en empirische vragen. Een zichtbare overgangswet bewaart niet automatisch een gekalibreerde fysieke duur. [Primaire bron, §1.2 en §6.5](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

De nieuwe berekening gebruikt vier gerichte links van één meter en vergelijkt twee expliciete tijdwetten. In het eerste model kost een ruimtelijke sprong geen vluchttijd: alleen de exponentiële wachttijd telt. In het tweede model krijgt iedere link de minimale duur d/c plus dezelfde wachttijd. De enige berichtkeuze is lokaal vasthouden of vrijgeven; alle rates zijn vooraf ingesteld.

Voor de centrale instelling van 10⁹ sprongen per seconde volgt:

| Grootheid | Sprongmodel zonder vluchttijd | Model met d/c per link |
|---|---:|---:|
| Totale afstand | 4 m | 4 m |
| Gemiddelde aankomsttijd | 4 ns | 17,3425638 ns |
| Ondergrens aankomstfront | 0 in het abstracte sprongmodel | 13,3425638 ns |
| Aankomstkans vóór of op 5 ns | 73,4974% | 0% |
| Volgende zichtbare eindbestemming | Toestand 4 | Toestand 4 |

Dezelfde zichtbare bestemming levert dus geen gelijke fysieke reistijd op. De ogenschijnlijke factor 3,33564 winst van de lichtlooptijd tegenover het naïeve gemiddelde ontstaat door het verwaarlozen van de vluchttijd. Het verschil tussen de twee onafhankelijke numerieke CDF-berekeningen bleef maximaal 8,88178 × 10⁻¹⁶, binnen de vooraf gekozen tolerantie.

Deze uitkomst is conditioneel: het tweede model **neemt** de gewone lokale minimale vluchttijd aan. Het leidt die wet niet af uit Hoffman en bewijst niet dat iedere denkbare nieuwe theorie lokaal moet zijn. Het laat precies zien welke extra fysieke uitspraak nodig is om van een abstracte trace naar een transportclaim te gaan: een toetsbare actuator-, klok- en detectorkaart met een voorspelling die van de gewone causale vergelijking afwijkt.

**Besluit:** de bekende vergelijkingsberekening is afgerond. Een fysieke trace-meetbrug, nieuwe voorspelling en voertuigpromotie blijven open. Meer verborgen stappen verwijderen of de procesklok sneller zetten geldt niet als een nieuwe fysieke ingreep.

Bewijs: [afleiding](TRACE_LATENCY_MODEL.md), [kandidaatkaart](../data/candidates/T1.json), [resultaten](../results/vehicle-v2-execution-20261213/trace_candidate.json), [finding F0008](../findings/SWG-F-0008.json).

## 4. Missie, meetregels en voorbereiding buiten het voertuig

Het missiecontract voorkomt dat een korte boordtijd als een korte aardse reistijd wordt gerapporteerd. De vergelijking gebruikt afzonderlijk de aardse duur, de voertuigeigentijd, een operationeel gelijkwaardige vacuümreferentie en de absolute maximale aardse duur. Tijdonzekerheden worden als intervallen ingevoerd.

De conservatieve winstondergrens is de kleinste referentietijd gedeeld door de grootste missieduur. Zij moet strikt boven één liggen. De klokafwijking wordt eveneens conservatief begrensd uit alle intervaluiteinden. Daarnaast zijn een juist informatie- of payloadcriterium, gelijke gebeurtenissen, volledige middelenboekhouding en expliciete causaliteitsvoorwaarden nodig. Een pulsmaximum, onbekende selectiecode of verborgen eindpunt kan deze toets niet vervangen.

Van de vijftien synthetische gevallen slagen alleen de twee vooraf bedoelde specificaties. Dertien gevallen vallen af, waaronder een korte boordtijd met lange aardse duur, gelijke maar onpraktisch lange tijden, overlappende foutintervallen, een trage-mediumreferentie, postselectie, een verborgen pomp en een onbekende architectuur. De aparte infrastructuurvariant mag als specificatie slagen wanneer zij haar voorbereide eindpunten eerlijk benoemt. Dat is nog steeds geen fysiek bewijs.

De voorbeeldgrens van 1% klokverschil blijft een voorlopig criterium. De ingevulde tijden zijn synthetisch; er is geen echte missieafstand of operationeel voertuig gekozen.

De GJW-literatuuraudit behandelt een alternatief met twee voorbereide grenssystemen en een expliciete koppeling. Het oorspronkelijke artikel concludeert niet dat die constructie causaliteit schendt. Onze engineeringaudit vraagt daarom naar de fysieke eindpunten, de koppeling, haar vertraging en het voorbereidingsbudget voordat deze route als zelfstandig voertuig kan worden opgevoerd. [Gao–Jafferis–Wall](https://arxiv.org/html/1608.05687v3)

Bewijs: [missieresultaten](../results/vehicle-v2-execution-20261213/mission_contract.json), [finding F0010](../findings/SWG-F-0010.json), [GJW-audit](GJW_RESOURCE_AUDIT.md).

## 5. Status van alle dertien werkpakketten

| Werkpakket | Afgerond in deze ronde | Wat de oorspronkelijke doelstelling nog openhoudt |
|---|---|---|
| VP00 — Missiecontract | Rekenkundige acceptatiecriteria en 15 vaste gevallen uitgevoerd | Echte kandidaat, missieparameters, fysieke kalibratie en definitieve grenswaarden |
| VP01 — Kandidaten | Twee complete beoordelingskaarten, berekeningen en A/B-besluiten | Geen kandidaat met een aangetoonde nieuwe transportvoorspelling toegelaten |
| VP02 — Metrologie | Discriminatieregels, negatieve controles en kandidaatgebonden meetverplichtingen | Instrumenten, echte foutbegroting, detectorrespons en meetdata |
| VP03 — Integralen | Nieuwe afleiding, exacte restgrenzen en 432 getuigen | Volledige foutbegroting, extra banden en beslissende volledige momentintervallen |
| VP04 — Trace-meetbrug | Nieuwe continue-looptijdvergelijking en supportanalyse | Fysieke actuator/klokmap en onderscheidende meetvoorspelling |
| VP05 — Alternatief/infrastructuur | Concrete GJW-middelenaudit voltooid | Fysieke eindpunten, bron en implementeerbare koppeling |
| VP06 — Begrensde besturing | Noodzaak opnieuw getoetst aan beide kandidaten | Conditioneel geparkeerd: geen toegelaten kandidaat vereist nu een nieuwe besturingsreferentie |
| VP07 — Gesloten transportmodel | Bronlacunes en afwijzingsgronden expliciet geregistreerd | Geen totale lokale bron, bedienbare interactie of payloadkoppeling |
| VP08 — Fysiek effect/replicatie | Benodigde bewijsroute concreet gemaakt | Onderscheidende proef, apparaat, metingen en externe fysieke replicatie |
| VP09 — Niet-levende payload | Afhankelijkheden en acceptatie behouden | Relevante fysieke koppeling, schaalwet en intact massatransport |
| VP10 — Voertuigintegratie | Elf interfaces aan toetsen en bewijs gekoppeld | Alle elf fysiek OPEN; massa, vermogen, warmte, materiaal en grenzen onbekend |
| VP11 — Herhaalbare missie | Missie-/herenigingscriteria beschikbaar | Een geaccepteerd voertuig, navigatie, terugkeer, afbouw en reset |
| VP12 — Open uitwisseling | Publieke preregistratie, directe uitkomstmelding, vier nieuwe findings en bronpublicatie | Reguliere bronmerge en onafhankelijke externe beoordeling afzonderlijk bewijzen |

De exacte status, bewijsverwijzingen en vervolghandelingen staan in [het uitvoeringsregister](../data/workpackages/vehicle-v2-execution-20261213.json). De [voertuigeisenmatrix](../data/workpackages/vehicle-acceptance-matrix.json) benoemt per interface de toets en ontbrekende gegevens. Een administratief complete matrix betekent hier niet dat één van de fysieke interfaces is geaccepteerd.

## 6. Resterend werk met concrete acceptatie

### R1 — Een onderscheidende fysieke kandidaat

Lever een kaart met een daadwerkelijk lokale ingreep, meetbare detectoruitkomst, vaste parameterkaart en een voorspelling die niet uitsluitend de bekende Q1- of T1-controle herhaalt. Benoem de conventionele nulhypothese en een vooraf vastgelegde verwerpingsregel. Done: de kandidaat is falsifieerbaar en geschikt voor één begrensde discriminator. Een nieuwe naam, meer squeezing, minder zichtbare stappen of sneller ingestelde modeltijd is onvoldoende.

### R2 — Een gesloten bron en eindige bediening

Voor de toegelaten kandidaat moeten pomp, materiaal, steun, velden, warmte, impuls en omgeving in één controleerbare dynamica worden verbonden. Bediening moet vorming, verandering en afbouw bereiken met eindige vertraging en verzadiging. Done: de bron voorspelt een waarneembare respons met een foutbegroting en toont sluitende totale boekhouding in het opgegeven domein. Een globaal voorgeschreven metriek of toestand telt niet als bedienbaar apparaat.

### R3 — Gevalideerde eindige-frequentieberekening

Ontwikkel eerst aantoonbare ODE- en randfoutgrenzen voor de relevante verstrooiing. Bereken daarna, onder een nieuw inhoudelijk protocol, de benodigde band tot tweemaal de huidige cutoff. Done: de eindige band en haar fouten zijn omsloten en sluiten aan op de hier bewezen hogere-cutoffstaart. Een gewone dichter bemonsterde curve zonder foutgrenzen sluit deze taak niet.

### R4 — Overige integraalresten en volledige R2-beslissing

Bewijs de lage-frequentierest en de oneindige hoekmodistaart; begrens het verschil tussen een interpolant en de echte respons. Combineer pas daarna positieve volledige momentintervallen. Done: een strikt gerechtvaardigde R2-beslissing binnen de oorspronkelijke foutbegroting, of een eerlijk interval dat geen beslissing toestaat. Dit blijft een respons-/materiemodelvraag en geen motorbewijs.

### R5 — Fysieke discriminatie en onafhankelijke herhaling

Koppel een toegelaten nieuwe-effectkaart aan echte apparatuur en vooraf gemeten kalibraties. Registreer alle pogingen, sham-/positieve controles, timing, gewone lekpaden en onzekerheden. Done: een onderscheidende fysieke uitkomst met uitgesloten bekende verklaringen en een relevante herhaling door een onafhankelijk team. Interne agents, dezelfde software of een herhaalde simulatie tellen niet als die externe meting.

### R6 — Payload en de elf voertuiginterfaces

Pas bij een geaccepteerd mechanisme en relevante fysieke bewijzen volgt een kleine niet-levende lading, met behoud van integriteit, afremmen en volledige energie/impulsboekhouding. Gebruik de elf-interface-matrix voor schaal, besturing, navigatie, omgeving, klokken en hergebruik. Done: toetsbare waarden en foutgrenzen sluiten iedere interface en de onbemande heen-/terug-/resetmissie. Er wordt nu geen motorvorm of vermogensbron gekozen uit ontbrekende gegevens.

### R7 — Reguliere bronacceptatie en externe review

De resultaten zijn openbaar via de bronbranch en findings. Voor opname in main gelden de bestaande bronreview en toepasselijke interne CI. Done: een bewijs gekoppeld aan de daadwerkelijk te mergen commit en de reguliere merge. Publicatie, lokale groene controles en interne AI-review vervangen die bronacceptatie niet. Een externe reviewer kan het algebra- en bronbewijs nu concreet beoordelen aan de hand van de gepubliceerde bestanden.

## 7. Validatie, herkomst en hervatten

De gecombineerde wetenschappelijke source-/inputdigest is:

`9ba6c3eba437eee8996cae7ddd1837375c835c9219307839c1904ea15f522f55`

De eerste campagnepoging is gestart op 13 december 2026 om 17:34:13 UTC en afgerond om 17:34:14 UTC. De preregistratiecomment heeft GitHub created_at en updated_at 17:34:06 UTC; de broncommit is eerder gepubliceerd. Het lokale receipt en de publieke protocollen hebben dezelfde tien bron-/inputhashes. Dezelfde historische wrapperbytes blijven apart gearchiveerd, zodat eerdere receipts hun oorspronkelijke uitvoerversie blijven bewijzen.

De programmavalidator controleert de oude en nieuwe receipts, de vier nieuwe uitvoerbestanden, protocollen, niet-fysieke claimvelden en findings. De aanvullende provenance-review controleert ook afwijzing van opzettelijk gewijzigde bewijsbytes. Zulke validatie beoordeelt de integriteit en begrenzing van het dossier. Zij certificeert geen natuurkundige waarheid of onafhankelijke laboratoriumreplicatie.

Controle zonder een wetenschappelijke campagne opnieuw te starten:

```bash
python -B scripts/validate_program.py
```

Hervatten gebeurt vanuit de bestaande issues #1, #2, #4, #5, #6 en #7 en het uitvoeringsregister. De geslaagde campagne blijft gesloten. Nieuwe uitvoering vereist een werkelijk nieuwe bewijsverplichting en een vooraf geregistreerde methode; oude tellers of uitkomsten worden niet verwijderd. Voor een eventuele bronrollback worden wijzigingen regulier teruggedraaid terwijl historische protocollen, resultaten en correcties bewaard blijven.

Eigen tekst en afleidingen van Star Warp Group, AI-assisted. Primaire publicaties behouden hun eigen auteursrechten; er is geen externe volledige paper heruitgegeven.
