# AGENTS.md

## Présentation du projet

Data Science for Beginners est un programme complet de 10 semaines et 20 leçons, créé par les défenseurs Azure Cloud de Microsoft. Ce dépôt est une ressource pédagogique qui enseigne les concepts fondamentaux de la science des données au moyen de leçons basées sur des projets, notamment des notebooks Jupyter, des quiz interactifs et des exercices pratiques.

Consultez [study_guide.md](study_guide.md) pour le parcours de l’apprenant,
[INSTALLATION.md](INSTALLATION.md) pour les environnements pris en charge,
[VALIDATION.md](VALIDATION.md) pour les vérifications d’acceptation, et
[CHANGELOG.md](CHANGELOG.md) pour l’historique des mises à jour en anglais.

**Technologies clés:**

- **Notebooks Jupyter**: Principal support pédagogique, utilisant Python 3
- **Bibliothèques Python**: pandas, numpy, matplotlib pour l’analyse et la visualisation des données
- **Vue.js 3 et Vite**: Application de quiz (dossier quiz-app)
- **Docsify**: Hébergement local de la documentation ; les ressources CDN nécessitent toujours un accès réseau
- **Node.js/npm**: Gestion des paquets pour les composants JavaScript
- **Markdown**: Tout le contenu des leçons et la documentation
- **R et SQL**: Exemples R distincts et exercices locaux sur les données relationnelles
- **Azure Machine Learning SDK v2**: Apprentissage automatique classique sur données tabulaires ; un environnement Python distinct et une validation avec le service actif sont nécessaires

**Architecture:**

- Dépôt pédagogique multilingue avec de nombreuses traductions
- Organisé en modules de leçons (de 1-Introduction à 6-Data-Science-In-Wild)
- Chaque leçon comprend un README, des notebooks, des exercices et des quiz
- Application de quiz Vue.js autonome pour les évaluations/avant et après les leçons
- GitHub Codespaces peut être utilisé après la configuration documentée ; aucune configuration de Dev Container n’est incluse dans le dépôt

## Périmètre et sécurité

Pour les travaux sur le programme en anglais, modifiez les sources rédigées, et non les traductions générées
. `scripts/english-manifest.json` définit l’inventaire des sources.
Il inclut `quiz-app/src/assets/translations/en` comme exception explicite à
l’exclusion des répertoires de traduction.

- Conservez toutes les autres arborescences de traduction, les notebooks localisés et les blocs
  CO-OP TRANSLATOR générés dans les documents racine.
- Respectez l’ordre des 20 leçons, les identifiants des quiz et les TODO intentionnels destinés aux apprenants.
  Ne transformez pas un exercice en solution complète dans le seul but d’obtenir des tests réussis.
- Conservez Azure Machine Learning classique dans les leçons 18 et 19. Les technologies Foundry associées ou les programmes d’IA générative
  sont des compléments facultatifs, et non des plateformes de remplacement.
- Ne validez pas les identifiants, la configuration propre à un compte, les jeux de données générés par un test,
  les téléchargements de modèles ni les sorties de notebooks exécutés.
- N’utilisez que les ressources Azure expressément autorisées. Déterminez le compte,
  l’abonnement, la région et le responsable de la ressource avant tout test réel ; n’affaiblissez pas
  l’authentification, les stratégies ou les paramètres de ressources partagées pour le faire réussir.

## Commandes de configuration

### Configuration du dépôt

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Configuration de l’environnement Python

Le profil pédagogique local prend en charge Python 3.12 et 3.13. L’intégration continue vérifie également la
base exacte CPython 3.13.5 ; il s’agit d’une ancienne cible de reproductibilité, et non d’une
recommandation d’éviter les correctifs de sécurité ultérieurs. Ne mélangez pas les profils de dépendances locaux et Azure
ML.

Dans PowerShell, vous pouvez utiliser un environnement sans modifier la stratégie d’activation :

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Pour les autres shells, suivez les instructions d’activation dans `INSTALLATION.md`.
Les commandes ci-dessous supposent que l’environnement prévu est actif ; sinon, utilisez le chemin complet de son
interpréteur. Considérez `requirements.in` comme la spécification des dépendances directes
et `requirements.txt` comme le profil résolu. Testez les modifications des dépendances
plutôt que de remplacer les versions épinglées par des installations `latest` sans contraintes.

