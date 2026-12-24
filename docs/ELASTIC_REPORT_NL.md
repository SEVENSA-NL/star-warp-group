# Een elastische wand kan onze zwaartekracht dragen in een bolvormig model

**24 december 2026 · verkennende berekening · nog geen externe review**

De dunne vloeibare schil bleef bij zwakke zwaartekracht niet rond. Daarom hebben we een dikkere, elastische wand doorgerekend met de algemene relativiteitstheorie. Zo'n wand kan bij onze zwaartekracht in evenwicht zijn. Hij is daar ook stabiel tegen krimpen en uitzetten. Of hij rond blijft, is nog niet onderzocht.

[Model en alle waarden](ELASTIC_WALL.md) · [Ruwe uitkomsten](../results/elastic-20261224/static.json)

## Wat het vraagt

- **Dikte:** alle twaalf doorgerekende wanden, van 5% tot 30% van de straal, halen onze zwaartekracht als we rekenen met de gemiddelde straal. Met de buitenstraal, een strengere maat, halen zeven van de twaalf het.
- **Materiaal:** we namen aan dat geluid er met de lichtsnelheid doorheen gaat. Bij 89% van de lichtsnelheid halen nog tien van de twaalf wanden het. Ook zo'n materiaal is niet bekend.
- **Vervorming:** langs de wand wordt het materiaal 17 tot 28% korter. Dat is veel meer dan gewone elastische stoffen verdragen.
- **Marge:** die loopt van 0,7% tot 15%, afhankelijk van de wand.

## Hoe zeker is het?

Voor één wandtype geven twee rekenmethoden dezelfde stabiliteitsgrens. Een aparte AI-agent bevestigde de grens voor zes wandtypen met een eigen methode. De agent vond ook een fout in onze formule voor schuifgolven. Die is hersteld en verandert de conclusie niet. Het blijft een bolvormig, stilstaand model met een gekozen materiaalwet. Er is geen voortstuwing aangetoond.

## Vervolg

De beslissende vraag is of de wand ook bestand is tegen deuken. Daarvoor testen we wanden van ongeveer 10% en 21 tot 25% dikte, omdat de eerdere schatting de grens daar ergens legde.
