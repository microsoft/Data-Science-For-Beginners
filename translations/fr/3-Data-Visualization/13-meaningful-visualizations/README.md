# Créer des visualisations pertinentes

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fr/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualisations pertinentes - _Sketchnote par [@nitya](https://twitter.com/nitya)_ |

> « Si vous torturez suffisamment les données, elles finiront par avouer n’importe quoi » — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

L’une des compétences fondamentales d’un data scientist est de savoir créer une visualisation pertinente qui aide à répondre aux questions que vous vous posez. Avant de visualiser vos données, vous devez vous assurer qu’elles ont été nettoyées et préparées, comme vous l’avez fait dans les leçons précédentes. Vous pouvez ensuite décider de la meilleure façon de présenter les données.

Dans cette leçon, vous allez revoir :

1. Comment choisir le bon type de graphique
2. Comment éviter les graphiques trompeurs
3. Comment utiliser les couleurs
4. Comment mettre en forme vos graphiques pour les rendre lisibles
5. Quand l’animation ou la 3D est utile, et quand elle masque les données
6. Comment créer une visualisation originale

## [Quiz préliminaire](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Choisir le bon type de graphique

Dans les leçons précédentes, vous avez expérimenté la création de toutes sortes de visualisations de données intéressantes à l’aide de Matplotlib et de Seaborn. En général, vous pouvez choisir le [type de graphique approprié](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) à la question que vous vous posez à l’aide de ce tableau :

| Vous voulez :               | Utilisez :                 |
| -------------------------- | ------------------------------- |
| Montrer les tendances des données au fil du temps | Courbe                            |
| Comparer des catégories         | Barres avec une origine à zéro        |
| Comparer des totaux et leurs parties   | Barres, barres empilées                |
| Montrer des relations         | Nuage de points ; utilisez des facettes pour comparer des groupes |
| Montrer des distributions         | Histogramme, boîte à moustaches, violon          |
| Montrer des proportions           | Barres ; camembert, anneau ou graphique en gaufre pour quelques parties d’un tout |

> ✅ Convertissez les valeurs numériques stockées sous forme de texte en nombres avant de créer un graphique, et vérifiez les unités ainsi que les valeurs manquantes. Utilisez des courbes uniquement lorsque relier les observations a du sens, par exemple pour une série temporelle ; les noms de catégories ne constituent pas automatiquement une échelle continue.

## Éviter les tromperies

Même si un data scientist prend soin de choisir le bon graphique pour les bonnes données, il existe de nombreuses façons de présenter les données de manière à défendre une idée, souvent au détriment de leur intégrité. Les exemples de graphiques et d’infographies trompeurs ne manquent pas.!

[![How Charts Lie, d’Alberto Cairo](../../../../translated_images/fr/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Cliquez sur l’image ci-dessus pour regarder une conférence sur les graphiques trompeurs

Ce graphique inverse l’axe des X pour montrer le contraire de la vérité, selon la date :

![mauvais graphique 1](../../../../translated_images/fr/bad-chart-1.93130f495b748bed.webp)

[Ce graphique](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) est encore plus trompeur, car l’œil est attiré vers la droite et amène à conclure qu’au fil du temps, le nombre de cas de COVID a diminué dans les différents comtés. En fait, en regardant attentivement les dates, on constate qu’elles ont été réorganisées pour produire cette tendance trompeuse à la baisse.

![mauvais graphique 2](../../../../translated_images/fr/bad-chart-2.c20e36dd4e6f617c.webp)

Cet exemple utilise la couleur et un axe vertical inversé : les nombres de décès les plus élevés apparaissent plus bas sur la page. Cela peut faire passer une hausse pour une baisse. Le fait qu’une loi figure sur le graphique ne suffit pas à établir qu’elle a provoqué un changement :

![mauvais graphique 3](../../../../translated_images/fr/bad-chart-3.6865d0afac4108d7.webp)

Ce graphique étrange montre à quel point les proportions peuvent être manipulées, avec un résultat hilarant :

![mauvais graphique 4](../../../../translated_images/fr/bad-chart-4.68cfdf4011b45447.webp)

Une **corrélation fallacieuse** est une association statistique apparente qui ne permet pas d’établir de relation causale pertinente. [Spurious Correlations](https://tylervigen.com/spurious-correlations) l’illustre avec des séries temporelles sans rapport entre elles, comme les taux de divorce et la consommation de margarine. Un groupe Reddit rassemble également des [graphiques trompeurs ou déroutants](https://www.reddit.com/r/dataisugly/top/?t=all).

Il est important de comprendre à quel point les graphiques trompeurs peuvent facilement induire l’œil en erreur. Même si le data scientist a de bonnes intentions, le choix d’un type de graphique inadapté, comme un camembert présentant trop de catégories, peut être trompeur.

## Couleur

Dans le graphique « Florida gun violence » ci-dessus, vous avez vu comment la couleur peut apporter une couche de sens supplémentaire aux graphiques, en particulier à ceux qui ne sont pas conçus à l’aide de bibliothèques comme Matplotlib et Seaborn, qui proposent diverses bibliothèques et palettes de couleurs validées. Si vous créez un graphique à la main, prenez le temps d’étudier la [théorie des couleurs](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ne vous fiez pas uniquement à la couleur. Ajoutez des étiquettes directement sur le graphique, des formes de marqueurs ou des styles de lignes distincts, un contraste suffisant et un résumé textuel ou un tableau de données. Les info-bulles doivent compléter les informations, et non remplacer celles qui sont accessibles sans survol.

La signification des couleurs varie selon les cultures et les contextes ; le rouge ne signifie pas toujours le danger, et le vert la réussite. Expliquez la correspondance à l’aide d’étiquettes au lieu de demander aux lecteurs de la deviner.

Choisissez une palette adaptée au type de variable :

| Variable | Palette | Exemple |
| --- | --- | --- |
| Catégories non ordonnées | Couleurs distinctes sans ordre implicite | Espèces d’oiseaux |
| Valeurs numériques ordonnées | Séquentielle : progression nette du clair au foncé | Production de faible à élevée |
| Valeurs autour d’un point médian significatif | Divergente : deux directions à partir d’un centre neutre | Variation inférieure ou supérieure à zéro |

## Mettre en forme vos graphiques pour les rendre lisibles

Les graphiques n’ont aucun sens s’ils ne sont pas lisibles. Choisissez une taille qui permet de lire les étiquettes. Si une variable catégorielle comporte de nombreuses étiquettes longues, comme des noms d’États, utilisez des barres horizontales ou répartissez le graphique en panneaux plus petits.

Étiquetez vos axes, ajoutez une légende si nécessaire et proposez des info-bulles pour faciliter la compréhension des données.

Si les étiquettes sont longues, essayez de les renvoyer à la ligne avant de les faire pivoter. [La boîte à outils 3D de Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) permet de représenter des données en trois dimensions, mais la perspective peut masquer des points et fausser les comparaisons. Préférez une vue en deux dimensions ou de petits panneaux, sauf si la troisième dimension répond à votre question.

![graphiques 3D](../../../../translated_images/fr/3d.0cec12bcc60f0ce7.webp)

## Animation et affichage de graphiques 3D

L’animation peut aider les lecteurs à suivre une transition, mais elle peut aussi les distraire ou rendre les comparaisons plus difficiles à retenir. Lors de la conception d’un graphique animé, prévoyez des commandes de pause, respectez les préférences de réduction des animations et proposez un résumé statique.

Un exemple historique est le projet du Guardian intitulé *Bussed Out*, qui associe des cartes et des graphiques interactifs à un article défilant pour étudier les programmes qui déplacent des personnes sans domicile fixe à travers les États-Unis. Considérez-le comme un exemple de narration, et non comme un guide actuel de configuration de bibliothèque.

![transport en bus](../../../../translated_images/fr/busing.7b9e3b41cd4b981c.webp)

> « Bussed Out: How America Moves its Homeless » du [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisations de Nadieh Bremer et Shirley Wu

Cette leçon ne permet pas d’étudier en profondeur ces puissantes bibliothèques de visualisation, mais vous pouvez essayer D3 dans une application Vue.js à l’aide d’une bibliothèque pour afficher le livre « Les Liaisons dangereuses » sous la forme d’un réseau social animé.

> *Les Liaisons dangereuses* (1782), de Choderlos de Laclos, est un **roman épistolaire**: c’est-à-dire un récit raconté sous forme de lettres. Parmi ses personnages figurent le vicomte de Valmont et la marquise de Merteuil. En cartographiant les expéditeurs et les destinataires, vous pouvez explorer qui communique avec qui, sans considérer le graphe comme un récit complet de l’histoire.

Vous allez réaliser une application web à l’aide de [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), de D3 et de la version de compatibilité de Vue. Un **nœud** représente un personnage ; un **lien**, ou arête, représente une lettre. Une simulation de forces déplace les nœuds pour produire une mise en page lisible. Faire glisser les nœuds modifie leur position, et non les données de correspondance sous-jacentes. Les distances sont des choix de mise en page, pas des mesures de l’amitié ou de l’importance.

L’ancien composant de graphe est conservé pour cet exercice ; il ne s’agit pas d’une implémentation native de Vue 3. Utilisez les dépendances du projet fournies dans le dépôt plutôt que de les remplacer par des versions provenant d’un tutoriel externe. La vue animée ne fournit pas d’alternative accessible complète : si vous l’adaptez pour d’autres personnes, ajoutez un tableau expéditeur-destinataire et un résumé textuel.

![liaisons](../../../../translated_images/fr/liaisons.7b440b28f6d07ea4.webp)

## Projet : créer un graphique représentant un réseau à l’aide de D3.js

> Ce dossier de leçon contient un `solution` dossier où vous trouverez le projet terminé, à titre de référence.

1. Suivez les instructions du fichier README.md situé à la racine du dossier de démarrage. Assurez-vous que NPM et Node.js sont installés et fonctionnent sur votre machine avant d’installer les dépendances de votre projet.

2. Ouvrez le `starter/src` dossier. Vous y trouverez un `assets` dossier contenant un fichier .json avec toutes les lettres du roman, numérotées et annotées avec les champs « to » et « from ».

3. Complétez le code dans `components/Nodes.vue` pour activer la visualisation. Recherchez la méthode appelée `createLinks()` et ajoutez le code suivant.

Créez une table de correspondance entre le nom de chaque personnage et l’identifiant de son nœud, puis créez un lien par lettre. Les noms doivent correspondre exactement : le jeu de données utilise systématiquement `Cécile Volanges`, y compris dans la lettre 1 (dont l’orthographe de la source était `Cécile de Volanges`). Vérifiez les deux extrémités avant de créer une arête ; ne remplacez jamais un nom inconnu par le nœud zéro et ne réutilisez jamais les extrémités de la lettre précédente.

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

`Map.has` permet de distinguer un nom inconnu d’un identifiant valide `0`. Remplacer `this.links` évite également les doublons d’arêtes si vous reconstruisez le graphe. La solution de référence extrait cet algorithme dans `src/graph.mjs` afin de pouvoir le tester sans navigateur. Depuis le répertoire de cette leçon, exécutez `node --test tests/graph.test.mjs`: les deux jeux de données doivent produire 176 liens correctement identifiés entre 15 personnages. Les lettres répétées entre les mêmes personnages restent des arêtes distinctes.

Pour en savoir plus sur les tableaux JavaScript et les événements du navigateur, consultez le cours de Microsoft [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Ce cours complète l’exercice de visualisation, mais ne le remplace pas.

Exécutez `npm run serve` depuis le répertoire de démarrage et examinez le graphe. Comparez plusieurs liens aux enregistrements des lettres avant d’interpréter le réseau.

## 🚀 Défi

Parcourez Internet à la recherche de visualisations trompeuses. Comment leur auteur induit-il l’utilisateur en erreur, et est-ce intentionnel ? Essayez de corriger ces visualisations pour montrer à quoi elles devraient ressembler.

## [Quiz de fin de leçon](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Révision et étude autonome

Voici quelques articles à lire sur la visualisation de données trompeuse :

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explorez ces visualisations de biens et d’objets historiques :

https://handbook.pubpub.org/

Lisez cet article sur la façon dont l’animation peut enrichir vos visualisations :

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Devoir

[Créez votre propre visualisation personnalisée](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->