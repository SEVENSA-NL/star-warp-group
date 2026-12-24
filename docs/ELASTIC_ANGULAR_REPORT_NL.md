# Elastische wanden van 10 tot 25% dikte blijven niet rond

**24 december 2026 · MAT-04 · vooraf geregistreerd, één run · nog geen externe review**

Eerder vonden we elastische wanden die onze zwaartekracht kunnen dragen en stabiel zijn tegen krimpen en uitzetten. Nu is getest of ze ook bestand zijn tegen deuken. Dat zijn ze niet: alle vier de geteste wanden bereiken een grens voordat ze onze zwaartekracht halen.

[Alle waarden](ELASTIC_ANGULAR.md) · [Methode](ELASTIC_ANGULAR_METHOD.md) · [Ruwe uitkomsten](../results/elastic-angular-20261224/angular.json)

## Uitkomst

Ons doel is GM/(Rc²) = 0,375. De dikte is een deel van de straal, gemeten bij dat doel.

| Dikte | Poisson-verhouding ν | Grens | Deel van het doel |
| --- | --- | ---: | ---: |
| 10% | 0 | 0,212 | 56% |
| 12% | 0,3 | 0,185 | 49% |
| 21% | 0 | 0,341 | 91% |
| 25% | 0,3 | 0,320 | 85% |

- **Dunne wanden:** we verwachtten dat die zouden falen, en dat klopt.
- **Dikke wanden:** we voorspelden dat die rond zouden blijven. Dat is weerlegd.

## Wat het betekent

Een dikkere wand helpt duidelijk, maar 21 tot 25% is niet genoeg. We rekenden al met een extreem stijf materiaal, waarin geluid in rust met de lichtsnelheid gaat. Zo'n materiaal is niet bekend.

Eén nog dikkere wand haalde in een verkennende berekening het doel wel. Dat was geen geregistreerde test en telt dus nog niet als resultaat.

## Hoe zeker is het?

Drie rekenroosters geven dezelfde grenzen en alle controles slaagden. Bij zwakke zwaartekracht geeft een aparte energieberekening dezelfde grenzen als onze code. Een aparte AI-agent rekende de vergelijkingen vóór de run na en vond geen fouten. De correcties, de uitkomst en deze tekst zijn niet opnieuw gereviewd.

De test laat zien waar de stabiliteit verloren kan gaan, niet hoe snel een deuk groeit. Draaiing, twisten, scheuren en andere materialen zijn niet onderzocht. Er is geen voortstuwing aangetoond.

## Vervolg

Test vooraf geregistreerde wanden die nog dikker zijn, en laat een buitenstaander één grens uit de tabel met eigen code narekenen.
