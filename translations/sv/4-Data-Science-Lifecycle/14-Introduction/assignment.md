# Bedömning av en datamängd

En kund har vänt sig till ditt team för att få hjälp med att undersöka en taxikunds säsongsbundna utgiftsvanor i New York City.

De vill veta: **Lämnar passagerare i gula taxibilar i New York City mer dricks till förarna på vintern eller sommaren?**

Ditt team befinner sig i [datainsamlingsfasen](README.md#capturing) i datavetenskapens livscykel och du ansvarar för att hantera datamängden. Du har fått en anteckningsbok och [data](../../../../data/taxi.csv) att utforska.

I den här katalogen finns en [anteckningsbok](notebook.ipynb) som använder Python för att läsa in data om resor med gula taxibilar från [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Du kan också öppna taxidat filen i en textredigerare eller ett kalkylprogram som Excel.

## Instruktioner

- Bedöm om datauppsättningen kan hjälpa till att besvara frågan.
- Utforska katalogen [NYC Open Data](https://data.cityofnewyork.us/browse). Identifiera ytterligare en datamängd som potentiellt skulle kunna hjälpa till att besvara kundens fråga.
- Skriv tre frågor som du skulle ställa till kunden för att förtydliga problemet.

Se [dataordlistan](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) och [användarhandboken](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) för mer information.

## Bedömningsmatris

| Kriterium | Utmärkt | Tillräckligt | Behöver förbättras |
| --- | --- | --- | --- |
| Data lämplighet | Kontrollerar datum, enheter, saknade värden och urvalet på 200 rader; skiljer detta urval från alla resor i NYC. Förklarar att registrerade dricksbelopp inte omfattar kontant dricks. | Kontrollerar datum och relevanta kolumner; identifierar minst en begränsning. | Utgår från att urvalet representerar alla resor utan att kontrollera det. |
| Ytterligare underlag | Hänvisar till en ytterligare datamängd och förklarar dess kopplingsnycklar, täckning och hur den skulle hjälpa till att besvara frågan. | Identifierar en relevant datamängd och dess syfte. | Anger ingen källa eller ingen koppling till frågan. |
| Frågor till intressenter | Ställer tre olika frågor som täcker betydelsen av ”mer” (belopp eller procent)populationen/tidsperioden och det avsedda beslutet. | Ställer tre relevanta frågor med viss överlappning. | Ställer färre än tre relevanta frågor. |
| Slutsats | Motiverar om ytterligare underlag behövs utan att hävda att säsongen orsakar en effekt. | Drar en slutsats med en begränsning. | Utser en vinnande säsong utan stöd för slutsatsen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->