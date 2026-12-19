# Afficher les données des aéroports

Vous disposez d’une [base de données](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) reposant sur [SQLite](https://sqlite.org/index.html) qui contient des informations sur les aéroports. Le schéma est présenté ci-dessous. Vous utiliserez l’ [extension SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) dans [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) pour afficher des informations sur les aéroports de différentes villes.

## Instructions

Pour commencer ce devoir, vous devrez effectuer quelques étapes. Vous devrez installer des outils et télécharger la base de données d’exemple.

### Configurer votre système

Vous pouvez utiliser Visual Studio Code et l’extension SQLite pour interagir avec la base de données.

1. Rendez-vous sur [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) et suivez les instructions pour installer Visual Studio Code
1. Installez l’ [extension SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) en suivant les instructions de la page Marketplace

### Télécharger et ouvrir la base de données

Vous allez ensuite télécharger et ouvrir la base de données.

1. Téléchargez le [fichier de base de données depuis GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) et enregistrez-le dans un répertoire
1. Ouvrez Visual Studio Code
1. Ouvrez la base de données dans l’extension SQLite en sélectionnant **Ctl-Shift-P** (ou **Cmd-Shift-P** sur Mac) puis en saisissant `SQLite: Open database`
1. Sélectionnez **Choisir une base de données à partir d’un fichier** et ouvrez le fichier **airports.db** que vous avez téléchargé précédemment
1. Après avoir ouvert la base de données (vous ne verrez aucune modification à l’écran), créez une nouvelle fenêtre de requête en sélectionnant **Ctl-Shift-P** (ou **Cmd-Shift-P** sur Mac) puis en saisissant `SQLite: New query`

Une fois ouverte, la nouvelle fenêtre de requête permet d’exécuter des instructions SQL sur la base de données. Vous pouvez utiliser la commande **Ctl-Shift-Q** (ou **Cmd-Shift-Q** sur Mac) pour exécuter des requêtes sur la base de données.

> [!NOTE] 
> Pour en savoir plus sur l’extension SQLite, vous pouvez consulter la [documentation](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schéma de la base de données

Le schéma d’une base de données décrit la conception et la structure de ses tables. La base de données **airports** comporte deux tables, `cities`, qui contient la liste des villes du Royaume-Uni et d’Irlande, et `airports`, qui contient la liste de tous les aéroports. Certaines villes pouvant avoir plusieurs aéroports, deux tables ont été créées pour stocker ces informations. Dans cet exercice, vous utiliserez des jointures pour afficher des informations sur différentes villes.

| Villes           |
| ---------------- |
| id (PK, entier) |
| city (texte)      |
| country (texte)   |

| Aéroports                         |
| -------------------------------- |
| id (PK, entier)                 |
| name (texte)                      |
| code (texte)                      |
| city_id (FK vers id dans **Cities**) |

## Devoir

Créez des requêtes qui renvoient les informations suivantes :

1. tous les noms de villes de la table `Cities` table
1. toutes les villes d’Irlande de la table `Cities` table
1. tous les noms d’aéroports, avec leur ville et leur pays
1. tous les aéroports de Londres, au Royaume-Uni

## Barème d’évaluation

| Excellent | Satisfaisant | À améliorer |
| --------- | -------- | ----------------- |
| Quatre requêtes exécutables en lecture seule renvoient les colonnes demandées et les bonnes lignes ; explique les aéroports sans correspondance | Au moins trois requêtes fonctionnent, mais les jointures ou leur interprétation nécessitent des éclaircissements | Moins de trois requêtes correctes, ou une jointure sans clé correspondante |

## Requêtes de référence et vérifications

Le dépôt contient déjà `airports.db`; aucun téléchargement n’est nécessaire après le clonage. Un éditeur compatible avec SQLite ou la bibliothèque standard de Python `sqlite3` permet de l’interroger localement. Ne modifiez pas la base de données pour faire correspondre les nombres de lignes.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Pour la version fournie, attendez-vous à **170**, **16**, **180** et **6** lignes, respectivement. Il y a 181 aéroports, mais l’un d’eux n’a pas de ville correspondante ; une jointure interne l’exclut. Trouvez-le avec une `LEFT JOIN` et `WHERE cities.id IS NULL`. Une jointure peut également augmenter le nombre de lignes lorsque les clés ne sont pas uniques ; vérifiez donc toujours les clés au lieu de supposer que les tables ont la même taille.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->