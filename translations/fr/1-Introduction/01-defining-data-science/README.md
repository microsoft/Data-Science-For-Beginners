# Définir la science des données

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Définir la science des données - _Croquis de [@nitya](https://twitter.com/nitya)_               |

---

[![Vidéo : définir la science des données](../../../../translated_images/fr/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz préparatoire](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Qu’est-ce qu’une donnée ?
Dans notre vie quotidienne, nous sommes constamment entourés de données. Le texte que vous lisez en ce moment est une donnée. La liste des numéros de téléphone de vos amis dans votre smartphone est une donnée, tout comme l’heure affichée sur votre montre. En tant qu’êtres humains, nous utilisons naturellement les données en comptant l’argent que nous avons ou en écrivant des lettres à nos amis.

Cependant, les données sont devenues beaucoup plus importantes avec la création des ordinateurs. Le rôle principal des ordinateurs est d’effectuer des calculs, mais ils ont besoin de données pour fonctionner. Nous devons donc comprendre comment les ordinateurs stockent et traitent les données.

Avec l’apparition d’Internet, le rôle des ordinateurs en tant qu’appareils de gestion des données s’est accru. Si vous y réfléchissez, nous utilisons désormais de plus en plus les ordinateurs pour traiter et communiquer des données, plutôt que pour effectuer des calculs à proprement parler. Lorsque nous envoyons un e-mail à un ami ou que nous recherchons une information sur Internet, nous créons, stockons, transmettons et manipulons essentiellement des données.
> Vous souvenez-vous de la dernière fois où vous avez utilisé un ordinateur pour effectuer réellement un calcul ? 

## Qu’est-ce que la science des données ?

Sur [Wikipédia](https://en.wikipedia.org/wiki/Data_science), **la science des données** est définie comme *un domaine scientifique qui utilise des méthodes scientifiques pour extraire des connaissances et des perspectives à partir de données structurées et non structurées, et appliquer ces connaissances et ces perspectives exploitables dans un large éventail de domaines d’application*. 

Cette définition met en évidence les aspects importants suivants de la science des données :

* L’objectif principal de la science des données est d’ **extraire des connaissances** à partir des données, autrement dit de les **comprendre** et d’y découvrir des relations cachées pour construire un **modèle**.
* La science des données utilise des **méthodes scientifiques**, telles que les probabilités et les statistiques. En fait, lorsque le terme *science des données* a été introduit pour la première fois, certaines personnes ont affirmé que la science des données n’était qu’un nouveau nom à la mode pour désigner les statistiques. Aujourd’hui, il est évident que ce domaine est beaucoup plus vaste.    
* Les connaissances obtenues doivent être appliquées afin de produire des **perspectives exploitables**, c’est-à-dire des perspectives pratiques que vous pouvez appliquer à des situations réelles en entreprise.
* Nous devons pouvoir travailler à la fois sur des données **structurées** et **non structurées** . Nous reviendrons sur les différents types de données plus tard dans le cours.
* **Le domaine d’application** est un concept important, et les scientifiques des données doivent souvent posséder au moins une certaine expertise dans le domaine concerné, par exemple la finance, la médecine ou le marketing.

> Un autre aspect important de la science des données est l’étude de la manière dont les données peuvent être collectées, stockées et traitées à l’aide d’ordinateurs. Si les statistiques nous fournissent des bases mathématiques, la science des données applique des concepts mathématiques pour tirer des conclusions à partir des données.

L’une des façons (attribuée à [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) d’envisager la science des données consiste à la considérer comme un paradigme scientifique distinct :
* **Empirique**, où l’on s’appuie principalement sur des observations et les résultats d’expériences
* **Théorique**, où de nouveaux concepts émergent des connaissances scientifiques existantes
* **Computationnel**, où l’on découvre de nouveaux principes à partir d’expériences computationnelles
* **Fondé sur les données**, où l’on découvre des relations et des modèles dans les données  

## Autres domaines connexes

Comme les données sont omniprésentes, la science des données est elle-même un vaste domaine qui touche à de nombreuses autres disciplines.

<dl>
<dt>Bases de données</dt>
<dd>
Un aspect essentiel à prendre en compte est <b>la manière de stocker</b> les données, c’est-à-dire de les structurer de façon à accélérer leur traitement. Il existe différents types de bases de données qui stockent des données structurées et non structurées, que <a href="../../2-Working-With-Data/README.md">nous étudierons dans notre cours</a>.
</dd>
<dt>Big Data</dt>
<dd>
Nous devons souvent stocker et traiter de très grandes quantités de données ayant une structure relativement simple. Il existe des approches et des outils spécifiques pour stocker ces données de façon distribuée sur un cluster d’ordinateurs et les traiter efficacement.
</dd>
<dt>Apprentissage automatique</dt>
<dd>
Une façon de comprendre les données consiste à <b>construire un modèle</b> capable de prédire le résultat souhaité. La création de modèles à partir de données s’appelle l’ <b>apprentissage automatique</b>. Vous pouvez consulter notre programme de formation <a href="https://aka.ms/ml-beginners">Apprentissage automatique pour débutants</a> pour en savoir plus.
</dd>
<dt>Intelligence artificielle</dt>
<dd>
L’intelligence artificielle (IA) s’appuie également sur les données et consiste à construire des modèles très complexes qui imitent les processus de pensée humains. L’apprentissage automatique est un domaine de l’IA. Les méthodes d’IA nous permettent souvent de transformer des données non structurées (par exemple le langage naturel) en perspectives structurées.
</dd>
<dt>Visualisation</dt>
<dd>
De grandes quantités de données sont incompréhensibles pour un être humain, mais une fois que nous créons des visualisations utiles à partir de ces données, nous pouvons mieux les comprendre et en tirer des conclusions. Il est donc important de connaître différentes façons de visualiser l’information — un sujet que nous aborderons dans la <a href="../../3-Data-Visualization/README.md">section 3</a> de notre cours. Les domaines connexes comprennent également les <b>infographies</b>, ainsi que l’ <b>interaction humain-machine</b> en général. 
</dd>
</dl>

## Types de données

Comme nous l’avons déjà mentionné, les données sont partout. Il suffit de les recueillir de la bonne façon!  Il est utile de distinguer les données **structurées** et **non structurées** . Les premières sont généralement représentées sous une forme bien organisée, souvent sous la forme d’un tableau ou de plusieurs tableaux, tandis que les secondes ne sont qu’un ensemble de fichiers. On peut aussi parfois parler de données **semi-structurées** , qui possèdent une certaine structure, mais dont la forme peut varier considérablement.

| Structurées                                                                   | Semi-structurées                                                                                | Non structurées                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste de personnes avec leurs numéros de téléphone                                      | Pages Wikipédia avec des liens                                                                     | Texte de l’Encyclopædia Britannica        |
| Température de toutes les pièces d’un bâtiment, relevée chaque minute pendant les 20 dernières années | Collection d’articles scientifiques au format JSON comprenant les auteurs, la date de publication et le résumé | Partage de fichiers contenant des documents d’entreprise     |
| Données sur l’âge et le genre de toutes les personnes qui entrent dans le bâtiment                  | Pages Internet                                                                                 | Flux vidéo brut d’une caméra de surveillance |

## Où trouver des données

Il existe de nombreuses sources de données possibles, et il serait impossible de toutes les énumérer! Cependant, citons quelques endroits typiques où trouver des données :

* **Structurées**
  - **Internet des objets** (IoT), y compris les données provenant de différents capteurs, comme les capteurs de température ou de pression, fournit une grande quantité de données utiles. Par exemple, si un immeuble de bureaux est équipé de capteurs IoT, nous pouvons contrôler automatiquement le chauffage et l’éclairage afin de réduire les coûts. 
  - **Enquêtes** que nous demandons aux utilisateurs de remplir après un achat ou après avoir visité un site Web.
  - **L’analyse du comportement** peut, par exemple, nous aider à comprendre jusqu’où un utilisateur navigue sur un site et quelle est la raison la plus fréquente pour laquelle il le quitte.
* **Non structurées**
  - **Les textes** peuvent être une riche source d’informations, par exemple pour obtenir un **score de sentiment**, global ou extraire des mots-clés et une signification sémantique.
  - **Les images** ou les **vidéos**. Une vidéo provenant d’une caméra de surveillance peut servir à estimer la circulation sur une route et à informer les gens des risques d’embouteillage.
  - Les journaux **de serveur Web** peuvent nous aider à déterminer quelles pages de notre site sont les plus consultées et pendant combien de temps.
* Semi-structurées
  - **Les graphes de réseaux sociaux** peuvent être d’excellentes sources d’information sur la personnalité des utilisateurs et sur la capacité potentielle à diffuser des informations.
  - Lorsque nous avons un ensemble de photos prises lors d’une fête, nous pouvons essayer d’extraire des données sur la **dynamique de groupe** en créant un graphe des personnes qui se prennent mutuellement en photo.

En connaissant les différentes sources de données possibles, vous pouvez imaginer divers scénarios où des techniques de science des données peuvent être appliquées pour mieux comprendre une situation et améliorer les processus d’entreprise. 

## Ce que l’on peut faire avec les données

En science des données, nous nous intéressons aux étapes suivantes du parcours des données :

<dl>
<dt>1) Acquisition des données</dt>
<dd>
La première étape consiste à collecter les données. Dans bien des cas, le processus est simple, par exemple lorsque des données sont envoyées à une base de données par une application Web. Parfois, cependant, il faut recourir à des techniques spécifiques. Par exemple, le volume de données provenant de capteurs IoT peut être considérable, et il est recommandé d’utiliser des points de terminaison de mise en mémoire tampon, comme IoT Hub, pour collecter toutes les données avant de les traiter.
</dd>
<dt>2) Stockage des données</dt>
<dd>
Le stockage des données peut être difficile, surtout lorsqu’il s’agit de mégadonnées. Lorsqu’on décide comment stocker les données, il est judicieux d’anticiper la façon dont on voudra les interroger plus tard. Il existe plusieurs façons de stocker les données :
<ul>
<li>Une base de données relationnelle stocke un ensemble de tables et utilise un langage spécifique appelé SQL pour les interroger. En général, les tables sont organisées en différents groupes appelés schémas. Dans bien des cas, il faut convertir les données depuis leur forme d’origine pour les adapter au schéma.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Une base de données NoSQL</a> comme <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, n’impose pas de schéma aux données et permet de stocker des données plus complexes, par exemple des documents JSON hiérarchiques ou des graphes. Cependant, les bases de données NoSQL n’offrent pas les riches capacités d’interrogation de SQL et ne peuvent pas assurer l’intégrité référentielle, c’est-à-dire appliquer les règles de structuration des données dans les tables et régir les relations entre celles-ci.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Le stockage en lac de données</a> sert à conserver de grandes collections de données brutes et non structurées. Les lacs de données sont souvent utilisés avec les mégadonnées, lorsque toutes les données ne peuvent pas tenir sur une seule machine et doivent être stockées et traitées par un cluster de serveurs. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> est le format de données souvent utilisé avec les mégadonnées.</li> 
</ul>
</dd>
<dt>3) Traitement des données</dt>
<dd>
C’est la partie la plus passionnante du parcours des données : elle consiste à convertir les données depuis leur forme d’origine vers une forme qui peut être utilisée pour la visualisation/ou l’entraînement de modèles. Lorsqu’on travaille avec des données non structurées, comme du texte ou des images, il peut être nécessaire d’utiliser des techniques d’IA pour en extraire des <b>caractéristiques</b> , et ainsi les convertir en données structurées.
</dd>
<dt>4) Visualisation / Interprétation humaine</dt>
<dd>
Bien souvent, pour comprendre les données, nous devons les visualiser. En disposant de différentes techniques de visualisation, nous pouvons trouver la représentation la plus adaptée pour faire ressortir une information. Les scientifiques des données doivent souvent « jouer avec les données », les visualiser à plusieurs reprises et rechercher des relations. Nous pouvons également utiliser des techniques statistiques pour tester une hypothèse ou établir une corrélation entre différents ensembles de données.   
</dd>
<dt>5) Entraînement d’un modèle prédictif</dt>
<dd>
Puisque l’objectif ultime de la science des données est de pouvoir prendre des décisions fondées sur les données, nous pouvons utiliser les techniques d’ <a href="http://github.com/microsoft/ml-for-beginners">apprentissage automatique</a> pour construire un modèle prédictif. Nous pouvons ensuite l’utiliser pour faire des prédictions à partir de nouveaux jeux de données de structure similaire.
</dd>
</dl>

