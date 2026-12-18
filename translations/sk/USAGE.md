# Návod na používanie

Táto príručka obsahuje príklady a bežné pracovné postupy pri používaní učebných osnov Dátová veda pre začiatočníkov.

## Obsah

- [Ako používať tieto učebné osnovy](#how-to-use-this-curriculum)
- [Práca s lekciami](#working-with-lessons)
- [Práca s notebookmi Jupyter](#working-with-jupyter-notebooks)
- [Používanie aplikácie s kvízmi](#using-the-quiz-application)
- [Bežné pracovné postupy](#common-workflows)
- [Tipy pre samostatne sa učiacich](#tips-for-self-learners)
- [Tipy pre učiteľov](#tips-for-teachers)

## Ako používať tieto učebné osnovy

Tieto učebné osnovy sú navrhnuté tak, aby boli flexibilné, a možno ich používať viacerými spôsobmi:

- **Samostatné štúdium**: Prechádzajte lekcie samostatne vlastným tempom
- **Výučba v triede**: Používajte ich ako štruktúrovaný kurz s vedenou výučbou
- **Študijné skupiny**: Učte sa spoločne s ostatnými
- **Forma workshopu**: Intenzívne krátkodobé študijné stretnutia

## Práca s lekciami

Každá lekcia má jednotnú štruktúru, ktorá maximalizuje efekt učenia:

### Štruktúra lekcie

1. **Kvíz pred lekciou**: Overte si svoje doterajšie znalosti
2. **Vizuálne poznámky** (Voliteľné): Vizuálne zhrnutie kľúčových pojmov
3. **Video** (Voliteľné): Doplnkový videoobsah
4. **Písomná lekcia**: Základné pojmy a vysvetlenia
5. **Notebook Jupyter**: Praktické programovacie cvičenia
6. **Zadanie**: Precvičte si, čo ste sa naučili
7. **Kvíz po lekcii**: Upevnenie vedomostí

### Príklad pracovného postupu pri lekcii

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

## Práca s notebookmi Jupyter

### Spustenie Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Spúšťanie buniek notebooku

1. **Spustenie bunky**: Stlačte `Shift + Enter` alebo kliknite na tlačidlo „Run“
2. **Spustenie všetkých buniek**: V JupyterLabe vyberte „Run“ → „Run All Cells“
3. **Reštartovanie jadra**: Ak narazíte na problémy, vyberte „Kernel“ → „Restart“

### Príklad: práca s údajmi v notebooku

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

### Ukladanie práce

- Jupyter ukladá automaticky v pravidelných intervaloch
- Uloženie manuálne: stlačte `Ctrl + S` (alebo `Cmd + S` v systéme macOS)
- Váš pokrok sa ukladá do `.ipynb` súboru

## Používanie aplikácie s kvízmi

### Spustenie aplikácie s kvízmi lokálne

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Riešenie kvízov

1. Odkazy na kvízy pred lekciou sa nachádzajú v hornej časti každej lekcie
2. Odkazy na kvízy po lekcii sa nachádzajú v dolnej časti každej lekcie
3. Každý kvíz obsahuje 3 otázky
4. Kvízy slúžia na upevnenie vedomostí, nie na ich vyčerpávajúce preverenie

### Číslovanie kvízov

- Kvízy sú očíslované od 0 do 39 (Celkovo 40 kvízov)
- Každá lekcia má zvyčajne kvíz pred lekciou aj po nej
- Adresy URL kvízov obsahujú číslo kvízu: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Bežné pracovné postupy

### Postup 1: cesta pre úplných začiatočníkov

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

### Postup 2: štúdium konkrétnej témy

Ak vás zaujíma konkrétna téma:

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

### Postup 3: projektové štúdium

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Postup 4: dátová veda v cloude

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Táto vzdelávacia cesta využíva klasické strojové učenie v Azure ML Studio a Azure ML
SDK v2. Generatívna AI je samostatná, voliteľná téma: použite
[Generatívna AI pre začiatočníkov](https://github.com/microsoft/generative-ai-for-beginners)
na úvod do generatívnej AI a Microsoft Foundry. Nie je to
predpoklad na absolvovanie týchto lekcií.

## Tipy pre samostatne sa učiacich

### Udržiavajte si prehľad

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Pravidelne precvičujte

- Vyhraďte si každý deň alebo týždeň čas na štúdium
- Každý týždeň dokončite aspoň jednu lekciu
- Pravidelne si opakujte predchádzajúce lekcie

### Zapojte sa do komunity

- Pridajte sa na [vyhradený kanál na Discorde](https://aka.ms/foundry/discord)
- Podeľte sa o svoj pokrok a pýtajte sa

### Vytvárajte vlastné projekty

Po dokončení lekcií uplatnite získané poznatky vo vlastných projektoch:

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

## Tipy pre učiteľov

### Príprava výučby v triede

1. Pozrite si súbor [for-teachers.md](for-teachers.md) kde nájdete podrobné pokyny
2. Vyberte si zdieľané prostredie, napríklad Codespaces, a podporovaný nástroj na správu zadaní. GitHub Classroom bol v auguste 2026 vyradený; pozrite si [for-teachers.md](for-teachers.md).
3. Vytvorte komunikačný kanál (Discord, Slack alebo Teams)

### Plánovanie lekcií

**Odporúčaný 10-týždňový plán:**

- **1. – 2. týždeň**: Úvod (Lekcie 1 – 4)
- **3. – 4. týždeň**: Práca s údajmi (Lekcie 5 – 8)
- **5. – 6. týždeň**: Vizualizácia údajov (Lekcie 9 – 13)
- **7. – 8. týždeň**: Životný cyklus dátovej vedy (Lekcie 14 – 16)
- **9. týždeň**: Dátová veda v cloude (Lekcie 17 – 19)
- **10. týždeň**: Praktické aplikácie a záverečné projekty (Lekcia 20)

### Spustenie Docsify na prístup offline

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Hodnotenie zadaní

- Skontrolujte, či študentské notebooky obsahujú vypracované cvičenia
- Overte porozumenie podľa výsledkov kvízov
- Záverečné projekty hodnoťte podľa princípov životného cyklu dátovej vedy

### Vytváranie zadaní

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

## Práca offline

### Stiahnutie zdrojov

Pribalené lokálne súbory údajov a nainštalované knižnice Pythonu možno používať bez pripojenia k sieti. Webová stránka dokumentácie však stále načítava zdroje z CDN a vzdialené notebooky, videá, kvízy hostované inde a cvičenia Azure majú samostatné požiadavky na sieťové pripojenie. Vopred si offline otestujte plánované aktivity v triede a nepredpokladajte, že klon obsahuje všetky zdroje.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Spustenie dokumentácie lokálne

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Spustenie aplikácie s kvízmi lokálne

```bash
cd quiz-app
npm run serve
```

## Prístup k preloženému obsahu

Preklady sú dostupné vo viac ako 40 jazykoch:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Každý preklad má rovnakú štruktúru ako anglická verzia.

## Ďalšie zdroje

### Pokračujte v štúdiu s učebnými osnovami od Microsoftu

- [Strojové učenie pre začiatočníkov](https://github.com/microsoft/ML-For-Beginners): po lekciách o príprave údajov si rozšírte znalosti klasickej regresie, klasifikácie, zhlukovania a vyhodnocovania modelov.
- [AI pre začiatočníkov](https://github.com/microsoft/AI-For-Beginners): po oboznámení sa so základným pracovným postupom pri práci s údajmi preskúmajte neurónové siete, počítačové videnie a spracovanie jazyka.
- [Tvorba webových stránok pre začiatočníkov](https://github.com/microsoft/Web-Dev-For-Beginners): osvojte si HTML, CSS a JavaScript a potom rozšírte interaktívnu vizualizáciu z lekcie 13.

Ide o voliteľné ďalšie kroky, nie o predpoklady na absolvovanie každej lekcie. Cloudová vzdelávacia cesta v tomto kurze naďalej využíva **Azure Machine Learning** na klasické strojové učenie s tabuľkovými údajmi, aktuálnymi pracovnými postupmi v Studio a SDK v2; neprechádza na inú platformu AI.

### Pokračujte v učení

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Ďalšie vzdelávacie cesty
- [Centrum pre študentov](https://docs.microsoft.com/learn/student-hub) - Zdroje pre študentov
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Voliteľné komunitné fórum o AI, ktoré je oddelené od klasickej vzdelávacej cesty Azure ML v tomto kurze

### Súvisiace učebné osnovy

- [AI pre začiatočníkov](https://aka.ms/ai-beginners)
- [Strojové učenie pre začiatočníkov](https://aka.ms/ml-beginners)
- [Tvorba webových stránok pre začiatočníkov](https://aka.ms/webdev-beginners)
- [Generatívna AI pre začiatočníkov](https://aka.ms/genai-beginners)

## Získanie pomoci

- Pozrite si [TROUBLESHOOTING.md](TROUBLESHOOTING.md) kde nájdete riešenia bežných problémov
- Vyhľadajte [problémy na GitHube](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Pridajte sa na náš [Discord](https://aka.ms/ds4beginners/discord)
- Pozrite si [CONTRIBUTING.md](CONTRIBUTING.md) ak chcete nahlásiť problémy alebo prispieť

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->