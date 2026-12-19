# Vurdering af et datasæt

En klient har henvendt sig til dit team for at få hjælp til at undersøge en taxakundes sæsonbestemte forbrugsvaner i New York City.

De vil gerne vide: **Giver passagerer i gule taxier i New York City chaufførerne mere i drikkepenge om vinteren eller om sommeren?**

Dit team befinder sig i [indsamlingsfasen](README.md#capturing) af datavidenskabens livscyklus, og du har ansvaret for at håndtere datasættet. Du har fået udleveret en notesbog og [data](../../../../data/taxi.csv) at udforske.

I denne mappe findes en [notesbog](notebook.ipynb) der bruger Python til at indlæse data om ture med gule taxier fra [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Du kan også åbne taxidatafilen i et tekstredigeringsprogram eller regnearkssoftware som Excel.

## Instruktioner

- Vurder, om dataene i dette datasæt kan hjælpe med at besvare spørgsmålet.
- Udforsk [NYC Open Data-kataloget](https://data.cityofnewyork.us/browse). Find et yderligere datasæt, der potentielt kan hjælpe med at besvare klientens spørgsmål.
- Skriv tre spørgsmål, du ville stille klienten for at afklare problemet.

Se [dataordbogen](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) og [brugervejledningen](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) for flere oplysninger.

## Bedømmelseskriterier

| Kriterium | Fremragende | Tilstrækkelig | Kræver forbedring |
| --- | --- | --- | --- |
| Datasættets egnethed | Kontrollerer datoer, enheder, manglende værdier og stikprøven på 200 rækker; skelner mellem denne stikprøve og alle ture i NYC. Forklarer, at registrerede drikkepenge ikke omfatter kontante drikkepenge. | Kontrollerer datoer og relevante kolonner; identificerer mindst én begrænsning. | Antager, at stikprøven repræsenterer alle ture uden at kontrollere dette. |
| Yderligere datagrundlag | Henviser til et yderligere datasæt og forklarer dets sammenkædningsnøgler, dækning, og hvordan det ville hjælpe med at besvare spørgsmålet. | Identificerer et relevant datasæt og dets formål. | Angiver ingen kilde eller ingen forbindelse til spørgsmålet. |
| Spørgsmål til interessenten | Stiller tre forskellige spørgsmål, der dækker betydningen af „mere“ (beløb eller procentdel), målpopulation/tidsperiode og den tilsigtede beslutning. | Stiller tre relevante spørgsmål med en vis overlapning. | Stiller færre end tre relevante spørgsmål. |
| Konklusion | Begrunder, om der er behov for yderligere datagrundlag, uden at hævde en kausal sæsoneffekt. | Drager en konklusion med en begrænsning. | Udpeger en sæson som vinder uden grundlag. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->