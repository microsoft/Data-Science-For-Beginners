# Travailler avec les données : non relationnellesl Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Travailler avec les données NoSQL - _Schéma de [@nitya](https://twitter.com/nitya)_ |

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Les données ne se limitent pas aux bases de données relationnelles. Cette leçon porte sur les données non relationnelles et présente les bases des feuilles de calcul et de NoSQL.

## Objectifs d’apprentissage et prérequis

À partir de la leçon 05, comparez les classeurs tabulaires aux documents JSON, calculez le bénéfice à l’aide de références de cellules et filtrez les champs des documents. L’exercice sur les feuilles de calcul nécessite Excel ou LibreOffice Calc. L’exercice facultatif avec Cosmos DB en local comporte des exigences spécifiques à la plateforme, indiquées ci-dessous, et ne nécessite pas d’abonnement Azure.

## Feuilles de calcul

Les feuilles de calcul sont un moyen familier de stocker et d’explorer des données sans avoir à configurer d’abord une base de données. Dans cette leçon, vous découvrirez leurs composants de base, leurs formules et leurs fonctions. Les exemples utilisent Microsoft Excel ; d’autres applications de tableur proposent souvent des fonctionnalités similaires sous des noms différents.

![Classeur Microsoft Excel vide contenant deux feuilles de calcul](../../../../translated_images/fr/parts-of-spreadsheet.120711c82aa18a45.webp)

Une feuille de calcul est un fichier accessible dans le système de fichiers d’un ordinateur ou d’un appareil, ou dans un système de fichiers infonuagique. Le logiciel peut être accessible dans un navigateur, être une application à installer sur un ordinateur ou être téléchargé sous forme d’application. Dans Excel, ces fichiers sont également appelés **classeurs** et cette terminologie sera utilisée pour le reste de cette leçon.

Un classeur contient une ou plusieurs **feuilles de calcul**, identifiées chacune par un onglet. Une feuille de calcul contient des **cellules**, qui contiennent des valeurs ou des formules. Une cellule se trouve à l’intersection d’une ligne et d’une colonne : les colonnes sont désignées par des lettres et les lignes par des chiffres. Par exemple, `B3` est la cellule située dans la colonne B, ligne 3. Les cellules d’en-tête indiquent la signification des valeurs d’une ligne ou d’une colonne.

