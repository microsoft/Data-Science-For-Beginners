# Petite étude sur le diabète

Dans ce devoir, nous travaillerons avec un petit jeu de données de patients atteints de diabète tiré de [cette source](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instructions

* Ouvrez le [carnet de devoir](assignment.ipynb) dans un environnement Jupyter Notebook
* Effectuez toutes les tâches indiquées dans le carnet, à savoir :
   * [ ] Calculez les moyennes et les variances de toutes les valeurs
   * [ ] Tracez les boîtes à moustaches de BMI, BP et Y selon la catégorie SEX enregistrée ; ne déduisez pas l’identité de genre à partir de ce code
   * [ ] Quelle est la distribution des variables Age, Sex, BMI et Y ?
   * [ ] Testez la corrélation entre les différentes variables et la progression de la maladie (Y)
   * [ ] Utilisez un test de Welch bilatéral pour comparer la moyenne de Y entre les deux catégories SEX enregistrées ; indiquez la statistique, la valeur p et les limites de l’analyse

Exécutez depuis le répertoire de cette leçon à l’aide de l’environnement Python racine. Le jeu de données fourni contient **442 lignes et 11 colonnes**. Y est une mesure quantitative de la progression de la maladie après un an. SEX est une variable catégorielle malgré son codage numérique ; sa moyenne arithmétique n’a donc pas de signification physique pertinente. S5 correspond aux triglycérides sériques logarithmiques et S6 à la glycémie.

## Résultat de référence

Le [carnet de solution](solution/assignment.ipynb) s’exécute depuis son `solution` répertoire. BMI et S5 présentent les corrélations positives les plus fortes avec Y parmi les caractéristiques. Le test de Welch renvoie environ `p = 0.3674`: avec un seuil prédéfini de 0,05, cela ne constitue pas une preuve suffisante que les moyennes de Y diffèrent, mais ne prouve pas qu’elles sont égales et ne fournit aucune preuve de causalité. Les histogrammes seuls ne permettent pas de démontrer l’appartenance à une famille de distributions. Cet exercice historique observationnel ne constitue pas un avis médical.
   
## Barème

Excellent | Satisfaisant | À améliorer
--- | --- | -- |
Toutes les tâches requises sont terminées, illustrées graphiquement et expliquées | La plupart des tâches sont terminées, mais les explications ou les conclusions tirées des graphiques et/des valeurs obtenues manquent | Seules les tâches de base, comme le calcul de la moyenne,/de la variance et la réalisation de graphiques élémentaires, sont terminées ; aucune conclusion n’est tirée des données

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->