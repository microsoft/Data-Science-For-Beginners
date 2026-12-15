# Guide d’étude : gagnez en confiance avec les données

Bienvenue! Vous n’avez pas besoin de comprendre tout le domaine de la science des données avant
de commencer. Partez d’une question qui vous tient à cœur, étudiez un petit exemple,
et servez-vous de ce que vous apprenez pour poser une meilleure question.

Ce guide vous aide à parcourir le [programme de 20 leçons](README.md#lessons).
Il accompagne les leçons, mais ne remplace pas leurs explications, leurs
jeux de données, leurs quiz ni leurs devoirs. Prenez vos propres notes au fur et à mesure.

## Introduction

La science des données s’appuie sur des observations pour étudier des questions. Par exemple, une liste
de températures quotidiennes peut vous aider à décrire une semaine, mais elle ne peut pas expliquer toutes les
raisons pour lesquelles le temps a changé. Apprendre à distinguer ce que les données montrent de ce qu’
elles ne permettent pas d’établir est aussi important qu’apprendre à écrire du code.

Vous passerez des questions et de l’utilisation responsable des données à leur préparation, aux graphiques
et à la communication. Les leçons suivantes présentent les services cloud et l’apprentissage automatique,
où un programme apprend des schémas à partir d’exemples. Commencez par les
activités locales ; vous n’avez pas besoin d’un compte Azure pour débuter.

## Objectifs d’apprentissage

L’objectif est d’expliquer vos choix, et pas seulement de reproduire un résultat. Un résultat utile
comprend la question, les données utilisées, les étapes suivies et les limites
de votre conclusion.

Servez-vous des objectifs suivants pour évaluer vos progrès. Si l’un d’eux vous semble encore peu familier,
revenez à la leçon correspondante et essayez un exemple plus simple avant de continuer.

- **Poser une question utile**: Déterminez ce que vous voulez apprendre et si les
  observations disponibles peuvent aider à y répondre.
- **Utiliser les données de façon responsable**: Vérifiez les autorisations, la confidentialité et les biais possibles,
  c’est-à-dire une distorsion systématique des données ou de leur interprétation.
- **Préparer et explorer les observations**: Repérez les valeurs manquantes, comparez les groupes et
  choisissez des calculs adaptés à la question.
- **Expliquer clairement un résultat**: Choisissez un graphique adapté, indiquez ses unités
  et évitez d’affirmer qu’une relation prouve un lien de cause à effet.
- **Rendre votre travail reproductible**: Notez suffisamment d’informations pour qu’une autre personne
  puisse répéter vos étapes avec les mêmes données et le même logiciel.

## Connaissances préalables essentielles

Commencez par le [guide d’installation](INSTALLATION.md), puis exécutez l’un des
[exemples d’introduction](examples/README.md). Ces petits programmes vous donnent l’occasion de
vérifier votre configuration avant d’ouvrir un notebook plus long.

Un notebook associe des explications à des cellules de code exécutables. Son *noyau* est
le processus qui exécute le code et conserve les valeurs d’une cellule à l’autre. Redémarrer
le noyau et exécuter les cellules dans l’ordre aide à révéler les étapes qui, par inadvertance,
dépendent d’une expérience précédente.

- **Notions de base de Python**: Entraînez-vous à stocker des valeurs, à utiliser une liste d’éléments et à appeler
  une fonction, c’est-à-dire une opération nommée qui peut recevoir des entrées et renvoyer un
  résultat. La leçon 07 s’appuie sur ces notions au lieu d’enseigner tout Python.
- **Un environnement distinct**: Utilisez l’environnement Python documenté pour le cours,
  un ensemble de paquets séparé de ceux de vos autres projets. Suivez les
  versions prises en charge et les consignes de sécurité du guide d’installation plutôt que
  d’installer les versions disponibles au hasard.
- **Un espace de travail**: Conservez vos notes et les copies des exercices séparément des
  solutions de référence. Ne partagez pas d’identifiants, de données privées ni de résultats
  générés lorsque vous partagez une bifurcation du dépôt.

## Planifier votre parcours

Le cours propose dix semaines, à raison de deux leçons par semaine. Voyez cela comme une
aide à la planification plutôt qu’une échéance : les statistiques ou un nouvel outil de programmation peuvent
mériter une séance d’étude supplémentaire.

Le tableau vous propose un petit objectif à atteindre à chaque étape. Faites également
les activités de la leçon ; ces courts jalons ne remplacent ni son
devoir ni les consignes de notation.

| Semaine | Leçons | Jalon utile |
| --- | --- | --- |
| 1 | [01 : Définir la science des données](1-Introduction/01-defining-data-science/README.md) et [02 : Éthique](1-Introduction/02-ethics/README.md) | Formulez une question et déterminez qui pourrait être affecté par l’utilisation des données. |
| 2 | [03 : Définir les données](1-Introduction/03-defining-data/README.md) et [04 : Statistiques et probabilités](1-Introduction/04-stats-and-probability/README.md) | Décrivez les types de valeurs d’un jeu de données et expliquez un résumé sans établir de lien de causalité. |
| 3 | [05 : Données relationnelles](2-Working-With-Data/05-relational-databases/README.md) et [06 : Données non relationnelles](2-Working-With-Data/06-non-relational/README.md) | Expliquez dans quels cas des tables liées ou des enregistrements structurés en documents conviennent à une question. |
| 4 | [07 : Python](2-Working-With-Data/07-python/README.md) et [08 : Préparation](2-Working-With-Data/08-data-preparation/README.md) | Chargez une table, examinez les valeurs manquantes et expliquez un choix de nettoyage. |
| 5 | [09 : Quantités](3-Data-Visualization/09-visualization-quantities/README.md) et [10 : Distributions](3-Data-Visualization/10-visualization-distributions/README.md) | Comparez les groupes et montrez la répartition des mesures. |
| 6 | [11 : Proportions](3-Data-Visualization/11-visualization-proportions/README.md) et [12 : Relations](3-Data-Visualization/12-visualization-relationships/README.md) | Légendez une comparaison entre une partie et un tout et expliquez pourquoi une corrélation ne prouve pas un lien de causalité. |
| 7 | [13 : Visualisations pertinentes](3-Data-Visualization/13-meaningful-visualizations/README.md) et [14 : Cycle de vie de la science des données](4-Data-Science-Lifecycle/14-Introduction/README.md) | Choisissez un graphique adapté à un public et indiquez l’origine des données. |
| 8 | [15 : Analyse](4-Data-Science-Lifecycle/15-analyzing/README.md) et [16 : Communication](4-Data-Science-Lifecycle/16-communication/README.md) | Présentez un résultat avec les éléments qui l’étayent et ses limites. |
| 9 | [17 : Concepts du cloud](5-Data-Science-In-Cloud/17-Introduction/README.md) et [18 : Apprentissage automatique sans code](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Expliquez dans quels cas les ressources cloud sont utiles et repérez les autorisations, les coûts et les besoins de nettoyage. |
| 10 | [19 : Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) et [20 : Exemples concrets](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Distinguez l’entraînement (l’apprentissage de schémas) de l’inférence (l’utilisation d’un modèle entraîné pour faire des prédictions), puis évaluez une affirmation concernant le monde réel. |

Pour découvrir un autre langage de visualisation, le
[parcours de visualisation avec R](3-Data-Visualization/R/README.md) couvre les leçons 09 à 12.
Suivez ses propres instructions de configuration ; un environnement Python fonctionnel n’installe pas R.

## Adopter une routine de leçon

Vous disposez maintenant d’un parcours dans le cours. Une routine reproductible permet plus facilement
de déterminer si une difficulté vient d’une nouvelle notion, des données ou de votre configuration.

Essayez de suivre la même séquence pour chaque leçon. Les quiz vous permettent de repérer
les notions à revoir ; ils ne sont pas une raison de vous précipiter ni de comparer votre rythme à celui
de quelqu’un d’autre.

1. **Faites le quiz préalable à la leçon** et notez les termes qui ne vous sont pas familiers.
2. **Lisez la leçon par petites sections**, en expliquant chaque nouvelle notion avec vos propres
   mots avant de copier le code.
3. **Exécutez l’exemple dans l’environnement et le répertoire de travail indiqués**.
   Le répertoire de travail est le dossier utilisé pour résoudre les chemins de fichiers relatifs.
4. **Modifiez une entrée et prédisez le résultat**. Comparez votre prédiction avec
   ce qui se passe réellement, puis essayez le devoir avant d’en consulter la solution.
5. **Faites le quiz de fin de leçon et rédigez une courte réflexion**: sur ce qui a fonctionné,
   ce qui vous a surpris et ce que vous souhaitez revoir.

Il arrive qu’une cellule d’exercice inachevée soit laissée ainsi intentionnellement. Suivez les
instructions de la leçon et le [guide de validation](VALIDATION.md) pour distinguer un
TODO destiné à l’apprenant d’un exemple de référence qui devrait s’exécuter sans modification.

## S’exercer avec un petit calcul

Avant de travailler avec un jeu de données plus volumineux, essayez un calcul que vous pouvez vérifier à la main.
Les trois masses d’oiseaux ci-dessous sont des **valeurs fictives d’exercice, en grammes,**, et non des
observations du jeu de données sur les oiseaux du cours ni un échantillon d’une population réelle.

Exécutez chaque exemple dans sa propre cellule Python. Chaque bloc comprend les entrées dont il
a besoin, vous pouvez donc aussi l’exécuter indépendamment. Nous allons d’abord compter les observations,
puis calculer leur moyenne et enfin rendre le calcul réutilisable.

### Étape 1 : compter les observations

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Les crochets créent une *liste*, une collection ordonnée de valeurs.
`len` compte ses éléments et `print` affiche le résultat : `3`. Voyez cela comme le fait de
vérifier le nombre de mesures sur une feuille d’enregistrement avant de les résumer.

### Étape 2 : calculer la moyenne

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

La *moyenne* est la somme des mesures divisée par leur nombre.
Ici, `20 + 35 + 45` vaut `100`, et `100 / 3` vaut environ `33.3` grammes.
Vous pouvez aussi imaginer que la masse totale est répartie équitablement entre trois observations.

Le programme affiche `Mean mass: 33.3 g`. Le `f` placé avant les guillemets
permet d’insérer dans le texte une valeur située entre accolades ; `:.1f` affiche une décimale
dans le résultat. L’arrondi à l’affichage ne modifie pas le calcul enregistré.

### Étape 3 : réutiliser le calcul

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` définit une fonction, et `masses` désigne la liste fournie lorsqu’elle est
appelée. `return` renvoie la moyenne calculée à l’appelant. Le résultat est
toujours `Mean mass: 33.3 g`, mais vous pouvez maintenant réutiliser la même opération avec une autre
liste de mesures numériques en grammes.

`if not masses` vérifie si la liste est vide. Dans ce cas,
`raise ValueError(...)` s’arrête avec un message explicite au lieu de diviser par zéro.
Une liste vide ne signifie pas que la moyenne est égale à zéro ; cela signifie qu’aucune moyenne ne peut être calculée
à partir des observations fournies.

## Pour tout récapituler

Ce petit exemple suit le même schéma qu’une analyse plus vaste : poser une
question, examiner les observations, effectuer un calcul approprié et expliquer
ce que signifie le résultat. Un graphique ou un modèle entraîné ajoute des outils à ce processus ;
il ne dispense pas de faire preuve de discernement.

Suivez cette boucle pour relier les sections du cours. Les autorisations, la confidentialité et les biais éventuels
comptent à chaque étape, et un résultat inattendu peut vous amener à revenir à votre
question initiale.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Le diagramme utilise Mermaid, un format de diagramme textuel pris en charge par GitHub.
Si votre lecteur affiche le code source au lieu du dessin, lisez les étapes dans cet ordre :
question, données, préparation, analyse, communication, puis une nouvelle question.

## Exercices guidés

Vous avez compté des observations et calculé une moyenne. Modifiez maintenant les entrées
pour voir quelles parties du résultat dépendent des données et lesquelles dépendent de leur
ordre.

Faites une prédiction avant chaque modification, puis réexécutez le troisième exemple.
Conservez les valeurs d’origine dans vos notes afin de pouvoir comparer les résultats,
plutôt que d’essayer de vous en souvenir.

1. Ajoutez `100` à la liste d’exercice. Prédisez si la moyenne augmentera ou diminuera.
2. Rétablissez les valeurs d’origine et réorganisez-les comme suit : `[45, 20, 35]`. Prédisez
   si le changement d’ordre modifie la moyenne.
3. Essayez `mean_mass([])` après avoir défini la fonction. Lisez le message d’erreur
   et expliquez pourquoi renvoyer zéro serait trompeur.
4. Écrivez deux phrases : l’une décrivant la moyenne calculée et l’autre
   expliquant pourquoi ces observations fictives ne peuvent pas décrire tous les oiseaux.

Pour passer à l’étape suivante avec les données réelles du cours, essayez les
[exemples de chargement et d’analyse](examples/README.md). Vérifiez leur source de données,
la description des colonnes et les unités avant d’interpréter une valeur.

## Parcours de la solution

Après avoir essayé les exercices, comparez votre raisonnement aux explications suivantes.
Un résultat inattendu constitue un indice utile : vérifiez les valeurs d’entrée et l’
opération avant de supposer qu’une méthode plus complexe est nécessaire.

La même fonction prend en charge les deux premières modifications, car elle reçoit une liste en
entrée. La troisième modification met volontairement à l’épreuve sa vérification des entrées vides ; cette
erreur est attendue et ne signifie pas que votre installation est défectueuse.

- **Ajouter une observation plus élevée**: Le total passe à `200` et le nombre
  passe à `4`, donc la moyenne est de `50.0 g`. Une valeur plus élevée peut modifier considérablement une moyenne,
  ce qui explique notamment pourquoi il faut aussi examiner la distribution.
- **Modifier l’ordre**: Le total et le nombre restent `100` et `3`, donc la moyenne
  affichée reste inchangée. `33.3 g`.
- **Supprimer toutes les observations**: La fonction déclenche une exception `ValueError` avec le message
  `Provide at least one mass in grams.` Recueillez ou fournissez des observations valides
  avant de calculer une moyenne.
- **Expliquer la limite**: Vous pourriez écrire : « La moyenne de ces trois valeurs
  d’exercice est d’environ 33,3 g. Elles ont été inventées pour cet exercice et ne
  permettent donc pas d’établir la masse moyenne d’une population d’oiseaux. »

## Vérification des connaissances

Faites une pause et expliquez ces notions sans regarder le code. Pouvoir donner
une explication en langage courant permet de vérifier utilement que le calcul
vous semble logique.

Si une réponse n’est pas claire, revenez au petit exemple plutôt que d’ajouter des
outils. Vous pouvez comparer votre raisonnement aux réponses suggérées ci-dessous.

1. Pourquoi une liste vide ne devrait-elle pas produire une moyenne égale à zéro ?
2. Si deux mesures ont tendance à augmenter ensemble, cela prouve-t-il que l’une
   provoque la variation de l’autre ?

<details>
<summary>Comparez votre raisonnement</summary>

Une liste vide ne contient aucune observation. Zéro est une valeur mesurée possible,
ne remplace pas les éléments probants manquants.

Non. Une relation peut refléter d’autres influences, la façon dont les observations ont été
sélectionnées ou le hasard. Établir un lien de causalité nécessite des éléments supplémentaires et
un plan d’étude adapté.

</details>

## Célébrez vos progrès et choisissez la prochaine étape

Vous disposez d’un parcours d’apprentissage, d’une routine de cours reproductible et d’un petit calcul
que vous pouvez expliquer et adapter. Gardez ces habitudes lorsque les jeux de données deviennent plus volumineux :
examinez les données d’entrée, vérifiez l’opération et indiquez les limites du résultat.

Poursuivez avec la prochaine leçon du programme avant d’ajouter une autre plateforme.
Les activités dans le cloud nécessitent leurs propres autorisations et opérations de nettoyage, et une vérification
locale ou automatisée réussie ne garantit pas que tous les services hébergés soient
accessibles avec votre compte.

- **Approfondir l’apprentissage automatique classique**: Poursuivez avec
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  si vous souhaitez vous entraîner davantage à choisir et à évaluer des modèles.
- **Découvrir des concepts plus généraux de l’IA**: Utilisez
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) pour étudier
  des approches qui dépassent le cadre de ce cours de science des données.
- **Explorer séparément l’IA générative**: Utilisez
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  pour découvrir les systèmes qui génèrent du contenu. Cette extension facultative ne remplace pas
  le parcours classique Azure Machine Learning du cours.

Si une étape ne fonctionne pas, consultez la page de [dépannage](TROUBLESHOOTING.md) et
[assistance](SUPPORT.md), ou posez votre question dans le
[salon Discord dédié](https://aka.ms/foundry/discord).
Lorsque vous demandez de l’aide, indiquez la leçon, la commande,
les versions des logiciels et le message d’erreur, mais supprimez les identifiants et les données personnelles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->