Pour mettre ces concepts en pratique, nous utiliserons l’exemple d’inventaire fourni, distribué à l’origine par [Microsoft Templates](https://templates.office.com/).

### Gérer un inventaire 

Le fichier de feuille de calcul nommé « InventoryExample » est une feuille de calcul mise en forme qui répertorie les articles d’un inventaire et contient trois feuilles, dont les onglets sont intitulés « Inventory List », « Inventory Pick List » et « Bin Lookup ». La ligne 4 de la feuille « Inventory List » constitue l’en-tête, qui décrit la valeur de chaque cellule de la colonne d’en-tête.

Ouvrez une copie de `InventoryExample.xltm` dans Excel en laissant les **macros désactivées**. L’exercice de lecture des formules ne nécessite pas VBA. Dans LibreOffice Calc, examinez les formules, mais prévoyez quelques différences de mise en forme ; ni le chargement du fichier ni l’affichage d’une valeur mise en cache ne permettent de vérifier le recalcul.

![Formule mise en évidence dans un exemple de liste d’inventaire dans Microsoft Excel](../../../../translated_images/fr/formula-excel.ad1068c220892f5e.webp)

Il arrive qu’une cellule dépende des valeurs d’autres cellules pour calculer sa propre valeur. La feuille de calcul « Inventory List » répertorie le coût de chaque article de l’inventaire, mais que faire si nous voulons connaître la valeur totale de l’inventaire ? [**Les formules**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) effectuent des opérations sur les données des cellules et servent ici à calculer la valeur de l’inventaire. Cette feuille de calcul utilise une formule dans la colonne « Inventory Value » pour calculer la valeur de chaque article en multipliant la quantité indiquée sous l’en-tête QTY par son coût indiqué dans les cellules sous l’en-tête COST. Un double-clic sur une cellule ou sa sélection affiche la formule. Vous remarquerez que les formules commencent par un signe égal, suivi du calcul ou de l’opération. 

![Fonction mise en évidence dans un exemple de liste d’inventaire dans Microsoft Excel](../../../../translated_images/fr/function-excel.be2ae4feddc10ca0.webp)

Pour totaliser la colonne « Inventory Value », utilisez la fonction [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Une fonction est un calcul nommé ; ses **arguments** sont les valeurs ou les plages de cellules qu’elle utilise. Par exemple, `=SUM(D5:D10)` additionne les valeurs des cellules D5 à D10. Dans l’exemple d’inventaire, examinez la formule dans `B3` pour voir quelles cellules de la colonne « Inventory Value » contribuent au total.

## NoSQL

NoSQL est un terme générique qui désigne différentes façons de stocker des données non relationnelles ; il peut être interprété comme « non-SQL », « non relationnel » ou « pas seulement SQL ». Ces types de systèmes de bases de données peuvent être répartis en quatre catégories.

![Représentation graphique d’un magasin de données clé-valeur montrant quatre clés numériques distinctes associées à quatre valeurs différentes](../../../../translated_images/fr/kv-db.e8f2b75686bbdfcb.webp)
> Source : [blog de Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Les bases de données clé-valeur](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) associent des clés uniques, qui sont des identifiants uniques, à des valeurs. Ces paires sont stockées à l’aide d’une [table de hachage](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) et d’une fonction de hachage appropriée.


![Représentation graphique d’un magasin de données sous forme de graphe montrant les relations entre des personnes, leurs centres d’intérêt et des lieux](../../../../translated_images/fr/graph-db.d13629152f79a9da.webp)
> Source : [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Les bases de données en graphe](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) décrivent les relations entre les données et sont représentées sous forme d’une collection de nœuds et d’arêtes. Un nœud représente une entité, c’est-à-dire quelque chose qui existe dans le monde réel, comme un étudiant ou un relevé bancaire. Les arêtes représentent les relations entre deux entités. Chaque nœud et chaque arête possède des propriétés qui fournissent des informations supplémentaires à leur sujet.

![Représentation graphique d’un magasin de données en colonnes montrant une base de données clients avec deux familles de colonnes nommées « Identity » et « Contact Info »](../../../../translated_images/fr/columnar-db.ffcfe73c3e9063a8.webp)

[Les magasins de données en colonnes](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) organisent les données en colonnes et en lignes, comme dans une structure de données relationnelle, mais chaque colonne est divisée en groupes appelés familles de colonnes, où toutes les données d’une colonne sont liées et peuvent être récupérées et modifiées en une seule opération. 


### Magasins de données documentaires avec Azure Cosmos DB 

[Les magasins de données documentaires](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) reprennent le concept d’un magasin de données clé-valeur et se composent d’une série de champs et d’objets. Cette section présente les bases de données documentaires à l’aide de l’émulateur Cosmos DB. 

Azure Cosmos DB for NoSQL stocke des documents JSON et prend en charge un langage de requête de type SQL. `SELECT` et `WHERE` vous sera familier à la suite de la [leçon précédente](../05-relational-databases/README.md), mais il ne s’agit ni du même dialecte SQL ni du même modèle relationnel. Par exemple, les jointures de Cosmos DB s’effectuent au sein d’un élément, et non entre des conteneurs comme les jointures relationnelles entre des tables. Nous utiliserons l’émulateur Cosmos DB local pour nous exercer à importer des documents et à exécuter des requêtes.

Un document est un ensemble de champs et de valeurs d’objet, où les champs décrivent ce que représente la valeur de l’objet. Voici un exemple de document.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Les champs qui nous intéressent dans ce document sont : `firstname`, `id`, et `age`. Les autres champs précédés de traits de soulignement ont été générés par Cosmos DB.

#### Explorer les données avec l’émulateur Cosmos DB

Utilisez l’émulateur **Azure Cosmos DB for NoSQL** en local, et non un compte Azure payant. Le [guide officiel d’installation](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) fournit un programme d’installation pour Windows (Windows 10 64 bits/ou 11, ou Windows Server 2019, avec une installation disposant des droits d’administrateur, au moins 2 Go de RAM et 10 Go d’espace disque). Suivez ce guide pour démarrer l’émulateur et ouvrir son explorateur de données local. Installez-le uniquement sur une machine où vous êtes autorisé à modifier les certificats et les règles de pare-feu.

Les utilisateurs de Linux/et de macOS doivent consulter les [variantes de l’émulateur et leurs limites](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) ainsi que la [documentation de l’émulateur Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), au lieu de supposer que les étapes pour Windows s’appliquent sans modification. Les variantes diffèrent selon la plateforme et les fonctionnalités prises en charge. Suivez les instructions d’importation des certificats ; ne désactivez pas la validation TLS. Ces instructions sources ont été révisées en décembre 2026 ; l’interface de l’émulateur n’a pas été testée lors de cette mise à jour.

L’émulateur ouvre une fenêtre de navigateur, dans laquelle la vue Explorer permet d’explorer les documents.

![Vue Explorer de l’émulateur Cosmos DB](../../../../translated_images/fr/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Créez une base de données locale nommée `SampleDB` et un conteneur nommé `Persons` avec la clé de partition `/id`. Un conteneur contient des documents. Pour que les résultats soient reproductibles, utilisez les six enregistrements de `PersonsData.json`, **plutôt qu’un jeu de données « Start with Sample » dont le contenu dépend de la version. Avec** l’option **New Item**, , collez un objet à la fois et ajoutez une chaîne unique `id` (`"person-1"` à `"person-6"`), puis enregistrez. Ne copiez pas le tableau JSON externe dans un seul élément. Si vous utilisez une interface de chargement en bloc, vérifiez qu’elle importe six documents distincts et génère ou conserve des identifiants uniques sous forme de chaînes.

![Exploration de données d’exemple dans l’émulateur Cosmos DB](../../../../translated_images/fr/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Interroger des données documentaires avec l’émulateur Cosmos DB

Nous pouvons également interroger les données d’exemple en cliquant sur le nouveau bouton SQL Query (deuxième bouton en partant de la gauche).

`SELECT * FROM c` , qui renvoie tous les documents du conteneur. Ajoutons une clause WHERE pour trouver toutes les personnes de moins de 40 ans.

`SELECT * FROM c where c.age < 40`

 ![Exécution d’une requête SELECT sur des données d’exemple dans l’émulateur Cosmos DB pour trouver les documents dont le champ d’âge a une valeur inférieure à 40](../../../../translated_images/fr/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Avec les six personnes fournies, la requête renvoie **quatre** documents : Christophe, Prema, Arthur et Zoe. La capture d’écran plus ancienne affiche un autre jeu d’exemple ; vos résultats doivent correspondre aux enregistrements fournis.

#### JSON et documents

JSON représente des objets, des tableaux et des valeurs primitives. Le fichier `PersonsData.json` contient les six objets utilisés ci-dessus. Vérifiez que les identifiants sont des chaînes uniques et que la clé de partition est présente avant l’importation ; une réponse JSON n’est pas automatiquement un élément de base de données valide.

Une réponse JSON d’API peut nécessiter une préparation avant de devenir un élément de base de données : vérifiez sa structure, son identifiant, sa clé de partition et ses champs réservés. L’exemple historique ci-dessous représente un tweet récupéré depuis le compte Twitter de Microsoft et stocké sous forme de document.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Les champs qui nous intéressent dans ce document sont : `created_at`, `id`, et `text`.

Il s’agit d’une **capture historique de Twitter datant de 2021**, , et non d’une instruction visant à appeler l’API X/actuelle. Aucun compte d’API n’est nécessaire. Lors de l’importation des objets de tweet fournis, conservez leurs `id`, `text` et `created_at`sous forme de chaînes ; omettez les champs générés par Cosmos `_rid`, `_self`, `_etag`, `_attachments` et `_ts` . L’émulateur génère ses propres métadonnées.

## 🚀 Défi


Utilisez les dix enregistrements historiques de `TwitterData.json` dans un conteneur distinct :

1. Créez une copie de travail distincte du fichier JSON. Pour chaque objet, conservez `id`, `text` et `created_at`; supprimez les champs générés par Cosmos indiqués ci-dessus.
1. Sélectionnez **New Container**, choisissez la base de données existante `SampleDB` et nommez le conteneur `Tweets`.
1. Définissez la clé de partition sur `/id`. Vérifiez que vous utilisez l’ **émulateur local**, et non un compte Azure facturable.
1. Ouvrez `Tweets` et utilisez **Upload Item** pour importer votre copie nettoyée. Si votre variante de l’émulateur ne propose pas le chargement en bloc, utilisez **New Item** pour chaque objet.
1. Exécutez `SELECT * FROM c` et vérifiez la présence de **dix éléments distincts**, , chacun avec sa chaîne unique d’origine `id`. N’enregistrez pas le tableau externe comme un seul élément.

Essayez d’exécuter quelques requêtes SELECT pour trouver les documents qui contiennent Microsoft dans le champ text. Indice : essayez d’utiliser le mot-clé [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Requête de référence : `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Respectez la casse indiquée ici : six des dix objets de tweet fournis contiennent `Microsoft`. Si l’émulateur n’est pas disponible, vous pouvez tout de même examiner le JSON et appliquer un filtre Python équivalent (`'Microsoft' in item['text']`) pour comprendre les données, mais cela ne **permet pas de valider** l’exécution de requêtes Cosmos.

### Validation facultative à l’exécution

L’utilitaire du responsable de la maintenance [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) effectue ces importations et requêtes auprès d’un point de terminaison **NoSQL** déjà en cours d’exécution. En mode émulateur, il crée une base de données de validation portant un nom unique, vérifie les clés de partition et les allers-retours des documents, puis supprime uniquement cette base de données. Il vérifie également qu’un élément en double est rejeté avec le code HTTP 409 et qu’une requête mal formée renvoie le code HTTP 400. Il n’installe pas d’émulateur, ne crée pas de compte Azure et ne valide pas l’interface Data Explorer. `/id` Depuis la racine du dépôt, installez les dépendances facultatives dans un environnement isolé :

Avant l’exécution, fournissez

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

de manière privée via votre environnement et définissez `COSMOS_KEY` sur le point de terminaison HTTPS de votre émulateur `COSMOS_ENDPOINT` (la valeur par défaut est (). Suivez les instructions officielles d’importation des certificats ; `https://localhost:8081/`)peut désigner un ensemble de certificats PEM de confiance. Ne désactivez jamais la vérification TLS et ne validez jamais de clés dans le dépôt. Les nombres attendus sont : `COSMOS_CA_BUNDLE` 6 personnes, 4 de moins de 40 ans, 10 tweets et 6 correspondances exactes avec Microsoft, sensibles à la casse **. Les dépendances ou la configuration manquantes signalent un contrôle bloqué, et non réussi.**. Les dépendances ou la configuration manquantes signalent un contrôle bloqué, et non réussi.

Les tests dans le cloud constituent un parcours distinct, explicitement autorisé, réservé aux responsables de maintenance, et utilisent **l’authentification Microsoft Entra sans clé**, et non `COSMOS_KEY`. Un responsable de maintenance autorisé doit d’abord préparer un compte dédié `dsbeg-validate-*` NoSQL, une `dsbeg-validation-*` base de données et des `Persons`/`Tweets` conteneurs avec une clé de partition `/id` via les API de gestion d’Azure. Les autorisations de plan de données Entra ne remplacent pas les autorisations de gestion nécessaires à la création de bases de données et de conteneurs. Utilisez les [consignes relatives au rôle natif de plan de données Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), en limitant le rôle intégré Contributeur de données à cette base de données dédiée.

Après avoir confirmé l’identité CLI connectée et l’abonnement, fournissez le point de terminaison de manière privée et exécutez :

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Dans ce mode, l’assistant importe et interroge uniquement les données ; il ne crée ni ne supprime la base de données préparée. Le propriétaire de la ressource doit supprimer le compte dédié/groupe de ressources dans une `finally` procédure de nettoyage et vérifier indépendamment son absence, même si la validation échoue. Un rapport d’API positif ne certifie pas que le nettoyage a eu lieu. N’accordez jamais d’autorisations à l’échelle de l’abonnement pour cette vérification.

Les tests dans le cloud peuvent engendrer des frais, et leur résultat ne prouve pas que l’émulateur local ou son interface utilisateur fonctionne. Les demandes d’extraction ordinaires ne doivent pas provisionner de ressources cloud ni recevoir d’identifiants Azure. Elles peuvent exécuter le fixture de la bibliothèque standard et les tests d’isolation avec `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz après la leçon](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Révision et autoformation

- Cette feuille de calcul comporte des éléments de mise en forme et des fonctionnalités supplémentaires que cette leçon n’aborde pas. Microsoft propose une [vaste bibliothèque de documentation et de vidéos](https://support.microsoft.com/excel) sur Excel si vous souhaitez en apprendre davantage.

- Cette documentation d’architecture détaille les caractéristiques des différents types de données non relationnelles : [Données non relationnelles et NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB est une base de données non relationnelle dans le cloud qui peut également stocker les différents types NoSQL mentionnés dans cette leçon. Découvrez-en davantage sur ces types dans ce [module Microsoft Learn sur Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Devoir

[Profits des sodas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->