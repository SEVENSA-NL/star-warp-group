# 100 experimenten — Star Warp Group

Stand: 12 december 2026. **21 uitgevoerde modelproeven; 79 voorstellen; 0 laboratoriumproeven.**

Dit zijn afgebakende berekeningen, protocolvoorstellen en latere meetproeven. Een geslaagde assertion kan juist een tegenvoorbeeld aantonen. Modelproeven bevestigen geen fysieke FTL. Brondata staan in [experiments.json](../data/experiments.json).

Iedere proef heeft een vraag, methode, controle, acceptatie- en stopcriterium. De uitvoerstatus geldt alleen voor de omschreven fixture. Open theorieafhankelijkheden blijven open wanneer een standaard quantumcontrole al uitgevoerd is. Voorgestelde apparatuur of betaalde rekenkracht is geen aanschaf- of uitvoeringsopdracht.

## Overzicht

| Reeks | Onderzoekslijn | Modelproeven uitgevoerd |
| --- | --- | ---: |
| E001–E010 | Tracewiskunde en reproduceerbaarheid | 10/10 |
| E011–E020 | Operationele tijd en bestuurbaarheid | 2/10 |
| E021–E030 | Brug naar quantumtheorie | 5/10 |
| E031–E040 | Positieve geometrie en verstrooiingsamplitudes | 0/10 |
| E041–E050 | Alternatieven buiten een klassieke ruimtetijdbeschrijving | 0/10 |
| E051–E060 | Warpgeometrie en energievoorwaarden | 1/10 |
| E061–E070 | Fysieke bronnen en quantumenergielimieten | 0/10 |
| E071–E080 | Dynamica, stabiliteit en besturing | 0/10 |
| E081–E090 | Meetkunde, kalibratie en falsificatie | 0/10 |
| E091–E100 | Missie, twee klokken en voertuig | 3/10 |

## Onderzoekslijn 1 — Tracewiskunde en reproduceerbaarheid

### E001 — Kleurenvoorbeeld exact narekenen

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Volgt de afgedrukte tweestatenmatrix uit de gegeven driestatenmatrix?

**Methode:** Gebruik rationale getallen voor vergelijking 8 en de eerste-terugkeerformule; vergelijk met vergelijking 9.

**Controle:** Bereken iedere verborgen geometrische reeks apart.

**Acceptatie:** Beide rekenroutes stemmen exact overeen; rapporteer iedere afwijking van de afdruk.

**Stopcriterium:** Stop bij versie- of conventieonzekerheid; geen globale theorieclaim.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H01`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E002 — Nieuw werkdocument reproduceren

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Is het afzonderlijke kleurenvoorbeeld uit het werkdocument intern consistent?

**Methode:** Bereken Example 2.1 en de zichtbare matrix op rood/groen exact.

**Controle:** Som van alle uitgaande kansen blijft één.

**Acceptatie:** Verkrijg exact [[7/12,5/12],[1/4,3/4]].

**Stopcriterium:** Een andere matrix is een replicatiefout die eerst moet worden verklaard.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H02`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E003 — Geneste traces vergelijken

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Levert eerst drie en daarna twee zichtbare toestanden hetzelfde als direct twee?

**Methode:** Reduceer één bevroren vierstatenkernel langs beide routes.

**Controle:** Directe eerste-terugkeeroplossing uit het oorspronkelijke model.

**Acceptatie:** Exacte gelijkheid voor de vooraf gekozen fixture.

**Stopcriterium:** Bij afwijking geen compositieclaims; één causale reparatie.

**Afhankelijkheden:** E002

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H03`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E004 — Stationaire kansen en terugkeertijd

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Blijven stationaire kansen en gemiddelde wachttijden consistent?

**Methode:** Los stationaire lineaire vergelijkingen en hitting-timevergelijkingen afzonderlijk op.

**Controle:** Genormaliseerde beperking van de oorspronkelijke stationaire verdeling.

**Acceptatie:** Traceverdeling is exact de beperking; gemiddelde terugkeertijd is 1/pi(A).

**Stopcriterium:** Niet-ergodische modellen krijgen geen ongekwalificeerde Kac-toepassing.

**Afhankelijkheden:** E002

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H04`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E005 — Bekend entropietegenvoorbeeld

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Reproduceert het werkdocument zijn correctie van entropiemonotoniciteit?

**Methode:** Bereken Example 6.7 met stationaire verdelingen en afzonderlijke tijdseenheden.

**Controle:** Rapporteer tevens bits per oorspronkelijke stap.

**Acceptatie:** Oorspronkelijk 2/5 en trace 2/3 bits per eigen stap, fout <1e-12.

**Stopcriterium:** Een verschil tussen tijdseenheden mag niet als informatiecreatie gelden.

**Afhankelijkheden:** E004

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H05`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E006 — Aperiodieke entropiecontrole

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Blijft het klokonderscheid bestaan zonder periodieke keten?

**Methode:** Gebruik verborgen zelflus 0,9 en twee terugkeerkansen 0,05; bereken entropie en wachttijd.

**Controle:** Stationaire verdeling (1/22,1/22,10/11) exact.

**Acceptatie:** 1 bit per trace-stap, 11 oorspronkelijke stappen per terugkeer; beide rates gerapporteerd.

**Stopcriterium:** Geen nieuwtheoreemclaim: dit is een extra voorbeeld van een bekende correctie.

**Afhankelijkheden:** E005

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H06`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E007 — Verborgen vertraging toevoegen

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kunnen gelijke traces verschillende onderliggende looptijden hebben?

**Methode:** Voeg deterministische verborgen ketens toe met totale staplengtes 1,2,4,8.

**Controle:** Ongewijzigde tweestatenuitgangskansen.

**Acceptatie:** Exact gelijke traces en exact verschillende gemiddelde looptijden.

**Stopcriterium:** Concludeer uitsluitend niet-identificeerbare klok; geen fysische onmogelijkheid.

**Afhankelijkheden:** E004

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H07`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E008 — Niet-terugkerende toestanden bewaken

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Wordt verloren kansmassa ten onrechte wegge-normaliseerd?

**Methode:** Bied een verborgen absorberende val aan de beperkte solver aan.

**Controle:** Volledig terugkerende controlekernel.

**Acceptatie:** Weiger het onondersteunde geval expliciet.

**Stopcriterium:** Geen stochasticiteitsclaim na conditioneren op alleen succesvolle terugkeer.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H09`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E009 — Commute-timeformule toetsen

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Klopt de afgedrukte vergelijking 54 voor een eenvoudige tweestatenketen?

**Methode:** Vergelijk x=1/5,y=7/10 met geometrische wachttijden en onafhankelijke lineaire hitting times.

**Controle:** Rechtstreeks 1/x+1/y.

**Acceptatie:** Beide directe routes geven 45/7; ieder verschil met de afdruk blijft zichtbaar.

**Stopcriterium:** Bij afwijkende definitie van reistijd eerst auteursinterpretatie vastleggen.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H11`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E010 — Toestanden versus causale gebeurtenissen

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Is bereikbaarheid op een cyclische keten al een causale partiële orde?

**Methode:** Vergelijk transitieve bereikbaarheid op drie cyclische toestanden met tien tijdgelabelde gebeurtenissen.

**Controle:** Controleer antisymmetrie op het ontrolde gebeurtenisdiagram.

**Acceptatie:** Laat zien waar antisymmetrie faalt en welke extra tijdstructuur nodig is.

**Stopcriterium:** Een terugkeer naar dezelfde toestand is geen tijdreis.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H12`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)


## Onderzoekslijn 2 — Operationele tijd en bestuurbaarheid

### E011 — Verborgen lokale route met echte stappenteller

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Verdwijnt schijnbare versnelling als alle lokale tussenstappen meetellen?

**Methode:** Volg een gerichte ring met acht knopen en zichtbare knopen 0 en 4.

**Controle:** Eén rand per oorspronkelijke stap.

**Acceptatie:** Iedere zichtbare sprong over vier randen vereist vier stappen.

**Stopcriterium:** Geen identificatie van grafiekranden met meters zonder kalibratiemodel.

