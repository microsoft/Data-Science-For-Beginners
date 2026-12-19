# Visualisaties

![een bij op een lavendelbloem](../../../translated_images/nl/bee.0aa1d91132b12e3a.webp)
> Foto door <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> op <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Gegevens visualiseren is een van de belangrijkste taken van een datawetenschapper. Een afbeelding zegt meer dan duizend woorden, en met een visualisatie kun je allerlei interessante aspecten van je gegevens herkennen, zoals pieken, uitschieters, clusters, trends en meer. Zo kun je het verhaal begrijpen dat je gegevens vertellen.

In deze vijf lessen verken je gegevens uit de natuur en maak je met verschillende technieken interessante en mooie visualisaties.

Bereid de [gedeelde Python-omgeving](../INSTALLATION.md) voor voordat je notebooks opent (pandas, NumPy, Matplotlib, Seaborn en PyWaffle). Voer elk notebook uit met de bijbehorende map als werkmap: in de voorbeelden in de README's van de lessen wordt `../../data`, terwijl referentienotebooks in `solution` gebruiken `../../../data`. De startnotebooks met alleen koppen laten de analyse bewust aan jou over. Raadpleeg voor R-pakketten, werkmappen en controles van de uitvoering de [R-installatiehandleiding](R/README.md).

Voer de gerichte Python-controles uit vanuit de hoofdmap van de repository met `python -m unittest discover -s 3-Data-Visualization/tests -v`. Hiermee worden de vier referentienotebooks, het correlatienotebook en de Python-codeblokken van de Engelstalige lessen uitgevoerd, worden gerenderde grafieken opgeslagen in `artifacts`, en worden numerieke resultaten gecontroleerd. Wil je verder oefenen met klassieke voorspellingen, dan bouwt Microsoft's [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) voort op deze vaardigheden voor gegevensverkenning.

| Onderwerpnr. | Onderwerp | Gekoppelde les | Auteur |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Hoeveelheden visualiseren | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Verdelingen visualiseren | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Verhoudingen visualiseren | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Verbanden visualiseren | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Betekenisvolle visualisaties maken | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Met dank aan

Deze visualisatielessen zijn met 🌸 geschreven door [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) en [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 De gegevens over de honingproductie in de VS zijn afkomstig uit het project van Jessica Li op [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). De [gegevens](https://usda.library.cornell.edu/concern/publications/rn301137d) zijn afgeleid van het [Amerikaanse ministerie van Landbouw](https://www.nass.usda.gov/About_NASS/index.php).

🍄 De Agaricus/en Lepiota-gegevens over paddenstoelen zijn afkomstig van [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), bewerkt door Hatteras Dunton. De gegevens beschrijven hypothetische monsters van 23 soorten plaatjeszwammen, gebaseerd op *The Audubon Society Field Guide to North American Mushrooms* (1981). De oorspronkelijke dataset is in 1987 geschonken aan de UCI Machine Learning Repository. Dit is een oefening in gegevensanalyse, geen gids voor het herkennen van eetbare paddenstoelen.

🦆 De gegevens over vogels in Minnesota zijn afkomstig van [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) en zijn verzameld van [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) door Hannah Collins.

Al deze datasets zijn gelicentieerd onder [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->