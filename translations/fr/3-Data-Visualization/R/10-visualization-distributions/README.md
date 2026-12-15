# Visualiser les distributions

|![Sketchnote résumant les distributions et les histogrammes](../../../../../translated_images/fr/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualiser les distributions - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

Dans la leçon précédente, vous avez examiné des valeurs suspectes d’envergure et comparé les catégories d’oiseaux selon leur longueur. Ici, vous allez explorer la distribution des mesures parmi les espèces répertoriées. Une valeur suspecte mérite d’être examinée ; une valeur aberrante n’est pas automatiquement une erreur.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explorer le jeu de données sur les oiseaux

Une autre façon d’explorer les données consiste à examiner leur distribution, c’est-à-dire leur organisation le long d’un axe. Vous voudrez peut-être, par exemple, connaître la distribution générale, dans ce jeu de données, de l’envergure maximale ou de la masse corporelle maximale des oiseaux du Minnesota. 

Démarrez R dans le répertoire de cette leçon avec `ggplot2` déjà installé (consultez le [guide de configuration et de validation de R](../README.md)). Conservez tous les oiseaux pour les histogrammes de masse corporelle : le filtre portant uniquement sur l’envergure de la leçon 09 ne s’applique pas à la masse.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Nom                         | Nom scientifique         | Catégorie              | Ordre        | Famille   | Genre       | Statut de conservation | Longueur minimale | Longueur maximale | Masse corporelle minimale | Masse corporelle maximale | Envergure minimale | Envergure maximale |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Dendrocygne à ventre noir | Dendrocygna autumnalis | Canards/Oies/Oiseaux aquatiques | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Dendrocygne fauve       | Dendrocygna bicolor    | Canards/Oies/Oiseaux aquatiques | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Oie des neiges                   | Anser caerulescens     | Canards/Oies/Oiseaux aquatiques | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Oie de Ross                 | Anser rossii           | Canards/Oies/Oiseaux aquatiques | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Grande Oie des neiges  | Anser albifrons        | Canards/Oies/Oiseaux aquatiques | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

En général, vous pouvez rapidement observer la distribution des données à l’aide d’un nuage de points, comme nous l’avons fait dans la leçon précédente :

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![longueur maximale par ordre](../../../../../translated_images/fr/max-length-per-order.e5b283d952c78c12.webp)

Chaque point représente la longueur maximale, en centimètres, d’une espèce, regroupée par ordre biologique. Pour voir combien d’espèces se trouvent dans chaque intervalle d’une mesure, utilisez un histogramme.

## Utiliser des histogrammes

Un **histogramme** répartit les valeurs numériques en intervalles appelés **classes**, puis compte les observations dans chaque intervalle. Contrairement à un diagramme en barres représentant des catégories nommées, son axe horizontal suit une échelle numérique. Dans ggplot2, `geom_histogram()` trace ces barres. Ici, chaque ligne représente une espèce, et non un oiseau individuel.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribution sur l’ensemble du jeu de données](../../../../../translated_images/fr/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

La masse corporelle maximale de la plupart des espèces répertoriées est inférieure à 2 000 g. Essayez 30 classes plutôt que 10 pour observer davantage de détails. Le choix des classes modifie l’affichage, pas les observations sous-jacentes :

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribution avec 30 classes](../../../../../translated_images/fr/distribution-30bins.6a3921ea7a421bf7.webp)

La distribution complète est **asymétrique à droite**: la plupart des observations se situent dans la partie basse, avec une longue queue vers les masses plus élevées. Pour étudier les espèces de plus petite taille, sélectionnez un sous-ensemble, mais décrivez clairement le filtre, car le nouveau graphique ne représente plus toutes les espèces.