**Afhankelijkheden:** E007

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H08`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E012 — Trace aanvullen met een klok

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kan een genererende matrix terugkeertijden behouden?

**Methode:** Bereken K(z)=z*A+z²*B*(I-z*C)^-1*D en K-prime(1) exact.

**Controle:** Onafhankelijke hitting times; ring bij z=1/2.

**Acceptatie:** K(1)=trace; rijsommen van K-prime(1) zijn gemiddelde stappen; ringwaarde 1/16.

**Stopcriterium:** Dit is kansrekening, nog geen fysieke tijdswet.

**Afhankelijkheden:** E004, E011

**Uitvoer:** [results/trace_results.json](../results/trace_results.json), record `H10`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E013 — Continue wachttijden

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Blijft de conclusie overeind bij exponentiële in plaats van discrete wachttijden?

**Methode:** Bouw een kleine continuous-time Markovketen met twee verschillende verborgen overgangsrates.

**Controle:** Gelijke embedded trace maar analytisch bekende wachttijdverdelingen.

**Acceptatie:** Laplace-getransformeerde terugkeerwetten en simulatie stemmen binnen vooraf vastgelegde Monte-Carlo-intervallen overeen.

**Stopcriterium:** Geen tijdwinst rapporteren als alleen de observatiecadans verandert.

**Afhankelijkheden:** E012

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E014 — Verborgen modellen uit interventies onderscheiden

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kunnen twee observationally gelijke modellen door toegestane ingrepen worden onderscheiden?

**Methode:** Construeer gelijke traces; verander een expliciete lokale invoerparameter; voorspel output en duur op ongeziene invoeren.

**Controle:** Nulinterventie en geblindeerde modelidentiteit.

**Acceptatie:** Vooraf vastgelegde voorspellingen onderscheiden modellen met dezelfde ongestuurde trace.

**Stopcriterium:** Geen verborgen ingreep als uitvoerbaar presenteren zonder fysieke actuator.

**Afhankelijkheden:** E007, E012

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E015 — Meetkaart naar seconden en meters

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Is een hypothese volledig genoeg om een klok of detector te voorspellen?

**Methode:** Specificeer één expliciete map van agenttoestanden naar klokrecords, detectorcounts en interventies.

**Controle:** Standaard Markov-detectormodel op dezelfde dataset.

**Acceptatie:** Alle grootheden hebben eenheden; voorspelling voor ongeziene metingen zonder nieuwe vrije parameters.

**Stopcriterium:** Zonder map blijft de richting formeel; geen hardwareontwerp op baseren.

**Afhankelijkheden:** E012, E014

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E016 — Lokale sturing versus globale herschrijving

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Komt vermeende niet-lokaliteit uit een verborgen globale programmeeractie?

**Methode:** Beperk de invoer tot één subblok; vergelijk globale-kernelupdates met lokale updates.

**Controle:** Log per tijdstap alle gewijzigde matrixelementen.

**Acceptatie:** Effecten buiten het gekozen bereik blijven afwezig totdat toegestane invloed arriveert.

**Stopcriterium:** Een globale rewrite wordt als simulatieaanname gemarkeerd.

**Afhankelijkheden:** E014, E015

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E017 — Conditioneren op succesvolle uitkomsten

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kan selectie achteraf een FTL-achtig signaal fabriceren?

**Methode:** Vergelijk volledige records met traces geselecteerd op toekomstige detectorhits.

**Controle:** Bevroren onafhankelijke zendbits en alle mislukte trials.

**Acceptatie:** Rapporteer verschil tussen conditionele en onvoorwaardelijke voorspellende informatie.

**Stopcriterium:** Een alleen achteraf geselecteerd effect telt niet als communicatie.

**Afhankelijkheden:** E015

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E018 — Geheugen na beperkte observatie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Wanneer is een zichtbare beschrijving niet meer Markov?

**Methode:** Vergelijk eerste-terugkeerobservatie met vaste-tijdsampling en aggregatie van meerdere verborgen toestanden.

**Controle:** Een aantoonbaar lumpable kernel.

**Acceptatie:** Conditionele kansen worden met één en twee eerdere observaties vergeleken op een vast holdout.

**Stopcriterium:** Bij aantoonbaar geheugen een passend hidden-state-, hogere-orde- of semi-Markovmodel kiezen; niet ieder geheugenproces is semi-Markov.

**Afhankelijkheden:** E013

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E019 — Parametergevoeligheid van de verborgen duur

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Worden voorspelde tijden instabiel nabij bijna-absorberende toestanden?

**Methode:** Varieer terugkeerkans op een vooraf vastgelegd logaritmisch rooster; vergelijk exact en double-precision.

**Controle:** Rationale inversie op kleine kernels.

**Acceptatie:** Relatieve fout, conditiegetal en divergentie worden gezamenlijk gerapporteerd.

**Stopcriterium:** Stop bij numerieke onbetrouwbaarheid; geen extreme snelheden uit bijna-singuliere inverses.

**Afhankelijkheden:** E012, E013

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E020 — Nieuwe voorspelling tegenover bekende kansrekening

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Voegt de tracehypothese testbare informatie toe aan een gewoon verborgen-toestandsmodel?

**Methode:** Leg beide modellen en complexiteitskosten vast; voorspel een bevroren onafhankelijke dataset.

**Controle:** Hidden Markov- of semi-Markovbaseline met gelijk aantal parameters.

**Acceptatie:** Vooraf gekozen likelihood- of predictiefoutcriterium en alle negatieve uitkomsten.

**Stopcriterium:** Bij gelijke voorspellingen claimen we representatie-equivalentie, geen nieuwe natuurwet.

**Afhankelijkheden:** E015, E018

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf); [bron 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)


## Onderzoekslijn 3 — Brug naar quantumtheorie

### E021 — Born-kansen expliciet reconstrueren

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Volgen quantummeetkansen uit het model of worden ze ingevoerd?

**Methode:** Schrijf de keten van axioma naar tweedimensionale meetkans uit en markeer iedere externe quantumaanname.

**Controle:** Klassieke kansvector en gewone qubit.

**Acceptatie:** Eén kwantitatieve voorspelling zonder verborgen gebruik van de te verklaren regel.

**Stopcriterium:** Een ingevoerde Born-regel heet een modelaanname, geen afleiding.

**Afhankelijkheden:** E015

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E022 — Dubbele-spleetfase als modeltest

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Levert het model interferentie in plaats van alleen klassieke menging?

**Methode:** Voorspel faseafhankelijke tweepadkansen met één vaste parameterisatie.

**Controle:** Volledig gedephaseerde controledataset.

**Acceptatie:** Correcte faseverschuiving en zichtbaarheid op ongeziene fases binnen vastgelegde foutmarge.

**Stopcriterium:** Geen bewijs voor bewustzijn of FTL uit gewone interferentie.

**Afhankelijkheden:** E021

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E023 — CHSH-grenzen vergelijken

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Welke lokaliteits- en onafhankelijkheidsaannames gebruikt het model?

**Methode:** Enumeratie van lokale deterministische strategieën en vergelijking met een expliciet quantumkanaal.

**Controle:** Lokale CHSH-grens 2 en quantumreferentie 2*sqrt(2).

**Acceptatie:** Afwijkingen zijn herleid tot expliciete modelaannames; geen verborgen setting leakage.

**Stopcriterium:** Een geprogrammeerde PR-box is geen fysieke detector.

**Afhankelijkheden:** E021

**Beperking:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Uitvoer:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E023`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E024 — Geen-signaaltest voor lokale operaties

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kan een lokale quantumoperatie de onvoorwaardelijke statistiek elders wijzigen?

**Methode:** Pas lokale unitary-, meet- en verlieskanalen toe op een verstrengelde tweequbittoestand.

**Controle:** Partiële trace vóór de operatie; alle uitkomsten behouden.

**Acceptatie:** Andere lokale instellingen veranderen de remote marginale verdeling maximaal 1e-12.

**Stopcriterium:** Bij afwijking eerst CPTP, normalisatie en conditionering controleren.

**Afhankelijkheden:** E021

**Beperking:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Uitvoer:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E024`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E025 — Quantum-instrumenten op geldigheid toetsen

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Zijn de gebruikte meetkaarten volledig positief en spoorbehoudend in totaal?

**Methode:** Bereken Choi-eigenwaarden en som van Kraus-adjoints voor een kleine voorgestelde interface.

**Controle:** Geldige depolarisatie en een opzettelijk ongeldige transpose-map.

**Acceptatie:** Geldige en ongeldige kaarten worden correct gescheiden met vastgelegde toleranties.

**Stopcriterium:** Geen voorspellingen op basis van een onfysieke kaart.

**Afhankelijkheden:** E021

**Beperking:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Uitvoer:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E025`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E026 — Energie van zelfmeting

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Wanneer behoudt een quantum-instrument de gemiddelde energie?

**Methode:** Toets dual-channel(H)=H met een gegeven Hamiltoniaan en ook een niet-commuterende tegenproef.

**Controle:** Energiebehoudend dephasingkanaal in de energiebasis.

**Acceptatie:** Toets Phi*(H)=H voor dephasing; toon dat damping bij gamma=0,37 Phi*(H)=0,63H en subsysteemenergie 0,63E0 geeft. Totale energie inclusief omgeving is niet geëvalueerd en blijft OPEN.

