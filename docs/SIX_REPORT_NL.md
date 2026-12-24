# Wat begrenst de reisduur en welke proeven zijn nu uitvoerbaar?

**23 december 2026 · Star Warp Group · zes deelonderzoeken**

De versnellingspulsen bepalen hoeveel tijdwinst nog mogelijk is. Zelfs als een andere techniek alle tussenliggende krimpfasen zou wegnemen, duren de voorgeschreven pulsen samen nog meer dan **4,17 × 10¹²⁷ seconden** op de klok in het centrum. Dat geldt bij een pieksnelheid van 0,9 c in het buitenstelsel en een eindstraal van één meter. De aanname over de maximale pulssterkte komt uit de onderzochte voorpublicatie. Een andere fysische constructie kan andere grenzen hebben.

[Engelse afleidingen](SIX_METHODS.md) · [Vooraf vastgelegde vragen](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7982413189) · [Uitkomsten](../results/six-20261223/six.json) · [Reproductie en laboratoriumprotocol](SIX_REPLICATION.md)

## 1. Reistijd

We verkortten in het model de krimpfasen op twee manieren. De versnelling en afremming gebruiken dezelfde pulsen als in de oorspronkelijke constructie. Beide varianten blijven binnen het oorspronkelijke bereik voor de radiale beweging en de energievoorwaarden van de bolschil.

| Wijziging | Factor waarmee versnellen en afremmen samen korter duren |
| --- | --- |
| Elke krimpfase krijgt 1% van haar oorspronkelijke eigen tijd | 2,8679 tot 2,9801 |
| De duur hangt af van de relatieve krimp per stap | 2,9230 tot 3,0409 |

Een factor tien is onder deze aannames uitgesloten. We vergelijken de klok in het centrum zonder vrije vlucht. De afgelegde afstand kan veranderen. De uitkomst bewijst geen eerdere aankomst bij een bepaalde bestemming.

## 2. Geometrie zonder lokale volumekrimp

We vergeleken een verschuiving langs één as met een variant van Natário die het lokale volume van meebewegende ruimtedeeltjes bewaart. Bij een binnenstraal van 1 m en een verschuivingsparameter van 0,1 onderzochten we zes wanddiktes van 0,25 tot 8 m.

Alle zes behouden in de tweede variant het lokale volume. De energie op de gekozen ruimtelijke doorsnede blijft negatief. De kleinste absolute waarde van die variant op het onderzochte rooster is ongeveer **1,706 × 10⁴² joule** bij een wanddikte van 4 m. De waarde is daar in absolute zin ongeveer 4,47 keer zo groot als bij het overeenkomstige profiel langs één as. Deze geometrie geeft geen uitgewerkt traject voor een voertuig.

## 3. Energiebron

Een klassiek elektromagnetisch veld heeft lokaal een niet-negatieve energiedichtheid. Het kan de vereiste negatieve dichtheid van deze geometrie dus niet zelfstandig leveren. Een lichtbundel kan wel impuls overdragen. Een ideaal gericht fotonenuitlaatsysteem van 10 kW levert ongeveer **33,36 micronewton**. Voor een afzonderlijke spiegel met een externe lichtbron is de ideale reflectiekracht twee keer zo groot.

De massieve bolschil uit onderdeel 1 is een ander model. Het energieverschil tussen haar rusttoestanden, gemeten via de uitwendige gravitatiemassa, is circa 3,11 × 10⁴⁷ joule. Deze waarde mag niet worden verrekend met de negatieve energie op de doorsnede uit onderdeel 2. Er is geen volledige, maakbare bron met opslag, aansturing, verliezen en draagconstructie aangetoond.

## 4. Stabiliteit

Bij de onderzochte compactheid 0,75 voldoet een lineaire drukwet met constante verhouding 0,25 aan het statische evenwicht. Een kleine radiale verstoring groeit echter. Voor lineaire radiale stabiliteit moet de lokale helling van druk als functie van energiedichtheid per oppervlakte-eenheid groter zijn dan 0,55. Een helling van 0,60 slaagt voor die ene toets. Stabiliteit tegen vormveranderingen en tijdens versnelling blijft open.

Een afzonderlijke afleiding laat zien dat een passieve, voldoende regelmatige drukwet die alleen van de dichtheid afhangt de voorgeschreven krimp vanuit exact evenwicht niet vanzelf kan starten. Het volgende model moet daarom expliciet beschrijven wat de beweging in gang zet.

## 5. Replicatie

De oude ondergrens van 3,27 × 10¹²⁷ seconden voor de oorspronkelijke krimpfasen houdt stand. Een berekening met 4.096 intervallen begrenst hun totale duur nu tussen **8,5273 × 10¹²⁷ en 8,5383 × 10¹²⁷ seconden**. De relatieve breedte van het interval is 0,1273%. Een aparte rekenmethode in dezelfde sessie kwam binnen dit interval uit.

Deze verificatie is intern. De [internationale oproep](https://github.com/SEVENSA-NL/star-warp-group/issues/7) bevat concrete tegenproeven. Onafhankelijke replicatie is pas bevestigd na ontvangst en controle van afzonderlijk herleidbare resultaten.

## 6. Laboratorium

We vergeleken gepubliceerde strontiumklokken op verschillende hoogten. Over 1 cm is de verwachte relatieve frequentieverschuiving −10,907 × 10⁻¹⁹. De meting is (−11,96 ± 2,93) × 10⁻¹⁹. Alle tien paren en tien onderlinge controles voldoen aan de vooraf gekozen toleranties. De paren delen klokken en zijn onderling afhankelijk. Een tweede vergelijking met ytterbiumklokken is verenigbaar met nul.

De [meetopzet](SIX_REPLICATION.md), het [invulbestand](../templates/clock-control.csv) en de [controlecode](../tools/clock_control.py) zijn beschikbaar voor een nieuw experiment met omgekeerd hoogteverschil en nulmeting. Deze ronde heranalyseerde bestaande meetgegevens. Er is geen nieuwe fysieke proef uitgevoerd.

## Besluit

Stop met het optimaliseren van alleen de krimpduur binnen deze pulsreeks. Geef voorrang aan een model waarin een fysisch beschreven aandrijving de pulssterkte, de start vanuit rust en de stabiliteit tegelijk bepaalt. Eis daarna een vergelijking bij gelijke afstand en twee klokken. Geen van de zes proeven toont een werkende warpmotor of sneller-dan-lichttransport aan.
