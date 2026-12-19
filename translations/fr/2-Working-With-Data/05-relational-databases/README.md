# Travailler avec les données : bases de données relationnelletabases

|![ Sketchnote bs [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Travailler avec les données : bases de données relationnelles - _Croquis de [@nitya](https://twitter.com/nitya)_ |

Il est probable que vous ayez déjà utilisé un tableur pour stocker des informations. Vous aviez un ensemble de lignes et de colonnes, où les lignes contenaient les informations (ou les données), et les colonnes décrivaient les informations (parfois appelées métadonnées). Une base de données relationnelle repose sur ce principe fondamental de colonnes et de lignes dans des tables, ce qui vous permet de répartir les informations entre plusieurs tables. Vous pouvez ainsi travailler avec des données plus complexes, éviter les doublons et explorer les données avec plus de souplesse. Découvrons les concepts d’une base de données relationnelle.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Tout commence par des tables

Au cœur d’une base de données relationnelle se trouvent les tables. Comme dans un tableur, une table est un ensemble de colonnes et de lignes. La ligne contient les données ou les informations sur lesquelles nous voulons travailler, comme le nom d’une ville ou la quantité de précipitations. Les colonnes décrivent les données qu’elles contiennent.

Commençons notre exploration en créant une table pour stocker des informations sur des villes. Nous pourrions commencer par leur nom et leur pays. On peut stocker ces informations dans une table comme celle-ci :

| Ville     | Pays       |
| -------- | ------------- |
| Tokyo    | Japon         |
| Atlanta  | États-Unis |
| Auckland | Nouvelle-Zélande   |

Remarquez que les noms des colonnes **Ville** et **Pays** décrivent les données stockées, et que chaque ligne contient des informations sur une ville.

## Les limites d’une approche à table unique

Il est probable que la table ci-dessus vous semble assez familière. Ajoutons des données supplémentaires à notre base de données en devenir : les précipitations annuelles (en millimètres). Nous nous intéresserons aux années 2018, 2019 et 2020. Si nous ajoutions ces données pour Tokyo, le résultat pourrait ressembler à ceci :

| Ville  | Pays | Année | Quantité |
| ----- | ------- | ---- | ------ |
| Tokyo | Japon   | 2020 | 1690   |
| Tokyo | Japon   | 2019 | 1874   |
| Tokyo | Japon   | 2018 | 1445   |

Que remarquez-vous dans notre table ? Vous constaterez peut-être que nous répétons le nom et le pays de la ville encore et encore. Cela peut occuper beaucoup d’espace de stockage, et il est en grande partie inutile d’en conserver plusieurs copies. Après tout, Tokyo n’a qu’un seul nom qui nous intéresse.

D’accord, essayons autre chose. Ajoutons une nouvelle colonne pour chaque année :

| Ville     | Pays       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japon         | 1445 | 1874 | 1690 |
| Atlanta  | États-Unis | 1779 | 1111 | 1683 |
| Auckland | Nouvelle-Zélande   | 1386 | 942  | 1176 |

Cette solution évite les doublons de lignes, mais soulève d’autres difficultés. Nous devrions modifier la structure de notre table à chaque nouvelle année. De plus, à mesure que nos données augmentent, le fait d’avoir les années comme colonnes compliquera la récupération et le calcul des valeurs.

C’est pourquoi nous avons besoin de plusieurs tables et de relations. En séparant nos données, nous pouvons éviter les doublons et travailler avec elles de façon plus souple.

## Les concepts de relations

Revenons à nos données et déterminons comment nous voulons les répartir. Nous savons que nous voulons stocker le nom et le pays de nos villes. Il est donc probablement préférable de les regrouper dans une table.

| Ville     | Pays       |
| -------- | ------------- |
| Tokyo    | Japon         |
| Atlanta  | États-Unis |
| Auckland | Nouvelle-Zélande   |

Mais avant de créer la table suivante, nous devons trouver comment référencer chaque ville. Il nous faut une forme d’identifiant, un ID ou, (en termes techniques de base de données,) une clé primaire. Une clé primaire est une valeur utilisée pour identifier une ligne précise dans une table. Même si elle peut être fondée sur une valeur en tant que telle, (par exemple le nom de la ville,)elle devrait presque toujours être un nombre ou un autre identifiant. Nous ne voulons jamais que l’ID change, car cela romprait la relation. Dans la plupart des cas, la clé primaire ou l’ID est un nombre généré automatiquement.

> ✅ Clé primaire est souvent abrégée en PK

### villes

| city_id | Ville     | Pays       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japon         |
| 2       | Atlanta  | États-Unis |
| 3       | Auckland | Nouvelle-Zélande   |

> ✅ Dans ces tables, chaque `city_id` est une clé primaire : elle doit être unique et non nulle. L’index d’un DataFrame pandas, présenté plus loin, n’est pas automatiquement une clé primaire ; pandas autorise les libellés d’index en double, sauf si vous les vérifiez ou les restreignez.

Une fois notre table des villes créée, stockons les précipitations. Plutôt que de répéter la description complète de chaque ville, nous pouvons référencer son ID. Ici, nous attribuons à chaque enregistrement de précipitations une `rainfall_id` clé primaire. Une clé primaire peut également être composée de plusieurs colonnes : pour une mesure annuelle par ville, `(city_id, year)` pourrait constituer une combinaison unique.

### précipitations

| rainfall_id | city_id | Année | Quantité |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Remarquez la colonne **city_id** dans la table **précipitations** . Cette colonne contient des valeurs qui référencent les ID de la table **villes** . Dans le vocabulaire technique des données relationnelles, on appelle cela une **clé étrangère**; : il s’agit d’une clé primaire provenant d’une autre table. Vous pouvez simplement la considérer comme une référence ou un pointeur. **city_id** 1 fait référence à Tokyo.

> [!NOTE] 
> Clé étrangère est souvent abrégée en FK

## Récupération des données

Maintenant que nos données sont réparties entre deux tables, vous vous demandez peut-être comment les récupérer. Si nous utilisons une base de données relationnelle comme MySQL, SQL Server ou Oracle, nous pouvons recourir à un langage appelé Structured Query Language, ou SQL. SQL (parfois prononcé « sequel ») est un langage standard utilisé pour récupérer et modifier des données dans une base de données relationnelle.

Pour récupérer des données, utilisez la commande `SELECT`. À la base, vous **sélectionnez** les colonnes que vous voulez afficher **depuis** la table qui les contient. Pour afficher uniquement les noms des villes, vous pourriez utiliser la requête suivante :

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` est l’endroit où vous indiquez les colonnes, et `FROM` est l’endroit où vous indiquez les tables.

> [!NOTE] 
> La syntaxe SQL ne tient pas compte de la casse, ce qui signifie que `select` et `SELECT` veulent dire la même chose. Cependant, selon le type de base de données que vous utilisez, les colonnes et les tables peuvent être sensibles à la casse. Par conséquent, il est recommandé de toujours considérer que la casse est importante en programmation. Lors de l’écriture de requêtes SQL, il est courant d’écrire les mots-clés entièrement en majuscules.

La requête ci-dessus affiche toutes les villes. Imaginons que nous voulions afficher uniquement les villes de Nouvelle-Zélande. Il nous faut une forme de filtre. Le mot-clé SQL correspondant est `WHERE`, ou « où quelque chose est vrai ».

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Objectifs d’apprentissage et prérequis

À l’aide des tables présentées ci-dessus, vous sélectionnerez des colonnes, filtrerez des lignes et joindrez des enregistrements à l’aide de clés. Cette lecture ne nécessite ni compte ni serveur de base de données. Pour le devoir, utilisez le fichier SQLite fourni et un client SQLite local ; les requêtes de référence expliquent les nombres attendus et les lignes sans correspondance.

## Joindre des données

Jusqu’à présent, nous avons récupéré des données à partir d’une seule table. Maintenant, nous voulons réunir les données des tables **villes** et **précipitations**. Pour cela, il faut les *joindre* ensemble. Vous créerez en quelque sorte un raccord entre les deux tables et ferez correspondre les valeurs d’une colonne de chaque table.

Dans notre exemple, nous ferons correspondre la colonne **city_id** dans **précipitations** à la colonne **city_id** dans **villes**. Cela associera la valeur des précipitations à la ville correspondante. Le type de jointure que nous allons effectuer s’appelle une jointure *interne* , ce qui signifie que les lignes ne correspondant à aucune ligne de l’autre table ne seront pas affichées. Dans notre cas, chaque ville a des précipitations, donc toutes les données seront affichées.

Récupérons les précipitations de 2019 pour toutes nos villes.

Nous allons procéder par étapes. La première consiste à joindre les données en indiquant les colonnes qui forment le raccord : **city_id** comme indiqué précédemment.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Nous avons mis en évidence les deux colonnes souhaitées, ainsi que le fait que nous voulons joindre les tables à l’aide de **city_id**. Nous pouvons maintenant ajouter l’instruction `WHERE` pour ne conserver que l’année 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Résumé

Les bases de données relationnelles reposent sur la répartition des informations entre plusieurs tables, qui sont ensuite réunies pour l’affichage et l’analyse. Cela offre une grande souplesse pour effectuer des calculs et manipuler les données de diverses façons. Vous avez découvert les concepts fondamentaux d’une base de données relationnelle et appris à effectuer une jointure entre deux tables.

## 🚀 Défi

Il existe de nombreuses bases de données relationnelles accessibles sur Internet. Vous pouvez explorer les données en appliquant les compétences acquises ci-dessus.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Révision et autoformation

Plusieurs ressources sont disponibles sur [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) pour vous permettre de poursuivre votre exploration de SQL et des concepts des bases de données relationnelles

- [Décrire les concepts des données relationnelles](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Premiers pas avec les requêtes Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL est une version de SQL)
- [Contenu SQL sur Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Devoir

[Afficher des données d’aéroport](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->