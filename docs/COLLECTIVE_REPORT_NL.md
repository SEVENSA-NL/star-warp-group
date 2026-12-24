# De bol past op papier. De reis duurt te lang.

**Star Warp Group · 22 december 2026 · modelonderzoek, nog zonder externe replicatie**

Voor een bol met een straal van 1 meter en een pieksnelheid van 0,9 maal de lichtsnelheid in het buitenstelsel vraagt de onderzochte constructie een beginstraal van ruim 6,859 kilometer. Zelfs als de bol past, kosten alleen de krimpfasen meer dan **3,27 × 10¹²⁷ seconden** op de klok van de centrale waarnemer. Dat maakt dit specifieke reisschema praktisch onbruikbaar. Andere constructies vragen een eigen toets.

[Afleidingen en aannames in het Engels](COLLECTIVE_PROOFS.md) · [Vooraf vastgelegde opzet](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7962148117) · [Alle 50.000 antwoordenparen](../results/collective-100k-20261222/collective.json) · [Zelf meedoen](JOIN_RESEARCH.md)

## Wat de agents deden

Eén offline Python-programma simuleerde 100.000 genummerde rollen. Elk duo berekende twee samenhangende grenzen en controleerde de afronding van de ander. Het programma bewaarde per duo twee gehele getallen. De onderzoeksvragen en verwachte uitkomsten waren vooraf bekend. Het aantal rollen geeft aan hoe het werk is verdeeld. Alle rollen delen code en aannames.

| Onderzoek | Verdeling | Uitkomst |
| --- | --- | --- |
| Energievoorwaarden voor een bolschil | 25.000 intervallen in de verhouding tussen massa en straal | De onderzochte dimensieloze versnelling tussen −0,0001 en +0,0001 valt ruim binnen de afgeleide grenzen. |
| Ruimte rond het middelpunt | 25.000 snelheidsintervallen van stilstand tot 0,9 c | Bij 0,9 c is voor de eindstraal minstens 6.859.000 mm beginstraal vereist. De vooraf gekozen voorzichtige grens geeft 6.859.007 mm voor vrije ruimte tijdens de hele reis. |

**Eén uitvoering, tien geslaagde controles en 50.000 geaccepteerde duo’s.** Een afzonderlijke AI-controle in dezelfde sessie las de opgeslagen resultaten met een eigen berekening na. Die vond geen afwijkingen. De controle gebruikte onder meer wortels met 75 cijfers precisie en exacte breuken. De [openbare controlecode](../tools/check_collective.py) toetst alle afrondingen met gehele getallen. Geen van deze controles vervangt externe toetsing van de geometrie.

## Wat de cijfers betekenen

**Energievoorwaarden.** Voor de onderzochte bolschil is het naar binnen afgeronde interval voor de dimensieloze radiale versnelling −0,744948974 tot +0,724744871. Het voldoet in het hele gekozen bereik aan de dominante en sterke energievoorwaarde. Die voorwaarden beperken de verhouding tussen energiedichtheid en druk. Of een materiaal zich zo kan gedragen blijft open. Binnen het veel kleinere oorspronkelijke bereik ligt het minimum van het genormaliseerde verschil tussen dichtheid en druk tussen 0,74456832930 en 0,74456832933. De [eerdere ondergrens](../findings/SWG-F-0011.json) blijft geldig.

**Ruimte.** De [vorige ronde](../findings/SWG-F-0013.json) liet zien dat 10 meter beginstraal eindigt als ongeveer 1,458 millimeter. Nu begrenzen we ook de afstand tot de wand tijdens de niet-bolvormige fasen. De oorspronkelijke 7 mm extra is de marge van de gekozen rekenmethode op de beginstraal. Met de kleinere foutgrens uit vergelijkingen 61 en 68 volstaat analytisch 6.859.001 mm. Bij 6.859.000 mm raakt de bol uiteindelijk de wand. Het verschil van 1 mm aan het begin komt aan het eind overeen met ongeveer 0,146 micrometer. Dit is geen ontwerptolerantie voor een voertuig.

**Tijd.** De snelheidsopbouw vergt volgens het gekozen voorschrift al meer dan 6 × 10¹²⁹ pulsen. Het afremmen vraagt eenzelfde reeks. Elke krimpfase duurt langer naarmate de holte aan het begin van die fase groter is. Door de totale afname van de straal over alle fasen op te tellen volgt de ondergrens van 3,27 × 10¹²⁷ seconden. We hebben de reeks wiskundig begrensd. De afzonderlijke pulsen zijn niet gesimuleerd.

Het scherpere minimum, de grens van 1 mm en de tijdsgrens zijn aanvullende afleidingen buiten de vooraf vastgelegde beslissingen. De bron is een [voorpublicatie van Bolívar, Abellán en Vasilev](https://arxiv.org/html/2612.29547v1). Wij nemen de daarin beschreven geometrie en foutgrenzen aan. De bol is een denkbeeldig volume zonder eigen zwaartekracht of invloed op de wand. Er zijn geen laboratoriummetingen verricht. De berekeningen leveren geen bewijs voor een werkende warpmotor of sneller-dan-lichtreizen.

## Waar een volgende bijdrage het verschil maakt

1. Controleer de tijdsgrens vanuit de eigen klok van de centrale waarnemer en wijs de eerste ongeldige stap aan als die er is.
2. Controleer of de overgang van de wand bij vaste buitenste tijdcoördinaat naar een gelijktijdige doorsnede in de holte overal geldig is.
3. Onderzoek of een andere reeks de tijdsgrens kan verlagen met behoud van de energievoorwaarden en een aantoonbaar stabiele wand. Rapporteer ook een tegenvoorbeeld of een ontbrekende aanname.

[Meedoen via GitHub #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) · [Uitvoeringsbewijs](../results/collective-100k-20261222/run_receipt.json) · [Onderzoeksopzet](../experiments/collective/protocol.json)
