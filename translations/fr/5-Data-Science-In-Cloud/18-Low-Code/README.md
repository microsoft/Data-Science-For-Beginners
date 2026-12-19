# La science des données dans le cloud : la méthode low-code/no-code

## Introduction

Vous avez appris à collecter, analyser et communiquer des données. Utilisez maintenant ces
mêmes décisions dans **Azure Machine Learning Studio** pour configurer une expérience AutoML classique sur
des données tabulaires. AutoML essaie des algorithmes et des paramètres ; vous devez toujours
déterminer si les données, la cible et l’évaluation sont appropriées.

La préparation locale peut être effectuée sans compte Azure. L’entraînement et le
déploiement facultatif utilisent des ressources payantes et nécessitent une autorisation explicite.
La création des données, l’entraînement limité, l’inspection des résultats et l’inscription du modèle ont
été vérifiés dans un navigateur complet. Le service facultatif a passé les vérifications SDK et HTTPS,
mais le volet Test du navigateur a signalé une erreur réseau. Le déploiement et le
compte rendu de validation ci-dessous expliquent cette limite. Les libellés de l’interface peuvent varier ; utilisez les
guides officiels liés et consignez les différences au lieu de procéder à l’aveugle lors d’une
opération payante.

[Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Objectifs pédagogiques

Vous décrirez un problème de classification, inspecterez une ressource de données versionnée,
configurerez une petite recherche AutoML et interpréterez ses résultats de validation. Ces
compétences sont transférables au flux de travail Python SDK v2 de la leçon 19 sur la même plateforme.

Vous apprendrez également à séparer l’entraînement de l’inférence facultative et à tenir un
registre de nettoyage. Une action réussie dans l’interface ne prouve pas qu’un modèle est
sûr ou utile pour la population à laquelle il est destiné.

## Fondements conceptuels

Une **expérience** regroupe des tâches d’entraînement associées. Une **tâche** correspond à une exécution particulière,
et ses **tâches enfants** sont les essais qui testent différents modèles. Une **ressource de
données** désigne un jeu de données et une version afin de pouvoir retracer les entrées ultérieurement.

Notre exemple utilise le jeu de données historique Heart Failure Clinical Records.
`DEATH_EVENT` correspond au décès pendant le suivi chez des patients qui souffraient déjà d’insuffisance
cardiaque — et non à une crise cardiaque ni à l’apparition d’une insuffisance cardiaque. Il s’agit uniquement d’un
exercice pédagogique, et non d’un service de prédiction médicale. Les périodes de suivi varient, la
cohorte est petite et un exercice de classification binaire ne remplace ni une analyse de survie
ni une validation clinique.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Comprendre et préparer les données

Commencez par déterminer quelles données seraient disponibles au moment où une prédiction est effectuée. Pour cet
exercice, nous utilisons des mesures de référence et excluons la durée du suivi `time`.
Inclure une mesure qui ne devient connue que plus tard constitue une **fuite de données au moment de la
prédiction**: elle peut améliorer l’apparence des résultats de validation sans aider une véritable prédiction.

Le fichier CSV d’origine comporte ces 13 colonnes. Conservez les colonnes numériques binaires sous forme de 0/1;
ou 1 ; ne les convertissez pas arbitrairement en chaînes ou en valeurs booléennes JSON entre
l’entraînement et l’inférence.

| Colonne | Signification / unités |
| --- | --- |
| `age` | Âge en années |
| `anaemia` | Diminution des globules rouges ou de l’hémoglobine, codée 0/1 |
| `creatinine_phosphokinase` | Niveau de l’enzyme CPK, mcg/L dans la description source |
| `diabetes` | Indicateur de diabète, 0/1 |
| `ejection_fraction` | Pourcentage de sang éjecté par le cœur à chaque contraction |
| `high_blood_pressure` | Indicateur d’hypertension, 0/1 |
| `platelets` | Plaquettes, kiloplaquettes/mL dans la description source |
| `serum_creatinine` | Créatinine sérique, mg/dL |
| `serum_sodium` | Sodium sérique, mEq/L |
| `sex` | Codage binaire du sexe dans la source ; ne pas en déduire une définition exhaustive du genre |
| `smoking` | Indicateur de tabagisme, 0/1 |
| `time` | Durée du suivi en jours ; à exclure des variables prédictives de référence |
| `DEATH_EVENT` | Décès pendant le suivi, 0/ou 1 ; cible, jamais une variable d’entrée |

Utilisez le [jeu de données UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([fichier ZIP téléchargé](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Le [miroir Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
est une autre source, à utiliser uniquement si le fichier CSV correspond à la somme de contrôle ci-dessous.
Conservez l’attribution [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
et citez la source : Chicco et Jurman (2020), *L’apprentissage automatique peut prédire la
survie des patients atteints d’insuffisance cardiaque à partir de la créatinine sérique et de la fraction d’éjection
uniquement*. La cohorte clinique d’origine est décrite dans la
documentation du jeu de données lié. Le titre de l’article ne constitue pas une approbation clinique.

La source vérifiée contient **299 lignes, 203 cibles à zéro et 96 à un**. Le SHA-256 du fichier CSV
est :

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Suivez [les instructions de préparation locale de la leçon 19](../19-Azure/README.md#acquire-and-prepare-the-data)
pour obtenir exactement la partition d’entraînement de 239 lignes et de/60 lignes de test. L’exécution de ce petit utilitaire local
est une préparation facultative pour cette leçon low-code, et non un entraînement avec Azure SDK.
Un formateur peut fournir les dossiers préparés et le manifeste aux apprenants qui
préfèrent un parcours entièrement dans l’interface. Ne remplacez pas silencieusement le jeu de données par un autre non vérifié
.

Téléversez uniquement le dossier `artifacts/train` . Il contient le fichier `records.csv`, avec 11
variables prédictives de référence, et un fichier `DEATH_EVENT`, ainsi qu’un fichier `MLTable` . `MLTable` est un petit fichier
texte contenant les consignes de lecture : il indique le nom du fichier CSV et précise son séparateur, son
encodage, ses en-têtes et le type entier de `DEATH_EVENT`. Le texte CSV ne contient pas les
types des colonnes. Sans conversion explicite en entier, Studio peut déduire des étiquettes décimales
et les rejeter pour la classification, même si toutes les valeurs sont 0 ou 1.
Le flux de travail **Table (mltable)** de Studio nécessite ce fichier avec les données ;
le téléversement du seul fichier CSV ne suffit pas.

Vérifiez que ce dossier ne contient que ces deux fichiers et que `time` a été
supprimé du fichier CSV. Conservez `artifacts/test/records.csv` et `request.json` en local
pour l’évaluation finale. Il y a 19 cas de test positifs. Ne téléversez pas l’ensemble du dossier
artifacts, car il mélangerait les lignes d’entraînement et de test.

## 2. Configurer une petite expérience Studio

Avant d’ouvrir Studio, mettez-vous d’accord sur un espace de travail existant, un abonnement, un/groupe de
ressources, une région, des autorisations approuvées par l’administrateur, un quota de processeur, un budget
financier et un responsable du nettoyage. Ne créez pas d’espace de travail et ne demandez pas le rôle général de propriétaire
simplement pour contourner un refus d’autorisation. Une offre d’abonnement ou un crédit ne
garantit pas que cette expérience sera gratuite.

Connectez-vous à [Azure Machine Learning Studio](https://ml.azure.com) uniquement après avoir obtenu l’
approbation. Le [tutoriel officiel no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
documente les écrans de création des tâches, mais utilise un **jeu de données différent**. Certains exemples de déploiement de
cette page décrivent encore le service ACI avec une/authentification désactivée ;
ne **reprenez pas ces paramètres ici**. Notre déploiement facultatif suit plutôt le
guide actuel sur les points de terminaison MLflow managés.

Utilisez un navigateur complet pour la connexion interactive et effectuez-y toute vérification Windows Hello,
par clé de sécurité ou multifacteur. Vérifiez le **profil** et le **changement d’
annuaire** afin que le navigateur utilise le compte, l’annuaire et l’abonnement approuvés.
L’authentification Azure CLI est distincte : une session CLI fonctionnelle ne confirme pas
quel compte Studio utilise.

1. Sélectionnez l’espace de travail approuvé. Accédez à **Création → Machine Learning automatisé → Nouveau
   travail de Machine Learning automatisé**. L’assistant vérifié regroupe ses paramètres sous **Méthode d’
   entraînement**, **Paramètres de base**, **Type de tâche et données**, **Paramètres de tâche**,
   **Calcul** et **Vérification**. Choisissez l’entraînement automatisé si une méthode vous est proposée.
2. Dans **Paramètres de base**, nommez une expérience, par exemple `heart-failure-education`
   et attribuez à la tâche un nom unique que vous consignerez.
3. Sous **Type de tâche et données**, choisissez **Classification**. Pour une nouvelle ressource,
   choisissez **Créer** et nommez-la `heart-failure-baseline-studio`. Si ce nom
   existe déjà, laissez l’assistant de tâche ouvert et ouvrez la liste **Données**
   de l’espace de travail dans un autre onglet du navigateur. Sélectionnez la ressource existante et choisissez
   **Nouvelle version** au lieu de créer un nom en double. Dans les deux cas, conservez
   **Table (mltable)** comme type, puis choisissez **À partir de fichiers locaux**.
4. Sélectionnez le magasin de données approuvé, puis **Téléverser un dossier** et choisissez uniquement
   `artifacts/train`. Son fichier `MLTable` doit référencer `./records.csv` avec une
   virgule comme séparateur, l’encodage UTF-8, les en-têtes sur la première ligne et une conversion en entier pour
   `DEATH_EVENT`; l’utilitaire de préparation écrit ces paramètres. Vérifiez que le téléversement des deux
   fichiers est terminé et que l’option
   **Remplacer si le fichier existe déjà** est désactivée. Ce flux utilise les `MLTable`
   consignes de lecture plutôt qu’un écran distinct de format CSV.
5. Vérifiez et créez la ressource. Une nouvelle ressource commence à la version `1`; une correction
   crée une nouvelle version. Consignez son type, son ID et sa version. Revenez à l’assistant de tâche,
   cliquez sur **Actualiser** la liste des données et sélectionnez explicitement à nouveau la ressource :
   l’actualisation seule peut conserver la sélection précédente. Ne remplacez pas les fichiers
   associés à une version antérieure. Ce nom distinct évite de la confondre avec le MLTable de la leçon 19. Vérifiez que le fichier source comporte 239 lignes
   `heart-failure-baseline-train:1` et 12 colonnes numériques, avec les deux classes de cible et sans
   , puis inspectez `time`les colonnes lues par Studio avant l’entraînement.
   Sélectionnez
6. comme cible et vérifiez que Studio indique un type entier, `DEATH_EVENT` et non
   Décimal **. Choisissez**. AUCWeighted **comme métrique principale** Orthographe SDK :
   (. Sélectionnez `AUC_weighted`)la validation croisée k-fold **et définissez le** Nombre de validations croisées
   **sur** . La modification de la sélection des données peut **3**. réinitialiser ce champ ; vérifiez-le donc à nouveau avant l’envoi. Laissez
   Données de test **sur** Aucun
   **et n’utilisez pas le fichier de test réservé pour la sélection du modèle.**; Ouvrez
7. Afficher les paramètres de configuration supplémentaires **Désactivez**. Expliquer le meilleur **modèle
   et** Activer l’empilement d’ensemble **Désactivez**. Utiliser tous les modèles **pris en charge
   puis sélectionnez**, LogisticRegression **et** RandomForest **sous** Modèles autorisés
   **. Laissez vide le champ facultatif**. Étiquette de classe positive **pour la** sélection automatique. Il s’agit d’un paramètre de modèle, pas d’un champ de connexion : ignorez
   les suggestions du gestionnaire de mots de passe et supprimez toute information de compte remplie automatiquement.
   Enregistrez ces paramètres. Consignez une liste de blocage équivalente si votre interface
   propose cette option à la place.
   Développez
8. Limites **Définissez**. Nombre maximal d’essais **sur** , le **3**, **Nombre maximal d’essais simultanés**
   sur **1**, **Nombre maximal de nœuds** sur **1**, **Délai d’expiration de l’expérience (minutes)** sur **20**
   et le **Délai d’expiration de l’itération (minutes)** sur **15**. . L’interface Studio vérifiée
   refuse les délais d’expiration d’itération inférieurs à 15 minutes ; ne copiez pas dans ce champ la limite de
   cinq minutes de l’exemple SDK. Vérifiez la présence de messages de validation en ligne
   avant de poursuivre.
9. Sélectionnez un cluster de calcul **CPU**, avec un minimum de **0**, et un maximum d’un **1** nœud,
   et un délai de **120 secondes** avant la réduction de capacité en cas d’inactivité. N’utilisez pas une instance de calcul en fonctionnement permanent
   ni des paramètres sans serveur non vérifiés. Choisissez la référence SKU réelle
   uniquement après avoir vérifié la mémoire, le prix, la capacité régionale et le quota.
10. Vérifiez tous les paramètres avant de **soumettre la tâche d’entraînement**. Si l’interface actuelle ne permet pas
    d’exprimer les limites, arrêtez-vous avant l’envoi et utilisez la configuration explicite du SDK v2
    de la leçon 19 au lieu d’accepter des paramètres par défaut sans restriction.

L’interface Studio vérifiée propose une option d’empilement, mais aucune option de vote
distincte. Les deux méthodes combinent des modèles entraînés ; désactiver uniquement l’empilement ne
prouve pas que le vote est désactivé. Une tâche d’ensemble par vote peut ajouter du travail après les
essais de recherche. Le profil SDK de la leçon 19 désactive explicitement les deux méthodes et
utilise des délais d’expiration de cinq minutes par essai. Choisissez le profil qui correspond à votre
budget approuvé plutôt que de considérer les deux configurations comme identiques.

Surveillez la tâche et son coût. Si la limite de durée de 30 minutes est atteinte, annulez dans Studio une exécution inachevée,
vérifiez son annulation, puis procédez au nettoyage. Les délais d’expiration de la recherche ne constituent pas un
plafond de dépenses strict : le provisionnement, les explications et d’autres opérations peuvent ajouter du temps
et des coûts. Un petit budget peut légitimement ne pas permettre d’obtenir un modèle satisfaisant.

## 3. Inspecter le résultat, pas seulement le classement

Lorsque la tâche parente atteint l’état **Terminé**, ouvrez **Modèles et tâches enfants** et inspectez les
métriques de l’essai **sélectionné**. Consignez les ID de la tâche parente et de la tâche enfant, la version des données d’entraînement,
la version d’environnement résolue, la métrique et la méthode de validation.
Examinez la matrice de confusion et le rappel propre à chaque classe, ainsi que l’AUC.

« Meilleur » signifie le meilleur parmi les essais effectués selon cette métrique — et non le meilleur possible,
ni un résultat non biaisé ou cliniquement valide. Les explications des caractéristiques décrivent le
comportement du modèle ajusté, et non des relations causales. La génération d’explications est une tâche facultative,
dont le budget doit être prévu séparément.

Dans l’onglet **Sorties et journaux**, de l’enfant sélectionné, repérez le dossier du modèle MLflow
contenant `MLmodel`et sa signature, `conda.yaml`, `python_env.yaml`,
`requirements.txt` ainsi que le modèle enregistré. Examinez les métadonnées d’exécution en plus
des noms de caractéristiques ; l’environnement d’exécution de l’entraînement est distinct de votre environnement Python
local.

Dans la barre d’outils de l’enfant, ouvrez **Autres commandes → Inscrire le modèle**. Sélectionnez la sortie nommée qui contient ce dossier, confirmez le type
MLflow **et indiquez un nom et une** version de modèle. Vérifiez avant de cliquer sur
Inscrire **. Suivez le lien de réussite et vérifiez que**. le type et la version du modèle, ainsi que le lien
Créé par la tâche **correspondent à l’enfant sélectionné.** Si les artefacts sont manquants, examinez la tâche au lieu de sélectionner une autre option
.
pickle aléatoire. Comparez avec
[le guide officiel d’inscription](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Déploiement HTTPS facultatif et nettoyage

Vous pouvez terminer la leçon de formation sans laisser de service web en cours d’exécution.
Le déploiement est facultatif et dispose d’un quota distinct/et de permissions/et est soumis à un plafond budgétaire.
Les instances en ligne gérées peuvent engendrer des frais même lorsqu’elles ne reçoivent aucune requête.

Pour essayer l’inférence, utilisez **Points de terminaison → Points de terminaison en temps réel → Créer** et sélectionnez
le modèle MLflow inscrit. Choisissez **Plus d’options** plutôt que de
soumettre immédiatement le panneau de déploiement rapide : par défaut, trois instances étaient cochées.
Dans **Point de terminaison**, choisissez un nom unique, **Calcul** géré et **Microsoft Entra
par jeton (Azure AD)** comme méthode d’authentification (`aad_token`). Vérifiez que l’identité connectée dispose des autorisations de scoring. Examinez les paramètres de déploiement et de calcul,
notamment le choix d’exactement une instance de service approuvée,
avant toute soumission.

Le déploiement sans code de MLflow peut générer un environnement de scoring à partir du modèle.
Examinez ses dépendances et les sources de packages approuvées par votre organisation avant
d’autoriser une génération. La leçon 19 fournit plutôt un environnement résolu, organisé par Microsoft,
avec un adaptateur de scoring explicite, et vérifie les artefacts
du modèle téléchargé.

À l’étape **Code + environnement** de l’assistant avancé, il y a une option **Personnaliser l’environnement
et le script de scoring** à activer. Pour suivre cette procédure explicite, sélectionnez
[l’adaptateur de scoring de la leçon 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) et la version exacte de l’environnement organisé enregistrée pour le modèle. Ne remplacez pas cette version par la
plus récente proposée par le sélecteur. Dans l’interface vérifiée,
était répertoriée, mais `ai-ml-automl:65` était répertoriée, mais
le filtrage selon la version résolue du modèle `41` n’a renvoyé aucun résultat. La page du registre avec les versions et la référence du SDK restaient disponibles. Lorsque la version ou les paramètres d’authentification requis ne sont pas disponibles dans l’assistant, arrêtez-vous avant
le déploiement
et utilisez la configuration explicite du SDK de la leçon 19, avec approbation ; ne
**déployer** désactivez pas l’authentification et ne générez pas d’environnement de remplacement non vérifié.
Désactivez pas l’authentification et ne générez pas d’environnement de remplacement non vérifié.

Notez si le déploiement a été créé avec Studio ou le SDK. Vérifiez ensuite
l’environnement de service réel et la signature du modèle par rapport à la requête à 11 caractéristiques. Attendez que le déploiement atteigne l’état
Terminé **Terminé**; l’interface vérifiée
n’affichait pas **Tester** tant que le déploiement était encore en cours de création. Ouvrez **Tester**,
sélectionnez explicitement le déploiement souhaité et collez la requête préparée `request.json`.
Cet exemple plus court présente la même structure avec une seule ligne :

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

La ligne ci-dessus est synthétique et montre uniquement la structure. N’incluez jamais la variable cible
ni la durée de suivi dans la requête. Cette `input_data` enveloppe correspond au service sans code de MLflow
et à l’adaptateur de la leçon 19 ; d’autres scripts personnalisés peuvent nécessiter un format
différent. Vérifiez que
l’URI du point de terminaison commence par **HTTPS**, laissez la vérification TLS activée et ne
collez jamais d’identifiants dans un notebook enregistré.

Sélectionnez **Tester** et examinez la réponse réelle. Si le panneau affiche
**Network Error**, ne considérez pas ce message comme une prédiction et ne modifiez pas
l’authentification, TLS ou les protections du navigateur pour le faire disparaître. Consignez l’échec du navigateur
séparément de toute vérification HTTPS autorisée par le SDK. Lors de la/validation,
une requête d’une ligne provenant du jeu de test réservé a abouti par HTTPS authentifié, mais la même requête dans Studio affichait
a affiché
**Failed to test model: Network Error**.

Attendez-vous à une étiquette de classe par ligne, et non à une séquence garantie. `[true, false]` Un zéro
signifie que le modèle ajusté a sélectionné la classe « aucun décès enregistré pendant le suivi » ;
cela ne certifie pas qu’une personne est hors de danger ou ne fera pas de crise cardiaque. Utilisez
une seule fois les étiquettes réelles réservées pour calculer l’exactitude, le rappel et une référence de classe majoritaire. Documentez l’incertitude plutôt que d’ajuster le modèle au jeu de test final.
Documentez l’incertitude plutôt que d’ajuster le modèle au jeu de test final.

Après les tests — ou après l’échec d’un déploiement — supprimez **uniquement le point de terminaison de cet exercice**
et ses déploiements. Annulez les tâches inachevées, supprimez le cluster d’entraînement dédié et arrêtez
et supprimez toute instance de calcul créée séparément. Vérifiez que ces noms sont absents et qu’aucun nœud n’est en cours d’exécution. Consignez une preuve de nettoyage. Les données téléversées, les ressources du modèle, le stockage, les images du registre et les journaux peuvent encore être facturés ;/supprimez toute instance de calcul créée séparément. Vérifiez que ces
noms sont absents et qu’aucun nœud n’est en cours d’exécution. Consignez une preuve de nettoyage. Les données téléversées,
les ressources du modèle, le stockage, les images du registre et les journaux peuvent encore être facturés ;
archiver des ressources ne supprime pas leurs octets. La suppression de tout le groupe de ressources
nécessite une confirmation distincte que toutes les ressources appartiennent à cet exercice.
La suppression réversible d’Azure ML peut réserver le nom d’un espace de travail supprimé ; choisissez un
nouveau nom pour un nouvel exercice temporaire plutôt que de récupérer ou purger un
espace de travail dont vous n’avez pas vérifié la propriété.

## Pour tout rassembler

Studio et le SDK v2 expriment les mêmes décisions de ML, même si leurs assistants de ressources de données
diffèrent. Conservez ensemble le hachage des données d’origine, le manifeste de partitionnement préparé, les identifiants exacts des
ressources/et leurs versions, la tâche, l’environnement,/les identifiants du modèle, l’évaluation et le nettoyage./les identifiants du modèle, l’évaluation et le nettoyage.

Le 11 décembre 2026, la procédure complète dans le navigateur a téléversé les données d’entraînement préparées,
créé une version corrigée de la ressource avec une cible entière et soumis une tâche Studio de portée limitée. Elle s’est
terminée en environ 12 minutes. Son classement contenait deux essais RandomForest et un VotingEnsemble gagnant, avec une validation croisée
et un VotingEnsemble gagnant, avec une validation croisée
AUC pondérée **0.7644**. Les métriques du gagnant, les fichiers MLflow et les métadonnées d’exécution
ont été examinés avant son inscription dans Studio.

La matrice de confusion brute regroupe les trois plis de validation. Les lignes correspondent aux
étiquettes réelles et les colonnes aux étiquettes prédites :

| Classe réelle | Prédit 0 | Prédit 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Pour la classe 1, le **rappel** est la proportion de positifs réels détectés :
`38 / (39 + 38)`, soit **49.35%**. Cela constitue un avertissement utile contre le fait d’évaluer le
modèle uniquement d’après l’AUC. Ces dénombrements décrivent les lignes de validation croisée de l’entraînement,
et non le jeu de test réservé de 60 lignes. Les ratios calculés à partir des dénombrements regroupés peuvent également
différer des moyennes de Studio pour les métriques calculées sur chaque pli.

L’assistant de point de terminaison a été examiné séparément : l’authentification Entra et un script de scoring personnalisé
étaient disponibles, mais l’environnement d’exécution organisé exact n’était pas répertorié.
La solution de repli approuvée avec le SDK a déployé le modèle inscrit dans Studio avec l’adaptateur du cours
et l’environnement d’exécution exact. L’appel du SDK et HTTPS authentifié ont tous deux renvoyé
les mêmes 60 prédictions du jeu réservé. Les requêtes comportant des colonnes manquantes ou des entiers trop grands
ont été rejetées avec HTTP 424 et le statut de modèle 400 ; elles n’ont pas été comptées comme des prédictions.

Sur ce jeu de test intact, l’exactitude était de **71.67%**, contre **68.33%**
pour la référence de classe majoritaire. Le rappel de la classe décès était de **26.32%** (5 cas sur 19);
et le rappel de la classe sans décès était de **92.68%** (38 sur 41). Il s’agit de lignes et de
métriques différentes des résultats de validation croisée ci-dessus. Seules les étiquettes de classe ont été
recueillies ; aucun AUC n’a donc été calculé sur le jeu réservé.

L’onglet Test natif a été examiné après le déploiement. Une requête lancée par l’utilisateur
a affiché **Failed to test model: Network Error**, l’inférence dans le navigateur reste donc
non vérifiée malgré la réussite des contrôles du service. Cela ne signifie pas que le déploiement a été effectué uniquement par l’interface utilisateur ni que l’interface a réussi de bout en bout. Consultez la leçon 19 pour les résultats distincts du modèle entraîné avec le SDK. Votre quota, vos autorisations,
la compatibilité de l’environnement, le déploiement, les coûts et le nettoyage doivent également être vérifiés ; une vérification antérieure ne constitue ni une garantie ni une validation clinique.
la compatibilité de l’environnement, le déploiement, les coûts et le nettoyage doivent également être vérifiés ; une
vérification antérieure ne constitue ni une garantie ni une validation clinique.
vérification antérieure ne constitue ni une garantie ni une validation clinique.

## À vous de pratiquer

Terminez le [devoir](assignment.md). Si l’accès au cloud n’est pas disponible, soumettez
un contrat de données et un plan de configuration annoté, en indiquant explicitement les étapes en direct comme bloquées ;
n’inventez pas de captures d’écran ni de métriques.

Pour approfondir le ML classique, consultez le programme de classification de Microsoft
[ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Il complète les notions d’évaluation sans modifier la plateforme de cette leçon.

Pour découvrir un autre sujet facultatif, explorez le programme de Microsoft
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
Ses leçons sur les applications d’IA générative ne remplacent pas cette expérience Azure ML classique dans Studio
et n’ajoutent aucune exigence au devoir.

## Parcours de solution

Comparez votre configuration au tableau et aux paramètres de tâche à portée limitée de la
[leçon 19](../19-Azure/README.md). La référence comprend des vérifications de requêtes locales
et un flux de travail Azure facultatif et protégé. Un algorithme gagnant ou une
prédiction différent n’est pas en soi une erreur.

Vérifiez plutôt que la cible et les/caractéristiques sont correctes, que le jeu de test a été mis à part,
que les métriques sont finies, que la traçabilité est consignée et que le nettoyage est vérifié. L’absence de quota
ou un échec de l’entraînement doivent être documentés honnêtement.

## Vérification des connaissances

1. Pourquoi faut-il exclure une mesure de suivi d’une prédiction de référence ?
2. Pourquoi un AUC de validation élevé ne démontre-t-il pas une utilité clinique ?

## Récapitulatif du chapitre

Vous avez relié les décisions relatives aux jeux de données au flux de travail AutoML de Studio et appris à
distinguer une petite expérience pédagogique d’un système opérationnel. Dans la
prochaine leçon, vous exprimerez ces mêmes décisions à l’aide du SDK v2 pris en charge.

[Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Révision et étude personnelle

Sources consultées le 11 décembre 2026 :

- [Configurer AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Points de terminaison MLflow gérés et format d’entrée](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Authentifier les points de terminaison en ligne](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Jeu de données UCI et attribution](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Les anciennes captures d’écran du dépôt sont des illustrations historiques, et non des preuves
du comportement actuel de l’interface. Aucune suppression d’Azure Container Instances n’est impliquée ;
ce cours privilégie désormais les points de terminaison gérés avec authentification.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->