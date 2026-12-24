# Drie modeltoetsen voor warp- en schilmodellen

22 december 2026 · [vooraf vastgelegd protocol](../experiments/shell_slice/protocol.json) · [ruwe resultaten](../results/shell-slice-20261222/) · [zelf meedoen](../CONTRIBUTING.md)

**Een gunstige energievoorwaarde garandeert geen bruikbare binnenruimte.** In de onderzochte beweging van rust naar rust voldoet de bolvormige schil tussen de versnellingspulsen aan de getoetste energievoorwaarden. Bij een pieksnelheid van 0,9 c krimpt een binnenstraal van 10 m in dit model tot 1,458 mm. De aangenomen eis van 1 m eindstraal valt daarmee af. Het andere onderzochte model, met een voorgeschreven warpgeometrie, houdt een negatieve energie-integraal voor alle vijf gekozen profielen. De modellen hebben verschillende aannames en de energiegetallen zijn onderling niet uitwisselbaar.

## 1. Wanneer voldoet de schil aan de energievoorwaarden?

[SWG-F-0011](../findings/SWG-F-0011.json) · [intervallen en controles](../results/shell-slice-20261222/shell.json) · [Bolívar, Abellán en Vasilev, preprint v1, §3.2](https://arxiv.org/html/2612.29547v1)

De berekening toetst vergelijking 27 over het **hele** bereik van vergelijking 28. We nemen dat bereik als gegeven. Met G = c = 1 is x = 2M/R de compactheid, v = dR/dτ de afgeleide van de straal naar de eigentijd van de wand en y = R d²R/dτ². We gebruiken 0,74 ≤ x ≤ 0,76, −0,0001 ≤ v ≤ 0 en |y| ≤ 0,0001. De pieksnelheid van de beweging in onderdeel 3 heeft een andere betekenis.

Schrijf A = √(1+v²), B = √(1−x+v²), d = A−B en t = (x/2+y)/B−y/A. Dan zijn de genormaliseerde oppervlaktedichtheid S = 8πRσ = 2d en druk P = 8πRp = t−d. We begrenzen elke wortel naar buiten op een rooster met stap 10⁻¹² via gehele vierkantswortels. Vervolgens rekenen we met exacte breuken. De tabel rondt de ondergrenzen naar beneden af.

| Grootheid | Berekende ondergrens | Grens uit de bron |
| --- | ---: | ---: |
| S | 0,980196077 | ≥ 0,9800 |
| S + P = d + t | 1,215431608 | ≥ 1,2152 |
| S + 2P = 2t | 1,450667139 | ≥ 1,4504 |
| S − P = 3d − t | 0,694318240 | > 0,5 |

Alle vier grenzen houden stand. De laatste rij toetst het tweede teken van de dominante energievoorwaarde. Bij x = 3/4, v = 0 en y = 0 krijgen we exact S = 1 en P = 1/4. Op y = −3/4 respectievelijk +3/4 verdwijnt S + 2P respectievelijk S − P. Net daarbuiten worden ze negatief. Die grenscontroles liggen buiten het getoetste contractiebereik.

De toets dekt uitsluitend de bolvormige contractie tussen pulsen. De vervormde pulsen, materiaalwet, stralingsbron en de vraag of de gehele beweging binnen alle aannamen blijft, zijn niet opnieuw afgeleid.

## 2. Levert een andere profielvorm minder negatieve energie op?

[SWG-F-0012](../findings/SWG-F-0012.json) · [exacte verhoudingen](../results/shell-slice-20261222/slice.json) · [Jusufi en Lobo, EPJ C 86, 1358 (2026), §3–4](https://doi.org/10.1140/epjc/s10052-026-16621-z)

Voor m = 2n+1 en profiel f = 1−rᵐ/(r²+ℓ²)^(m/2) volgt met de productregel f′ = −mℓ²r^(m−1)/(r²+ℓ²)^((m+2)/2). De hoekintegraal van sin²θ over de bol is 8π/3. Vergelijking 4.1 geeft dan E = −(vₛ²/12)∫₀^∞ r²(f′)²dr. Met r = ℓ tan(u) wordt de integraal m²ℓ(I₂ₘ−I₂ₘ₊₂), waarbij Iₖ de integraal van sinᵏ(u) van 0 tot π/2 is. De recursie I₀ = π/2, Iₖ = (k−1)Iₖ₋₂/k geeft voor n = 1 exact **E = −(15π/1024) vₛ² ℓ**. Een tweede rekenroute via de bètafunctie geeft dezelfde vijf coëfficiënten.

| n | Relatieve grootte van E bij vaste ℓ | Bij vaste straal van maximale helling |
| ---: | ---: | ---: |
| 1 | 1,0000 | 1,0000 |
| 2 | 1,4583 | 1,0312 |
| 4 | 2,1366 | 1,0683 |
| 8 | 3,1017 | 1,0966 |
| 16 | 4,4570 | 1,1142 |

De tabel vergelijkt absolute waarden bij dezelfde niet-nulle vₛ. De straal van maximale helling is ℓ√(2n/3). Om deze gelijk te houden wordt ℓₙ = ℓ₁/√n. Bij een minimale lengte l₀ vereist de hele reeks dus ℓ₁ ≥ 4l₀. De vier getoetste alternatieven leveren dan 3,12% tot 11,42% méér negatieve energie in absolute zin. Wanddikte en beschikbare binnenruimte kunnen verschillen. Dit is geen optimaliteitsbewijs voor andere profielen.

Het gaat om de integraal van de energiedichtheid voor waarnemers loodrecht op één ruimtelijke tijdsnede. Hieruit volgt geen bouwbudget of totale energie van een apparaat. De nulcontrole bij constante verschuiving volgt al uit de gekozen afgeleide. De formele snelheidsfactoren testen de schaalwet. De volledige krommings- en tensortoets E051 blijft open.

## 3. Hoeveel ruimte blijft er na afremmen over?

[SWG-F-0013](../findings/SWG-F-0013.json) · [grenzen en vijf scenario's](../results/shell-slice-20261222/cavity.json) · [Bolívar e.a., v1, vergelijkingen 35–36](https://arxiv.org/html/2612.29547v1)

Bij pieksnelheid βc is de verhouding tussen eind- en beginstraal volgens dit versnellings- en remschema q = ((1−β)/(1+β))³. Dezelfde factor geldt voor de massa. De volumeverhouding is q³. De beginstraal van 10 m volgt het gepubliceerde voorbeeld. De vereiste eindstraal van 1 m is onze illustratieve keuze.

| β | Eindstraal uit 10 m | Beginstraal nodig voor 1 m eindstraal |
| ---: | ---: | ---: |
| 0 | 10 m | 1 m |
| 0,1 | 5,4771 m | 1,8258 m |
| 1/3 | 1,25 m | 8 m |
| 0,5 | 0,3704 m | 27 m |
| 0,9 | 1,458 mm | 6.859 m |

De verhouding daalt strikt. Na 48 halveringen ligt de grens voor dit voorbeeld tussen **0,365971973 c en 0,365971974 c**. Analytisch volgt dezelfde grens uit β = (∛10−1)/(∛10+1). Dit geldt voor het voorgeschreven schema en deze twee stralen. De minimale vrije ruimte tijdens de vervormde pulsen kan kleiner zijn. De passagier is gemodelleerd als een punt op een vrije baan. De invloed van echte lading is onbekend.

## Bewijs en vervolg

[Registratie op GitHub](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7961382706) om 17:45:17 UTC, [eerste uitvoering](../results/shell-slice-20261222/run_receipt.json) om 17:45:27 UTC. Alle 21 controles slaagden (5 + 10 + 6). De negatieve uitkomst voor de binnenruimte blijft behouden. De drie gepubliceerde eerdere logboeken zijn bytegelijk overgenomen in de afgeschermde werkomgeving. De actuele toestand van oudere machines is niet vastgesteld. Hun berekeningen zijn niet hervat.

De aparte AI-controles in dezelfde sessie betroffen de afleiding, code en herkomst. Onafhankelijke externe replicatie ontbreekt. Het oorspronkelijke register blijft op 21 van 100 modelonderzoeken en nul laboratoriumtransportproeven. Deze drie aanvullende berekeningen leveren geen bewijs voor sneller-dan-lichttransport of een werkende motor.

De eerstvolgende vraag is of de kleinste vrije straal tijdens de niet-bolvormige pulsen kan worden begrensd. Daarvoor is een ondergrens over alle relevante hoeken en tijden nodig. Deelnemers kunnen ook de intervallen onafhankelijk aanscherpen of de profielvergelijking weigeren op basis van een betere, vooraf vastgelegde geometrische maat. [Kies een taak](../data/agent-tasks.json) en stem die af in [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7).
