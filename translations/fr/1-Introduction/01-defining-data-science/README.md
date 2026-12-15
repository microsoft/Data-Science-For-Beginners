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
Un élément essentiel est <b>la manière de stocker</b> les données, c’est-à-dire la façon de les structurer pour permettre un traitement plus rapide. Il existe différents types de bases de données qui stockent des données structurées et non structurées, que <a href="../../2-Working-With-Data/README.md">nous étudierons dans notre cours</a>.
</dd>
<dt>Mégadonnées</dt>
<dd>
Nous devons souvent stocker et traiter de très grandes quantités de données ayant une structure relativement simple. Il existe des approches et des outils spécifiques pour stocker ces données de manière distribuée sur un cluster d’ordinateurs et les traiter efficacement.
</dd>
<dt>Apprentissage automatique</dt>
<dd>
Une façon de comprendre les données consiste à <b>construire un modèle</b> capable de prédire un résultat souhaité. Le développement de modèles à partir de données s’appelle <b>apprentissage automatique</b>. Vous pouvez consulter notre <a href="https://aka.ms/ml-beginners">Programme d’apprentissage automatique pour débutants</a> pour en savoir plus.
</dd>
<dt>Intelligence artificielle</dt>
<dd>
L’intelligence artificielle (IA) développe des systèmes qui accomplissent des tâches telles que le raisonnement, la perception et le traitement du langage. Certaines approches utilisent des modèles appris ; d’autres, des règles explicites. L’apprentissage automatique est un domaine de l’IA. Ces systèmes peuvent aider à extraire des informations structurées à partir de textes ou d’images, mais leurs prédictions ne démontrent pas une compréhension semblable à celle des humains.
</dd>
<dt>Visualisation</dt>
<dd>
De très grandes quantités de données sont incompréhensibles pour un être humain, mais lorsque nous créons des visualisations utiles à partir de ces données, nous pouvons mieux les comprendre et en tirer des conclusions. Il est donc important de connaître de nombreuses façons de visualiser l’information — un sujet que nous aborderons dans la <a href="../../3-Data-Visualization/README.md">section 3</a> de notre cours. Les domaines connexes comprennent également <b>l’infographie</b>, ainsi que <b>l’interaction humain-machine</b> en général. 
</dd>
</dl>

## Types de données

Comme nous l’avons déjà mentionné, les données sont partout. Il est utile de distinguer entre les représentations de type **structuré** et **non structuré** . Les données structurées suivent un schéma défini, souvent sous la forme d’un tableau ou d’un ensemble de tableaux. Le contenu non structuré, comme un texte suivi ou une image, ne suit pas directement un schéma tabulaire. **Les données semi-structurées** utilisent des caractéristiques telles que des champs nommés ou des balises, sans nécessairement partager une disposition de tableau unique. Un fichier peut contenir chacune de ces représentations.

| Structuré                                                                   | Semi-structuré                                                                                | Non structuré                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste de personnes avec leurs numéros de téléphone                                      | Pages Wikipédia avec des liens                                                                     | Texte de l’Encyclopædia Britannica        |
| Température dans toutes les pièces d’un bâtiment, relevée chaque minute au cours des 20 dernières années | Collection d’articles scientifiques au format JSON avec les auteurs, la date de publication et le résumé | Partage de fichiers contenant des documents d’entreprise     |
| Nombre de visiteurs entrant dans un bâtiment par heure                              | Pages Internet                                                                                 | Images utilisées avec autorisation             |

## Où trouver des données

Il existe de nombreuses sources de données possibles, et il serait impossible de toutes les énumérer! Cependant, citons quelques endroits typiques où trouver des données :

* **Structurées**
  - **Internet des objets** (IoT), qui fournit de nombreuses données utiles, notamment des données provenant de différents capteurs, tels que des capteurs de température ou de pression. Par exemple, si un immeuble de bureaux est équipé de capteurs IoT, nous pouvons contrôler automatiquement le chauffage et l’éclairage afin de réduire les coûts au minimum. 
  - **Enquêtes** que nous demandons aux utilisateurs de remplir après un achat ou après avoir visité un site web.
  - **Analyse du comportement** peut, par exemple, nous aider à comprendre jusqu’où un utilisateur explore un site et quelle est la raison habituelle pour laquelle il le quitte.
