# Visualiseringer

![en bie på en lavendelblomst](../../../translated_images/no/bee.0aa1d91132b12e3a.webp)
> Foto av <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> på <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Visualisering av data er en av de viktigste oppgavene til en dataforsker. Bilder sier mer enn 1000 ord, og en visualisering kan hjelpe deg med å finne alle slags interessante trekk ved dataene dine, som topper, avvikere, grupperinger, tendenser og mer. Dette kan hjelpe deg med å forstå historien dataene dine prøver å fortelle.

I disse fem leksjonene utforsker du data fra naturen og lager interessante og vakre visualiseringer ved hjelp av ulike teknikker.

Klargjør det [delte Python-miljøet](../INSTALLATION.md) før du åpner notatbøkene (pandas, NumPy, Matplotlib, Seaborn og PyWaffle). Kjør hver notatbok med sin egen katalog som arbeidskatalog: Eksemplene i leksjonenes README-filer bruker `../../data`, mens referansenotatbøkene i `solution` bruker `../../../data`. Startnotatbøkene, som bare inneholder overskrifter, lar deg bevisst stå for analysen selv. Følg [veiledningen for å sette opp R](R/README.md).

Kjør de målrettede Python-kontrollene fra roten av repositoriet med `python -m unittest discover -s 3-Data-Visualization/tests -v`. De kjører de fire referansenotatbøkene, korrelasjonsnotatboken og kodeblokkene for Python-leksjonene på engelsk, lagrer gjengitte plott i den ignorerte `artifacts`og kontrollerer de numeriske resultatene. Hvis du vil øve mer på klassisk prediksjon, bygger Microsofts [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) videre på disse ferdighetene innen datautforskning.

| Emnenummer | Emne | Tilknyttet leksjon | Forfatter |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualisering av mengder | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualisering av fordeling | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualisering av proporsjoner | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualisering av sammenhenger | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Å lage meningsfulle visualiseringer | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Takk

Disse leksjonene om visualisering er skrevet med 🌸 av [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) og [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Dataene for honningproduksjon i USA er hentet fra Jessica Lis prosjekt på [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Dataene](https://usda.library.cornell.edu/concern/publications/rn301137d) er basert på data fra [USAs landbruksdepartement](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Dataene om soppene Agaricus/og Lepiota er hentet fra [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), revidert av Hatteras Dunton. De beskriver hypotetiske prøver som tilsvarer 23 arter av skivesopper, basert på *The Audubon Society Field Guide to North American Mushrooms* (1981). Det opprinnelige datasettet ble donert til UCI Machine Learning Repository i 1987. Dette er en analyseøvelse, ikke en veiledning i å identifisere spiselige sopper.

🦆 Dataene om fugler i Minnesota er fra [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) og hentet fra [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) av Hannah Collins.

Alle disse datasettene er lisensiert under [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->