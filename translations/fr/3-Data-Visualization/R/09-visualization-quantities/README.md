# Visualiser les quantités

|![Sketchnote récapitulant différentes façons de visualiser les quantités](../../../../../translated_images/fr/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualiser les quantités - _Sketchnote par [@nitya](https://twitter.com/nitya)_ |

Dans cette leçon, vous utiliserez R pour comparer des mesures et compter des catégories dans un jeu de données sur les espèces d’oiseaux du Minnesota. Chacune des 443 lignes décrit une espèce, et non un oiseau individuel ou une enquête sur une population. Vous examinerez également les mesures suspectes au lieu de supposer qu’un jeu de données préparé est exempt d’erreurs.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observer l’envergure des ailes avec ggplot2

Une excellente bibliothèque permettant de créer des graphiques et des diagrammes de toutes sortes, simples ou sophistiqués, est [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). En général, le processus de représentation graphique des données à l’aide de ces bibliothèques consiste à identifier les parties de votre dataframe à cibler, à effectuer les transformations nécessaires sur ces données, à définir les valeurs des axes x et y, à décider du type de graphique à afficher, puis à l’afficher.

`ggplot2` suit la [Grammaire des graphiques](https://en.wikipedia.org/wiki/Ggplot2): une façon de décrire un graphique comme un ensemble de données, de correspondances visuelles et de couches. Une **correspondance esthétique** associe une colonne à une propriété visuelle, comme la position horizontale ou la couleur. Une **géométrie** définit les marques à tracer, comme des points, des lignes ou des barres.

> ✅ Graphique = données + esthétique + géométrie
>
> - Les données désignent le jeu de données
> - L’esthétique indique les variables à étudier (variables x et y)
> - La géométrie désigne le type de graphique (graphique en courbes, diagramme à barres, etc.)

Choisissez la géométrie la plus adaptée (type de graphique) en fonction de vos données et du récit que vous souhaitez faire passer à travers le graphique. 

> - Pour analyser les tendances au fil du temps : courbes
> - Pour comparer les valeurs des catégories : barres ou colonnes
> - Pour montrer les relations entre les parties et le tout : secteurs
> - Pour montrer la distribution de valeurs numériques : histogramme ou boîte à moustaches
> - Pour montrer les relations entre deux mesures : nuage de points

✅ Vous pouvez aussi consulter cette [antisèche descriptive](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) sur ggplot2.

## Créer un graphique en courbes sur les valeurs d’envergure des ailes des oiseaux

Ouvrez la console R en définissant le répertoire de cette leçon comme répertoire de travail, puis importez le jeu de données. Avant de commencer, préparez R avec `ggplot2` et `dplyr` depuis une source de paquets approuvée par votre établissement. Aucun exemple n’installe de paquets ; consultez les [instructions de validation de R](../README.md).
> Remarque : le jeu de données est stocké à la racine de ce dépôt, dans le `/data` répertoire.

Importons le jeu de données et examinons ses premières lignes. La fonction `head()` affiche six lignes par défaut ; le tableau ci-dessous en présente un extrait de cinq lignes.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Les premières lignes des données contiennent un mélange de texte et de nombres :

|      | Nom                         | Nom scientifique         | Catégorie              | Ordre        | Famille   | Genre       | Statut de conservation | Longueur minimale | Longueur maximale | Masse corporelle minimale | Masse corporelle maximale | Envergure minimale | Envergure maximale |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Représentons les valeurs maximales de l’envergure. Les longueurs et les envergures sont exprimées en centimètres (cm), et la masse corporelle en grammes (g), les valeurs suspectes étant examinées ci-dessous.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Ici, vous chargez le paquet déjà installé `ggplot2` avec le paquet `library("ggplot2")`. `ggplot()` indique le jeu de données et les variables des axes ; `geom_line()` ajoute une ligne. Les noms d’oiseaux ne constituent pas une série chronologique ; cette première ligne permet donc d’explorer les valeurs et ne met pas en évidence une tendance.

![Graphique en courbes de l’envergure maximale](../../../../../translated_images/fr/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Que remarquez-vous immédiatement ? Il semble y avoir au moins une valeur aberrante : l’envergure est impressionnante! Une envergure de plus de 2 000 centimètres dépasse les 20 mètres : des ptérodactyles rôdent-ils dans le Minnesota ? Enquêtons.

Vous pourriez trier les mesures dans Excel pour repérer ces valeurs inhabituelles. Ici, poursuivez l’examen directement dans le graphique ; ne les corrigez pas sans vérifier la source et les unités.

Ajoutez des étiquettes à l’axe des x pour indiquer de quels oiseaux il s’agit :

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Nous définissons l’angle dans le `theme` et indiquons les étiquettes des axes x et y dans `xlab()` et `ylab()` respectivement. Le `ggtitle()` donne un nom au graphique/graphique.

![Graphique en courbes amélioré de l’envergure maximale](../../../../../translated_images/fr/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Même avec une rotation des étiquettes de 45 degrés, elles sont trop nombreuses pour être lisibles. Essayons une autre approche : étiquetons uniquement les valeurs aberrantes et plaçons les étiquettes dans le graphique. Vous pouvez utiliser un nuage de points pour disposer de plus d’espace pour les étiquettes :

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Que se passe-t-il ici ? Vous avez utilisé la fonction `geom_point()` pour tracer des points. Vous avez ainsi ajouté des étiquettes pour les oiseaux dont `MaxWingspan > 500` et masqué les étiquettes de l’axe des x pour désencombrer le graphique. 

Qu’apprenez-vous ?

![Nuage de points de l’envergure maximale](../../../../../translated_images/fr/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrer vos données

Les pygargues à tête blanche et les faucons des prairies ont des envergures enregistrées inhabituellement grandes. Une **valeur aberrante** est une valeur éloignée de la plupart des autres valeurs ; elle peut être due à une différence d’unités, à une erreur de saisie ou à une observation réelle. Le graphique seul ne permet pas de le déterminer. Créez un dataframe distinct avec les envergures inférieures à 500 cm pour comparer les valeurs restantes :

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Nous avons créé un dataframe distinct `birds_filtered` pour cette illustration des envergures. Conservez les `birds` données d’origine pour les comptages et les autres mesures : une envergure suspecte n’invalide ni la catégorie ni la masse d’un oiseau. Vérifiez les unités auprès de la source avant de corriger ou de supprimer une observation.

![Nuage de points amélioré de l’envergure maximale](../../../../../translated_images/fr/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Maintenant que les envergures restantes sont plus faciles à comparer, revenez au jeu de données complet pour examiner d’autres questions.

Les graphiques en courbes et les nuages de points peuvent représenter des informations sur les valeurs des données et leurs distributions, mais nous voulons réfléchir aux valeurs inhérentes à ce jeu de données. Vous pourriez créer des visualisations pour répondre aux questions suivantes sur les quantités :

> - Combien d’espèces répertoriées appartiennent à chaque catégorie d’oiseaux ?
> - Combien d’espèces répertoriées ont chaque statut de conservation enregistré ?
> - Combien d’espèces répertoriées appartiennent à chaque genre ou ordre (groupes de classification biologique)?

## Explorer les diagrammes à barres

Les diagrammes à barres sont pratiques pour représenter des regroupements de données. Explorons les catégories d’oiseaux présentes dans ce jeu de données pour déterminer laquelle est la plus fréquente en nombre.
Comptons les espèces dans le jeu de données d’origine. N’empilez pas les longueurs, les masses et les envergures : leurs unités différentes ne permettent pas de les additionner de façon pertinente.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

La fonction [dplyr `count()` fonction](https://dplyr.tidyverse.org/reference/count.html) renvoie une ligne par catégorie. `geom_col()` utilise ces comptages comme hauteurs des barres. Leur somme correspond aux 443 espèces.

Les noms des catégories sont serrés sur l’axe horizontal. Nous pouvons les rendre plus lisibles sans modifier les comptages.

Comme il y a beaucoup de catégories, plaçons leurs étiquettes sur l’axe vertical et utilisons des barres horizontales :

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` compte les lignes pour chaque catégorie, et `sort = TRUE` classe les comptages du plus grand au plus petit. La définition des niveaux du facteur préserve cet ordre des catégories dans le graphique. `coord_flip()` inverse les axes pour produire des barres horizontales.

![Longueur par catégorie](../../../../../translated_images/fr/category-length.7e34c296690e85d6.webp)

La catégorie Ducks/Geese/Waterfowl compte le plus grand nombre d’espèces répertoriées : 45. Cela ne signifie pas qu’elle compte le plus grand nombre d’oiseaux individuels dans le Minnesota ; le jeu de données ne mesure pas l’abondance. Ajoutez `birds_count` sous forme de tableau à côté du graphique afin que les lecteurs puissent retrouver les valeurs exactes sans devoir se fier à l’image.

✅ Essayez d’autres comptages avec ce jeu de données. Quelque chose vous surprend-il ?

## Comparer les données

Vous pouvez essayer différentes comparaisons de données regroupées en créant de nouveaux axes. Comparez la MaxLength d’un oiseau en fonction de sa catégorie :

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Nous résumons les `birds` données d’origine par `Category`: la longueur maximale la plus grande et la longueur minimale la plus petite de chaque catégorie, en centimètres. Ces deux valeurs extrêmes peuvent concerner des espèces différentes ; elles ne correspondent pas à l’intervalle de longueurs d’un seul oiseau.

![Comparaison des données](../../../../../translated_images/fr/comparingdata.f486a450d61c7ca5.webp)

Comparez les valeurs à ce que vous savez de ces oiseaux, mais vérifiez le tableau avant d’accepter le résultat. Un graphique qui semble plausible ne prouve pas que les mesures sous-jacentes sont correctes.

Vous pouvez créer des diagrammes à barres plus intéressants en superposant des données. Superposons les longueurs minimale et maximale pour une catégorie d’oiseaux :

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![Valeurs superposées](../../../../../translated_images/fr/superimposed-values.5363f0705a1da416.webp)

La barre bleue montre la longueur maximale enregistrée la plus grande de la catégorie ; la barre orange montre la longueur minimale enregistrée la plus petite. Elles sont superposées, et non additionnées. Présentez ces valeurs dans un tableau et expliquez les couleurs pour que les lecteurs n’aient pas à deviner ce que représentent les deux barres.

## 🚀 Défi

Ce jeu de données sur les oiseaux offre une mine d’informations sur différents types d’oiseaux au sein d’un écosystème particulier. Faites des recherches sur Internet pour trouver d’autres jeux de données consacrés aux oiseaux. Entraînez-vous à créer des graphiques sur ces oiseaux pour découvrir des faits que vous ne connaissiez pas.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Révision et étude autonome

Vous avez utilisé `ggplot2` pour visualiser des quantités. Pour vous entraîner, vous pouvez explorer une autre bibliothèque de visualisation, comme [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) ou [Plotly](https://github.com/plotly/plotly.R#readme), et comparer la façon dont elle présente les mêmes données.

## Devoir

[Courbes, nuages de points et barres](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->