* **Non structurées**
  - **Textes** peuvent être une riche source d’informations, comme un **score global de sentiment**, ou l’extraction de mots-clés et de sens sémantique.
  - **Images** ou **vidéo**. Une vidéo provenant d’une caméra de surveillance peut servir à estimer la circulation sur la route et à informer les gens des éventuels embouteillages.
* **Semi-structurées**
  - Serveur web **journaux**, tels que des enregistrements JSON, peuvent aider à compter les requêtes vers différentes pages. L’horodatage d’une requête ne permet pas à lui seul de savoir combien de temps une personne a passé à lire une page.
  - **Enregistrements des réseaux sociaux** peuvent décrire les liens et les interactions. Ils ne permettent pas d’établir la personnalité ou les intentions d’une personne. Ne collectez et n’analysez des données personnelles qu’à des fins appropriées et avec l’autorisation nécessaire.

En connaissant les différentes sources de données possibles, vous pouvez imaginer divers scénarios où des techniques de science des données peuvent être appliquées pour mieux comprendre une situation et améliorer les processus d’entreprise. 

## Ce que l’on peut faire avec les données

En science des données, nous nous intéressons aux étapes suivantes du parcours des données :

<dl>
<dt>1) Acquisition des données</dt>
<dd>
La première étape consiste à collecter les données. Dans de nombreux cas, le processus peut être simple, par exemple lorsque des données sont transmises à une base de données par une application Web. Parfois, cependant, il faut recourir à des techniques particulières. Par exemple, le volume des données provenant de capteurs IoT peut être considérable ; il est donc recommandé d’utiliser des points de terminaison de mise en mémoire tampon, tels qu’IoT Hub, pour collecter toutes les données avant de les traiter.
</dd>
<dt>2) Stockage des données</dt>
<dd>
Le stockage des données peut être difficile, surtout lorsqu’il s’agit de mégadonnées. Pour décider comment stocker les données, il est judicieux d’anticiper la manière dont vous souhaiterez les interroger par la suite. Il existe plusieurs façons de stocker les données :
<ul>
<li>Une base de données relationnelle stocke un ensemble de tables et utilise un langage spécialisé appelé SQL pour les interroger. En général, les tables sont organisées en différents groupes appelés schémas. Il faut souvent convertir les données depuis leur forme d’origine pour les adapter au schéma.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> Les systèmes peuvent stocker des documents, des paires clé-valeur, des graphes ou d’autres modèles. Par exemple, Azure Cosmos DB for NoSQL stocke des documents JSON et prend en charge les requêtes de type SQL. La validation des schémas, les jointures et les contraintes relationnelles varient selon le produit ; un schéma flexible ne dispense pas de valider les données.</li>
<li>Un <a href="https://en.wikipedia.org/wiki/Data_lake">lac de données</a> peut contenir des données structurées, semi-structurées et non structurées, sous leur forme d’origine ou après traitement. Les grands ensembles de données peuvent nécessiter un traitement distribué. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, par exemple, est un format orienté colonnes destiné aux données tabulaires structurées, souvent stockées dans un lac de données.</li>
</ul>
</dd>
<dt>3) Traitement des données</dt>
<dd>
C’est la partie la plus passionnante du parcours des données, qui consiste à convertir les données depuis leur forme d’origine en une forme utilisable pour la visualisation/l’entraînement de modèles. Lorsqu’on traite des données non structurées, telles que du texte ou des images, il peut être nécessaire d’utiliser des techniques d’IA pour en extraire <b>des caractéristiques</b> et ainsi les convertir en données structurées.
</dd>
<dt>4) Visualisation / Perspectives humaines</dt>
<dd>
Bien souvent, pour comprendre les données, il faut les visualiser. Différentes visualisations peuvent révéler des tendances, des lacunes ou des valeurs surprenantes. Les techniques statistiques aident à évaluer des hypothèses et à quantifier les associations, mais une corrélation observée ne permet pas d’établir un lien de causalité.
</dd>
<dt>5) Entraînement d’un modèle prédictif</dt>
<dd>
Puisque la science des données a pour objectif ultime de permettre de prendre des décisions fondées sur les données, nous pouvons vouloir utiliser les techniques de <a href="http://github.com/microsoft/ml-for-beginners">l’apprentissage automatique</a> pour créer un modèle prédictif. Nous pouvons ensuite l’utiliser pour effectuer des prédictions à partir de nouveaux jeux de données de structure similaire.
</dd>
</dl>

