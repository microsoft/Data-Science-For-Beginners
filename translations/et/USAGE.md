# Kasutusjuhend

See juhend sisaldab näiteid ja levinud töövooge andmeteaduse algajatele mõeldud õppekava kasutamiseks.

## Sisukord

- [Õppekava kasutamine](#how-to-use-this-curriculum)
- [Õppetundidega töötamine](#working-with-lessons)
- [Jupyteri märkmike kasutamine](#working-with-jupyter-notebooks)
- [Viktoriinirakenduse kasutamine](#using-the-quiz-application)
- [Levinud töövood](#common-workflows)
- [Näpunäiteid iseseisvaks õppimiseks](#tips-for-self-learners)
- [Näpunäiteid õpetajatele](#tips-for-teachers)

## Õppekava kasutamine

See õppekava on paindlik ja seda saab kasutada mitmel viisil:

- **Iseseisev õpe**: Läbi õppetunnid iseseisvalt ja endale sobivas tempos
- **Õppetöö klassiruumis**: Kasuta seda juhendatud õppega struktureeritud kursusena
- **Õpperühmad**: Õpi koos kaasõppijatega
- **Töötoa vormis**: Intensiivsed lühiajalised õppesessioonid

## Õppetundidega töötamine

Iga õppetund järgib õppimise maksimeerimiseks ühtset ülesehitust:

### Õppetunni ülesehitus

1. **Õppetunni-eelne viktoriin**: Pane proovile oma olemasolevad teadmised
2. **Sketšmärkmik** (Valikuline): põhimõistete visuaalne kokkuvõte
3. **Video** (Valikuline): täiendav videosisu
4. **Kirjalik õppetund**: Põhimõisted ja selgitused
5. **Jupyteri märkmik**: Praktilised kodeerimisharjutused
6. **Ülesanne**: Harjuta õpitut
7. **Õppetunni-järgne viktoriin**: Kinnista oma arusaamist

### Õppetunni näidistöövoog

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

## Jupyteri märkmike kasutamine

### Jupyteri käivitamine

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Märkmiku lahtrite käivitamine

1. **Käivita lahter**: Vajuta `Shift + Enter` või klõpsa nuppu "Run"
2. **Käivita kõik lahtrid**: Vali JupyterLabis "Run" → "Run All Cells"
3. **Taaskäivita kernel**: Probleemide korral vali "Kernel" → "Restart"

### Näide: andmetega töötamine märkmikus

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

### Töö salvestamine

- Jupyter salvestab automaatselt perioodiliselt
- Salvesta käsitsi: vajuta `Ctrl + S` (või `Cmd + S` macOS-is)
- Sinu edenemine salvestatakse `.ipynb` faili

## Viktoriinirakenduse kasutamine

### Viktoriinirakenduse käivitamine kohalikus arvutis

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Viktoriinide lahendamine

1. Õppetunni-eelsete viktoriinide lingid asuvad iga õppetunni alguses
2. Õppetunni-järgsete viktoriinide lingid asuvad iga õppetunni lõpus
3. Igas viktoriinis on 3 küsimust
4. Viktoriinide eesmärk on õpitut kinnistada, mitte teadmisi ammendavalt kontrollida

### Viktoriinide nummerdus

- Viktoriinid on nummerdatud vahemikus 0–39 (Kokku 40 viktoriini)
- Igal õppetunnil on tavaliselt õppetunni-eelne ja -järgne viktoriin
- Viktoriini URL sisaldab selle numbrit: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Levinud töövood

### Töövoog 1: algaja täielik õpitee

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

### Töövoog 2: teemakohane õpe

Kui sind huvitab mõni konkreetne teema:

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

### Töövoog 3: projektipõhine õpe

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Töövoog 4: pilvepõhine andmeteadus

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Sellel õpiteel kasutatakse klassikalist masinõpet Azure ML Studios ja Azure ML
SDK v2-s. Generatiivne tehisintellekt on eraldi valikuline teema: kasuta
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
generatiivse tehisintellekti ja Microsoft Foundry tutvustamiseks. See ei ole
nende õppetundide läbimise eeltingimus.

## Näpunäiteid iseseisvaks õppimiseks

### Hoia end organiseerituna

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Harjuta regulaarselt

- Leia iga päev või nädal kindel aeg õppimiseks
- Läbi vähemalt üks õppetund nädalas
- Vaata aeg-ajalt varasemad õppetunnid üle

### Osale kogukonna tegevuses

- Liitu [selleks loodud Discordi kanaliga](https://aka.ms/foundry/discord)
- Jaga oma edusamme ja esita küsimusi

### Loo ise projekte

Pärast õppetundide läbimist rakenda õpitut isiklikes projektides:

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

## Näpunäiteid õpetajatele

### Klassiruumi ettevalmistamine

1. Vaata üle [for-teachers.md](for-teachers.md) üksikasjalike juhiste saamiseks
2. Vali ühine keskkond, näiteks Codespaces, ja toetatud ülesannete haldamise tööriist. GitHub Classroom lõpetati 2026. aasta augustis; vaata [for-teachers.md](for-teachers.md).
3. Loo suhtluskanal (Discord, Slack või Teams)

### Õppetundide kavandamine

**Soovituslik 10-nädalane ajakava:**

- **1.–2. nädal**: Sissejuhatus (Õppetunnid 1–4)
- **3.–4. nädal**: Andmetega töötamine (Õppetunnid 5–8)
- **5.–6. nädal**: Andmete visualiseerimine (Õppetunnid 9–13)
- **7.–8. nädal**: Andmeteaduse elutsükkel (Õppetunnid 14–16)
- **9. nädal**: Pilvepõhine andmeteadus (Õppetunnid 17–19)
- **10. nädal**: Rakendused pärismaailmas ja lõpp-projektid (Õppetund 20)

### Docsify käivitamine võrguühenduseta kasutamiseks

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Ülesannete hindamine

- Vaata õpilaste märkmikud üle, et kontrollida harjutuste sooritamist
- Kontrolli arusaamist viktoriinide tulemuste põhjal
- Hinda lõpp-projekte andmeteaduse elutsükli põhimõtete alusel

### Ülesannete loomine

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

## Võrguühenduseta töötamine

### Laadi ressursid alla

Komplekti kuuluvate kohalike andmestike ja paigaldatud Pythoni teekidega saab töötada võrguühenduseta. Dokumentatsiooni veebisait laadib siiski CDN-i varasid ning kaugmärkmikel, mujal majutatud videotel ja viktoriinidel ning Azure'i harjutustel on eraldi võrguühenduse nõuded. Katseta kavandatud klassiruumi tegevusi enne võrguühenduseta kasutamist, selle asemel et eeldada, et kloon sisaldab kõiki ressursse.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Käivita dokumentatsioon kohalikus arvutis

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Käivita viktoriinirakendus kohalikus arvutis

```bash
cd quiz-app
npm run serve
```

## Tõlgitud sisu kasutamine

Tõlked on saadaval enam kui 40 keeles:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Iga tõlge säilitab ingliskeelse versiooniga sama ülesehituse.

## Lisamaterjalid

### Jätka Microsofti õppekavadega

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): süvene klassikalisse regressiooni, klassifitseerimisse, klasterdamisse ja mudelite hindamisse pärast andmete ettevalmistamise õppetunde.
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): tutvu närvivõrkude, arvutinägemise ja keeletöötlusega pärast seda, kui oled omandanud andmetöövoo põhialused.
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): arenda HTML-i, CSS-i ja JavaScripti oskusi enne 13. õppetunni interaktiivse visualiseeringu täiendamist.

Need on valikulised järgmised sammud, mitte iga õppetunni eeltingimused. Selle kursuse pilvepõhine õpitee kasutab endiselt **Azure Machine Learningut** klassikalise tabelandmete masinõppe jaoks ning praeguseid Studio töövooge ja SDK v2-te; see ei lähe üle mõnele muule tehisintellekti platvormile.

### Jätka õppimist

- [Microsoft Learn](https://docs.microsoft.com/learn/) - täiendavad õpirajad
- [Student Hub](https://docs.microsoft.com/learn/student-hub) - õppijatele mõeldud materjalid
- [Microsoft Foundry](https://aka.ms/foundry/forum) - valikuline tehisintellekti kogukonnafoorum, mis on selle kursuse klassikalisest Azure ML-i õpiteest eraldi

### Seotud õppekavad

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## Abi saamine

- Vaata [TROUBLESHOOTING.md](TROUBLESHOOTING.md) levinud probleemide lahendamiseks
- Otsi [GitHubi probleemide loendist](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Liitu meiega [Discordis](https://aka.ms/ds4beginners/discord)
- Vaata üle [CONTRIBUTING.md](CONTRIBUTING.md) probleemidest teatamiseks või panuse andmiseks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->