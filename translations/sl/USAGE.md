# Vodnik za uporabo

Ta vodnik vsebuje primere in pogoste delovne postopke za uporabo učnega načrta Znanost o podatkih za začetnike.

## Kazalo

- [Kako uporabljati ta učni načrt](#how-to-use-this-curriculum)
- [Delo z lekcijami](#working-with-lessons)
- [Delo z zvezki Jupyter](#working-with-jupyter-notebooks)
- [Uporaba kvizne aplikacije](#using-the-quiz-application)
- [Pogosti delovni postopki](#common-workflows)
- [Nasveti za samostojno učenje](#tips-for-self-learners)
- [Nasveti za učitelje](#tips-for-teachers)

## Kako uporabljati ta učni načrt

Ta učni načrt je zasnovan prilagodljivo in ga lahko uporabljate na več načinov:

- **Samostojno učenje**: Lekcije predelujte samostojno in v svojem tempu
- **Poučevanje v razredu**: Uporabite ga kot strukturiran tečaj z vodenim poukom
- **Študijske skupine**: Učite se skupaj z vrstniki
- **Oblika delavnice**: Intenzivno kratkotrajno učenje

## Delo z lekcijami

Vsaka lekcija ima dosledno strukturo za čim učinkovitejše učenje:

### Struktura lekcije

1. **Kviz pred lekcijo**: Preverite svoje predznanje
2. **Vizualni zapiski** (Neobvezno): vizualni povzetek ključnih konceptov
3. **Videoposnetek** (Neobvezno): dodatne videovsebine
4. **Pisna lekcija**: Osrednji koncepti in razlage
5. **Zvezek Jupyter**: Praktične vaje programiranja
6. **Naloga**: Utrdite naučeno
7. **Kviz po lekciji**: Utrdite svoje razumevanje

### Primer poteka dela za lekcijo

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

## Delo z zvezki Jupyter

### Zagon Jupyterja

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Zagon celic v zvezku

1. **Izvedite celico**: Pritisnite `Shift + Enter` ali kliknite gumb »Run«
2. **Izvedite vse celice**: V JupyterLabu izberite »Run« → »Run All Cells«
3. **Znova zaženite jedro**: Če naletite na težave, izberite »Kernel« → »Restart«

### Primer: delo s podatki v zvezku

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

### Shranjevanje dela

- Jupyter samodejno shranjuje v rednih intervalih
- Ročno shranite: pritisnite `Ctrl + S` (ali `Cmd + S` v sistemu macOS)
- Vaš napredek je shranjen v `.ipynb` datoteki

## Uporaba kvizne aplikacije

### Lokalni zagon kvizne aplikacije

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Reševanje kvizov

1. Povezave do kvizov pred lekcijo so na vrhu vsake lekcije
2. Povezave do kvizov po lekciji so na dnu vsake lekcije
3. Vsak kviz ima 3 vprašanja
4. Kvizi so namenjeni utrjevanju znanja, ne pa izčrpnemu preverjanju

### Oštevilčenje kvizov

- Kvizi so oštevilčeni od 0 do 39 (Skupaj 40 kvizov)
- Vsaka lekcija ima običajno kviz pred lekcijo in kviz po njej
- URL-ji kvizov vključujejo številko kviza: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Pogosti delovni postopki

### Potek dela 1: pot za popolne začetnike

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

### Potek dela 2: učenje po posameznih temah

Če vas zanima določena tema:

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

### Potek dela 3: učenje na podlagi projektov

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Potek dela 4: znanost o podatkih v oblaku

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Ta učna pot uporablja klasično strojno učenje v Azure ML Studio in
SDK v2. Generativna umetna inteligenca je ločena, neobvezna tema: uporabite
[Generativna umetna inteligenca za začetnike](https://github.com/microsoft/generative-ai-for-beginners)
za uvod v generativno umetno inteligenco in Microsoft Foundry. To ni
pogoj za dokončanje teh lekcij.

## Nasveti za samostojno učenje

### Bodite organizirani

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Redno vadite

- Vsak dan ali teden si rezervirajte čas
- Vsak teden dokončajte vsaj eno lekcijo
- Občasno ponovite prejšnje lekcije

### Vključite se v skupnost

- Pridružite se [namenskemu kanalu Discord](https://aka.ms/foundry/discord)
- Delite svoj napredek in postavljajte vprašanja

### Ustvarjajte lastne projekte

Ko dokončate lekcije, uporabite naučene koncepte v osebnih projektih:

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

## Nasveti za učitelje

### Priprava učilnice

1. Oglejte si [for-teachers.md](for-teachers.md) za podrobna navodila
2. Izberite skupno okolje, na primer Codespaces, in podprto orodje za upravljanje nalog. GitHub Classroom je bil ukinjen avgusta 2026; glejte [for-teachers.md](for-teachers.md).
3. Vzpostavite komunikacijski kanal (Discord, Slack ali Teams)

### Načrtovanje lekcij

**Predlagani 10-tedenski urnik:**

- **1.–2. teden**: Uvod (Lekcije 1–4)
- **3.–4. teden**: Delo s podatki (Lekcije 5–8)
- **5.–6. teden**: Vizualizacija podatkov (Lekcije 9–13)
- **7.–8. teden**: Življenjski cikel podatkovne znanosti (Lekcije 14–16)
- **9. teden**: Znanost o podatkih v oblaku (Lekcije 17–19)
- **10. teden**: Uporaba v resničnem svetu in zaključni projekti (Lekcija 20)

### Lokalni zagon Docsify za dostop brez povezave

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Ocenjevanje nalog

- Preglejte študentske zvezke in preverite, ali so vaje dokončane
- Preverite razumevanje na podlagi rezultatov kvizov
- Zaključne projekte ocenite z uporabo načel življenjskega cikla podatkovne znanosti

### Ustvarjanje nalog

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

## Delo brez povezave

### Prenos virov

Priložene lokalne zbirke podatkov in nameščene knjižnice Python lahko uporabljate brez omrežne povezave. Spletno mesto z dokumentacijo še vedno nalaga vsebine s CDN-jev, za oddaljene zvezke, videoposnetke, kvize, ki gostujejo drugje, in vaje Azure pa so potrebne ločene omrežne povezave. Načrtovane dejavnosti v učilnici vnaprej preizkusite brez povezave in ne predpostavljajte, da klon vsebuje vse vire.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Lokalni zagon dokumentacije

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Lokalni zagon kvizne aplikacije

```bash
cd quiz-app
npm run serve
```

## Dostop do prevedenih vsebin

Prevodi so na voljo v več kot 40 jezikih:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Vsak prevod ohranja enako strukturo kot angleška različica.

## Dodatni viri

### Nadaljujte z učnimi načrti Microsoft

- [Strojno učenje za začetnike](https://github.com/microsoft/ML-For-Beginners): poglobite znanje klasične regresije, klasifikacije, gručenja in vrednotenja modelov po lekcijah o pripravi podatkov.
- [Umetna inteligenca za začetnike](https://github.com/microsoft/AI-For-Beginners): po spoznavanju osnovnega poteka dela s podatki raziščite nevronske mreže, računalniški vid in obdelavo jezika.
- [Spletni razvoj za začetnike](https://github.com/microsoft/Web-Dev-For-Beginners): pridobite znanje HTML-ja, CSS-a in JavaScripta, preden nadgradite interaktivno vizualizacijo iz lekcije 13.

To so neobvezni naslednji koraki, ne pa pogoji za vsako lekcijo. Učna pot v oblaku v tem tečaju še naprej uporablja **Azure Machine Learning** za klasično strojno učenje s tabelaričnimi podatki, z aktualnimi poteki dela v Studiu in SDK-jem v2; ne prehaja na drugo platformo umetne inteligence.

### Nadaljnje učenje

- [Microsoft Learn](https://docs.microsoft.com/learn/) – dodatne učne poti
- [Študentsko središče](https://docs.microsoft.com/learn/student-hub) – viri za študente
- [Microsoft Foundry](https://aka.ms/foundry/forum) – neobvezni forum skupnosti za umetno inteligenco, ločen od klasične učne poti Azure ML v tem tečaju

### Sorodni učni načrti

- [Umetna inteligenca za začetnike](https://aka.ms/ai-beginners)
- [Strojno učenje za začetnike](https://aka.ms/ml-beginners)
- [Spletni razvoj za začetnike](https://aka.ms/webdev-beginners)
- [Generativna umetna inteligenca za začetnike](https://aka.ms/genai-beginners)

## Poiščite pomoč

- Oglejte si [TROUBLESHOOTING.md](TROUBLESHOOTING.md) za pogoste težave
- Preiščite [težave na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Pridružite se našemu [Discordu](https://aka.ms/ds4beginners/discord)
- Oglejte si [CONTRIBUTING.md](CONTRIBUTING.md) za prijavo težav ali prispevanje

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->