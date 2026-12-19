# Exemples de science des données pour débutants

Bienvenue dans le répertoire des exemples! Cette collection d’exemples simples et bien commentés est conçue pour vous aider à vous lancer dans la science des données, même si vous êtes complètement débutant.

## 📚 Ce que vous trouverez ici

Chaque exemple est autonome et comprend :

- **Des commentaires clairs** qui expliquent chaque étape
- **Du code simple et lisible** qui présente un concept à la fois
- **Un contexte concret** pour vous aider à comprendre quand et pourquoi utiliser ces techniques
- **Le résultat attendu** pour que vous sachiez à quoi vous attendre

## 🚀 Pour commencer

### Prérequis

Avant d’exécuter ces exemples, assurez-vous de disposer de :

- L’environnement décrit dans le [Guide d’installation](../INSTALLATION.md): CPython 3.13.5 constitue la version de référence reproductible pour l’apprentissage ; Python 3.12 et les versions correctives 3.13 maintenues sont également prises en charge. Lisez l’avertissement de sécurité du guide avant de choisir l’ancienne version corrective exacte.
- Une compréhension de base de l’exécution des scripts Python

### Installer les bibliothèques requises

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Exécuter les exemples

Les scripts localisent les jeux de données fournis par rapport à leurs propres fichiers ; ils fonctionnent donc depuis la racine du dépôt ainsi que depuis `examples`. Par exemple :

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

L’exemple 05 s’interrompt après avoir présenté ses questions. Utilisez `--no-pause` pour une exécution sans intervention. Les exemples 04 et 05 créent respectivement quatre graphiques sur le miel et deux graphiques sur les oiseaux ; sans `--output-dir`, les images sont enregistrées dans le répertoire courant. Ne validez pas les graphiques générés. Sur une machine sans interface graphique, définissez `MPLBACKEND=Agg` dans votre shell avant l’exécution.

Résultats attendus : l’exemple 01 affiche une moyenne de **87.60** et le meilleur score de Diana est de **95**; l’exemple 02 charge **443 lignes et 13 colonnes**; l’exemple 03 identifie **ND** avec **33 120 000 livres** en 2012. L’exemple 05 identifie le cygne tuberculé comme l’oiseau le plus lourd et le pygargue à tête blanche comme celui dont l’envergure est la plus grande dans les données fournies. Il s’agit de résultats historiques issus des jeux de données, et non d’estimations actuelles de population ou de production.

Exécutez `python -m unittest discover -s scripts -p "test_examples.py"` depuis la racine du dépôt pour vérifier les scripts, les répertoires de travail, la sortie redirigée et les fichiers PNG générés.

## 📖 Présentation des exemples

### 1. Hello World — version science des données

**Fichier:** `01_hello_world_data_science.py`

Votre premier programme de science des données! Découvrez comment :

- Charger un jeu de données simple
- Afficher des informations de base sur vos données
- Afficher votre premier résultat de science des données

Idéal pour les grands débutants qui souhaitent voir leur premier programme de science des données en action.

---

### 2. Charger et explorer des données

**Fichier:** `02_loading_data.py`

Découvrez les bases du travail avec les données :

- Lire des données à partir de fichiers CSV
- Afficher les premières lignes de votre jeu de données
- Obtenir des statistiques de base sur vos données
- Comprendre les types de données

C’est souvent la première étape de tout projet de science des données!

---

### 3. Analyse de données simple

**Fichier:** `03_simple_analysis.py`

Effectuez votre première analyse de données :

- Calculer des statistiques de base (moyenne, médiane, mode)
- Trouver les valeurs maximales et minimales
- Compter les occurrences de valeurs
- Filtrer les données selon des conditions

Découvrez comment répondre à des questions simples sur vos données.

---

### 4. Bases de la visualisation des données

**Fichier:** `04_basic_visualization.py`

Créez vos premières visualisations :

- Créer un graphique à barres simple
- Créer un graphique linéaire
- Générer un diagramme circulaire
- Enregistrer vos visualisations sous forme d’images

Apprenez à communiquer visuellement vos résultats!

---

### 5. Travailler avec des données réelles

**Fichier:** `05_real_world_example.py`

Mettez tout en pratique avec un exemple complet :

- Charger des données réelles depuis le dépôt
- Examiner les données manquantes et expliquer les choix de nettoyage appropriés
- Effectuer une analyse
- Créer des visualisations pertinentes
- Tirer des conclusions

Cet exemple vous présente un processus complet, du début à la fin.

---

## 🎯 Comment utiliser ces exemples

1. **Commencez par le début**: Les exemples sont numérotés par ordre de difficulté. Commencez par `01_hello_world_data_science.py` puis poursuivez dans l’ordre.

2. **Lisez les commentaires**: Chaque fichier contient des commentaires détaillés qui expliquent ce que fait le code et pourquoi. Lisez-les attentivement!

3. **Faites des expériences**: Essayez de modifier le code. Que se passe-t-il si vous changez une valeur ? Faites des erreurs et corrigez-les : c’est ainsi que l’on apprend!

4. **Exécutez le code**: Exécutez chaque exemple et observez le résultat. Comparez-le à ce que vous attendiez.

5. **Allez plus loin**: Une fois que vous avez compris un exemple, essayez de le développer en y ajoutant vos propres idées.

## 💡 Conseils pour les débutants

- **Ne vous précipitez pas**: Prenez le temps de comprendre chaque exemple avant de passer au suivant
- **Saisissez le code vous-même**: Ne vous contentez pas de copier-coller. Saisir le code vous aide à apprendre et à mémoriser
- **Recherchez les concepts que vous ne connaissez pas**: Si vous voyez quelque chose que vous ne comprenez pas, faites une recherche en ligne ou consultez les leçons principales
- **Posez des questions**: Rejoignez le [canal Discord dédié](https://aka.ms/foundry/discord) si vous avez besoin d’aide
- **Entraînez-vous régulièrement**: Essayez de coder un peu chaque jour plutôt que de longues séances une fois par semaine

## 🔗 Étapes suivantes

Après avoir terminé ces exemples, vous êtes prêt à :

- Suivre les leçons du programme principal
- Essayer les exercices de chaque dossier de leçons
- Explorer les notebooks Jupyter pour approfondir vos connaissances
- Créer vos propres projets de science des données

## 📚 Ressources supplémentaires

- [Programme principal](../README.md) - Le cours complet en 20 leçons
- [Pour les enseignants](../for-teachers.md) - Utiliser ce programme dans votre classe
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Ressources d’apprentissage en ligne gratuites
- [Documentation Python](https://docs.python.org/3/) - Référence officielle de Python

## 🤝 Contribuer

Vous avez trouvé un bogue ou une idée pour un nouvel exemple ? Vos contributions sont les bienvenues! Veuillez consulter notre [Guide de contribution](../CONTRIBUTING.md).

---

**Bon apprentissage! 🎉**

N’oubliez pas : tous les experts ont été débutants un jour. Avancez étape par étape et n’ayez pas peur de faire des erreurs : elles font partie de l’apprentissage.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->