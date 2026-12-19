# Guide d’installation

Ce guide vous aidera à configurer votre environnement pour travailler avec le programme Data Science for Beginners.

## Table des matières

- [Prérequis](#prerequisites)
- [Options de démarrage rapide](#quick-start-options)
- [Installation locale](#local-installation)
- [Vérifier votre installation](#verify-your-installation)

## Prérequis

Avant de commencer, vous devez disposer des éléments suivants :

- Connaissances de base de la ligne de commande/terminal
- Un compte GitHub (gratuit)
- Une connexion Internet stable pour la configuration initiale

## Options de démarrage rapide

### Option 1 : GitHub Codespaces

GitHub Codespaces fournit une machine de développement dans votre navigateur. Ce dépôt ne fournit pas de configuration Dev Container personnalisée ; l’ouverture d’un Codespace ne **pas** installe les dépendances du cours.

1. Accédez au [dépôt](https://github.com/microsoft/Data-Science-For-Beginners)
2. Cliquez sur le menu déroulant **Code** »
3. Sélectionnez l’onglet **Codespaces** »
4. Cliquez sur **Create codespace on main**
5. Attendez que l’environnement soit initialisé, puis suivez les étapes 3 à 5 ci-dessous dans son terminal.

Vérifiez le quota Codespaces de votre compte et arrêtez le Codespace lorsque vous avez terminé. Le développement dans le navigateur est pratique, mais l’utilisation de ressources de calcul au-delà de votre quota peut entraîner des frais.

### Option 2 : Développement local

Pour travailler sur votre propre ordinateur, suivez les instructions détaillées ci-dessous.

## Installation locale

### Étape 1 : Installer Git

Git est nécessaire pour cloner le dépôt et suivre vos modifications.

**Windows:**

- Téléchargez-le depuis [git-scm.com](https://git-scm.com/download/win)
- Exécutez le programme d’installation avec les paramètres par défaut

**macOS:**

- Installez-le avec Homebrew : `brew install git`
- Ou téléchargez-le depuis [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### Étape 2 : Cloner le dépôt

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Étape 3 : Installer Python et Jupyter

La base pédagogique reproductible est **CPython 3.13.5**. Le profil de dépendances du cours
prend également en charge Python 3.12 et les versions de maintenance actuelles de Python 3.13 ;
l’intégration continue les vérifie, en plus de la version de base exacte, sous Linux et Windows.

**Note de sécurité:** La version 3.13.5 est une ancienne version corrective, et non la dernière version de sécurité
disponible. Ne rétrogradez pas un environnement existant et maintenu simplement pour suivre les
leçons. Pour un usage quotidien, privilégiez une version corrective 3.13 actuellement prise en charge ; utilisez un environnement
3.13.5 isolé lorsque vous souhaitez reproduire exactement cette base pédagogique.
La [page de publication de la version 3.13.5](https://www.python.org/downloads/release/python-3135/)
propose les programmes d’installation officiels.

Ne combinez pas les dépendances du cours avec un ancien environnement Python global.
Les leçons Azure Machine Learning ont un environnement distinct et une liste de vérification des autorisations
dans la [leçon 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Téléchargez un programme d’installation de Python 3.13 pris en charge depuis [python.org](https://www.python.org/downloads/), ou utilisez la version de base exacte indiquée par le lien ci-dessus.
2. Pendant l’installation, cochez « Add Python to PATH »
3. Vérifiez l’installation :

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

S’il se situe en dehors de la plage prise en charge de Python 3.12 à/3.13, installez un interpréteur pris en charge
en suivant les instructions de votre distribution ou en utilisant un gestionnaire de versions approuvé.
Ne remplacez pas le Python propre au système d’exploitation. Sous macOS/et Linux, utilisez la
commande de l’interpréteur vérifié (par exemple `python3.13`) plutôt que `python`
pour créer l’environnement virtuel ci-dessous.

### Étape 4 : Configurer l’environnement Python

Il est recommandé d’utiliser un environnement virtuel pour isoler les dépendances.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Invite de commandes:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Si l’activation de PowerShell est restreinte par votre organisation, ne modifiez pas sa stratégie : utilisez `.\venv\Scripts\python.exe` à la place de `python` dans les commandes suivantes.

### Étape 5 : Installer les paquets Python

Installez le profil de dépendances inclus dans le dépôt dans votre environnement virtuel :

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` répertorie les dépendances directes ; `requirements.txt` enregistre les versions résolues. Conservez la configuration des paquets de votre organisation en dehors de ce dépôt. Ne copiez pas de jetons ni d’adresses de registres privés dans les fichiers du projet. Les leçons R nécessitent une installation distincte de R et les paquets répertoriés dans leur [guide de configuration](3-Data-Visualization/R/README.md); l’installation des paquets Python n’installe pas R.

### Étape 6 : Installer Node.js et npm (pour l’application de quiz)

Utilisez **Node.js 22.24 ou une version LTS plus récente prise en charge qui satisfait aux exigences de chaque application `engines` requises**, avec npm. Node est nécessaire pour le quiz, le projet Web de visualisation et l’exportation PDF, mais pas pour les scripts Python d’introduction.

**Windows/macOS:**

- Téléchargez-le depuis [nodejs.org](https://nodejs.org/) (Version LTS recommandée)
- Exécutez le programme d’installation

**Linux:**
Suivez les [instructions officielles d’installation de Node.js](https://nodejs.org/en/download)
adaptées à votre distribution ou utilisez un gestionnaire de versions approuvé. Vérifiez que la version sélectionnée
satisfait aux exigences du projet ; la version par défaut d’une distribution `engines` peut être plus ancienne. Ne transmettez pas à un shell privilégié un téléchargement que vous n’avez pas vérifié.
package

```bash
# Verify installation
node --version
npm --version
```

### Étape 7 : Installer les dépendances de l’application de quiz

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Étape 8 : Installer Docsify (Facultatif)

Pour afficher la documentation localement :

```bash
npm install -g docsify-cli
```

L’hébergement local ne signifie pas que le contenu est utilisable hors ligne : les ressources CDN de Docsify, les vidéos, les liens externes et les services cloud nécessitent toujours une connexion réseau.

## Vérifier votre installation

### Tester Python et Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Votre navigateur devrait s’ouvrir sur l’interface Jupyter. Ouvrez le `.ipynb` fichier d’une leçon et sélectionnez le noyau Python de l’environnement virtuel. Redémarrez le noyau avant de **tout exécuter**. Suivez les instructions de la leçon concernant le répertoire de travail : de nombreux notebooks chargent les données par rapport à leur propre répertoire.

Depuis la racine du dépôt, vérifiez les exemples d’introduction :

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Consultez [VALIDATION.md](VALIDATION.md) pour connaître les limites de validation des notebooks en anglais, de R, du Web et du cloud. Une vérification locale réussie ne valide pas les opérations Azure payantes.

### Tester l’application de quiz

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Ouvrez l’adresse affichée par Vite, généralement `http://localhost:5173`. Si ce port est déjà utilisé, Vite peut en sélectionner un autre.

### Tester le serveur de documentation

```bash
# From the root directory of the repository
docsify serve
```

La documentation devrait être accessible à l’adresse `http://localhost:3000`.

## Utiliser VS Code

Installez les extensions Python et Jupyter de VS Code, ouvrez le dépôt et sélectionnez l’interpréteur situé dans `venv`. Vous pouvez utiliser les mêmes commandes que pour l’installation locale ci-dessus.

Aucune configuration `.devcontainer` n’est incluse dans le dépôt. Si vous choisissez d’en créer une, installez le même profil de dépendances et vérifiez-le avant de le partager avec une classe ; « Reopen in Container » ne suffit pas à configurer complètement le cours.

## Étapes suivantes

- Découvrez le [README.md](README.md) pour avoir une vue d’ensemble du programme
- Lisez [USAGE.md](USAGE.md) pour découvrir les flux de travail et exemples courants
- Consultez [TROUBLESHOOTING.md](TROUBLESHOOTING.md) si vous rencontrez des problèmes
- Consultez [CONTRIBUTING.md](CONTRIBUTING.md) si vous souhaitez contribuer

## Obtenir de l’aide

Si vous rencontrez des problèmes :

1. Consultez le [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide
2. Recherchez dans les [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Rejoignez notre [communauté Discord](https://aka.ms/ds4beginners/discord)
4. Créez un nouveau problème en fournissant des informations détaillées sur votre souci

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->