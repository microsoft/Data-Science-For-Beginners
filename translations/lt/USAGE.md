# Naudojimo vadovas

Šiame vadove pateikiami pavyzdžiai ir įprastos darbo eigos, kaip naudotis mokymo programa „Data Science for Beginners“.

## Turinys

- [Kaip naudotis šia mokymo programa](#how-to-use-this-curriculum)
- [Darbas su pamokomis](#working-with-lessons)
- [Darbas su Jupyter užrašinėmis](#working-with-jupyter-notebooks)
- [Viktorinų programos naudojimas](#using-the-quiz-application)
- [Įprastos darbo eigos](#common-workflows)
- [Patarimai savarankiškai besimokantiems](#tips-for-self-learners)
- [Patarimai mokytojams](#tips-for-teachers)

## Kaip naudotis šia mokymo programa

Ši mokymo programa sukurta taip, kad ją būtų galima lanksčiai naudoti įvairiais būdais:

- **Savarankiškas mokymasis**: Savarankiškai mokykitės pamokų medžiagą jums tinkamu tempu
- **Mokymas klasėje**: Naudokite kaip struktūruotą kursą su vadovaujamu mokymu
- **Mokymosi grupės**: Mokykitės bendradarbiaudami su kitais
- **Seminaro formatas**: Intensyvūs trumpalaikiai mokymosi užsiėmimai

## Darbas su pamokomis

Kiekvienos pamokos struktūra vienoda, kad būtų lengviau mokytis:

### Pamokos struktūra

1. **Prieš pamoką skirta viktorina**: Patikrinkite, ką jau žinote
2. **Sketchnote** (Pasirenkama): pagrindinių sąvokų vizualinė santrauka
3. **Vaizdo įrašas** (Pasirenkama): papildoma vaizdo medžiaga
4. **Rašytinė pamoka**: Pagrindinės sąvokos ir paaiškinimai
5. **Jupyter užrašinė**: Praktinės programavimo užduotys
6. **Užduotis**: Praktikuokite tai, ką išmokote
7. **Pamokos pabaigos viktorina**: Įtvirtinkite savo žinias

### Pamokos pavyzdinė darbo eiga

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

## Darbas su Jupyter užrašinėmis

### Jupyter paleidimas

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Užrašinės langelių vykdymas

1. **Vykdyti langelį**: Paspauskite `Shift + Enter` arba spustelėkite mygtuką „Vykdyti“
2. **Vykdyti visus langelius**: JupyterLab pasirinkite „Run“ → „Run All Cells“
3. **Paleisti branduolį iš naujo**: Jei kyla problemų, pasirinkite „Kernel“ → „Restart“

### Pavyzdys: darbas su duomenimis užrašinėje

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

### Darbo įrašymas

- Jupyter periodiškai įrašo automatiškai
- Įrašykite rankiniu būdu: paspauskite `Ctrl + S` (arba `Cmd + S` naudojant macOS)
- Jūsų darbas įrašomas į `.ipynb` failą

## Viktorinų programos naudojimas

### Vietinis viktorinų programos paleidimas

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Viktorinų sprendimas

1. Nuorodos į prieš pamoką skirtas viktorinas pateikiamos kiekvienos pamokos viršuje
2. Nuorodos į pamokos pabaigos viktorinas pateikiamos kiekvienos pamokos apačioje
3. Kiekvieną viktoriną sudaro 3 klausimai
4. Viktorinos skirtos mokymuisi įtvirtinti, o ne išsamiai patikrinti žinias

### Viktorinų numeracija

- Viktorinos numeruojamos nuo 0 iki 39 (Iš viso 40 viktorinų)
- Paprastai prie kiekvienos pamokos pateikiama viktorina prieš pamoką ir po jos
- Viktorinų URL adresuose nurodomas viktorinos numeris: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Įprastos darbo eigos

### 1 darbo eiga: kelias pradedantiesiems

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

### 2 darbo eiga: mokymasis konkrečia tema

Jei jus domina konkreti tema:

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

### 3 darbo eiga: mokymasis vykdant projektą

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### 4 darbo eiga: duomenų mokslas debesijoje

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Šiame mokymosi kelyje naudojamas klasikinis mašininis mokymasis „Azure ML Studio“ ir „Azure ML“
SDK v2. Generatyvinis DI yra atskira, pasirenkama tema: naudokite
[Generatyvinis DI pradedantiesiems](https://github.com/microsoft/generative-ai-for-beginners)
kaip įvadą į generatyvinį DI ir „Microsoft Foundry“. Tai nėra
būtina sąlyga šioms pamokoms užbaigti.

## Patarimai savarankiškai besimokantiems

### Planuokite mokymąsi

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Reguliariai praktikuokitės

- Kasdien arba kas savaitę skirkite tam laiko
- Per savaitę užbaikite bent vieną pamoką
- Periodiškai peržiūrėkite ankstesnes pamokas

### Bendraukite su bendruomene

- Prisijunkite prie [specialaus „Discord“ kanalo](https://aka.ms/foundry/discord)
- Pasidalykite savo pažanga ir užduokite klausimų

### Kurkite savo projektus

Baigę pamokas, pritaikykite sąvokas asmeniniuose projektuose:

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

## Patarimai mokytojams

### Pasiruošimas darbui klasėje

1. Peržiūrėkite [for-teachers.md](for-teachers.md) — jame pateikiamos išsamios gairės
2. Pasirinkite bendrą aplinką, pavyzdžiui, „Codespaces“, ir palaikomą užduočių valdymo įrankį. „GitHub Classroom“ veikla nutraukta 2026 m. rugpjūtį; žr. [for-teachers.md](for-teachers.md).
3. Sukurkite komunikacijos kanalą („Discord“, „Slack“ arba „Teams“)

### Pamokų planavimas

**Siūlomas 10 savaičių tvarkaraštis:**

- **1–2 savaitės**: Įvadas (1–4 pamokos)
- **3–4 savaitės**: Darbas su duomenimis (5–8 pamokos)
- **5–6 savaitės**: Duomenų vizualizavimas (9–13 pamokos)
- **7–8 savaitės**: Duomenų mokslo ciklas (14–16 pamokos)
- **9 savaitė**: Duomenų mokslas debesijoje (17–19 pamokos)
- **10 savaitė**: Realiojo pasaulio taikymas ir baigiamieji projektai (20 pamoka)

### Docsify paleidimas, kad dokumentacija būtų pasiekiama neprisijungus

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Užduočių vertinimas

- Peržiūrėkite mokinių užrašines ir patikrinkite, ar pratimai atlikti
- Patikrinkite, kaip mokiniai suprato medžiagą, pagal viktorinų rezultatus
- Įvertinkite baigiamuosius projektus, taikydami duomenų mokslo ciklo principus

### Užduočių kūrimas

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

## Darbas neprisijungus

### Išteklių atsisiuntimas

Prie tinklo neprisijungę galite naudoti įtrauktus vietinius duomenų rinkinius ir įdiegtas Python bibliotekas. Dokumentacijos svetainė vis tiek įkelia iš CDN pateikiamus išteklius, o nuotolinėms užrašinėms, vaizdo įrašams, kitur talpinamoms viktorinoms ir Azure pratimams reikia atskiro interneto ryšio. Iš anksto išbandykite numatytas veiklas klasėje neprisijungę, o ne manykite, kad klone yra visi ištekliai.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Dokumentacijos paleidimas vietoje

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Vietinis viktorinų programos paleidimas

```bash
cd quiz-app
npm run serve
```

## Išverstų išteklių peržiūra

Vertimai pateikiami daugiau nei 40 kalbų:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Kiekvieno vertimo struktūra tokia pati kaip angliškos versijos.

## Papildomi ištekliai

### Tęskite mokymąsi naudodamiesi „Microsoft“ mokymo programomis

- [Mašininis mokymasis pradedantiesiems](https://github.com/microsoft/ML-For-Beginners): gilinkite klasikinės regresijos, klasifikavimo, klasterizavimo ir modelių vertinimo žinias, įgiję duomenų paruošimo pagrindus.
- [Dirbtinis intelektas pradedantiesiems](https://github.com/microsoft/AI-For-Beginners): susipažinkite su neuroniniais tinklais, kompiuterine rega ir kalbos apdorojimu, kai perprasite pagrindinę duomenų darbo eigą.
- [Žiniatinklio kūrimas pradedantiesiems](https://github.com/microsoft/Web-Dev-For-Beginners): išmokite HTML, CSS ir JavaScript, kad galėtumėte išplėsti 13 pamokos interaktyvią vizualizaciją.

Tai pasirenkami tolesnio mokymosi žingsniai, o ne būtinos sąlygos kiekvienai pamokai. Šio kurso mokymosi kelyje debesijoje ir toliau naudojama **„Azure Machine Learning“** klasikiniam lenteliniams duomenims taikomam mašininiam mokymuisi, naudojant dabartines „Studio“ darbo eigas ir SDK v2; nepereinama prie kitos DI platformos.

### Tęskite mokymąsi

- [„Microsoft Learn“](https://docs.microsoft.com/learn/) - papildomi mokymosi keliai
- [Mokinių centras](https://docs.microsoft.com/learn/student-hub) - mokiniams skirti ištekliai
- [„Microsoft Foundry“](https://aka.ms/foundry/forum) - pasirenkamas DI bendruomenės forumas, nesusijęs su šio kurso klasikiniu Azure ML mokymosi keliu

### Susijusios mokymo programos

- [Dirbtinis intelektas pradedantiesiems](https://aka.ms/ai-beginners)
- [Mašininis mokymasis pradedantiesiems](https://aka.ms/ml-beginners)
- [Žiniatinklio kūrimas pradedantiesiems](https://aka.ms/webdev-beginners)
- [Generatyvinis DI pradedantiesiems](https://aka.ms/genai-beginners)

## Pagalba

- Peržiūrėkite [TROUBLESHOOTING.md](TROUBLESHOOTING.md) — jame aprašytos dažnos problemos
- Ieškokite [„GitHub“ problemų skiltyje](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Prisijunkite prie mūsų [„Discord“](https://aka.ms/ds4beginners/discord)
- Peržiūrėkite [CONTRIBUTING.md](CONTRIBUTING.md) norėdami pranešti apie problemas arba prisidėti prie projekto

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->