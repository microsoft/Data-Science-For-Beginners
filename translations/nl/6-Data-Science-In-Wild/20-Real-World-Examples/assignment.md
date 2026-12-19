# Een dataset van Planetary Computer verkennen

## Instructies

Gebruik de openbare [Catalogus](https://planetarycomputer.microsoft.com/catalog) en de
[Explorer](https://planetarycomputer.microsoft.com/explore) om één
klein, reproduceerbaar duurzaamheidsvoorbeeld te onderzoeken. Voor deze kernactiviteit is geen Azure-abonnement, account
applicatie of beheerde Hub vereist.

1. Lees de [Explorer-handleiding](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   en de beschrijving, licentie, aanbieders, eenheden en resolutie van een collectie.
2. Selecteer [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   of een andere gedocumenteerde collectie. Gebruik voor een afgebakend voorbeeld het gebied rond Seattle
   met (lengtegraad -122.4 tot -122.2; breedtegraad 47.5 tot 47.7) en juli 2023.
3. Geef één scène weer voordat je de query uitbreidt. Noteer de collectie-/item-ID,
   begrenzingsvak, datums, geselecteerde banden,/kleurschaal en toegangsdatum. Download niet
   een volledige collectie.
4. Voeg een schermafbeelding en een tekstbeschrijving van hetzelfde zichtbare bewijs toe.
   Maak onderscheid tussen je waarnemingen en hypotheses waarvoor meer gegevens nodig zijn.

### Alternatief met openbare metadata

Het volgende Python-voorbeeld gebruikt alleen de standaardbibliotheek en leest maximaal één pagina met één
item. Het vereist internet, maar geen aanmelding of betaalde rekenkracht. Het downloadt geen
satellietrasters en bewijst niet dat Explorer ze heeft weergegeven.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Deze query leverde `LC08_L2SP_046027_20230731_02_T1` op tijdens de beoordeling van 11 december 2026.
De catalogusvolgorde of -inhoud kan veranderen; noteer het item dat je daadwerkelijk
ontvangt in plaats van die ID af te dwingen. Het gebied dat een scène beslaat, kan groter zijn dan het
opgevraagde begrenzingsvak. Metadata beschrijft een waarneming, geen milieutechnische
conclusie.

Open de HTTPS-voorbeeldlink om die ene scène te bekijken zonder de rasterbanden met volledige resolutie te downloaden.
De PNG van 1,24 MB uit het voorbeeld is tijdens de beoordeling opgehaald en
visueel geïnspecteerd: deze toont water, bebouwde gebieden, vegetatie,
bergen en verspreide heldere wolken/sneeuw. Deze waarnemingen bewijzen geen
verandering in landgebruik of klimaattrend. Noteer de geselecteerde rode,/groene,/blauwe banden en
kleurinstellingen in de geretourneerde link; of Explorer interactief werkt, moet afzonderlijk
worden gecontroleerd.

### Offline alternatief

Als de service, browser of netwerk niet beschikbaar is, gebruik dan deze meegeleverde historische
afbeelding van Explorer. Voorzie deze van het label **historische afbeelding, geen nieuwe query**.
Beschrijf alleen wat zichtbaar is; markeer de onbekende collectie,/datum- en/bandgegevens als
onbekend en leg uit wat je zou moeten verifiëren. Je kunt dezelfde vijf
vragen beantwoorden, maar mag geen nieuwe milieumeting of validatie van de huidige interface
claimen.

![Historische interface van Planetary Computer Explorer voor de offline beoordeling](../../../../translated_images/nl/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Je opdracht

Beantwoord alle vijf vragen:

1. Welke kenmerken, eenheden en ruimtelijke/en temporele dekking heeft de dataset?
2. Welke waarnemingen worden door de visualisatie ondersteund, en wat blijft een hypothese?
3. Hoe kunnen die waarnemingen bijdragen aan een duurzaamheidsvraagstuk?
4. Welke beperkingen hangen samen met resolutie, bewolking, steekproeven, datumbereik of weergave?
5. Welke alternatieve visualisatie zou helpen, en welke aanvullende gegevens zijn daarvoor nodig?

## Optionele uitbreiding

Gebruik het gedocumenteerde voorbeeldnotebook van de collectie op **je lokale machine** om
een kleine subset te verkennen en de alternatieve visualisatie te maken. Lees eerst de vereisten voor
afhankelijkheden, downloadgrootte en licenties. Ondertekende asset-URL's
kunnen verlopen; gebruik de gedocumenteerde ondertekeningsworkflow van Planetary Computer in plaats van
tokens te publiceren. Cloudverwerking is niet vereist en is niet toegestaan voor
deze opdracht.

## Beoordelingsrubriek

| Uitstekend | Voldoende | Verbetering nodig |
| --- | --- | --- |
| Beantwoordt alle vijf vragen; noteert reproduceerbare query-/en weergavekeuzes of vermeldt duidelijk het offline alternatief; vermeldt de licentie/en aanbieder; maakt onderscheid tussen waarnemingen, onzekerheid en duurzaamheidshypotheses; biedt een tekstueel alternatief. | Beantwoordt alle vijf vragen met een bron en enkele beperkingen, maar reproduceerbaarheid of interpretatie behoeft meer details. | Laat vragen of bronvermelding weg, presenteert de historische afbeelding als nieuw bewijs of trekt conclusies die niet door de visualisatie worden ondersteund. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->