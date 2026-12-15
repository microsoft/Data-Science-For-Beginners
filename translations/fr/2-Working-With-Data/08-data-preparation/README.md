# Travailler avec les données : Préparation des donnéesion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Préparation des données — _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

## [Quiz pré-cours](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Selon leur source, les données brutes peuvent présenter des incohérences qui compliquent l’analyse et la modélisation. En d’autres termes, elles peuvent être qualifiées de « sales » et devront être nettoyées. Cette leçon porte sur les techniques de nettoyage et de transformation des données pour gérer les problèmes de données manquantes, inexactes ou incomplètes. Les sujets abordés dans cette leçon utiliseront Python et la bibliothèque Pandas et seront [présentés dans le notebook](notebook.ipynb) de ce répertoire.

Utilisez les exigences Python à la racine et exécutez le notebook depuis le répertoire de cette leçon. Le notebook déclenche intentionnellement une erreur `TypeError` lors de la somme d’un tableau contenant `None`; lisez l’explication, puis passez à la cellule suivante. Cette cellule unique est marquée `raises-exception` pour une validation limitée. Les cellules d’exercices ne contenant que des commentaires et le TODO final restent à compléter par les étudiants : les solutions ne sont pas fournies.

Attribuez explicitement les valeurs aux colonnes renseignées, par exemple `df['age'] = df['age'].fillna(df['age'].median())`. N’utilisez pas `df['age'].fillna(..., inplace=True)`: la modification d’une Series sélectionnée ne met pas toujours à jour sa parente, en particulier avec Copy-on-Write dans pandas. Le remplissage vers l’avant/et vers l’arrière utilise `.ffill()` et `.bfill()`; n’utilisez ces méthodes que si l’ordre des lignes a une signification.

Pour les quasi-doublons, `.str.strip()` ne supprime que les espaces de début et de fin ; `.str.replace(r'\s+', ' ', regex=True).str.strip()` réduit également les espaces internes multiples. Les noms correspondants sont des candidats à vérifier, **et non des identifiants uniques de personnes**. Le notebook signale les candidats et préserve les identifiants distincts et les enregistrements d’achat au lieu de supprimer des personnes sans vérification.

## Objectifs pédagogiques et prérequis

Après la leçon 07, vous examinerez les valeurs manquantes, choisirez et justifierez une stratégie de nettoyage, et distinguerez un enregistrement en double d’un nom éventuellement partagé. L’environnement Python à la racine fournit les bibliothèques nécessaires ; aucun compte de service n’est requis. Préservez les valeurs d’origine et expliquez chaque transformation afin qu’une autre personne puisse examiner vos décisions.

## L’importance du nettoyage des données

- **Facilité d’utilisation et de réutilisation**: Lorsque les données sont correctement organisées et normalisées, il est plus facile de les rechercher, de les utiliser et de les partager avec d’autres personnes.

- **Cohérence**: La science des données nécessite souvent de travailler avec plusieurs jeux de données, provenant de différentes sources, qu’il faut combiner. Veiller à ce que chaque jeu de données respecte une normalisation commune permet de conserver leur utilité une fois réunis dans un seul jeu de données.

- **Qualité du modèle**: Un nettoyage approprié peut améliorer la qualité du modèle ; une imputation ou une suppression injustifiée peut également introduire un biais. Ajustez les étapes de prétraitement apprises uniquement sur les données d’entraînement et évaluez leur effet au lieu de supposer que chaque étape de nettoyage est bénéfique.

## Objectifs et stratégies courants de nettoyage

- **Explorer un jeu de données**: L’exploration des données, qui est abordée dans une [leçon ultérieure](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) peut vous aider à repérer les données qui doivent être nettoyées. L’observation visuelle des valeurs d’un jeu de données permet de se faire une idée de ce que contient le reste des données ou des problèmes qui peuvent être résolus. L’exploration peut inclure des requêtes simples, des visualisations et des échantillonnages.

