# Utforska för att hitta svar

Detta är en fortsättning på föregående lektions [uppgift](../14-Introduction/assignment.md), där vi kort tittade på datasetet. Nu ska vi granska data mer ingående.

Återigen är frågan som kunden vill ha svar på: **Ger taxipassagerare i New York City förarna mer dricks på vintern eller sommaren?**

Ditt team befinner sig i [analys](README.md) fasen i datavetenskapens livscykel, där ni ansvarar för att göra explorativ dataanalys av datasetet. Ni har fått en notebook och ett dataset med 200 taxiresor från januari och juli 2019.

## Instruktioner

I den här katalogen finns en [notebook](assignment.ipynb) och data från [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Se [datasetets dataordlista](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) och [användarhandboken](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) för mer information om data.


Använd några av teknikerna i den här lektionen för att göra en egen EDA i notebooken (lägg till celler om du vill) och besvara följande frågor:

- Vilka andra faktorer i data kan påverka dricksbeloppet?
- Vilka kolumner kommer troligen inte att behövas för att besvara kundens frågor?
- Utifrån det som hittills har presenterats, verkar data ge några belägg för säsongsvariation i dricks?


## Bedömningsmatris

| Kriterium | Utmärkt | Tillräckligt | Behöver förbättras |
| --- | --- | --- | --- |
| Reproducerbar undersökning | Notebooken körs från den här katalogen; granskar de 200 raderna, datum, saknade värden och enheter samt dokumenterar eventuell filtrering. | Koden körs och innehåller grundläggande sammanfattningar. | Resultaten kan inte återskapas eller filtreringen förklaras inte. |
| Jämförelser | Jämför januari och juli med hjälp av sammanfattningar och ett diagram med etiketter; skiljer mellan dricksbelopp och dricksprocent och hanterar resor med nollbelopp uttryckligen. | Gör en jämförelse med etiketter och en lämplig sammanfattning. | Jämför oförenliga storheter eller anger inte tydligt enheterna. |
| Bias och sammanblandande faktorer | Diskuterar betalningssätt (kontantdricks registreras inte), taxibelopp/reslängder och det lilla, icke-representativa urvalet. | Förklarar minst en relevant sammanblandande faktor eller begränsning i urvalet. | Behandlar korrelation som bevis för att säsongen orsakar dricks. |
| Svar | Besvarar alla tre frågor med belägg och osäkerhet; ”otillräckliga belägg” är godtagbart. | Besvarar frågorna med vissa belägg. | Tvingar fram en slutsats om vinter/eller sommar utan stöd. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->