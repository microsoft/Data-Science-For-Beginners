# Introduction à la science des données Lifecycle

|![ Sketchnote par [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introduction au cycle de vie de la science des données - _Croquis de [@nitya](https://twitter.com/nitya)_ |

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Objectifs d’apprentissage et prérequis

S’appuyer sur les leçons 1 à 8 : distinguer les décisions de collecte, de traitement et de maintenance ;
poser aux parties prenantes des questions mesurables ; et évaluer si un jeu de données permet d’y répondre.
Le devoir utilise le fichier CSV de taxis inclus et les bases de pandas vues à la leçon 7
(ou un tableur). Vous n’avez pas besoin d’un compte cloud.

À ce stade, vous avez probablement compris que la science des données est un processus. Ce processus peut être décomposé en 5 étapes :

- Collecte
- Traitement
- Analyse
- Communication
- Maintenance


Cette leçon porte sur 3 étapes du cycle de vie : la collecte, le traitement et la maintenance.

![Schéma du cycle de vie de la science des données](../../../../translated_images/fr/data-science-lifecycle.a1e362637503c4fb.webp)
> Photo de [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Collecte

Avant de commencer le devoir, utilisez l’environnement Python du cours et ouvrez
`notebook.ipynb` dans le répertoire de cette leçon comme répertoire de travail. Aucun compte Azure
n’est nécessaire : l’échantillon de données de taxis est déjà inclus dans le dépôt.

La première étape du cycle de vie est très importante, car les étapes suivantes en dépendent. Elle combine pratiquement deux étapes : l’acquisition des données et la définition de l’objectif et des problèmes à résoudre. 
Définir les objectifs du projet exige de mieux comprendre le problème ou la question. Tout d’abord, nous devons identifier les personnes qui ont besoin que leur problème soit résolu et les faire participer. Il peut s’agir de parties prenantes d’une entreprise ou de commanditaires du projet, qui peuvent aider à déterminer qui ou quoi bénéficiera du projet, ainsi que ce dont ces personnes ont besoin et pourquoi. Un objectif bien défini doit être mesurable et quantifiable afin de déterminer un résultat acceptable. 

Questions qu’un spécialiste des données peut poser :

-	Ce problème a-t-il déjà été abordé ? Qu’a-t-on découvert ?
-	L’objectif et la finalité sont-ils compris par toutes les personnes concernées ?
-	Y a-t-il des ambiguïtés et comment les réduire ?
-	Quelles sont les contraintes ?
-	À quoi le résultat final pourrait-il ressembler ?
-	Quelles ressources ((temps, personnel, capacité de calcul)) sont disponibles ?

Il faut ensuite identifier, collecter, puis explorer les données nécessaires pour atteindre les objectifs définis. Lors de cette étape d’acquisition, les spécialistes des données doivent également évaluer la quantité et la qualité des données. Cela nécessite une certaine exploration des données pour confirmer que celles qui ont été acquises permettront d’obtenir le résultat souhaité.  

Questions qu’un spécialiste des données peut poser à propos des données :

-	Quelles données sont déjà à ma disposition ?
-	À qui appartiennent ces données ?
-	Quelles sont les préoccupations liées à la confidentialité ? 
-	Ai-je suffisamment de données pour résoudre ce problème ?
-	Les données sont-elles d’une qualité suffisante pour ce problème ?
-	Si ces données me permettent de découvrir des informations supplémentaires, devrions-nous envisager de modifier ou de redéfinir les objectifs ?

## Traitement

L’étape de traitement du cycle de vie vise à découvrir des tendances dans les données et à créer des modèles. Certaines techniques utilisées à cette étape nécessitent des méthodes statistiques pour mettre au jour ces tendances. En général, cette tâche serait fastidieuse pour un humain travaillant sur un grand jeu de données ; on s’appuie donc sur les ordinateurs pour effectuer le gros du travail et accélérer le processus. C’est également à cette étape que la science des données et l’apprentissage automatique se rejoignent. Comme vous l’avez appris dans la première leçon, l’apprentissage automatique consiste à construire des modèles pour comprendre les données. Les modèles représentent les relations entre les variables des données et permettent de prévoir des résultats.

Les techniques couramment utilisées à cette étape sont présentées dans le programme ML for Beginners. Suivez les liens pour en savoir plus :

- [Classification](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): organiser les données en catégories pour les utiliser plus efficacement.
- [Regroupement](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): regrouper les données en groupes similaires.
- [Régression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): déterminer les relations entre les variables afin de prédire ou de prévoir des valeurs.

## Maintenance

Dans le schéma du cycle de vie, vous avez peut-être remarqué que la maintenance se situe entre la collecte et le traitement. La maintenance est un processus continu de gestion, de stockage et de sécurisation des données tout au long d’un projet ; elle doit être prise en compte pendant toute sa durée. 

### Stockage des données

Le choix de la manière et de l’emplacement de stockage des données peut influer sur le coût de stockage ainsi que sur la rapidité d’accès aux données. Ces décisions ne sont probablement pas prises par un spécialiste des données seul, mais celui-ci peut être amené à choisir comment travailler avec les données en fonction de leur mode de stockage.

Voici quelques aspects des systèmes modernes de stockage des données qui peuvent influencer ces choix : 

**Sur site ou hors site, cloud public ou privé**

**Sur site** signifie héberger et gérer les données sur une infrastructure située dans les locaux de votre organisation ; **hors site** signifie les héberger ailleurs. Les fournisseurs de cloud public partagent l’infrastructure sous-jacente entre plusieurs clients tout en séparant logiquement leurs ressources. Vous devez tout de même choisir les régions appropriées, les contrôles d’accès, les paramètres de conservation et les mesures de protection des données ; l’utilisation du cloud ne vous décharge pas de ces responsabilités. Un cloud privé est destiné à une seule organisation et peut être hébergé sur site ou hors site. Vous découvrirez ces choix dans les [leçons sur le cloud](../../5-Data-Science-In-Cloud/README.md).

**Données froides ou chaudes**

Lors de l’entraînement de vos modèles, vous aurez peut-être besoin de davantage de données d’entraînement. Même si votre modèle vous satisfait, de nouvelles données continueront d’arriver pour lui permettre de remplir son rôle. Dans tous les cas, le coût du stockage et de l’accès aux données augmente à mesure que vous en accumulez. Séparer les données rarement utilisées, appelées données froides, des données fréquemment consultées, appelées données chaudes, peut permettre de réduire les coûts de stockage grâce à des solutions matérielles ou logicielles. Si vous devez accéder aux données froides, leur récupération peut prendre un peu plus de temps que celle des données chaudes.

### Gestion des données

En travaillant avec des données, vous découvrirez peut-être que certaines doivent être nettoyées à l’aide de techniques abordées dans la leçon consacrée à la [préparation des données](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) pour créer des modèles précis. Lorsque de nouvelles données arrivent, certaines des mêmes opérations sont nécessaires pour maintenir une qualité constante. Certains projets font appel à un outil automatisé pour le nettoyage, l’agrégation et la compression des données avant leur transfert vers leur emplacement définitif. Azure Data Factory est un exemple de ce type d’outil.

### Sécurisation des données

L’un des principaux objectifs de la sécurisation des données est de s’assurer que les personnes qui les utilisent maîtrisent ce qui est collecté et le contexte dans lequel ces données sont utilisées. Sécuriser les données consiste à en limiter l’accès aux seules personnes qui en ont besoin, à respecter les lois et réglementations locales et à maintenir des normes éthiques, comme expliqué dans la [leçon sur l’éthique](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Voici quelques mesures qu’une équipe peut prendre pour assurer la sécurité :

- Vérifier que toutes les données sont chiffrées
- Informer les clients de la manière dont leurs données sont utilisées
- Retirer l’accès aux données aux personnes qui ont quitté le projet 
- Autoriser uniquement certains membres du projet à modifier les données


## 🚀 Défi

Il existe de nombreuses versions du cycle de vie de la science des données. Les noms et le nombre d’étapes peuvent varier, mais elles comprennent les mêmes processus que ceux mentionnés dans cette leçon.

Explorez le [cycle de vie du processus Team Data Science](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) et le [processus standard intersectoriel pour l’exploration de données](https://www.datascience-pm.com/crisp-dm-2/). Nommez 3 similitudes et différences entre les deux.

|Processus Team Data Science (TDSP)|Processus standard intersectoriel pour l’exploration de données (CRISP-DM)|
|--|--|
|![Cycle de vie de la science des données](../../../../translated_images/fr/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Image de la Data Science Process Alliance](../../../../translated_images/fr/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Image de [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Image de [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Révision et étude autonome

La mise en œuvre du cycle de vie de la science des données fait appel à plusieurs rôles et tâches, certains pouvant porter sur des parties précises de chaque étape. Le processus Team Data Science propose quelques ressources qui expliquent les types de rôles et de tâches qu’une personne peut assumer dans un projet.

* [Rôles et tâches du processus Team Data Science](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Exécuter des tâches de science des données : exploration, modélisation et déploiement](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Devoir

[Évaluation d’un jeu de données](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->