Bien sûr, selon les données concernées, certaines étapes peuvent être omises (par exemple lorsque les données sont déjà dans la base de données ou lorsque l’entraînement d’un modèle n’est pas nécessaire), et certaines étapes peuvent être répétées plusieurs fois (comme le traitement des données).

## Numérisation et transformation numérique

Au cours de la dernière décennie, de nombreuses entreprises ont commencé à comprendre l’importance des données dans la prise de décisions. Pour appliquer les principes de la science des données à la gestion d’une entreprise, il faut d’abord collecter des données, c’est-à-dire traduire les processus d’entreprise sous forme numérique. C’est ce qu’on appelle la **numérisation**.  Appliquer des techniques de science des données à ces données pour orienter les décisions peut entraîner des gains de productivité considérables (voire une réorientation de l’entreprise), appelée **transformation numérique**.

Prenons un exemple. Supposons que nous ayons un cours de science des données (comme celui-ci) que nous proposons en ligne à des étudiants et que nous souhaitions l’améliorer grâce à la science des données. Comment faire ?

Nous pouvons commencer par nous demander : « Que peut-on numériser ? » La solution la plus simple serait de mesurer le temps que chaque étudiant met à terminer chaque module et d’évaluer les connaissances acquises à l’aide d’un questionnaire à choix multiples à la fin de chaque module. En calculant la moyenne du temps nécessaire pour chaque module, tous étudiants confondus, nous pouvons déterminer quels modules posent le plus de difficultés aux étudiants et chercher à les simplifier.

