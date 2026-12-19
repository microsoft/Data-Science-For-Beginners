# Een dataset beoordelen

Een klant heeft je team benaderd voor hulp bij het onderzoeken van de seizoensgebonden uitgavenpatronen van taxiklanten in New York City.

Ze willen weten: **Geven passagiers van gele taxi’s in New York City chauffeurs meer fooi in de winter of in de zomer?**

Je team bevindt zich in de [Gegevens verzamelen](README.md#capturing) fase van de Data Science Lifecycle en jij bent verantwoordelijk voor het verwerken van de dataset. Je hebt een notebook en [gegevens](../../../../data/taxi.csv) gekregen om te verkennen.

In deze map staat een [notebook](notebook.ipynb) dat Python gebruikt om ritgegevens van gele taxi’s te laden van de [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Je kunt het taxigegevensbestand ook openen in een teksteditor of spreadsheetprogramma zoals Excel.

## Instructies

- Beoordeel of de gegevens in deze dataset kunnen helpen de vraag te beantwoorden.
- Verken de [NYC Open Data-catalogus](https://data.cityofnewyork.us/browse). Identificeer een aanvullende dataset die mogelijk kan helpen de vraag van de klant te beantwoorden.
- Schrijf drie vragen die je aan de klant zou stellen om het probleem te verduidelijken.

Raadpleeg het [gegevenswoordenboek](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) en de [gebruikershandleiding](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) voor meer informatie.

## Beoordelingsrubriek

| Criterium | Uitstekend | Voldoende | Verbetering nodig |
| --- | --- | --- | --- |
| Geschiktheid van de gegevens | Controleert datums, eenheden, ontbrekende waarden en de steekproef van 200 rijen; maakt onderscheid tussen deze steekproef en alle ritten in NYC. Legt uit dat geregistreerde fooien geen contante fooien omvatten. | Controleert datums en relevante kolommen; benoemt ten minste één beperking. | Gaat ervan uit dat de steekproef representatief is voor alle ritten, zonder dit te controleren. |
| Aanvullend bewijsmateriaal | Verwijst naar een aanvullende dataset en legt uit welke koppelingssleutels en dekking deze heeft en hoe deze zou helpen de vraag te beantwoorden. | Identificeert een relevante dataset en het doel ervan. | Geeft geen bron of legt geen verband met de vraag. |
| Vragen aan belanghebbenden | Stelt drie verschillende vragen over de betekenis van “meer” (bedrag of percentage), populatie/tijdvak en beoogde beslissing. | Stelt drie relevante vragen die elkaar deels overlappen. | Stelt minder dan drie relevante vragen. |
| Conclusie | Motiveert of meer bewijsmateriaal nodig is, zonder een causaal seizoenseffect te claimen. | Trekt een conclusie en benoemt een beperking. | Noemt zonder onderbouwing welk seizoen de winnaar is. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->