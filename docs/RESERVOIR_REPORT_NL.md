# Een gedempte schil komt tot rust, maar meestal kleiner

**24 december 2026 · MAT-02 · modelonderzoek · nog geen externe replicatie**

We hebben de trillende bolschil demping gegeven en alle verloren energie als warmte in de schil gehouden. Van de 40 berekende trajecten kwamen er 32 tot rust. Acht verlieten de grens van 5%. Een gewoon warmtereservoir bracht de schil niet terug naar de beginstraal.

[Afleiding en alle uitkomsten](RESERVOIR_DYNAMICS.md) · [Registratie vooraf](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8047694135) · [Ruwe uitkomsten](../results/reservoir-20261224/reservoir.json)

## Waarom de schil kleiner eindigt

De druk van de trilling hielp aan het begin de schil in evenwicht te houden. Warmte levert bij dezelfde energie minder druk. De schil zakt daardoor naar een nieuw evenwicht. In de berekende gevallen die tot rust kwamen, lag dat 0,016% tot 0,325% onder de beginstraal. Alleen een reservoir waarin geluid even snel gaat als licht compenseert de druk volledig. Dat is een theoretisch grensgeval.

Dit volgde al uit de algebra. De berekening bevestigt dat de schil dat evenwicht ook bereikt, als hij binnen de grens blijft.

## Wat demping wel en niet oplost

Zonder demping verlieten drie van de acht varianten de grens. Eén daarvan, met de stijvere vloeistof, komt nu bij elk getest reservoir tot rust. De twee varianten met de slappere vloeistof en veel veldenergie ontsnappen nog steeds bij een gewoon reservoir.

Bij een deel daarvan bestaat wel een evenwicht, maar de schil bereikt het niet. Een evenwicht op papier is dus niet genoeg.

## Hoe sterk is het bewijs?

Er was één vooraf geregistreerde run. Alle trajecten zijn op drie tijdroosters berekend en geen enkel resultaat bleef onbeslist. Vijf controles slaagden, waaronder de eis dat een model met verdwenen warmte wordt afgekeurd.

Het is een vereenvoudigd bolvormig model met een stilstaand middelpunt en één gekozen dempingssterkte. Er is geen voortstuwing aangetoond. Of vervormingen van de bol groeien, is nog open.
