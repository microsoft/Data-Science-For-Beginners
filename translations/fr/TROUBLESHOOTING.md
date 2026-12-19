# Guide de dépannage

Ce guide propose des solutions aux problèmes courants que vous pourriez rencontrer en suivant le programme Data Science for Beginners.

## Table des matières

- [Problèmes liés à Python et Jupyter](#python-and-jupyter-issues)
- [Problèmes liés aux packages et aux dépendances](#package-and-dependency-issues)
- [Problèmes liés aux notebooks Jupyter](#jupyter-notebook-issues)
- [Problèmes liés à l’application de quiz](#quiz-application-issues)
- [Problèmes liés à Git et GitHub](#git-and-github-issues)
- [Problèmes liés à la documentation Docsify](#docsify-documentation-issues)
- [Problèmes liés aux données et aux fichiers](#data-and-file-issues)
- [Problèmes de performances](#performance-issues)
- [Obtenir de l’aide supplémentaire](#getting-additional-help)

## Problèmes liés à Python et Jupyter

### Python introuvable ou version incorrecte

**Problème:** `python: command not found` ou version incorrecte de Python

**Solution:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Solution pour Windows:**

1. Réinstallez Python depuis [python.org](https://www.python.org/)
2. Lors de l’installation, cochez « Add Python to PATH »
3. Redémarrez votre terminal/invite de commandes

### Problèmes d’activation de l’environnement virtuel

**Problème:** Impossible d’activer l’environnement virtuel

**Solution:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Vérifier l’activation:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problèmes liés au noyau Jupyter

**Problème:** « Kernel not found » ou « Kernel keeps dying »

**Solution:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problème:** Mauvaise version de Python dans Jupyter

**Solution:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problèmes liés aux packages et aux dépendances

### Erreurs d’importation

**Problème:** `ModuleNotFoundError: No module named 'pandas'` (ou d’autres packages)

**Solution:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Échecs de l’installation avec pip

**Problème:** `pip install` échoue en raison d’erreurs d’autorisation

**Solution:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problème:** `pip install` échoue en raison d’erreurs de certificat SSL

**Solution:**

Vérifiez l’horloge système, les paramètres du proxy et la chaîne de certificats. Sur un réseau géré, demandez à votre administrateur quelle configuration de packages et quel certificat CA sont approuvés. Laissez la vérification des certificats activée ; n’utilisez pas `--trusted-host` pour contourner un échec de vérification de confiance. Ne copiez pas les adresses de dépôts privés ni les identifiants dans les fichiers du cours.

### Conflits de versions de packages

**Problème:** Versions de packages incompatibles

**Solution:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problèmes liés aux notebooks Jupyter

### Jupyter ne démarre pas

**Problème:** `jupyter lab` commande introuvable

**Solution:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Le notebook ne se charge pas ou ne s’enregistre pas

**Problème:** « Notebook failed to load » ou erreurs d’enregistrement

**Solution:**

1. Vérifiez les autorisations du fichier

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Vérifiez si le fichier est corrompu

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Enregistrez une copie de votre travail, puis fermez et rouvrez JupyterLab. Si le fichier lui-même contient un JSON invalide, vider le cache du navigateur ne le réparera pas ; comparez-le à la version d’origine du dépôt sans écraser votre travail non enregistré.

### La cellule ne s’exécute pas

**Problème:** Cellule bloquée sur « In [*]» ou qui met une éternité à s’exécuter

**Solution:**

1. **Interrompre le noyau**: Cliquez sur le bouton « Interrupt » ou appuyez sur `I, I`
2. **Redémarrer le noyau**: Menu Kernel → Restart
3. **Vérifiez la présence de boucles infinies** dans votre code
4. **Effacer la sortie**: Cell → All Output → Clear

### Les graphiques ne s’affichent pas

**Problème:** `matplotlib` les graphiques ne s’affichent pas dans le notebook

**Solution:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Graphiques interactifs facultatifs:** installez le composant compatible `ipympl` dans votre environnement avant d’utiliser la commande magique ci-dessous, réservée aux notebooks. Les vérifications standard du cours utilisent des graphiques statiques et ne nécessitent pas ce composant.

```python
%matplotlib widget
```

## Problèmes liés à l’application de quiz

### Échec de npm ci

**Problème:** Erreurs lors de l’exécution de `npm ci`

**Solution:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Conservez le fichier de verrouillage suivi dans le dépôt. Ne le supprimez pas et n’utilisez pas `--legacy-peer-deps` pour masquer un conflit de dépendances. Si l’erreur est liée à l’authentification ou au réseau, utilisez la configuration de packages approuvée par votre organisation. Indiquez l’erreur exacte et les versions de l’environnement d’exécution dans votre demande d’assistance, mais supprimez les jetons et les détails des hôtes privés.

### L’application de quiz ne démarre pas

**Problème:** `npm run serve` échoue

**Solution:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port déjà utilisé

**Problème:** Le port par défaut de l’application de quiz, 5173, est déjà utilisé.

**Solution:** Utilisez l’adresse affichée par Vite, qui peut sélectionner un autre port, ou choisissez explicitement un port libre. Ne mettez pas fin à un processus sans rapport simplement pour libérer un port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Le quiz ne se charge pas ou affiche une page blanche

**Problème:** L’application de quiz se charge, mais affiche une page blanche

**Solution:**

1. Vérifiez les erreurs dans la console du navigateur (F12)
2. Videz le cache et les cookies du navigateur
3. Essayez un autre navigateur
4. Vérifiez que JavaScript est activé
5. Vérifiez si des bloqueurs de publicité interfèrent

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problèmes liés à Git et GitHub

### Git n’est pas reconnu

**Problème:** `git: command not found`

**Solution:**

**Windows:**

- Installez Git depuis [git-scm.com](https://git-scm.com/)
- Redémarrez le terminal après l’installation

**macOS:**

> **Remarque:** Si Homebrew n’est pas installé, suivez les instructions sur [https://brew.sh/](https://brew.sh/) pour commencer par l’installer.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### Échec du clonage

**Problème:** `git clone` échoue en raison d’erreurs d’authentification

**Solution:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Autorisation refusée (publickey)

**Problème:** Échec de l’authentification par clé SSH

**Solution:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Problèmes liés à la documentation Docsify

### Commande Docsify introuvable

**Problème:** `docsify: command not found`

**Solution:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### La documentation ne se charge pas

**Problème:** Docsify se lance, mais le contenu ne se charge pas

**Solution:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Les images ne s’affichent pas

**Problème:** Les images affichent une icône de lien brisé

**Solution:**

1. Vérifiez que les chemins des images sont relatifs
2. Vérifiez que les fichiers image existent dans le dépôt
3. Videz le cache du navigateur
4. Vérifiez que les extensions des fichiers correspondent (la casse est prise en compte sur certains systèmes)

## Problèmes liés aux données et aux fichiers

### Erreurs de fichier introuvable

**Problème:** `FileNotFoundError` lors du chargement des données

**Solution:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### Erreurs de lecture des fichiers CSV

**Problème:** Erreurs lors de la lecture des fichiers CSV

**Solution:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Erreurs de mémoire avec les grands jeux de données

**Problème:** `MemoryError` lors du chargement de fichiers volumineux

**Solution:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Problèmes de performances

### Performances lentes des notebooks

**Problème:** Les notebooks s’exécutent très lentement

**Solution:**

1. **Redémarrez le noyau et effacez la sortie**
   - Kernel → Restart & Clear Output

2. **Fermez les notebooks inutilisés**

3. **Optimisez le code:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Échantillonnez les grands jeux de données:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Le navigateur plante

**Problème:** Le navigateur plante ou ne répond plus

**Solution:**

1. Fermez les onglets inutilisés
2. Videz le cache du navigateur
3. Augmentez la mémoire allouée au navigateur (Chrome : `chrome://settings/system`)
4. Utilisez plutôt JupyterLab :

```bash
pip install jupyterlab
jupyter lab
```

## Obtenir de l’aide supplémentaire

### Avant de demander de l’aide

1. Consultez ce guide de dépannage
2. Recherchez dans [les problèmes GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Consultez [INSTALLATION.md](INSTALLATION.md) et [USAGE.md](USAGE.md)
4. Essayez de rechercher le message d’erreur en ligne

### Comment demander de l’aide

Lorsque vous créez un problème ou demandez de l’aide, indiquez :

1. **Système d’exploitation**: Windows, macOS ou Linux (et la distribution utilisée)
2. **Version de Python**: Exécutez `python --version`
3. **Message d’erreur**: Copiez le message d’erreur complet
4. **Étapes pour reproduire le problème**: Ce que vous avez fait avant l’apparition de l’erreur
5. **Ce que vous avez essayé**: Les solutions que vous avez déjà tentées

**Exemple:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Ressources communautaires

- **Problèmes GitHub**: [Signaler un problème reproductible lié à une leçon ou à un exemple](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Posez vos questions sur les cours ou la configuration dans le canal dédié](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forums de questions-réponses](https://docs.microsoft.com/answers/)

### Documentation associée

- [INSTALLATION.md](INSTALLATION.md) - Instructions d’installation
- [USAGE.md](USAGE.md) - Comment utiliser le programme
- [CONTRIBUTING.md](CONTRIBUTING.md) - Comment contribuer
- [README.md](README.md) - Présentation du projet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->