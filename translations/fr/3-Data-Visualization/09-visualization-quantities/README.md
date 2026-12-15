# Visualisation des quantités

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisation des quantités - _Croquis-notes de [@nitya](https://twitter.com/nitya)_ |

Dans cette leçon, vous utiliserez Python pour comparer des mesures et compter des catégories dans un jeu de données sur les espèces d’oiseaux du Minnesota. Chacune des 443 lignes décrit une espèce, et non un oiseau individuel ou le résultat d’un recensement de population. Vous examinerez également les mesures suspectes au lieu de supposer que les données préparées sont exemptes d’erreurs.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observer l’envergure avec Matplotlib

Une excellente bibliothèque permettant de créer des graphiques simples ou sophistiqués de toutes sortes est [Matplotlib](https://matplotlib.org/stable/index.html). De manière générale, le processus de représentation graphique des données à l’aide de ces bibliothèques consiste à repérer les parties de votre dataframe que vous souhaitez cibler, à effectuer les transformations nécessaires sur ces données, à attribuer les valeurs aux axes x et y, à choisir le type de graphique à afficher, puis à afficher le graphique. Matplotlib propose une grande variété de visualisations, mais dans cette leçon, concentrons-nous sur celles qui conviennent le mieux à la visualisation des quantités : les graphiques linéaires, les nuages de points et les diagrammes en barres.

> ✅ Choisissez le graphique le mieux adapté à la structure de vos données et au récit que vous souhaitez présenter. 
>
> - Pour analyser les tendances au fil du temps : graphique linéaire
> - Pour comparer les valeurs de catégories : diagramme en barres ou en colonnes
> - Pour montrer comment les parties se rapportent à un tout : diagramme circulaire
> - Pour représenter une distribution numérique : histogramme ou boîte à moustaches
> - Pour montrer les relations entre deux mesures : nuage de points

Si vous disposez d’un jeu de données et souhaitez savoir quelle quantité d’un élément donné y figure, l’une des premières tâches consiste à examiner ses valeurs. 

✅ Il existe de très bonnes « antisèches » pour Matplotlib [ici](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Créer un graphique linéaire des valeurs d’envergure des oiseaux

Ouvrez le `notebook.ipynb` fichier à la racine de ce dossier de leçon et ajoutez une cellule.

> Remarque : les données sont stockées à la racine de ce dépôt, dans le `/data` dossier.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Ces données combinent du texte et des nombres :


|      | Nom                         | Nom scientifique         | Catégorie              | Ordre        | Famille   | Genre       | Statut de conservation | Longueur minimale | Longueur maximale | Masse corporelle minimale | Masse corporelle maximale | Envergure minimale | Envergure maximale |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Traçons les valeurs d’envergure maximale. Cette première ligne relie les lignes dans l’ordre où elles apparaissent dans le jeu de données, et non dans l’ordre chronologique : les segments de liaison illustrent la représentation graphique, ils ne montrent pas une tendance. Les longueurs et les envergures sont exprimées en centimètres (cm), et la masse corporelle en grammes (g), les valeurs suspectes étant examinées ci-dessous.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Envergure maximale](../../../../translated_images/fr/max-wingspan-02.e79fd847b2640b89.webp)

Qu’est-ce qui vous saute immédiatement aux yeux ? Il semble y avoir au moins une valeur aberrante : cette envergure est impressionnante! Une envergure de 2 300 centimètres équivaut à 23 mètres : des ptérodactyles parcourent-ils le Minnesota ? Examinons cela.

Vous pourriez trier les mesures dans Excel pour repérer ces valeurs inhabituelles. Ici, poursuivez l’examen directement dans le graphique ; ne les corrigez pas sans avoir vérifié la source et les unités.

Ajoutez des étiquettes à l’axe des x pour indiquer de quels oiseaux il s’agit :

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![envergure avec étiquettes](../../../../translated_images/fr/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Même en faisant pivoter les étiquettes de 45 degrés, elles sont trop nombreuses pour être lisibles. Essayons une autre stratégie : n’étiquetons que les valeurs aberrantes et plaçons les étiquettes dans le graphique. Vous pouvez utiliser un nuage de points pour disposer de plus d’espace pour les étiquettes :

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Que se passe-t-il ici ? Vous avez utilisé `tick_params` pour masquer les étiquettes du bas, puis créé une boucle sur le jeu de données des oiseaux. En traçant le graphique avec de petits points bleus ronds à l’aide de `bo`, vous avez recherché les oiseaux dont l’envergure maximale dépasse 500 et, le cas échéant, affiché leur étiquette à côté du point. Vous avez légèrement décalé les étiquettes sur l’axe des y (`y * (1 - 0.05)`) et utilisé le nom de l’oiseau comme étiquette.

Qu’avez-vous découvert ?

![valeurs aberrantes](../../../../translated_images/fr/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrer vos données

Le Pygargue à tête blanche et le Faucon des prairies présentent des envergures enregistrées inhabituellement grandes. Une **valeur aberrante** est une valeur très éloignée de la plupart des autres ; elle peut être due à une différence d’unités, à une erreur de saisie ou à une observation authentique. Le graphique à lui seul ne permet pas de le déterminer. À titre de comparaison, tracez un graphique en omettant temporairement ces deux espèces :

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Ce graphique exclut temporairement deux envergures suspectes ; il ne modifie pas `birds`. Vérifiez les unités auprès de la source avant de corriger les mesures. Conservez toutes les espèces pour les décomptes et les longueurs, qui ne dépendent pas de ces envergures.

![nuage de points des envergures](../../../../translated_images/fr/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Maintenant que les envergures restantes sont plus faciles à comparer, revenez au jeu de données complet pour examiner d’autres questions.

Les graphiques linéaires et les nuages de points permettent d’afficher des informations sur les valeurs des données et leur distribution, mais nous voulons nous intéresser aux valeurs inhérentes à ce jeu de données. Vous pourriez créer des visualisations pour répondre aux questions suivantes sur les quantités :

> - Combien d’espèces répertoriées appartiennent à chaque catégorie d’oiseaux ?
> - Combien d’espèces répertoriées ont chaque statut de conservation enregistré ?
> - Combien d’espèces répertoriées appartiennent à chaque genre ou ordre (groupes de classification biologique)?

## Explorer les diagrammes en barres

Les diagrammes en barres sont pratiques pour représenter des regroupements de données. Explorons les catégories d’oiseaux présentes dans ce jeu de données pour voir laquelle est la plus fréquente en nombre d’espèces.

Dans le fichier de notebook, créez un diagramme en barres simple.

✅ Utilisez les 443 enregistrements d’espèces pour compter les catégories. Une envergure suspecte ne remet pas en cause la catégorie d’une espèce.

Choisissez une quantité exprimée dans une unité claire. Comptez les espèces dans chaque catégorie au lieu d’empiler des longueurs et des masses, qui ne peuvent pas être additionnées de manière pertinente :

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

De nombreux noms de catégories encombrent l’axe horizontal. Orientez les barres à l’horizontale afin de rendre les étiquettes plus lisibles, sans modifier les décomptes.

✅ Remarquez que vous utilisez Pandas pour gérer les données, puis Matplotlib pour créer le graphique.

Comme il y a de nombreuses catégories, placez leurs étiquettes sur l’axe vertical et utilisez des barres horizontales :

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![catégories et longueurs](../../../../translated_images/fr/category-counts-02.0b9a0a4de42275ae.webp)

La catégorie Ducks/Geese/Waterfowl compte le plus grand nombre d’espèces répertoriées : 45. Cela ne signifie pas qu’elle compte le plus grand nombre d’oiseaux individuels dans le Minnesota ; le jeu de données ne mesure pas l’abondance. Présentez les décomptes par catégorie dans un tableau à côté du graphique afin que les lecteurs puissent retrouver les valeurs exactes sans se fier à l’image.

✅ Essayez d’autres décomptes avec ce jeu de données. Quelque chose vous surprend-il ?

## Comparer des données

Vous pouvez essayer différentes comparaisons de données regroupées en créant de nouveaux axes. Comparez la longueur maximale des oiseaux selon leur catégorie :

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![comparaison de données](../../../../translated_images/fr/category-length-02.7304bf519375c980.webp)

Comparez les valeurs à ce que vous savez de ces oiseaux, mais vérifiez le tableau avant d’accepter le résultat. Un graphique d’apparence plausible ne prouve pas que les mesures sous-jacentes sont exactes.

Vous pouvez créer des visualisations de diagrammes en barres plus intéressantes en superposant les données. Superposons la longueur minimale et la longueur maximale pour une catégorie d’oiseaux donnée :

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Chaque catégorie comporte une barre correspondant à la longueur maximale la plus élevée et une autre correspondant à la longueur minimale la plus faible. Ces extrêmes peuvent provenir d’espèces différentes ; l’écart ne représente donc pas l’amplitude de croissance d’un oiseau individuel. Les images historiques montrent des versions antérieures ; utilisez l’agrégation explicite et la légende du code actuel.

![valeurs superposées](../../../../translated_images/fr/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Défi

Ce jeu de données sur les oiseaux regorge d’informations sur différents types d’oiseaux présents dans un écosystème particulier. Faites des recherches sur Internet pour trouver d’autres jeux de données consacrés aux oiseaux. Entraînez-vous à créer des graphiques et des diagrammes à partir de ces données afin de découvrir des faits que vous ne connaissiez pas.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Révision et étude autonome

Cette première leçon vous a apporté des informations sur l’utilisation de Matplotlib pour visualiser des quantités. Renseignez-vous sur d’autres façons d’utiliser des jeux de données à des fins de visualisation. [Plotly](https://github.com/plotly/plotly.py) est une bibliothèque que nous n’aborderons pas dans ces leçons ; découvrez donc ce qu’elle peut offrir.

## Devoir

[Lignes, nuages de points et barres](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->