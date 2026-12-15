# Introduction à l’éthique des données

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Éthique de la science des données - _Sketchnote par [@nitya](https://twitter.com/nitya)_ |

---

Nous sommes tous des citoyens des données dans un monde où tout est numérisé.

Les marchés de données permettent aux organisations d’échanger des jeux de données. En tant que **développeurs d’applications**, nous pouvons intégrer des informations fondées sur les données et l’automatisation par algorithmes dans les expériences utilisateur, mais leur disponibilité ne garantit ni l’autorisation, ni la qualité, ni la pertinence. Nous devons également tenir compte des préjudices potentiels lorsque des algorithmes sont utilisés à grande échelle.

Pour les **scientifiques des données**, les vastes collections de données personnelles et comportementales permettent d’établir des profils détaillés. Ces profils peuvent influencer des décisions sans que les personnes comprennent comment. Cela soulève des questions de confidentialité, d’autonomie, de consentement éclairé et de nécessité même de collecter ces données. Les principes présentés ici ne dépendent pas d’une prévision particulière du volume mondial de données.

L’éthique des données constitue _des garde-fous indispensables_ pour la science et l’ingénierie des données, qui nous aident à réduire les préjudices potentiels et les conséquences imprévues. L’illustration Gartner de 2020 ci-dessous est un exemple historique de l’intérêt du secteur pour ces questions, et non une prévision actuelle.

![Cycle du hype de Gartner pour l’IA - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Dans cette leçon, nous explorerons le domaine fascinant de l’éthique des données, des concepts fondamentaux et des défis aux études de cas et aux concepts appliqués de l’IA comme la gouvernance, qui contribuent à instaurer une culture de l’éthique dans les équipes et les organisations qui travaillent avec les données et l’IA.




## Objectifs d’apprentissage et prérequis

En vous appuyant sur le processus de science des données de la leçon 01, identifiez les personnes concernées, distinguez les préoccupations éthiques des conclusions juridiques et proposez des mesures de protection concrètes. Aucune programmation ni aucun compte ne sont requis. Les exemples historiques illustrent des principes ; ils ne constituent pas des conseils juridiques actuels.

## [Quiz préalable au cours](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Définitions de base

Commençons par comprendre la terminologie de base.

Le mot « éthique » vient du [mot grec « ethikos »](https://en.wikipedia.org/wiki/Ethics) (et de sa racine « ethos ») qui signifie _caractère ou nature morale_. 

**L’éthique** concerne les valeurs communes et les principes moraux qui régissent notre comportement en société. L’éthique ne repose pas sur les lois, mais sur
des normes largement acceptées qui définissent ce qui est « bien ou mal ». Toutefois, les considérations éthiques peuvent influencer les initiatives de gouvernance d’entreprise et les réglementations gouvernementales, qui encouragent davantage la conformité.

**L’éthique des données** est une [nouvelle branche de l’éthique](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) qui « étudie et évalue les problèmes moraux liés aux _données, aux algorithmes et aux pratiques correspondantes_". Ici, le terme **"données"** porte sur les actions liées à la génération, à l’enregistrement, à la conservation, au traitement, à la diffusion, au partage et à l’utilisation, **"algorithmes"** porte sur l’IA, les agents, l’apprentissage automatique et les robots, et **"pratiques"** porte sur des sujets tels que l’innovation responsable, la programmation, le piratage et les codes de déontologie.

**L’éthique appliquée** est l’ [application pratique des considérations morales](https://en.wikipedia.org/wiki/Applied_ethics). Il s’agit du processus d’examen des questions éthiques dans _les actions, produits et processus du monde réel_, puis de la prise de mesures correctives afin de les maintenir conformes à nos valeurs éthiques.

**La culture de l’éthique** consiste à [_rendre opérationnelle_ l’éthique appliquée](https://hbr.org/2019/05/how-to-design-an-ethical-organization) afin de veiller à ce que nos principes et pratiques éthiques soient adoptés de manière cohérente et évolutive dans toute l’organisation. Les cultures éthiques efficaces définissent des principes éthiques à l’échelle de l’organisation, offrent des incitations concrètes à la conformité et renforcent les normes éthiques en encourageant et en valorisant les comportements souhaités à tous les niveaux de l’organisation.


## Concepts éthiques

Dans cette section, nous aborderons des concepts tels que les **valeurs communes** (les principes) et **les défis éthiques** (problèmes) liés à l’éthique des données, et nous examinerons des **études de cas** qui vous aideront à comprendre ces concepts dans des contextes réels.

### 1. Principes éthiques

Toute stratégie d’éthique des données commence par la définition de _principes éthiques_ — les « valeurs communes » qui décrivent les comportements acceptables et guident les actions conformes dans nos projets de données et d’IA. Vous pouvez les définir à l’échelle individuelle ou de l’équipe. Toutefois, la plupart des grandes organisations les exposent dans une _déclaration de mission ou un cadre d’IA éthique_ défini au niveau de l’entreprise et appliqué de manière cohérente par toutes les équipes.

**Exemple:** La déclaration de mission de Microsoft en matière d’IA [responsable](https://www.microsoft.com/en-us/ai/responsible-ai) indique : _"Nous nous engageons à faire progresser une IA fondée sur des principes éthiques qui placent les personnes au premier plan"_ — elle présente six principes éthiques dans le cadre ci-dessous :

![IA responsable chez Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Explorons brièvement ces principes. _La transparence_ et _la responsabilité_ sont des valeurs fondamentales sur lesquelles reposent les autres principes ; commençons donc par là :

* [**La responsabilité**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) rend les professionnels _responsables_ de leurs activités liées aux données et à l’IA, ainsi que du respect de ces principes éthiques.
* [**La transparence**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garantit que les actions liées aux données et à l’IA sont _compréhensibles_ (interprétables) par les utilisateurs, en expliquant le quoi et le pourquoi des décisions.
* [**L’équité**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) vise à garantir que l’IA traite _tout le monde_ équitablement, en tenant compte de tout biais sociotechnique systémique ou implicite présent dans les données et les systèmes.
* [**Fiabilité et sécurité**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garantissent que l’IA se comporte _de manière cohérente_ avec les valeurs définies, en réduisant au minimum les préjudices potentiels et les conséquences imprévues.
* [**Confidentialité et sécurité**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) consistent à comprendre la provenance des données et à fournir aux utilisateurs _des protections de la confidentialité des données et les protections associées_ .
* [**Inclusion**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) consiste à concevoir intentionnellement des solutions d’IA et à les adapter pour répondre à un _large éventail de besoins humains_ et de capacités.

> 🚨 Réfléchissez à la déclaration de mission que vous pourriez rédiger sur l’éthique des données. Explorez les cadres d’IA éthique d’autres organisations — en voici quelques exemples : [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), et [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Quelles valeurs communes partagent-elles ? Quel est le lien entre ces principes et le produit d’IA ou le secteur dans lequel elles évoluent ?

### 2. Défis éthiques

Une fois les principes éthiques définis, l’étape suivante consiste à évaluer nos actions en matière de données et d’IA pour vérifier qu’elles sont conformes à ces valeurs communes. Réfléchissez à vos actions dans deux catégories : _la collecte de données_ et _la conception d’algorithmes_. 

La collecte de données implique généralement **des données personnelles** ou des informations permettant d’identifier personnellement une personne ((PII)) concernant des personnes vivantes identifiables. Cela comprend [divers éléments de données non personnelles](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) qui _pris ensemble_ permettent d’identifier une personne. Les défis éthiques peuvent concerner _la confidentialité des données_, _la propriété des données_, et des sujets connexes comme _le consentement éclairé_ et _les droits de propriété intellectuelle_ des utilisateurs.

La conception d’algorithmes implique la collecte et la sélection de **jeux de données**, qui servent ensuite à entraîner et à déployer des **modèles de données** permettant de prédire des résultats ou d’automatiser des décisions dans des contextes réels. Des défis éthiques peuvent découler de _biais dans les jeux de données_, _problèmes de qualité des données_ , d’ _injustice_ , de _représentation trompeuse_ dans les algorithmes, notamment certains problèmes de nature systémique.

Dans les deux cas, les défis éthiques mettent en évidence les domaines où nos actions risquent d’entrer en conflit avec nos valeurs communes. Pour détecter, atténuer, réduire au minimum ou éliminer ces problèmes, nous devons nous poser des questions morales auxquelles répondre par « oui » ou/« non » au sujet de nos actions, puis prendre les mesures correctives nécessaires. Examinons quelques défis éthiques et les questions morales qu’ils soulèvent :


#### 2.1 Propriété des données

La collecte de données implique souvent des données personnelles permettant d’identifier les personnes concernées. [La propriété des données](https://permission.io/blog/data-ownership) concerne le _contrôle_ et les [_droits des utilisateurs_](https://permission.io/blog/data-ownership) relatifs à la création, au traitement et à la diffusion des données. 

Voici les questions morales à se poser : 

 * À qui appartiennent les données ? (à l’utilisateur ou à l’organisation)
 * De quels droits disposent les personnes concernées ? (ex. : accès, effacement, portabilité)
 * De quels droits les organisations disposent-elles ? (ex. : rectifier les avis malveillants d’utilisateurs)

#### 2.2 Consentement éclairé

[Le consentement éclairé](https://legaldictionary.net/informed-consent/) désigne le fait qu’un utilisateur accepte une action (comme la collecte de données) en ayant une _parfaite compréhension_ des faits pertinents, notamment de l’objectif, des risques potentiels et des autres possibilités. 

Voici les questions à examiner :

 * L’utilisateur, c’est-à-dire la (personne concernée,) a-t-il autorisé la collecte et l’utilisation de ses données ?
 * L’utilisateur a-t-il compris à quelles fins les données ont été collectées ?
 * L’utilisateur a-t-il compris les risques potentiels liés à sa participation ?

#### 2.3 Propriété intellectuelle

[La propriété intellectuelle](https://en.wikipedia.org/wiki/Intellectual_property) désigne les créations immatérielles résultant de l’initiative humaine et susceptibles d’ _avoir une valeur économique_ pour des particuliers ou des entreprises. 

Voici les questions à examiner :

 * Les données collectées avaient-elles une valeur économique pour un utilisateur ou une entreprise ?
 * L’ **utilisateur** détient-il des droits de propriété intellectuelle sur ces éléments ?
 * L’ **organisation** détient-elle des droits de propriété intellectuelle sur ces éléments ?
 * Si ces droits existent, comment les protégeons-nous ?

#### 2.4 Confidentialité des données

[La confidentialité des données](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) ou la confidentialité des informations désigne la préservation de la vie privée des utilisateurs et la protection de leur identité en ce qui concerne les informations permettant de les identifier personnellement. 

Voici les questions à examiner :

 * Les données (personnelles) des utilisateurs sont-elles protégées contre les piratages et les fuites ?
 * Les données des utilisateurs sont-elles accessibles uniquement aux personnes et dans les contextes autorisés ?
 * L’anonymat des utilisateurs est-il préservé lorsque les données sont partagées ou diffusées ?
 * Quelqu’un pourrait-il être réidentifié en associant ce jeu de données à d’autres informations ?


#### 2.5 Droit à l’oubli

Le [droit à l’oubli](https://en.wikipedia.org/wiki/Right_to_be_forgotten) ou le [droit à l’effacement](https://www.gdpreu.org/right-to-be-forgotten/) offre aux utilisateurs une protection supplémentaire de leurs données personnelles. Plus précisément, il leur donne le droit de demander la suppression ou le retrait de leurs données personnelles des recherches sur Internet et d’autres emplacements, _dans certaines circonstances_ — leur permettant ainsi de repartir à zéro en ligne, sans que leurs actions passées leur soient reprochées.

Voici les questions à examiner :

 * Le système permet-il aux personnes concernées de demander l’effacement de leurs données ?
 * Le retrait du consentement de l’utilisateur doit-il déclencher l’effacement automatique des données ?
 * Les données ont-elles été collectées sans consentement ou par des moyens illégaux ?
 * Respectons-nous les réglementations gouvernementales en matière de confidentialité des données ?


#### 2.6 Biais des jeux de données

Le biais d’un jeu de données, ou biais de [collecte](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) concerne la sélection d’un _sous-ensemble non représentatif_ de données pour le développement d’algorithmes, ce qui peut entraîner des résultats injustes pour différents groupes. Les types de biais comprennent les biais de sélection ou d’échantillonnage, les biais de volontariat et les biais liés aux instruments. 

Voici les questions à examiner :

 * Avons-nous recruté un ensemble représentatif de personnes concernées ?
 * Avons-nous testé les biais de notre jeu de données collecté ou sélectionné ?
 * Pouvons-nous atténuer ou supprimer les biais détectés ?

#### 2.7 Qualité des données

[La qualité des données](https://lakefs.io/data-quality-testing/) porte sur la validité du jeu de données sélectionné pour développer nos algorithmes et vérifie si ses caractéristiques et ses enregistrements répondent aux exigences d’exactitude et de cohérence nécessaires à notre objectif d’IA.

Voici les questions à examiner :

 * Avons-nous collecté des _caractéristiques_ valides pour notre cas d’utilisation ?
 * Les données ont-elles été collectées _de manière cohérente_ auprès de différentes sources ?
 * Le jeu de données est-il _complet_ pour différentes conditions ou situations ?
 * Les informations ont-elles été recueillies _avec exactitude_ et reflètent-elles la réalité ?

#### 2.8 Équité des algorithmes

[L’équité des algorithmes](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) consiste à vérifier si la conception de l’algorithme exerce une discrimination systématique à l’encontre de certains sous-groupes de personnes concernées, entraînant des [préjudices potentiels](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) en matière d’ _attribution_ (lorsque des ressources sont refusées ou retirées à ce groupe) et de _qualité du service_ (lorsque l’IA est moins précise pour certains sous-groupes que pour d’autres.). 

Voici les questions à examiner :

 * Avons-nous évalué la précision du modèle pour différents sous-groupes et différentes conditions ?
 * Avons-nous examiné le système pour repérer d’éventuels préjudices (p. ex. les stéréotypes)?
 * Pouvons-nous réviser les données ou réentraîner les modèles pour atténuer les préjudices identifiés ?

Consultez des ressources comme les [listes de contrôle de l’équité de l’IA](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) pour en savoir plus.

#### 2.9 Représentation trompeuse

[La représentation trompeuse des données](https://www.sciencedirect.com/topics/computer-science/misrepresentation) consiste à se demander si nous communiquons de manière trompeuse des informations tirées de données présentées honnêtement afin de soutenir un discours voulu. 

Voici les questions à examiner :

 * Présentons-nous des données incomplètes ou inexactes ?
 * Visualisons-nous les données d’une manière qui mène à des conclusions trompeuses ?
 * Utilisons-nous des techniques statistiques sélectives pour manipuler les résultats ?
 * Existe-t-il d’autres explications susceptibles de mener à une conclusion différente ?

#### 2.10 Libre choix

L’ [illusion du libre choix](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) se produit lorsque les « architectures de choix » d’un système utilisent des algorithmes décisionnels pour inciter les personnes à privilégier un résultat donné, tout en donnant l’impression de leur laisser des options et le contrôle. Ces [interfaces truquées](https://www.darkpatterns.org/) peuvent causer des préjudices sociaux et économiques aux utilisateurs. Comme les décisions des utilisateurs ont une incidence sur leurs profils comportementaux, ces actions peuvent orienter leurs choix futurs et amplifier ou prolonger l’impact de ces préjudices.

Voici les questions à examiner :

 * L’utilisateur a-t-il compris les conséquences de ce choix ?
 * L’utilisateur connaissait-il les choix (alternatifs) et les avantages et inconvénients de chacun ?
 * L’utilisateur peut-il ultérieurement annuler un choix automatisé ou influencé ?

### 3. Études de cas

Pour replacer ces défis éthiques dans des contextes concrets, il est utile d’examiner des études de cas qui mettent en évidence les préjudices et les conséquences potentiels pour les individus et la société lorsque de telles violations de l’éthique sont ignorées. 

En voici quelques exemples :

| Défi éthique | Étude de cas  | 
|--- |--- |
| **Consentement éclairé** | 1972 - [Étude sur la syphilis de Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Les hommes afro-américains qui ont participé à l’étude s’étaient vu promettre des soins médicaux gratuits _mais ont été trompés_ par les chercheurs, qui ne les ont pas informés de leur diagnostic ni de la disponibilité d’un traitement. De nombreux sujets sont morts et leurs partenaires ou leurs enfants ont été touchés ; l’étude a duré 40 ans. | 
| **Confidentialité des données** |  2007 - Le [prix Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) a fourni aux chercheurs _10 millions de notes de films anonymisées provenant de 50 000 clients_ afin de contribuer à améliorer les algorithmes de recommandation. Toutefois, les chercheurs ont pu recouper les données anonymisées avec des données permettant d’identifier personnellement les utilisateurs dans des _ensembles de données externes_ (p. ex., des commentaires sur IMDb) - « désanonymisant » ainsi certains abonnés Netflix.|
| **Biais de collecte**  | 2013 - La ville de Boston [a développé Street Bump](https://www.boston.gov/transportation/street-bump), une application qui permettait aux citoyens de signaler les nids-de-poule, fournissant à la ville de meilleures données routières pour repérer et corriger les problèmes. Toutefois, [les personnes à faibles revenus avaient moins facilement accès à des voitures et à des téléphones](https://hbr.org/2013/04/the-hidden-biases-in-big-data), ce qui rendait invisibles les problèmes routiers de ces personnes dans l’application. Les développeurs ont travaillé avec des universitaires sur les questions d’ _accès équitable et de fracture numérique_ afin de promouvoir l’équité. |
| **Équité algorithmique** | 2018 - L’étude [Gender Shades](http://gendershades.org/overview.html) a mesuré les différences de taux d’erreur entre les groupes évalués selon la teinte de peau et le genre binaire dans des systèmes de classification commerciaux. Des plaintes distinctes concernant l’Apple Card en 2019 ont soulevé des préoccupations d’équité ; l’ [enquête menée en 2021 par le régulateur de New York](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) n’a **pas** trouvé de preuve de discrimination illégale, mais a relevé des lacunes en matière de transparence et de service à la clientèle. Il faut distinguer une allégation, une disparité mesurée et une conclusion juridique. |
| **Présentation trompeuse des données** | 2020 - Le [ministère de la Santé publique de Géorgie a publié des graphiques sur la COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) qui semblaient induire les citoyens en erreur quant aux tendances des cas confirmés, en présentant l’axe des x dans un ordre non chronologique. Cet exemple illustre la présentation trompeuse au moyen d’astuces de visualisation. |
| **Illusion du libre choix** | 2020 - L’application d’apprentissage [ABCmouse a payé $10 millions de dollars pour régler une plainte de la FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) dans laquelle des parents étaient piégés et contraints de payer des abonnements qu’ils ne pouvaient pas résilier. Cet exemple illustre les interfaces manipulatrices dans les architectures de choix, qui incitent les utilisateurs à faire des choix potentiellement préjudiciables. |
| **Confidentialité des données et droits des utilisateurs** | 2021 - Des articles rapportant que des [données Facebook de plus de 530 millions d’utilisateurs avaient été exposées](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) ont soulevé des questions de notification et de transparence. Cela n’était pas à l’origine du règlement distinct de la [2019 $FTC de 5 milliards de dollars concernant la protection de la vie privée](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Il faut distinguer les faits documentés, les conclusions juridiques et votre évaluation éthique. |

Vous souhaitez découvrir d’autres études de cas ? Consultez ces ressources :

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - des dilemmes éthiques dans divers secteurs. 
* [Cours sur l’éthique des sciences des données](https://www.coursera.org/learn/data-science-ethics#syllabus) - étude d’études de cas marquantes.
* [Là où les choses ont mal tourné](https://deon.drivendata.org/examples/) - liste de vérification deon avec des exemples

> 🚨 Pensez aux études de cas que vous avez vues : avez-vous vécu ou subi un défi éthique similaire dans votre vie ? Pouvez-vous citer au moins une autre étude de cas illustrant l’un des défis éthiques abordés dans cette section ?

## Éthique appliquée

Nous avons parlé de concepts et de défis éthiques, ainsi que d’études de cas dans des contextes concrets. Mais par où commencer pour _appliquer_ les principes et les pratiques éthiques dans nos projets ? Et comment _mettre en pratique_ ces pratiques pour améliorer la gouvernance ? Explorons quelques solutions concrètes : 

### 1. Codes professionnels

Les codes professionnels constituent une option permettant aux organisations d’« inciter » leurs membres à soutenir leurs principes éthiques et leur énoncé de mission. Les codes sont des _lignes directrices morales_ en matière de conduite professionnelle, qui aident les employés ou les membres à prendre des décisions conformes aux principes de leur organisation. Leur efficacité dépend du respect volontaire de leurs membres ; toutefois, de nombreuses organisations offrent des récompenses et imposent des sanctions supplémentaires pour encourager ce respect.

En voici quelques exemples :

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Code d’éthique
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Code de conduite (créé en 2013)
 * [Code d’éthique et de conduite professionnelle de l’ACM](https://www.acm.org/code-of-ethics) (depuis 1993)

> 🚨 Faites-vous partie d’une organisation professionnelle d’ingénierie ou de science des données ? Consultez son site pour voir si elle définit un code d’éthique professionnelle. Que cela révèle-t-il au sujet de ses principes éthiques ? Comment « incite-t-elle » ses membres à respecter le code ?

### 2. Listes de vérification éthique

Alors que les codes professionnels définissent les comportements _éthiques_ attendus des praticiens, ils [présentent des limites bien connues](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) en matière d’application, en particulier dans les projets à grande échelle. C’est pourquoi de nombreux spécialistes des sciences des données [recommandent des listes de vérification](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), qui peuvent **relier les principes aux pratiques** de manière plus déterministe et concrète. 

Les listes de vérification transforment les questions en tâches « oui/ou non » pouvant être mises en pratique et suivies dans le cadre des processus standard de mise en production des produits. 

En voici quelques exemples :

 * [Deon](https://deon.drivendata.org/) - une liste de vérification généraliste en éthique des données, créée à partir de [recommandations du secteur](https://deon.drivendata.org/#checklist-citations) et accompagnée d’un outil en ligne de commande pour faciliter son intégration.
 * [Liste de vérification pour l’audit de la confidentialité](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - fournit des conseils généraux sur les pratiques de traitement de l’information, du point de vue de l’exposition juridique et sociale.
 * [Liste de vérification de l’équité de l’IA](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - créée par des praticiens de l’IA pour favoriser l’adoption et l’intégration de vérifications de l’équité dans les cycles de développement de l’IA.
 * [22 questions sur l’éthique des données et de l’IA](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - un cadre plus ouvert, conçu pour une première exploration des enjeux éthiques liés à la conception, à la mise en œuvre et au contexte organisationnel.

### 3. Réglementation éthique

L’éthique consiste à définir des valeurs communes et à agir correctement _volontairement_. **La conformité** consiste à _respecter la loi_ lorsqu’elle est définie et là où elle l’est. **La gouvernance** englobe de façon générale toutes les façons dont les organisations fonctionnent pour faire respecter les principes éthiques et se conformer aux lois en vigueur.

Aujourd’hui, la gouvernance prend deux formes au sein des organisations. Premièrement, elle consiste à définir des principes d’ **IA éthique** et à établir des pratiques pour en mettre l’adoption en œuvre dans tous les projets liés à l’IA de l’organisation. Deuxièmement, elle consiste à respecter l’ensemble des **réglementations sur la protection des données** des territoires où elle exerce ses activités.

Exemples de réglementations sur la protection des données et la vie privée :

 * `1974`, [Privacy Act des États-Unis](https://www.justice.gov/opcl/privacy-act-1974) - régit la _collecte, l’utilisation et la divulgation._ des renseignements personnels par le gouvernement fédéral.
 * `1996`, [Loi américaine sur la portabilité et la responsabilité en matière d’assurance maladie (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - protège les données de santé personnelles.
 * `1998`, [Loi américaine sur la protection de la vie privée des enfants en ligne (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - protège la confidentialité des données des enfants de moins de 13 ans.
 * `2018`, [Règlement général sur la protection des données (RGPD)](https://gdpr-info.eu/) - établit les droits des utilisateurs et protège les données ainsi que la vie privée.
 * `2018`, [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa) accorde aux consommateurs davantage de _droits_ sur leurs (données) personnelles.
 * `2021`, la Chine a adopté sa [Personal Information Protection Law](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) qui est entrée en vigueur le 1er novembre 2021. Il s’agit d’un jalon historique, et non d’un résumé de toutes les obligations actuellement en vigueur. Consultez la loi et les directives de l’organisme de réglementation applicables à votre territoire et à la date concernée.

> 🚨 L’Union européenne a défini le RGPD, ou (Règlement général sur la protection des données) qui demeure aujourd’hui l’une des réglementations les plus influentes en matière de protection des données. Saviez-vous qu’il définit également [8 droits des utilisateurs](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) pour protéger la vie privée numérique et les données personnelles des citoyens ? Découvrez quels sont ces droits et pourquoi ils sont importants.


### 4. Culture éthique

Notez qu’il subsiste un écart intangible entre la _conformité_ (— faire le nécessaire pour respecter « la lettre de la loi » —) et la prise en compte des [problèmes systémiques](https://www.coursera.org/learn/data-science-ethics/home/week/4) (tels que l’ossification, l’asymétrie de l’information et l’iniquité distributive) qui peuvent accélérer l’armement de l’IA. 

Cette dernière exige des [approches collaboratives pour définir des cultures éthiques](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) qui créent des liens affectifs et des valeurs communes cohérentes _au sein des organisations_ et du secteur. Cela nécessite des [cultures formalisées de l’éthique des données](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) dans les organisations, afin que _chacun_ puisse [tirer le cordon Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (pour soulever rapidement des préoccupations éthiques au cours du processus) et faire des _évaluations éthiques_ (p. ex., lors du recrutement) un critère fondamental de la constitution des équipes de projets d’IA.

---

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Révision et étude autonome 

Les cours et les livres aident à comprendre les concepts et les défis éthiques fondamentaux, tandis que les études de cas et les outils aident à mettre en pratique l’éthique appliquée dans des contextes concrets. Voici quelques ressources pour commencer.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - leçon sur l’équité, proposée par Microsoft.
* [Principles of Responsible AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - parcours d’apprentissage gratuit de Microsoft Learn.
* [Ethics and Data Science](https://resources.oreilly.com/examples/0636920203964) - livre électronique d’O’Reilly (M. Loukides, H. Mason et al.)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) - cours en ligne de l’Université du Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - études de cas de l’Université du Texas.

## Devoir

[Rédiger une étude de cas sur l’éthique des données](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->