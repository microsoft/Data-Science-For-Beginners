# Gebruikershandleiding

Deze handleiding bevat voorbeelden en veelgebruikte workflows voor het gebruik van het curriculum Data Science for Beginners.

## Inhoudsopgave

- [Deze cursus gebruiken](#how-to-use-this-curriculum)
- [Werken met lessen](#working-with-lessons)
- [Werken met Jupyter-notebooks](#working-with-jupyter-notebooks)
- [De quizapp gebruiken](#using-the-quiz-application)
- [Veelgebruikte workflows](#common-workflows)
- [Tips voor zelfstandig lerenden](#tips-for-self-learners)
- [Tips voor docenten](#tips-for-teachers)

## Deze cursus gebruiken

Dit curriculum is flexibel opgezet en kan op verschillende manieren worden gebruikt:

- **Zelfstandig leren**: Werk de lessen zelfstandig en in je eigen tempo door
- **Onderwijs in de klas**: Gebruik het als een gestructureerde cursus met begeleiding
- **Studiegroepen**: Leer samen met anderen
- **Workshopvorm**: Intensieve leersessies van korte duur

## Werken met lessen

Elke les heeft een vaste structuur om het leren te bevorderen:

### Lesstructuur

1. **Quiz voorafgaand aan de les**: Test je bestaande kennis
2. **Sketchnote** (Optioneel): visuele samenvatting van de belangrijkste concepten
3. **Video** (Optioneel): aanvullende video-inhoud
4. **Geschreven les**: Belangrijkste concepten en uitleg
5. **Jupyter-notebook**: Praktische programmeeroefeningen
6. **Opdracht**: Oefen met wat je hebt geleerd
7. **Quiz na afloop van de les**: Versterk je begrip

### Voorbeeldworkflow voor een les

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

## Werken met Jupyter-notebooks

### Jupyter starten

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Notebookcellen uitvoeren

1. **Een cel uitvoeren**: Druk op `Shift + Enter` of klik op de knop "Run"
2. **Alle cellen uitvoeren**: Selecteer in JupyterLab "Run" → "Run All Cells"
3. **Kernel opnieuw starten**: Selecteer "Kernel" → "Restart" als je problemen ondervindt

### Voorbeeld: werken met gegevens in een notebook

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

### Je werk opslaan

- Jupyter slaat automatisch regelmatig op
- Handmatig opslaan: druk op `Ctrl + S` (of `Cmd + S` op macOS)
- Je voortgang wordt opgeslagen in het `.ipynb` bestand

## De quizapp gebruiken

### De quizapp lokaal uitvoeren

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Quizzen maken

1. Quizzen voorafgaand aan de les staan bovenaan elke les
2. Quizzen na afloop van de les staan onderaan elke les
3. Elke quiz bevat 3 vragen
4. Quizzen zijn bedoeld om het geleerde te versterken, niet om je kennis volledig te toetsen

### Quiznummering

- Quizzen zijn genummerd van 0 tot en met 39 (40 quizzen in totaal)
- Elke les heeft doorgaans een quiz vooraf en een quiz achteraf
- De URL's van quizzen bevatten het quiznummer: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Veelgebruikte workflows

### Workflow 1: leerroute voor complete beginners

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

### Workflow 2: leren over specifieke onderwerpen

Als je geïnteresseerd bent in een specifiek onderwerp:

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

### Workflow 3: projectmatig leren

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Workflow 4: datawetenschap in de cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Deze leerroute maakt gebruik van klassieke machine learning in Azure ML Studio en de Azure ML
SDK v2. Generatieve AI is een apart, optioneel onderwerp: gebruik
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
als inleiding tot generatieve AI en Microsoft Foundry. Dit is geen
vereiste om deze lessen te voltooien.

## Tips voor zelfstandig lerenden

### Blijf georganiseerd

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Oefen regelmatig

- Reserveer elke dag of week een vast moment
- Voltooi minstens één les per week
- Neem eerdere lessen regelmatig opnieuw door

### Doe mee met de community

- Word lid van het [speciaal hiervoor bedoelde Discord-kanaal](https://aka.ms/foundry/discord)
- Deel je voortgang en stel vragen

### Bouw je eigen projecten

Pas de concepten na het voltooien van de lessen toe op persoonlijke projecten:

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

## Tips voor docenten

### De klas voorbereiden

1. Raadpleeg [for-teachers.md](for-teachers.md) voor gedetailleerde richtlijnen
2. Kies een gedeelde omgeving, zoals Codespaces, en een ondersteunde tool voor opdrachtbeheer. GitHub Classroom is in augustus 2026 uitgefaseerd; zie [for-teachers.md](for-teachers.md).
3. Stel een communicatiekanaal in (Discord, Slack of Teams)

### Lessen plannen

**Voorgesteld schema van 10 weken:**

- **Week 1-2**: Inleiding (Lessen 1-4)
- **Week 3-4**: Werken met gegevens (Lessen 5-8)
- **Week 5-6**: Datavisualisatie (Lessen 9-13)
- **Week 7-8**: Levenscyclus van datawetenschap (Lessen 14-16)
- **Week 9**: Datawetenschap in de cloud (Lessen 17-19)
- **Week 10**: Toepassingen uit de praktijk en eindprojecten (Les 20)

### Docsify uitvoeren voor offline toegang

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Opdrachten beoordelen

- Controleer of de studenten de oefeningen in hun notebooks hebben voltooid
- Controleer het begrip aan de hand van de quizscores
- Beoordeel eindprojecten aan de hand van de principes van de levenscyclus van datawetenschap

### Opdrachten maken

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

## Offline werken

### Bronnen downloaden

De meegeleverde lokale datasets en geïnstalleerde Python-bibliotheken kunnen zonder netwerkverbinding worden gebruikt. De documentatiewebsite laadt nog steeds onderdelen via een CDN, en externe notebooks, video's, quizzen die elders worden gehost en Azure-oefeningen hebben afzonderlijke netwerkvereisten. Test geplande activiteiten voor in de klas vooraf offline in plaats van ervan uit te gaan dat een kloon alle bronnen bevat.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Documentatie lokaal uitvoeren

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Quizapp lokaal uitvoeren

```bash
cd quiz-app
npm run serve
```

## Vertaalde inhoud bekijken

Vertalingen zijn beschikbaar in meer dan 40 talen:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Elke vertaling heeft dezelfde structuur als de Engelse versie.

## Aanvullende bronnen

### Ga verder met curricula van Microsoft

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): verdiep je na de lessen over gegevensvoorbereiding in klassieke regressie, classificatie, clustering en modelevaluatie.
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): ontdek neurale netwerken, computervisie en taalverwerking nadat je de basisworkflow voor gegevens begrijpt.
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): ontwikkel je vaardigheden in HTML, CSS en JavaScript voordat je de interactieve visualisatie uit les 13 uitbreidt.

Dit zijn optionele vervolgstappen, geen vereisten voor elke les. De cloudleerroute in deze cursus blijft gericht op **Azure Machine Learning** voor klassieke ML met tabelgegevens, met de huidige Studio-workflows en SDK v2; de cursus stapt niet over op een ander AI-platform.

### Blijf leren

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Aanvullende leertrajecten
- [Student Hub](https://docs.microsoft.com/learn/student-hub) - Bronnen voor studenten
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Optioneel AI-communityforum, los van het klassieke Azure ML-traject van deze cursus

### Verwante curricula

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## Hulp krijgen

- Raadpleeg [TROUBLESHOOTING.md](TROUBLESHOOTING.md) voor veelvoorkomende problemen
- Zoek in [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Word lid van onze [Discord](https://aka.ms/ds4beginners/discord)
- Raadpleeg [CONTRIBUTING.md](CONTRIBUTING.md) om problemen te melden of bij te dragen

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->