Filtrez vos données pour ne conserver que les oiseaux dont la masse corporelle maximale est supérieure à 1 gramme et inférieure à 60 grammes, puis affichez 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histogramme filtré](../../../../../translated_images/fr/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Pour revenir aux 443 espèces, utilisez `data=birds` au lieu de `data=birds_filtered_1`. Conservez `aes(x=MaxBodyMass)` pour sélectionner la même mesure.

Vous pouvez également essayer d’améliorer les couleurs et les étiquettes de l’histogramme :

Un **histogramme 2D** répartit deux axes numériques en classes rectangulaires. La couleur de chaque rectangle indique le nombre d’observations dans cette paire d’intervalles. Comparez la masse corporelle maximale en grammes à la longueur maximale en centimètres :

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

L’échelle de couleurs indique le nombre d’espèces, et non l’intensité d’une corrélation. Examinez les zones où les observations se regroupent, puis vérifiez si une relation apparente persiste lorsque vous modifiez le choix des classes.

![graphique 2D](../../../../../translated_images/fr/2d-plot.c504786f439bd7eb.webp)

Par défaut, les histogrammes conviennent bien aux données numériques. Que faire si vous devez observer des distributions en fonction de données textuelles ? 

## Explorer les distributions du jeu de données à partir de données textuelles 

Ce jeu de données contient également des renseignements utiles sur la catégorie des oiseaux, leur genre, leur espèce et leur famille, ainsi que sur leur statut de conservation. Examinons ces informations sur la conservation. Quelle est la distribution des oiseaux selon leur statut de conservation ?

> ✅ Dans le jeu de données, plusieurs sigles servent à décrire le statut de conservation. Ils proviennent de la [Liste rouge de l’UICN](https://www.iucnredlist.org/), une organisation qui répertorie le statut des espèces.
> 
> - CR : En danger critique
> - EN : En danger
> - EX : Éteint
> - LC : Préoccupation mineure
> - NT : Quasi menacé
> - VU : Vulnérable

Regroupez les envergures minimales par statut de conservation, en utilisant des limites de classes communes. Un histogramme empilé additionne les effectifs verticalement ; un histogramme superposé place des barres transparentes les unes sur les autres sans additionner leurs hauteurs. Conservez les codes de statut d’origine et associez les étiquettes par nom, et non selon leur ordre fortuit.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![regroupement de l’envergure et du statut de conservation](../../../../../translated_images/fr/wingspan-conservation-collation.4024e9aa6910866a.webp)

Le sous-ensemble de 193 espèces comprend LC=179, NT=10, VU=3 et EN=1. Les effectifs bruts reflètent principalement le groupe LC ; ils ne prouvent pas que l’envergure permet de prédire le statut de conservation. Les images historiques montrent des versions antérieures ; utilisez les étiquettes de classes communes et les totaux du code actuel.

## Graphiques de densité

Une **estimation par noyau de la densité (KDE)** trace une estimation lissée d’une distribution numérique. Son axe vertical représente une densité de probabilité, et non un effectif : l’aire sous une courbe normalisée est égale à 1. Cela n’a aucun rapport avec la densité de population des oiseaux, qui nécessiterait de compter les oiseaux individuels par unité de surface.

Utilisez `geom_density()` pour estimer la distribution de l’envergure minimale :

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![graphique de densité](../../../../../translated_images/fr/density-plot.675ccf865b76c690.webp)

La courbe résume les mêmes observations d’envergure minimale que l’histogramme, mais sa hauteur n’est pas directement comparable à celle d’une barre d’effectif. Le lissage peut masquer une structure ou dépasser les limites de mesure valides. Estimez maintenant la distribution de la masse corporelle maximale à partir des observations correspondantes :

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![densité de la masse corporelle](../../../../../translated_images/fr/bodymass-smooth.d31ce526d82b0a1f.webp)

La **largeur de bande** contrôle le lissage. Une valeur plus petite `adjust` fait apparaître davantage de variations locales ; une valeur plus grande lisse davantage. Aucun réglage n’est automatiquement plus précis :

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![masse corporelle moins lissée](../../../../../translated_images/fr/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Découvrez les paramètres disponibles pour ce type de graphique et faites des essais!

Comparez les distributions de masse corporelle par ordre biologique. L’aire sous la courbe de chaque groupe est égale à 1 ; vous comparez donc les formes plutôt que les tailles des groupes. Gardez un tableau d’effectifs à côté du graphique pour indiquer la quantité de données qui étaye chaque courbe :

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Seuls les groupes comportant au moins cinq observations variables ont une courbe de densité. Cette précaution pédagogique évite d’ajuster une courbe lisse à une seule observation ; ce n’est pas une garantie statistique. Examinez les petits groupes à l’aide de points.
![masse corporelle par ordre](../../../../../translated_images/fr/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Défi

Trouvez des exemples d’histogrammes utilisés dans un autre domaine. Quelle mesure est représentée, que compte chaque classe et comment la largeur des classes influence-t-elle l’interprétation ? Un graphique plus complexe n’est pas automatiquement plus utile.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Révision et autoformation

Vous avez utilisé `ggplot2` pour comparer des distributions numériques. Pour vous exercer davantage, explorez `geom_density_2d()`, qui trace des courbes de niveau de la densité estimée pour deux variables numériques. Lisez [la documentation](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) et comparez les courbes à un nuage de points des mêmes observations.

## Devoir

[Mettez vos compétences en pratique](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->