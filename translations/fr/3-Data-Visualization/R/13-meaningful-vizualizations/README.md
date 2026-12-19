# Visualisations porteuses de sens

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fr/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualisations porteuses de sens – _Sketchnote par [@nitya](https://twitter.com/nitya)_ |

> « Si vous torturez suffisamment les données, elles finiront par avouer n’importe quoi » — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

L’une des compétences fondamentales d’un scientifique des données consiste à créer une visualisation pertinente qui aide à répondre aux questions que vous vous posez. Avant de visualiser vos données, vous devez vous assurer qu’elles ont été nettoyées et préparées, comme vous l’avez fait dans les leçons précédentes. Vous pouvez ensuite commencer à déterminer la meilleure façon de les présenter.

Dans cette leçon, vous allez revoir les points suivants :

1. Comment choisir le bon type de graphique
2. Comment éviter les graphiques trompeurs
3. Comment utiliser les couleurs
4. Comment mettre en forme vos graphiques pour qu’ils soient lisibles
5. Quand l’animation ou la 3D sont utiles, et quand elles masquent les données
6. Comment créer une visualisation originale

## [Quiz préliminaire](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Choisir le bon type de graphique

Dans les leçons précédentes, vous avez utilisé ggplot2 et R de base pour créer des graphiques. Choisissez le [type de graphique adapté](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) à la question que vous vous posez à l’aide de ce tableau :

| Vous devez :               | Utiliser :                 |
| -------------------------- | ------------------------------- |
| Présenter les tendances des données au fil du temps | Un graphique en courbes                            |
| Comparer des catégories         | Un graphique à barres avec une base à zéro        |
| Comparer des totaux et leurs composantes   | Un graphique à barres ou à barres empilées                |
| Montrer des relations         | Un nuage de points ; utiliser des facettes pour comparer des groupes |
| Montrer des distributions         | Un histogramme, un diagramme en boîte ou un diagramme en violon          |
| Montrer des proportions           | Un graphique à barres ; un graphique circulaire, en anneau ou en gaufre pour quelques composantes d’un tout |

> ✅ Convertissez les textes numériques en nombres avant de tracer le graphique, et vérifiez les unités ainsi que les valeurs manquantes. Utilisez des lignes uniquement lorsque relier les observations a du sens, par exemple pour une séquence temporelle ; les noms de catégories ne constituent pas automatiquement une échelle continue.

## Éviter les manipulations

Même si un scientifique des données prend soin de choisir le bon graphique pour les bonnes données, il existe de nombreuses façons de les présenter de manière à défendre un point de vue, souvent au détriment des données elles-mêmes. Les graphiques et infographies trompeurs ne manquent pas d’exemples!

[![Comment les graphiques mentent, d’Alberto Cairo](../../../../../translated_images/fr/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Cliquez sur l’image ci-dessus pour regarder une conférence sur les graphiques trompeurs

Ce graphique inverse l’axe des X pour montrer le contraire de la réalité en fonction de la date :

![graphique trompeur 1](../../../../../translated_images/fr/bad-chart-1.596bc93425a8ac30.webp)

[Ce graphique](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) est encore plus trompeur, car le regard est attiré vers la droite et nous amène à conclure qu’au fil du temps, le nombre de cas de COVID a diminué dans les différents comtés. En fait, en examinant attentivement les dates, on constate qu’elles ont été réorganisées pour produire cette tendance à la baisse trompeuse.

![graphique trompeur 2](../../../../../translated_images/fr/bad-chart-2.62edf4d2f30f4e51.webp)

Cet exemple utilise des couleurs et un axe vertical inversé : les nombres de décès les plus élevés apparaissent plus bas sur la page. Cela peut donner l’impression qu’une hausse est une baisse. La présence d’une loi sur le graphique à une date donnée ne suffit pas, à elle seule, à établir que cette loi a provoqué un changement :

![graphique trompeur 3](../../../../../translated_images/fr/bad-chart-3.e201e2e915a230bc.webp)

Ce graphique étrange montre comment les proportions peuvent être manipulées, pour un résultat hilarant :

![graphique trompeur 4](../../../../../translated_images/fr/bad-chart-4.8872b2b881ffa96c.webp)

Une **corrélation fallacieuse** est une association statistique apparente qui ne démontre pas l’existence d’un lien de causalité pertinent. [Spurious Correlations](https://tylervigen.com/spurious-correlations) en donne des exemples à l’aide de séries temporelles sans rapport entre elles, comme les taux de divorce et la consommation de margarine. Un groupe Reddit rassemble également des [graphiques trompeurs ou déroutants](https://www.reddit.com/r/dataisugly/top/?t=all).

Il est important de comprendre à quel point les graphiques trompeurs peuvent facilement induire le regard en erreur. Même si le scientifique des données a de bonnes intentions, choisir un mauvais type de graphique, comme un diagramme circulaire comportant trop de catégories, peut être trompeur.

## Couleurs

Le graphique « Florida gun violence » ci-dessus vous a montré comment la couleur peut ajouter un niveau de signification aux graphiques, en particulier à ceux qui ne sont pas conçus avec des bibliothèques comme ggplot2 et RColorBrewer, qui proposent diverses bibliothèques et palettes de couleurs éprouvées. Si vous créez un graphique à la main, prenez le temps d’étudier la [théorie des couleurs](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ne vous fiez pas uniquement aux couleurs. Ajoutez des étiquettes directement sur le graphique, des formes de marqueurs ou des styles de lignes distincts, un contraste suffisant, ainsi qu’un résumé textuel ou un tableau de données. Les info-bulles doivent compléter les informations, et non remplacer celles qui sont accessibles sans survol.

La signification des couleurs varie selon les cultures et les contextes ; le rouge ne signifie pas toujours danger, et le vert, réussite. Expliquez la correspondance à l’aide d’étiquettes au lieu de vous attendre à ce que les lecteurs la déduisent.

Choisissez une palette adaptée au type de variable :

| Variable | Palette | Exemple |
| --- | --- | --- |
| Catégories sans ordre | Couleurs distinctes sans ordre implicite | Espèces d’oiseaux |
| Valeurs numériques ordonnées | Séquentielle : progression claire du clair au foncé | Production, de faible à élevée |
| Valeurs autour d’un point médian pertinent | Divergente : deux directions à partir d’un centre neutre | Variation en dessous ou au-dessus de zéro |

## Mettre en forme vos graphiques pour en faciliter la lecture

Les graphiques ne sont pas pertinents s’ils ne sont pas lisibles. Choisissez une taille qui permet de lire les étiquettes. Si une variable catégorielle comporte de nombreuses étiquettes longues, comme des noms d’États, utilisez des barres horizontales ou répartissez le graphique en panneaux plus petits.

Étiquetez vos axes, ajoutez une légende si nécessaire et proposez des info-bulles pour faciliter la compréhension des données.

Si les étiquettes sont longues, essayez de les répartir sur plusieurs lignes avant de les faire pivoter. Le package facultatif [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) permet de représenter des données en trois dimensions, mais la perspective peut masquer des points et fausser les comparaisons. Préférez une vue en deux dimensions ou de petits panneaux, sauf si la troisième dimension répond à votre question. Cette leçon ne nécessite pas l’installation de plot3D.

![graphiques 3D](../../../../../translated_images/fr/3d.db1734c151eee87d.webp)

## Affichage des graphiques animés et en 3D

L’animation peut aider les lecteurs à suivre une transition, mais elle peut aussi détourner leur attention ou rendre les comparaisons plus difficiles à retenir. Lorsque vous concevez un graphique animé, proposez des commandes de pause, respectez les préférences de réduction des animations et fournissez un résumé statique.

Un exemple historique est le projet du Guardian *Bussed Out*, qui associe des cartes et des graphiques interactifs à un article défilant pour étudier les programmes qui déplacent des personnes sans domicile partout aux États-Unis. Considérez-le comme un exemple de narration, et non comme un guide actuel de configuration de bibliothèque.

![transport en bus](../../../../../translated_images/fr/busing.8157cf1bc89a3f65.webp)

> « Bussed Out: How America Moves its Homeless » du [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisations de Nadieh Bremer et Shirley Wu

Cette leçon ne permet pas d’étudier en profondeur ces puissantes bibliothèques de visualisation, mais essayez d’utiliser D3 dans une application Vue.js avec une bibliothèque pour afficher une visualisation du livre « Les Liaisons dangereuses » sous la forme d’un réseau social animé.

> *Les Liaisons dangereuses* (1782), de Choderlos de Laclos, est un **roman épistolaire**: une histoire racontée par lettres. Parmi ses personnages figurent le vicomte de Valmont et la marquise de Merteuil. La représentation des expéditeurs et des destinataires permet d’explorer qui communique avec qui, sans considérer le graphe comme un récit complet de l’œuvre.

Vous allez réaliser une application web à l’aide de [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), de D3 et de la version de compatibilité de Vue. Un **nœud** représente un personnage ; un **lien**, ou une arête représente une lettre. Une simulation de forces déplace les nœuds pour produire une disposition lisible. Faire glisser les nœuds modifie leur position, et non les données de correspondance sous-jacentes. Les distances résultent de choix de disposition ; elles ne mesurent ni l’amitié ni l’importance.

L’ancien composant de graphe est conservé pour cet exercice ; il ne s’agit pas d’une implémentation native de Vue 3. Utilisez les dépendances du projet fournies dans le dépôt plutôt que de leur substituer des versions provenant d’un tutoriel externe. La vue animée ne fournit pas d’alternative accessible complète : si vous l’adaptez pour d’autres personnes, ajoutez un tableau des expéditeurs et destinataires ainsi qu’un résumé textuel.

![liaisons](../../../../../translated_images/fr/liaisons.90ce7360bcf84765.webp)

## Projet : créer un graphique représentant un réseau avec D3.js

> Ce parcours R partage avec le parcours Python le [projet de démarrage](../../13-meaningful-visualizations/starter/README.md) et la [solution](../../13-meaningful-visualizations/solution/README.md) ; il n’existe pas d’applications web locales distinctes.

1. Suivez les instructions du fichier README du projet de démarrage partagé, indiqué par le lien ci-dessus. Avant d’installer les dépendances du projet, assurez-vous de disposer de npm et d’une version prise en charge de Node.js.

2. Ouvrez `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Son `assets` dossier contient les lettres numérotées, avec une annotation « to » et « from ».

3. Complétez `createLinks()` dans `components/Nodes.vue` en vous aidant de la table de correspondance ci-dessous. Les noms doivent correspondre exactement ; les deux jeux de données utilisent systématiquement `Cécile Volanges` (y compris dans la lettre 1, dont l’orthographe d’origine était `Cécile de Volanges`).

Créez une table de correspondance entre les noms des personnages et les ID des nœuds, puis ajoutez une entrée dans le `links` tableau pour chaque lettre. Rejetez les noms non reconnus au lieu de relier silencieusement une lettre aux extrémités de la lettre précédente :

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Vérifiez l’appartenance à l’ensemble avec `Map.has`: l’ID de nœud `0` est valide, mais un nom inconnu doit provoquer une erreur au lieu de réutiliser les extrémités de la lettre précédente. Reconstruire le tableau le remplace au lieu de dupliquer les arêtes. Consultez la [leçon partagée](../../13-meaningful-visualizations/README.md) pour connaître la commande de régression du graphe et le résultat attendu : 176 liens pour 15 nœuds.

Exécutez `npm run serve` depuis le répertoire partagé du projet de démarrage, puis examinez le graphe. Comparez plusieurs liens aux enregistrements des lettres avant d’interpréter le réseau.

## 🚀 Défi

Parcourez Internet à la recherche de visualisations trompeuses. Comment leur auteur induit-il l’utilisateur en erreur, et est-ce intentionnel ? Essayez de corriger ces visualisations pour montrer à quoi elles devraient ressembler.

## [Quiz récapitulatif](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Révision et autoformation

Voici quelques articles à lire sur la visualisation trompeuse des données :

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explorez ces visualisations d’objets et d’artefacts historiques :

https://handbook.pubpub.org/

Lisez cet article sur la façon dont l’animation peut améliorer vos visualisations :

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Devoir

[Créez votre propre visualisation personnalisée](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->