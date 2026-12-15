# Visualiser les proportions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualiser les proportions - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

Dans cette leçon, vous allez visualiser les **proportions**: effectifs des catégories divisés par le nombre total d’observations. Le jeu de données de champignons Agaricus/Lepiota contient 8 124 échantillons hypothétiques répartis sur 23 colonnes. Le nombre de lignes ne correspond pas au nombre d’espèces distinctes et ne constitue pas une estimation de leur abondance dans la nature.

Ces échantillons servent à apprendre l’analyse de données, et non à déterminer si un vrai champignon peut être consommé sans danger. Vous allez comparer trois façons de représenter les parties d’un tout :

- Diagrammes circulaires 🥧
- Diagrammes en anneau 🍩
- Diagrammes en gaufre 🧇

> 💡 Utilisez les exemples Matplotlib et PyWaffle de cette leçon pour explorer le jeu de données sur les champignons. Le dépôt de Microsoft [Charticulator](https://github.com/microsoft/charticulator) est archivé ; ses tutoriels historiques ne constituent pas un parcours d’apprentissage requis ni maintenu.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Faisons connaissance avec les champignons 🍄

Les champignons sont très intéressants. Importons un jeu de données pour les étudier :

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Un tableau s’affiche avec des données intéressantes à analyser :


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Les colonnes décrivent des catégories sous forme de texte. Pour représenter les proportions, comptez les lignes de chaque catégorie ; il n’est pas nécessaire d’attribuer des nombres arbitraires aux noms de catégories. Dans l’environnement pédagogique pandas 2.3 du cours, ces colonnes de texte utilisent le `object` dtype (type de données):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Le résultat est :

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Les versions plus récentes de pandas peuvent plutôt déduire un dtype chaîne dédié ; la liste ci-dessus peut donc différer. La conversion facultative suivante modifie les colonnes de texte détectées pour leur attribuer le `category` dtype ; les étapes de comptage fonctionnent aussi bien avec des colonnes de texte qu’avec des colonnes catégorielles.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` est un nouveau résumé regroupé par classe comestible ou/vénéneuse ; les lignes d’origine dans `mushrooms` restent disponibles. `count()` compte les valeurs non manquantes de chaque colonne. Ici, ces nombres sont identiques, car les colonnes utilisées pour ces graphiques ne contiennent aucune valeur manquante.


| Classe | Nombre d’échantillons | Part des 8 124 échantillons |
| --- | ---: | ---: |
| Comestible | 4,208 | 51.8% |
| Vénéneux | 3,916 | 48.2% |

Ce tableau compact résume les nombres utilisés ci-dessous. La colonne source `population` contient des libellés de catégorie tels que « Scattered » ; `edibleclass['population']` contient le **nombre d’entrées non manquantes**, et non une population mesurée de champignons.

Si vous suivez l’ordre présenté dans ce tableau pour créer les libellés de catégorie de classe, vous pouvez créer un diagramme circulaire :

## Diagrammes circulaires!

Un **diagramme circulaire** divise un cercle en secteurs proportionnels aux effectifs. Utilisez des catégories mutuellement exclusives qui, ensemble, constituent le tout indiqué. Gardez un tableau des effectifs à côté du graphique afin que les lecteurs n’aient pas à estimer les valeurs à partir des angles des secteurs.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Et voilà, un diagramme circulaire qui montre les proportions de ces données selon ces deux classes de champignons. Il est particulièrement important de respecter l’ordre des libellés ici ; veillez donc à vérifier l’ordre dans lequel le tableau des libellés est créé!

![diagramme circulaire](../../../../translated_images/fr/pie1-wb.e201f2fcc3354131.webp)

## Diagrammes en anneau!

Le diagramme en anneau est une variante un peu plus intéressante sur le plan visuel du diagramme circulaire : il s’agit d’un diagramme circulaire avec un trou au milieu. Observons nos données avec cette méthode.

Examinez les différents habitats où poussent les champignons :

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Ici, vous regroupez vos données par habitat. Il y en a 7, utilisez-les donc comme libellés de votre diagramme en anneau :

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![diagramme en anneau](../../../../translated_images/fr/donut-wb.be3c12a22712302b.webp)

Ce code ajoute un cercle blanc au centre du diagramme circulaire. Modifiez `0.40` pour ajuster le rayon du trou, et non les proportions sous-jacentes. Pour sept catégories, un graphique à barres horizontal avec libellés est souvent plus facile à comparer que des secteurs.

Il existe plusieurs façons de modifier les diagrammes en anneau, notamment pour changer les libellés. Ceux-ci peuvent en particulier être mis en évidence pour faciliter la lecture. Pour en savoir plus, consultez la [documentation](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Maintenant que vous savez regrouper vos données et les représenter sous forme de diagramme circulaire ou en anneau, vous pouvez explorer d’autres types de graphiques. Essayez un diagramme en gaufre, une autre façon d’explorer les quantités.

## Diagrammes en gaufre!

Un diagramme en « gaufre » représente les proportions sous forme de grille de carrés. Utilisez [PyWaffle](https://pywaffle.readthedocs.io/) depuis l’ [environnement partagé du cours](../../INSTALLATION.md); préparez-le avant d’ouvrir le notebook au lieu d’installer des paquets dans les cellules d’analyse.

Sélectionnez un segment de vos données à regrouper :

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Créez un diagramme en gaufre en créant des libellés, puis en regroupant vos données :

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Chacune des 1 000 cases représente environ 0,1 % des observations. L’arrondi à l’entier inférieur des quotas exacts, puis l’attribution des cases restantes aux plus grands restes fractionnaires, permet d’obtenir exactement 1 000 cases au total ; chaque catégorie diffère de sa part exacte de moins d’une case. Les libellés et les couleurs suivent le même index de catégorie, ce qui évite qu’ils puissent diverger sans qu’on s’en aperçoive. Ces échantillons hypothétiques servent à l’analyse, et ne doivent jamais guider la décision de consommer ou non un champignon.

![diagramme en gaufre](../../../../translated_images/fr/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle prend également en charge les icônes des ressources Font Awesome incluses ; les icônes disponibles dépendent de la version installée. Si vous utilisez des icônes, veillez à ce qu’elles soient de taille uniforme et indiquez les effectifs ou les pourcentages sous forme de texte, plutôt que de vous fier uniquement aux couleurs.

Vous avez découvert trois façons de représenter les parties d’un tout. Avant d’en choisir une, vérifiez que les catégories ne se chevauchent pas et que leurs effectifs totalisent bien le nombre indiqué. Gardez les effectifs exacts à disposition et utilisez un graphique à barres lorsque les comparaisons précises importent davantage qu’une représentation des parties d’un tout.

## 🚀 Défi

Utilisez Matplotlib pour comparer les mêmes effectifs par catégorie dans un diagramme circulaire et un graphique à barres. Gardez des libellés et des couleurs cohérents, puis expliquez quel graphique permet de comparer plus facilement les petites différences.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Révision et étude autonome

Il n’est pas toujours évident de savoir quand utiliser un diagramme circulaire, en anneau ou en gaufre. Voici quelques articles à lire sur le sujet :

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Faites des recherches pour en savoir plus sur ce choix délicat.

## Devoir

[Essayez dans Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->