**Stopcriterium:** Unitair betekent zonder verdere voorwaarden niet automatisch energiebehoud.

**Afhankelijkheden:** E025

**Beperking:** Uitgevoerde standaard quantumcontrole van de subsysteemenergie. De totale energiebalans inclusief omgeving en een afleiding uit Hoffmans theorie zijn niet aangetoond.

**Uitvoer:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E026`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E027 — Unitair totaalmodel versus open subsysteem

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Kan de interface als unitair systeem plus omgeving worden gerealiseerd?

**Methode:** Construeer een kleine Stinespring-dilatatie en traceer de omgeving uit.

**Controle:** Rechtstreekse Kraus-evolutie.

**Acceptatie:** Beide toestanden stemmen overeen binnen 1e-12, met het omgevingsresource expliciet.

**Stopcriterium:** Een verborgen omgeving mag niet kosteloos worden verondersteld.

**Afhankelijkheden:** E025, E026

**Beperking:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Uitvoer:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E027`.

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E028 — Compositie van quantuminterfaces

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Blijven geldigheid en geen-signaalgedrag bestaan na compositie?

**Methode:** Combineer drie geldige instrumenten met geheugenregisters en vergelijk volgordevarianten.

**Controle:** Identity-kanaal en afzonderlijk gevalideerde bouwblokken.

**Acceptatie:** CPTP-contracten en onvoorwaardelijke marginalen blijven correct.

**Stopcriterium:** Bij fout wordt alleen de betreffende compositieregel verworpen.

**Afhankelijkheden:** E024, E025, E027

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E029 — Thermodynamische boekhouding van de controller

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Verbruikt de vermeende winst geheugenreset, werk of een niet-evenwichtsreservoir?

**Methode:** Voeg controller, geheugen en warmtebad toe aan een kleine trace-interventie.

**Controle:** Gesloten cyclus en uitgezette actuator.

**Acceptatie:** Volledige cyclusbalans met dezelfde begin- en eindtoestand van hulpbronnen.

**Stopcriterium:** Achterblijvende controllerenergie geldt als verbruik, niet als gratis voortstuwing.

**Afhankelijkheden:** E016, E026

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E030 — Quantum-interfacevoorspelling op holdout

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Onderscheidt het interfacevoorstel zich van standaard open-quantumsysteemdynamica?

**Methode:** Kies vooraf één afwijkende voorspelling en evalueer op gesimuleerde nulls plus onafhankelijke meetdata indien beschikbaar.

**Controle:** Standaard quantum-instrumentmodel met dezelfde complexiteit.

**Acceptatie:** Vooraf geregistreerde effectgrootte en onzekerheid; geen achteraf gekozen subgroep.

**Stopcriterium:** Zonder onderscheidende voorspelling blijft het een interpretatief kader.

**Afhankelijkheden:** E024, E026, E028

**Primaire bronnen:** [bron 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)


## Onderzoekslijn 4 — Positieve geometrie en verstrooiingsamplitudes

### E031 — Markovcellen naar gedecoreerde permutaties

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Is de voorgestelde combinatorische koppeling reproduceerbaar en volledig?

**Methode:** Enumereer kleine Markovpolytoopvertices en publiceer de exacte afbeeldingsregel.

**Controle:** Handmatig gecontroleerde 2- en 3-toestandsgevallen.

**Acceptatie:** Iedere input heeft een reproduceerbare output; ontbrekende en veel-op-één gevallen expliciet.

**Stopcriterium:** Een diagramovereenkomst is nog geen amplitudevoorspelling.

**Afhankelijkheden:** E003

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E032 — Positieve geometrie en grenzen

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Respecteert de afbeelding de juiste grenzen van de positieve Grassmanniaan?

**Methode:** Bereken minors en grensovergangen voor lage dimensie.

**Controle:** Bekende positieve matrices en bewust negatieve minor.

**Acceptatie:** Positiviteit, rank en grenscodimensie zijn consistent.

**Stopcriterium:** Een negatieve of ontbrekende minor wordt niet weggefit.

**Afhankelijkheden:** E031

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E033 — Vierpuntsamplitude berekenen

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Levert de agent-afbeelding een volledige amplitude inclusief gewichten?

**Methode:** Voer één gekozen vierpuntsproces uit, inclusief kinematica en canonical form.

**Controle:** Bestaande onafhankelijke amplitude in dezelfde theoretische sector.

**Acceptatie:** Exacte symbolische gelijkheid of vooraf vastgelegde numerieke tolerantie.

**Stopcriterium:** Ontbrekende normalisatie, spin of momentum blokkeert een fysische claim.

**Afhankelijkheden:** E031, E032

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E034 — Vijfpuntsvoorspelling zonder opnieuw fitten

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Generaliseert de vierpuntsconstructie?

**Methode:** Bevries de parameters uit E033 en bereken een vijfpuntsgeval.

**Controle:** Onafhankelijke standaardberekening.

**Acceptatie:** Overeenstemming op ongeziene kinematische punten zonder extra fitparameters.

**Stopcriterium:** Bij extra vrijheid eerst modelcomplexiteit rapporteren.

**Afhankelijkheden:** E033

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E035 — Factorisatie en unitariteit

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Heeft de kandidaatamplitude de juiste residuen op fysieke polen?

**Methode:** Neem lage-dimensie factorisatielimieten en vergelijk met producten van lagere amplitudes.

**Controle:** Bekende pool en gecontroleerde vervormde foutamplitude.

**Acceptatie:** Alle vooraf gekozen residuen kloppen; onfysieke polen ontbreken.

**Stopcriterium:** Een mooie geometrie met verkeerde polen wordt afgewezen.

**Afhankelijkheden:** E033, E034

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E036 — Lorentzsymmetrie van de projectie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Zijn voorspellingen onafhankelijk van een gekozen inertiaalframe?

**Methode:** Transformeer dezelfde kinematische configuraties en vergelijk invarianten.

**Controle:** Bekende Lorentz-invariante amplitude.

**Acceptatie:** Verschillen onder vooraf gespecificeerde precisie voor een vast boostrooster.

**Stopcriterium:** Een voorkeursframe is een extra toetsbare aanname, niet stilzwijgend toegestaan.

**Afhankelijkheden:** E033

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E037 — Lokaliteit van observeerbare commutatoren

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Herstelt de nieuwe beschrijving gewone microcausaliteit waar die getest is?

**Methode:** Construeer observeerbaren uit de projectie en bereken spacelike commutatoren in een beperkte sector.

**Controle:** Lokale vrije-veldreferentie.

**Acceptatie:** Correcte nulstructuur en expliciete domeinbeperking.

**Stopcriterium:** Geen algemene causaliteitsclaim uit alleen gelijke verstrooiingskansen.

**Afhankelijkheden:** E035, E036

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E038 — Afstand reconstrueren uit relaties

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Levert het model een robuuste meetbare afstand in plaats van willekeurige layout?

**Methode:** Reconstrueer lage-dimensie afstandsmatrices uit vooraf gedefinieerde correlaties of commute times.

**Controle:** Bekend rooster, permutaties van labels en ruisnulls.

**Acceptatie:** Geometrische fouten op holdout en invariantie onder herlabeling gekwantificeerd.

**Stopcriterium:** Een grafiekafstand wordt pas meter na E015-kalibratie.

**Afhankelijkheden:** E009, E015, E031

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E039 — Verborgen verbinding bestuurbaar maken

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Kan één lokale toegestane interventie een nieuwe effectieve verbinding creëren?

**Methode:** Definieer een energiekost en bereikbare controller; vergelijk bestaande en gewijzigde grafiek.

**Controle:** Globale rewrite uitgesloten; alle ouderklokstappen worden geteld.

**Acceptatie:** Nieuwe verbinding heeft expliciete ontstaansdynamica, resourcekosten en voorspelbare output.

**Stopcriterium:** Zonder actuator of lokaal ontstaan blijft dit een grafiekbewerking.

**Afhankelijkheden:** E016, E029, E037, E038

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)

### E040 — Identificeerbaarheid en nieuwe natuurkunde

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Zijn verschillende ontologieën experimenteel onderscheidbaar?

**Methode:** Zoek parameterdegeneraties en pas likelihoodprofielen toe op bevroren scatteringdata.

**Controle:** Standaardtheorie en gepermuteerde dataset.

**Acceptatie:** Eén vooraf gedefinieerd onderscheidend effect overleeft complexiteit en onzekerheid.

**Stopcriterium:** Volledig gelijke waarneembare voorspellingen leveren geen nieuwe voortstuwingsroute.

**Afhankelijkheden:** E034, E036, E037

