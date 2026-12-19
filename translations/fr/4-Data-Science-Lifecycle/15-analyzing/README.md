# Le cycle de vie de la science des données : analyseyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Cycle de vie de la science des données : analyse - _Croquis de [@nitya](https://twitter.com/nitya)_ |

## [Quiz pré-cours](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Objectifs d’apprentissage et prérequis

Utilisez l’environnement Python du cours et démarrez le notebook dans le dossier de cette leçon
En nous appuyant sur les leçons 7 et 14, vous allez résumer, échantillonner et
interroger les données, relever les incohérences et expliquer pourquoi les tendances ne suffisent pas à
établir un lien de causalité ni à démontrer la représentativité.

L’analyse, dans le cycle de vie des données, consiste à déterminer si les données disponibles permettent de répondre à une question. Elle peut révéler qu’il faut davantage de preuves ou des preuves différentes. Cette étape peut également permettre d’évaluer si un modèle répond au problème visé. Cette leçon porte sur l’analyse exploratoire des données (EDA): des techniques permettant de découvrir les caractéristiques, les relations et les limites avant la modélisation.

 Nous allons utiliser un jeu de données d’exemple provenant de [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) pour montrer comment appliquer cela avec Python et la bibliothèque Pandas. Ce jeu de données contient le nombre de certains mots courants relevés dans des e-mails dont les sources sont anonymes. Utilisez le [notebook](notebook.ipynb) dans ce répertoire pour suivre les étapes.

## Analyse exploratoire des données

La phase de collecte du cycle de vie consiste à acquérir les données et à définir les problèmes et les questions à traiter, mais comment savoir si les données peuvent contribuer au résultat attendu ? 
Rappelez-vous qu’un data scientist peut se poser les questions suivantes lors de l’acquisition des données :

-   Ai-je suffisamment de données pour résoudre ce problème ?
-   Les données sont-elles d’une qualité acceptable pour ce problème ?
-   Si je découvre des informations supplémentaires grâce à ces données, devrions-nous envisager de modifier ou de redéfinir les objectifs ?
L’analyse exploratoire des données consiste à apprendre à connaître les données. Elle permet de répondre à ces questions et de cerner les difficultés liées à l’utilisation du jeu de données. Voyons quelques techniques utilisées à cette fin.

## Profilage des données, statistiques descriptives et Pandas

Comment évaluer si nous avons suffisamment de données pour résoudre ce problème ? Le profilage des données permet de résumer et de recueillir des informations générales sur notre jeu de données à l’aide de techniques de statistiques descriptives. Le profilage des données nous aide à comprendre ce dont nous disposons, et les statistiques descriptives nous aident à en mesurer la quantité. 

Dans les leçons précédentes, nous avons utilisé la [`describe()` méthode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) de pandas pour résumer les colonnes numériques. Elle indique le nombre de valeurs non manquantes, les valeurs minimales et maximales, les moyennes, les écarts types et les quantiles. Ces résumés aident à examiner la couverture et les valeurs inhabituelles, mais ne suffisent pas, à eux seuls, à établir que les données sont suffisantes ou représentatives.

## Échantillonnage et interrogation des données

Explorer un grand jeu de données dans son intégralité peut prendre beaucoup de temps. Un échantillon est une sélection plus réduite qui nous aide à examiner les données. Un échantillon plus important et bien conçu peut réduire l’incertitude aléatoire, mais sa taille ne peut pas, à elle seule, corriger un biais de sélection. Pour généraliser à une population, il faut comprendre comment les observations ont été sélectionnées. Le notebook utilise `random_state=42` afin que son examen de dix lignes soit reproductible ; cela ne rend pas représentative la source des e-mails sous-jacente.
Pandas possède la [`sample()` fonction de sa bibliothèque](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) à laquelle vous pouvez indiquer le nombre d’échantillons aléatoires à obtenir et à utiliser. 

L’interrogation générale des données peut vous aider à répondre à certaines questions générales et à vérifier certaines hypothèses. Contrairement à l’échantillonnage, les requêtes vous permettent de cibler des parties précises des données qui suscitent vos questions. 
La [`query()` méthode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtre les **lignes** à l’aide d’une condition. Dans le notebook, `email_df.query("the < to")` sélectionne les e-mails contenant plus d’occurrences de « to » que de « the ». La sélection de colonnes est une opération distincte, par exemple `email_df[["the", "to"]]`.

## Explorer les données à l’aide de visualisations

Il n’est pas nécessaire d’attendre que les données soient entièrement nettoyées et analysées pour commencer à créer des visualisations. En fait, une représentation visuelle peut aider à repérer des tendances, des relations et des problèmes dans les données au cours de l’exploration. De plus, les visualisations permettent de communiquer avec les personnes qui ne participent pas à la gestion des données et peuvent donner l’occasion de partager et de clarifier des questions supplémentaires qui n’ont pas été abordées lors de la phase de collecte. Consultez la [section sur les visualisations](../../3-Data-Visualization/README.md) pour en savoir plus sur les façons courantes d’explorer visuellement les données.

## Explorer les données pour repérer les incohérences

Tous les sujets abordés dans cette leçon peuvent aider à repérer les valeurs manquantes ou incohérentes, mais pandas propose des fonctions permettant d’en vérifier certaines. [isna() ou isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) permettent de vérifier les valeurs manquantes. Lorsqu’on explore ces valeurs dans ses données, il est important de chercher à comprendre pourquoi elles se sont retrouvées dans cet état. Cela peut vous aider à décider quelles [mesures prendre pour les corriger](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz post-cours](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Devoir

[Explorer pour trouver des réponses](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->