> Vous pourriez faire valoir que cette approche n’est pas idéale, car les modules peuvent être de longueurs différentes. Il serait probablement plus juste de diviser le temps par la longueur du module (en nombre de caractères), puis de comparer ces valeurs.

Lorsque nous commençons à analyser les résultats de tests à choix multiples, nous pouvons essayer de déterminer quels concepts les étudiants ont du mal à comprendre, et utiliser ces informations pour améliorer le contenu. Pour cela, nous devons concevoir les tests de manière à ce que chaque question corresponde à un concept ou à un bloc de connaissances donné.

Si nous voulons aller encore plus loin, nous pouvons représenter le temps consacré à chaque module en fonction de la catégorie d’âge des étudiants. Nous pourrions découvrir que, pour certaines catégories d’âge, il faut un temps excessivement long pour terminer le module, ou que les étudiants abandonnent avant de l’avoir terminé. Cela peut nous aider à formuler des recommandations d’âge pour le module et à réduire l’insatisfaction des personnes due à des attentes erronées.

## 🚀 Défi

Dans ce défi, nous allons essayer de trouver des concepts liés au domaine de la science des données en examinant des textes. Nous allons télécharger et traiter un article Wikipédia sur la science des données, puis créer un nuage de mots comme celui-ci :

![Nuage de mots sur la science des données](../../../../translated_images/fr/ds_wordcloud.664a7c07dca57de0.webp)

Consultez [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') pour parcourir le code. Vous pouvez également exécuter le code et voir en temps réel comment il effectue toutes les transformations de données. 

> Si vous ne savez pas comment exécuter du code dans un Jupyter Notebook, consultez [cet article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Exercices

* **Tâche 1** : Modifiez le code ci-dessus pour trouver des concepts associés aux domaines du **Big Data** et de l’**apprentissage automatique**
* **Tâche 2** : [Réfléchir à des scénarios de science des données](assignment.md)

## Crédits

Cette leçon a été rédigée avec ♥️ par [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->