**Primaire bronnen:** [bron 1](https://www.mdpi.com/1099-4300/25/1/129); [bron 2](https://arxiv.org/abs/1312.2007)


## Onderzoekslijn 5 — Alternatieven buiten een klassieke ruimtetijdbeschrijving

### E041 — Tensor-netwerkgeometrie onder lokale sturing

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Verandert een bestuurbare grensinteractie de gereconstrueerde bulkafstand?

**Methode:** Gebruik een klein tensor-netwerk met expliciete Hamiltoniaan en klok; varieer alleen lokale koppelingen.

**Controle:** Ongewijzigd netwerk en gewone lokale excitatiepropagatie.

**Acceptatie:** Afstandseffect en werk/kanaalkosten worden apart gemeten.

**Stopcriterium:** Gereconstrueerde bulkafstand is geen bewezen ruimtevaartafstand.

**Afhankelijkheden:** E015, E024, E029

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/1005.3035)

### E042 — Causale verzamelingen en voortplanting

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Blijft een emergent rooster lokaal bij verfijning?

**Methode:** Simuleer een kleine causale verzameling; bepaal retarded propagator en dimensieschatting.

**Controle:** Bekend Minkowski-sprinkling en expliciet acausale rand.

**Acceptatie:** Lichtkegelstructuur en schaalgedrag binnen vooraf vastgelegde grenzen.

**Stopcriterium:** Discretisatiefouten worden geen FTL-signalen.

**Afhankelijkheden:** E010, E015

**Primaire bronnen:** [bron 1](https://doi.org/10.1103/PhysRevLett.59.521)

### E043 — Emergente geometrie en dispersie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Voorspelt een gekozen discrete dynamica waarneembare energieafhankelijke snelheid?

**Methode:** Leg één dynamisch model vast; bereken dispersierelatie en vergelijk continuümlimiet.

**Controle:** Roosterartefacten op drie resoluties.

**Acceptatie:** Afwijking heeft eenheden, limiet en vergelijking met bestaande observatiegrenzen.

**Stopcriterium:** Geen universele conclusie uit één discretisatie.

**Afhankelijkheden:** E015, E042

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/hep-th/0105267)

### E044 — Analoge horizon versus lichtfront

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Is een analoge superluminale groepssnelheid echte informatieoverdracht?

**Methode:** Simuleer een causaal gefilterde puls met eindige stijgtijd en vooraf gerandomiseerde nieuwe informatie; geen gelijktijdige aanname van strikte bandbegrenzing en een scherpe nieuwe front.

**Controle:** Piekverschuiving zonder nieuwe informatie; causale responskernel.

**Acceptatie:** Frontaankomst, piek en detectorlatentie apart geregistreerd.

**Stopcriterium:** Een vervroegde pulsmaximumpositie telt niet als FTL.

**Afhankelijkheden:** E017, E024

**Primaire bronnen:** [bron 1](https://www.nature.com/articles/nature02016)

### E045 — GJW-kanaal inclusief grensinteractie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Komt traversabiliteit uit een expliciete koppeling die zelf een resource is?

**Methode:** Reproduceer een minimaal double-trace-model met aan/uitvergelijking en complete communicatieboekhouding.

**Controle:** Ontkoppelde grenzen en expliciete tijdslatentie van de koppeling.

**Acceptatie:** Rapporteer overdracht en totale benodigde causale infrastructuur.

**Stopcriterium:** Geen claim dat verstrengeling alleen een FTL-poort opent.

**Afhankelijkheden:** E024, E029

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/1608.05687)

### E046 — Wormgat en terugwerking van het signaal

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Hoeveel informatie kan een ideaal traversabel model dragen voor de eigen bron het sluit?

**Methode:** Varieer signaalenergie in een gespecificeerd semiklassiek model en bereken backreaction.

**Controle:** Testdeeltjeslimiet.

**Acceptatie:** Capaciteit en stabiliteitsgrens met onzekerheid en geldigheidsdomein.

**Stopcriterium:** Stop buiten semiklassieke geldigheid; geen macroscopische extrapolatie.

**Afhankelijkheden:** E045

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/1608.05687)

### E047 — Tijdsverschil tussen wormgatmonden

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Kan een route klokgelijkheid behouden zonder gesloten causale lus?

**Methode:** Integreer de eigentijden van twee mondtrajecten en zoek retourlussen.

**Controle:** Gesynchroniseerde statische monden.

**Acceptatie:** Kleine klokafwijking en afwezigheid van de vooraf gedefinieerde causale lus in het model.

**Stopcriterium:** Een vereiste vooraf geplaatste mond blijft een missiebeperking.

**Afhankelijkheden:** E045

**Primaire bronnen:** [bron 1](https://doi.org/10.1103/PhysRevLett.61.1446)

### E048 — Van AdS-model naar ons heelal

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Welke aannames breken wanneer de bekende grensconstructie wordt veranderd?

**Methode:** Inventariseer randvoorwaarden, externe koppeling en materie; probeer één concrete asymptotisch vlakke variant.

**Controle:** Gereproduceerd oorspronkelijke AdS-geval.

**Acceptatie:** Expliciete nieuwe oplossing of een gedocumenteerde blokkade.

**Stopcriterium:** Geen extrapolatie van een AdS-dualiteit naar een bouwbaar schip.

**Afhankelijkheden:** E045, E046

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/1608.05687)

### E049 — Extra dimensie als kortere route

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Levert een exact gedefinieerde bulkgeometrie een waarneembare causale shortcut?

**Methode:** Bereken bulk- en branegeodeten, bronvoorwaarden en klokvergelijking voor één model.

**Controle:** Dezelfde geometrie zonder extra-dimensionale vervorming.

**Acceptatie:** Aankomsttijd inclusief instap/uitstap en materiaaleisen; bestaande grenzen verwerkt.

**Stopcriterium:** Niet-detecteerbare of onbestuurbare bulk blijft een theoretisch scenario.

**Afhankelijkheden:** E015, E036

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/hep-ph/9910235)

### E050 — Gewijzigde zwaartekracht zonder verborgen instabiliteit

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Verschuift negatieve energie alleen naar een ongezond extra veld?

**Methode:** Kies één expliciete actie; bereken kinetische tekens, karakteristieken en lineaire perturbaties.

**Controle:** Gezonde GR-limiet en bekende ghost-variant.

**Acceptatie:** Geen ghost/gradient-instabiliteit binnen cutoff; constraints en waarnemingen respecteren.

**Stopcriterium:** Een effectieve negatieve bron zonder gezonde dynamica wordt afgewezen.

**Afhankelijkheden:** E036

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2105.03079)


## Onderzoekslijn 6 — Warpgeometrie en energievoorwaarden

### E051 — Alcubierre-metriek tegenover vlakke ruimte

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Reproduceert een onafhankelijke berekening de kromming en stress van de gekozen bubbel?

**Methode:** Bereken Einstein-tensor en vlakke limiet voor dezelfde genormaliseerde vormfunctie.

**Controle:** Nulsnelheid en ruimtelijk constante shift moeten vlakke ruimte opleveren.

**Acceptatie:** Analytische componenten, dimensies en numerieke limieten stemmen binnen vooraf vastgelegde fout overeen.