### Configuration de l’application de quiz

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Utilisez une version de Node.js qui satisfait le champ `engines` du projet. L’URL de développement de Vite
est normalement `http://localhost:5173`; utilisez l’adresse affichée
par le serveur si le port est occupé.

### Serveur de documentation Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Configuration des projets de visualisation

Pour les projets de visualisation comme meaningful-visualizations (leçon 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

La leçon 13 utilise délibérément la version de compatibilité de Vue pour son composant graphique existant. Gardez
et `vue` les versions `@vue/compat` correspondantes et testez le comportement du graphique
après toute modification des dépendances ou du composant.

## Flux de travail de développement

### Utilisation des notebooks Jupyter

1. Lancez Jupyter à la racine du dépôt : `jupyter notebook`
2. Accédez au dossier de la leçon souhaitée
3. Ouvrez les fichiers `.ipynb` pour réaliser les exercices
4. Respectez le répertoire de travail déclaré dans le notebook et les chemins d’accès aux données complémentaires
5. La plupart des notebooks utilisent pandas, numpy et matplotlib : vérifiez que ces bibliothèques sont installées

### Structure des leçons

Chaque leçon comprend généralement :

- `README.md` - Le contenu principal de la leçon, avec théorie et exemples
- `notebook.ipynb` - Des exercices pratiques dans des notebooks Jupyter
- `assignment.ipynb` ou `assignment.md` - Des exercices d’entraînement
- `solution/` dossier - Notebooks de solutions et code
- `images/` dossier - Ressources visuelles complémentaires

### Développement de l’application de quiz

- Application Vue.js 3 avec rechargement à chaud de Vite pendant le développement
- Quiz stockés dans `quiz-app/src/assets/translations/`
- Chaque langue possède son propre dossier de traduction (en, fr, es, etc.)
- La numérotation des quiz commence à 0 et va jusqu’à 39 (40 quiz au total)

### Ajout de traductions

- Les traductions se trouvent dans le dossier `translations/` à la racine du dépôt
- Chaque langue reprend la structure complète des leçons en anglais
- La configuration de Co-op Translator incluse dans le dépôt se trouve dans
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, ce n’est pas un flux de travail actif.
  Confirmez le processus de traduction des responsables de maintenance avant de régénérer le contenu.
- Les modifications de traduction constituent une tâche distincte : lisez le `AGENTS.md`
  de cette langue et préservez la structure générée. Ne les incluez pas dans une mise à jour limitée à l’anglais
  .

## Instructions de test

### Tests de l’application de quiz

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Tests des notebooks

- Exécutez `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` depuis la racine du dépôt ; le répertoire de sortie doit se trouver en dehors de la copie de travail
- Maintenez à jour l’inventaire des ressources en anglais dans `scripts/python-assets.json` à jour
- Préservez les TODO intentionnels destinés aux apprenants et les exceptions pédagogiques définies de façon ciblée
- Vérifiez que les fichiers de données sont accessibles et que les sorties sont générées correctement
- Vérifiez que les visualisations s’affichent correctement
- Exécutez `python -m unittest discover -s scripts -p "test_*.py"` pour les exemples d’introduction et les mesures de protection du programme d’exécution
- Validez séparément les parcours R, tableur, navigateur et Azure actif ; consultez `VALIDATION.md`
- Le programme d’exécution local des notebooks signale les ressources des profils distincts comme bloquées, au lieu
  d’exécuter des services payants. Une réussite dans le périmètre local ordinaire ne signifie pas que
  l’ensemble du cours a réussi. Utilisez `--require-all` uniquement lorsque tous les profils requis sont
  disponibles.

### Tests des tableurs et des bases de données

Exécutez les tests de régression locaux des outils de base de données et de tableur depuis la racine du dépôt
:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

La deuxième commande nécessite LibreOffice Calc et Poppler. Elle recalcule
des copies temporaires de classeurs et génère les graphiques ; l’absence de moteurs bloque les tests,
elle ne signifie pas qu’ils ont réussi. Le flux de travail en anglais exécute ce contrôle dans un profil Linux et
conserve les éléments justificatifs. Une vérification dans l’interface d’Excel constitue un contrôle distinct.

La validation Cosmos est facultative et distincte du profil Python local. Son outil
ne crée pas de compte Azure. Vérifiez d’abord l’identité sélectionnée et la cible de test
dédiée, utilisez les autorisations minimales nécessaires et désignez explicitement
la personne responsable du nettoyage. Ne lancez pas de tests cloud payants ni de parcours de connexion au portail
dans les tâches ordinaires de demande de fusion.

La tâche SDK hors ligne installe et vérifie les profils ML et Cosmos, puis
exécute leurs tests de contrat et d’isolation sans authentification. Le service ML en direct
utilise l’adaptateur de notation de la leçon dans un environnement distant versionné et soumis à revue ;
le profil SDK local n’est pas cet environnement d’exécution du service. Consignez les réponses HTTP réelles, valides et
malformées, avant le nettoyage, et pas seulement les exceptions côté client.

### Tests de la documentation

Depuis la racine du dépôt :

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Ces vérifications utilisent l’inventaire anglais, préservent les blocs de traduction générés
et vérifient les cibles et les ancres locales. Les vérifications Markdown couvrent également le document racine
`AGENTS.md`. Elles ne garantissent pas que toutes les URL externes ou tous les services hébergés sont
disponibles. Après toute modification importante de la mise en page ou du contenu, examinez le document
tel qu’il est présenté aux apprenants.

Utilisez `npm run test:browser` pour accéder au site réel et tester/le parcours de quiz, et pas seulement une page de navigateur vide. La leçon 13 a des tests de navigateur distincts pour les graphiques. Le cas échéant,
utilisez
ou `PUPPETEER_EXECUTABLE_PATH` pour sélectionner un navigateur pris en charge installé.
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` Laissez son bac à sable activé et arrêtez uniquement les processus créés par le test.
Conservez son bac à sable activé et arrêtez uniquement les processus créés par le test.

### Automatisation des demandes de fusion

`.github/workflows/english-curriculum-validation.yml` est le principal flux de travail
de validation interenvironnements. `.github/workflows/curriculum-build-validation.yml`
et `.github/workflows/codeql.yml` fournissent des contrôles complémentaires de compilation/et de sécurité.
Dans la mesure du possible, étendez les tâches existantes plutôt que de dupliquer des contrôles coûteux.

- Veillez à ce que les contrôles ordinaires des demandes de fusion soient reproductibles, sans privilèges et dépourvus
  d’identifiants Azure ou de provisionnement payant.
- Épinglez les actions tierces conformément aux pratiques déjà suivies dans le dépôt.
  N’exécutez pas le code d’une demande de fusion avec un jeton `pull_request_target`
  privilégié.
- Téléversez des diagnostics d’échec utiles, sans identifiants ni détails de configuration privée
  . Un environnement ignoré ou bloqué n’est pas un environnement où les tests ont réussi.
- Ajoutez des tests de régression directement liés lors de la correction d’un comportement. Indiquez
  la révision réellement testée, l’environnement et le résultat de la commande.

### Contrôles de qualité du code

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Conventions de style du code

### Python (Notebooks Jupyter)

- Suivez les conventions de style PEP 8 pour le code Python
- Utilisez des noms de variables explicites qui décrivent les données analysées
- Ajoutez des cellules Markdown explicatives avant les cellules de code
- Limitez chaque cellule de code à un concept ou une opération
- Utilisez pandas pour la manipulation des données et matplotlib pour la visualisation
- Modèle d’importation courant :
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Respectez les modèles de composants Vue.js 3 existants et les bonnes pratiques
- Configuration ESLint dans `quiz-app/eslint.config.js`
- Utilisez des composants à fichier unique Vue (fichiers .vue)
- Respectez l’architecture à base de composants
- Exécutez `npm run lint` avant de valider les modifications

### Documentation Markdown

- Utilisez une hiérarchie de titres claire (# ## ### etc.)
- Ajoutez des blocs de code avec des identifiants de langage
- Ajoutez un texte de remplacement aux images
- Ajoutez des liens vers les leçons et ressources associées
- Gardez des lignes d’une longueur raisonnable pour faciliter la lecture
- Définissez les nouveaux termes techniques, expliquez l’intérêt d’un exemple et reliez-le
  au concept précédent. Préférez un langage clair et encourageant aux promesses
  de précision ou de résultats garantis.
- Dans les nouveaux guides pédagogiques, présentez les sections avant les listes ou le code. Faites évoluer les exemples de code
  à partir d’une base simple, en ajoutant une idée, puis une opération réutilisable ; expliquez le résultat et les erreurs probables.
  Préservez les ancres de titres utiles. Identifiez clairement les pseudocodes et les éléments historiques
- et veillez à l’alignement des lignes de tableau sur leurs définitions de colonnes.
  Mettez à jour
- et `study_guide.md` lorsqu’une modification a une incidence sur le parcours de l’apprenant `CHANGELOG.md` ou l’expérience d’apprentissage prise en charge.
  Mettez à jour

### et

- lorsqu’une modification a une incidence sur le parcours de l’apprenant (ou l’expérience d’apprentissage prise en charge.)
- Organisation des fichiers `solution/` Contenu des leçons dans des dossiers numérotés
- 01-defining-data-science, etc. `translations/` Solutions dans des sous-dossiers dédiés
- Les traductions reprennent la structure anglaise dans le dossier `data/` Conservez les fichiers de données dans

## ou dans des dossiers propres aux leçons

### Compilation et déploiement

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Déploiement de l’application de quiz

Déploiement sur Azure Static Web Apps

1. L’application quiz-app peut être déployée sur Azure Static Web Apps :
2. Créez une ressource Azure Static Web App
3. Connectez-la au dépôt GitHub
   - Configurez les paramètres de compilation : `quiz-app`
   - Emplacement de l’application : `dist`
4. Emplacement de sortie :

Configurez séparément le flux de travail d’hébergement et vérifiez un lien profond déployé
Les flux de validation ne configurent pas eux-mêmes l’hébergement de production. `public/staticwebapp.config.json`Utilisez `routes.json` ; la configuration
obsolète n’est pas la configuration `quiz-app/dist` prise en charge. Le fichier
suivi existant constitue une exception délibérée à la règle sur les sorties générées : reconstruisez-le à partir des modifications finales des sources,
ne copiez jamais un bundle avec empreinte provenant d’une autre branche.

### Site de documentation

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Ce dépôt ne comprend pas de configuration de conteneur de développement
- Suivez `INSTALLATION.md` dans l’environnement Codespaces disponible
- Ouvrez le dépôt dans un Codespace depuis l’interface utilisateur de GitHub
- Installez explicitement les dépendances Python et JavaScript épinglées

## Consignes relatives aux demandes de fusion

### Avant de soumettre

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format du titre de la demande de fusion

- Utilisez des titres clairs et descriptifs
- Format : `[Component] Brief description`
- Exemples :
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Vérifications requises

- Assurez-vous que tout le code s’exécute sans erreur
- Vérifiez que les notebooks de référence et les cellules de configuration des exercices déclarées s’exécutent ;
  préservez les exercices intentionnels et les exceptions pédagogiques définies de façon ciblée
- Vérifiez que les applications Vue.js se compilent correctement
- Vérifiez le fonctionnement des liens de la documentation
- Testez l’application de quiz si elle a été modifiée
- Vérifiez que les traductions générées sans rapport avec la modification/restent inchangées
- Vérifiez séparément les contrôles pertinents pour R, les bases de données, les tableurs, les navigateurs et le cloud ;
  signalez les contrôles indisponibles au lieu d’affirmer qu’une exécution locale réussie
  prouve que l’ensemble du cours fonctionne

### Consignes de contribution

- Respectez le style et les modèles de code existants
- Ajoutez des commentaires explicatifs pour la logique complexe
- Mettez à jour la documentation pertinente
- Testez les modifications dans différents modules de leçons, si nécessaire
- Consultez le fichier CONTRIBUTING.md

## Remarques complémentaires

### Bibliothèques couramment utilisées

- **pandas**: Manipulation et analyse des données
- **numpy**: Calcul numérique
- **matplotlib**: Visualisation et tracé de données
- **seaborn**: Visualisation statistique des données (certaines leçons)
- **scikit-learn**: Apprentissage automatique (leçons avancées)

### Utilisation des fichiers de données

- Les fichiers de données situés dans le `data/` dossier ou dans des répertoires propres aux leçons
- La plupart des notebooks s’attendent à trouver les fichiers de données à des chemins relatifs
- Les fichiers CSV constituent le principal format de données
- Certaines leçons utilisent JSON pour présenter des exemples de données non relationnelles

### Prise en charge multilingue

- Plus de 40 traductions, avec les instructions de Co-op Translator dans le dépôt
- Le fichier YAML de Co-op Translator est un modèle de/référence dans
  `.github/PULL_REQUEST_TEMPLATE/`; il ne s’exécute pas depuis ce répertoire
- Traductions dans le `translations/` dossier contenant les codes de langue
- Traductions des quiz dans le `quiz-app/src/assets/translations/`

### Options d’environnement de développement

1. **Développement local**: Installer Python, Jupyter et Node.js localement
2. **GitHub Codespaces**: Développement hébergé dans le navigateur avec la configuration explicite du cours
3. **Conteneurs personnalisés**: Environnements gérés par les contributeurs ; aucune configuration Dev Container n’est fournie
4. **Autres plateformes d’hébergement de notebooks**: Environnements facultatifs qui nécessitent leurs propres vérifications des dépendances et de l’exécution

### Consignes relatives au contenu des leçons

- Chaque leçon est autonome, mais s’appuie sur les concepts précédents
- Les quiz préalables évaluent les connaissances déjà acquises
- Les quiz de fin de leçon renforcent les apprentissages
- Les devoirs permettent de s’exercer de manière pratique
- Les sketchnotes proposent des synthèses visuelles

### Résolution des problèmes courants

**Problèmes liés au noyau Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Échecs de l’installation npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Erreurs d’importation dans les notebooks:**

- Vérifiez que toutes les bibliothèques requises sont installées
- Utilisez Python 3.12 ou 3.13 pour le profil local du cours ; Azure ML utilise un profil de dépendances distinct
- Vérifiez que l’environnement virtuel est activé

**Docsify ne se charge pas:**

- Vérifiez que le serveur est lancé depuis la racine du dépôt
- Vérifiez que `index.html` existe
- Vérifiez que l’accès réseau est correct (port 3000)

### Considérations relatives aux performances

- Le chargement de grands jeux de données dans les notebooks peut prendre du temps
- Le rendu de visualisations complexes peut être lent
- Le serveur de développement Vue.js permet le rechargement à chaud pour accélérer les itérations
- Les versions de production sont optimisées et minimisées

### Remarques relatives à la sécurité

- Aucune donnée sensible ni aucun identifiant de connexion ne doit être ajouté au dépôt
- Privilégiez la méthode d’authentification Azure sans clé décrite dans la documentation. N’incluez pas
  d’identités de compte, d’identifiants de connexion, de sources de packages privées ou de chaînes de connexion
  dans des exemples, des captures d’écran, des sorties de notebooks ou des rapports publics.
- Les leçons liées à Azure peuvent nécessiter des identifiants de compte Azure
- Maintenez les dépendances à jour pour bénéficier des correctifs de sécurité

## Contribuer aux traductions

- Suivez le processus de traduction des responsables de la maintenance ; n’activez pas et ne modifiez pas
  l’automatisation de la traduction dans le cadre d’une mise à jour limitée au contenu anglais
- Les corrections manuelles visant à améliorer la précision des traductions sont les bienvenues
- Respectez la structure existante des dossiers de traduction
- Mettez à jour les liens des quiz pour inclure le paramètre de langue : `?loc=fr`
- Testez le rendu correct des leçons traduites

## Ressources connexes

- Programme principal : https://aka.ms/datascience-beginners
- Microsoft Learn : https://learn.microsoft.com/training/
- Espace des étudiants : https://learn.microsoft.com/training/student-hub/
- Canal Discord dédié : https://aka.ms/foundry/discord
- Autres programmes Microsoft : ML for Beginners, AI for Beginners, Web Dev for Beginners

## Maintenance du projet

- Mises à jour régulières pour maintenir le contenu à jour
- Les contributions de la communauté sont les bienvenues
- Les problèmes sont suivis sur GitHub
- Les demandes de tirage (PR) sont examinées par les responsables du programme
- Révisions et mises à jour mensuelles du contenu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->