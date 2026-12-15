# Visualiser les proportions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualiser les proportions - _Croquis-note par [@nitya](https://twitter.com/nitya)_ |

Dans cette leçon, vous allez visualiser les **proportions**: effectifs des catégories divisés par le nombre total d’observations. Le jeu de données sur les champignons Agaricus/Lepiota contient 8 124 échantillons hypothétiques répartis sur 23 colonnes. Le nombre de lignes ne correspond ni au nombre d’espèces distinctes ni à une estimation de leur abondance dans la nature.

Ces échantillons servent à apprendre l’analyse de données, et non à déterminer si un vrai champignon peut être consommé sans danger. Vous comparerez trois façons de représenter les parties d’un tout :

- Diagrammes circulaires 🥧
- Diagrammes en anneau 🍩
- Diagrammes en gaufre 🧇

> 💡 Utilisez les exemples ggplot2 de cette leçon pour explorer le jeu de données sur les champignons. Le dépôt [Charticulator](https://github.com/microsoft/charticulator) est archivé ; ses tutoriels historiques ne constituent pas un parcours d’apprentissage requis ou maintenu.

## [Quiz avant la leçon](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Familiarisez-vous avec les champignons 🍄

Démarrez R dans le répertoire de cette leçon avec `ggplot2` et `dplyr` déjà installé ; consultez le [guide d’installation et de validation de R](../README.md). Ces échantillons hypothétiques de champignons servent à apprendre l’analyse, pas à identifier des champignons ni à déterminer s’ils sont comestibles sans danger. Importons-les :

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Un tableau s’affiche, rempli de données intéressantes à analyser :


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Les colonnes décrivent des catégories à l’aide de texte. Pour représenter les proportions, comptez les lignes de chaque catégorie ; il n’est pas nécessaire d’attribuer des nombres arbitraires aux noms des catégories. `names()` répertorie les noms des colonnes, et non leurs types de données. Par défaut, `read.csv()` remplace les traits d’union des noms de colonnes par des points, d’où l’utilisation de `cap.color` plutôt que de `cap-color`:

```r
names(mushrooms)
```

Le résultat est :

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Regroupez les lignes par la colonne `class` , puis utilisez `n()` pour compter les échantillons de chaque groupe :

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Affichez le nouveau résumé `grouped`; les lignes d’origine dans `mushrooms` restent disponibles :

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Si vous suivez l’ordre présenté dans ce tableau pour créer les étiquettes des catégories, vous pouvez réaliser un diagramme circulaire. 

## Diagrammes circulaires!

Un **diagramme circulaire** divise un cercle en secteurs proportionnels aux effectifs. Les deux classes forment un tout de 8 124 échantillons : 51,8 % sont comestibles et 48,2 % sont vénéneux. Gardez le tableau à côté du graphique afin que les lecteurs n’aient pas à estimer les valeurs à partir des angles des secteurs.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Et voilà un diagramme circulaire montrant les proportions de ces données selon les deux classes de champignons. Il est très important de respecter l’ordre des étiquettes, surtout ici ; pensez donc à vérifier l’ordre dans lequel le tableau des étiquettes est construit!

![diagramme circulaire](../../../../../translated_images/fr/pie1-wb.685df063673751f4.webp)

## Diagrammes en anneau!

Une variante du diagramme circulaire un peu plus intéressante visuellement est le diagramme en anneau, qui comporte un trou au milieu. Observons nos données avec cette méthode.

Examinons les différents habitats où poussent les champignons :

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Le résultat est :

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Ici, vous regroupez les données par habitat. Il y en a 7 dans la liste ; utilisez-les comme étiquettes pour votre diagramme en anneau :

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![diagramme en anneau](../../../../../translated_images/fr/donut-wb.34e6fb275da9d834.webp)

Ce code utilise uniquement ggplot2 : une colonne empilée devient un anneau en coordonnées polaires. Les étiquettes proviennent de la même colonne habitat que les effectifs.

Pour sept catégories, un diagramme à barres horizontal avec étiquettes est souvent plus facile à comparer que des secteurs. Gardez le tableau des effectifs par habitat à côté de l’un ou l’autre graphique afin que les valeurs restent accessibles sans dépendre des couleurs.

Maintenant que vous savez regrouper vos données, puis les représenter sous forme de diagramme circulaire ou en anneau, vous pouvez explorer d’autres types de graphiques. Essayez un diagramme en gaufre, une autre façon de représenter les quantités.

## Diagrammes en gaufre!

Un diagramme en gaufre représente les proportions sous la forme d’une grille de carrés. Nous pouvons le créer avec ggplot2, déjà chargé, sans installer un autre package pendant l’analyse.

Sélectionnez un segment de vos données à regrouper :

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Créez un diagramme en gaufre en définissant des étiquettes, puis en regroupant vos données :

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

La méthode des plus grands restes commence par attribuer des tuiles entières, puis distribue les tuiles restantes aux fractions les plus grandes. Les 1 000 tuiles totalisent 100 % ; l’écart entre chaque catégorie et sa proportion exacte est inférieur à une tuile. Les noms des couleurs correspondent aux catégories, et non à un ordre de tri présumé.

![diagramme en gaufre](../../../../../translated_images/fr/waffle.aaa75c5337735a6e.webp)

Vous avez pratiqué trois façons de représenter les parties d’un tout. Avant d’en choisir une, vérifiez que les catégories ne se chevauchent pas et que leurs effectifs correspondent au total indiqué. Gardez les effectifs exacts à disposition et utilisez un diagramme à barres lorsque les comparaisons précises importent davantage qu’une représentation des parties d’un tout.

## 🚀 Défi

Utilisez ggplot2 pour comparer les effectifs des mêmes catégories dans un diagramme circulaire et un diagramme à barres. Gardez des étiquettes et des couleurs cohérentes, puis expliquez quel graphique permet de mieux comparer les petites différences.

## [Quiz après la leçon](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Révision et étude autonome

Il n’est pas toujours évident de savoir quand utiliser un diagramme circulaire, en anneau ou en gaufre. Voici quelques articles à lire sur le sujet :

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Faites des recherches pour trouver d’autres informations sur cette décision délicate.

## Devoir

[Essayez dans Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->