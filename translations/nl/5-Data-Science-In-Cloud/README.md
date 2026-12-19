# Datawetenschap in de cloud

![cloudafbeelding](../../../translated_images/nl/cloud-picture.f5526de3c6c6387b.webp)

> Foto door [Jelleke Vanooteghem](https://unsplash.com/@ilumire) van [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Wanneer data- of trainingsworkloads de mogelijkheden van een laptop overstijgen, kunnen cloudresources uitkomst bieden.
Deze drie lessen laten kennismaken met de cloud en verkennen vervolgens klassieke tabellaire
classificatie met Azure Machine Learning Studio en de ondersteunde Python SDK
v2 (`azure-ai-ml`). De historische dataset over hartfalen bevat gegevens over **overlijden tijdens
de follow-up bij patiënten met hartfalen**, en niet over hartaanvallen of het ontstaan van
hartfalen. Dit is een educatief voorbeeld, geen hulpmiddel voor klinische besluitvorming.

gegevens/schemacontract
Voor lokale voorbereiding en controles van SDK-objecten is geen Azure-account nodig. Voor live training
en implementatie zijn expliciete goedkeuringen voor de werkruimte, machtigingen, quota en het budget
vereist; deze zijn **niet** gevalideerd met de offline controles.

![project-schema](../../../translated_images/nl/project-schema.420e56d495624541.webp)

## Onderwerpen

1. [Waarom de cloud gebruiken voor datawetenschap?](17-Introduction/README.md)
2. [Datawetenschap in de cloud: de manier van ‘weinig code/geen code’ ](18-Low-Code/README.md)
3. [Datawetenschap in de cloud: de manier met de Azure ML SDK ](19-Azure/README.md)

## Optioneel aanvullend leermateriaal

Microsofts [Generatieve AI voor beginners](https://github.com/microsoft/generative-ai-for-beginners)
gaat over het bouwen van generatieve AI-toepassingen. Dit is een afzonderlijk, optioneel leertraject
en geen vereiste of vervanging voor de klassieke tabellaire ML in deze module
met Azure Machine Learning Studio en SDK v2.

## Dankbetuigingen

Deze lessen zijn geschreven met ☁️ en 💕 door [Maud Levy](https://twitter.com/maudstweets) en [Tiffany Souterre](https://twitter.com/TiffanySouterre)

De cloudvoorbeelden gebruiken de [UCI Heart failure clinical records-dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
onder licentie [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Les 19 vermeldt het exacte bronbestand en de checksum die in beide online
lessen zijn gebruikt. De dataset heeft ook een [Kaggle-spiegel die door Larxel is gedeeld](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
vervang de bytes van een spiegel niet stilzwijgend door die van de gecontroleerde bron.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->