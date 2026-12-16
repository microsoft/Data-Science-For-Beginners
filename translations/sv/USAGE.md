# Användarhandbok

Den här guiden innehåller exempel och vanliga arbetsflöden för hur du använder läroplanen Data Science for Beginners.

## Innehållsförteckning

- [Så här använder du läroplanen](#how-to-use-this-curriculum)
- [Arbeta med lektioner](#working-with-lessons)
- [Arbeta med Jupyter-notebook-filer](#working-with-jupyter-notebooks)
- [Använda frågeappen](#using-the-quiz-application)
- [Vanliga arbetsflöden](#common-workflows)
- [Tips för dig som studerar på egen hand](#tips-for-self-learners)
- [Tips för lärare](#tips-for-teachers)

## Så här använder du läroplanen

Läroplanen är utformad för att vara flexibel och kan användas på flera sätt:

- **Studier i egen takt**: Arbeta självständigt med lektionerna i din egen takt
- **Undervisning i klassrum**: Använd som en strukturerad kurs med lärarledd undervisning
- **Studiegrupper**: Lär dig tillsammans med andra
- **Workshopformat**: Intensiva, korta utbildningssessioner

## Arbeta med lektioner

Varje lektion följer en enhetlig struktur för att maximera lärandet:

### Lektionens struktur

1. **Förtest**: Testa dina befintliga kunskaper
2. **Sketchnote** (Valfritt): Visuell sammanfattning av viktiga begrepp
3. **Video** (Valfritt): Kompletterande videoinnehåll
4. **Skriftlig lektion**: Grundläggande begrepp och förklaringar
5. **Jupyter-notebook**: Praktiska kodövningar
6. **Uppgift**: Öva på det du har lärt dig
7. **Eftertest**: Befäst dina kunskaper

### Exempel på arbetsflöde för en lektion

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

## Arbeta med Jupyter-notebook-filer

### Starta Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Köra celler i en notebook

1. **Kör en cell**: Tryck på `Shift + Enter` eller klicka på knappen ”Run”
2. **Kör alla celler**: I JupyterLab väljer du ”Run” → ”Run All Cells”
3. **Starta om kerneln**: Välj ”Kernel” → ”Restart” om du stöter på problem

### Exempel: Arbeta med data i en notebook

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

### Spara ditt arbete

- Jupyter sparar automatiskt med jämna mellanrum
- Spara manuellt: Tryck på `Ctrl + S` (eller `Cmd + S` i macOS)
- Dina framsteg sparas i `.ipynb` filen

## Använda frågeappen

### Köra frågeappen lokalt

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Göra frågetester

1. Länkar till förtest finns högst upp i varje lektion
2. Länkar till eftertest finns längst ned i varje lektion
3. Varje frågetest har tre frågor
4. Frågetesterna är till för att befästa dina kunskaper, inte för att testa allt uttömmande

### Numrering av frågetester

- Frågetesterna är numrerade 0–39 (40 frågetester totalt)
- Varje lektion har vanligtvis ett förtest och ett eftertest
- Frågetesternas URL:er innehåller frågetestets nummer: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Vanliga arbetsflöden

### Arbetsflöde 1: Lärväg för nybörjare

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

### Arbetsflöde 2: Lära sig om ett specifikt ämne

Om du är intresserad av ett specifikt ämne:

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

### Arbetsflöde 3: Projektbaserat lärande

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Arbetsflöde 4: Datavetenskap i molnet

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Det här spåret använder klassisk maskininlärning i Azure ML Studio och Azure ML
SDK v2. Generativ AI är ett separat, valfritt ämne: använd
[Generativ AI för nybörjare](https://github.com/microsoft/generative-ai-for-beginners)
för en introduktion till generativ AI och Microsoft Foundry. Det är inget
förkunskapskrav för att genomföra lektionerna.

## Tips för dig som studerar på egen hand

### Håll ordning

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Öva regelbundet

- Avsätt särskild tid varje dag eller vecka
- Gå igenom minst en lektion per vecka
- Repetera tidigare lektioner med jämna mellanrum

### Engagera dig i gemenskapen

- Gå med i [den särskilda Discord-kanalen](https://aka.ms/foundry/discord)
- Dela dina framsteg och ställ frågor

### Skapa egna projekt

När du har gått igenom lektionerna kan du tillämpa begreppen i egna projekt:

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

## Tips för lärare

### Förberedelser för klassrummet

1. Läs igenom [for-teachers.md](for-teachers.md) för detaljerad vägledning
2. Välj en gemensam miljö, till exempel Codespaces, och ett verktyg för uppgiftshantering som stöds. GitHub Classroom avvecklades i augusti 2026; se [for-teachers.md](for-teachers.md).
3. Skapa en kommunikationskanal (Discord, Slack eller Teams)

### Lektionsplanering

**Förslag på schema för 10 veckor:**

- **Vecka 1–2**: Introduktion (Lektionerna 1–4)
- **Vecka 3–4**: Arbeta med data (Lektionerna 5–8)
- **Vecka 5–6**: Datavisualisering (Lektionerna 9–13)
- **Vecka 7–8**: Datavetenskapens livscykel (Lektionerna 14–16)
- **Vecka 9**: Datavetenskap i molnet (Lektionerna 17–19)
- **Vecka 10**: Tillämpningar i verkligheten och slutprojekt (Lektion 20)

### Köra Docsify utan internetanslutning

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Bedömning av uppgifter

- Granska elevernas notebook-filer för att se om övningarna är genomförda
- Kontrollera förståelsen med hjälp av resultaten på frågetesterna
- Utvärdera slutprojekten utifrån principerna för datavetenskapens livscykel

### Skapa uppgifter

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

## Arbeta offline

### Hämta resurser

De medföljande lokala datamängderna och installerade Python-biblioteken kan användas utan nätverksanslutning. Dokumentationswebbplatsen hämtar fortfarande resurser från CDN, och fjärrbaserade notebook-filer, videor, frågetester som finns någon annanstans och Azure-övningar har separata nätverkskrav. Testa planerade klassrumsaktiviteter offline i förväg i stället för att anta att en klon innehåller alla resurser.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Köra dokumentationen lokalt

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Köra frågeappen lokalt

```bash
cd quiz-app
npm run serve
```

## Komma åt översatt innehåll

Översättningar finns på över 40 språk:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Varje översättning har samma struktur som den engelska versionen.

## Ytterligare resurser

### Fortsätt med Microsofts läroplaner

- [Maskininlärning för nybörjare](https://github.com/microsoft/ML-For-Beginners): fördjupa dig i klassisk regression, klassificering, klustring och modellutvärdering efter lektionerna om dataförberedelse.
- [AI för nybörjare](https://github.com/microsoft/AI-For-Beginners): utforska neurala nätverk, datorseende och språkbehandling när du har förstått det grundläggande arbetsflödet för data.
- [Webbutveckling för nybörjare](https://github.com/microsoft/Web-Dev-For-Beginners): utveckla dina kunskaper i HTML, CSS och JavaScript innan du vidareutvecklar den interaktiva visualiseringen i lektion 13.

Det här är valfria nästa steg, inte förkunskapskrav för alla lektioner. Molnspåret i den här kursen fortsätter att använda **Azure Machine Learning** för klassisk ML med tabelldata, med aktuella Studio-arbetsflöden och SDK v2; det byter inte till någon annan AI-plattform.

### Fortsätt lära dig

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Ytterligare lärvägar
- [Studenthubben](https://docs.microsoft.com/learn/student-hub) - Resurser för studenter
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Valfritt AI-forum, separat från kursens spår för klassisk Azure ML

### Relaterade läroplaner

- [AI för nybörjare](https://aka.ms/ai-beginners)
- [ML för nybörjare](https://aka.ms/ml-beginners)
- [Webbutveckling för nybörjare](https://aka.ms/webdev-beginners)
- [Generativ AI för nybörjare](https://aka.ms/genai-beginners)

## Få hjälp

- Läs [TROUBLESHOOTING.md](TROUBLESHOOTING.md) om vanliga problem
- Sök i [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Gå med i vår [Discord](https://aka.ms/ds4beginners/discord)
- Läs igenom [CONTRIBUTING.md](CONTRIBUTING.md) om du vill rapportera problem eller bidra

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->