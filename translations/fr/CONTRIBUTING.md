# Contribuer à Data Science for Beginners

Merci de l’intérêt que vous portez au programme Data Science for Beginners! Nous accueillons avec plaisir les contributions de la communauté.

## Table des matières

- [Code de conduite](#code-of-conduct)
- [Comment contribuer ?](#how-can-i-contribute)
- [Pour commencer](#getting-started)
- [Consignes de contribution](#contribution-guidelines)
- [Processus de demande de tirage](#pull-request-process)
- [Consignes de style](#style-guidelines)
- [Contrat de licence de contributeur](#contributor-license-agreement)

## Code de conduite

Ce projet a adopté le [Code de conduite Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Pour en savoir plus, consultez la [FAQ du Code de conduite](https://opensource.microsoft.com/codeofconduct/faq/)
ou contactez [opencode@microsoft.com](mailto:opencode@microsoft.com) pour toute question ou remarque supplémentaire.

## Comment contribuer ?

### Signaler des bogues

Pour toute question sur le cours ou son installation, posez-la dans le
[canal Discord dédié](https://aka.ms/foundry/discord).
Pour signaler un bogue reproductible dans une leçon ou un exemple, vérifiez les
[problèmes](https://github.com/microsoft/Data-Science-For-Beginners/issues) existants afin d’éviter les doublons.
Si vous ne savez pas si le problème est un bogue, posez la question sur Discord et expliquez ce que vous avez essayé.
Lorsque vous créez un rapport de bogue, fournissez autant de détails que possible :

- **Choisissez un titre clair et descriptif**
- **Décrivez précisément les étapes permettant de reproduire le problème**
- **Fournissez des exemples précis** (extraits de code, captures d’écran)
- **Décrivez le comportement observé et celui auquel vous vous attendiez**
- **Indiquez les détails de votre environnement** (système d’exploitation, version de Python, navigateur)

N’incluez pas d’identifiants ni de données privées dans les rapports ou les captures d’écran. Signalez les éventuelles
failles de sécurité en privé, comme indiqué dans [SECURITY.md](SECURITY.md).

### Proposer des améliorations

Les suggestions d’amélioration sont les bienvenues! Lorsque vous proposez des améliorations :

- **Choisissez un titre clair et descriptif**
- **Décrivez en détail l’amélioration proposée**
- **Expliquez en quoi cette amélioration serait utile**
- **Mentionnez les fonctionnalités similaires dans d’autres projets, le cas échéant**

### Contribuer à la documentation

Les améliorations de la documentation sont toujours appréciées :

- **Corrigez les fautes de frappe et les erreurs grammaticales**
- **Améliorez la clarté des explications**
- **Ajoutez la documentation manquante**
- **Mettez à jour les informations obsolètes**
- **Ajoutez des exemples ou des cas d’utilisation**

### Contribuer au code

Nous accueillons les contributions au code, notamment :

- **Nouvelles leçons ou exercices**
- **Corrections de bogues**
- **Améliorations des notebooks existants**
- **Nouveaux jeux de données ou exemples**
- **Améliorations de l’application de quiz**

## Pour commencer

### Prérequis

Avant de contribuer, vérifiez que vous disposez de :

1. Un compte GitHub
2. Git installé sur votre système
3. Python 3.12 ou 3.13 et l’environnement racine `requirements.txt` pour les leçons Python en local
4. Node.js et npm (pour contribuer à l’application de quiz)
5. Une bonne connaissance de la structure du programme

Consultez [INSTALLATION.md](INSTALLATION.md) pour obtenir des instructions détaillées sur l’installation.

### Créer un fork et cloner le dépôt

1. **Créez un fork du dépôt** sur GitHub
2. **Clonez votre fork** en local :
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Ajoutez le dépôt distant en amont**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Créer une branche

Créez une nouvelle branche pour votre travail :

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Conventions de nommage des branches :

- `feature/` - Nouvelles fonctionnalités ou leçons
- `fix/` - Corrections de bogues
- `docs/` - Modifications de la documentation
- `refactor/` - Refactorisation du code

## Consignes de contribution

### Pour le contenu des leçons

Lorsque vous contribuez à des leçons ou que vous en modifiez :

1. **Respectez la structure existante**:
   - README.md avec le contenu de la leçon
   - Notebook Jupyter avec des exercices
   - Devoir (le cas échéant)
   - Lien vers les quiz avant et après la leçon

2. **Incluez les éléments suivants**:
   - Des objectifs pédagogiques clairs
   - Des explications étape par étape
   - Des exemples de code commentés
   - Des exercices pratiques
   - Des liens vers des ressources supplémentaires

3. **Veillez à l’accessibilité**:
   - Employez un langage clair et simple
   - Ajoutez un texte de remplacement aux images
   - Incluez des commentaires dans le code
   - Tenez compte des différents styles d’apprentissage

### Pour les notebooks Jupyter

1. **Effacez toutes les sorties** avant de valider vos modifications :
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Incluez des cellules Markdown** avec des explications

3. **Utilisez une mise en forme cohérente**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testez complètement votre notebook** avant de le soumettre

### Pour le code Python

Respectez les [PEP 8](https://www.python.org/dev/peps/pep-0008/) consignes de style :

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Pour les contributions à l’application de quiz

Lorsque vous modifiez l’application de quiz :

1. **Effectuez des tests en local**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Exécutez le linter**:
   ```bash
   npm run lint
   ```

3. **Vérifiez que la compilation réussit**:
   ```bash
   npm run build
   ```

4. **Respectez le guide de style Vue.js** et les modèles existants

### Pour les traductions

Lorsque vous ajoutez ou mettez à jour des traductions :

1. Respectez la structure du dossier `translations/` du dossier
2. Utilisez le code de langue comme nom de dossier (par ex., `fr` pour le français)
3. Conservez la même structure de fichiers que la version anglaise
4. Mettez à jour les liens des quiz pour inclure le paramètre de langue : `?loc=fr`
5. Testez tous les liens et la mise en forme

## Processus de demande de tirage

### Avant de soumettre

1. **Mettez à jour votre branche** avec les dernières modifications :
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testez vos modifications**:
   - Exécutez tous les notebooks modifiés
   - Testez l’application de quiz si elle a été modifiée
   - Vérifiez que tous les liens fonctionnent
   - Vérifiez l’orthographe et la grammaire

3. **Validez vos modifications**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Rédigez des messages de commit clairs :
   - Employez le présent (« Add feature » plutôt que « Added feature »)
   - Employez l’impératif (« Move cursor to... » plutôt que « Moves cursor to... »)
   - Limitez la première ligne à 72 caractères
   - Faites référence aux problèmes et aux demandes de tirage, le cas échéant

4. **Envoyez vos modifications vers votre fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Créer la demande de tirage

1. Accédez au [dépôt](https://github.com/microsoft/Data-Science-For-Beginners)
2. Cliquez sur « Pull requests » → « New pull request »
3. Cliquez sur « compare across forks »
4. Sélectionnez votre fork et votre branche
5. Cliquez sur « Create pull request »

### Format du titre de la demande de tirage

Utilisez des titres clairs et descriptifs suivant ce format :

```text
[Component] Brief description
```

Exemples :

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Description de la demande de tirage

Incluez les éléments suivants dans la description de votre demande de tirage :

- **Quoi**: Quelles modifications avez-vous apportées ?
- **Pourquoi**: Pourquoi ces modifications sont-elles nécessaires ?
- **Comment**: Comment avez-vous mis en œuvre les modifications ?
- **Tests**: Comment avez-vous testé les modifications ?
- **Captures d’écran**: Ajoutez des captures d’écran pour les modifications visuelles
- **Problèmes associés**: Lien vers les problèmes associés (par ex. « Corrige #123")

### Processus de révision

1. **Les vérifications automatisées** seront exécutées sur votre demande de tirage
2. **Les responsables du projet examineront** votre contribution
3. **Tenez compte des commentaires** en apportant des commits supplémentaires
4. Une fois la demande approuvée, un **responsable du projet fusionnera** votre demande de tirage

### Après la fusion de votre demande de tirage

1. Supprimez votre branche :
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Mettez à jour votre fork :
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Consignes de style

### Markdown

- Utilisez des niveaux de titre cohérents
- Laissez des lignes vides entre les sections
- Utilisez des blocs de code avec des identifiants de langage :
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Ajoutez un texte de remplacement aux images : `![Alt text](image.png)`
- Veillez à ce que les lignes ne soient pas trop longues (environ 80 à 100 caractères)

### Python

- Respectez le guide de style PEP 8
- Utilisez des noms de variables explicites
- Ajoutez des docstrings aux fonctions
- Ajoutez des annotations de type lorsque cela est approprié :
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Respectez les modèles de composants Vue.js 3 existants
- Utilisez la configuration ESLint fournie
- Écrivez des composants modulaires et réutilisables
- Ajoutez des commentaires pour les logiques complexes

### Organisation des fichiers

- Regroupez les fichiers associés
- Utilisez des noms de fichiers descriptifs
- Respectez la structure de répertoires existante
- Ne validez pas de fichiers inutiles (.DS_Store, .pyc, node_modules, etc.)

## Contrat de licence de contributeur

Ce projet accueille les contributions et les suggestions. La plupart des contributions nécessitent que vous
acceptiez un contrat de licence de contributeur (CLA) déclarant que vous êtes en droit de nous accorder
et que vous nous accordez effectivement les droits d’utiliser votre contribution. Pour en savoir plus, consultez
https://cla.microsoft.com.

Lorsque vous soumettez une demande de tirage, un bot CLA déterminera automatiquement si vous devez
fournir un CLA et ajoutera les informations appropriées à la demande de tirage (par ex., étiquette, commentaire). Il vous suffit de suivre les
instructions fournies par le bot. Vous n’aurez à le faire qu’une seule fois dans l’ensemble des dépôts utilisant notre CLA.

## Des questions ?

Pour obtenir de l’aide sur le cours ou son installation, posez votre question dans le
[canal Discord dédié](https://aka.ms/foundry/discord).
Consultez [SUPPORT.md](SUPPORT.md) pour obtenir des guides d’installation et des
instructions pour signaler des bogues reproductibles ou demander des fonctionnalités.

## Merci!

Vos contributions améliorent ce programme pour tout le monde. Merci d’avoir pris le temps de contribuer!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->