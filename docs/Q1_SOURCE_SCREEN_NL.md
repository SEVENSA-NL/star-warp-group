# Q1 — squeezed elektromagnetische modus als broncontrole

**Werkpakket:** VP01. **Kandidaat:** Q1-SQUEEZED-EM-CONTROL. **Protocol:** VP01-Q1-2026-12-13.

**Besluit:** bruikbaar als controle op bekende quantumfysica en op correcte energieboekhouding. Geen nieuwe-anomalieadmission onder A en geen transportpromotie onder B. Een volledig causaal materiaal- en bronmodel is met deze kandidaat nog niet geleverd.

Dit document bevat de afleiding, het bevroren onderzoeksontwerp en de beperkingen. Bij overdracht aan de centrale campagne is de runner **niet uitgevoerd**. De centrale uitvoeringsregistratie en het resultaatbestand moeten bepalen of de berekening daadwerkelijk is uitgevoerd en alle controles slaagden. Er zijn geen nieuwe fysieke metingen of externe replicaties verricht.

## 1. Wat de literatuur precies ondersteunt

Hsiang en Ford beschrijven een squeezed elektromagnetische vlakke-golfmodus en trekken de vacuümbijdrage af. Hun appendix A20–A22 geeft een faseafhankelijke lokale energiedichtheid en een niet-negatieve energie na integratie over de volledige periodieke normalisatievolume. De keuze van de squeeze-fase bepaalt het teken vóór de cosinus. We gebruiken hieronder de conventie met een minteken. [HF2008](https://arxiv.org/abs/0806.1512)

Een echte optische bereidingsroute bestaat: Mehmet en collega's beschrijven squeezed licht bij 1550 nm via een optische parametrische versterker met een PPKTP-kristal, met gebalanceerde homodynedetectie. Dat onderbouwt de bereidings- en kwadratuurmeetmethode. Het onderbouwt geen negatieve totale apparaatenergie, directe lokale zwaartekrachtsmeting of voortstuwing. [M2009](https://arxiv.org/abs/0902.0670)

Quantumenergie-ongelijkheden begrenzen geschikte gemiddelden van de elektromagnetische energiedichtheid onder gespecificeerde aannames. De meetbaan, middelfunctie, toestand en ruimtetijd zijn relevant. De eenvoudige eindige-modusgrens in dit dossier is geen universele ongelijkheid voor alle quantumtoestanden. [P2001](https://arxiv.org/abs/gr-qc/0107075) [FP2003](https://arxiv.org/abs/gr-qc/0303106)

Ford en Roman bestuderen ook versnelde waarnemers. Hun resultaat is geen opheffing van de beperkingen voor inertiële waarnemers. Dit onderzoek gebruikt uitsluitend een vast inertieel meetpunt in het vlakke-ruimtetijdmodel. [FR2013](https://arxiv.org/abs/1302.2859)

## 2. Het afgebakende model

De inhoud is één aangeslagen lopende elektromagnetische modus. De overige veldmodi verkeren in hun vacuümtoestand. De normalisatie is periodiek, met volume \(V\) en lengterichting \(L_z=1000\lambda\). Het dwarsoppervlak is \(V/L_z\). Deze geometrie maakt de volledige ruimtelijke integraal eenduidig; zij beschrijft geen kristal, spiegelwand, pomp of fysiek afgesloten doos.

Met

\[
U_0=\frac{hc}{\lambda V},\qquad
n=\sinh^2r,\qquad m=\sinh r\cosh r,\qquad
\phi=kz-\omega t
\]

is de verwachting van de vacuümafgetrokken energiedichtheid:

\[
u(\phi)=U_0[n-m\cos(2\phi)].
\]

Vaste invoer: \(r\in\{0,0.5,1,2\}\), \(\lambda=1550\,\mathrm{nm}\), \(V=10^{-9}\,\mathrm{m^3}\). Een ingevoerd \(r\) is een ideale toestandparameter. Het is geen verklaring dat een fysiek apparaat die waarde bij de benodigde verliezen en bandbreedte haalt.

De volgende afgeleide identiteiten zijn rechtstreeks controleerbare algebra:

\[
u_{\min}=\frac{U_0}{2}(e^{-2r}-1),\qquad
u_{\max}=\frac{U_0}{2}(e^{2r}-1),
\]

\[
\overline u_{\mathrm{fase}}=\overline u_{\mathrm{ruimte}}=U_0\sinh^2r,
\qquad E_{\mathrm{modus}}=\frac{hc}{\lambda}\sinh^2r\geq0.
\]

Dat de lokale verwachting negatief kan zijn, maakt de volle modus niet tot een negatieve energiereserve. De vervanging \(E=u_{\min}V\) is fout: verschillende posities hebben verschillende fasen. De runner bewaart deze foute berekening expliciet als negatieve boekhoudcontrole, naast de correcte ruimtelijke integraal.

Voor deze ene vaste modus geldt \(u_{\min}>-U_0/2\) bij eindig \(r\). De negatieve minimumwaarde nadert een vaste grens als \(r\) groeit, terwijl de positieve modusenergie blijft groeien. Dit is een eigenschap van dit model; het is geen universele gravitational bound en geen verbod op alle andere quantumtoestanden.

Voor \(r>0\) beslaat de strikt negatieve fasefractie

\[
f_- = \frac{\arccos(\tanh r)}{\pi}.
\]

Er zijn twee negatieve intervallen per optische periode. Elk interval duurt \(\arccos(\tanh r)/\omega\). Bij \(r=0\) is de energiedichtheid overal precies nul; de strikt negatieve fractie is dan nul.

## 3. Wat een detector meet

Een kwadratuur is een fasegekozen veldamplitude. De ideale variantieverhoudingen ten opzichte van het vacuüm zijn \(e^{-2r}\) en \(e^{2r}\). Gebalanceerde homodynedetectie kan zulke modusgebonden ruisverhoudingen bepalen. De lokale oscillator, mode-overlap, detectieverliezen, meetbandbreedte en elektronische ruis horen bij de kalibratie.

De omzetting van deze varianties naar een lokale \(T_{00}\)-waarde vereist een expliciet veld- en detectormodel, inclusief elektrische én magnetische bijdragen. Een gerapporteerde homodynebandbreedte op een elektrische zijband is geen bewijs dat de detector rechtstreeks de lokale energiedichtheid per fractie van de optische periode meet.

Als eenvoudige controle middelen we de modelenergie over een rechthoekig tijdvenster met volledige breedte \(T\), rond een tijdstip met fase \(\phi\):

\[
\overline u(T,\phi)=U_0\left[n-m\cos(2\phi)\frac{\sin(\omega T)}{\omega T}\right].
\]

Bij \(T=0\) wordt de sinc-factor één genomen. Het minimum over de centrale fase is:

\[
\overline u_{\min}(T)=U_0[n-m|\operatorname{sinc}(\omega T)|].
\]

Vaste vensters: onmiddellijk, 0,1 optische periode, een halve optische periode, één optische periode en 1 ns. Een halve of hele optische periode verwijdert de interferentieterm exact. Voor die twee gevallen gebruikt de code de exacte nul en bewaart zij de kleine drijvende-kommarest apart als diagnose. De korte vensters worden daarnaast met een afzonderlijke Simpsonintegraal berekend. Een grof numeriek raster over 1 ns zou de optische oscillatie verkeerd kunnen bemonsteren; daarom gebruikt dat venster uitsluitend de analytische integraal.

Dit venster is een meetmiddelingscontrole. Het rechthoekige venster wordt niet aangeboden als bewijs dat aan alle gladheids- en andere voorwaarden van een algemene quantumenergie-ongelijkheid is voldaan.

## 4. Causaliteit: een belangrijke grens aan het éénmodusmodel

Voor het getrunceerde elektrische veld kan worden geschreven:

\[
\hat E_1(x)=iC\left(\hat a e^{i\phi_x}-\hat a^\dagger e^{-i\phi_x}\right),
\qquad C^2=\frac{\hbar\omega}{2\epsilon_0 V}.
\]

Uit \([\hat a,\hat a^\dagger]=1\) volgt rechtstreeks:

\[
[\hat E_1(x),\hat E_1(y)]=2iC^2\sin(\phi_x-\phi_y).
\]

Op gelijke tijd bij een scheiding van \(\lambda/4\) is deze uitdrukking niet nul. Dat is een beperking van de getrunceerde veldalgebra, geen fysiek FTL-resultaat. Het volledige lokale elektromagnetische veld bevat ook de overige modi. Hun vacuümverwachting na normale ordening kan nul zijn terwijl hun operatorbijdragen essentieel blijven voor lokale commutatoren.

De runner controleert deze niet-nulwaarde juist om een ongeldige vervolgstap te blokkeren: een globale toestandsparameter \(r\) mag niet worden behandeld als een onmiddellijk over de hele ruimte werkende lokale actuator. Een complete bron vraagt een ruimtelijk opgeloste, eindige bereidingsdynamica met echte voortplanting, grenzen en reservoirtermen.

## 5. Volledige boekhouding: bekend en nog open

| Onderdeel | Wat dit model bevat | Wat nog ontbreekt |
|---|---|---|
| Geselecteerde veldmodus | Vacuümafgetrokken energie, fase, volume, tijdmiddeling | Fysieke modevorm, bandbreedte en multimoduscorrelaties |
| Pomp en voorbereiding | Een eindige ideale \(r\) als toestandparameter | Pompenergie, rendement, uitputting, bereidingstijd en in-/uitschakelverloop |
| Niet-lineair kristal | Bekende voorbereidende optische methode als referentie | Materiaalrespons, dispersie, thermische toestand, massa en spanningen |
| Spiegels, wanden en ondersteuning | Geen materiële wand in de periodieke normalisatie | Volledige energie, impuls, steunspanningen en uitgaande velden |
| Lokale oscillator en detectie | Ideale genormaliseerde kwadratuurvarianties | Optische referentie-energie, elektrische voeding en gekalibreerde overdrachtsfunctie |
| Verlies en warmte | Niet berekend | Reservoirbalans, warmtestroom, strooilicht, dissipatie en terugwerking |
| Besturing | Geen lokale actuatorvergelijking | Vertraging, bandbreedte, verzadiging, stabiliteit en causale bereikbaarheid |
| Zwaartekracht en voertuig | Geen metriek of payloadberekening | Volledige spanning-energietensor, fluctuaties, terugwerking en concreet transportmechanisme |

Alle ontbrekende posten zijn onbekend, niet nul. Het huidige dossier is daarom een volledige **lijst van de open boekhouding**, geen complete ingevulde apparaatbegroting. Ook een energieverschil ten opzichte van het vacuüm is niet automatisch de totale graviterende energie van het apparaat inclusief materiaal en omgeving.

## 6. Concrete meetroute en controles

Een later fysiek controle-experiment kan een lokale optische parametervoorbereiding en gekalibreerde gebalanceerde homodynedetectie gebruiken. De meetbare primaire grootheid is dan de variantieverhouding van een expliciet gekozen optische modus. Dat is een bekend-fysisch controle-experiment; deze campagne heeft geen apparaat bediend.

| Controle | Uitvoering of modelvariant | Vooraf verwachte uitkomst |
|---|---|---|
| Vacuümnul | Geen squeezing, \(r=0\); later pomp uit | Genormaliseerde variantie één; vacuümafgetrokken modusenergie nul |
| Fasecontrole | Relatieve fase een kwart cyclus verschuiven | Verwisseling van minimale en maximale modelenergie/kwadratuur |
| Fasegemiddelde | Fase uniform randomiseren | Interferentie verdwijnt; gemiddelde energie niet-negatief |
| Volledige ruimte | Hele normalisatiebox integreren | Niet-negatieve \(E_{\mathrm{modus}}\) |
| Positieve instrumentcontrole | Later vacuümruis en bekende coherente referentie meten | Correcte schaal, detectorlineariteit en referentieruis |
| Tijdsrespons | Middelen met vooraf vastgelegde vensters | Gespecificeerde sinc-onderdrukking, geen onverklaarde carrierresolutie |
| Blindering | Later sham-/pomp-/faselabels door een aparte controller laten bewaren | Analyse vastgelegd vóór vrijgave labels |

Voor een echte anomalietest ontbreken nog het apparaat, de gekwantificeerde systematische foutbegroting en vooral een voorspelling die van de gewone quantumtheorie afwijkt. Een verschil met een te eenvoudig klassiek ruisreferentiemodel zou daarvoor onvoldoende zijn: squeezing behoort al tot de conventionele quantumverklaring.

## 7. Uitvoering, acceptatie en besluiten

De wetenschappelijke uitvoering is de centraal geregistreerde aanroep van `run_quantum_candidate.py` met `--output`. Het protocol staat ernaast. De centrale campagne legt eerst protocol- en codehash vast en gebruikt een limiet van 30 seconden. Er is één eerste poging. Uitsluitend na een nonzero failure is één gedocumenteerde broncodecorrectie met één herpoging toegestaan binnen dezelfde campagne-identiteit. De oorspronkelijke foutuitvoer en hashes blijven bewaard; gewijzigde code wordt vooraf opnieuw geregistreerd. De vaste wetenschappelijke invoer en acceptatiecriteria worden niet bijgesteld om een groen resultaat te verkrijgen. Een andere run-identiteit reset deze limiet niet. De runner gebruikt geen netwerk, externe pakketten of parameterzoeklus. Een bestaand resultaat wordt niet overschreven.

**Done voor deze beperkte berekening:** alle vooraf benoemde controles zijn gerapporteerd; de controles op genormaliseerde getallen hebben een absolute tolerantie van \(10^{-10}\); een eventueel falend resultaat blijft bewaard. De SI-energiegrootheden zelf krijgen geen ruime absolute nul-tolerantie waarmee een fout door hun kleine schaal onzichtbaar wordt.

De algebra wordt via verschillende uitdrukkingen gecontroleerd: hyperbolische versus exponentiële vorm, een volledig faseraster, en afzonderlijke numerieke ruimte- en korte tijdintegralen. Dit zijn interne consistentiecontroles, geen onafhankelijke fysieke certificering. Een tweede externe onderzoeksgroep is in deze uitvoering niet betrokken.

**A:** controle op bekende fysica. De berekening kan worden afgerond en technisch slagen zonder dat een nieuwe anomalie is toegelaten of aangetoond.

**B:** niet toegelaten voor transportpromotie. De apparaatbron, lokale actuatordynamica en een voorspellende koppeling aan een voertuig ontbreken. De mogelijkheid van andere natuurkundige routes wordt hiermee niet universeel uitgesloten.

**Vervolg dat verschil kan maken:** eerst een concrete, operationele nieuwe-effectvoorspelling formuleren. Alleen als die aanwezig is, een eindige multimodusgolfpakketbron met lokale voorbereiding, verlies, materiaalrespons en totale energie-/impulsbalans uitwerken en onafhankelijk controleren. Alleen meer squeezing of een kleinere arbitraire normalisatievolume invoeren vormt geen voertuigonderzoek.

## 8. Primaire bronnen en leesdiepte

| ID | Bron en versie | Gebruikt onderdeel |
|---|---|---|
| HF2008 | Hsiang & Ford, *Recoherence by Squeezed States in Electron Interferometry*, [arXiv:0806.1512v1](https://arxiv.org/abs/0806.1512v1) | Veldnormalisatie en appendix A20–A22 gelezen; basisformule en volledige modusenergie |
| M2009 | Mehmet e.a., *Observation of continuous-wave squeezed light at 1550 nm*, [arXiv:0902.0670v1](https://arxiv.org/abs/0902.0670v1) | Abstract en experimentele opstelling; realistische bereidings- en meetroute |
| P2001 | Pfenning, *Quantum Inequalities for the Electromagnetic Field*, [arXiv:gr-qc/0107075v1](https://arxiv.org/abs/gr-qc/0107075v1) | Abstract en introductie; voorwaarden en betekenis van energiemiddeling |
| FP2003 | Fewster & Pfenning, *A Quantum Weak Energy Inequality for Spin-One Fields in Curved Spacetime*, [arXiv:gr-qc/0303106v1](https://arxiv.org/abs/gr-qc/0303106v1) | Abstract; expliciete geometrische, traject- en toestandsvoorwaarden |
| FR2013 | Ford & Roman, *Negative Energy Seen By Accelerated Observers*, [arXiv:1302.2859v1](https://arxiv.org/abs/1302.2859v1) | Abstract; beperkte betekenis van resultaten voor versnelde waarnemers |

De bronvermelding specificeert wat is gelezen. Zij presenteert geen volledige onafhankelijke herleiding van iedere aangehaalde paper en geen literatuurbrede certificering van alle quantumenergie-ongelijkheden.
