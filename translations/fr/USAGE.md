# Guide d’utilisation

Ce guide présente des exemples et des méthodes courantes pour utiliser le programme Data Science for Beginners.

## Table des matières

- [Comment utiliser ce programme](#how-to-use-this-curriculum)
- [Travailler avec les leçons](#working-with-lessons)
- [Travailler avec les notebooks Jupyter](#working-with-jupyter-notebooks)
- [Utiliser l’application de quiz](#using-the-quiz-application)
- [Méthodes de travail courantes](#common-workflows)
- [Conseils pour l’autoformation](#tips-for-self-learners)
- [Conseils aux enseignants](#tips-for-teachers)

## Comment utiliser ce programme

Ce programme est conçu pour être flexible et peut être utilisé de plusieurs façons :

- **Apprentissage à son rythme**: Suivez les leçons de façon autonome, à votre propre rythme
- **Enseignement en classe**: Utilisez-le comme un cours structuré avec un enseignement guidé
- **Groupes d’étude**: Apprenez en collaboration avec vos pairs
- **Format atelier**: Sessions d’apprentissage intensives de courte durée

## Travailler avec les leçons

Chaque leçon suit une structure cohérente afin d’optimiser l’apprentissage :

### Structure d’une leçon

1. **Quiz préalable à la leçon**: Évaluez vos connaissances actuelles
2. **Sketchnote** (Facultatif): résumé visuel des concepts clés
3. **Vidéo** (Facultatif): contenu vidéo complémentaire
4. **Leçon écrite**: Concepts fondamentaux et explications
5. **Notebook Jupyter**: Exercices pratiques de programmation
6. **Devoir**: Mettez en pratique ce que vous avez appris
7. **Quiz de fin de leçon**: Consolidez votre compréhension

### Exemple de déroulement d’une leçon

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Travailler avec les notebooks Jupyter

### Démarrer Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Exécuter les cellules d’un notebook

1. **Exécuter une cellule**: Appuyez sur `Shift + Enter` ou cliquez sur le bouton « Run »
2. **Exécuter toutes les cellules**: Dans JupyterLab, sélectionnez « Run » → « Run All Cells »
3. **Redémarrer le noyau**: Sélectionnez « Kernel » → « Restart » si vous rencontrez des problèmes

### Exemple : travailler avec des données dans un notebook

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Enregistrer votre travail

- Jupyter enregistre automatiquement à intervalles réguliers
- Enregistrer manuellement : appuyez sur `Ctrl + S` (ou `Cmd + S` sur macOS)
- Votre progression est enregistrée dans le fichier `.ipynb` fichier

## Utiliser l’application de quiz

### Exécuter l’application de quiz localement

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Répondre aux quiz

1. Les quiz préalables sont accessibles en haut de chaque leçon
2. Les quiz de fin de leçon sont accessibles au bas de chaque leçon
3. Chaque quiz comporte 3 questions
4. Les quiz sont conçus pour renforcer l’apprentissage, et non pour tout évaluer de manière exhaustive

### Numérotation des quiz

- Les quiz sont numérotés de 0 à 39 (40 quiz au total)
- Chaque leçon comporte généralement un quiz préalable et un quiz final
- Les URL des quiz incluent leur numéro : `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Méthodes de travail courantes

### Méthode 1 : parcours pour débutants complets

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### Méthode 2 : apprentissage par thème

Si un sujet en particulier vous intéresse :

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### Méthode 3 : apprentissage par projet

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Méthode 4 : science des données dans le cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Ce parcours utilise l’apprentissage automatique classique dans Azure ML Studio et le
SDK v2. L’IA générative est un sujet distinct et facultatif : utilisez
[IA générative pour les débutants](https://github.com/microsoft/generative-ai-for-beginners)
pour vous initier à l’IA générative et à Microsoft Foundry. Ce n’est pas un
prérequis pour suivre ces leçons jusqu’au bout.

## Conseils pour l’autoformation

### Restez organisé

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Entraînez-vous régulièrement

- Réservez du temps chaque jour ou chaque semaine
- Suivez au moins une leçon par semaine
- Revoyez régulièrement les leçons précédentes

### Participez à la communauté

- Rejoignez le [canal Discord dédié](https://aka.ms/foundry/discord)
- Partagez vos progrès et posez vos questions

### Créez vos propres projets

Après avoir suivi les leçons, appliquez les concepts à des projets personnels :

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Conseils aux enseignants

### Préparer la classe

1. Consultez [for-teachers.md](for-teachers.md) pour obtenir des conseils détaillés
2. Choisissez un environnement partagé, comme Codespaces, et un outil de gestion des devoirs compatible. GitHub Classroom a été retiré en août 2026 ; consultez [for-teachers.md](for-teachers.md).
3. Établissez un canal de communication (Discord, Slack ou Teams)

### Planification des leçons

**Programme suggéré sur 10 semaines:**

- **Semaines 1 à 2**: Introduction (Leçons 1 à 4)
- **Semaines 3 à 4**: Travailler avec les données (Leçons 5 à 8)
- **Semaines 5 à 6**: Visualisation des données (Leçons 9 à 13)
- **Semaines 7 à 8**: Cycle de vie de la science des données (Leçons 14 à 16)
- **Semaine 9**: Science des données dans le cloud (Leçons 17 à 19)
- **Semaine 10**: Applications concrètes et projets finaux (Leçon 20)

### Exécuter Docsify pour un accès hors ligne

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Évaluation des devoirs

- Vérifiez que les notebooks des élèves contiennent les exercices terminés
- Évaluez leur compréhension à l’aide des résultats aux quiz
- Évaluez les projets finaux selon les principes du cycle de vie de la science des données

### Créer des devoirs

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Travailler hors ligne

### Télécharger les ressources

Les jeux de données locaux fournis et les bibliothèques Python installées peuvent être utilisés sans connexion réseau. Le site de documentation charge toujours des ressources CDN, et les notebooks distants, les vidéos, les quiz hébergés ailleurs et les exercices Azure ont des besoins réseau distincts. Testez à l’avance hors ligne les activités que vous prévoyez pour la classe, au lieu de supposer qu’un clone contient toutes les ressources.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Exécuter la documentation localement

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Exécuter l’application de quiz localement

```bash
cd quiz-app
npm run serve
```

## Accéder au contenu traduit

Des traductions sont disponibles dans plus de 40 langues :

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Chaque traduction conserve la même structure que la version anglaise.

## Ressources supplémentaires

### Poursuivre avec les programmes de formation Microsoft

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): approfondissez la régression classique, la classification, le clustering et l’évaluation des modèles après les leçons sur la préparation des données.
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): découvrez les réseaux de neurones, la vision par ordinateur et le traitement du langage après avoir assimilé les principes fondamentaux du flux de travail lié aux données.
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): acquérez des compétences en HTML, CSS et JavaScript avant d’améliorer la visualisation interactive de la leçon 13.

Ces étapes suivantes sont facultatives et ne sont pas des prérequis pour suivre les leçons. Le parcours cloud de ce cours reste axé sur **Azure Machine Learning** pour le ML classique sur données tabulaires, avec les flux de travail actuels de Studio et le SDK v2 ; il ne passe pas à une autre plateforme d’IA.

### Poursuivre l’apprentissage

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Parcours d’apprentissage supplémentaires
- [Espace étudiant](https://docs.microsoft.com/learn/student-hub) - Ressources pour les étudiants
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Forum communautaire facultatif sur l’IA, distinct du parcours Azure ML classique de ce cours

### Programmes de formation associés

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## Obtenir de l’aide

- Consultez [TROUBLESHOOTING.md](TROUBLESHOOTING.md) pour connaître les problèmes courants
- Recherchez dans [les problèmes GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Rejoignez notre [Discord](https://aka.ms/ds4beginners/discord)
- Consultez [CONTRIBUTING.md](CONTRIBUTING.md) pour signaler des problèmes ou contribuer

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->