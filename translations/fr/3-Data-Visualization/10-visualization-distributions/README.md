# Visualisation des distributions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisation des distributions — _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

Dans la leçon précédente, vous avez étudié des valeurs suspectes d’envergure et comparé les catégories d’oiseaux selon leur longueur. Ici, vous allez explorer la distribution des mesures pour les espèces répertoriées. Une valeur suspecte mérite d’être examinée ; une valeur aberrante n’est pas automatiquement une erreur.

## [Quiz avant la leçon](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explorer le jeu de données sur les oiseaux

Une autre façon d’approfondir l’analyse consiste à examiner la distribution des données, c’est-à-dire la façon dont elles sont réparties le long d’un axe. Vous pourriez, par exemple, vouloir connaître la distribution générale, pour ce jeu de données, de l’envergure maximale ou de la masse corporelle maximale des oiseaux du Minnesota. 

Découvrons quelques caractéristiques des distributions des données de ce jeu. Dans le fichier _notebook.ipynb_ à la racine du dossier de cette leçon, importez Pandas, Matplotlib et vos données :

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Nom                         | Nom scientifique         | Catégorie              | Ordre        | Famille   | Genre       | Statut de conservation | Longueur minimale | Longueur maximale | Masse corporelle minimale | Masse corporelle maximale | Envergure minimale | Envergure maximale |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Dendrocygne à ventre noir | Dendrocygna autumnalis | Canards/Oies/Oiseaux aquatiques | Ansériformes | Anatidés | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Dendrocygne fauve       | Dendrocygna bicolor    | Canards/Oies/Oiseaux aquatiques | Ansériformes | Anatidés | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Oie des neiges                   | Anser caerulescens     | Canards/Oies/Oiseaux aquatiques | Ansériformes | Anatidés | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Oie de Ross                 | Anser rossii           | Canards/Oies/Oiseaux aquatiques | Ansériformes | Anatidés | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Oie rieuse  | Anser albifrons        | Canards/Oies/Oiseaux aquatiques | Ansériformes | Anatidés | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


En général, vous pouvez rapidement observer la répartition des données à l’aide d’un nuage de points, comme dans la leçon précédente :

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![longueur maximale par ordre](../../../../translated_images/fr/scatter-wb.9d98b0ed7f0388af.webp)

Chaque point représente la longueur maximale d’une espèce, en centimètres, regroupée par ordre biologique. Pour voir combien d’espèces se trouvent dans chaque intervalle de mesure, utilisez un histogramme.

## Travailler avec des histogrammes

Un **histogramme** répartit les valeurs numériques dans des intervalles appelés **classes**, puis compte les observations dans chaque intervalle. Contrairement à un diagramme en barres représentant des catégories nommées, son axe horizontal suit une échelle numérique. Ici, `kind='hist'` trace un histogramme de la masse corporelle maximale ; chaque barre compte une espèce, et non un oiseau individuel.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution sur l’ensemble du jeu de données](../../../../translated_images/fr/dist1-wb.0d0cac82e2974fbb.webp)

La masse corporelle maximale de la plupart des espèces répertoriées est inférieure à 2 000 g. Essayez 30 classes au lieu de 10 pour voir davantage de détails. Le choix des classes modifie l’affichage, pas les observations sous-jacentes :

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution sur l’ensemble du jeu de données avec un paramètre de classes plus élevé](../../../../translated_images/fr/dist2-wb.2c0a7a3499b2fbf5.webp)

La distribution complète est **asymétrique à droite**: la plupart des observations se situent dans les valeurs basses, avec une longue queue vers les masses plus élevées. Pour étudier les espèces de petite taille, sélectionnez-en un sous-ensemble — mais décrivez clairement le filtre, car le nouveau graphique ne représente plus toutes les espèces.

Sélectionnez les espèces dont la masse corporelle maximale est supérieure à 1 g et inférieure à 60 g, et utilisez 40 classes :

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histogramme filtré](../../../../translated_images/fr/dist3-wb.64b88db7f9780200.webp)

✅ Pour revenir à la distribution complète, tracez `birds['MaxBodyMass']` au lieu de `filteredBirds['MaxBodyMass']`. Sélectionner une colonne et filtrer des lignes sont deux opérations différentes.

L’histogramme permet aussi d’essayer quelques améliorations intéressantes concernant les couleurs et les étiquettes :

Un **histogramme 2D** répartit deux axes numériques en classes rectangulaires. La couleur de chaque rectangle indique combien d’observations se trouvent dans la paire d’intervalles correspondante. Comparez la masse corporelle maximale en grammes à la longueur maximale en centimètres :

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

La barre de couleurs indique le nombre d’espèces, et non l’intensité d’une corrélation. Observez où se concentrent les données, puis vérifiez si une relation apparente persiste avec différents choix de classes.

![graphique 2D](../../../../translated_images/fr/2D-wb.ae22fdd33936507a.webp)

Par défaut, les histogrammes conviennent bien aux données numériques. Que faire si vous devez examiner des distributions selon des données textuelles ? 

## Explorer les distributions du jeu de données à l’aide de données textuelles 

Ce jeu de données contient également des informations utiles sur la catégorie de l’oiseau, son genre, son espèce et sa famille, ainsi que son statut de conservation. Examinons ces informations sur la conservation. Quelle est la distribution des oiseaux selon leur statut de conservation ?

