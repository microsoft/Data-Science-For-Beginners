# Udforskning efter svar

Dette er en fortsættelse af [opgaven](../14-Introduction/assignment.md)fra den forrige lektion, hvor vi kort kiggede på datasættet. Nu skal vi se nærmere på dataene.

Spørgsmålet, som kunden gerne vil have svar på, er igen: **Giver passagerer i gule taxaer i New York City chaufførerne flere drikkepenge om vinteren eller om sommeren?**

Dit team befinder sig i [analysefasen](README.md) af data science-livscyklussen, hvor I har ansvaret for at udføre eksplorativ dataanalyse på datasættet. I har fået en notesbog og et datasæt med 200 taxakørsler fra januar og juli 2019.

## Instruktioner

I denne mappe finder du en [notesbog](assignment.ipynb) og data fra [Taxa- og limousinekommissionen](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Se [datasættets dataordbog](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) og [brugervejledning](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) for at få flere oplysninger om dataene.


Brug nogle af teknikkerne fra denne lektion til at udføre din egen eksplorative dataanalyse i notesbogen (tilføj gerne celler) og besvar følgende spørgsmål:

- Hvilke andre forhold i dataene kan påvirke drikkepengenes størrelse?
- Hvilke kolonner er sandsynligvis ikke nødvendige for at besvare kundens spørgsmål?
- Ser dataene ud til at give noget belæg for sæsonbetinget adfærd med hensyn til drikkepenge, baseret på det, der er blevet fremlagt indtil nu?


## Bedømmelseskriterier

| Kriterium | Fremragende | Tilstrækkeligt | Kræver forbedring |
| --- | --- | --- | --- |
| Reproducerbar udforskning | Notesbogen kan køres fra denne mappe; undersøger de 200 rækker, datoer, manglende værdier og enheder og dokumenterer eventuel filtrering. | Koden kan køres og indeholder grundlæggende opsummeringer. | Resultaterne kan ikke reproduceres, eller filtreringen er ikke forklaret. |
| Sammenligninger | Sammenligner januar og juli ved hjælp af opsummeringer og et diagram med tydelige etiketter; skelner mellem drikkepengenes beløb og procentdel og håndterer eksplicit ture uden betaling. | Foretager en tydeligt mærket sammenligning med én passende opsummering. | Sammenligner størrelser, der ikke kan sammenlignes, eller gør enhederne uklare. |
| Bias og konfoundering | Diskuterer betalingstype (kontant drikkepenge registreres ikke), priser/turlængder og den lille, ikke-repræsentative stikprøve. | Forklarer mindst én relevant konfounderende faktor eller begrænsning ved stikprøven. | Behandler korrelation som bevis for, at årstiden er årsag til drikkepenge. |
| Svar | Besvarer alle tre spørgsmål med belæg og angiver usikkerhed; »utilstrækkeligt belæg« er et acceptabelt svar. | Besvarer spørgsmålene med en vis dokumentation. | Drager uden belæg en konklusion om vinteren/eller sommeren. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->