**Stopcriterium:** Stop bij teken-, eenheden- of vlakke-limietfout; geen energiescan tot herstel.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0009013); [bron 2](https://arxiv.org/html/2105.03079v2)

### E052 — Natário zonder volume-expansie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Blijft het voorgestelde transport bestaan als de expansiescalar nul is?

**Methode:** Reproduceer een divergentievrije shift en vergelijk kromming, nullijnen en stress met Alcubierre.

**Controle:** Vlakke shift en identieke buitengrens; vergelijk dezelfde fysieke trajectcondities.

**Acceptatie:** Expansie nul en overige geometrische diagnostiek afzonderlijk bevestigd; energietekort expliciet gerapporteerd.

**Stopcriterium:** Stop als alleen coördinatensnelheid of een onjuiste expansieformule het verschil verklaart.

**Afhankelijkheden:** E051

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0110086); [bron 2](https://arxiv.org/html/2105.03079v2)

### E053 — W1-integratie onafhankelijk narekenen

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Kan de bestaande W1-uitkomst worden gereproduceerd met onafhankelijk opgebouwde quadratuur?

**Methode:** Bevries eerst bronparameters, integrand en eenheden; vergelijk adaptieve quadratuur met een tweede methode.

**Controle:** Analytische eenvoudige limiet en toenemend integratiedomein.

**Acceptatie:** Zelfde integraal met convergentiegrens en controleerbare herkomst van alle parameters.

**Stopcriterium:** HOLD zolang bronparameters, protocol of eerder W1-resultaat niet exact zijn vastgesteld.

**Afhankelijkheden:** E051

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0009013); [bron 2](https://arxiv.org/html/2602.18023v6)

### E054 — Positieve energie voor één waarnemer toetsen

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Is positieve T00 voldoende om de zwakke energievoorwaarde te bewijzen?

**Methode:** Bereken T(u,u) voor diag(1,-2,0,0), een boost van 0,8c en een nullvector.

**Controle:** De rustwaarnemer meet positieve energie; dezelfde tensor wordt voor alle vergelijkingen gebruikt.

**Acceptatie:** Model toont rustenergie 1, boostenergie -0,7777778 en nullcontractie -1; geen claim over een gebouwd materiaal.

**Stopcriterium:** Stop iedere fysieke energieclaim die alleen op één gunstige waarnemer berust.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/energy_condition_counterexample`.

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2105.03079v2); [bron 2](https://arxiv.org/html/2602.18023v6)

### E055 — Snelheidsschaal van de energiebehoefte

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Hoe verandert negatieve energie wanneer alleen de snelheid van een vast profiel wijzigt?

**Methode:** Scan snelheid bij vaste vorm, wanddikte, eenheden en integratiegrens.

**Controle:** Nulsnelheid en twee onafhankelijk berekende snelheidsparen.

**Acceptatie:** Verwachte schaalwet wordt bevestigd of een reproduceerbare afwijking met oorzaak gerapporteerd.

**Stopcriterium:** Stop vergelijking bij ongemerkte profiel-, volume- of klokwijziging.

**Afhankelijkheden:** E051, E053

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.18023v6)

### E056 — Betwiste Fuchs-schil en TOV-vergelijking

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Voldoet de gepubliceerde schilconstructie aan alle opgegeven Einstein- en materievergelijkingen?

**Methode:** Implementeer Fuchs en de kritiek van Barzegar/Buchert/Vigneron onafhankelijk; vergelijk tensorresiduen.

**Controle:** Bekende sferische oplossing met dezelfde conventies en randvoorwaarden.

**Acceptatie:** Residualen en verfijning beslissen welk deel reproduceert; een preprintkritiek telt niet vooraf als weerlegging.

**Stopcriterium:** Stop positief-energie- of bouwbaarheidsclaim bij onverklaarde residualen of verschillende aannames.

**Afhankelijkheden:** E051, E054

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2405.02709v1); [bron 2](https://arxiv.org/html/2602.16495v1)

### E057 — Coördinatenwissel zonder schijnversnelling

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Verdwijnt een vermeende ruimtetijdshortcut na een coördinatenonafhankelijke vergelijking?

**Methode:** Transformeer dezelfde geometrie en bereken krommingsinvarianten plus eigentijd van dezelfde eindpuntgebeurtenissen.

**Controle:** Vlakke ruimte in afwijkende coördinaten.

**Acceptatie:** Alle invarianten blijven gelijk; alleen een echte meetbare aankomstverbetering kan de shortcutclaim dragen.

**Stopcriterium:** Stop als de claim alleen uit een coördinatensnelheid volgt.

**Afhankelijkheden:** E051

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9805003); [bron 2](https://arxiv.org/html/2602.16495v1)

### E058 — Causale mogelijkheid van bubbelvorming

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kunnen de vereiste begin- en randgegevens zonder toekomstige beïnvloeding worden vastgelegd?

**Methode:** Construeer het causale diagram en toets of de voorbereidingsregio het hele benodigde brongebied kan bereiken.

**Controle:** Vooraf aanwezige bubbel onderscheiden van een vanuit vlakke ruimte opgebouwde bubbel.

**Acceptatie:** Iedere noodzakelijke ingreep heeft een toegestane causale voorgeschiedenis.

**Stopcriterium:** Stop onboard-vormingsclaim als de oplossing reeds buiten bereik vooraf geplaatst moet zijn.

**Afhankelijkheden:** E057

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702049); [bron 2](https://arxiv.org/html/2602.16495v1)

### E059 — Bereikbaarheid van de voorste wand

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Blijft de bubbelwand bestuurbaar vanuit het passagiersgebied?

**Methode:** Integreer lichtsignalen vanuit het centrum bij overgang van subluminale naar superluminale beweging.

**Controle:** Subluminaal profiel met dezelfde wandvorm.

**Acceptatie:** Bereikbaarheidskaart met horizonlocatie en volledige definitie van externe infrastructuur.

**Stopcriterium:** Stop volledig autonome besturingsclaim bij een onbereikbare actuatorregio.

**Afhankelijkheden:** E051, E058

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702049); [bron 2](https://arxiv.org/abs/0904.0141)

### E060 — Extra stress bij versnellen

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Welke extra stress ontstaat wanneer een constante-snelheidsoplossing versnelt?

**Methode:** Bereken alle tijdafgeleiden voor een glad versnellingstraject en vergelijk met de constante-snelheidsbron.

**Controle:** Identieke oplossing bij nulversnelling.

**Acceptatie:** Volledige tensor en energiestroom blijven expliciet; extra termen worden niet weggecoördineerd.

**Stopcriterium:** Stop als constante-snelheidsresultaten zonder nieuwe bronanalyse worden hergebruikt.

**Afhankelijkheden:** E051, E056

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2405.02709v1); [bron 2](https://arxiv.org/html/2602.16495v1)


## Onderzoekslijn 7 — Fysieke bronnen en quantumenergielimieten

### E061 — Casimir-opstelling inclusief draagconstructie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** expert_lab.

**Vraag:** Wat is de volledige gravitatiebron van een Casimir-opstelling?

**Methode:** Modelleer platen, steunspanningen, elektromagnetisch veld en voorbereidingswerk samen.

**Controle:** Dezelfde lege mechanische opstelling en gewijzigde plaatafstand.

**Acceptatie:** Volledige stress-energiebalans en voorspelde meetgrootheid met onzekerheid; lokale negatieve bijdrage apart zichtbaar.

**Stopcriterium:** Stop extrapolatie naar warp als platen, steun of benodigde arbeid ontbreken.

**Afhankelijkheden:** E054, E065

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702026); [bron 2](https://arxiv.org/abs/1807.04726)

### E062 — Geknepen kwantumtoestand met pompcontrole

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P2. **Middel:** expert_lab.

**Vraag:** Kan een voorbereide toestand de voorspelde negatieve lokale energiebijdrage reproduceerbaar geven?

**Methode:** Ontwerp fasegevoelige meting met identieke pomp-uit- en klassieke-veldcontrole.

**Controle:** Pomp uit, willekeurige fase en hetzelfde gemiddeld klassieke vermogen.

**Acceptatie:** Veldstatistiek en totale pomparbeid reproduceerbaar; geen gravitatie- of FTL-claim uit alleen optische squeezing.

**Stopcriterium:** Stop bij postselectie of detectorartefact dat het effect verklaart.

**Afhankelijkheden:** E065

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702026); [bron 2](https://arxiv.org/abs/gr-qc/0209036)

### E063 — Maxwell-bron versus Natário-tensor

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kan het vereiste tensorpatroon uit uitsluitend klassieke elektromagnetische velden ontstaan?

**Methode:** Vergelijk trace, eigenwaarden en Maxwell-voorwaarden met de doelgeometrie; voeg plasma alleen expliciet toe.

**Controle:** Bekende elektromagnetische stress-tensor in vlakke ruimte.

**Acceptatie:** Alle componenten en materievergelijkingen kloppen; tracevrije Maxwell-eigenschap wordt correct toegepast.

**Stopcriterium:** Stop puur-elektromagnetische claim bij onverenigbare trace of ontbrekende materiedynamica.

**Afhankelijkheden:** E051, E054

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2006.07125); [bron 2](https://arxiv.org/html/2105.03079v2)

### E064 — Kwantumstressfluctuaties tegenover gemiddelde

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Is een metriek gebaseerd op alleen gemiddelde stress een geldige benadering?

**Methode:** Bereken variantie en correlatiefuncties in de kandidaatveldtoestand over de gebruikte bemonstering.

**Controle:** Vacuumreferentie en gelijke smeerfunctie.

**Acceptatie:** Bereik waarin fluctuaties beheersbaar zijn wordt gekwantificeerd; erbuiten status onbeslist.

**Stopcriterium:** Stop semiclassische zekerheid als fluctuatietermen van dezelfde orde zijn en onbehandeld blijven.

**Afhankelijkheden:** E065

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/0904.0141); [bron 2](https://arxiv.org/abs/gr-qc/0209036)

### E065 — Toepassingsgebied van kwantumenergielimieten

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Past de gebruikte kwantumongelijkheid werkelijk op veld, baan en bemonstering?

**Methode:** Leg dimensie, massa, koppeling, toestand, randvoorwaarden en lokale krommingsschaal vast per kandidaat.

**Controle:** Gepubliceerde vlakke-ruimtevoorbeelden waarvoor de grens bekend is.

**Acceptatie:** Elke gebruikte grens heeft passende aannames; afwijkend geval blijft expliciet onbewezen.

**Stopcriterium:** Stop afwijzing of vrijstelling op grond van een ongelijkheid buiten haar domein.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702026); [bron 2](https://arxiv.org/abs/gr-qc/0209036)

### E066 — Compensatie van negatieve energiepulsen

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Welke positieve energiecompensatie vraagt de gekozen negatieve puls?

**Methode:** Reproduceer quantum-interest-model met variërende pulsafstand en amplitude.

**Controle:** Positieve puls en energie-neutrale referentie met dezelfde sampling.

**Acceptatie:** Compensatie en voorbereidingskosten blijven in volledige pulsreeks opgenomen.

**Stopcriterium:** Stop vrije-energie- of geïsoleerde-pulsclaim als compensatie wordt weggelaten.

**Afhankelijkheden:** E065

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9901074)

### E067 — Materiebron onder Lorentztransformatie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Beschrijft de kandidaatbron in andere lokale ruststelsels dezelfde fysieke materie?

**Methode:** Transformeer volledige veld- en materietensor, stroom en toestandsvergelijking gezamenlijk.

**Controle:** Bekende perfecte vloeistof en elektromagnetisch veld.

**Acceptatie:** Conservering en waarnemersuitspraken blijven onder consistente transformatie geldig.

**Stopcriterium:** Stop bij mix van covariante, contravariante of orthonormale componenten.

**Afhankelijkheden:** E054, E063

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2105.03079v2); [bron 2](https://arxiv.org/html/2602.16495v1)

### E068 — Nullbemonstering versus tijdachtige bemonstering

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Wordt een grens op de verkeerde waarnemersbaan toegepast?

**Methode:** Bereken dezelfde stress met lichtachtige en tijdachtige smeerprocedures in het gespecificeerde scalarveld.

**Controle:** De expliciete gepubliceerde contrasterende voorbeelden.

**Acceptatie:** Verschil volgt uit de correcte baan en sampling; conclusie beperkt tot dat veldmodel.

**Stopcriterium:** Stop universele negativiteitsgrens als alleen één specifiek samplinggeval is bewezen.

**Afhankelijkheden:** E065

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0209036)

### E069 — Retardeerde bronrespons

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Reageert de voorspelde geometrie pas nadat de echte bron fysiek kan veranderen?

**Methode:** Modelleer bron, veld en detector met causale retardeerde randvoorwaarden.

**Controle:** Bron-uit en vertraagde bronmodulatie.

**Acceptatie:** Geen voorspelde meetbare reactie vóór het causale bronfront zonder expliciete nieuwe theorie.

**Stopcriterium:** Stop als geavanceerde randvoorwaarden of toekomstige brongegevens verborgen zijn.

**Afhankelijkheden:** E063, E067

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1); [bron 2](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895)

### E070 — Inverse zoektocht naar maakbare materie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Bestaat een expliciete materietoestand die alle vereiste stresscomponenten tegelijk levert?

**Methode:** Los bronvergelijkingen op met fysieke constitutieve beperkingen en gezamenlijke Einstein-residuen.

**Controle:** Bekende haalbare materieoplossing plus willekeurig onhaalbaar doeltensorpatroon.

**Acceptatie:** Een complete bronoplossing of reproduceerbaar onhaalbaarheidscertificaat; een vrij ingevulde tensor telt niet.

**Stopcriterium:** Stop optimalisatie zonder materiaalequaties of met onbegrensde bronparameters.

**Afhankelijkheden:** E063, E065, E067

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2006.07125); [bron 2](https://arxiv.org/html/2602.16495v1)


## Onderzoekslijn 8 — Dynamica, stabiliteit en besturing

### E071 — Constraintbehoud tijdens dynamica

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Blijven de Einstein-constraints behouden wanneer de kandidaat beweegt?

**Methode:** Evolueer constraint-consistente data en volg Hamilton- en momentumresiduen over roosterverfijning.

**Controle:** Bekende stabiele GR-testoplossing op dezelfde solver.

**Acceptatie:** Residualen vertonen verwacht convergentiegedrag en blijven binnen vooraf bepaalde fout.

**Stopcriterium:** Stop interpretatie van fysieke effecten zodra constraintfouten de signaalgrootte benaderen.

**Afhankelijkheden:** E051, E070

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1); [bron 2](https://arxiv.org/abs/2406.02466)

### E072 — Vorming uit concrete beginvelden

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Vormt een kandidaat daadwerkelijk uit opgegeven beginvelden en eindige bediening?

**Methode:** Los het gezamenlijke materiaalkrommingsprobleem voorwaarts op vanuit geregistreerde begintoestand.

**Controle:** Identieke begintoestand zonder bediening en met omgekeerde bediening.

**Acceptatie:** Doelgeometrie ontstaat als uitkomst, met convergente bron- en veldbalans.

**Stopcriterium:** Stop als de doelmetriek op elk toekomstig tijdstip wordt voorgeschreven in plaats van voorspeld.

**Afhankelijkheden:** E058, E069, E070, E071

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1); [bron 2](https://arxiv.org/abs/2406.02466)

### E073 — Respons van een fysieke actuator

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** expert_lab.

**Vraag:** Verandert een uitvoerbare ingreep de beoogde meetbare geometrische grootheid?

**Methode:** Bereken responsfunctie van broninstelling naar lokale klok, lensing of geodesische afwijking.

**Controle:** Schijningreep met dezelfde dissipatie en willekeurige ingreeptijden.

**Acceptatie:** Vooraf gespecificeerde respons is onderscheidbaar van elektromagnetische en thermische verstoring.

**Stopcriterium:** Stop indien alleen een abstracte parameter zonder uitvoerbare bediening verandert.

**Afhankelijkheden:** E069, E070, E072

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1)

### E074 — Sturen met impulsbalans

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Kan een complete kandidaat van richting veranderen zonder verborgen impulsbron?

**Methode:** Bereken banen, stress en uitgaande flux bij een eindige stuurbeweging.

**Controle:** Rechte baan met dezelfde energie en symmetrische emissie.

**Acceptatie:** Alle impulsverandering sluit met materie- en stralingsflux of expliciet aangetoond nieuw mechanisme.

**Stopcriterium:** Stop reactieloze-stuurclaim bij ontbrekende impulsboekhouding.

**Afhankelijkheden:** E060, E071

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2606.22531v4); [bron 2](https://arxiv.org/abs/2102.06824)

### E075 — Klassieke stabiliteit van bron en wand

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Groeit een kleine toegestane verstoring gedurende het hele traject?

**Methode:** Bereken modes en daarna niet-lineaire evolutie voor meerdere perturbaties en wandmodellen.

**Controle:** Onverstoorde referentie en bekende stabiele/instabiele testgevallen.

**Acceptatie:** Stabiliteitsgebied inclusief tijdschaal, norm en materiaalmodel is expliciet begrensd.

**Stopcriterium:** Stop claim van stabiliteit gebaseerd op slechts een onveranderende grafiek of één radiale mode.

**Afhankelijkheden:** E070, E071

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2606.22531v4); [bron 2](https://arxiv.org/abs/2406.02466)

### E076 — Terugwerking van de bemanning en bron

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Blijft de gevonden geometrie bestaan wanneer payload en eindige bronrespons meetellen?

**Methode:** Voeg payload-stress en materiaalreactie zelfconsistent toe en vergelijk met testdeeltjesbenadering.

**Controle:** Nulmassa-payload en gecontroleerde kleine-payloadlimiet.

**Acceptatie:** Bereik van geldige benadering en afwijkingen van ideale passagiersholte gerapporteerd.

**Stopcriterium:** Stop schaalvergroting als terugwerking niet kleiner is dan de toegestane ontwerpfout.

**Afhankelijkheden:** E070, E071, E075

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2405.02709v1); [bron 2](https://arxiv.org/html/2602.16495v1)

### E077 — Kwantuminstabiliteit bij de horizon

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Reproduceert de dynamische bubbel de voorspelde groei van kwantumstress?

**Methode:** Herhaal de gepubliceerde vereenvoudigde RSET-berekening met dezelfde toestand en vormingsgeschiedenis.

**Controle:** Subluminale geometrie en statische/geen-horizonreferentie.

**Acceptatie:** Bekende groei gereproduceerd; elke vermeende ontwijking benoemt gewijzigde aannames en nieuwe berekening.

**Stopcriterium:** Stop extrapolatie buiten semiclassisch geldig bereik.

**Afhankelijkheden:** E059, E064, E071

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/0904.0141)

### E078 — Gecontroleerd uitschakelen van de geometrie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Kan de kandidaat eindigen zonder singuliere bron- of stralingspiek?

**Methode:** Evolueer meerdere gladde eindprofielen met dezelfde begin- en eindtoestanden.

**Controle:** Plots uitschakelen als ongewenste referentie en niet-ingrijpen.

**Acceptatie:** Kromming, stress en energieflux blijven begrensd binnen vooraf vastgestelde voorwaarden.

**Stopcriterium:** Stop indien de berekening eindigt vóór energie of geaccumuleerde straling is afgevoerd.

**Afhankelijkheden:** E071, E075, E077

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2406.02466); [bron 2](https://arxiv.org/abs/0904.0141)

### E079 — Volledige stralingsenergiebegroting

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Klopt het energiebudget inclusief alle in- en uitgaande straling?

**Methode:** Integreer materie-, veld- en stralingsflux door de volledige rand gedurende één cyclus.

**Controle:** Bekende conservatieve referentie en twee onafhankelijk gekozen omhullende grenzen.

**Acceptatie:** Balans sluit binnen numerieke onzekerheid; slicingintegraal en ADM/Bondi-energie apart behandeld.

**Stopcriterium:** Stop rendementscijfers met ontbrekende randtermen of dubbel getelde energie.

**Afhankelijkheden:** E071, E074, E078

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1); [bron 2](https://arxiv.org/abs/2606.22531v4)

### E080 — Fotonaandrijving als causale vergelijkingsbasis

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Welk brandstof- en klokresultaat geeft de expliciete subluminale recoil-schil?

**Methode:** Reproduceer huidige v4-massaverhouding en een begrensde stuurmanoeuvre.

**Controle:** Nulversnelling en gelijke begin-/eindsnelheid.

**Acceptatie:** Brandstofwet en open stabiliteitsbeperking correct gerapporteerd; geen FTL-etiket.

**Stopcriterium:** Stop als oudere manuscriptclaims worden gemengd met de herziene v4.

**Afhankelijkheden:** E074, E079

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2606.22531v4)


## Onderzoekslijn 9 — Meetkunde, kalibratie en falsificatie

### E081 — Kalibratie van onafhankelijke klokken

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** expert_lab.

**Vraag:** Kan het meetprotocol echte looptijd onderscheiden van synchronisatie- en driftfouten?

**Methode:** Ontwerp gesloten heen-terugmeting met onafhankelijke klokken en ingespoten timingfouten.

**Controle:** Bekende vertragingen, kanaalomkering en blind aangebrachte klokdrift.

**Acceptatie:** Vooraf bepaalde foutgrens omvat alle herleidbare timing- en vertragingsbijdragen.

**Stopcriterium:** Stop FTL-interpretatie bij ontbrekende tijdreferentie of ongeschatte apparaatvertraging.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9805003); [bron 2](https://arxiv.org/abs/gr-qc/0009013)

### E082 — Onvoorspelbare bits en niet-signaleren

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** expert_lab.

**Vraag:** Kan de ontvanger een pas gekozen afstandsbit reconstrueren vóór een klassiek signaal?

**Methode:** Ontwerp geblindeerde bitproef zonder postselectie met vooraf vastgelegd decoder- en analyseprotocol.

**Controle:** Losgekoppelde bron, uitgestelde klassieke boodschap en gewisselde instellingen.

**Acceptatie:** Nullresultaat of onafhankelijk gerepliceerde anomalie met gesloten lekkanalen; anomalie is nog geen voertuigbewijs.

**Stopcriterium:** Stop bij selectie op achteraf ontvangen uitkomsten, gedeelde random seed of verborgen communicatie.

**Afhankelijkheden:** E069, E081

**Primaire bronnen:** [bron 1](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895)

### E083 — Interferometer met thermische schijnbron

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** expert_lab.

**Vraag:** Is een faseverschuiving te onderscheiden van warmte, trilling en elektromagnetische koppeling?

**Methode:** Ontwerp bronmodulatie en thermisch/elektrisch gelijke schijnbron met blinde volgorde.

**Controle:** Bronrotatie, vermogensmatching, vacuüm-/drukvariatie en armwisseling.

**Acceptatie:** Voorspelde gravitatie-signatuur overleeft vooraf gekozen nuisance-modellen en onafhankelijke meting.

**Stopcriterium:** Stop geometrische interpretatie als klassieke verstoringen de volledige respons verklaren.

**Afhankelijkheden:** E073, E081

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1)

### E084 — Meetbaarheid van de voorspelde zwaartekrachtsignatuur

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** expert_lab.

**Vraag:** Ligt het kandidaat-effect boven een realistische complete meetonzekerheid?

**Methode:** Vertaal de bronoplossing naar meetbare klok-, kracht- of faseverandering en stel foutbegroting op.

**Controle:** Bekende gravitationele kalibratiebron en nulbron.

**Acceptatie:** Vereiste sensitiviteit en onderscheid van alternatieven staan vast vóór hardwarekeuze.

**Stopcriterium:** Stop apparaatbouw als het verwachte effect ongespecificeerd of onder de volledige foutbegroting ligt.

**Afhankelijkheden:** E070, E073, E081

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1); [bron 2](https://arxiv.org/abs/gr-qc/0009013)

### E085 — Omgevingsinvloeden als blinde veto-test

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kunnen omgeving en meetketen een vermeend effect produceren?

**Methode:** Injecteer gecontroleerd temperatuur-, trilling-, druk- en timingvariatie in een gesimuleerde meetketen.

**Controle:** Geheime injectielabels en onafhankelijke analysegroep.

**Acceptatie:** Vooraf opgegeven artefacten worden gedetecteerd zonder echte kalibratiesignalen systematisch te verwijderen.

**Stopcriterium:** Stop interpretatie van data zonder geregistreerde omgevingskanalen.

**Afhankelijkheden:** E081, E084

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.16495v1)

### E086 — Correlatie tegenover bestuurbare overdracht

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Is een statistische correlatie werkelijk een kanaal voor een vrij gekozen bericht?

**Methode:** Vergelijk gezamenlijke correlaties met ontvangersmarges en geblindeerde berichtdecodering.

**Controle:** Gemeenschappelijke oorzaak zonder directe koppeling en echte klassieke koppeling.

**Acceptatie:** Rapporteer kanaalcapaciteit afzonderlijk van correlatiesterkte; entanglement alleen geeft geen berichtclaim.

**Stopcriterium:** Stop FTL-claim die afhankelijk is van achteraf samengevoegde datasets.

**Afhankelijkheden:** E082

**Primaire bronnen:** [bron 1](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895)

### E087 — Pulsfront tegenover verschoven piek

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Verschuift alleen de pulsmaximumpositie of arriveert ook nieuwe informatie eerder?

**Methode:** Simuleer een causaal dispersief kanaal met onverwachte frontmodulatie en piekdetectie.

**Controle:** Vacuumreferentie, bandbreedte-matching en identieke drempelregels.

**Acceptatie:** Front, piek en decoderprestatie afzonderlijk gerapporteerd; causaliteit van de responskern expliciet.

**Stopcriterium:** Stop FTL-interpretatie op grond van uitsluitend groeps- of pieksnelheid.

**Afhankelijkheden:** E081, E086

**Primaire bronnen:** [bron 1](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895); [bron 2](https://arxiv.org/abs/gr-qc/9805003)

### E088 — Tensoren onafhankelijk uit twee rekenroutes

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Zijn gevonden effecten onafhankelijk van implementatie en conventiefouten?

**Methode:** Vergelijk analytische/cartesiaanse en onafhankelijke automatische-afgeleidenberekening op vaste testpunten.

**Controle:** Minkowski, Schwarzschild en een bekende niet-nulstressoplossing.

**Acceptatie:** Tensortransformaties en residualen stemmen overeen met expliciete numerieke foutmarges.

**Stopcriterium:** Stop fysieke conclusie wanneer beide routes dezelfde ongetoetste helper of bronbug delen.

**Afhankelijkheden:** E051, E054

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.18023v6); [bron 2](https://arxiv.org/html/2602.16495v1)

### E089 — Gecertificeerde grenzen in plaats van roosterindruk

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Blijft de conclusie geldig tussen de gekozen roosterpunten en nabij nul?

**Methode:** Pas intervalrekenen en gedocumenteerde convergentieanalyse toe op een begrensd kandidaatdomein.

**Controle:** Analytisch bekende tekenwissel en bijna-nulvoorbeeld.

**Acceptatie:** Bewijsgrens of status onbeslist; een positief steekproefminimum geldt niet als universeel bewijs.

**Stopcriterium:** Stop als tolerantie of truncatie groter is dan de geclaimde veiligheidsmarge.

**Afhankelijkheden:** E088

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.18023v6)

### E090 — Heranalyse na gewijzigde paper-versie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Welke wetenschappelijke conclusies veranderen door een nieuwe manuscriptversie?

**Methode:** Bevries actuele en oudere formules/parameters; herbereken uitsluitend de gewijzigde claims.

**Controle:** Ongewijzigde referentieclaims en versievaste data.

**Acceptatie:** Claimniveau, cijfers en beperkingen worden gekoppeld aan exacte versie; verschil is reproduceerbaar.

**Stopcriterium:** Stop publicatie met verouderde abstractclaims zonder controle van de actuele versie.

**Afhankelijkheden:** E088

**Primaire bronnen:** [bron 1](https://arxiv.org/html/2602.18023v6); [bron 2](https://arxiv.org/abs/2606.22531v4); [bron 3](https://arxiv.org/html/2602.16495v1)


## Onderzoekslijn 10 — Missie, twee klokken en voertuig

### E091 — Gewone relativistische reis met twee klokken

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Hoe groot is het leeftijdsverschil voor een gewone snelle retourreis?

**Methode:** Bereken 4 lichtjaar enkele reis bij 0,1c, 0,5c en 0,99c; instantane omkeer expliciet geïdealiseerd.

**Controle:** Lage-snelheidslimiet en gammaformule.

**Acceptatie:** Bij 0,99c: aarde 8,080808 jaar, bemanning 1,139938 jaar; geen warpmodel of versnellingsfase inbegrepen.

**Stopcriterium:** Stop vergelijking met een warpmodel wanneer de SR-formule op een andere metriek wordt toegepast.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/special_relativity_baselines`.

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0009013)