> ✅ Dans le jeu de données, plusieurs sigles servent à décrire le statut de conservation. Ces sigles proviennent des [Catégories de la Liste rouge de l’UICN](https://www.iucnredlist.org/), une organisation qui répertorie le statut des espèces.
> 
> - CR : en danger critique
> - EN : en danger
> - EX : éteint
> - LC : préoccupation mineure
> - NT : quasi menacé
> - VU : vulnérable

Regroupez les envergures minimales numériques selon le statut de conservation. Utilisez les mêmes limites de classes pour chaque groupe afin que les nombres soient comparables. Ici, nous **empilons** les effectifs : la hauteur totale représente le nombre d’espèces dans cette classe. À l’inverse, une représentation **superposée**, dessine des barres transparentes les unes sur les autres sans additionner leurs hauteurs. L’axe des y indique un effectif, et non une envergure ou une masse.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![envergure et statut de conservation regroupés](../../../../translated_images/fr/histogram-conservation-wb.3c40450eb072c14d.webp)

L’échantillon filtré comprend 179 espèces LC, 10 NT, 3 VU et 1 EN ; il ne contient aucune observation EX ou CR. Les effectifs bruts reflètent donc principalement le groupe LC, et ne prouvent pas que l’envergure prédit le statut de conservation. Comparez les proportions ou appliquez d’autres filtres avant de tirer une conclusion. L’illustration historique ci-dessus précède la version empilée à classes communes ; votre graphique actuel doit comporter les étiquettes et les effectifs indiqués dans le code.

## Graphiques de densité

Une **estimation de densité par noyau (KDE)** trace une estimation lissée d’une distribution numérique. Son axe vertical représente une densité de probabilité, et non un effectif : l’aire sous une courbe normalisée vaut 1. Cela n’a rien à voir avec la densité de population des oiseaux, qui nécessiterait le nombre d’oiseaux individuels par unité de surface.

Pour travailler avec des graphiques de densité, familiarisez-vous avec une nouvelle bibliothèque de visualisation, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Après avoir chargé Seaborn, essayez un graphique de densité simple :

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Graphique de densité](../../../../translated_images/fr/density1.8801043bd4af2567.webp)

La courbe résume les mêmes valeurs d’envergure minimale que l’histogramme, mais sa hauteur n’est pas directement comparable à celle d’une barre d’effectif. Comme l’explique la [documentation de Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , le lissage peut masquer une structure ou dépasser les limites valides. Des observations inhabituelles sont une raison d’examiner les données, pas de les supprimer automatiquement.

Estimons maintenant la distribution de la masse corporelle maximale. Cette estimation de densité est calculée à partir des observations d’origine ; elle ne lisse pas les hauteurs d’un histogramme existant :

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![courbe de masse corporelle plus lisse](../../../../translated_images/fr/density2.8e7647257060ff54.webp)

La **largeur de bande** contrôle le lissage. Une valeur plus petite `bw_adjust` révèle davantage de variations locales ; une valeur plus grande lisse davantage. Aucun de ces réglages n’est automatiquement plus précis :

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![courbe de masse corporelle moins lisse](../../../../translated_images/fr/density3.84ae27da82f31e6b.webp)

✅ Consultez les paramètres disponibles pour ce type de graphique et faites des essais!

Comparez les distributions de masse corporelle selon l’ordre biologique. Avec `common_norm=False`, l’aire sous la courbe de chaque groupe vaut 1 ; vous comparez donc les formes plutôt que la taille des groupes. Conservez un tableau des effectifs à côté du graphique pour indiquer la quantité de données sur laquelle repose chaque courbe :

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![masse corporelle par ordre](../../../../translated_images/fr/density4.e9d6c033f15c500f.webp)

Vous pouvez aussi comparer deux variables. Une estimation de densité par noyau (KDE) nécessite suffisamment d’observations variables. Affichez toutes les espèces sous forme de points, mais estimez la densité uniquement pour les groupes ayant au moins cinq observations et une covariance non singulière (une variation dans les deux directions). Cette précaution pédagogique ne garantit pas la fiabilité statistique.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![plusieurs densités superposées](../../../../translated_images/fr/multi.56548caa9eae8d0f.webp)

Les trois observations vulnérables et l’unique observation en danger restent visibles sous forme de points, plutôt que sous forme de contours de densité peu fiables. Vérifiez si un échantillon plus important permettrait de confirmer le regroupement apparent avant de l’interpréter.

## 🚀 Défi

Trouvez des exemples d’histogrammes utilisés dans un autre domaine. Quelle mesure est représentée, que compte chaque classe et comment la largeur des classes influence-t-elle l’interprétation ? Un graphique plus complexe n’est pas automatiquement plus utile.

## [Quiz après la leçon](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Révision et étude autonome

Dans cette leçon, vous avez utilisé Matplotlib et commencé à travailler avec Seaborn pour créer des graphiques plus élaborés. Renseignez-vous sur `kdeplot` dans Seaborn, une « courbe de densité de probabilité continue dans une ou plusieurs dimensions ». Parcourez [la documentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) pour comprendre son fonctionnement.

## Devoir

[Mettez vos compétences en pratique](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->