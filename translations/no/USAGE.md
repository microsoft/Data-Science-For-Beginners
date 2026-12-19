# Bruksveiledning

Denne veiledningen gir eksempler og vanlige arbeidsflyter for bruk av læreplanen Data Science for Beginners.

## Innholdsfortegnelse

- [Slik bruker du denne læreplanen](#how-to-use-this-curriculum)
- [Arbeid med leksjoner](#working-with-lessons)
- [Arbeid med Jupyter-notatblokker](#working-with-jupyter-notebooks)
- [Bruke spørreoppgaveappen](#using-the-quiz-application)
- [Vanlige arbeidsflyter](#common-workflows)
- [Tips for selvstudium](#tips-for-self-learners)
- [Tips for lærere](#tips-for-teachers)

## Slik bruker du denne læreplanen

Denne læreplanen er fleksibel og kan brukes på flere måter:

- **Læring i eget tempo**: Gå gjennom leksjonene på egen hånd og i ditt eget tempo
- **Undervisning i klasserom**: Bruk den som et strukturert kurs med veiledet undervisning
- **Studiegrupper**: Lær sammen med andre
- **Workshopformat**: Intensive læringsøkter over kort tid

## Arbeid med leksjoner

Hver leksjon følger en fast struktur for å fremme læring:

### Leksjonsstruktur

1. **Spørreoppgave før leksjonen**: Test kunnskapene du allerede har
2. **Sketchnote** (Valgfritt): Visuell oppsummering av viktige konsepter
3. **Video** (Valgfritt): Supplerende videoinnhold
4. **Skriftlig leksjon**: Grunnleggende konsepter og forklaringer
5. **Jupyter-notatblokk**: Praktiske kodeøvelser
6. **Oppgave**: Øv på det du har lært
7. **Spørreoppgave etter leksjonen**: Styrk forståelsen din

### Eksempel på arbeidsflyt for en leksjon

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

## Arbeid med Jupyter-notatblokker

### Starte Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Kjøre celler i notatblokken

1. **Kjør en celle**: Trykk på `Shift + Enter` eller klikk på «Run»-knappen
2. **Kjør alle celler**: I JupyterLab velger du «Run» → «Run All Cells»
3. **Start kjernen på nytt**: Velg «Kernel» → «Restart» hvis du får problemer

### Eksempel: Arbeid med data i en notatblokk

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

### Lagre arbeidet ditt

- Jupyter lagrer automatisk med jevne mellomrom
- Lagre manuelt: Trykk på `Ctrl + S` (eller `Cmd + S` på macOS)
- Fremdriften din lagres i `.ipynb` filen

## Bruke spørreoppgaveappen

### Kjøre spørreoppgaveappen lokalt

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Ta spørreoppgaver

1. Spørreoppgaver før leksjonen er lenket øverst i hver leksjon
2. Spørreoppgaver etter leksjonen er lenket nederst i hver leksjon
3. Hver spørreoppgave har 3 spørsmål
4. Spørreoppgavene er laget for å styrke læringen, ikke for å teste alt

### Nummerering av spørreoppgaver

- Spørreoppgavene er nummerert fra 0 til 39 (40 spørreoppgaver totalt)
- Hver leksjon har vanligvis en spørreoppgave før og etter leksjonen
- Nettadressene til spørreoppgavene inneholder nummeret: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Vanlige arbeidsflyter

### Arbeidsflyt 1: Læringsløp for nybegynnere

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

### Arbeidsflyt 2: Læring om bestemte emner

Hvis du er interessert i et bestemt emne:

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

### Arbeidsflyt 3: Prosjektbasert læring

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Arbeidsflyt 4: Datavitenskap i skyen

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Dette læringsløpet bruker klassisk maskinlæring i Azure ML Studio og Azure ML
SDK v2. Generativ KI er et separat, valgfritt emne: bruk
[Generativ KI for nybegynnere](https://github.com/microsoft/generative-ai-for-beginners)
for en introduksjon til generativ KI og Microsoft Foundry. Det er ikke en
forutsetning for å fullføre disse leksjonene.

## Tips for selvstudium

### Hold orden

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Øv regelmessig

- Sett av faste tider hver dag eller uke
- Fullfør minst én leksjon i uken
- Gå gjennom tidligere leksjoner med jevne mellomrom

### Delta i fellesskapet

- Bli med i [den dedikerte Discord-kanalen](https://aka.ms/foundry/discord)
- Del fremgangen din og still spørsmål

### Lag dine egne prosjekter

Når du har fullført leksjonene, kan du bruke konseptene i egne prosjekter:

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

## Tips for lærere

### Oppsett av klasserommet

1. Se gjennom [for-teachers.md](for-teachers.md) for detaljert veiledning
2. Velg et delt miljø, for eksempel Codespaces, og et verktøy for oppgavehåndtering som støttes. GitHub Classroom ble avviklet i august 2026; se [for-teachers.md](for-teachers.md).
3. Opprett en kommunikasjonskanal (Discord, Slack eller Teams)

### Planlegging av leksjoner

**Forslag til en 10-ukers plan:**

- **Uke 1–2**: Introduksjon (Leksjon 1–4)
- **Uke 3–4**: Arbeid med data (Leksjon 5–8)
- **Uke 5–6**: Datavisualisering (Leksjon 9–13)
- **Uke 7–8**: Livssyklusen for datavitenskap (Leksjon 14–16)
- **Uke 9**: Datavitenskap i skyen (Leksjon 17–19)
- **Uke 10**: Praktiske anvendelser og avsluttende prosjekter (Leksjon 20)

### Kjøre Docsify uten nett

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Vurdering av oppgaver

- Se gjennom studentenes notatblokker for å kontrollere at øvelsene er fullført
- Kontroller forståelsen ved hjelp av resultatene fra spørreoppgavene
- Vurder avsluttende prosjekter ved hjelp av prinsippene for livssyklusen i datavitenskap

### Opprette oppgaver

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

## Arbeid uten nett

### Last ned ressurser

De medfølgende lokale datasettene og installerte Python-bibliotekene kan brukes uten nettverkstilkobling. Dokumentasjonsnettstedet laster fortsatt inn ressurser fra CDN, og eksterne notatblokker, videoer, spørreoppgaver som ligger på andre nettsteder, og Azure-øvelser har egne nettverkskrav. Test planlagte aktiviteter i klasserommet uten nett på forhånd, i stedet for å anta at en klone inneholder alle ressursene.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Kjør dokumentasjonen lokalt

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Kjør spørreoppgaveappen lokalt

```bash
cd quiz-app
npm run serve
```

## Få tilgang til oversatt innhold

Oversettelser er tilgjengelige på over 40 språk:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Hver oversettelse har samme struktur som den engelske versjonen.

## Flere ressurser

### Fortsett med Microsofts læreplaner

- [Maskinlæring for nybegynnere](https://github.com/microsoft/ML-For-Beginners): gå videre med klassisk regresjon, klassifisering, klyngedannelse og modellevaluering etter leksjonene om dataforberedelse.
- [KI for nybegynnere](https://github.com/microsoft/AI-For-Beginners): utforsk nevrale nettverk, datavisjon og språkbehandling når du har forstått den grunnleggende arbeidsflyten for data.
- [Webutvikling for nybegynnere](https://github.com/microsoft/Web-Dev-For-Beginners): lær HTML, CSS og JavaScript før du videreutvikler den interaktive visualiseringen i leksjon 13.

Dette er valgfrie neste steg, ikke forutsetninger for alle leksjonene. Læringsløpet for skyen i dette kurset bruker fortsatt **Azure Machine Learning** til klassisk maskinlæring på tabelldata, med oppdaterte arbeidsflyter i Studio og SDK v2; det går ikke over til en annen KI-plattform.

### Fortsett læringen

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Flere læringsløp
- [Studenthub](https://docs.microsoft.com/learn/student-hub) - Ressurser for studenter
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Valgfritt KI-forum for fellesskapet, separat fra kursets løp for klassisk Azure ML

### Beslektede læreplaner

- [KI for nybegynnere](https://aka.ms/ai-beginners)
- [ML for nybegynnere](https://aka.ms/ml-beginners)
- [Webutvikling for nybegynnere](https://aka.ms/webdev-beginners)
- [Generativ KI for nybegynnere](https://aka.ms/genai-beginners)

## Få hjelp

- Se [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for vanlige problemer
- Søk i [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Bli med i [Discord](https://aka.ms/ds4beginners/discord)
- Se gjennom [CONTRIBUTING.md](CONTRIBUTING.md) for å rapportere problemer eller bidra

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->