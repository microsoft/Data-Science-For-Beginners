# Visualisations

![une abeille sur une fleur de lavande](../../../translated_images/fr/bee.0aa1d91132b12e3a.webp)
> Photo de <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> sur <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


La visualisation des données est l'une des tâches les plus importantes d'un data scientist. Une image vaut mille mots, et une visualisation peut vous aider à repérer toutes sortes d'éléments intéressants dans vos données, comme des pics, des valeurs aberrantes, des regroupements, des tendances et bien plus encore, afin de comprendre l'histoire que vos données cherchent à raconter.

Dans ces cinq leçons, vous explorerez des données issues de la nature et créerez des visualisations intéressantes et esthétiques à l'aide de diverses techniques.

Configurez l' [environnement Python partagé](../INSTALLATION.md) avant d'ouvrir les notebooks (pandas, NumPy, Matplotlib, Seaborn et PyWaffle). Exécutez chaque notebook avec son propre répertoire comme répertoire de travail : les exemples du README des leçons utilisent `../../data`, tandis que les notebooks de référence dans `solution` utilisent `../../../data`. Les notebooks de départ, qui ne contiennent que des titres, vous laissent volontairement effectuer l'analyse. Pour les packages R, les répertoires de travail et les vérifications d'exécution, suivez le [guide de configuration de R](R/README.md).

Exécutez les vérifications ciblées de Python depuis la racine du dépôt avec `python -m unittest discover -s 3-Data-Visualization/tests -v`. Elles exécutent les quatre notebooks de référence, le notebook sur les corrélations et les blocs de code Python des leçons en anglais, enregistrent les graphiques générés dans `artifacts`Pour approfondir la prédiction classique, le projet de Microsoft [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) s'appuie sur ces compétences d'exploration des données.

| Numéro du thème | Thème | Leçon liée | Auteur |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualiser des quantités | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualiser une distribution | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualiser des proportions | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualiser des relations | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Créer des visualisations pertinentes | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Remerciements

Ces leçons sur la visualisation ont été rédigées avec 🌸 par [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) et [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Les données sur la production de miel aux États-Unis proviennent du projet de Jessica Li sur [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Les [données](https://usda.library.cornell.edu/concern/publications/rn301137d) sont issues du [ministère de l'Agriculture des États-Unis](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Les données sur les champignons Agaricus/Lepiota proviennent de [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), révisées par Hatteras Dunton. Elles décrivent des échantillons hypothétiques correspondant à 23 espèces de champignons à lamelles, d'après *The Audubon Society Field Guide to North American Mushrooms* (1981). Le jeu de données original a été remis au dépôt UCI Machine Learning Repository en 1987. Il s'agit d'un exercice d'analyse, et non d'un guide permettant d'identifier les champignons comestibles.

🦆 Les données sur les oiseaux du Minnesota proviennent de [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) extraites de [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) par Hannah Collins.

Tous ces jeux de données sont sous licence [CC0 : Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->