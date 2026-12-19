# Définir les Données

|![ Sketchnote par [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Définir les Données - _Sketchnote par [@nitya](https://twitter.com/nitya)_ |

Les données se composent de faits, d’observations et de mesures utilisés pour explorer des questions et prendre des décisions éclairées. Un **point de données** est une observation ou une valeur unique au sein d’un **ensemble de données**, une collection de données apparentées. Les ensembles de données présentent différents formats et structures selon leur source et leur objectif. Par exemple, les revenus mensuels peuvent figurer dans une feuille de calcul, tandis qu’une montre connectée peut enregistrer des mesures de fréquence cardiaque en JavaScript Object Notation (**JSON**), un format texte pour les valeurs nommées et les objets imbriqués. Un ensemble de données peut contenir plusieurs types de données.

Cette leçon se concentre sur l'identification et la classification des données selon leurs caractéristiques et leurs sources.

## Objectifs d’apprentissage et prérequis

Après les leçons introductives, vous classerez les représentations, distinguerez les quantités des codes de catégorie et expliquerez les données primaires et secondaires du point de vue d’un enquêteur. Aucune programmation n’est requise. Entraînez-vous à justifier une classification plutôt qu’à mémoriser les extensions.

## [Quiz avant la conférence](https://ff-quizzes.netlify.app/en/ds/quiz/4)
## Comment les données sont décrites

### Données Brutes
Les données brutes sont des données conservées sous la forme dans laquelle elles ont été collectées, avant les transformations utilisées pour une analyse. Elles peuvent déjà être structurées : l’export CSV d’origine d’un capteur reste une donnée brute. Examinez le format source, les unités et les valeurs manquantes avant de les modifier, et conservez une copie originale. Les termes structuré, semi-structuré et non structuré décrivent l’organisation des données, et non le fait qu’elles aient été analysées.

### Données Quantitatives
Les données quantitatives sont des observations numériques dans un ensemble de données qui peuvent généralement être analysées, mesurées et utilisées mathématiquement. Quelques exemples de données quantitatives sont : la population d'un pays, la taille d'une personne ou les revenus trimestriels d'une entreprise. Avec une analyse supplémentaire, les données quantitatives pourraient être utilisées pour découvrir des tendances saisonnières de l'Indice de Qualité de l'Air (IQA) ou estimer la probabilité d'embouteillages aux heures de pointe un jour de travail typique.

### Données Qualitatives
Les données qualitatives décrivent des catégories ou des qualités, plutôt que des quantités. Les catégories peuvent être consignées objectivement (le modèle d'une voiture) ou subjectivement (l'opinion d'une personne). Un numéro de téléphone est un identifiant, et non une quantité : la moyenne de numéros de téléphone n'a aucun sens utile. Stockez les identifiants sous forme de chaînes pour préserver les zéros initiaux et les préfixes internationaux. Les horodatages sont des données temporelles : les différences entre les horodatages peuvent mesurer des durées. Les commentaires en texte libre sont un contenu qualitatif, mais pas nécessairement un ensemble fixe de catégories.

### Données Structurées
Les données structurées suivent un schéma défini, généralement organisé en lignes et en colonnes. Chaque colonne a une signification définie et un type attendu. Les règles de validation contribuent à garantir des valeurs utiles : un champ de numéro de téléphone peut exiger un préfixe international et un nombre de chiffres approprié, tout en stockant la valeur sous forme de texte afin de préserver `+` et les zéros initiaux. Une règle doit être adaptée à l’objectif et aux personnes représentées, plutôt que de supposer que le format de chaque pays est identique.

Un avantage des données structurées est qu'elles peuvent être organisées de manière à pouvoir être reliées à d'autres données structurées. Cependant, parce que les données sont conçues pour être organisées d'une certaine manière, modifier leur structure globale peut demander beaucoup d'efforts. Par exemple, ajouter une colonne d'emails à la feuille de calcul client qui ne peut pas être vide signifie que vous devrez trouver comment ajouter ces valeurs aux lignes déjà existantes dans l'ensemble de données.

Exemples de données structurées : une feuille de calcul présentant une structure tabulaire cohérente, une table relationnelle ou des transactions bancaires exportées selon un schéma fixe. Un numéro de téléphone est une valeur de champ, et non une structure de jeu de données ; un relevé bancaire numérisé est une image plutôt qu’un tableau tant que son contenu n’en a pas été extrait.

### Données Non Structurées
Les contenus non structurés ne correspondent pas directement à un tableau fixe de champs. Il peut s’agir, par exemple, du texte d’un commentaire client, d’un enregistrement audio ou d’une photographie. Ces fichiers ont tout de même des formats techniques et des règles d’encodage ; « non structuré » ne signifie pas « dépourvu de toute structure ».

Pour analyser ce contenu sous forme de tableau, vous pouvez d’abord extraire des caractéristiques telles que le nombre de mots ou les dimensions des images. Conservez le contenu d’origine et indiquez comment ces caractéristiques ont été obtenues. Un enregistrement de capteur comportant des champs nommés pour la température et la pression est généralement structuré ou semi-structuré, même si certaines valeurs sont manquantes ou invalides.

Exemples de données non structurées : fichiers texte, messages texte, fichiers vidéo

### Semi-structurées
Les données semi-structurées ont des caractéristiques qui en font une combinaison de données structurées et non structurées. Elles ne se conforment généralement pas à un format de lignes et colonnes mais sont organisées d'une manière considérée comme structurée et peuvent suivre un format fixe ou un ensemble de règles. La structure variera selon les sources, comme une hiérarchie bien définie à quelque chose de plus flexible permettant une intégration facile de nouvelles informations. Les métadonnées sont des indicateurs qui aident à décider comment les données sont organisées et stockées et auront différents noms selon le type de données. Quelques noms communs pour les métadonnées sont tags, éléments, entités et attributs. Par exemple, un message email typique aura un sujet, un corps et un ensemble de destinataires et peut être organisé par qui ou quand il a été envoyé.

Exemples de données semi-structurées : HTML et JavaScript Object Notation imbriqué (JSON). Un fichier CSV avec des colonnes cohérentes correspond normalement à des données tabulaires structurées ; un document JSON peut également respecter un schéma strict. Classez la représentation et les champs réels, et pas seulement l’extension du nom de fichier. Un même jeu de données peut contenir simultanément des quantités numériques, des identifiants catégoriels et des commentaires non structurés.

## Sources de Données

Une source de données est l’endroit où les données ont été générées ou obtenues. **Les données primaires** sont recueillies directement pour l’étude actuelle du chercheur ; **les données secondaires** ont été recueillies auparavant ou par quelqu’un d’autre et sont réutilisées. La distinction dépend de la personne qui pose la question et de la raison pour laquelle les données ont été recueillies, et non du fait qu’elles aient été transmises par une API ou par un fichier. Les observations de la forêt tropicale peuvent être des données primaires pour l’équipe de recherche sur le terrain et des données secondaires pour une autre équipe qui les réutilise.

Les bases de données sont une source commune et reposent sur un système de gestion de bases de données pour héberger et maintenir les données où les utilisateurs utilisent des commandes appelées requêtes pour explorer les données. Les fichiers comme sources de données peuvent être des fichiers audio, image, et vidéo ainsi que des feuilles de calcul comme Excel. Les sources Internet sont un lieu commun pour héberger des données, où bases de données ainsi que fichiers peuvent être trouvés. Les interfaces de programmation d'applications, aussi appelées APIs, permettent aux programmeurs de créer des moyens de partager des données avec des utilisateurs externes via Internet, tandis que le processus de récupération web extrait des données d'une page web. Les [leçons sur Travailler avec les Données](../../../../../../../../../2-Working-With-Data) se concentrent sur comment utiliser diverses sources de données.

## Conclusion

Dans cette leçon, nous avons appris :

- Ce que sont les données
- Comment les données sont décrites
- Comment les données sont classifiées et catégorisées
- Où les données peuvent être trouvées

## 🚀 Défi

Utilisez l'outil de recherche de Kaggle pour les [jeux de données](https://www.kaggle.com/datasets) afin de trouver 3 à 5 jeux de données. Vérifiez la licence et les conditions d'accès de chaque jeu de données, puis classez son contenu réel :

- Quels champs sont quantitatifs, qualitatifs ou temporels ? Un jeu de données peut inclure les trois.
- Les données sont-elles structurées, non structurées ou semi-structurées ?

## [Quiz post-conférence](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Revue & Auto-apprentissage

- Cette unité Microsoft Learn, intitulée [Identifier les formats de données](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) offre une analyse détaillée des données structurées, semi-structurées et non structurées.

## Devoir

[Classifying Datasets](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->