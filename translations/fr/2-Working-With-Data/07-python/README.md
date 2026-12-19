# Travailler avec les données : Python et the Pandas Library

| ![ Sketchnote par [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Travailler avec Python - _Sketchnote par [@nitya](https://twitter.com/nitya)_                 |

[![Vidéo d’introduction](../../../../translated_images/fr/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Alors que les bases de données offrent des moyens très efficaces de stocker les données et de les interroger à l’aide de langages de requête, la méthode de traitement des données la plus flexible consiste à écrire votre propre programme pour les manipuler. Dans de nombreux cas, effectuer une requête dans une base de données serait plus efficace. Toutefois, dans certains cas, lorsque le traitement des données est plus complexe, il n’est pas facile de le réaliser en SQL. 
Le traitement des données peut être programmé dans n’importe quel langage, mais certains langages sont de plus haut niveau pour travailler avec les données. Les spécialistes des données privilégient généralement l’un des langages suivants :

* **[Python](https://www.python.org/)**, un langage de programmation généraliste, souvent considéré comme l’une des meilleures options pour les débutants en raison de sa simplicité. Python dispose de nombreuses bibliothèques supplémentaires qui peuvent vous aider à résoudre des problèmes pratiques, comme extraire des données d’une archive ZIP ou convertir une image en niveaux de gris. En plus de la science des données, Python est également souvent utilisé pour le développement web. 
* **[R](https://www.r-project.org/)** est un langage et un environnement de programmation conçus pour le calcul statistique et la création de graphiques. Son dépôt de paquets CRAN fournit de nombreux outils d’analyse.
* **[Julia](https://julialang.org/)** est un langage généraliste conçu pour le calcul numérique haute performance. Les performances dépendent de l’implémentation et de la charge de travail, et pas seulement du langage.

Dans cette leçon, nous nous concentrerons sur l’utilisation de Python pour effectuer des traitements simples de données. Nous supposerons que vous connaissez les bases du langage. Pour approfondir Python, vous pouvez consulter l’une des ressources suivantes :

* [Apprendre Python de manière ludique avec Turtle Graphics et les fractales](https://github.com/shwars/pycourse) - cours d’initiation rapide à la programmation Python hébergé sur GitHub
* [Faites vos premiers pas avec Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Parcours d’apprentissage sur [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Les données peuvent se présenter sous de nombreuses formes. Dans cette leçon, nous étudierons trois formes de données : **les données tabulaires**, **le texte** et **les images**.

Nous nous concentrerons sur quelques exemples de traitement des données, plutôt que de vous donner une vue d’ensemble complète de toutes les bibliothèques concernées. Cela vous permettra de comprendre les possibilités et de savoir où trouver des solutions à vos problèmes lorsque vous en aurez besoin.

> **Le conseil le plus utile**. Lorsque vous devez effectuer une opération sur des données et que vous ne savez pas comment faire, essayez de chercher sur Internet. [Stackoverflow](https://stackoverflow.com/) contient généralement de nombreux exemples de code Python utiles pour des tâches courantes. 



## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Objectifs d’apprentissage et prérequis

Vous apprendrez à aligner des Series par index, à filtrer et regrouper des DataFrames, à traiter des comptages indexés par le temps et à extraire de simples cooccurrences de termes. Les prérequis sont les bases de Python et les exigences de base. Exécutez les notebooks depuis le répertoire de cette leçon ; utilisez les/données synthétiques historiques locales avant d’essayer les données externes facultatives.

## Données tabulaires et DataFrames

Vous avez déjà rencontré les données tabulaires lorsque nous avons parlé des bases de données relationnelles. Lorsque vous avez beaucoup de données réparties dans de nombreuses tables liées entre elles, il est tout à fait logique d’utiliser SQL pour les traiter. Cependant, il existe de nombreux cas où nous avons un tableau de données et où nous devons mieux en comprendre **le contenu** ou obtenir **des informations** à leur sujet, comme la distribution, la corrélation entre les valeurs, etc. En science des données, il est fréquent de devoir transformer les données d’origine, puis de les visualiser. Ces deux étapes peuvent facilement être réalisées avec Python.

Il existe deux bibliothèques Python particulièrement utiles pour travailler avec des données tabulaires :

* **[Pandas](https://pandas.pydata.org/)** permet de manipuler ce que l’on appelle des **DataFrames**, qui sont analogues aux tables relationnelles. Vous pouvez nommer les colonnes et effectuer différentes opérations sur les lignes, les colonnes et les DataFrames en général. 
* **[NumPy](https://numpy.org/)** est une bibliothèque qui permet de travailler avec des **tenseurs**, c’est-à-dire des **tableaux**. Un tableau contient des valeurs du même type sous-jacent et est plus simple qu’un DataFrame, mais il offre davantage d’opérations mathématiques et entraîne moins de surcharge.

Il existe également quelques autres bibliothèques que vous devriez connaître :

* **[Matplotlib](https://matplotlib.org/)** est une bibliothèque utilisée pour la visualisation des données et la création de graphiques
* **[SciPy](https://www.scipy.org/)** est une bibliothèque qui propose des fonctions scientifiques supplémentaires. Nous l’avons déjà rencontrée en parlant de probabilités et de statistiques

Voici un exemple de code que vous utiliseriez généralement pour importer ces bibliothèques au début de votre programme Python :

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas s’articule autour de quelques concepts de base.

### Series 

**Une Series** est une séquence de valeurs, semblable à une liste ou à un tableau NumPy. La principale différence est qu’une Series possède également un **index**, et que, lorsque nous effectuons des opérations sur des Series (par exemple, les additionner), l’index est pris en compte. L’index peut être aussi simple qu’un numéro de ligne entier (il s’agit de l’index utilisé par défaut lorsqu’on crée une Series à partir d’une liste ou d’un tableau), ou avoir une structure complexe, comme un intervalle de dates.

> **Remarque**: Le notebook associé contient quelques exemples de code d’introduction à Pandas [`notebook.ipynb`](notebook.ipynb). Nous ne présentons ici que quelques exemples, mais n’hésitez pas à consulter le notebook complet.

Prenons un exemple : nous voulons analyser les ventes de notre glacier. Générons une Series contenant les chiffres de vente (le nombre d’articles vendus chaque jour) sur une période donnée :

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Graphique de série chronologique](../../../../translated_images/fr/timeseries-1.80de678ab1cf727e.webp)

Supposons maintenant que nous organisions chaque semaine une fête entre amis et que nous prenions 10 paquets de glace supplémentaires pour l’occasion. Nous pouvons créer une autre Series, indexée par semaine, pour illustrer cela :

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Lorsque nous additionnons deux Series, nous obtenons le total :

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Graphique de série chronologique](../../../../translated_images/fr/timeseries-2.aae51d575c55181c.webp)

> **Remarque** que `items_sold + additional_items` produirait la valeur `NaN` (*Not a Number*) pour les dates absentes de `additional_items`. pandas aligne les deux Series en fonction de leurs étiquettes de date. Ici, `fill_value=0` est approprié, car l’absence d’entrée hebdomadaire signifie qu’il n’y a pas de paquets supplémentaires, et non que le nombre de ventes est inconnu.

Avec les séries chronologiques, nous pouvons également **rééchantillonner** la série selon différents intervalles de temps. Par exemple, supposons que nous voulions calculer le volume moyen des ventes par mois. Nous pouvons utiliser le code suivant :

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Moyennes mensuelles des séries chronologiques](../../../../translated_images/fr/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Un DataFrame est essentiellement un ensemble de Series ayant le même index. Nous pouvons combiner plusieurs Series dans un DataFrame :

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Cela créera un tableau horizontal comme celui-ci :

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | J’   | aime | bien  | utiliser | Python | et | Pandas | beaucoup | vraiment |

Nous pouvons également utiliser des Series comme colonnes et préciser les noms des colonnes à l’aide d’un dictionnaire :

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Cela nous donnera un tableau comme celui-ci :

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | J’      |
| 1   | 2   | aime   |
| 2   | 3   | bien     |
| 3   | 4   | utiliser    |
| 4   | 5   | Python |
| 5   | 6   | et    |
| 6   | 7   | Pandas |
| 7   | 8   | beaucoup   |
| 8   | 9   | vraiment   |

**Remarque** que nous pouvons également obtenir cette disposition en transposant le tableau précédent, par exemple en écrivant 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Ici, `.T` désigne l’opération de transposition du DataFrame, c’est-à-dire l’échange des lignes et des colonnes, et `rename` l’opération permet de renommer les colonnes pour correspondre à l’exemple précédent.

Voici quelques-unes des opérations les plus importantes que nous pouvons effectuer sur les DataFrames :

**Sélection de colonnes**. Nous pouvons sélectionner des colonnes individuelles en écrivant `df['A']` - cette opération renvoie une Series. Nous pouvons également sélectionner un sous-ensemble de colonnes dans un autre DataFrame en écrivant `df[['B','A']]` - cette opération renvoie un autre DataFrame.

**Filtrage** de certaines lignes uniquement, selon des critères. Par exemple, pour ne conserver que les lignes dont la colonne `A` est supérieure à 5, nous pouvons écrire `df[df['A']>5]`.

> **Remarque**: Le filtrage fonctionne de la manière suivante. L’expression `df['A']<5` renvoie une Series booléenne qui indique si l’expression est `True` ou `False` pour chaque élément de la Series d’origine `df['A']`. Lorsqu’une Series booléenne est utilisée comme index, elle renvoie un sous-ensemble des lignes du DataFrame. Il n’est donc pas possible d’utiliser une expression booléenne Python arbitraire : par exemple, écrire `df[df['A']>5 and df['A']<7]` serait incorrect. Il faut plutôt utiliser l’opération spéciale `&` sur les Series booléennes, en écrivant `df[(df['A']>5) & (df['A']<7)]` (*les parenthèses sont importantes ici*).

**Créer de nouvelles colonnes calculées**. Nous pouvons facilement créer de nouvelles colonnes calculées dans notre DataFrame à l’aide d’une expression intuitive comme celle-ci :

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Cet exemple calcule l’écart de A par rapport à sa valeur moyenne. En réalité, nous calculons une Series, puis nous l’affectons à la partie gauche, ce qui crée une autre colonne. Nous ne pouvons donc pas utiliser d’opérations incompatibles avec les Series ; le code ci-dessous est par exemple incorrect :

```python
# Wrong code -> df['ADescr'] = "Low" if df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- Wrong result
``` 

Le dernier exemple, bien que syntaxiquement correct, donne un résultat erroné, car il affecte la longueur de la Series `B` à toutes les valeurs de la colonne, au lieu de la longueur des éléments individuels, comme nous le souhaitions.

Si nous devons calculer des expressions complexes comme celle-ci, nous pouvons utiliser la fonction `apply` . Le dernier exemple peut s’écrire ainsi :

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# or 
df['LenB'] = df['B'].apply(len)
```

Après les opérations ci-dessus, nous obtiendrons le DataFrame suivant :

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | J’      | -4.0 | 1    |
| 1   | 2   | aime   | -3.0 | 4    |
| 2   | 3   | bien     | -2.0 | 2    |
| 3   | 4   | utiliser    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | et    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | beaucoup   | 3.0  | 4    |
| 8   | 9   | vraiment   | 4.0  | 4    |

**Sélectionner des lignes en fonction de leur position numérique** est possible à l’aide de la construction `iloc` . Par exemple, pour sélectionner les 5 premières lignes du DataFrame :

```python
df.iloc[:5]
```

**Regroupement** est souvent utilisé pour obtenir un résultat similaire aux *tableaux croisés dynamiques* dans Excel. Supposons que nous voulions calculer la valeur moyenne de la colonne `A` pour chaque nombre de `LenB`. Nous pouvons alors regrouper notre DataFrame par `LenB`et appeler `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Si nous devons calculer la moyenne et le nombre d’éléments dans le groupe, nous pouvons utiliser une fonction `aggregate` plus complexe :

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Cela produit le tableau suivant :

| LenB | Nombre | Moyenne     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Obtention des données

Nous avons vu comment construire des Series et des DataFrames à partir d’objets Python. Les données peuvent également provenir d’un fichier CSV. Depuis le répertoire de cette leçon, chargez le jeu de données sur le miel fourni avec :

```python
df = pd.read_csv('../../data/honey.csv')
```

Nous verrons d’autres exemples de chargement de données, notamment depuis des sites Web externes, dans la section « Défi ».


### Affichage et visualisation

Un data scientist doit souvent explorer les données ; il est donc important de pouvoir les visualiser. Lorsque le DataFrame est volumineux, nous voulons souvent simplement nous assurer que tout fonctionne correctement en affichant les premières lignes. Pour cela, on peut appeler `df.head()`. Si vous l’exécutez depuis Jupyter Notebook, le DataFrame s’affichera sous une forme tabulaire agréable.

Nous avons également vu l’utilisation de la `plot` fonction pour visualiser certaines colonnes. Bien que `plot` soit très utile pour de nombreuses tâches et prenne en charge différents types de graphiques grâce au `kind=` paramètre, vous pouvez toujours utiliser la bibliothèque `matplotlib` brute pour tracer des graphiques plus complexes. Nous étudierons en détail la visualisation des données dans des leçons distinctes.

Cet aperçu couvre la plupart des concepts importants de Pandas. Cependant, cette bibliothèque est très riche et les possibilités qu’elle offre sont illimitées! Appliquons maintenant ces connaissances à la résolution d’un problème précis.

## 🚀 Défi 1 : analyse de la propagation de la COVID-19

Pour commencer, explorez les **cas de COVID-19 déclarés dans le passé**, à l’aide de l’instantané fourni par Johns Hopkins CSSE, couvrant la période du **22 janvier au 15 juin 2020**. Le [dépôt en amont](https://github.com/CSSEGISandData/COVID-19) a cessé les mises à jour quotidiennes le 10 mars 2023. Il s’agit de nombres de cas déclarés, et non de l’ensemble des infections ni d’une surveillance actuelle. Le notebook affiche la période couverte et lit la table locale des populations ; l’analyse par défaut fonctionne donc hors ligne.

Comme nous souhaitons montrer comment traiter les données, nous vous invitons à ouvrir le fichier [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) et à le lire du début à la fin. Vous pouvez également exécuter les cellules et réaliser les défis que nous avons placés à la fin.

![Propagation de la COVID-19](../../../../translated_images/fr/covidspread.f3d131c4f1d260ab.webp)

> Si vous ne savez pas comment exécuter du code dans Jupyter Notebook, consultez [cet article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Travailler avec des données non structurées

Les données se présentent souvent sous forme de tableaux, mais nous devons parfois traiter des données moins structurées, comme du texte ou des images. Dans ce cas, pour appliquer les techniques de traitement des données vues précédemment, nous devons d’une manière ou d’une autre **extraire des** données structurées. Voici quelques exemples :

* Extraire des mots-clés d’un texte et déterminer leur fréquence d’apparition
* Utiliser des réseaux neuronaux pour extraire des informations sur les objets présents dans une image
* Extraire les dimensions d’une image ou les étiquettes d’objets, tout en vérifiant les autorisations et le degré d’incertitude

## 🚀 Défi 2 : analyse d’articles sur la COVID-19

Entraînez-vous au traitement de texte à partir de huit **résumés fictifs** intégrés au notebook. Ce petit jeu de données de démonstration, sous licence autorisant sa redistribution, rend l’exercice reproductible par défaut sans nécessiter de téléchargement volumineux. Il ne s’agit pas d’un véritable corpus biomédical et il ne permet pas de formuler des recommandations thérapeutiques.

Le parcours facultatif utilisant des données réelles s’appuie sur l’historique du [jeu de données CORD-19](https://github.com/allenai/cord19). Sa publication finale date du **2 juin 2022**, et, selon ses responsables, il contient plus d’un million d’articles indexés. Téléchargez-le `metadata.csv` en suivant les instructions officielles de publication ou depuis Kaggle (une inscription peut être nécessaire), examinez les licences du jeu de données et de chaque article, puis définissez `CORD19_METADATA` comme chemin vers un fichier CSV local. Consignez l’URL source, la date de publication, la taille en octets et l’empreinte SHA-256. L’archive complète finale est indiquée à **18,7 Go**; évitez de télécharger les textes intégraux simplement pour obtenir les métadonnées. Aucun téléchargement externe n’a lieu automatiquement.

Les deux parcours nécessitent les colonnes `abstract` et `publish_time` . Les résumés manquants sont remplacés par du texte vide ; les dates impossibles à analyser sont signalées et exclues des analyses chronologiques, mais pas de tous les décomptes de termes. Le notebook compte les occurrences de mots entiers et produit une matrice de cooccurrence **de 11 × 7 à valeurs non négatives**. . La co-mention ne prouve pas qu’un médicament traite une maladie ; la négation, le biais de publication et l’évolution du volume de publications sont importants. Les décomptes de janvier ne sont pas supprimés pour rendre les graphiques plus lisses.

Ouvrez le fichier [`notebook-papers.ipynb`](notebook-papers.ipynb) et lisez-le du début à la fin. Vous pouvez également exécuter les cellules et réaliser les défis que nous avons placés à la fin.

![Traitements médicaux de la COVID-19](../../../../translated_images/fr/covidtreat.b2ba59f57ca45fbc.webp)

## Traitement des données d’image

Des modèles d’IA très puissants ont été développés récemment et permettent de comprendre les images. De nombreuses tâches peuvent être résolues à l’aide de réseaux neuronaux préentraînés ou de services cloud. En voici quelques exemples :

* **Classification d’images** attribue une image à une catégorie prédéfinie.
* **Détection d’objets** localise les objets et prédit leur catégorie.
* **Détection de visages** localise les visages ; elle est différente de l’identification d’une personne et ne permet pas de déterminer ses émotions, son identité de genre ou son âge.

Il s’agit de notions facultatives, et non d’une obligation de configurer un service cloud. Les leçons de [vision par ordinateur d’AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) proposent un complément conceptuel. Pour les exercices cloud ultérieurs, ce cours conserve la science des données classique et Azure Machine Learning.

**Note sur le service (révisée en décembre 2026):** La documentation des attributs de Face API [indique](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) que les fonctionnalités liées aux émotions et au genre ont été retirées et que celles concernant l’âge sont limitées. Ne suivez pas d’anciens ateliers qui promettent des inférences sans restriction. Consultez la [présentation actuelle](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) et la [politique d’accès restreint](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) avant d’envisager un service biométrique. Les fonctionnalités de reconnaissance sont soumises à des critères d’admissibilité et à une approbation. Obtenez le consentement approprié, limitez la durée de conservation et évitez de déduire l’état intérieur des personnes à partir de leur apparence.

## Conclusion

Que vous disposiez déjà de données structurées ou non structurées, Python vous permet d’effectuer toutes les étapes liées au traitement et à la compréhension des données. C’est probablement la méthode de traitement des données la plus flexible, ce qui explique pourquoi la majorité des data scientists utilisent Python comme outil principal. Si vous prenez votre parcours en science des données au sérieux, il est sans doute judicieux d’approfondir votre maîtrise de Python.!

## [Quiz de fin de leçon](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Révision et autoformation

**Livres**

* [Wes McKinney. Python pour l’analyse des données : manipulation des données avec Pandas, NumPy et IPython](https://www.amazon.com/gp/product/1491957662)

**Ressources en ligne**

* Officiel [Pandas en 10 minutes](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutoriel
* [Documentation sur la visualisation avec Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML for Beginners : préparation des données pour la régression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) relie ces tableaux et graphiques à la prédiction classique ; il s’agit d’un complément et non d’un remplacement de cette leçon.

### Configuration et résultats de référence

Suivez le guide d’installation à la racine du dépôt [et installez les dépendances, puis exécutez les notebooks Python depuis le répertoire de cette leçon. Aucun notebook n’installe de paquets. L’exemple de regroupement de base sélectionne explicitement les colonnes numériques](../../INSTALLATION.md) et les exigences, puis exécutez les notebooks Python depuis le répertoire de cette leçon. Aucun notebook n’installe de paquets. L’exemple de regroupement de base sélectionne explicitement les colonnes numériques `A` et `DivA` colonnes explicitement ; la somme des effectifs des groupes est de neuf. `ME` est la fréquence de rééchantillonnage en fin de mois. Les parcours sur la COVID-19 et les articles synthétiques ne nécessitent aucune connexion réseau.

Le notebook R facultatif [utilise un noyau R et les paquets](R/notebook.ipynb) ainsi que les paquets `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`et `repr` . Exécutez-le depuis `R`; il utilise des données générées et n’a pas été validé par une exécution Python. Installez les dépendances R en dehors du notebook en suivant les instructions de votre environnement R.

Une fois `Rscript` et ces six paquets disponibles, exécutez depuis la racine du dépôt cette procédure de validation sans installation :

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Le lanceur utilise uniquement la bibliothèque standard de Python pour extraire chaque cellule de code R sans la modifier, puis exécute `Rscript --vanilla` en utilisant le répertoire de ce notebook comme `R` répertoire de travail. Il vérifie les dates des années bissextiles, les 52 ajouts de dimanches, le traitement des valeurs manquantes, les moyennes mensuelles et les moyennes des groupes/et des décomptes, ainsi que cinq graphiques PDF d’une page. Les expressions ggplot visibles sont explicitement affichées, conformément au comportement d’affichage des notebooks. Le programme ne complète jamais les exercices, n’installe aucun paquet et ne modifie pas le notebook.

Les fichiers générés sont stockés dans un répertoire unique sous `2-Working-With-Data/tests/artifacts`; utilisez `--output-dir <directory>` pour choisir une autre racine de stockage. Si R ou des paquets sont manquants, le résultat est **BLOQUÉ** et le code de sortie est non nul ; il ne s’agit pas d’une réussite. L’exécution est limitée à 180 secondes. Les tests structurels peuvent être exécutés sans R à l’aide de `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, mais ils ne **permettent pas** de confirmer que les exemples R s’exécutent correctement.

**Apprendre Python**

* [Apprenez Python de manière ludique avec Turtle Graphics et les fractales](https://github.com/shwars/pycourse)
* [Faites vos premiers pas avec Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Parcours d’apprentissage sur [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Devoir

[Réalisez une étude plus approfondie des données des défis ci-dessus](assignment.md)

## Remerciements

Cette leçon a été rédigée avec ♥️ par [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->