-  **Formatage**: Selon la source, la présentation des données peut comporter des incohérences. Cela peut compliquer la recherche et la représentation des valeurs : elles figurent dans le jeu de données, mais ne sont pas correctement représentées dans les visualisations ou les résultats de requêtes. Les problèmes de formatage courants concernent les espaces, les dates et les types de données. La résolution des problèmes de formatage revient généralement aux personnes qui utilisent les données. Par exemple, les normes de présentation des dates et des nombres peuvent varier d’un pays à l’autre. 

- **Doublons**: Des lignes répétées peuvent provenir d’une importation accidentellement répétée, d’un événement légitimement répété ou d’une jointure un-à-plusieurs. Définissez ce que représente un enregistrement avant de supprimer quoi que ce soit. Vérifiez les identifiants et les totaux afin de distinguer les enregistrements en double des valeurs répétées.

- **Données manquantes**: Les données manquantes peuvent entraîner des inexactitudes ainsi que des résultats faibles ou biaisés. Il est parfois possible de résoudre ces problèmes en rechargeant les données, en complétant les valeurs manquantes à l’aide de calculs et de code comme Python, ou simplement en supprimant la valeur et les données correspondantes. Les données peuvent être manquantes pour de nombreuses raisons, et les mesures prises pour remédier à ces absences peuvent dépendre de la manière et de la raison dont elles se sont produites. 

## Explorer les informations d’un DataFrame
>
> **Objectif pédagogique:** À la fin de cette sous-section, vous devriez savoir trouver des informations générales sur les données stockées dans les DataFrames pandas.

