# Használati útmutató

Ez az útmutató példákat és gyakori munkafolyamatokat mutat be a Data Science for Beginners tananyag használatához.

## Tartalomjegyzék

- [A tananyag használata](#how-to-use-this-curriculum)
- [Munka a leckékkel](#working-with-lessons)
- [Munka a Jupyter-jegyzetfüzetekkel](#working-with-jupyter-notebooks)
- [A kvízalkalmazás használata](#using-the-quiz-application)
- [Gyakori munkafolyamatok](#common-workflows)
- [Tippek az önálló tanuláshoz](#tips-for-self-learners)
- [Tippek tanároknak](#tips-for-teachers)

## A tananyag használata

Ez a tananyag rugalmasan használható, és többféle módon is feldolgozható:

- **Önálló, saját tempójú tanulás**: Haladj önállóan a leckékkel, a saját tempódban
- **Osztálytermi oktatás**: Használd strukturált kurzusként, irányított oktatással
- **Tanulócsoportok**: Tanuljatok együtt a társaitokkal
- **Workshop formátum**: Intenzív, rövid távú tanulási alkalmak

## Munka a leckékkel

Minden lecke egységes felépítésű, hogy a lehető legtöbbet tanulhasd belőle:

### A lecke felépítése

1. **Lecke előtti kvíz**: Mérd fel a meglévő tudásodat
2. **Sketchnote** (Opcionális): A kulcsfogalmak vizuális összefoglalása
3. **Videó** (Opcionális): Kiegészítő videós tartalom
4. **Írásos lecke**: Alapvető fogalmak és magyarázatok
5. **Jupyter-jegyzetfüzet**: Gyakorlati kódolási feladatok
6. **Feladat**: Gyakorold a tanultakat
7. **Lecke utáni kvíz**: Mélyítsd el a tudásodat

### Példa egy lecke feldolgozására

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

## Munka a Jupyter-jegyzetfüzetekkel

### A Jupyter indítása

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Jegyzetfüzet-cellák futtatása

1. **Cella végrehajtása**: Nyomd meg a `Shift + Enter` billentyűt, vagy kattints a „Run” gombra
2. **Az összes cella végrehajtása**: A JupyterLabban válaszd a „Run” → „Run All Cells” lehetőséget
3. **A kernel újraindítása**: Ha problémába ütközöl, válaszd a „Kernel” → „Restart” lehetőséget

### Példa: adatok használata egy jegyzetfüzetben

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

### A munka mentése

- A Jupyter időnként automatikusan ment
- Kézi mentéshez nyomd meg a `Ctrl + S` (vagy a `Cmd + S` billentyűt macOS rendszeren)
- A folyamatban lévő munkád a `.ipynb` fájlban van mentve

## A kvízalkalmazás használata

### A kvízalkalmazás helyi futtatása

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Kvízek kitöltése

1. A lecke előtti kvízekre mutató hivatkozás minden lecke tetején található
2. A lecke utáni kvízekre mutató hivatkozás minden lecke alján található
3. Minden kvíz 3 kérdésből áll
4. A kvízek célja a tanulás megerősítése, nem az átfogó számonkérés

### A kvízek számozása

- A kvízek számozása 0-tól 39-ig tart (Összesen 40 kvíz)
- A legtöbb leckéhez tartozik egy lecke előtti és egy lecke utáni kvíz
- A kvízek URL-je tartalmazza a kvíz számát: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Gyakori munkafolyamatok

### 1. munkafolyamat: teljesen kezdő útvonal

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

### 2. munkafolyamat: célzott tanulás témakörök szerint

Ha egy adott téma érdekel:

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

### 3. munkafolyamat: projektalapú tanulás

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### 4. munkafolyamat: felhőalapú adattudomány

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Ez az útvonal klasszikus gépi tanulást használ az Azure ML Studio és az Azure ML
SDK v2 segítségével. A generatív AI különálló, opcionális témakör: használd a következőt:
[Generatív AI kezdőknek](https://github.com/microsoft/generative-ai-for-beginners)
bevezetésként a generatív AI és a Microsoft Foundry világába. Ez nem
előfeltétele ezeknek a leckéknek az elvégzéséhez.

## Tippek az önálló tanuláshoz

### Légy rendszerezett

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Gyakorolj rendszeresen

- Szánj rá minden nap vagy héten külön időt
- Hetente legalább egy leckét végezz el
- Időnként ismételd át a korábbi leckéket

### Kapcsolódj a közösséghez

- Csatlakozz a [külön erre a célra létrehozott Discord-csatornához](https://aka.ms/foundry/discord)
- Oszd meg a haladásodat, és tegyél fel kérdéseket

### Készíts saját projekteket

A leckék elvégzése után alkalmazd a tanultakat saját projektekben:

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

## Tippek tanároknak

### Az osztályterem előkészítése

1. Tekintsd át a [for-teachers.md](for-teachers.md) fájlt részletes útmutatásért
2. Válassz közös munkakörnyezetet, például Codespaces-t, valamint egy támogatott feladatkezelő eszközt. A GitHub Classroom 2026 augusztusában megszűnt; lásd: [for-teachers.md](for-teachers.md).
3. Hozz létre egy kommunikációs csatornát (Discord, Slack vagy Teams)

### A leckék megtervezése

**Javasolt 10 hetes ütemterv:**

- **1–2. hét**: Bevezetés (1–4. lecke)
- **3–4. hét**: Munka az adatokkal (5–8. lecke)
- **5–6. hét**: Adatvizualizáció (9–13. lecke)
- **7–8. hét**: Az adattudomány életciklusa (14–16. lecke)
- **9. hét**: Felhőalapú adattudomány (17–19. lecke)
- **10. hét**: Valós alkalmazások és záróprojektek (20. lecke)

### A Docsify futtatása offline hozzáféréshez

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### A feladatok értékelése

- Ellenőrizd, hogy a tanulók jegyzetfüzeteiben elkészültek-e a feladatok
- A kvízeredményekkel ellenőrizd a megértést
- A záróprojekteket az adattudományi életciklus alapelvei szerint értékeld

### Feladatok létrehozása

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

## Offline munka

### Erőforrások letöltése

A csomagban található helyi adatkészletek és telepített Python-könyvtárak hálózati kapcsolat nélkül is használhatók. A dokumentációs webhely azonban továbbra is CDN-erőforrásokat tölt be, a távoli jegyzetfüzetekhez, videókhoz, máshol tárolt kvízekhez és az Azure-feladatokhoz pedig külön hálózati kapcsolat szükséges. Előre, offline körülmények között teszteld a tervezett tantermi tevékenységeket; ne feltételezd, hogy egy klón minden szükséges erőforrást tartalmaz.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### A dokumentáció helyi futtatása

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### A kvízalkalmazás helyi futtatása

```bash
cd quiz-app
npm run serve
```

## Lefordított tartalmak elérése

A fordítások több mint 40 nyelven érhetők el:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Minden fordítás megőrzi az angol változat felépítését.

## További források

### Folytasd a tanulást a Microsoft tananyagaival

- [Gépi tanulás kezdőknek](https://github.com/microsoft/ML-For-Beginners): mélyítsd el a klasszikus regresszióval, osztályozással, klaszterezéssel és modellértékeléssel kapcsolatos ismereteidet az adat-előkészítési leckék után.
- [AI kezdőknek](https://github.com/microsoft/AI-For-Beginners): ismerkedj meg a neurális hálózatokkal, a számítógépes látással és a nyelvfeldolgozással, miután megértetted az alapvető adatfeldolgozási munkafolyamatot.
- [Webfejlesztés kezdőknek](https://github.com/microsoft/Web-Dev-For-Beginners): sajátítsd el a HTML-, CSS- és JavaScript-ismereteket, mielőtt továbbfejlesztenéd a 13. lecke interaktív vizualizációját.

Ezek opcionális folytatási lehetőségek, nem minden lecke előfeltételei. A kurzus felhőalapú útvonala továbbra is a következőt használja: **Azure Machine Learning** klasszikus táblázatos gépi tanuláshoz, a jelenlegi Studio-munkafolyamatokkal és az SDK v2-vel; nem vált át másik AI-platformra.

### Folytasd a tanulást

- [Microsoft Learn](https://docs.microsoft.com/learn/) - További tanulási útvonalak
- [Diákközpont](https://docs.microsoft.com/learn/student-hub) - Diákoknak szóló források
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Opcionális AI-közösségi fórum, a kurzus klasszikus Azure ML-útvonalától elkülönítve

### Kapcsolódó tananyagok

- [AI kezdőknek](https://aka.ms/ai-beginners)
- [ML kezdőknek](https://aka.ms/ml-beginners)
- [Webfejlesztés kezdőknek](https://aka.ms/webdev-beginners)
- [Generatív AI kezdőknek](https://aka.ms/genai-beginners)

## Segítség kérése

- Nézd meg a [TROUBLESHOOTING.md](TROUBLESHOOTING.md) fájlt a gyakori problémák megoldásához
- Keress rá a [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- csatlakozz a [Discordhoz](https://aka.ms/ds4beginners/discord)
- Tekintsd át a [CONTRIBUTING.md](CONTRIBUTING.md) fájlt a problémák bejelentéséhez vagy a közreműködéshez

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->