### E092 — Klokken in een voorgeschreven warpbubbel

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Kan het ideale metriekmodel gelijke passagiers- en verre kloktijd hebben?

**Methode:** Substitueer f=1 en dx=v_s dt in Alcubierres lijnselement voor 0,5c, c, 2c en 10c.

**Controle:** Vlakke buitenklok en f-afhankelijke algemene formule.

**Acceptatie:** dτ/dt=1 aan het ideale centrum voor alle testwaarden; bron, vorming en eindtransit blijven open.

**Stopcriterium:** Stop claim van een werkende motor op grond van deze metriekidentiteit.

**Afhankelijkheden:** E091

**Uitvoer:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/prescribed_warp_clock_identity`.

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0009013)

### E093 — Conditionele FTL-terugkoppellus

**Status:** UITGEVOERD — uitsluitend model. **Prioriteit:** P0. **Middel:** laptop.

**Vraag:** Leidt tweerichtings-FTL onder Lorentzsymmetrische kanaalaannames tot antwoord vóór verzending?

**Methode:** Bereken twee zenderstelsels met u=2c, relatieve snelheid 0,9c en initiële afstand 1 lichtjaar.

**Controle:** Grenssnelheid beta=0,8 en toekomstgerichte retourleg in het eigen zenderstelsel.

**Acceptatie:** Retour op t=-0,413223 jaar; de expliciete kanaalaannames staan bij de conclusie.

**Stopcriterium:** Stop als dit wordt gepresenteerd als bewijs tegen iedere denkbare theorie met andere causale beperkingen.

**Afhankelijkheden:** Geen eerdere proef vereist.

**Uitvoer:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/conditional_anti_telephone`.

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702049)

