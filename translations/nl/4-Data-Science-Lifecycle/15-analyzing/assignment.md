# Op zoek naar antwoorden

Dit is een vervolg op de [opdracht](../14-Introduction/assignment.md)van de vorige les, waarin we kort naar de dataset hebben gekeken. Nu gaan we de gegevens grondiger bekijken.

Nogmaals, dit is de vraag die de klant beantwoord wil hebben: **Geven passagiers van gele taxi's in New York City chauffeurs in de winter of de zomer meer fooi?**

Je team bevindt zich in de fase [Analyseren](README.md) van de levenscyclus van datawetenschap. Je bent verantwoordelijk voor verkennende data-analyse van de dataset. Je hebt een notebook en een dataset gekregen met 200 taxiritten uit januari en juli 2019.

## Instructies

In deze map staan een [notebook](assignment.ipynb) en gegevens van de [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Raadpleeg het [gegevenswoordenboek van de dataset](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) en de [gebruikershandleiding](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) voor meer informatie over de gegevens.


Gebruik enkele technieken uit deze les om zelf verkennende data-analyse uit te voeren in het notebook ((voeg gerust cellen toe)) en beantwoord de volgende vragen:

- Welke andere factoren in de gegevens kunnen van invloed zijn op het fooibedrag?
- Welke kolommen zijn waarschijnlijk niet nodig om de vragen van de klant te beantwoorden?
- Lijken de gegevens, op basis van wat tot nu toe is aangeleverd, enig bewijs te bieden voor seizoensgebonden fooigedrag?


## Beoordelingsrubriek

| Criterium | Uitstekend | Voldoende | Verbetering nodig |
| --- | --- | --- | --- |
| Reproduceerbare verkenning | Het notebook wordt vanuit deze map uitgevoerd; controleert de 200 rijen, datums, ontbrekende waarden en eenheden, en documenteert eventuele filters. | De code wordt uitgevoerd en bevat basisoverzichten. | Resultaten kunnen niet worden gereproduceerd of filters worden niet toegelicht. |
| Vergelijkingen | Vergelijkt januari en juli met behulp van overzichten en een gelabelde grafiek; maakt onderscheid tussen fooibedrag en fooipercentage en behandelt ritten met een nultarief expliciet. | Maakt een gelabelde vergelijking met één geschikte samenvatting. | Vergelijkt onverenigbare grootheden of laat de eenheden onduidelijk. |
| Vertekening en verstorende factoren | Bespreekt de betaalmethode (fooien in contanten worden niet geregistreerd), tarieven/ritafstanden en de kleine, niet-representatieve steekproef. | Legt minstens één relevante verstorende factor of beperking van de steekproef uit. | Beschouwt correlatie als bewijs dat het seizoen fooigedrag veroorzaakt. |
| Antwoord | Beantwoordt alle drie de vragen met onderbouwing en benoemt onzekerheid; 'onvoldoende bewijs' is aanvaardbaar. | Beantwoordt de vragen met enige onderbouwing. | Dwingt tot een conclusie over de winter/zomer zonder onderbouwing. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->