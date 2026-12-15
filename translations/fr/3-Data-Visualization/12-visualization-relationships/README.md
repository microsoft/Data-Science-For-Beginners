# Visualiser les relations : tout About Honey 🍯

|![ Sketchnote par [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualiser les relations - _Croquis-notes par [@nitya](https://twitter.com/nitya)_ |

Pour poursuivre avec nos exemples axés sur la nature, explorons les relations entre la production de miel, le nombre de colonies, le rendement et le prix à l’aide d’un jeu de données provenant du [ministère de l’Agriculture des États-Unis](https://www.nass.usda.gov/About_NASS/index.php). Les lignes décrivent des États et des années, et non des variétés de miel.

Ce jeu de données historiques comporte 626 observations couvrant 44 États américains, de 1998 à 2012, avec une ligne par État déclarant/et par année. La couverture varie selon l’année. Les prix sont exprimés en USD nominaux par livre (et ne sont pas corrigés de l’inflation); la production est mesurée en livres et le rendement en livres par colonie. Ces observations peuvent révéler des associations, mais elles ne permettent pas d’établir les causes des changements dans la santé des abeilles ni de décrire la situation actuelle.

Vous pouvez étudier la variation de la production et du prix au sein d’un État, ou comparer le rendement par colonie entre États. La période recoupe des rapports sur le [syndrome d’effondrement des colonies](https://npic.orst.edu/envir/ccd.html), mais ce jeu de données ne contient aucune mesure directe de ce syndrome, des maladies ou de la santé des abeilles individuelles.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Dans cette leçon, vous pouvez utiliser Seaborn, que vous avez déjà découvert, comme bibliothèque pratique pour visualiser les relations entre variables. L’utilisation de la `relplot` fonction qui permet de visualiser rapidement les «[relations statistiques](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)» à l’aide de nuages de points et de graphiques en lignes est particulièrement intéressante : elle aide les spécialistes des données à mieux comprendre les liens entre les variables.

## Nuages de points

Utilisez un nuage de points pour montrer l’évolution du prix du miel d’une année à l’autre, pour chaque État. Seaborn, avec `relplot`, regroupe facilement les données par État et affiche les points de données des variables catégorielles et numériques. 

Commençons par importer les données et Seaborn :

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Vous remarquerez que les données sur le miel comportent plusieurs colonnes intéressantes, notamment l’année et le prix par livre. Explorons ces données, regroupées par État américain :

| État | nombre de colonies | rendement par colonie | production totale | stocks   | prix par livre | valeur de la production | année |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Créez un nuage de points simple pour montrer la relation entre le prix du miel par livre et l’État américain d’origine. Donnez à l’ `y` axe une hauteur suffisante pour afficher tous les États :

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![nuage de points 1](../../../../translated_images/fr/scatter1.5e1aa5fd6706c5d1.webp)

Affichez maintenant les mêmes données avec une palette de couleurs inspirée du miel pour montrer l’évolution du prix au fil des ans. Pour cela, vous pouvez ajouter un paramètre « hue » afin de visualiser les changements d’une année à l’autre :

> ✅ Pour des valeurs ordonnées comme les années, choisissez une palette séquentielle présentant une progression claire du clair au foncé. Consultez [le guide des palettes de couleurs de Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Conservez une légende et une alternative sous forme de tableau ; la couleur seule n’est pas accessible à tous les lecteurs.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![nuage de points 2](../../../../translated_images/fr/scatter2.c0041a58621ca702.webp)

Vérifiez les valeurs réelles d’un État au lieu de vous fier uniquement aux couleurs. Le prix nominal en Arizona est plus élevé à la fin de la période qu’au début, mais il n’augmente pas chaque année :

| État | nombre de colonies | rendement par colonie | production totale | stocks  | prix par livre | valeur de la production | année |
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


Une autre façon d’encoder l’année consiste à utiliser la taille des points plutôt que leur couleur. Les points plus grands représentent les années plus récentes, et non des prix plus élevés ; la position horizontale indique toujours le prix. Une légende des tailles aide les lecteurs à distinguer les deux encodages :

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Vous pouvez voir que les points grossissent progressivement.

![nuage de points 3](../../../../translated_images/fr/scatter3.3c160a3d1dcb36b3.webp)

Les variations de la production pourraient-elles aider à expliquer les tendances des prix ? C’est une question à examiner, pas une conclusion. Ces données, à elles seules, ne permettent pas de distinguer les effets de l’offre, de la demande, de l’inflation, des changements dans la collecte des données ou de l’environnement. Commencez par comparer les résumés annuels.

## Graphiques en lignes

Question : le prix du miel par livre augmente-t-il clairement d’une année à l’autre ? Le moyen le plus simple de le déterminer est de créer un seul graphique en lignes :

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Le prix moyen par État augmente généralement sur l’ensemble de la période, mais pas chaque année. Par exemple, il passe d’environ $1.37/livre en 2002 à $1.49/livre en 2003, puis baisse à $1.28/livre en 2004. Le nombre d’États déclarants passe également de 44 à 41 en 2004.

![graphique en lignes 1](../../../../translated_images/fr/line1.f36eb465229a3b1f.webp)

✅ Nous calculons explicitement les agrégats avant de tracer le graphique : `mean_price` est la moyenne non pondérée des prix déclarés par les États, et non un prix national pondéré par la production. `totalprod` et `numcol` sont les totaux des États déclarants. `yieldpercol` correspond à la production totale divisée par le nombre total de colonies (un rendement pondéré par le nombre de colonies). `estimator=None, errorbar=None` évite un second calcul d’agrégat ou une bande de confiance bootstrap. Un intervalle autour de la moyenne des États ne représenterait pas l’incertitude d’un total national. Consultez [le tutoriel de Seaborn sur les relations](https://seaborn.pydata.org/tutorial/relational.html).

La production de miel des États déclarants a-t-elle augmenté ou diminué entre 2002 et 2003 ? Comparez les totaux annuels :

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![graphique en lignes 2](../../../../translated_images/fr/line2.a5b3493dc01058af.webp)

La production passe de 171 265 000 lb en 2002 à 181 372 000 lb en 2003, avec 44 États déclarants les deux années. La production et le prix moyen par État ont tous deux augmenté pendant cette période ; l’explication simpliste « une production moindre entraîne un prix plus élevé » ne décrit pas cette comparaison.

Cette comparaison ne permet pas d’identifier la cause de la variation du prix. Examinez ensuite les observations par État pour voir quelles tendances sont masquées par les totaux annuels.

## Grilles de facettes

Une **grille de facettes** répète le même graphique dans des panneaux distincts correspondant à des groupes d’observations. Ici, chaque panneau représente une année avec les mêmes variables et échelles sur les axes, ce qui facilite les comparaisons. Quinze panneaux annuels, c’est déjà beaucoup : évitez de séparer à la fois par État et par année, sauf si les lecteurs peuvent encore suivre les résultats.

Créez une grille de facettes en continuant à utiliser `relplot` comme le recommande [la documentation de Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Chaque point correspond à une observation pour un État/et une année. Ne reliez pas différents États par une ligne : ils ne suivent aucun ordre naturel sur cet axe. Comparez le rendement et le nombre de colonies pour chaque année, avec trois facettes par ligne :

![grille de facettes](../../../../translated_images/fr/facet.6a34851dcd540050.webp)

Repérez les États ayant un nombre de colonies ou un rendement inhabituellement élevé, et vérifiez dans le tableau les points qui vous intéressent. Des panneaux qui se ressemblent ne prouvent pas que les conditions sont restées inchangées.

## Graphiques à deux lignes

Un **graphique en lignes à deux axes** partage un axe horizontal, mais attribue à chaque série sa propre échelle verticale. La fonction [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) de Matplotlib vous permet de comparer le nombre total de colonies au rendement par colonie, qui s’expriment dans des unités différentes. Lisez chaque ligne en vous référant à son propre axe légendé :

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![graphiques superposés](../../../../translated_images/fr/dual-line.a4c28ce659603fab.webp)

Les deux axes ont des échelles choisies indépendamment : leurs croisements n’indiquent ni des valeurs égales ni un lien de causalité. Essayez plutôt des graphiques distincts alignés verticalement, une option moins ambiguë. Les images historiques ci-dessus illustrent des versions antérieures ; les exemples exécutables présentent désormais explicitement les totaux des États déclarants, le rendement pondéré et les facettes du nuage de points. Limitez votre interprétation à la période 1998–2012 et vérifiez `annual['states']` les changements de couverture.

Allez, les abeilles, allez !!

🐝❤️

## 🚀 Défi

Dans cette leçon, vous avez découvert d’autres utilisations des nuages de points et des grilles de graphiques en lignes, notamment les grilles de facettes. À vous de créer une grille de facettes à partir d’un autre jeu de données, peut-être l’un de ceux que vous avez utilisés avant ces leçons. Notez le temps nécessaire à sa création et veillez à ne pas tracer trop de grilles avec ces techniques.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Révision et étude autonome

Les graphiques en lignes peuvent être simples ou assez complexes. Prenez le temps de lire la [documentation de Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) sur les différentes façons de les créer. Essayez d’enrichir les graphiques en lignes réalisés dans cette leçon à l’aide d’autres méthodes décrites dans la documentation.

## Devoir

[Plongez dans la ruche](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->