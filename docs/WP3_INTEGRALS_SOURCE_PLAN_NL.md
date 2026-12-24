# WP3 — integralen certificeren en causale bronmodellen ontwikkelen

**Datum: 13 december 2026. Eigenaar: Star Warp Group, werkpakket [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4). Aanleiding: [bevinding #9](https://github.com/SEVENSA-NL/star-warp-group/issues/9).**

## Doel, afbakening en besluit

De opdracht betreft de onafhankelijke onderbouwing van de Schwarzschild-responsmomenten uit [Mohsenvand, arXiv:2612.16383v1](https://arxiv.org/html/2612.16383v1), gecombineerd met volledige, causaal bestuurbare bronmodellen. Het historische W1-onderzoek naar Bianchi-integralen is een afzonderlijk traject. Zijn blokkades en poginglimieten blijven behouden; deze campagne heeft geen W1- of LOCAL-PUMP-proeven herhaald.

**Uitgevoerd:** controle van de oorspronkelijke gegevens, drie numerieke reconstructies, exacte begrenzing van een interpolatiemodel, analytische grenzen voor een werkelijk deel van de frequentie-integralen, een gesloten gereduceerd mechanisch bronmodel en een exact covariant veldcertificaat. **Nog open:** het volledige foutinterval voor de drie Schwarzschild-momenten en een daadwerkelijk materiaalapparaat met complete bronnen en uitvoerbare besturing.

Een afgesloten softwareproef betekent dat haar controles zijn uitgevoerd. Zij maakt een bewust onvolledig integraalcertificaat niet volledig. De feitelijke uitkomsten staan in [de uitvoerregistratie](../results/response-source-20261213/run_receipt.json), [de responsaudit](../results/response-source-20261213/response_audit.json), [het bronmodel](../results/response-source-20261213/source_model.json) en [de onafhankelijke controles](../results/response-source-20261213/independent_controls.json).

## Aannames en acceptatie

Voor de respons gebruiken we het reële, passieve Schwarzschild-verstrooiingsprobleem, de gepubliceerde normalisatie en de afzonderlijke frequentie- en hoekmomentkanalen. De getallen zijn dimensieloze momenten $N_k/(Mc^2r_s^{2k})$. De oorspronkelijke gegevens gebruiken $x=GM\omega/c^3$; de alternatieve keuze $2x=\omega r_s/c$ vereist een andere voorfactor. Beide conventies zijn expliciet gecontroleerd.

De hoofdvraag is of

$$
 R_2=\frac{N_2^2}{N_1N_3}>1
$$

blijft gelden wanneer **alle** fouten zijn begrensd. Met positieve momentintervallen is het beslissende criterium

$$
 R_{2,\min}=\frac{N_{2,\min}^2}{N_{1,\max}N_{3,\max}}>1.
$$

Een positieve maat vereist $R_2\leq1$. Een robuuste overschrijding sluit die representatie voor de betreffende effectieve responsmomenten uit. Zij toont niet zelfstandig aan dat een werkelijk bouwbaar materiaal ANEC schendt of dat sneller-dan-lichttransport mogelijk is. Ook $R_2\leq1$ volstaat niet om een materiaal te construeren: verdere momentvoorwaarden en dynamica blijven nodig.

Een aanvullend, daadwerkelijk bewezen foutbudget van 1% per moment zou voldoende zijn: de conditionele ondergrens wordt dan ongeveer **1,030568873**. Dat is een berekende voldoende voorwaarde, geen gemeten nauwkeurigheid van de onderliggende integralen.

## Concreet takenregister

**Gereed** betekent uitsluitend voltooid binnen de genoemde scope. **Deels** betekent dat een deelbewijs bestaat. **Open** is inhoudelijk werk zonder voldoende bewijs. **Geblokkeerd** vereist eerst de aangegeven resultaten.

| ID | Taak | Status | Afhankelijkheden | Acceptatie |
|---|---|---|---|---|
| I01 | Bron en data vastpinnen | Gereed binnen scope | Geen | DOI-archief, Git-tag, originele grid en licentie zijn bytevast gecontroleerd. |
| I02 | Normalisatie en analytische controles | Gereed binnen scope | I01 | Acht exacte controles; onder meer de homogene bol met R2=6/7 en correcte frequentie-eenheden. |
| I03 | Opgeslagen respons onafhankelijk integreren | Gereed binnen scope | I02 | Drie momentschattingen met 49 modi en 10.061 punten; kern en staarten afzonderlijk gerapporteerd. |
| I04 | Interpolatiemodel exact integreren | Gereed binnen scope | I03 | Naar buiten afgeronde rationale grenzen voor alle segmenten van de gespecificeerde interpolant. |
| I05 | Hoge-frequentierest begrenzen | Deels | I02 | Analytische intervallen geleverd; breedten 0,6704%, 1,3393% en 1,7573% overschrijden het toegewezen budget van 0,1%. |
| I06 | Gevalideerde golfoplossing | Open | I01, I02 | Horizon- en verre-randreeksen, ODE-buizen met afronding, matching en fluxbalans voor iedere frequentiecel. |
| I07 | Echte functie en lage frequenties insluiten | Open | I06 | Integraalinsluiting van de echte transmissie, inclusief het hele interval 0..xmin voor alle modi. |
| I08 | Oneindige modisom begrenzen | Open | I06 | Uniforme boven- en ondergrens voor alle modi boven 50 en gekoppelde frequentiegebieden; fout <=0,003 per moment. |
| I09 | Volledige R2-claim beslissen | Geblokkeerd | I05, I06, I07, I08 | Volledige positieve momentintervallen en N2_onder^2/(N1_boven*N3_boven)>1; iedere foutpost heeft bewijs. |
| M01 | Dynamische eindige bron definiëren | Gereed binnen scope | Geen | Materiaalmassa, bewegende steun en pomp, twee veren en twee eindige golfkanalen met bevroren initialisatie. |
| M02 | Behoud en causale respons toetsen | Gereed binnen scope | M01 | 18/18 controles binnen scope: behoud, vertraagd signaal, pomp-uit, tekenomkering, twee kanalen en negatieve controle. |
| M03 | Covariante bronklasse exact toetsen | Gereed binnen scope | Geen | 4/4 symbolische controles; de volledige tensor van vier klassieke canonieke velden sluit en T(k,k)>=0. |
| M04 | Materiaalwet vastleggen | Open | Geen | Dichtheid, opslagenergie, constitutieve wet, druk, afschuiving, temperatuur en verliezen hebben een bereik en onzekerheden. |
| M05 | Eindige actuator en stilzetten | Open | M04 | Ruimtelijke pomp, vermogensgrenzen, latentie, verzadiging, impulsafvoer, meetbaarheid en eindtoestand zijn gespecificeerd. |
| M06 | Volledige apparaatbron in 3+1 dimensies | Geblokkeerd | M04, M05 | Een gezamenlijke actie levert alle componenten van de totale tensor, covariant behoud en causaal goedgestelde dynamica. |
| M07 | Gravitationele koppeling en brontoets | Geblokkeerd | M06 | Vertraagde koppeling, elastische bolmodi en bewezen staarten; energievoorwaarden met aantoonbare toepasbaarheid. |
| X01 | Open publicatie en inhoudelijke controle | Gereed binnen scope | I03, I04, I05, M02, M03 | Bevindingen, schema/hashvalidatie en aparte AI-review; ruwe uitvoer en negatieve resultaten blijven behouden. |
| X02 | Bronmerge en externe replicatie | Open | X01 | Vereiste interne CI en onafhankelijke bronreview op de exacte commit; externe replicatie apart aantonen. |

Het [machineleesbare takenregister](../data/workpackages/response-source-20261213.json) bevat dezelfde 18 taken, afhankelijkheden en concrete vervolgactie per taak.

## Werkelijke resultaten: integralen

De audit gebruikte de aan het archief gekoppelde gegevens met SHA-256 `cbe9e298e95742d0b2f847a6295c42c726cfe705c7896f5a070980bd87d94af8`. Er zijn **geen nieuwe verstrooiings-ODE’s opgelost**. Onafhankelijke verwerking van bestaande waarden is waardevol, maar vervangt een onafhankelijke gecertificeerde oplossing niet.

De drie diagnostische reconstructies geven:

| Methode | $R_2$ |
|---|---:|
| Simpson | 1,0726654255 |
| PCHIP | 1,0726649772 |
| Half zo dicht rooster | 1,0726640458 |

Hun overeenkomst is een gevoeligheidscontrole. De ruim 1,0726 is nog geen gecertificeerde ondergrens. In de opgeslagen respons overschrijden 753 waarden de passiviteitsgrens 1 een klein beetje; de grootste overschrijding is ongeveer $1,245\times10^{-10}$. Deze waarden zijn behouden en niet stilzwijgend afgeknipt.

Het exacte certificaat voor lineaire interpolatie geldt voor dat gekozen vervangingsmodel. Voor de werkelijke hoge-frequentiestaart van behouden kanalen is daarnaast een analytische transmissiegrens gebruikt, gespecialiseerd uit [Boonserm en Visser, arXiv:0806.2209](https://arxiv.org/pdf/0806.2209). De toepassingsvoorwaarden zijn per kanaal gecontroleerd.

| Moment | Bewezen interval voor uitsluitend de hoge-frequentiestaart | Breedte als percentage van de diagnostische momentschatting |
|---|---:|---:|
| $N_1$ | [0,2599511408; 0,2790113815] | 0,6704% |
| $N_2$ | [1,6816481367; 1,9497872373] | 1,3393% |
| $N_3$ | [10,2140613857; 12,5238838764] | 1,7573% |

De getoonde decimale intervallen zijn naar buiten afgerond; de exacte rationale grenzen staan in de JSON-uitvoer. Deze breedten zijn groter dan het vooraf toegewezen **0,1% budget voor dit onderdeel**. Bovendien ontbreken nog andere foutgrenzen. Daarom blijft het volledige certificaat open. Een passend volgende onderzoek richt zich op een ontbrekende bewijsstap; nog een vergelijkbaar rooster zonder nieuwe foutanalyse sluit deze leemte niet.

## Werkelijke resultaten: bron en causaliteit

Het mechanische model bevat een materiaalmassa, bewegende steunmassa, voorbereide pompmassa en twee afzonderlijke elastische kanalen. Voorbereiding: **0,015 J** en **0,3 kg·m/s**. Tijdens de 60 s lange modelperiode ontvangt de bron geen externe energie. Beide kanalen zijn 360 m lang; de eerste eindpuntinteractie ligt buiten die periode.

Alle **18 geregistreerde controles** slagen. De grootste relatieve energieresidu is $1,018\times10^{-14}$; de grootste impulsresidu is $5,052\times10^{-15}$ kg·m/s. Matrixexponentiaal en onafhankelijke DOP853-integratie verschillen maximaal $1,620\times10^{-12}$ per gebruikte SI-toestandscomponent.

Op 6 m afstand begint de invloed bij een voortplantingssnelheid van 3 m/s pas na **2 s**. De voorafgaande waarden zijn exact nul volgens de vertraagde veldoplossing. Er is geen numerieke voorrespons weggefilterd. Bij 2,5 s is de verplaatsing ongeveer 0,009280756 m.

Na 60 s bevindt zich ongeveer 0,005893489 J lokaal, 0,003642605 J in het meetkanaal en 0,005463907 J in het reservoir. Het reservoir weglaten veroorzaakt precies het bijbehorende schijnbare energietekort. De energie verdwijnt niet.

De ideale lokale besturing en meting hebben rang 6. Een doelbewust geval met samenvallende interne frequenties verlaagt de waarneembaarheid tot rang 4. Daarmee is ook een concrete beperking vastgelegd. De neutrale translatiemodus blijft aanwezig: terugkeer naar de oorspronkelijke positie en een uitvoerbare reset zijn niet aangetoond. Longitudinale spanning en een volledig driedimensionaal materiaallichaam vallen buiten dit model.

## Exact covariant veldcertificaat en negatieve conclusie

Een tweede, afzonderlijk bronmodel gebruikt vier reële klassieke canonieke scalaire velden met een positieve kinetische matrix en een niet-negatieve lokale potentiaal. De volledige tensor **binnen deze veldklasse** is expliciet afgeleid. Alle vier symbolische behoudsidentiteiten verdwijnen exact op de bewegingsvergelijkingen. De vacuümmassamatrix is positief en de karakteristieken liggen op de metrische lichtkegel.

Voor iedere reële nulvector geldt exact:

$$
 T_{\mu\nu}k^\mu k^\nu
 =\sum_a(k^\mu\partial_\mu\phi_a)^2\geq0.
$$

**Besluit:** deze klassieke, minimaal gekoppelde canonieke bronklasse kan geen doeltensor leveren die onder dezelfde Einstein-materieaannames puntgewijs negatieve null-energie vereist. Dit is een bruikbare uitsluiting. Zij omvat geen quantumgerenormaliseerde stress, niet-canonieke kinetiek, niet-minimale koppeling of gewijzigde zwaartekracht.

De veldnamen “pomp”, “steun” en “reservoir” identificeren geen bestaande materialen. Het certificaat bewijst lokale wiskundige sluiting, geen globaal ruimtetijdverloop, onomkeerbare warmteafvoer of realiseerbare motor. Zie het vastgelegde [covariante protocol](../experiments/source/COVARIANT_PROTOCOL.json).

## Zes eerstvolgende bewijsopdrachten

1. **Gevalideerde verstrooiingsoplossing.** Leid horizon- en verre-randreeksen met resttermen af. Bouw een interval-ODE-/matchingroute die amplitude en flux insluit. Lever per frequentie een geldig interval; gevraagde solvertoleranties zijn onvoldoende.
2. **Lage-frequentiestaart.** Bewijs een uniforme restterm op het volledige ontbrekende interval. Neem de positieve, eerder niet geïntegreerde bijdragen boven kanaal 6 mee. Onbekend blijft onbekend in de begroting.
3. **Werkelijke eindige frequentie-integralen.** Combineer de gevalideerde respons met uitwaarts afgeronde adaptieve integratie. Certificeer de functie tussen de punten, niet alleen het opgeslagen interpolatiemodel.
4. **Hoge-frequentiegrens versmallen.** Bereken uit de analytische restterm welke afsnijpunten het 0,1%-deelbudget kunnen halen. Certificeer uitsluitend het daardoor noodzakelijke extra interval; bewijs de rest analytisch. Leg deze gewijzigde methode vooraf vast.
5. **Oneindige kanalenstaart.** Bouw een gezamenlijke frequentie-/kanaalgrens uit barrièreonderdrukking met bewezen rest. Een fit op kanalen 34–50 of een uniforme grens 1 per kanaal geeft hiervoor geen convergent eindbewijs.
6. **Fysieke bronklasse kiezen en sluiten.** Leg een concrete constitutieve wet en geldige materiaalschaal vast. Neem actuator, reservoir, longitudinale steunen en interacties in één actie op. Toets tensor, behoud, causale snelheden en begrensde besturing. Een klasse die exact de benodigde NEC-schending uitsluit krijgt geen verdere optimalisatie richting diezelfde doeltensor.

## Uitvoering, bewaren en hervatten

De bevroren campagne heet `response-source-20261213`. Zij heeft **één succesvolle initiële uitvoering**; geen herstelrun is gebruikt. De harde limieten zijn 120 s voor de responsaudit, 60 s voor de bronsuite en 30 s voor de exacte controles. Er zijn **geen betaalde diensten** gebruikt.

De geregistreerde reproductieopdracht is:

```bash
python scripts/reproduce.py \
  --campaign response-source-20261213 \
  --output-dir run-output/response-source-20261213-reproduction
```

Deze opdracht hoort bij een expliciet toegelaten onafhankelijke reproductie. De huidige succesvolle pogingregistratie sluit een extra uitvoering af; een andere uitvoermap, branch of checkout mag dat budget niet resetten. Een nieuw inhoudelijk bewijsprotocol is een nieuwe geregistreerde opdracht, geen hernoemde herhaling. `SWG_STOP=1`, `STOP`, `STOP_RESEARCH` en `STOP_SWG` blijven gelden.

Broncode, volledige uitvoer, versiegegevens en review blijven samen in GitHub. Publicatie op een onderzoeksbranch of issue is geen merge. De gewone vereiste review en CI op de exacte bronversie bepalen de merge; ontbrekend CI-bewijs houdt uitsluitend die stap open. De huidige wetenschappelijke conclusie blijft onveranderd: **partiële integraalbewijzen en twee expliciete bronmodellen zijn geleverd; een volledig gecertificeerd Schwarzschild-resultaat, een compleet fysiek bronapparaat en FTL zijn niet aangetoond.**
