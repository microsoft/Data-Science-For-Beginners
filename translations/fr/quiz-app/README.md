# Quiz

Ces quiz sont les quiz avant et après les cours du programme de science des données à https://aka.ms/datascience-beginners
## Ajouter un ensemble de quiz traduit

Ajoutez une traduction du quiz en créant des structures de quiz correspondantes dans les `src/assets/translations` dossiers. Les quiz de référence se trouvent dans `src/assets/translations/en`. Les quiz sont répartis en plusieurs groupes. Veillez à faire correspondre la numérotation à la bonne section de quiz. Ce programme comprend 40 quiz au total, dont la numérotation commence à 0.

Après avoir modifié les traductions, modifiez le fichier index.js dans le dossier de traduction afin d’importer tous les fichiers conformément aux conventions dans `en`.

Modifiez le `index.js` fichier dans `src/assets/translations` pour importer les nouveaux fichiers traduits.

Ensuite, modifiez la liste déroulante dans `App.vue` de cette application pour ajouter votre langue. Faites correspondre l’abréviation localisée au nom du dossier de votre langue.

Enfin, modifiez tous les liens vers les quiz dans les leçons traduites, s’ils existent, pour inclure cette localisation comme paramètre de requête : par exemple, `?loc=fr`.



## Configuration du projet

Utilisez Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), ou 26+ et npm.
Les vérifications de livraison partagée ont été exécutées avec Node.js 22.24.0.
Exécutez ces commandes depuis `quiz-app`:

```sh
npm ci
```

### Compilation et rechargement à chaud pour le développement

```sh
npm run serve
```

Ouvrez l’adresse affichée par Vite, généralement `http://localhost:5173`.

### Compilation et minification pour la production

```sh
npm run build
```

### Vérification des fichiers

```sh
npm run lint
```

Pour appliquer automatiquement les corrections, exécutez `npm run lint -- --fix`.

### Exécution des tests de régression

```sh
npm test
npm audit
```

Les tests valident les 40 identifiants de quiz anglais et les clés de réponse, ainsi que le comportement de chaque question en cas de
réponse incorrecte/nouvel essai/fin, récupération en cas d’identifiant invalide, sélection de la langue,
Les questions avancent en fonction des données de chaque quiz, et non d’un nombre de questions codé en dur.
À la fin, les boutons de réponse sont masqués.

### Personnaliser la configuration

L’application utilise Vue 3, Vue Router 4, vue-i18n 11 et Vite. Consultez la
[référence de configuration de Vite](https://vite.dev/config/). Vue CLI et Babel ne sont
plus nécessaires. Les données des quiz restent dans `src/assets/translations` ; elles sont affichées
en texte brut et ne sont pas compilées en tant que modèles de messages vue-i18n.

Le chemin de base public par défaut est `/`.
`npm run build -- --base=/quizzes/` (ou `npm run serve -- --base=/quizzes/`
pour le développement local). L’historique du routeur et les URL des ressources utilisent cette même base.
Configurez l’hôte pour qu’il serve `index.html` pour les routes d’historique telles que `/quiz/0`;
pour un déploiement dans un sous-chemin, limitez également cette solution de repli au sous-chemin.
`public/staticwebapp.config.json` fournit la solution de repli d’historique Azure Static
Web Apps du déploiement racine ; les ressources sont exclues afin que les fichiers manquants renvoient une erreur 404.
Pour un déploiement dans un sous-chemin, modifiez la solution de repli de l’hôte pour utiliser `/quizzes/index.html`.
La configuration obsolète `routes.json` n’est pas utilisée.
Déployez `dist`, et non le dossier source. Les fichiers suivis `dist` sont régénérés
avec `npm run build`; reconstruisez après toute modification des dépendances ou du code source.

`?loc=en`, `?loc=es`, et la traduction partielle existante `?loc=fr` reste
prise en charge. Les paramètres de locale inconnus ou répétés reviennent à l’anglais.
Les liens Accueil et quiz conservent la langue sélectionnée.
Les identifiants de quiz non valides affichent un lien de récupération au lieu d’une carte de quiz vide.

Depuis la racine du dépôt, `npm run test:browser` génère des copies de production isolées
pour `/` et `/quizzes/`, teste les chargements directs et les rechargements dans Chromium, puis
vérifie la barre latérale de Docsify et les images locales. Il supprime ses copies de compilation et
arrête son serveur local même en cas d’échec ; il ne remplace jamais les fichiers suivis `dist` fichiers.
La partie Docsify nécessite l’accès aux ressources CDN à version figée dans `index.html`.

Remerciements : merci aux créateurs de la version originale de cette application de quiz : https://github.com/arpan45/simple-quiz-vue

## Déploiement sur Azure

Le déploiement Azure est facultatif ; le programme pédagogique et les quiz locaux n'ont pas besoin d'une
ressource cloud payante. Examinez d'abord le plan sélectionné, les autorisations et les coûts.

Suivez le guide de démarrage rapide actuel pour [Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
connecter un dépôt que vous contrôlez. Utilisez les paramètres de compilation suivants pour cette application :

| Paramètre | Valeur |
| --- | --- |
| Emplacement de l’application | `quiz-app` |
| Emplacement de l’API | Laisser vide ; cette application de quiz n’a pas d’API |
| Emplacement de sortie | `dist` |
| Commande de compilation | `npm run build` |

Examinez le workflow généré pour votre déploiement plutôt que de copier un ancien
modèle de workflow. Conservez les identifiants de déploiement dans les secrets GitHub Actions, jamais
dans des fichiers source ou des sorties de notebook. Utilisez la version de Node.js prise en charge décrite
ci-dessus et installez les dépendances avec `npm ci`.

La compilation copie `public/staticwebapp.config.json` dans `dist`. Consultez la plus récente
[référence de configuration](https://learn.microsoft.com/azure/static-web-apps/configuration)
pour le mécanisme de repli de navigation et les déploiements sur un sous-chemin. Après le déploiement, ouvrez et
rechargez une URL directe de quiz telle que `/quiz/0?loc=en`; confirmez que les URL des ressources manquantes
renvoient une erreur 404 plutôt que le point d’entrée HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->