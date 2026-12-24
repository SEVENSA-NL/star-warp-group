# Materiedynamica bepaalt de beweging van de schil

**23 december 2026 · modelonderzoek · nog geen externe replicatie**

We hebben de straal van een bolschil laten volgen uit de eigenschappen van de materie. Bij alle acht instellingen begon de schil te krimpen. Vijf instellingen hielden de afwijking van de beginstraal kleiner dan 5% gedurende de volledige proef. Geen van die vijf voldeed aan het einde tegelijk aan de eisen voor rust en terugkeer naar de beginstraal.

[Afleidingen en tabel met alle acht varianten](MATERIAL_DYNAMICS.md) · [Onderzoeksopzet](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7996292530) · [Ruwe uitkomsten](../results/material-20261223/material.json)

## Waar komt de beweging vandaan?

Een passieve schil in exact evenwicht blijft in het vorige model stilstaan. Daarom hebben we een tweede energiedrager toegevoegd, een veld dat op de schil kan trillen. De wand begint zonder radiale snelheid of radiale versnelling. Het veld heeft dan al bewegingsenergie. Als die overgaat in potentiële energie, neemt de druk af en krimpt de schil. De totale begindichtheid is in alle acht varianten gelijk. De voorbereiding van die toestand is nog geen onderdeel van het model.

## De scherpste vergelijking

Bij een vaste drukrespons van 0,8 en 0,2% van de aanvankelijke lokale oppervlakte-energie in het veld veranderden we alleen de eigenfrequentie ervan.

| Instelling | Grootste berekende afwijking zonder verstoring | Uitkomst |
| --- | ---: | --- |
| Veldfrequentie 1 | 0,7703% | Binnen de grens tot tijd 100 |
| Halve radiale referentiefrequentie | 5,0012% | Grens bereikt rond tijd 54,32 |

De tijdseenheid is de beginstraal gedeeld door de lichtsnelheid, op de klok van de wand. We stopten elke berekening bij de eerste waargenomen grensoverschrijding. De tweede waarde geeft dus geen uiteindelijke maximale uitslag. Twee frequenties tonen gevoeligheid voor de instelling. Voor een resonantiecurve zijn meer frequenties nodig.

## Hoe sterk is het bewijs?

We berekenden 24 trajecten en vijf controles elk op drie tijdroosters. Twee kleine verstoringen met tegengestelde richting gaven steeds dezelfde classificatie als de onverstoorde start. De afwijking in de energiebalans inclusief drukarbeid bleef op het fijnste rooster kleiner dan 6,13 × 10⁻¹⁴ in de gekozen eenheden.

Dit model beschrijft het uitzetten en krimpen van een bol met een stilstaand middelpunt. Er is geen voortstuwing aangetoond. Vervorming van de bol, een werkelijke materiaalkeuze en langdurige stabiliteit zijn open. De nieuwe prioriteit is een gecontroleerde terugkeer met een expliciete warmtebalans. Tegelijk moet blijken of verstoringen van de bolvorm groeien. De eerdere onderzoeksresultaten en blokkades blijven behouden.