### E094 — Getijdenbelasting van een eindig voertuig

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Welke verschilkrachten ondervinden verschillende delen van het voertuig?

**Methode:** Bereken geodesische afwijking in een meebewegend orthonormaal frame over de volledige voertuiglengte.

**Controle:** Puntdeeltjeslimiet en uniforme zwakke-krommingsreferentie.

**Acceptatie:** Piek, duur en richtingen van belasting vergeleken met expliciete materiaal- en passagiersgrenzen.

**Stopcriterium:** Stop schaalclaim die alleen de exacte centrale wereldlijn test.

**Afhankelijkheden:** E076, E092

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0009013)

### E095 — Stralingsblootstelling van schip en bestemming

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Welke straling bereikt bemanning, wand en bestemming tijdens de hele missie?

**Methode:** Voer transportberekening uit voor achtergrondstraling en bronemissie inclusief start en stop.

**Controle:** Zelfde missie zonder geometrische ingreep en met afgeschermde bron.

**Acceptatie:** Volledige blootstellingsbegroting met onzekerheden en geen weggelaten eindpuls.

**Stopcriterium:** Stop missieclaim bij onbegrensde blueshift of onvolledig afvoerpad.

**Afhankelijkheden:** E077, E078, E079

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/0904.0141); [bron 2](https://arxiv.org/abs/2406.02466)

### E096 — Massa en energie van het complete voertuig

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** laptop.

**Vraag:** Past het complete systeem binnen een expliciet massabudget en energiebudget?

**Methode:** Tel bron, wand, voeding, warmteafvoer, ondersteuning, payload en missiebrandstof op met consistente eenheden.

**Controle:** Causale fotonaandrijving als vergelijking en nul-payloadlimiet.

**Acceptatie:** Herleidbare begroting zonder positieve/negatieve canceling die bouwkosten verbergt.

**Stopcriterium:** Stop rendement- of schaalclaim wanneer een benodigd subsysteem ontbreekt.

**Afhankelijkheden:** E061, E079, E080, E094

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/2102.06824); [bron 2](https://arxiv.org/html/2602.16495v1); [bron 3](https://arxiv.org/abs/2606.22531v4)

### E097 — Navigatie en communicatie in de gekozen geometrie

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Kan het voertuig zijn positie bepalen en noodzakelijke berichten tijdig ontvangen?

**Methode:** Traceer navigatie- en commsignalen langs de volledige missie met eindige sensoren en verwerkingsvertraging.

**Controle:** Identieke externe bakens in de ongewijzigde achtergrond.

**Acceptatie:** Observability en latency voldoen aan expliciete besturingsbehoefte of externe infrastructuur is benoemd.

**Stopcriterium:** Stop autonome-missieclaim wanneer de noodzakelijke informatie buiten het causale bereik valt.

**Afhankelijkheden:** E059, E081, E093

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702049)

