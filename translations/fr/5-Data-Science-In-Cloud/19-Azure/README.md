# Science des données dans le cloud &#58; Azure Machine Learning SDK v2

## Introduction

Dans la leçon 18, vous avez utilisé Azure Machine Learning Studio pour décrire une
expérience d’entraînement&#46; Ici, vous décrivez la même tâche classique de classification tabulaire en
Python&#46; La plateforme reste **Azure Machine Learning**, et non un autre service d’IA
&#46;

Commencez en local &#58; vous pouvez valider les données et construire des objets SDK sans vous connecter
ni dépenser d’argent&#46; L’entraînement et le déploiement facultatif sont des étapes distinctes, explicitement
autorisées&#46; **Les vérifications hors ligne ne prouvent pas qu’une tâche cloud ou un point de terminaison
fonctionne.**

[Quiz préalable au cours](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Objectifs d’apprentissage

Vous allez relier les étapes de capture, d’analyse et de maintenance du cycle de vie aux ressources Azure ML
versionnées&#46; Une version est un instantané nommé qui permet
d’identifier quelles entrées ont produit un résultat&#46;

À la fin de cette leçon, vous saurez préparer une partition sans fuite de données, décrire une tâche AutoML limitée, retracer la filiation des données, des tâches,
des tâches de/données, des/environnements et des/modèles, et expliquer comment tester et
supprimer un point de terminaison géré authentifié facultatif&#46;

## Fondements conceptuels

La cible `DEATH_EVENT` signifie **le décès pendant le suivi chez les patients atteints d’insuffisance cardiaque
;**. Cela ne signifie pas une crise cardiaque ni l’apparition d’une insuffisance cardiaque&#46; Ce
petit jeu de données historique est destiné à l’enseignement, et non au diagnostic, au triage ou au traitement&#46;
La variation des périodes de suivi et la population sélectionnée limitent la généralisation&#46;

Nous omettons `time` (la durée du suivi) des prédicteurs, car elle n’est pas connue au moment de référence
de prédiction proposé&#46; Son retrait ne transforme pas cet exercice
en modèle clinique validé&#46; Consultez la [leçon 18](../18-Low-Code/README.md) pour connaître
la signification des caractéristiques, l’attribution des sources et les paramètres Studio correspondants&#46;

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1&#46; Préparer votre environnement local

Utilisez l’environnement Python du cours pour les notebooks&#46; Installez le profil cloud supplémentaire
[dans](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) un environnement isolé, et non dans l’environnement
qui exécute une application de production&#46; Python 3&#46;10–3&#46;13 satisfait aux exigences de ces
packages clients ; l’environnement d’entraînement AutoML géré à distance
est un environnement différent&#46;

Les versions publiques stables vérifiées le **11 décembre 2026** sont
`azure-ai-ml==1.35.2` et `azure-identity==1.27.1`&#46; « SDK v2 » désigne la génération de l’API ;
la `1.x` version du package **n’en fait** pas le SDK v1&#46; La méthode obsolète
`azureml.core`/`azureml-sdk` n’est pas utilisée&#46; Ne copiez pas ses exemples `AutoMLConfig`,
`AciWebservice` ni `Model.deploy` dans ce notebook&#46;

Depuis `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Ces tests construisent et sérialisent de véritables entités SDK avec le réseau bloqué&#46;
Ils rejettent également les entrées de notation mal formées&#46; Ils ne s’authentifient pas, ne soumettent pas de
tâches et ne valident pas les autorisations de service&#46;

### Récupérer et préparer les données

Téléchargez le fichier ZIP [UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
et extrayez&#45;le dans `heart_failure_clinical_records_dataset.csv` ce dossier `artifacts/source`.
Vous pouvez également obtenir les mêmes octets depuis le [miroir Kaggle du cours](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Ne téléversez pas de données personnelles de patients&#46; Les octets source ont été vérifiés avec cette somme SHA&#45;256 &#58;

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Le [script de préparation](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) vérifie cette somme, les 13 colonnes source,
les valeurs numériques finies, les 299 lignes et le nombre de valeurs cibles (203 zéros, 96 uns).
Tout téléchargement différent doit être examiné, et non accepté silencieusement comme version 1&#46;

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Il écrit 239 lignes d’entraînement et 60 lignes de test mises de côté, ainsi qu’un fichier `MLTable` à côté de chaque fichier CSV,
`request.json` et `data-manifest.json`&#46; Un MLTable décrit comment lire une table&#46;
Chaque fichier convertit explicitement `DEATH_EVENT` en entier &#58; le texte CSV ne
déclare pas les types de colonnes, et Studio rejette les cibles décimales inférées pour
la classification&#46; Cette instruction de lecture ne modifie pas les valeurs du CSV&#46;
Le SDK ne téléverse le dossier que si vous enregistrez explicitement les données&#46;

La partition utilise la graine 42 dans chaque classe cible, avec 19 cas positifs dans le jeu de test&#46;
Gardez ce jeu de test à l’écart de la sélection du modèle&#46; Les fichiers CSV préparés contiennent 11 prédicteurs de référence
et la cible ; aucun ne contient `time`.

### Ouvrir les notebooks

Exécutez [le notebook guidé](notebook.ipynb) depuis le répertoire de cette leçon&#46; Il commence
avec une entrée synthétique servant uniquement à tester le format de la requête, et non à simuler des preuves cliniques&#46; Exécutez
le notebook de référence [depuis](solution/notebook.ipynb) ce répertoire ; `solution`;
il repère explicitement le dossier parent et les artefacts&#46;

Tous les commutateurs cloud du notebook de référence sont désactivés par défaut `False`&#46; Laissez&#45;les désactivés jusqu’à ce que le
contrôle ci&#45;dessous soit satisfait&#46; N’utilisez pas « Exécuter tout » après avoir activé les opérations cloud&#46;

## 2&#46; Autoriser une petite exécution d’entraînement

Utilisez un espace de travail Azure ML existant et explicitement approuvé&#46; Avant de vous connecter, convenez de l’abonnement,
du groupe de ressources, de la région, des autorisations approuvées par l’administrateur, du quota CPU et du
budget financier&#46; Le notebook ne crée pas d’espace de travail et n’attribue pas de
rôles&#46; Demandez à l’administrateur uniquement les autorisations requises sur l’espace de travail pour les données et les tâches,/le calcul,
et (si nécessaire,) les opérations sur les points de terminaison, et non l’accès Propriétaire à l’échelle de l’abonnement&#46;

Après autorisation, authentifiez&#45;vous avec Azure CLI sur votre machine et sélectionnez
l’abonnement approuvé&#46; La référence utilise `AzureCliCredential` afin
d’utiliser cette connexion volontaire plutôt que d’essayer des identifiants sans rapport&#46; Définissez
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` et
`AZUREML_TRAINING_SKU` dans votre shell local&#46; Ces identifiants sont des paramètres de configuration,
pas des secrets ; ne mettez jamais de jetons ou d’identifiants dans un notebook&#46;

Le SKU est choisi délibérément après vérification de la disponibilité régionale, de la mémoire, du
prix et du quota&#46; Une taille CPU telle que `Standard_DS3_v2` est un exemple, et non une
garantie de capacité ni un prix fixe&#46;

| Paramètre | Valeur par défaut du cours | Raison |
| --- | --- | --- |
| Nœuds d’entraînement | Minimum 0, maximum 1 | Réduire les ressources de calcul d’entraînement inactives&#46; |
| Mise à l’échelle à l’inactivité | 120 secondes | Éviter un nœud minimum toujours actif&#46; |
| Concurrence des essais | 1 | Limiter les entraînements simultanés&#46; |
| Délai d’expiration AutoML / délai d’expiration de l’essai | 20 / 5 minutes | Limiter la recherche ; aucun modèle utile n’est garanti&#46; |
| Essais / plis de validation | 3 / 3 | Recherche restreinte avec validation croisée sur les seules données d’entraînement&#46; |
| Ensemble / tâches d’explicabilité | Désactivés au départ | Éviter du travail supplémentaire en dehors du délai principal&#46; |
| Instance de calcul du notebook | Non requise | Orchestrer localement plutôt que louer une autre machine virtuelle&#46; |
| Déploiement en ligne | Désactivé | L’inférence provisionnée peut être facturée même lorsqu’elle est inactive&#46; |

Les délais d’expiration ne constituent pas un plafond de dépenses &#58; la mise en file d’attente, le provisionnement, le stockage et le nettoyage peuvent/prolonger la durée écoulée&#46; La référence annule également une tâche d’entraînement inachevée
après une fenêtre de surveillance locale de 30 minutes&#46; Surveillez Cost Management et la tâche
dans Studio ; le fait de se déconnecter du notebook
ne **l’annule** pas à distance&#46;

## 3&#46; Créer, inspecter et retracer la tâche

L’assistant crée une tâche sans l’envoyer à Azure&#46; Commencez par un petit objet &#58;

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

La référence enregistre le dossier préparé comme MLTable explicitement versionnée,
puis transmet à cette fonction l’ID de ressource renvoyé&#46; Elle utilise la classification,
`AUC_weighted` et une validation croisée à trois plis&#46; L’AUC mesure le classement selon différents
seuils ; ce n’est ni une probabilité individuelle calibrée ni une approbation clinique&#46;
Examinez également le rappel par classe, la matrice de confusion et les limites de la population&#46;

Après qu’une tâche parente est **terminée,** utilisez « Modèles &#43; tâches enfants » dans Studio **pour inspecter** l’essai sélectionné&#46;
Notez le nom exact de sa tâche enfant et une métrique principale finie comprise entre 0 et 1&#46; Ne sélectionnez pas le modèle en examinant les résultats du jeu de test mis de côté&#46; La
référence vous demande délibérément d’examiner cette tâche enfant plutôt que d’introduire un deuxième environnement d’exécution AutoML
local
MLflow&#46;/Dans

« Sorties &#43; journaux », **vérifiez que le dossier**, contient `outputs/mlflow-model` , la signature du modèle et son fichier
`MLmodel`&#46; Le notebook enregistre `conda.yaml`ce dossier, et non un fichier pickle supposé, avec un nom et une version de modèle explicites&#46;
Il télécharge ensuite le modèle enregistré via l’API de ressources de modèle et vérifie
la signature des caractéristiques, l’emplacement du fichier de dépendances et les sommes de contrôle des fichiers, sans désérialiser le modèle&#46;
Cela évite aussi
, qui appelle en interne `jobs.download()`la récupération non prise en charge de tâches enfants pour certaines exécutions AutoML&#46;
Il vérifie que la tâche sélectionnée est une tâche enfant terminée répertoriée sous cette tâche parente&#46;
Certaines tâches enfants AutoML peuvent être répertoriées via le SDK, mais leur récupération avec
n’est pas prise en charge&#46; La référence utilise le listing, et non cette récupération
`jobs.get(child_name)`non prise en charge&#46; Si le listing n’indique pas l’environnement, copiez la référence versionnée résolue de
la tâche sélectionnée
dans Studio vers **Environnement** &#46; Ne remplacez pas cette référence par une version supposée ou une `REVIEWED_ENVIRONMENT_ID`.
étiquette&#46; `latest` La référence recherche cette version exacte de l’environnement dans son registre ou dans l’espace de travail actuel ; un ID bien formé mais inexistant ne suffit pas&#46;

Elle consigne l’ID de l’environnement résolu et sa provenance avec les ID des données, de la tâche parente,
de la tâche enfant et du modèle dans
&#46; Conservez la définition de l’environnement, le code d’entraînement généré et les fichiers de dépendances du modèle comme preuves de votre exécution&#46;
La référence d’environnement examinée manuellement n’est pas présentée comme ayant été déduite automatiquement du SDK&#46; `lineage.json`La référence refuse d’écraser un
existant&#46; Avant de lancer une autre exécution, terminez et vérifiez le nettoyage, puis conservez ce reçu sous son ID d’exécution dans votre répertoire de preuves&#46;
Ne supprimez jamais un reçu non terminé pour contourner cette vérification ; c’est ce qui vous permet de retrouver les ressources après l’échec d’une session de notebook&#46;
AutoML choisit son environnement d’entraînement géré ; un SDK dont la version est épinglée localement n’épingle pas cet environnement d’exécution à distance&#46; Ne le remplacez pas par une image « latest » inventée&#46;

Pour une reproductibilité stricte du réentraînement, examinez le code d’entraînement exporté et l’environnement résolu avant de créer une tâche de commande distincte&#46; `lineage.json`La référence refuse d’écraser un
reçu existant&#46; Avant de lancer une autre exécution, terminez et vérifiez le nettoyage, puis conservez ce reçu sous son ID d’exécution dans votre répertoire de preuves&#46;
Ne supprimez jamais un reçu inachevé pour contourner cette vérification ; c’est ainsi que vous retrouverez les ressources après l’échec d’une session de notebook&#46;
AutoML choisit son environnement d’entraînement géré ; un SDK dont la version est épinglée localement ne fixe pas la version de l’environnement d’exécution distant&#46; Ne le remplacez pas par une image « latest » inventée&#46;

Pour un réentraînement strictement reproductible, examinez le code d’entraînement exporté et l’environnement résolu avant de créer une tâche de commande distincte&#46;
4&#46; Inférence HTTPS gérée facultative et nettoyage
La référence associe un modèle
MLflow enregistré à un

## adaptateur de notation explicite

et à l’environnement d’entraînement résolu&#46; Pour cet exemple AutoML, utilisez l’environnement correspondant, organisé par Microsoft, et vérifiez qu’il prend en charge le modèle exporté et le serveur d’inférence&#46; N’inventez pas d’étiquette d’image et n’installez pas de packages dans une image de conteneur non examinée&#46; `python_function` Il s’agit de la méthode documentée de notation personnalisée, et non de la génération automatique d’un environnement sans code&#46; L’adaptateur charge une fois le modèle vérifié, lit les noms des caractéristiques dans la signature du modèle, valide les requêtes et renvoie des étiquettes de classe numériques&#46;
[Il n’installe pas de packages&#46; Fournir uniquement un environnement d’entraînement ne prouve pas qu’un conteneur d’inférence généré automatiquement démarrera&#46;](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) Vérifiez le
quota réservé aux points de terminaison gérés
et pas seulement le nombre de cœurs d’une machine virtuelle&#46; Pour les SKU soumis à une réserve d’instances de 20 %, une instance nécessite un quota pour deux après arrondi supérieur&#46; Un
DS3&#95;v2
nécessitait donc huit cœurs de famille disponibles lors de la validation, et non six&#46; Choisissez un SKU approuvé qui satisfait aux exigences de mémoire à l’exécution et au quota réel ; ne contournez pas cette vérification et ne supposez pas qu’une instance plus petite fonctionnera toujours&#46;

L’assistant revérifie les sommes de contrôle des artefacts téléchargés avant le déploiement&#46; Vérifiez la signature du
modèle avant d’envoyer le JSON préparé&#46; Une
enveloppe de
script de notation généré
est un contrat

différent&#46; [Si le quota de service et le](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
budget ont été approuvés séparément, définissez
et DS3_v2
activez le déploiement&#46; Le point de terminaison géré utilise l’authentification Microsoft Entra, une instance et HTTPS&#46; L’identité appelante a également besoin de l’autorisation appropriée pour noter le point de terminaison&#46; Ne désactivez pas la vérification TLS et n’affichez pas les jetons porteurs&#46; Le notebook vérifie une URI de notation HTTPS, appelle le déploiement spécifié et contrôle qu’il renvoie un résultat entre 0 et 1 pour chaque entrée&#46; Il ne garantit jamais
des étiquettes particulières&#46; Les requêtes auxquelles il manque des colonnes doivent échouer à la validation ; Azure peut renvoyer directement HTTP 400 ou
422, ou HTTP 424 avec un en&#45;tête d’erreur de modèle indiquant

422&#46; Les échecs d’authentification ne constituent pas des tests valides d’entrées mal formées&#46;
En cas d’échec du déploiement, l’assistant tente d’enregistrer les journaux de diagnostic localement avant le nettoyage&#46; Gardez&#45;les privés&#46; Un échec au démarrage du conteneur nécessite un diagnostic à l’exécution, et non une authentification affaiblie ou l’hypothèse que le quota est en cause&#46; `input_data` Utilisez une seule fois les étiquettes du jeu de test mis de côté pour rapporter l’exactitude et le rappel par classe, en indiquant la référence de la classe majoritaire et la petite taille du jeu de test&#46; Ajuster à plusieurs reprises le modèle sur ce jeu en ferait un autre jeu de validation&#46; Les explications facultatives du modèle entraînent du travail supplémentaire et expliquent le modèle ajusté, pas la causalité&#46;
Effectuez le nettoyage explicitement confirmé de la référence, même après des échecs&#46; Il `Inputs` supprime uniquement le point de terminaison et le cluster d’entraînement portant les noms uniques et les balises de propriété de cette exécution&#46; La suppression du point de terminaison supprime ses déploiements&#46; Confirmez la suppression et vérifiez dans Studio les tâches en cours, les nœuds et les instances de calcul créées séparément&#46; Les ressources de données du modèle, les blobs téléversés, les images du registre et les journaux peuvent **subsister et entraîner des frais&#46; Archiver une ressource ne supprime pas les octets qu’elle contient&#46; Supprimez un groupe de ressources entier uniquement selon une procédure de nettoyage distincte, dédiée et approuvée — pas depuis ce notebook&#46;** La suppression réversible de l’espace de travail

Azure ML/peut conserver les métadonnées et réserver pendant 14 jours le nom d’un espace de travail supprimé&#46; La suppression d’un groupe de ressources n’implique pas que le nom soit immédiatement réutilisable&#46; Pour un espace de travail jetable faisant l’objet d’une autorisation distincte, examinez la suppression définitive `AZUREML_SERVING_SKU` avant
de supprimer
(`aad_token`)son groupe de ressources ; ne purge jamais un espace de travail
partagé pour contourner un conflit
de nom&#46;
Utilisez une seule fois les étiquettes du jeu de test mis de côté pour rapporter l’exactitude et le rappel par classe, en indiquant la référence de la classe majoritaire et la petite taille du jeu de test&#46; Ajuster à plusieurs reprises le modèle sur ce jeu en ferait un autre jeu de validation&#46; Les explications facultatives du modèle entraînent du travail supplémentaire et expliquent le modèle ajusté, pas la causalité&#46;/Effectuez le nettoyage explicitement confirmé de la référence, même après des échecs&#46; Il supprime uniquement le point de terminaison et le cluster d’entraînement portant les noms uniques et les balises de propriété de cette exécution&#46; La suppression du point de terminaison supprime ses déploiements&#46; Confirmez la suppression et vérifiez dans Studio les tâches en cours, les nœuds et les instances de calcul créées séparément&#46; Les ressources de données du modèle, les blobs téléversés, les images du registre et les journaux peuvent subsister et entraîner des frais&#46; Archiver une ressource ne supprime pas les octets qu’elle contient&#46; Supprimez un groupe de ressources entier uniquement selon une procédure de nettoyage distincte, dédiée et approuvée — pas depuis ce notebook&#46;
La suppression réversible de l’espace de travail
Azure ML/peut conserver les métadonnées et réserver pendant 14 jours le nom d’un espace de travail supprimé&#46; La suppression d’un groupe de ressources n’implique pas que le nom soit immédiatement réutilisable&#46; Pour un espace de travail jetable faisant l’objet d’une autorisation distincte, examinez la suppression définitive
400/avant
de supprimer
son groupe de ressources ; ne purge jamais un espace de travail
partagé pour contourner un conflit

de nom&#46;
La cible
signifie
le décès pendant le suivi chez les patients atteints d’insuffisance cardiaque

;
Cela ne signifie pas une crise cardiaque ni l’apparition d’une insuffisance cardiaque&#46; Ce petit jeu de données historique est destiné à l’enseignement, et non au diagnostic, au triage ou au traitement&#46;
La variation des périodes de suivi et la population sélectionnée limitent la généralisation&#46;
Nous omettons la durée du suivi des prédicteurs, car elle n’est pas connue au moment de référence de prédiction proposé&#46;
Son retrait/ne transforme pas cet exercice en modèle clinique validé&#46; Consultez la leçon 18 pour connaître la signification des caractéristiques, l’attribution des sources et les paramètres Studio correspondants&#46;
Azure ML
suppression réversible de l’espace de travail
peut conserver les métadonnées et réserver pendant 14 jours le nom d’un espace de travail supprimé&#46; La suppression d’un groupe de ressources n’implique pas que le nom soit immédiatement réutilisable&#46; Pour un espace de travail jetable faisant l’objet d’une autorisation distincte, examinez la suppression définitive

avant [de supprimer](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
son groupe de ressources ; ne purge jamais un espace de travail
partagé pour contourner un conflit
de nom&#46; **supprimer** le
espace de travail partagé/de noms
&#46;

## Pour tout assembler

Vous disposez maintenant de deux types de preuves distincts : les vérifications locales du schéma/de l’API et,
uniquement après une exécution autorisée, les résultats du service en direct. Consignez-les séparément.
Conservez ensemble le hachage source, les hachages des partitions dérivées, l’actif exact,/l’environnement/les ID de tâche,
la métrique, la signature du modèle, la forme de la réponse et le reçu de nettoyage.

Le 11 décembre 2026, les vérifications isolées d’Azure ML classique ont permis d’effectuer l’enregistrement des données,
les trois essais AutoML limités, l’enregistrement du modèle et la vérification des cinq
fichiers de modèle téléchargés. L’adaptateur de scoring explicite a été déployé sur une DS2_v2
instance dotée de l’environnement résolu sélectionné par Microsoft et a renvoyé 60
prédictions numériques via un point de terminaison HTTPS authentifié.

La précision sur l’ensemble réservé était de **70%**, contre **68.3%** une référence de la classe majoritaire de
La sensibilité pour la classe des décès n’était que de **36.8%**; la sensibilité pour la classe des non-décès était de
**85.4%**. L’AUC de validation croisée à l’entraînement de **0.7738** est une métrique différente
calculée sur d’autres lignes. Ces résultats obtenus sur une petite cohorte ne constituent pas une validation clinique.

La première vérification avec une requête mal formée a révélé un échec d’analyse des erreurs du SDK, car
l’adaptateur renvoyait une chaîne d’erreur au lieu d’un objet contenant un code et un
message. Après cette correction, un suivi limité en direct a vérifié à la fois l’invocation du SDK
et l’accès direct par HTTPS authentifié. Chacun a renvoyé les mêmes 60 prédictions
pour une entrée valide. Les requêtes comportant une colonne manquante ou un entier trop grand ont chacune renvoyé
HTTP 424, avec un statut de modèle 400 et une erreur structurée `InvalidRequest` Ici,
le code 424 indique que le modèle a rejeté l’entrée ; il s’agit de vérifications de rejet attendues,
et non de prédictions réussies ni d’échecs d’authentification.

Le suivi a réutilisé le modèle vérifié et l’environnement exact préconstruit sans
réentraînement, et le hachage du code source de scoring correspondait à celui de l’adaptateur publié. Le
point de terminaison et l’espace de travail dédié ont été supprimés, et l’absence du groupe de ressources
a été vérifiée de manière indépendante. Les échecs antérieurs de démarrage du conteneur et de quota de service
restent de véritables échecs historiques, et non des tests négatifs attendus.

Une visite guidée complète dans le navigateur a ensuite créé l’actif d’entraînement versionné,
terminé une tâche limitée soumise via Studio et examiné ses métriques,
sa matrice de confusion, ses cinq fichiers MLflow et ses métadonnées d’exécution. Son modèle gagnant,
VotingEnsemble, a été enregistré via Studio. Son AUC de validation croisée était de
**0.7644**; ne confondez pas cette exécution avec le modèle entraîné par le SDK évalué ci-dessus.
Consultez [la visite guidée de la leçon 18](../18-Low-Code/README.md#putting-it-together)
pour découvrir la configuration de l’interface et son interprétation.

L’assistant avancé de création de points de terminaison proposait l’authentification Entra et le scoring personnalisé,
mais son sélecteur d’environnements sélectionnés ne listait pas la version résolue du modèle.
La page versionnée du registre restait accessible. Une solution de repli approuvée via le SDK
a déployé cet environnement exact et l’adaptateur inchangé avec le
modèle enregistré dans Studio. L’invocation du SDK et l’accès HTTPS authentifié ont de nouveau renvoyé
60 prédictions correspondantes, et les deux cas d’entrée mal formée ont renvoyé HTTP 424 avec
un statut de modèle 400 et `InvalidRequest`.

Pour ce modèle entraîné avec Studio, la précision sur l’ensemble réservé était de **71.67%** contre
la même **68.33%** référence. La sensibilité pour la classe des décès était de **26.32%** et la sensibilité pour la classe des non-décès était de
La **92.68%**. précision supérieure ne signifiait pas une meilleure reconnaissance de
la classe des décès. Ces résultats correspondent à l’exécution distincte de VotingEnsemble,
et non au modèle RandomForest entraîné précédemment avec le SDK. Aucune AUC sur l’ensemble réservé n’a été calculée à partir
des étiquettes de classe recueillies.

L’onglet natif Studio **Test** est apparu une fois le déploiement terminé. Sa
requête d’une ligne déclenchée par l’utilisateur a affiché **Échec du test du modèle : erreur réseau**,
alors que cette même requête a réussi via HTTPS authentifié. L’inférence dans le navigateur
n’est donc pas vérifiée ; la réussite du service n’efface pas l’échec de l’interface.
Ne changez pas silencieusement d’environnement d’exécution, ne désactivez pas l’authentification et n’affaiblissez pas
les protections du navigateur. Conservez les justificatifs de nettoyage à portée limitée pour chaque exécution ; la facturation cloud finale
n’est pas encore vérifiée.

## À vous de pratiquer

Terminez le [travail demandé](assignment.md). Sans accès à Azure, soumettez les vérifications locales et une spécification de tâche examinée, en indiquant explicitement que les étapes en direct sont bloquées.
Cela constitue une preuve utile, et non une affirmation qu’un modèle a été déployé.
Comparez votre explication de la classification et de l’évaluation aux leçons de Microsoft sur

la classification dans ML for Beginners
[.](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Ce contenu supplémentaire sur le ML classique ne remplace pas la plateforme Azure ML.

Si vous souhaitez plus tard créer des applications d’IA générative, le parcours de Microsoft
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
est une formation facultative et distincte. Ses modèles et ses flux de travail applicatifs ne
remplacent pas l’expérience classique Azure ML SDK v2 de cette leçon.

## Visite guidée de la solution

Le [carnet de notes de référence](solution/notebook.ipynb) sépare la préparation, l’entraînement,
la sélection,/l’enregistrement, le déploiement et le nettoyage. Lisez la cellule explicative
avant d’activer chaque étape. L’assistant est partagé avec le carnet de notes guidé, de sorte que
les schémas de leurs charges utiles et leurs paramètres de tâche sécurisés ne peuvent pas diverger indépendamment.

Les résultats locaux attendus sont de 239 lignes,/60 lignes d’entraînement,/des lignes de test sans cible,/ni colonnes de suivi
dans les requêtes, et des tests hors ligne réussis. Les modèles gagnants, les métriques et les étiquettes de prédiction en direct dépendent de l’exécution ; les échecs et l’indisponibilité des quotas doivent être signalés.
Les échecs et l’indisponibilité des quotas doivent être signalés.

## Vérification des connaissances

1. Pourquoi l’exclusion de `time` réduit-elle les fuites d’information au moment de la prédiction sans pour autant prouver la validité clinique ?
2. Quels coûts peuvent subsister lorsqu’un cluster d’entraînement à minimum nul devient inactif ?

## Récapitulatif du chapitre

Vous avez relié un contrat de données à un flux AutoML limité et versionné, et appris
où s’arrête la preuve locale. Ensuite, la leçon 20 explore la manière de questionner les preuves
dans des applications du monde réel.

[Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Sources et vérification des versions

Vérifié le 11 décembre 2026 :

- [Historique des versions d’Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) et [historique des versions d’Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): les versions stables actuelles du client sont épinglées ci-dessus ; les versions non publiées ne sont pas destinées à l’installation.
- [Versions de PyYAML](https://github.com/yaml/pyyaml/releases): l’analyseur épinglé lit les métadonnées du modèle exporté avec `safe_load`; le profil ne constitue pas un fichier de verrouillage transitif complet.
- [Configurer AutoML avec le SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classification et limites.
- [Exemple officiel d’AutoML tabulaire](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): tâches enfants et artefacts générés ; son jeu de données diffère du nôtre.
- [Guide des points de terminaison managés MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): modèles enregistrés, scoring sans code et scoring personnalisé explicite, ainsi que `input_data`.
- [Authentification des points de terminaison](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) et [autorisations de l’espace de travail](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Avis de fin de prise en charge du SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): la prise en charge a pris fin le 30 juin 2026 ; cela ne signifie pas que toutes les tâches v1 existantes ont cessé de s’exécuter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->