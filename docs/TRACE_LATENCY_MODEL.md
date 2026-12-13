# T1: een fysieke klok toevoegen aan een zichtbare trace

**Datum:** 13 december 2026. **Werkpakketten:** VP01, VP04, bijdrage aan VP05. **Status bij schrijven:** model en protocol vastgelegd; geen berekening uitgevoerd in deze lane. De centrale campagne voert het bevroren protocol uit en bewaart de uitkomst apart.

## Vraag en afbakening

Een keten kan alleen naburige toestanden verbinden en toch een kunstmatige vroege signaalstaart hebben. Dat gebeurt wanneer sprongen geen reistijd kosten en een abstracte procesklok zonder kalibratie als fysieke seconden wordt gelezen. De nieuwe vraag is of die staart blijft bestaan wanneer iedere ruimtelijke link zijn eigen minimale vluchttijd krijgt, terwijl de zichtbare bestemming gelijk blijft.

Dit is een bekende causale vergelijkingsproef. Het is geen nieuwe FTL-anomalie, materiaalmodel of voertuig. De bestaande discrete trace- en verborgen-paddingcampagnes worden niet opnieuw gedraaid.

### Betekenis van de literatuur

Het trace-werkdocument onderscheidt zijn formele programma van fysieke en empirische conclusies. Stelling 6.6 geeft verborgen uitbreidingen met dezelfde zichtbare trace en veranderde interne stappen. Daarmee is een trace alleen onvoldoende om fysieke duur vast te leggen; een klok- en actuatormap blijft een afzonderlijke verplichting. [TRACE, §1.2 en §6.5]

De gebruikte CTMC-definitie heeft exponentiële verblijftijden en een ingebedde sprongketen. [CTMC, pp. 5–7] Hieronder leiden we de specifieke verdelingen zelf af. We schrijven deze afleiding niet toe aan Hoffman en leiden er geen fysiek besturingsrecht uit af.

## Model, interventie en eenheden

Neem de rechte gerichte keten `0 → 1 → 2 → 3 → 4`. Alleen begin en einde zijn zichtbaar. Iedere link heeft lengte \(d=1\,\mathrm m\); \(D=4d\). Het referentiesignaal loopt in het ideale model door vacuüm, in een stationair laboratorium, met \(c=299\,792\,458\,\mathrm{m/s}\).

De ontvanger is absorberend. De wachttijden \(X_i\) zijn onafhankelijk en exponentieel verdeeld met vooraf ingestelde \(\lambda\), in \(\mathrm{s}^{-1}\). We vergelijken drie vaste instellingen, \(0{,}5\cdot10^9\), \(10^9\) en \(2\cdot10^9\). Dit zijn modelgetallen en geen gekalibreerde materiaaleigenschappen.

De enige berichtinterventie is lokaal: de zender kiest vasthouden of één drager vrijgeven op gebeurtenis \(t_0\). Alle node-instellingen zijn vóór die keuze voorbereid. Een veranderende globale matrix op het moment van berichtkeuze is niet toegestaan. Een extra controle verschuift uitsluitend de lokale vrijgave met 10 ns.

Een vrijgavecommando kan in een echte machine een eigen vertraging hebben. \(t_0\) betekent hier de werkelijk gemeten vrijgave, geen ideaal commando dat die vertraging verbergt. Voor een volledige missie telt voorbereiding en commandotijd afzonderlijk mee.

### 1. Sprongmodel zonder vluchttijd

Voor posities \(i<4\) geldt \(Q_{i,i+1}=\lambda\), \(Q_{i,i}=-\lambda\); toestand 4 is absorberend. Alle ruimtelijke verplaatsing gebeurt op het sprongmoment. De aankomsttijd na vrijgave is

\[
T_0=\sum_{i=1}^{n}X_i,\qquad
F_0(t)=1-e^{-\lambda t}\sum_{k=0}^{n-1}\frac{(\lambda t)^k}{k!}\quad(t>0).
\]