### E098 — Afbreken bij foutieve bron of besturing

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Bestaat een fysiek bereikbare uitweg bij de belangrijkste storingen?

**Methode:** Voer gesimuleerde sensor-, bron- en voedingsfouten in op ieder missieonderdeel.

**Controle:** Nominale missie en veilige subluminale referentie.

**Acceptatie:** Voor elke fout een begrensd eindtoestandstraject of expliciet onopgeloste blokkade.

**Stopcriterium:** Stop voertuigontwikkeling als de abort uitsluitend uit een onbereikbare wandingreep bestaat.

**Afhankelijkheden:** E073, E078, E095, E097

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702049); [bron 2](https://arxiv.org/abs/2406.02466)

### E099 — Van bronmonster naar voertuigformaat

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P1. **Middel:** workstation.

**Vraag:** Welke schaalwetten veranderen wanneer een kandidaatbron wordt vergroot?

**Methode:** Schaal geometrie, materiaaleigenschappen, correlatielengte, wanddikte en energie onafhankelijk en gezamenlijk.

**Controle:** Bekende kleine-bronlimiet en vaste dimensieloze geometrie.

**Acceptatie:** Volledige schaalwet en geldigheidsgrens; een klein analogie-experiment wordt niet rechtstreeks een voertuig.

**Stopcriterium:** Stop opschaling buiten materiaallimiet, QEI-domein of geteste stabiliteitsregime.

**Afhankelijkheden:** E055, E064, E065, E075, E096

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/9702026); [bron 2](https://arxiv.org/html/2602.16495v1)

### E100 — Volledig transportprotocol met besliscriteria

**Status:** VOORGESTELD — niet uitgevoerd. **Prioriteit:** P0. **Middel:** workstation.

**Vraag:** Voldoet één kandidaat tegelijk aan echte aankomstwinst, beperkte klokafwijking en fysische uitvoerbaarheid?

**Methode:** Integreer beste bron-, dynamica- en voertuigmodel voor één gedeeld vertrek- en terugkeerevent.

**Controle:** Referentielichtpad en gewone subluminale missie met dezelfde eindpunten.

**Acceptatie:** Alle vooraf geregistreerde gates slagen: bron, causale vorming, onafhankelijke reproductie, stabiliteit, clocks, budget en einde missie.

**Stopcriterium:** Geen doorbraak- of werkende-warpclaim zolang één gate onbekend, mislukt of alleen aangenomen is.

**Afhankelijkheden:** E056, E070, E072, E077, E089, E092, E093, E094, E095, E096, E097, E098, E099

**Primaire bronnen:** [bron 1](https://arxiv.org/abs/gr-qc/0009013); [bron 2](https://arxiv.org/abs/gr-qc/9805003); [bron 3](https://arxiv.org/html/2602.16495v1)

