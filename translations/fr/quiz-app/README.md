# Quiz

Ces quiz sont les quiz avant et après les cours du programme de science des données à https://aka.ms/datascience-beginners
## Ajouter un ensemble de quiz traduit

Ajoutez la traduction d’un quiz en créant des structures de quiz correspondantes dans les dossiers `assets/translations`. Les quiz canoniques se trouvent dans `assets/translations/en`. Les quiz sont répartis en plusieurs groupes. Veillez à faire correspondre la numérotation à la bonne section de quiz. Ce programme comprend 40 quiz au total, la numérotation commençant à 0.

Après avoir modifié les traductions, modifiez le fichier index.js dans le dossier de traduction afin d’importer tous les fichiers conformément aux conventions dans `en`.

Modifiez le fichier `index.js` dans `assets/translations` pour importer les nouveaux fichiers traduits.

Ensuite, modifiez la liste déroulante dans `App.vue` de cette application pour ajouter votre langue. Faites correspondre l’abréviation localisée au nom du dossier de votre langue.

Enfin, modifiez tous les liens vers les quiz dans les leçons traduites, s’ils existent, pour inclure cette localisation comme paramètre de requête : par exemple, `?loc=fr`.



## Configuration du projet

Utilisez Node.js 22.13.0+ (22.x), 24+ (24.x) ou 26+, ainsi que npm.
Exécutez ces commandes depuis `quiz-app` :

```sh
npm ci
```

### Compilation et rechargement à chaud pour le développement

```
npm run serve
```

### Compilation et minification pour la production

```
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

Les tests couvrent le routage des quiz, la sélection de la langue, le retour sur les réponses et la fin du quiz.

### Personnaliser la configuration

L’application utilise Vue 3, Vue Router 4, vue-i18n 11 et Vite. Consultez la
[référence de configuration de Vite](https://vite.dev/config/). Vue CLI et Babel ne sont
plus nécessaires. Les données des quiz restent dans `src/assets/translations` ; elles sont affichées
en texte brut et ne sont pas compilées en tant que modèles de messages vue-i18n.

La base publique par défaut est `/`. Pour un déploiement sur un sous-chemin, exécutez
`npm run build -- --base=/quizzes/` (ou `npm run serve -- --base=/quizzes/`
pour le développement local). L’historique du routeur et les URL des ressources utilisent cette même base.
Configurez l’hôte pour qu’il serve `index.html` pour les routes d’historique telles que `/quiz/0` ;
pour un déploiement sur un sous-chemin, appliquez également cette configuration de secours au sous-chemin.
Le fichier `public/routes.json` existant et le favicon sont copiés sans modification dans `dist`.
Déployez `dist`, et non le dossier source. Les fichiers `dist` suivis dans le dépôt sont régénérés
avec `npm run build` ; reconstruisez après toute modification des dépendances ou du code source.

`?loc=en`, `?loc=es` et la traduction partielle existante `?loc=fr` restent
pris en charge. Les paramètres de langue inconnus ou répétés reviennent à l’anglais.
Les liens d’accueil et de quiz conservent la langue sélectionnée.

Remerciements : merci aux créateurs de la version originale de cette application de quiz : https://github.com/arpan45/simple-quiz-vue

## Déploiement sur Azure

Voici un guide étape par étape pour vous aider à démarrer :

1. Forker un dépôt GitHub
Assurez-vous que le code de votre application web statique se trouve dans votre dépôt GitHub. Forkez ce dépôt.

2. Créer une application web statique Azure
- Créez un [compte Azure](http://azure.microsoft.com)
- Accédez au [portail Azure](https://portal.azure.com) 
- Cliquez sur « Créer une ressource » et recherchez « Application web statique ».
- Cliquez sur « Créer ».

3. Configurer l’application web statique
- Informations de base : Abonnement : sélectionnez votre abonnement Azure.
- Groupe de ressources : créez un groupe de ressources ou utilisez-en un existant.
- Nom : saisissez un nom pour votre application web statique.
- Région : choisissez la région la plus proche de vos utilisateurs.

- #### Détails du déploiement :
- Source : sélectionnez « GitHub ».
- Compte GitHub : autorisez Azure à accéder à votre compte GitHub.
- Organisation : sélectionnez votre organisation GitHub.
- Dépôt : choisissez le dépôt contenant votre application web statique.
- Branche : sélectionnez la branche à partir de laquelle vous souhaitez effectuer le déploiement.

- #### Détails de la compilation :
- Préréglages de compilation : choisissez le framework utilisé par votre application (par ex., React, Angular, Vue, etc.).
- Emplacement de l’application : indiquez le dossier contenant le code de votre application (par ex., / si le code se trouve à la racine).
- Emplacement de l’API : si vous disposez d’une API, indiquez son emplacement (facultatif).
- Emplacement de sortie : indiquez le dossier dans lequel la sortie de compilation est générée (par ex., build ou dist).

4. Vérifier et créer
Vérifiez vos paramètres et cliquez sur « Créer ». Azure configurera les ressources nécessaires et créera un workflow GitHub Actions dans votre dépôt.

5. Workflow GitHub Actions
Azure créera automatiquement un fichier de workflow GitHub Actions dans votre dépôt (.github/workflows/azure-static-web-apps-<name>.yml). Ce workflow gérera le processus de compilation et de déploiement.

6. Surveiller le déploiement
Accédez à l’onglet « Actions » de votre dépôt GitHub.
Vous devriez voir un workflow en cours d’exécution. Ce workflow compilera et déploiera votre application web statique sur Azure.
Une fois le workflow terminé, votre application sera accessible à l’URL Azure fournie.

### Exemple de fichier de workflow

Voici un exemple de ce à quoi pourrait ressembler le fichier de workflow GitHub Actions :
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Ressources supplémentaires
- [Documentation d’Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentation de GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->