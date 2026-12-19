# Vurdering av et datasett

En klient har henvendt seg til teamet ditt for å få hjelp til å undersøke sesongvariasjoner i taxikunders pengebruk i New York City.

De vil vite: **Gir passasjerer i gule drosjer i New York City sjåførene mer i tips om vinteren eller sommeren?**

Teamet ditt er i [innsamlingsfasen](README.md#capturing) av livssyklusen for datavitenskap, og du har ansvar for å håndtere datasettet. Du har fått en notatbok og [data](../../../../data/taxi.csv) som du skal utforske.

I denne katalogen finner du en [notatbok](notebook.ipynb) som bruker Python til å laste inn data om turer med gule drosjer fra [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Du kan også åpne datafilen for drosjene i et tekstredigeringsprogram eller regnearkprogram som Excel.

## Instruksjoner

- Vurder om dataene i dette datasettet kan bidra til å besvare spørsmålet.
- Utforsk [katalogen for NYC Open Data](https://data.cityofnewyork.us/browse). Finn et annet datasett som potensielt kan bidra til å besvare klientens spørsmål.
- Skriv tre spørsmål du ville stilt klienten for å avklare problemet.

Se i [dataordboken](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) og [brukerveiledningen](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) for mer informasjon.

## Vurderingskriterier

| Kriterium | Fremragende | Godkjent | Trenger forbedring |
| --- | --- | --- | --- |
| Datasettets egnethet | Kontrollerer datoer, enheter, manglende verdier og utvalget på 200 rader; skiller dette utvalget fra alle turer i NYC. Forklarer at registrerte tips ikke inkluderer kontanttips. | Kontrollerer datoer og relevante kolonner; identifiserer minst én begrensning. | Antar at utvalget representerer alle turer uten å kontrollere dette. |
| Ytterligere dokumentasjon | Viser til et ekstra datasett og forklarer sammenføyningsnøklene, dekningen og hvordan det kan bidra til å besvare spørsmålet. | Identifiserer et relevant datasett og formålet med det. | Oppgir ingen kilde eller ingen kobling til spørsmålet. |
| Spørsmål til interessenten | Stiller tre ulike spørsmål som dekker betydningen av «mer» (beløp eller prosentandel), befolkning/tidsperiode og ønsket beslutning. | Stiller tre relevante spørsmål med noe overlapping. | Stiller færre enn tre relevante spørsmål. |
| Konklusjon | Begrunner om det trengs mer dokumentasjon, uten å hevde at det finnes en årsakssammenheng mellom sesong og tips. | Trekker en konklusjon og nevner en begrensning. | Utpeker en sesong som vinner uten tilstrekkelig grunnlag. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->