De dichtheid is \(\lambda^n t^{n-1}e^{-\lambda t}/(n-1)!\), strikt positief voor \(t>0\). Dus voor iedere positieve tijd, hoe klein ook, heeft het model een positieve aankomstkans. Naburigheid van de graaf levert geen relativistische snelheidslimiet. Een CTMC kan een bruikbare benadering op grovere tijdschalen zijn; die benadering rechtvaardigt de vroege staart niet als fysiek signaal.

### 2. Elke link met minimale fysieke duur

Stel nu per link \(Y_i=d/c+X_i\). Dan

\[
T_c=\frac{D}{c}+\sum_iX_i,\qquad
F_c(t)=\begin{cases}
0,&t\leq D/c,\\
F_0(t-D/c),&t>D/c.
\end{cases}
\]

Dit model is semi-Markov op de posities: een sprong heeft nu een verblijfswet met een vaste tijd plus een willekeurige wachttijd. Met aanvullende vluchttoestanden kan de lopende verplaatsing expliciet worden bijgehouden. De nul vóór het front is onderdeel van de wet per link; er wordt geen berekende ontvangeruitkomst achteraf weggeknipt.

Voor iedere realisatie geldt \(T_c\geq D/c\), omdat alle \(X_i\geq0\). Omdat de exponentiële wet geen puntmassa op nul heeft, is \(P(T_c\leq D/c)=0\). Voor ieder \(t>D/c\) is de CDF positief. Het infimum van de ondersteuning is dus precies \(D/c\), onafhankelijk van \(\lambda\).

Beide constructies doorlopen dezelfde eindige ingebedde keten. Bij positieve eindige rates zijn de vier wachttijden vrijwel zeker eindig: de eerst bereikte volgende zichtbare bestemming vanaf 0 is in beide gevallen 4 met kans één. Gelijkheid van die bestemming zegt niets over aankomsttijd. Dit is een specifiek eerste-doorgangsvoorbeeld; het claimt geen identiteit van willekeurige fysische traceprocessen.

### Gemiddelden en Laplace-controle

\[
E[T_0]=\frac n\lambda,\qquad E[T_c]=\frac Dc+\frac n\lambda.
\]

De Laplace-transformaties, met \(s\) in \(\mathrm{s}^{-1}\), zijn

\[
L_0(s)=\left(\frac\lambda{\lambda+s}\right)^n,\qquad
L_c(s)=e^{-sD/c}L_0(s).
\]

De numerieke controle vergelijkt het product van vier afzonderlijke linktransformaties met de totale verschuiving. De verhouding tussen lichtlooptijd en gemiddelde aankomsttijd wordt alleen als foutdetectievoorbeeld gerapporteerd. Een gemiddelde kan niet aantonen wanneer een nieuw gekozen bericht voor het eerst onderscheidbaar is.

## Wat wordt centraal uitgevoerd?

`TRACE_PROTOCOL.json` legt drie rates, tien tijdpunten, precisie, vergelijkingstolerantie en 14 controles vast. `run_trace_candidate.py` heeft alleen Python-standaardbibliotheken nodig. Er is geen willekeurige steekproef, parameterzoektocht of netwerkverbinding.

Tijden en \(D/c\) zijn exacte breuken. De hoofd-CDF gebruikt 80-cijferige `Decimal`-rekenkunde. Een tweede rekenpad gebruikt een positieve Poisson-staartserie in gewone floating point. Hun toegestane absolute verschil is vooraf vastgelegd op \(5\cdot10^{-14}\). Dat is een numerieke consistentiecontrole, geen algemene intervalcertificering. De exacte ondersteuning volgt uit het bovenstaande analytische argument.

| Controle | Betekenis |
|---|---|
| C01–C02 | Geldige kansen en overeenstemming van twee rekenpaden |
| C03 | De vroege staart van het sprongmodel is aanwezig |
| C04–C06 | Nul vóór en op het fysieke front, positieve respons erna |
| C07–C08 | Monotone CDF en dezelfde ingebedde bestemming |
| C09–C10 | Exacte gemiddelde tijdverschuiving; rate verandert het front niet |
| C11–C12 | Geen berichtafhankelijke output zonder input; alleen lokale tijdverschuiving |
| C13–C14 | Onafhankelijke Laplace-controle en ongeschiktheid van een gemiddelde als frontbewijs |

