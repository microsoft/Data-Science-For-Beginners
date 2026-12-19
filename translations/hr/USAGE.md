# Vodič za korištenje

Ovaj vodič sadrži primjere i uobičajene tijekove rada za korištenje kurikuluma Znanost o podacima za početnike.

## Sadržaj

- [Kako koristiti ovaj kurikulum](#how-to-use-this-curriculum)
- [Rad s lekcijama](#working-with-lessons)
- [Rad s Jupyter bilježnicama](#working-with-jupyter-notebooks)
- [Korištenje aplikacije za kvizove](#using-the-quiz-application)
- [Uobičajeni tijekovi rada](#common-workflows)
- [Savjeti za samostalno učenje](#tips-for-self-learners)
- [Savjeti za nastavnike](#tips-for-teachers)

## Kako koristiti ovaj kurikulum

Ovaj je kurikulum osmišljen tako da bude fleksibilan i da se može koristiti na više načina:

- **Samostalno učenje**: Samostalno prolazite lekcije vlastitim tempom
- **Nastava u učionici**: Koristite ga kao strukturirani tečaj uz vođenu nastavu
- **Studijske grupe**: Učite zajedno s kolegama
- **Radionički format**: Intenzivne kratkoročne sesije učenja

## Rad s lekcijama

Svaka lekcija ima dosljednu strukturu za što učinkovitije učenje:

### Struktura lekcije

1. **Kviz prije lekcije**: Provjerite svoje postojeće znanje
2. **Sketchnote** (Neobavezno): vizualni sažetak ključnih pojmova
3. **Videozapis** (Neobavezno): dodatni videosadržaj
4. **Pisani dio lekcije**: Ključni pojmovi i objašnjenja
5. **Jupyter bilježnica**: Praktične vježbe programiranja
6. **Zadatak**: Uvježbajte naučeno
7. **Kviz nakon lekcije**: Učvrstite svoje razumijevanje

### Primjer tijeka rada za lekciju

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

## Rad s Jupyter bilježnicama

### Pokretanje Jupytera

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Pokretanje ćelija bilježnice

1. **Pokrenite ćeliju**: Pritisnite `Shift + Enter` ili kliknite gumb "Run"
2. **Pokrenite sve ćelije**: U JupyterLabu odaberite "Run" → "Run All Cells"
3. **Ponovno pokrenite kernel**: Ako naiđete na probleme, odaberite "Kernel" → "Restart"

### Primjer: Rad s podacima u bilježnici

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

### Spremanje rada

- Jupyter automatski povremeno sprema bilježnicu
- Ručno spremanje: pritisnite `Ctrl + S` (ili `Cmd + S` na sustavu macOS)
- Vaš se napredak sprema u datoteku `.ipynb` datoteka

## Korištenje aplikacije za kvizove

### Lokalno pokretanje aplikacije za kvizove

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Rješavanje kvizova

1. Poveznice na kvizove prije lekcije nalaze se na vrhu svake lekcije
2. Poveznice na kvizove nakon lekcije nalaze se na dnu svake lekcije
3. Svaki kviz ima 3 pitanja
4. Kvizovi su osmišljeni za učvršćivanje znanja, a ne za iscrpno testiranje

### Numeriranje kvizova

- Kvizovi su označeni brojevima od 0 do 39 (ukupno 40 kvizova)
- Svaka lekcija obično ima kviz prije i nakon lekcije
- URL-ovi kvizova uključuju broj kviza: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Uobičajeni tijekovi rada

### Tijek rada 1: Put za potpune početnike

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

### Tijek rada 2: Učenje određene teme

Ako vas zanima određena tema:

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

### Tijek rada 3: Učenje temeljeno na projektima

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Tijek rada 4: Znanost o podacima u oblaku

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Ovaj se smjer bavi klasičnim strojnim učenjem u okruženju Azure ML Studio i uz Azure ML
SDK v2. Generativna umjetna inteligencija zasebna je neobavezna tema: koristite
[Generativna umjetna inteligencija za početnike](https://github.com/microsoft/generative-ai-for-beginners)
za uvod u generativnu umjetnu inteligenciju i Microsoft Foundry. To nije
preduvjet za dovršetak ovih lekcija.

## Savjeti za samostalno učenje

### Budite organizirani

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Redovito vježbajte

- Odvojite vrijeme za učenje svaki dan ili tjedan
- Dovršite barem jednu lekciju tjedno
- Povremeno ponovite prethodne lekcije

### Uključite se u zajednicu

- Pridružite se [namjenskom kanalu na Discordu](https://aka.ms/foundry/discord)
- Podijelite svoj napredak i postavljajte pitanja

### Izradite vlastite projekte

Nakon što dovršite lekcije, primijenite pojmove na osobnim projektima:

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

## Savjeti za nastavnike

### Priprema učionice

1. Pogledajte [for-teachers.md](for-teachers.md) za detaljne smjernice
2. Odaberite zajedničko okruženje, kao što je Codespaces, i podržani alat za upravljanje zadacima. GitHub Classroom prestao je s radom u kolovozu 2026.; pogledajte [for-teachers.md](for-teachers.md).
3. Uspostavite kanal za komunikaciju (Discord, Slack ili Teams)

### Planiranje lekcija

**Predloženi raspored za 10 tjedana:**

- **1.–2. tjedan**: Uvod (Lekcije 1–4)
- **3.–4. tjedan**: Rad s podacima (Lekcije 5–8)
- **5.–6. tjedan**: Vizualizacija podataka (Lekcije 9–13)
- **7.–8. tjedan**: Životni ciklus znanosti o podacima (Lekcije 14–16)
- **9. tjedan**: Znanost o podacima u oblaku (Lekcije 17–19)
- **10. tjedan**: Primjene u stvarnom svijetu i završni projekti (Lekcija 20)

### Pokretanje Docsifyja za pristup izvan mreže

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Ocjenjivanje zadataka

- Pregledajte studentske bilježnice i provjerite jesu li vježbe dovršene
- Provjerite razumijevanje na temelju rezultata kvizova
- Ocijenite završne projekte primjenom načela životnog ciklusa znanosti o podacima

### Izrada zadataka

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

## Rad izvan mreže

### Preuzimanje resursa

Uključeni lokalni skupovi podataka i instalirane biblioteke Pythona mogu se koristiti bez mrežne veze. Web-mjesto s dokumentacijom i dalje učitava resurse s CDN-a, a udaljene bilježnice, videozapisi, kvizovi hostirani drugdje i vježbe za Azure imaju zasebne mrežne zahtjeve. Unaprijed isprobajte planirane aktivnosti u učionici izvan mreže i nemojte pretpostavljati da klon sadržava sve resurse.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Lokalno pokretanje dokumentacije

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Lokalno pokretanje aplikacije za kvizove

```bash
cd quiz-app
npm run serve
```

## Pristup prevedenom sadržaju

Prijevodi su dostupni na više od 40 jezika:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Svaki prijevod ima istu strukturu kao i engleska verzija.

## Dodatni resursi

### Nastavite s kurikulumima tvrtke Microsoft

- [Strojno učenje za početnike](https://github.com/microsoft/ML-For-Beginners): produbite znanje o klasičnoj regresiji, klasifikaciji, grupiranju i evaluaciji modela nakon lekcija o pripremi podataka.
- [Umjetna inteligencija za početnike](https://github.com/microsoft/AI-For-Beginners): istražite neuronske mreže, računalni vid i obradu jezika nakon što usvojite osnove tijeka rada s podacima.
- [Web-razvoj za početnike](https://github.com/microsoft/Web-Dev-For-Beginners): usvojite vještine rada s HTML-om, CSS-om i JavaScriptom prije nego što proširite interaktivnu vizualizaciju iz lekcije 13.

Ovo su neobavezni sljedeći koraci, a ne preduvjeti za svaku lekciju. Smjer rada u oblaku u ovom tečaju i dalje se temelji na usluzi **Azure Machine Learning** za klasično strojno učenje s tabličnim podacima, uz aktualne tijekove rada u Studiju i SDK v2; ne prelazi na drugu platformu za umjetnu inteligenciju.

### Nastavite učiti

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Dodatni obrazovni putovi
- [Studentsko središte](https://docs.microsoft.com/learn/student-hub) - Resursi za studente
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Neobavezni forum zajednice za umjetnu inteligenciju, odvojen od smjera klasičnog strojnog učenja Azure u ovom tečaju

### Povezani kurikulumi

- [Umjetna inteligencija za početnike](https://aka.ms/ai-beginners)
- [Strojno učenje za početnike](https://aka.ms/ml-beginners)
- [Web-razvoj za početnike](https://aka.ms/webdev-beginners)
- [Generativna umjetna inteligencija za početnike](https://aka.ms/genai-beginners)

## Zatražite pomoć

- Pogledajte [TROUBLESHOOTING.md](TROUBLESHOOTING.md) za uobičajene probleme
- Pretražite [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Pridružite se našem [Discordu](https://aka.ms/ds4beginners/discord)
- Pogledajte [CONTRIBUTING.md](CONTRIBUTING.md) za prijavu problema ili doprinos projektu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->