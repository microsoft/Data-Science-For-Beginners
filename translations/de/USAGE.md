# Nutzungshandbuch

Dieser Leitfaden enthält Beispiele und gängige Arbeitsabläufe für die Verwendung des Lehrplans „Data Science for Beginners“.

## Inhaltsverzeichnis

- [Diesen Lehrplan verwenden](#how-to-use-this-curriculum)
- [Mit Lektionen arbeiten](#working-with-lessons)
- [Mit Jupyter-Notebooks arbeiten](#working-with-jupyter-notebooks)
- [Die Quiz-App verwenden](#using-the-quiz-application)
- [Gängige Arbeitsabläufe](#common-workflows)
- [Tipps für Selbstlernende](#tips-for-self-learners)
- [Tipps für Lehrkräfte](#tips-for-teachers)

## Diesen Lehrplan verwenden

Dieser Lehrplan ist flexibel gestaltet und kann auf verschiedene Arten genutzt werden:

- **Selbstgesteuertes Lernen**: Bearbeiten Sie die Lektionen selbstständig und in Ihrem eigenen Tempo
- **Unterricht im Klassenraum**: Verwenden Sie den Lehrplan als strukturierten Kurs mit angeleiteter Lernbegleitung
- **Lerngruppen**: Lernen Sie gemeinsam mit anderen
- **Workshop-Format**: Intensive Lerneinheiten über einen kurzen Zeitraum

## Mit Lektionen arbeiten

Jede Lektion folgt einem einheitlichen Aufbau, um den Lernerfolg zu maximieren:

### Aufbau einer Lektion

1. **Quiz vor der Lektion**: Überprüfen Sie Ihr Vorwissen
2. **Sketchnote** (Optional): Visuelle Zusammenfassung der wichtigsten Konzepte
3. **Video** (Optional): ergänzende Videoinhalte
4. **Schriftliche Lektion**: Grundlegende Konzepte und Erklärungen
5. **Jupyter-Notebook**: Praktische Programmierübungen
6. **Aufgabe**: Wenden Sie das Gelernte an
7. **Quiz nach der Lektion**: Festigen Sie Ihr Verständnis

### Beispielablauf für eine Lektion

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

## Mit Jupyter-Notebooks arbeiten

### Jupyter starten

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Notebook-Zellen ausführen

1. **Eine Zelle ausführen**: Drücken Sie `Shift + Enter` oder klicken Sie auf die Schaltfläche „Run“
2. **Alle Zellen ausführen**: Wählen Sie in JupyterLab „Run“ → „Run All Cells“
3. **Kernel neu starten**: Wählen Sie bei Problemen „Kernel“ → „Restart“

### Beispiel: Mit Daten in einem Notebook arbeiten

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

### Ihre Arbeit speichern

- Jupyter speichert automatisch in regelmäßigen Abständen
- Manuell speichern: Drücken Sie `Ctrl + S` (oder `Cmd + S` unter macOS)
- Ihr Fortschritt wird in der `.ipynb` Datei gespeichert

## Die Quiz-App verwenden

### Die Quiz-App lokal ausführen

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### An Quizzen teilnehmen

1. Quizze vor der Lektion sind am Anfang jeder Lektion verlinkt
2. Quizze nach der Lektion sind am Ende jeder Lektion verlinkt
3. Jedes Quiz enthält 3 Fragen
4. Quizze sollen das Lernen festigen und nicht umfassend prüfen

### Quiz-Nummerierung

- Die Quizze sind von 0 bis 39 nummeriert (Insgesamt 40 Quizze)
- Zu jeder Lektion gibt es normalerweise ein Quiz davor und danach
- Die Quiz-URLs enthalten die Quiznummer: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Gängige Arbeitsabläufe

### Arbeitsablauf 1: Für absolute Anfänger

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

### Arbeitsablauf 2: Themenbezogenes Lernen

Wenn Sie sich für ein bestimmtes Thema interessieren:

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

### Arbeitsablauf 3: Projektbasiertes Lernen

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Arbeitsablauf 4: Cloudbasierte Data Science

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Dieser Lernpfad verwendet klassisches maschinelles Lernen in Azure ML Studio und das Azure ML
SDK v2. Generative KI ist ein separates, optionales Thema: Nutzen Sie
[Generative KI für Einsteiger](https://github.com/microsoft/generative-ai-for-beginners)
als Einführung in generative KI und Microsoft Foundry. Sie ist keine
Voraussetzung für den Abschluss dieser Lektionen.

## Tipps für Selbstlernende

### Behalten Sie den Überblick

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Üben Sie regelmäßig

- Nehmen Sie sich jeden Tag oder jede Woche feste Lernzeit
- Schließen Sie mindestens eine Lektion pro Woche ab
- Wiederholen Sie frühere Lektionen regelmäßig

### Tauschen Sie sich mit der Community aus

- Treten Sie dem [eigens dafür eingerichteten Discord-Kanal bei](https://aka.ms/foundry/discord)
- Teilen Sie Ihre Fortschritte und stellen Sie Fragen

### Entwickeln Sie eigene Projekte

Wenden Sie die Konzepte nach Abschluss der Lektionen in eigenen Projekten an:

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

## Tipps für Lehrkräfte

### Unterricht vorbereiten

1. Lesen Sie [for-teachers.md](for-teachers.md) mit ausführlichen Anleitungen
2. Wählen Sie eine gemeinsame Umgebung wie Codespaces und ein unterstütztes Tool zur Aufgabenverwaltung. GitHub Classroom wurde im August 2026 eingestellt; siehe [for-teachers.md](for-teachers.md).
3. Richten Sie einen Kommunikationskanal ein (Discord, Slack oder Teams)

### Lektionsplanung

**Vorgeschlagener Zeitplan für 10 Wochen:**

- **Woche 1–2**: Einführung (Lektionen 1–4)
- **Woche 3–4**: Arbeiten mit Daten (Lektionen 5–8)
- **Woche 5–6**: Datenvisualisierung (Lektionen 9–13)
- **Woche 7–8**: Data-Science-Lebenszyklus (Lektionen 14–16)
- **Woche 9**: Cloudbasierte Data Science (Lektionen 17–19)
- **Woche 10**: Anwendungen aus der Praxis und Abschlussprojekte (Lektion 20)

### Docsify für den Offlinezugriff ausführen

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Aufgaben bewerten

- Prüfen Sie, ob die Studierenden die Übungen in ihren Notebooks abgeschlossen haben
- Überprüfen Sie das Verständnis anhand der Quiz-Ergebnisse
- Bewerten Sie Abschlussprojekte anhand der Prinzipien des Data-Science-Lebenszyklus

### Aufgaben erstellen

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

## Offline arbeiten

### Ressourcen herunterladen

Die mitgelieferten lokalen Datensätze und installierten Python-Bibliotheken können ohne Netzwerkverbindung verwendet werden. Die Dokumentationswebsite lädt weiterhin CDN-Ressourcen; für externe Notebooks, Videos, andernorts gehostete Quizze und Azure-Übungen gelten eigene Netzwerkanforderungen. Testen Sie Ihre geplanten Unterrichtsaktivitäten vorab offline, statt davon auszugehen, dass ein Klon alle Ressourcen enthält.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Dokumentation lokal ausführen

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Quiz-App lokal ausführen

```bash
cd quiz-app
npm run serve
```

## Übersetzte Inhalte aufrufen

Übersetzungen sind in über 40 Sprachen verfügbar:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Jede Übersetzung hat denselben Aufbau wie die englische Version.

## Weitere Ressourcen

### Mit Microsoft-Lehrplänen weitermachen

- [Machine Learning für Einsteiger](https://github.com/microsoft/ML-For-Beginners): Vertiefen Sie klassisches Regressions- und Klassifikationslernen, Clustering und Modellbewertung nach den Lektionen zur Datenaufbereitung.
- [KI für Einsteiger](https://github.com/microsoft/AI-For-Beginners): Lernen Sie neuronale Netze, Computer Vision und Sprachverarbeitung kennen, nachdem Sie den grundlegenden Datenworkflow verstanden haben.
- [Webentwicklung für Einsteiger](https://github.com/microsoft/Web-Dev-For-Beginners): Bauen Sie Ihre Kenntnisse in HTML, CSS und JavaScript aus, bevor Sie die interaktive Visualisierung aus Lektion 13 erweitern.

Dies sind optionale nächste Schritte und keine Voraussetzung für jede Lektion. Der Cloud-Lernpfad dieses Kurses basiert weiterhin auf **Azure Machine Learning** für klassisches tabellarisches maschinelles Lernen mit aktuellen Studio-Workflows und SDK v2; er wechselt nicht zu einer anderen KI-Plattform.

### Weiterlernen

- [Microsoft Learn](https://docs.microsoft.com/learn/) – zusätzliche Lernpfade
- [Student Hub](https://docs.microsoft.com/learn/student-hub) – Ressourcen für Studierende
- [Microsoft Foundry](https://aka.ms/foundry/forum) – optionales KI-Communityforum, unabhängig vom klassischen Azure-ML-Lernpfad dieses Kurses

### Verwandte Lehrpläne

- [KI für Einsteiger](https://aka.ms/ai-beginners)
- [ML für Einsteiger](https://aka.ms/ml-beginners)
- [Webentwicklung für Einsteiger](https://aka.ms/webdev-beginners)
- [Generative KI für Einsteiger](https://aka.ms/genai-beginners)

## Hilfe erhalten

- Lesen Sie [TROUBLESHOOTING.md](TROUBLESHOOTING.md) zu häufigen Problemen
- Durchsuchen Sie [GitHub-Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Treten Sie unserem [Discord bei](https://aka.ms/ds4beginners/discord)
- Lesen Sie [CONTRIBUTING.md](CONTRIBUTING.md) um Probleme zu melden oder Beiträge zu leisten

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->