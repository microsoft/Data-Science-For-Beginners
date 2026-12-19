# Visualisations avec R

Les alternatives R en anglais couvrent les leçons 09 à 12 avec les mêmes jeux de données inclus que le parcours Python. La leçon 13 utilise le [projet de réseau JavaScript partagé](../13-meaningful-visualizations/README.md), et non une application R distincte.

Préparez une installation de R actuellement prise en charge avec **ggplot2 4.0 ou version ultérieure** et **dplyr 1.1 ou version ultérieure** avant de commencer. Utilisez le processus de gestion des packages de votre organisation pour le miroir CRAN approuvé/; les exemples d’analyse n’installent pas de packages et ne téléchargent pas de données. Vous n’avez pas besoin de tidyverse, lubridate, colorspace, webr ou waffle pour ces exemples.

## Exécuter une leçon

Définissez le répertoire de travail de R sur le répertoire contenant le README de cette leçon (par exemple `3-Data-Visualization/R/09-visualization-quantities`). Exécutez ses `r` blocs de code dans l’ordre dans une nouvelle session R. Les chemins d’accès aux données, tels que `../../../data/birds.csv` sont relatifs à ce répertoire. Les images d’illustration existantes sont historiques ; le code définit les libellés, l’agrégation et la sémantique des graphiques actuels.

Vous pouvez vérifier les packages requis sans rien installer :

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Valider les exemples en anglais

Depuis la racine du dépôt, avec Python et `Rscript` dans le PATH :

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Le programme d’exécution extrait uniquement les blocs R des quatre README des leçons en anglais, exécute chaque séquence dans un **nouveau** `Rscript --vanilla` processus, imprime les objets ggplot dans un PDF et vérifie les totaux des jeux de données ainsi que l’agrégation. Il n’exécute jamais les blocs d’installation shell ni le contenu localisé. Les scripts, PDF et journaux sont écrits dans le répertoire ignoré par/; aucun notebook source ni aucune illustration n’est écrasé. `3-Data-Visualization/artifacts/r`; aucun notebook source ni aucune illustration n’est écrasé.

L’absence d’un environnement d’exécution R ou d’un package requis constitue un **échec du contrôle de validation**, et non une réussite. Exécutez cette commande sur une machine équipée de R pour vérifier vos modifications ; les tests Python des notebooks ou de JavaScript ne valident pas R. Consultez le [rapport de validation](../../VALIDATION.md) pour connaître la différence entre la disponibilité locale de l’environnement d’exécution et les exécutions CI de R terminées.

## Exercices et résultats attendus

- [09 : Quantités](09-visualization-quantities/README.md): 443 observations d’espèces d’oiseaux ; le total des effectifs par catégorie est de 443. Conservez dans la source les observations suspectes de l’envergure des ailes.
- [10 : Distributions](10-visualization-distributions/README.md): 193 observations d’espèces dans le sous-ensemble de 1 à 60 g ; utilisez des intervalles communs et indiquez honnêtement les effectifs.
- [11 : Proportions](11-visualization-proportions/README.md): 8 124 observations de champignons ; 4 208 comestibles et 3 916 vénéneux. Un graphique waffle de 1 000 cases utilise un arrondi explicite.
- [12 : Relations](12-visualization-relationships/README.md): 626 observations de miel par État/et par année ; les totaux et le rendement pondéré par le nombre de colonies sont distincts du prix moyen non pondéré par État.
- [13 : Visualisations pertinentes](13-meaningful-vizualizations/README.md): exercice et devoir communs sur les graphes.

Les devoirs restent à la charge des apprenants. L’activité Excel est un exercice manuel d’examen de graphiques ; l’exécution de ces vérifications ne permet pas de le terminer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->