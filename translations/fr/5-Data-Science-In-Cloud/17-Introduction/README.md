# Introduction à la science des données dans the Cloud

|![ Sketchnote par [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| La science des données dans le cloud : introduction - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |


Dans cette leçon, vous découvrirez les principes fondamentaux du cloud, puis verrez pourquoi il peut être intéressant d’utiliser des services cloud pour exécuter vos projets de science des données. Nous examinerons également quelques exemples de projets de science des données exécutés dans le cloud. 


## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Qu’est-ce que le cloud ?

Le cloud, ou informatique en nuage, consiste à fournir sur Internet un large éventail de services informatiques hébergés sur une infrastructure, selon un modèle de paiement à l’usage. Ces services comprennent notamment le stockage, les bases de données, les réseaux, les logiciels, l’analyse et les services intelligents. 

On distingue généralement les clouds publics, privés et hybrides comme suit : 

* Cloud public : un cloud public appartient à un fournisseur de services cloud tiers, qui l’exploite et met ses ressources informatiques à la disposition du public sur Internet. 
* Cloud privé : désigne les ressources de cloud computing utilisées exclusivement par une seule entreprise ou organisation, dont les services et l’infrastructure sont gérés sur un réseau privé. 
* Cloud hybride : relie une infrastructure de cloud privé ou sur site à des services de cloud public, ce qui permet aux organisations de choisir où héberger leurs différentes charges de travail et données.

La plupart des services de cloud computing appartiennent à trois catégories : l’infrastructure en tant que service (IaaS), la plateforme en tant que service (PaaS) et le logiciel en tant que service (SaaS).

* Infrastructure en tant que service (IaaS): les utilisateurs louent une infrastructure informatique, comme des serveurs et des machines virtuelles (VM), du stockage, des réseaux et des systèmes d’exploitation 
* Plateforme en tant que service (PaaS): les utilisateurs louent un environnement pour développer, tester, fournir et gérer des applications logicielles. Ils n’ont pas à se soucier de la mise en place ou de la gestion de l’infrastructure sous-jacente — serveurs, stockage, réseau et bases de données — nécessaire au développement. 
* Logiciel en tant que service (SaaS): les utilisateurs accèdent à des applications logicielles sur Internet, à la demande et généralement par abonnement. Ils n’ont pas à se soucier de l’hébergement et de la gestion de l’application, de l’infrastructure sous-jacente ni de la maintenance, notamment des mises à jour logicielles et des correctifs de sécurité. 

Amazon Web Services, Google Cloud Platform et Microsoft Azure comptent parmi les plus grands fournisseurs de cloud.

La responsabilité est partagée : même si un fournisseur gère les serveurs et les mises à jour logicielles
, vous devez toujours définir les autorisations de données, les contrôles d’accès,
la configuration et les règles de conservation appropriés. Le paiement à l’usage ne constitue pas un plafond de dépenses.
Le stockage et un point de terminaison d’inférence provisionné peuvent continuer à générer des frais même lorsqu’aucun travail d’entraînement
n’est en cours.

## Pourquoi choisir le cloud pour la science des données ? 

Les développeurs et les professionnels de l’informatique choisissent de travailler avec le cloud pour de nombreuses raisons, notamment les suivantes :

* Innovation : vous pouvez enrichir vos applications en intégrant directement des services innovants créés par les fournisseurs cloud.
* Flexibilité : vous ne payez que les services dont vous avez besoin et pouvez choisir parmi une vaste gamme de services. En général, vous payez à l’usage et adaptez vos services à l’évolution de vos besoins. 
* Budget : vous n’avez pas besoin d’investir au départ dans l’achat de matériel et de logiciels ni dans la mise en place et l’exploitation de centres de données sur site ; vous pouvez simplement payer ce que vous utilisez. 
* Évolutivité : vos ressources peuvent évoluer en fonction des besoins de votre projet. Vos applications peuvent ainsi utiliser plus ou moins de puissance de calcul, de stockage et de bande passante, en s’adaptant à tout moment aux facteurs externes. 
* Productivité : vous pouvez vous concentrer sur votre activité plutôt que de consacrer du temps à des tâches que quelqu’un d’autre peut gérer, comme l’administration des centres de données. 
* Fiabilité : le cloud computing offre plusieurs moyens de sauvegarder continuellement vos données et vous permet de mettre en place des plans de reprise après sinistre pour assurer la continuité de votre activité et de vos services, même en temps de crise.
* Sécurité : vous pouvez tirer parti de politiques, de technologies et de contrôles qui renforcent la sécurité de votre projet. 

 Ce sont quelques-unes des raisons les plus courantes pour lesquelles les gens choisissent d’utiliser des services cloud. Maintenant que nous comprenons mieux ce qu’est le cloud et quels sont ses principaux avantages, examinons plus précisément le travail des spécialistes des données et des développeurs qui travaillent avec des données, ainsi que la façon dont le cloud peut les aider à relever plusieurs défis : 

* Stocker de grandes quantités de données : au lieu d’acheter, de gérer et de protéger de gros serveurs, vous pouvez stocker vos données directement dans le cloud, avec des solutions telles qu’Azure Cosmos DB, Azure SQL Database et Azure Data Lake Storage.
* Effectuer l’intégration des données : l’intégration des données est une étape essentielle de la science des données. Elle permet de passer de la collecte des données à la prise de mesures. Grâce aux services d’intégration des données proposés dans le cloud, vous pouvez collecter, transformer et intégrer des données provenant de différentes sources dans un entrepôt de données unique, avec Data Factory. 
* Traiter les données : le traitement de grandes quantités de données nécessite une puissance de calcul importante, et tout le monde n’a pas accès à des machines suffisamment puissantes. C’est pourquoi de nombreuses personnes choisissent d’exploiter directement l’immense puissance de calcul du cloud pour exécuter et déployer leurs solutions. 
* Utiliser des services d’analyse de données : les services cloud tels qu’Azure Synapse Analytics, Azure Stream Analytics et Azure Databricks vous aident à transformer vos données en informations exploitables. 
* Utiliser des services d’apprentissage automatique et d’intelligence des données : au lieu de partir de zéro, vous pouvez utiliser les algorithmes d’apprentissage automatique proposés par le fournisseur cloud, avec des services tels qu’AzureML. Vous pouvez également utiliser des services cognitifs, comme la reconnaissance vocale, la synthèse vocale, la vision par ordinateur et bien d’autres.

## Objectifs d’apprentissage et prérequis

S’appuyer sur le cycle de vie des données pour expliquer quand le calcul à distance/et le stockage sont utiles,
comparer les responsabilités et les coûts des services cloud, et déterminer quand une analyse locale suffit. Il s’agit d’une leçon de lecture et de recherche
: aucun compte, déploiement/ni ressource payante ne sont nécessaires. Les deux leçons suivantes portent toujours sur Azure Machine
Learning et l’apprentissage automatique classique sur données tabulaires.
Apprentissage automatique classique sur données tabulaires.

## Exemples de science des données dans le cloud 

Pour rendre cela plus concret, examinons quelques scénarios. 
 
### Analyse des sentiments sur les réseaux sociaux en temps réel

Il s’agit d’une illustration historique d’architecture, et non d’un exercice à exécuter. À la date de
la révision de ce cours, (le 11 décembre 2026), les données X/Twitter en direct nécessitent un accès à l’API vérifié séparément, le respect des conditions,
des décisions en matière de confidentialité et de consentement, ainsi que la prise en compte des tarifs. Les ressources de diffusion en continu Azure/peuvent également entraîner des coûts. Ne les provisionnez pas pour le travail de recherche de cette leçon
; utilisez un échantillon statique sous licence appropriée pour discuter de la conception.
pour discuter de la conception.

Nous commencerons par un scénario souvent étudié par les personnes qui débutent en apprentissage automatique : l’analyse des sentiments sur les réseaux sociaux en temps réel. 

Imaginons que vous gériez un site d’actualités et souhaitiez exploiter des données en direct pour comprendre quels contenus pourraient intéresser vos lecteurs. Pour en savoir plus, vous pouvez créer un programme qui effectue une analyse des sentiments en temps réel à partir de publications Twitter sur des sujets pertinents pour vos lecteurs. 

Les principaux indicateurs que vous examinerez sont le volume de tweets portant sur des sujets précis ((hashtags)) et les sentiments, déterminés à l’aide d’outils d’analyse qui évaluent les sentiments associés aux sujets spécifiés. 

Voici les étapes nécessaires à la création de ce projet : 

* Créer un hub d’événements pour les données entrantes en continu, qui collectera les données de Twitter 
* Configurer et démarrer une application cliente Twitter, qui appellera les API de diffusion en continu de Twitter 
* Créer une tâche Stream Analytics 
* Spécifier l’entrée et la requête de la tâche 
* Créer un récepteur de sortie et spécifier la sortie de la tâche 
* Démarrer la tâche 

Pour consulter la procédure complète, consultez la [documentation](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analyse d’articles scientifiques

Prenons un autre exemple de projet créé par [Dmitry Soshnikov](http://soshnikov.com), l’un des auteurs de ce programme. 

Dmitry a créé un outil qui analyse des articles sur la COVID. En examinant ce projet, vous verrez comment créer un outil qui extrait des connaissances d’articles scientifiques, en tire des informations utiles et aide les chercheurs à parcourir efficacement de grandes collections d’articles.

Examinons les différentes étapes utilisées : 

* Extraire et prétraiter les informations avec [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Utiliser [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) pour paralléliser le traitement
* Stocker et interroger les informations avec [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Créer un tableau de bord interactif pour explorer et visualiser les données avec Power BI

Pour consulter la procédure complète, visitez le [blog de Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Comme vous pouvez le constater, nous pouvons exploiter les services cloud de nombreuses façons pour réaliser des travaux de science des données. 

## Note de bas de page

Sources :

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz après le cours

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Devoir

[Étude de marché](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->