Une fois vos données chargées dans pandas, elles se trouveront très probablement dans un DataFrame(reportez-vous à la [leçon précédente](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) pour une présentation détaillée). Cependant, si le jeu de données de votre DataFrame contient 60 000 lignes et 400 colonnes, comment commencer à vous faire une idée de ce sur quoi vous travaillez ? Heureusement, [pandas](https://pandas.pydata.org/) fournit des outils pratiques permettant d’examiner rapidement les informations générales d’un DataFrame, ainsi que ses premières et dernières lignes.

Pour explorer ces fonctionnalités, nous allons importer la bibliothèque Python scikit-learn et utiliser un jeu de données emblématique : le jeu de données **Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |longueur du sépale (cm)|largeur du sépale (cm)|longueur du pétale (cm)|largeur du pétale (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Pour commencer, `info()` la méthode sert à afficher un résumé du contenu d’un `DataFrame`. Regardons ce jeu de données pour voir ce qu’il contient :

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Nous savons ainsi que le jeu de données *Iris* contient 150 entrées réparties dans quatre colonnes, sans aucune valeur nulle. Toutes les données sont stockées sous forme de nombres à virgule flottante sur 64 bits.

- **DataFrame.head()**: Ensuite, pour vérifier le contenu réel du `DataFrame`, nous utilisons la méthode `head()` . Voyons à quoi ressemblent les premières lignes de notre `iris_df` :

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: À l’inverse, pour vérifier les dernières lignes du `DataFrame`, nous utilisons la méthode `tail()` :

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **À retenir:** Même en examinant simplement les métadonnées d’un DataFrame ou ses premières et dernières valeurs, vous pouvez vous faire immédiatement une idée de la taille, de la forme et du contenu des données avec lesquelles vous travaillez.

## Gérer les données manquantes
>
> **Objectif pédagogique:** À la fin de cette sous-section, vous devriez savoir remplacer ou supprimer les valeurs nulles des DataFrames.

De nombreux jeux de données contiennent des valeurs manquantes. La manière dont vous les traitez peut influer à la fois sur votre analyse et sur les décisions qui en découlent.

Un marqueur que vous avez déjà rencontré est `NaN`, ou Not a Number (pas un nombre). Il s’agit d’une valeur spéciale à virgule flottante que pandas utilise couramment pour représenter une observation numérique manquante.

Le marqueur de valeur manquante dépend du dtype : les colonnes à virgule flottante utilisent généralement `NaN`, les colonnes de dates et d’heures utilisent `NaT`, et les types pandas acceptant les valeurs nulles peuvent utiliser `pd.NA`. La valeur Python `None` peut également apparaître dans les colonnes de type object ou être convertie en marqueur de valeur manquante de la colonne. Utilisez `isna()`/`notna()` plutôt que de comparer directement les valeurs à ces marqueurs, et vérifiez le dtype avant de choisir une opération.

Explorez `NaN` et `None` dans le [notebook](notebook.ipynb)de cette leçon. L’exemple délibéré `TypeError` présente un tableau d’objets NumPy, et non le comportement de toutes les réductions pandas.

- **Détecter les valeurs nulles**: Dans `pandas`, les méthodes `isnull()` et `notnull()` sont les principales méthodes permettant de détecter les données nulles. Elles renvoient toutes deux des masques booléens couvrant vos données. Nous utiliserons `numpy` pour les `NaN` valeurs :

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Examinez attentivement le résultat. Zéro est un nombre valide, et non une valeur manquante. Ici, la chaîne vide `''` est également considérée comme une valeur présente. Si votre source utilise une chaîne vide pour signifier « inconnu », consignez cette convention et convertissez-la explicitement en marqueur de valeur manquante avant l’analyse.

À présent, inversons la démarche et utilisons ces méthodes d’une façon plus proche de leur utilisation pratique. Vous pouvez utiliser directement des masques booléens comme ``Series`` ou comme ``DataFrame`` index, ce qui peut être utile pour travailler avec des valeurs manquantes (ou présentes) isolées.

> **À retenir**: Les méthodes `isnull()` et `notnull()` produisent des résultats similaires lorsque vous les utilisez dans des `DataFrame`s : elles affichent les résultats et leur index, ce qui vous sera très utile lorsque vous travaillerez sur vos données.

- **Supprimer les valeurs nulles**: pandas peut supprimer les entrées manquantes d’une `Series` ou des lignes et des colonnes d’un `DataFrame`. La seule taille du jeu de données ne justifie pas sa suppression : examinez d’abord les raisons des valeurs manquantes et demandez-vous si leur retrait risque de biaiser vos résultats. Pour voir l’opération, revenons à `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Avant de réaffecter le résultat, `example1.dropna()` sélectionne les mêmes valeurs que `example1[example1.notnull()]`. L’affectation du résultat remplace notre variable par la Series filtrée ; les étiquettes d’index restantes sont toujours 0 et 2.

Comme les `DataFrame`s ont deux dimensions, elles offrent davantage d’options de suppression des données.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Avez-vous remarqué que pandas a converti deux des colonnes en nombres à virgule flottante pour prendre en charge les `NaN`s ?)

Vous ne pouvez pas supprimer une seule valeur d’une `DataFrame`, il faut donc supprimer des lignes ou des colonnes entières. Selon votre tâche, vous souhaiterez peut-être faire l’un ou l’autre ; pandas propose donc des options pour les deux. En science des données, les colonnes représentant généralement des variables et les lignes des observations, vous supprimerez plus probablement des lignes de données. Par défaut, `dropna()` supprime toutes les lignes qui contiennent une valeur nulle :

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Si nécessaire, vous pouvez supprimer les valeurs NA des colonnes. Utilisez `axis=1` pour cela :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Notez que cette opération peut supprimer une grande quantité de données que vous pourriez vouloir conserver, en particulier dans les petits jeux de données. Et si vous vouliez supprimer uniquement les lignes ou les colonnes contenant plusieurs valeurs nulles, voire uniquement celles qui n’en contiennent aucune autre ? Vous pouvez préciser ces paramètres dans `dropna` avec les paramètres `how` et `thresh` .

Par défaut, `how='any'`. Utilisez `help(example2.dropna)` pour consulter les options disponibles. Le paramètre `how='all'` ne supprime que les lignes ou les colonnes dont toutes les valeurs sont manquantes. Ajoutons à notre exemple une colonne entièrement manquante :

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Le paramètre `thresh` permet un contrôle plus précis : vous définissez le nombre de valeurs *non nulles* qu’une ligne ou une colonne doit contenir pour être conservée :

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Ici, la première et la dernière ligne ont été supprimées, car elles ne contiennent que deux valeurs non nulles.

- **Remplir les valeurs nulles**: Selon votre jeu de données, il peut parfois être plus judicieux de remplacer les valeurs nulles par des valeurs valides plutôt que de les supprimer. Vous pouvez utiliser `isnull` pour le faire directement, mais cela peut être fastidieux, en particulier si vous avez beaucoup de valeurs à remplir. Comme il s’agit d’une tâche très courante en science des données, pandas fournit `fillna`, qui renvoie une copie du `Series` ou `DataFrame` dont les valeurs manquantes sont remplacées par la valeur de votre choix. Créons un autre exemple `Series` pour voir comment cela fonctionne en pratique.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Vous pouvez remplir toutes les entrées nulles avec une seule valeur, par exemple `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Vous pouvez **propager vers l’avant** les valeurs nulles, c’est-à-dire utiliser la dernière valeur valide pour remplir une valeur nulle :

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Vous pouvez également **propager vers l’arrière** pour propager la prochaine valeur valide vers l’arrière afin de remplir une valeur nulle :

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Pour un `DataFrame`, vous pouvez spécifier un `axis` selon lequel remplir les valeurs manquantes. En utilisant `example2` à nouveau :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Remarquez que lorsqu’aucune valeur précédente n’est disponible pour la propagation vers l’avant, la valeur nulle demeure.

Il s’agit d’une démonstration mécanique, et non d’une recommandation de recopier des valeurs entre des colonnes sans rapport. Remplir une température manquante à partir d’une colonne voisine contenant la population n’aurait aucun sens. Utilisez la propagation vers l’avant uniquement lorsque l’ordre et la signification des observations le justifient.

> **À retenir:** Il existe plusieurs façons de gérer les valeurs manquantes dans vos jeux de données. La stratégie que vous choisissez (les supprimer, les remplacer, ou même la manière de les remplacer) doit dépendre des particularités de ces données. Vous apprendrez à mieux gérer les valeurs manquantes à mesure que vous manipulerez et explorerez des jeux de données.

## Suppression des données en double

> **Objectif d’apprentissage:** À la fin de cette sous-section, vous devriez être à l’aise pour repérer et supprimer les valeurs en double des DataFrames.

En plus des données manquantes, vous rencontrerez souvent des données dupliquées dans des jeux de données du monde réel. Heureusement, `pandas` permet facilement de détecter et de supprimer les entrées en double.

- **Repérer les doublons : `duplicated`**: Vous pouvez facilement repérer les valeurs en double à l’aide de la méthode `duplicated` de pandas, qui renvoie un masque booléen indiquant si une entrée d’un `DataFrame` est un doublon d’une entrée précédente. Créons un autre exemple `DataFrame` pour voir cela en action.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |lettres|nombres|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Suppression des doublons : `drop_duplicates`:** renvoie simplement une copie des données dans laquelle toutes les valeurs `duplicated` sont `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Les deux méthodes `duplicated` et `drop_duplicates` par défaut, prennent en compte toutes les colonnes, mais vous pouvez préciser qu’elles n’examinent qu’un sous-ensemble de colonnes de votre `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **À retenir:** Examinez les enregistrements en double avant de les supprimer. Des transactions, des mesures ou des noms répétés peuvent être légitimes. Définissez la clé de l’enregistrement et vérifiez l’effet sur les totaux ; documentez toutes les lignes supprimées.


## 🚀 Défi

Tous les supports abordés sont fournis sous la forme d’un [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). De plus, des exercices sont proposés après chaque section : essayez-les!

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Révision et autoformation

Il existe de nombreuses façons de découvrir et d’aborder la préparation de vos données pour l’analyse et la modélisation, et le nettoyage des données est une étape importante qui s’apprend par la pratique. Essayez ces défis de Kaggle pour découvrir des techniques qui n’ont pas été abordées dans cette leçon.

- [Défi de nettoyage des données : analyse des dates](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Défi de nettoyage des données : mise à l’échelle et normalisation des données](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Devoir

[Évaluation des données d’un formulaire](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->