De nul bij sender-off geldt voor de ideale signaalcomponent. Een echte detector kan donkerpulsen, ruis en achtergrond ontvangen. Het causale criterium betreft de afhankelijkheid van een nieuw gekozen input, niet het totale aantal gebeurtenissen op de ontvanger.

**Done voor deze rekenproef:** protocol en code zijn vóór uitvoering vastgelegd; de centrale run bewaart alle 30 rate/tijdrecords en 14 controles; fouten blijven zichtbaar; resultaatbestanden worden niet overschreven. Ook bij 14/14 geslaagde controles blijven alle fysieke-evidencevelden leeg.

## Fysieke klokkaart: wat ontbreekt en hoe het discrimineert

De relevante map is niet alleen `abstracte stap → seconde`, maar:

\[
(\text{lokale actuator},\text{voorbereide toestand},\text{omgeving})
\longrightarrow P(\text{ontvangerdata}\mid u,t_0),
\]

met gemeten plaats, tijd, energie en onzekerheid. Het huidige voorbeeld levert een expliciete gewone nulhypothese, geen fysische invulling van die map.

Een echte vervolgintake moet vijf zaken invullen voordat een afwijking als anomalie kan worden onderzocht:

1. **Interventie:** noem het fysieke element, de vrijgavegebeurtenis en de plaats waar de berichtkeuze valt. De ontvanger mag die keuze niet vooraf kennen.
2. **Tijd en afstand:** leg de referentieklok, synchronisatieconventie, afstand, kabel- en detectorvertragingen vast. Meet drift vóór en na de proef. Een vroegheidsclaim moet de totale onzekerheidsgrens overschrijden.
3. **Input en controles:** houd de analysetoewijzing geblindeerd; gebruik hold/release, losgekoppelde proefpaden en een normale respons ná het verwachte front. Geef achtergrondgebeurtenissen een apart model.
4. **Voorspelling:** kies vooraf één ontvangerstatistiek, venster en detectiedrempel, met een uitgewerkt foutbudget en een vaste analysemethode. Geen keuze van vensters na het zien van uitkomsten.
5. **Volledige middelen:** registreer voorbereiding, alle vooraf geplaatste verbindingen, actuatorenergie, warmte en reset. Voeg een voertuig of lading pas toe na relevante onafhankelijke fysieke bevestiging.

Er is nog geen apparaat, klokkalibratie of foutbudget. Daarom is dit geen volledig ingediende fysieke ontdekkingstest. Zonder die gegevens worden geen statistische significantie of experimentele afwezigheid van FTL gerapporteerd.

## Besluit A/B en reikwijdte

**A:** bruikbare conventionele vergelijkingsproef; geen toegelaten nieuwe anomalie. **Voorlopige B:** afgebakende mathematische berekening toegestaan. **Volledige B/voertuig:** niet toegelaten; de fysieke map, bronnen, energie, regeling en lading ontbreken.

Binnen de aangenomen lokale minimale linktijden is geen vroeg bericht mogelijk. Dat is een voorwaardelijke conclusie. Het bewijst niet dat iedere denkbare nieuwe natuurkundige wet onmogelijk FTL kan toestaan; het laat zien welke specifieke modelkeuze de vroege staart in deze berekening veroorzaakt. Een alternatieve wet moet haar eigen bestuurbare, meetbare voorspelling leveren.

## Bronnen

- **TRACE:** [Trace Logic and Computation, werkdocument](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf), §1.2 en §6.5. Geïnspecteerd 13 december 2026; URL is niet als onveranderlijke versie geïdentificeerd.
- **CTMC:** [MIT 6.436J Fall 2018, Lecture 24](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/087af3cedbc9def5b156c5e1665ac79c_MIT6_436JF18_lec24.pdf), pp. 5–7, definitie, verblijftijd en ingebedde keten. Geïnspecteerd 13 december 2026.

De afleiding, kandidaatbeslissing en meetvereisten hierboven zijn onze eigen beperkte modelanalyse en engineeringbeoordeling.
