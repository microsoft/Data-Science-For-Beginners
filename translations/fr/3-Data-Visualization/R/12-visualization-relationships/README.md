# Visualisation des relations : tout About Honey 🍯

|![ Sketchnnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fr/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisation des relations - _Croquis de [@nitya](https://twitter.com/nitya)_ |

Pour poursuivre nos exemples axés sur la nature, explorons les relations entre la production de miel, le nombre de colonies, le rendement et le prix à l’aide d’un jeu de données dérivé du [Département de l’Agriculture des États-Unis](https://www.nass.usda.gov/About_NASS/index.php). Les lignes décrivent des États et des années, et non des variétés de miel.

Le jeu de données contient 626 observations État-année/déclarées entre 1998 et 2012. Ses colonnes indiquent le nombre de colonies, le rendement par colonie, la production totale, les stocks, le prix par livre et la valeur de la production. Tous les États ne sont pas représentés chaque année.

Vous pouvez étudier la variation de la production et des prix dans un État, ou comparer le rendement par colonie entre les États. La période chevauche les signalements du [syndrome d’effondrement des colonies](https://npic.orst.edu/envir/ccd.html), mais ce jeu de données ne contient aucune mesure directe de ce syndrome, des maladies ou de la santé individuelle des abeilles.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Utilisez `geom_point()` et `geom_line()` de ggplot2 pour explorer les [relations statistiques](https://ggplot2.tidyverse.org/). Commencez par les observations individuelles, puis résumez explicitement les valeurs nécessaires à une courbe annuelle.

## Nuages de points

Utilisez un nuage de points pour montrer l’évolution du prix du miel, année après année, dans chaque État. ggplot2, avec `ggplot` et `geom_point`, regroupe facilement les données par État et affiche les points de données pour les variables catégorielles et numériques. 

Commençons par importer les données :

Lancez R dans le répertoire de cette leçon avec `ggplot2` déjà installé ; consultez le [guide de configuration et de validation de R](../README.md). Les 626 observations couvrent 44 États déclarants entre 1998 et 2012, avec une couverture variable selon l’année. La production est mesurée en livres, le rendement en livres par colonie et les prix en USD nominaux par livre (non corrigés de l’inflation). Ce jeu de données historique ne permet pas d’établir les causes des changements de santé des abeilles ni de décrire la situation actuelle.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Vous remarquerez que les données sur le miel comportent plusieurs colonnes intéressantes, notamment l’année et le prix par livre. Explorons ces données, regroupées par État américain :

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Créez un nuage de points simple pour montrer la relation entre le prix par livre du miel et son État d’origine aux États-Unis. Faites en sorte que l’axe `y` soit assez haut pour afficher tous les États :

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![nuage de points 1](../../../../../translated_images/fr/scatter1.86b8900674d88b26.webp)

Associons maintenant l’année à une échelle de couleurs continue pour indiquer quand chaque observation a été enregistrée :

> ✅ Découvrez les échelles [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), conçues pour rester utiles aux personnes présentant les formes courantes de déficience de la vision des couleurs.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![nuage de points 2](../../../../../translated_images/fr/scatter2.4d1cbc693bad20e2.webp)

Vérifiez les valeurs réelles d’un État au lieu de vous fier uniquement aux couleurs. Le prix nominal de l’Arizona est plus élevé à la fin de la période qu’au début, mais il n’augmente pas chaque année. Conservez le tableau à côté du graphique pour pouvoir retrouver les valeurs exactes de manière accessible :

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


On peut aussi représenter l’année par la taille des points. Les points plus grands correspondent aux années plus récentes, et non à des prix plus élevés ; la position horizontale indique toujours le prix. Conservez la légende des tailles pour distinguer ces encodages.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

On voit que la taille des points augmente progressivement.

![nuage de points 3](../../../../../translated_images/fr/scatter3.722d21e6f20b3ea2.webp)

Les changements de production pourraient-ils aider à expliquer les tendances des prix ? C’est une question à étudier, pas une conclusion. Ces données ne permettent pas à elles seules de distinguer l’offre, la demande, l’inflation, les changements dans la collecte des données ou les effets environnementaux. Commencez par comparer les résumés annuels.

## Graphiques en courbes

Question : le prix du miel par livre augmente-t-il clairement d’une année à l’autre ? Le moyen le plus simple de le découvrir consiste à créer un seul graphique en courbes :

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` est la moyenne non pondérée des prix déclarés par les États, et non un prix national pondéré. `totalprod` et `numcol` sont les totaux déclarés par les États ; `yieldpercol` est la production totale divisée par le nombre total de colonies. `geom_line()` relie ces résumés annuels explicites sans lissage ni bande de confiance. Un intervalle autour des moyennes des États ne mesurerait pas l’incertitude d’un total national.

Le prix moyen par État augmente généralement sur l’ensemble de la période, mais pas chaque année. Par exemple, il passe d’environ $1.37/la livre en 2002 à $1.49/la livre en 2003, puis baisse à $1.28/la livre en 2004. Le nombre d’États déclarants passe également de 44 à 41 en 2004.

![graphique en courbes 1](../../../../../translated_images/fr/line1.299b576fbb2a59e6.webp)

La production de miel déclarée par les États a-t-elle augmenté ou diminué entre 2002 et 2003 ? Comparez les totaux annuels :

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![graphique en courbes 2](../../../../../translated_images/fr/line2.3b18fcda7176ceba.webp)

La production passe de 171 265 000 livres en 2002 à 181 372 000 livres en 2003, avec 44 États déclarants les deux années. La production et le prix moyen par État ont tous deux augmenté sur cette période ; une explication simpliste selon laquelle « une baisse de la production entraîne une hausse des prix » ne rend pas compte de cette comparaison.

Cette comparaison ne permet pas d’identifier la cause de la variation du prix. Examinons ensuite les observations par État pour voir quelles tendances sont masquées par les totaux annuels.

## Grilles de facettes

Une **grille de facettes** répète le même graphique dans des panneaux distincts pour différents groupes d’observations (ici, un panneau par année). Utilisez les mêmes variables et échelles d’axes pour faciliter les comparaisons. ggplot2 représente chaque observation État/-année par un point ; ne reliez pas différents États par une courbe, car ils n’ont pas d’ordre naturel sur cet axe.

Créez une grille de facettes en utilisant `facet_wrap` comme le recommande [la documentation de ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Dans cette visualisation, vous pouvez comparer côte à côte le rendement par colonie et le nombre de colonies d’une année à l’autre, avec un paramètre wrap fixé à 3 pour les colonnes :

![grille de facettes](../../../../../translated_images/fr/facet.491ad90d61c2a7cc.webp)

Repérez les États dont le nombre de colonies ou le rendement est inhabituellement élevé, puis vérifiez tout point qui retient votre attention à l’aide du tableau. Des panneaux qui se ressemblent ne prouvent pas que les conditions sont restées inchangées.

## Graphiques à deux courbes

Un **graphique en courbes à deux axes** partage un axe horizontal, mais attribue à chaque série sa propre échelle verticale. Les fonctions de R `par()` et `plot()` permettent de comparer le nombre total de colonies et le rendement par colonie, qui sont exprimés dans des unités différentes. Lisez chaque courbe en vous référant à son propre axe légendé :


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![graphiques superposés](../../../../../translated_images/fr/dual-line.fc4665f360a54018.webp)

Les axes doubles utilisent des échelles choisies indépendamment ; leurs intersections n’impliquent ni égalité des valeurs ni lien de causalité. Essayez plutôt des graphiques séparés alignés verticalement. Les images historiques ci-dessus précèdent les totaux explicites et les nuages de points en facettes : interprétez le code actuel, la période 1998–2012 et la couverture variable des États déclarants, et non la santé actuelle des abeilles.

Allez, les abeilles, allez !!

🐝❤️

## 🚀 Défi

Dans cette leçon, vous avez découvert d’autres utilisations des nuages de points et des grilles de courbes, notamment les grilles de facettes. Mettez-vous au défi de créer une grille de facettes avec un autre jeu de données, peut-être l’un de ceux que vous avez utilisés avant ces leçons. Notez le temps nécessaire à sa création et veillez à choisir soigneusement le nombre de grilles à tracer avec ces techniques.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Révision et étude autonome

Les graphiques en courbes peuvent être simples ou assez complexes. Prenez le temps de lire [la documentation de ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) sur les différentes façons de les construire. Essayez d’améliorer les graphiques en courbes créés dans cette leçon en appliquant d’autres méthodes décrites dans la documentation.

## Devoir

[Plongez dans la ruche](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->