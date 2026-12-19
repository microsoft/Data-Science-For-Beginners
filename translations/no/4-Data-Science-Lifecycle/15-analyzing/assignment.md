# Utforskning for å finne svar

Dette er en fortsettelse av forrige leksjons [oppgave](../14-Introduction/assignment.md), der vi tok en kort titt på datasettet. Nå skal vi se nærmere på dataene.

Igjen er spørsmålet kunden ønsker svar på: **Gir passasjerer i gule drosjer i New York City sjåførene mer tips om vinteren eller sommeren?**

Teamet ditt er i [analyse](README.md) fasen av livssyklusen for datavitenskap, der du har ansvar for å utføre utforskende dataanalyse på datasettet. Du har fått en notatbok og et datasett som inneholder 200 drosjeturer fra januar og juli 2019.

## Instruksjoner

I denne katalogen finner du en [notatbok](assignment.ipynb) og data fra [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Se [datasettets ordliste](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) og [brukerveiledningen](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) for mer informasjon om dataene.


Bruk noen av teknikkene i denne leksjonen til å utføre din egen EDA i notatboken (legg til celler hvis du vil) og svar på følgende spørsmål:

- Hvilke andre faktorer i dataene kan påvirke tipsbeløpet?
- Hvilke kolonner vil sannsynligvis ikke være nødvendige for å svare på kundens spørsmål?
- Basert på det som er oppgitt så langt, ser dataene ut til å gi noen indikasjoner på sesongvariasjon i tipsingen?


## Vurderingskriterier

| Kriterium | Fremragende | Tilfredsstillende | Trenger forbedring |
| --- | --- | --- | --- |
| Utforskning som kan gjentas | Notatboken kan kjøres fra denne katalogen; kontrollerer de 200 radene, datoene, manglende verdier og enheter, og dokumenterer eventuell filtrering. | Koden kjører og inneholder grunnleggende sammendrag. | Resultatene kan ikke gjenskapes, eller filtrene er ikke forklart. |
| Sammenligninger | Sammenligner januar og juli ved hjelp av sammendrag og et tydelig merket diagram; skiller mellom tipsbeløp og tipsprosent og håndterer nullpriser eksplisitt. | Lager en tydelig merket sammenligning med ett passende sammendrag. | Sammenligner størrelser som ikke kan sammenlignes, eller oppgir ikke tydelig enhetene. |
| Skjevhet og konfundering | Diskuterer betalingsmåte (kontanttips registreres ikke), priser/turlengder og det lille, ikke-representative utvalget. | Forklarer minst én relevant konfounder eller begrensning ved utvalget. | Tolker korrelasjon som bevis på at årstiden fører til tipsing. |
| Svar | Svar på alle tre spørsmålene med dokumentasjon og usikkerhet; «utilstrekkelig dokumentasjon» er et akseptabelt svar. | Svar på spørsmålene med noe dokumentasjon. | Trekker en konklusjon om vinter eller/sommer uten støtte. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->