Bien sûr, selon les données concernées, certaines étapes peuvent être omises (par exemple lorsque les données sont déjà dans la base de données ou lorsque l’entraînement d’un modèle n’est pas nécessaire), et certaines étapes peuvent être répétées plusieurs fois (comme le traitement des données).

## Numérisation et transformation numérique

Au cours de la dernière décennie, de nombreuses entreprises ont commencé à comprendre l’importance des données dans la prise de décisions. Pour appliquer les principes de la science des données à la gestion d’une entreprise, il faut d’abord collecter des données, c’est-à-dire traduire les processus d’entreprise sous forme numérique. C’est ce qu’on appelle la **numérisation**.  Appliquer des techniques de science des données à ces données pour orienter les décisions peut entraîner des gains de productivité considérables (voire une réorientation de l’entreprise), appelée **transformation numérique**.

Prenons un exemple. Supposons que nous ayons un cours de science des données (comme celui-ci) que nous proposons en ligne à des étudiants et que nous souhaitions l’améliorer grâce à la science des données. Comment faire ?

Nous pouvons commencer par nous demander : « Que peut-on numériser ? » La solution la plus simple serait de mesurer le temps que chaque étudiant met à terminer chaque module et d’évaluer les connaissances acquises à l’aide d’un questionnaire à choix multiples à la fin de chaque module. En calculant la moyenne du temps nécessaire pour chaque module, tous étudiants confondus, nous pouvons déterminer quels modules posent le plus de difficultés aux étudiants et chercher à les simplifier.

> Vous pourriez faire valoir que cette approche n’est pas idéale, car les modules peuvent être de longueurs différentes. Il serait probablement plus juste de diviser le temps par la longueur du module (en nombre de caractères), puis de comparer ces valeurs.

Lorsque nous commençons à analyser les résultats de tests à choix multiples, nous pouvons essayer de déterminer quels concepts les étudiants ont du mal à comprendre, et utiliser ces informations pour améliorer le contenu. Pour cela, nous devons concevoir les tests de manière à ce que chaque question corresponde à un concept ou à un bloc de connaissances donné.

Nous pourrions également comparer les tendances en matière de réussite selon les conditions d’apprentissage, par exemple le type d’appareil utilisé ou l’accès à un espace d’étude calme, lorsque ces informations peuvent être recueillies de manière appropriée. Le temps nécessaire pour terminer ne mesure pas à lui seul les capacités : l’expérience préalable, l’accessibilité, les interruptions et la connectivité peuvent tous avoir une incidence. Combinez ces mesures avec les commentaires volontaires des apprenants avant de modifier le cours, plutôt que d’exclure des apprenants en fonction de leur âge ou d’une autre catégorie démographique.

## Objectifs pédagogiques et prérequis

Vous décrirez le processus de science des données, distinguerez une observation d’une conclusion justifiée et suivrez un exemple de texte, de son acquisition à sa visualisation. Aucune connaissance préalable en statistiques n’est requise ; des bases en Python sont utiles pour le notebook facultatif. Utilisez le [guide d’installation principal](../../INSTALLATION.md).

Avant de collecter des données, définissez un objectif, les autorisations nécessaires et une durée de conservation. Une analyse utile peut s’arrêter à une visualisation claire ou à une décision ; il n’est pas toujours nécessaire d’entraîner un modèle prédictif.

## 🚀 Défi

### Configuration et résultat attendu

Suivez le guide principal d’ [installation](../../INSTALLATION.md) et installez ses dépendances avant de sélectionner le noyau de votre notebook. Exécutez chaque notebook depuis son propre répertoire. Par défaut, l’accès à Wikipédia en direct est requis ; le notebook explique comment fournir un article HTML enregistré avec `WIKIPEDIA_HTML` en mode hors ligne. Un article indisponible constitue une étape d’acquisition bloquée, et non une analyse réussie mais vide.

Le notebook produit un texte d’article non vide, des scores de mots-clés, un graphique à barres et un nuage de mots dans `outputs` (ou `COURSE_OUTPUT_DIR`). Il n’écrase jamais l’illustration suivie dans le contrôle de version. Le [notebook de référence](solution/notebook.ipynb) analyse l’apprentissage automatique ; les classements dépendent de l’article récupéré. Comparez au moins trois expressions et expliquez pourquoi un score de mot-clé n’est pas une conclusion scientifique.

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