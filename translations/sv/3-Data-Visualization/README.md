# Visualiseringar

![ett bi på en lavendelblomma](../../../translated_images/sv/bee.0aa1d91132b12e3a.webp)
> Foto av <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> på <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Att visualisera data är en av dataforskarens viktigaste uppgifter. En bild säger mer än tusen ord, och en visualisering kan hjälpa dig att upptäcka alla möjliga intressanta aspekter av dina data, till exempel toppar, avvikande värden, grupperingar och trender. Sådant kan hjälpa dig att förstå vilken berättelse dina data försöker förmedla.

I de här fem lektionerna utforskar du data från naturen och skapar intressanta och vackra visualiseringar med hjälp av olika tekniker.

Förbered den [delade Python-miljön](../INSTALLATION.md) innan du öppnar anteckningsböckerna (pandas, NumPy, Matplotlib, Seaborn och PyWaffle). Kör varje anteckningsbok med dess egen katalog som arbetskatalog: exemplen i lektions-README-filerna använder `../../data`, medan referensanteckningsböcker i `solution` använder `../../../data`. Startanteckningsböckerna med enbart rubriker lämnar avsiktligt analysen åt dig. Följ [R-installationsguiden](R/README.md).

Kör de fokuserade Python-kontrollerna från repositoryts rot med `python -m unittest discover -s 3-Data-Visualization/tests -v`. De kör de fyra referensanteckningsböckerna, korrelationsanteckningsboken och de engelska Python-lektionernas kodblock, sparar renderade diagram i den ignorerade katalogen `artifacts`och kontrollerar numeriska resultat. För mer övning i klassisk prediktion bygger Microsofts [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) vidare på dessa färdigheter i datautforskning.

| Ämnesnummer | Ämne | Länkad lektion | Författare |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualisera mängder | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualisera fördelningar | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualisera proportioner | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualisera samband | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Skapa meningsfulla visualiseringar | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Erkännanden

De här lektionerna om visualisering har skrivits med 🌸 av [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) och [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Data om honungsproduktionen i USA kommer från Jessica Lis projekt på [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Dessa [data](https://usda.library.cornell.edu/concern/publications/rn301137d) har hämtats från [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus-/och Lepiota-data om svampar kommer från [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), reviderade av Hatteras Dunton. De beskriver hypotetiska prover som motsvarar 23 arter av skivlingar, baserade på *The Audubon Society Field Guide to North American Mushrooms* (1981). Den ursprungliga datauppsättningen donerades till UCI Machine Learning Repository 1987. Det här är en analysövning, inte en guide till att identifiera ätliga svampar.

🦆 Data om Minnesotas fåglar kommer från [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) , hämtade från [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) av Hannah Collins.

Alla dessa datauppsättningar är licensierade under [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->