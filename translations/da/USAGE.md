# Brugervejledning

Denne vejledning indeholder eksempler og almindelige arbejdsgange til brug af pensummet Data Science for Beginners.

## Indholdsfortegnelse

- [Sådan bruger du dette pensum](#how-to-use-this-curriculum)
- [Arbejde med lektioner](#working-with-lessons)
- [Arbejde med Jupyter-notesbøger](#working-with-jupyter-notebooks)
- [Brug af quizprogrammet](#using-the-quiz-application)
- [Almindelige arbejdsgange](#common-workflows)
- [Tips til selvstuderende](#tips-for-self-learners)
- [Tips til undervisere](#tips-for-teachers)

## Sådan bruger du dette pensum

Dette pensum er fleksibelt og kan bruges på flere måder:

- **Selvstudium**: Gennemgå lektionerne selvstændigt i dit eget tempo
- **Undervisning i klasseværelset**: Brug det som et struktureret kursus med vejledning
- **Studiegrupper**: Lær sammen med andre
- **Workshopformat**: Intensive læringsforløb over kort tid

## Arbejde med lektioner

Hver lektion følger en ensartet struktur for at maksimere læringen:

### Lektionens opbygning

1. **Quiz før lektionen**: Test din eksisterende viden
2. **Sketchnote** (Valgfrit): Visuel opsummering af centrale begreber
3. **Video** (Valgfrit): Supplerende videoindhold
4. **Skriftlig lektion**: Centrale begreber og forklaringer
5. **Jupyter-notesbog**: Praktiske kodningsøvelser
6. **Opgave**: Øv det, du har lært
7. **Quiz efter lektionen**: Styrk din forståelse

### Eksempel på arbejdsgang for en lektion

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

## Arbejde med Jupyter-notesbøger

### Start Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Kør celler i notesbogen

1. **Kør en celle**: Tryk på `Shift + Enter` eller klik på knappen "Kør"
2. **Kør alle celler**: I JupyterLab skal du vælge "Kør" → "Kør alle celler"
3. **Genstart kernen**: Vælg "Kernel" → "Genstart", hvis du støder på problemer

### Eksempel: Arbejde med data i en notesbog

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

### Gem dit arbejde

- Jupyter gemmer automatisk med jævne mellemrum
- Gem manuelt: Tryk på `Ctrl + S` (eller `Cmd + S` på macOS)
- Dit arbejde gemmes i `.ipynb` filen

## Brug af quizprogrammet

### Kør quizprogrammet lokalt

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Tag quizzer

1. Quizzer før lektionen er linket øverst i hver lektion
2. Quizzer efter lektionen er linket nederst i hver lektion
3. Hver quiz har 3 spørgsmål
4. Quizzerne skal styrke læringen, ikke teste dig udtømmende

### Nummerering af quizzer

- Quizzerne er nummereret fra 0 til 39 (40 quizzer i alt)
- Hver lektion har typisk en quiz før og efter lektionen
- Quiz-URL'er indeholder quiznummeret: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Almindelige arbejdsgange

### Arbejdsgang 1: Forløb for komplette begyndere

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

### Arbejdsgang 2: Læring inden for et bestemt emne

Hvis du er interesseret i et bestemt emne:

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

### Arbejdsgang 3: Projektbaseret læring

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Arbejdsgang 4: Datavidenskab i skyen

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Dette forløb bruger klassisk maskinlæring i Azure ML Studio og Azure ML
SDK v2. Generativ AI er et separat, valgfrit emne: brug
[Generativ AI for begyndere](https://github.com/microsoft/generative-ai-for-beginners)
for en introduktion til generativ AI og Microsoft Foundry. Det er ikke en
forudsætning for at gennemføre disse lektioner.

## Tips til selvstuderende

### Hold styr på tingene

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Øv dig regelmæssigt

- Afsæt tid hver dag eller uge
- Gennemfør mindst én lektion om ugen
- Gennemgå tidligere lektioner med jævne mellemrum

### Deltag i fællesskabet

- Bliv medlem af den [dedikerede Discord-kanal](https://aka.ms/foundry/discord)
- Del dine fremskridt, og stil spørgsmål

### Lav dine egne projekter

Når du har gennemført lektionerne, kan du anvende begreberne i dine egne projekter:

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

## Tips til undervisere

### Opsætning af undervisningen

1. Gennemgå [for-teachers.md](for-teachers.md) for detaljeret vejledning
2. Vælg et delt miljø, f.eks. Codespaces, og et understøttet værktøj til opgavestyring. GitHub Classroom blev udfaset i august 2026; se [for-teachers.md](for-teachers.md).
3. Opret en kommunikationskanal (Discord, Slack eller Teams)

### Lektionsplanlægning

**Forslag til en plan over 10 uger:**

- **Uge 1-2**: Introduktion (Lektion 1-4)
- **Uge 3-4**: Arbejde med data (Lektion 5-8)
- **Uge 5-6**: Datavisualisering (Lektion 9-13)
- **Uge 7-8**: Datavidenskabens livscyklus (Lektion 14-16)
- **Uge 9**: Datavidenskab i skyen (Lektion 17-19)
- **Uge 10**: Anvendelser i den virkelige verden og afsluttende projekter (Lektion 20)

### Kør Docsify uden internetadgang

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Bedømmelse af opgaver

- Gennemgå de studerendes notesbøger for at se, om øvelserne er gennemført
- Kontrollér forståelsen ved hjælp af quizresultater
- Bedøm afsluttende projekter ud fra principperne for datavidenskabens livscyklus

### Oprettelse af opgaver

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

## Arbejde offline

### Download ressourcer

De medfølgende lokale datasæt og installerede Python-biblioteker kan bruges uden netværksforbindelse. Dokumentationswebstedet indlæser stadig CDN-ressourcer, og eksterne notesbøger, videoer, quizzer, der hostes andre steder, samt Azure-øvelser har separate netværkskrav. Afprøv dine planlagte aktiviteter offline på forhånd i stedet for at antage, at en klon indeholder alle ressourcer.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Kør dokumentationen lokalt

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Kør quizprogrammet lokalt

```bash
cd quiz-app
npm run serve
```

## Adgang til oversat indhold

Oversættelser findes på mere end 40 sprog:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Hver oversættelse har samme struktur som den engelske version.

## Yderligere ressourcer

### Fortsæt med Microsofts pensummer

- [Maskinlæring for begyndere](https://github.com/microsoft/ML-For-Beginners): gå mere i dybden med klassisk regression, klassifikation, klyngedannelse og modelevaluering efter lektionerne om dataforberedelse.
- [AI for begyndere](https://github.com/microsoft/AI-For-Beginners): udforsk neurale netværk, computersyn og sprogbehandling, når du har forstået det grundlæggende dataforløb.
- [Webudvikling for begyndere](https://github.com/microsoft/Web-Dev-For-Beginners): opbyg færdigheder i HTML, CSS og JavaScript, før du videreudvikler den interaktive visualisering i lektion 13.

Dette er valgfrie næste skridt, ikke forudsætninger for alle lektioner. Cloud-forløbet på dette kursus bruger fortsat **Azure Machine Learning** til klassisk tabulær maskinlæring med aktuelle Studio-arbejdsgange og SDK v2; det skifter ikke til en anden AI-platform.

### Fortsæt med at lære

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Yderligere læringsforløb
- [Studenterhub](https://docs.microsoft.com/learn/student-hub) - Ressourcer til studerende
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Valgfrit AI-fællesskabsforum, adskilt fra kursets klassiske Azure ML-forløb

### Relaterede pensummer

- [AI for begyndere](https://aka.ms/ai-beginners)
- [ML for begyndere](https://aka.ms/ml-beginners)
- [Webudvikling for begyndere](https://aka.ms/webdev-beginners)
- [Generativ AI for begyndere](https://aka.ms/genai-beginners)

## Få hjælp

- Se [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for almindelige problemer
- Søg i [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Deltag i vores [Discord](https://aka.ms/ds4beginners/discord)
- Se [CONTRIBUTING.md](CONTRIBUTING.md) for at indberette problemer eller bidrage

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->