# Datenvisualisierungen

![eine Biene auf einer Lavendelblüte](../../../translated_images/de/bee.0aa1d91132b12e3a.webp)
> Foto von <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> auf <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Daten zu visualisieren, ist eine der wichtigsten Aufgaben von Data Scientists. Ein Bild sagt mehr als tausend Worte, und eine Visualisierung kann dir dabei helfen, alle möglichen interessanten Aspekte deiner Daten zu erkennen, etwa Spitzen, Ausreißer, Gruppierungen, Tendenzen und vieles mehr. So kannst du die Geschichte besser verstehen, die deine Daten erzählen.

In diesen fünf Lektionen erkundest du Daten aus der Natur und erstellst mit verschiedenen Techniken interessante und ansprechende Visualisierungen.

Richte die [gemeinsame Python-Umgebung](../INSTALLATION.md) ein, bevor du Notebooks öffnest (pandas, NumPy, Matplotlib, Seaborn und PyWaffle). Führe jedes Notebook mit seinem eigenen Verzeichnis als Arbeitsverzeichnis aus: Die Beispiele in den README-Dateien der Lektionen verwenden `../../data`, während die Referenz-Notebooks in `solution` verwenden `../../../data`. Die Starter-Notebooks, die nur Überschriften enthalten, überlassen die Analyse bewusst dir. Informationen zu R-Paketen, Arbeitsverzeichnissen und Ausführungsprüfungen findest du in der [R-Einrichtungsanleitung](R/README.md).

Führe die gezielten Python-Prüfungen vom Stammverzeichnis des Repositorys aus mit `python -m unittest discover -s 3-Data-Visualization/tests -v`. Sie führen die vier Referenz-Notebooks, das Korrelations-Notebook und die englischen Python-Codeblöcke aus, speichern gerenderte Diagramme im ignorierten `artifacts`und überprüfen numerische Ergebnisse. Weitere Übungen zur klassischen Vorhersage bietet Microsofts [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) und baut auf diesen Fähigkeiten zur Datenexploration auf.

| Themennummer | Thema | Verknüpfte Lektion | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Mengen visualisieren | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Verteilungen visualisieren | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Anteile visualisieren | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Beziehungen visualisieren | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Aussagekräftige Visualisierungen erstellen | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Danksagungen

Diese Lektionen zur Datenvisualisierung wurden mit 🌸 verfasst von [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) und [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Die Daten zur Honigproduktion in den USA stammen aus dem Projekt von Jessica Li auf [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Die [Daten](https://usda.library.cornell.edu/concern/publications/rn301137d) stammen vom [Landwirtschaftsministerium der Vereinigten Staaten](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Die Agaricus//Lepiota-Pilzdaten stammen aus [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), überarbeitet von Hatteras Dunton. Sie beschreiben hypothetische Proben von 23 Arten lamellentragender Pilze und basieren auf *The Audubon Society Field Guide to North American Mushrooms* (1981). Der ursprüngliche Datensatz wurde 1987 an das UCI Machine Learning Repository gespendet. Er dient als Übung zur Analyse, nicht als Anleitung zum Bestimmen essbarer Pilze.

🦆 Die Daten zu Vögeln in Minnesota stammen von [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) und wurden von [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) durch Hannah Collins zusammengetragen.

Alle diese Datensätze sind lizenziert unter [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->