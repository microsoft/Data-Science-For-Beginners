# Brève introduction aux statistiquescs and Probability

|![ Ssketchnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistiques et probabilités - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

La théorie des statistiques et des probabilités sont deux domaines des mathématiques étroitement liés et très pertinents pour la science des données. Il est possible de travailler avec des données sans connaissances approfondies en mathématiques, mais il est tout de même préférable d’en connaître quelques concepts de base. Nous allons présenter ici une brève introduction qui vous aidera à vous lancer.

[![Vidéo d’introduction](../../../../translated_images/fr/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Objectifs d’apprentissage et prérequis

Utilisez des moyennes et des graphiques pour résumer les données, interprétez les intervalles de confiance et les valeurs p avec prudence, et distinguez la corrélation linéaire de la causalité. La leçon 03 et les notions de base en arithmétique suffisent pour cette lecture. Pour les exercices pratiques en Python, suivez le guide d’ [installation](../../INSTALLATION.md) et exécutez le notebook principal depuis ce répertoire (le devoir de référence de `solution`).

## [Quiz préalable à la leçon](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilités et variables aléatoires

**La probabilité** est un nombre compris entre 0 et 1 qui exprime la probabilité qu’un **événement** se produise. Elle est définie comme le nombre d’issues favorables (à la réalisation de l’événement), divisé par le nombre total d’issues, lorsque toutes les issues sont équiprobables. Par exemple, lorsqu’on lance un dé, la probabilité d’obtenir un nombre pair est de 3/6 = 0.5.

Pour parler d’événements, nous utilisons des **variables aléatoires**. Par exemple, la variable aléatoire représentant le nombre obtenu lorsqu’on lance un dé peut prendre les valeurs de 1 à 6. L’ensemble des nombres de 1 à 6 s’appelle l’ **espace échantillonnal**. Nous pouvons parler de la probabilité qu’une variable aléatoire prenne une certaine valeur, par exemple P(X=3)=1/6.

La variable aléatoire de l’exemple précédent est dite **discrète**, car son espace échantillonnal est dénombrable, c’est-à-dire qu’il existe des valeurs distinctes que l’on peut énumérer. Dans certains cas, l’espace échantillonnal est un intervalle de nombres réels, ou l’ensemble des nombres réels. Ces variables sont dites **continues**. Un bon exemple est l’heure d’arrivée du bus.

## Loi de probabilité

Dans le cas des variables aléatoires discrètes, il est facile de décrire la probabilité de chaque événement à l’aide d’une fonction P(X). Pour chaque valeur *s* de l’espace échantillonnal *S* , elle donne un nombre compris entre 0 et 1, de telle sorte que la somme de toutes les valeurs de P(X=s) pour tous les événements soit égale à 1.

La loi discrète la plus connue est la **loi uniforme**, dans laquelle l’espace échantillonnal contient N éléments, chacun ayant une probabilité égale à 1/N. 

Il est plus difficile de décrire la loi de probabilité d’une variable continue, dont les valeurs sont tirées d’un intervalle [a,b], ou de l’ensemble des nombres réels &Ropf;. Considérons l’heure d’arrivée du bus. En fait, pour chaque heure d’arrivée exacte *t*, , la probabilité que le bus arrive exactement à cette heure est de 0!

> Vous savez maintenant que des événements de probabilité nulle se produisent, et très souvent! au moins chaque fois que le bus arrive!

Nous pouvons seulement parler de la probabilité qu’une variable se trouve dans un intervalle de valeurs donné, par exemple P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Dans ce cas, la loi de probabilité est décrite par une **fonction de densité de probabilité** p(x), telle que

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/fr/probability-density.a8aad29f17a14afb.webp)
  
L’analogue continu de la loi uniforme s’appelle la loi **uniforme continue**, définie sur un intervalle fini. La probabilité que la valeur X se trouve dans un intervalle de longueur l est proportionnelle à l et augmente jusqu’à atteindre 1.

Une autre loi importante est la loi **normale**, que nous examinerons plus en détail ci-dessous.

## Moyenne, variance et écart-type

Supposons que nous observions n valeurs d’une variable aléatoire X : x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Leur **moyenne** (ou **moyenne arithmétique**) est (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. La moyenne de la population est également appelée l’ **espérance**, notée **E**(X). Sous des hypothèses d’échantillonnage appropriées, la moyenne de l’échantillon tend vers cette espérance à mesure que l’échantillon grandit ; nous reviendrons sur ces hypothèses dans la loi des grands nombres.

> On peut démontrer que pour toute loi discrète ayant pour valeurs {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} et pour probabilités correspondantes p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, l’espérance est égale à E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Pour déterminer dans quelle mesure les valeurs sont dispersées, nous pouvons calculer la variance &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, où &mu; est la moyenne de la série. La valeur &sigma; est appelée **écart-type**, et &sigma;<sup>2</sup> est appelée **variance**.

Cette formule décrit la variance des valeurs observées (par défaut de NumPy). Lorsqu’on estime la variance de la population à partir d’un échantillon, utilisez la variance de l’échantillon avec le dénominateur `n - 1`; pandas `var()` et `std()` utilisent cette convention par défaut. La variance s’exprime en unités au carré ; l’écart-type s’exprime dans les unités d’origine.

## Mode, médiane et quartiles

Parfois, la moyenne ne représente pas adéquatement une valeur « typique » : quelques observations extrêmes peuvent la déplacer considérablement. La **médiane** est la valeur centrale après le tri ; lorsque le nombre d’observations est pair, on calcule généralement la moyenne des deux valeurs centrales. Au moins la moitié des observations est inférieure ou égale à cette valeur, et au moins la moitié lui est supérieure ou égale, ex æquo compris.

Pour mieux comprendre la distribution des données, il est utile de parler des **quartiles**:

* Le premier quartile, ou Q1, est une valeur en dessous de laquelle se trouvent 25 % des données
* Le troisième quartile, ou Q3, est une valeur en dessous de laquelle se trouvent 75 % des données

On peut représenter graphiquement la relation entre la médiane et les quartiles dans un diagramme appelé **boîte à moustaches**:

<img src="../../../../translated_images/fr/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Nous calculons également l’ **écart interquartile** IQR=Q3-Q1, ainsi que les valeurs dites **aberrantes** — les valeurs qui se situent en dehors des limites [Q1-1.5*IQR,Q3+1.5*IQR].

Le **mode** est la valeur observée le plus souvent et est utile pour les données catégorielles, comme les couleurs préférées. Si le rouge est codé par 1 et le bleu par 2, la moyenne de ces codes ne représente pas une couleur préférée significative ; les codes sont des étiquettes arbitraires. Le mode correspond à la couleur la plus populaire. Si deux couleurs ou plus ont la fréquence la plus élevée, il existe plusieurs modes.

## Données réelles

Lorsque nous analysons des données réelles, il ne s’agit souvent pas de variables aléatoires à proprement parler, au sens où nous ne réalisons pas d’expériences dont le résultat est inconnu. Prenons par exemple une équipe de joueurs de baseball et leurs caractéristiques physiques, comme la taille, le poids et l’âge. Ces nombres ne sont pas exactement aléatoires, mais nous pouvons tout de même appliquer les mêmes concepts mathématiques. Par exemple, une série de poids de personnes peut être considérée comme une suite de valeurs tirées d’une variable aléatoire. Voici la série de poids de vrais joueurs de baseball de la [Major League Baseball](http://mlb.mlb.com/index.jsp), tirée de [cet ensemble de données](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (pour plus de commodité, seules les 20 premières valeurs sont affichées):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Remarque**: Pour voir un exemple d’utilisation de cet ensemble de données, consultez le [notebook associé](notebook.ipynb). Cette leçon comprend également plusieurs exercices que vous pouvez réaliser en ajoutant du code à ce notebook. Si vous ne savez pas comment manipuler des données, ne vous inquiétez pas : nous reviendrons plus tard sur l’utilisation de données avec Python. Si vous ne savez pas comment exécuter du code dans Jupyter Notebook, consultez [cet article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Voici la boîte à moustaches représentant la moyenne, la médiane et les quartiles de nos données :

![Boîte à moustaches des poids](../../../../translated_images/fr/weight-boxplot.1dbab1c03af26f8a.webp)

Comme nos données contiennent des informations sur les différents **postes**, des joueurs, nous pouvons également tracer la boîte à moustaches par poste ; cela nous permettra de voir comment les valeurs des paramètres varient selon les postes. Cette fois, nous examinerons la taille :

![Boîte à moustaches par poste](../../../../translated_images/fr/boxplot_byrole.036b27a1c3f52d42.webp)

Ce diagramme suggère que, dans cet échantillon, les joueurs de premier but sont en moyenne plus grands que ceux de deuxième but. Nous examinerons plus tard cette différence de manière plus formelle, en précisant les hypothèses et les limites de cette comparaison.

> Un modèle probabiliste peut nous aider à raisonner sur les observations, mais nous devons tenir compte de la manière dont les données ont été recueillies. Les observations peuvent être dépendantes ou non représentatives. L’application d’une méthode statistique ne suffit pas, à elle seule, à rendre une prédiction fiable.

Pour voir la distribution de nos données, nous pouvons tracer un graphique appelé **histogramme**. L’axe des x comporterait plusieurs intervalles de poids différents (appelés **classes**), et l’axe vertical indiquerait le nombre de fois où un échantillon de notre variable aléatoire se trouve dans un intervalle donné. 

![Histogramme de données réelles](../../../../translated_images/fr/weight-histogram.bfd00caf7fc30b14.webp)

Cet histogramme montre que toutes les valeurs sont centrées autour d’un certain poids moyen et que, plus on s’éloigne de ce poids, moins les poids correspondants sont fréquents. Autrement dit, il est très improbable que le poids d’un joueur de baseball soit très différent du poids moyen. La variance des poids indique dans quelle mesure ils sont susceptibles de s’écarter de la moyenne.

> Une population différente, comme les étudiants universitaires, peut avoir une moyenne et une variance différentes **ainsi qu’une forme différente**. Un modèle entraîné sur des joueurs de baseball n’est pas automatiquement adapté à cette population. C’est l’une des raisons pour lesquelles il faut examiner qui est représenté dans un ensemble de données.
>
## Loi normale

La distribution des poids observée ci-dessus est très courante, et de nombreuses mesures réelles suivent le même type de distribution, mais avec des moyennes et des variances différentes. Cette distribution s’appelle la loi **normale**, et elle joue un rôle très important en statistiques.

La loi normale constitue une approximation utile pour certaines mesures, mais toutes les mesures ne la suivent pas nécessairement. Après avoir vérifié que cette approximation convient, nous pouvons simuler des poids à l’aide de la moyenne et de l’écart-type observés :

```python
samples = np.random.normal(mean,std,1000)
``` 

Si nous traçons l’histogramme des échantillons générés, nous verrons une image très semblable à celle présentée ci-dessus. En augmentant le nombre d’échantillons et le nombre de classes, nous pouvons obtenir une représentation de la loi normale plus proche de la forme idéale :

![Loi normale de moyenne=0 et d’écart-type=1](../../../../translated_images/fr/normal-histogram.dfae0d67c202137d.webp)

*Loi normale de moyenne=0 et d’écart-type=1*

## Intervalles de confiance

Lorsque nous parlons du poids des joueurs de baseball, nous supposons qu’il existe une certaine **variable aléatoire W** qui correspond à la distribution de probabilité idéale des poids de tous les joueurs de baseball (appelée **population**). Notre série de poids correspond à un sous-ensemble de tous les joueurs de baseball, que nous appelons un **échantillon**. Une question intéressante se pose : pouvons-nous connaître les paramètres de la distribution de W, c’est-à-dire la moyenne et la variance de la population ?

La réponse la plus simple serait de calculer la moyenne et la variance de notre échantillon. Cependant, il se peut que notre échantillon aléatoire ne représente pas fidèlement l’ensemble de la population. Il est donc pertinent de parler d’un **intervalle de confiance**.

> Un **intervalle de confiance à 95 %** est obtenu au moyen d’une procédure qui, sous réserve de ses hypothèses, inclurait la moyenne fixe de la population dans environ 95 % d’échantillons indépendants répétés. Cela ne signifie pas que 95 % des joueurs se trouvent dans l’intervalle, ni qu’un intervalle déjà calculé a 95 % de chances de contenir la moyenne.

Dans des échantillons répétés, la moyenne de l’échantillon et les bornes de l’intervalle varient ; la moyenne de la population &mu; ne varie pas. Il faut un processus d’échantillonnage représentatif et des hypothèses d’indépendance appropriées. Un intervalle étroit ne peut pas corriger un échantillonnage biaisé.

Le notebook utilise un intervalle de **Student**. Pour des observations indépendantes et normalement distribuées, la moyenne de l’échantillon standardisée à l’aide de l’écart-type estimé suit la loi t de Student. Pour d’autres populations, il peut s’agir d’une approximation ; examinez la taille de l’échantillon, l’asymétrie et la dépendance.

> **Fait intéressant**: La loi de Student doit son nom au mathématicien William Sealy Gosset, qui a publié son article sous le pseudonyme « Student ». Il travaillait à la brasserie Guinness et, selon l’une des versions, son employeur ne voulait pas que le grand public sache qu’il utilisait des tests statistiques pour déterminer la qualité des matières premières.

Pour un niveau de confiance p, prenez le quantile positif `(1+p)/2` de la loi t de Student à `n-1` degrés de liberté. L’intervalle est X&pm;A*D/&radic;n, où X est la moyenne de l’échantillon et D l’écart-type de l’échantillon.

> **Remarque**: Nous omettons également la discussion d’un concept important : les [degrés de liberté](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), qui sont importants dans le contexte de la loi de Student. Vous pouvez consulter des ouvrages de statistique plus complets pour approfondir ce concept.

Un exemple de calcul d’un intervalle de confiance pour les poids et les tailles est présenté dans les [notebooks associés](notebook.ipynb).

| p | Poids moyen |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Les poids sont exprimés en livres et les tailles en pouces. Le fichier TSV fourni stocke **la taille avant le poids**. Nous omettons le poids manquant plutôt que d’inventer une valeur à partir du joueur précédent ; 1 033 poids observés contribuent à ces intervalles.

On remarque que plus le niveau de confiance est élevé, plus l’intervalle de confiance est large. 

## Tests d’hypothèse 

Dans notre jeu de données sur les joueurs de baseball, on trouve différents postes, qui peuvent être résumés ci-dessous (consultez le [notebook associé](notebook.ipynb) pour voir comment ce tableau peut être calculé):

| Poste | Taille | Poids | Effectif |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

On remarque que la taille moyenne des joueurs de première base est supérieure à celle des joueurs de deuxième base. Nous pourrions donc être tentés de conclure que **les joueurs de première base sont plus grands que ceux de deuxième base**.

> Cette affirmation s’appelle **une hypothèse**, car nous ne savons pas si elle est réellement vraie ou non.

Cependant, il n’est pas toujours évident de savoir si nous pouvons tirer cette conclusion. Comme nous l’avons vu plus haut, chaque moyenne est associée à un intervalle de confiance ; cette différence pourrait donc simplement être une erreur statistique. Il nous faut une méthode plus formelle pour tester notre hypothèse.

Calculons séparément les intervalles de confiance des tailles des joueurs de première et de deuxième base :

| Niveau de confiance | Joueurs de première base | Joueurs de deuxième base |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Les intervalles affichés ne se chevauchent pas, ce qui suggère une différence. Comparer des intervalles distincts ne revient pas à tester une différence, et aucune de ces approches ne prouve une affirmation concernant chaque joueur ou l’ensemble de la population.

Plus formellement, le problème que nous cherchons à résoudre consiste à déterminer si **deux distributions de probabilité sont identiques**, ou, du moins, si elles ont les mêmes paramètres. Selon la distribution, nous devons utiliser des tests différents. Si nous savons que nos distributions sont normales, nous pouvons appliquer le **[test t de Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Ici, nous utilisons le **test t de Welch pour deux échantillons**, qui ne suppose pas que les variances des populations sont égales. Son hypothèse nulle est que les tailles moyennes des deux populations sont égales. La statistique t exprime la différence observée entre les moyennes relativement à son erreur standard estimée.

La fonction de SciPy `ttest_ind(..., equal_var=False)` renvoie une statistique t et une valeur p bilatérale. La valeur p est la probabilité, **si l’hypothèse nulle et les hypothèses du test sont vérifiées**, , d’obtenir un résultat au moins aussi extrême que celui observé. Ce n’est pas la probabilité que l’hypothèse nulle soit vraie. Choisissez un seuil de signification avant le test et indiquez la différence en pouces ainsi que la valeur p.

Par exemple, la comparaison des tailles des joueurs de première et de deuxième base donne les résultats suivants : 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

La faible valeur p constitue un indice contre l’égalité des tailles moyennes, sous réserve des hypothèses du test. Dans cet échantillon, les joueurs de première base mesurent en moyenne environ 2,64 pouces de plus. Cette comparaison observationnelle ne démontre pas que le fait de jouer à un poste donné entraîne une différence de taille.

Il existe également d’autres types d’hypothèses que nous pourrions vouloir tester, par exemple :

* Évaluer si les données observées sont compatibles avec une distribution spécifiée ; ne pas rejeter l’hypothèse ne prouve pas que cette distribution est la bonne.
* Tester une moyenne de population par rapport à une valeur spécifiée
* Comparer les moyennes de plusieurs échantillons (par exemple, quelle est la différence de niveau de bonheur entre les différents groupes d’âge)

## Loi des grands nombres et théorème central limite

Le **théorème central limite** explique pourquoi les moyennes peuvent être approximées par une loi normale. Pour des observations indépendantes et identiquement distribuées, ayant une moyenne finie &mu; et une variance positive finie &sigma;<sup>2</sup>, la moyenne d’échantillon standardisée tend vers une loi normale lorsque N augmente. Pour N suffisamment grand, la moyenne d’échantillon `(X₁ + ... + Xₙ)/N` suit approximativement une loi normale de moyenne &mu; et de variance &sigma;<sup>2</sup>/N.

> Ce résultat concerne la distribution des moyennes d’échantillons répétées, et non celle des observations d’origine. Il ne s’applique pas aux observations arbitrairement dépendantes ni aux distributions de variance infinie sans conditions supplémentaires.

La **loi des grands nombres** est un résultat distinct : sous certaines hypothèses, la moyenne d’échantillon se rapproche autant que l’on veut de &mu; à mesure que la taille de l’échantillon augmente. Elle ne garantit pas une égalité exacte pour un échantillon fini.

## Covariance et corrélation

L’une des tâches de la science des données consiste à trouver des relations entre les données. Nous disons que deux suites sont **corrélées** lorsqu’elles présentent un comportement similaire au même moment, c’est-à-dire qu’elles augmentent ou/diminuent simultanément, ou que l’une augmente lorsque l’autre diminue, et inversement. Autrement dit, il semble exister une relation entre les deux suites.

> Une corrélation seule n’établit pas de lien de causalité. Des variables confondantes, des effets de sélection et le hasard peuvent produire une association. Tracez les données et examinez la manière dont elles ont été recueillies avant d’interpréter une corrélation.

 Mathématiquement, le concept principal qui exprime la relation entre deux variables aléatoires est la **covariance**, qui se calcule ainsi : Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Nous calculons l’écart de chaque variable par rapport à sa moyenne, puis nous multiplions ces écarts. Si les deux variables s’écartent de leur moyenne dans le même sens, leur produit est toujours positif, ce qui donne une covariance positive. Si les deux variables s’écartent dans des sens opposés (c’est-à-dire si l’une est inférieure à la moyenne lorsque l’autre lui est supérieure), les produits sont toujours négatifs, ce qui donne une covariance négative. Si les écarts ne dépendent pas l’un de l’autre, leur somme sera approximativement nulle.

La covariance dépend des unités de mesure. En divisant par les deux écarts-types, on obtient la **corrélation de Pearson**, comprise entre -1 et 1 lorsque les deux variables ont une variance non nulle. Les valeurs 1 et -1 indiquent des relations linéaires positives et négatives parfaites ; 0 signifie qu’il n’y a pas de relation linéaire, **et non qu’il y a indépendance**. Par exemple, X et X² peuvent avoir une corrélation nulle lorsque la distribution de X est symétrique, tout en étant dépendantes.

**Exemple**: Nous pouvons calculer la corrélation entre le poids et la taille des joueurs de baseball à partir du jeu de données mentionné ci-dessus :

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

On obtient ainsi une **matrice de corrélation** comme celle-ci :

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Dans une matrice de corrélation C, C<sub>ij</sub> est la corrélation entre les variables S<sub>i</sub> et S<sub>j</sub>. Les éléments diagonaux valent 1 lorsque la variable présente une variance non nulle et qu’un nombre suffisant d’observations valides est disponible. Les colonnes constantes ou comportant trop peu d’observations peuvent plutôt produire des éléments (`NaN`) non définis.

Dans notre cas, la valeur 0,53 indique qu’il existe une certaine corrélation entre le poids et la taille d’une personne. Nous pouvons également tracer une valeur en fonction de l’autre afin de visualiser cette relation :

![Relation entre le poids et la taille](../../../../translated_images/fr/weight-height-relationship.3f06bde4ca2aba99.webp)

> Vous trouverez d’autres exemples de corrélation et de covariance dans le [notebook associé](notebook.ipynb).

## Conclusion

Dans cette section, nous avons appris :

* les propriétés statistiques fondamentales des données, comme la moyenne, la variance, le mode et les quartiles
* différentes distributions de variables aléatoires, notamment la loi normale
* comment trouver la corrélation entre différentes propriétés
* comment utiliser des tests statistiques pour évaluer les éléments en faveur d’hypothèses, sans prétendre les prouver,
* comment calculer des intervalles de confiance pour une variable aléatoire à partir d’un échantillon de données

Bien que cette liste des sujets abordés en probabilités et en statistique soit loin d’être exhaustive, elle devrait vous permettre de bien commencer ce cours.

## 🚀 Défi

Utilisez le code d’exemple du notebook pour tester les autres hypothèses suivantes : 

1. Les joueurs de première base sont plus âgés que ceux de deuxième base
2. Les joueurs de première base sont plus grands que ceux de troisième base
3. Les arrêts-courts sont plus grands que les joueurs de deuxième base

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Révision et étude autonome

Les probabilités et les statistiques constituent un domaine si vaste qu’il mérite un cours à part entière. Si vous souhaitez approfondir la théorie, vous pouvez poursuivre votre lecture avec les ouvrages suivants :

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) de l’université de New York propose d’excellentes notes de cours [Probabilités et statistiques pour la science des données](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (disponible en ligne)
1. [Peter et Andrew Bruce. Statistiques pratiques pour les scientifiques des données.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[code d’exemple en R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistiques pour la science des données](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[code d’exemple en R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Devoir

[Petite étude sur le diabète](assignment.md)

## Crédits

Cette leçon a été rédigée avec ♥️ par [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->