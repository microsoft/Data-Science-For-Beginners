# Průvodce používáním

Tento průvodce uvádí příklady a běžné postupy při používání vzdělávacího kurikula Data Science for Beginners.

## Obsah

- [Jak používat toto kurikulum](#how-to-use-this-curriculum)
- [Práce s lekcemi](#working-with-lessons)
- [Práce s notebooky Jupyter](#working-with-jupyter-notebooks)
- [Používání kvízové aplikace](#using-the-quiz-application)
- [Běžné pracovní postupy](#common-workflows)
- [Tipy pro samouky](#tips-for-self-learners)
- [Tipy pro učitele](#tips-for-teachers)

## Jak používat toto kurikulum

Toto kurikulum je navrženo tak, aby bylo flexibilní a dalo se používat různými způsoby:

- **Samostatné studium**: Procházejte lekce samostatně a vlastním tempem
- **Výuka ve třídě**: Použijte je jako strukturovaný kurz s výukou pod vedením učitele
- **Studijní skupiny**: Učte se společně s ostatními
- **Forma workshopu**: Intenzivní krátkodobé studijní lekce

## Práce s lekcemi

Každá lekce má jednotnou strukturu, která podporuje co nejefektivnější učení:

### Struktura lekce

1. **Kvíz před lekcí**: Ověřte si své dosavadní znalosti
2. **Vizuální poznámky** (Nepovinné): Vizuální shrnutí klíčových pojmů
3. **Video** (Nepovinné): Doplňující videoobsah
4. **Písemná lekce**: Základní pojmy a vysvětlení
5. **Notebook Jupyter**: Praktická cvičení programování
6. **Zadání**: Procvičte si, co jste se naučili
7. **Kvíz po lekci**: Upevněte si své znalosti

### Příklad postupu při lekci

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

## Práce s notebooky Jupyter

### Spuštění Jupyteru

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Spouštění buněk notebooku

1. **Spustit buňku**: Stiskněte `Shift + Enter` nebo klikněte na tlačítko „Run“
2. **Spustit všechny buňky**: V JupyterLabu vyberte „Run“ → „Run All Cells“
3. **Restartovat jádro**: Pokud narazíte na problémy, vyberte „Kernel“ → „Restart“

### Příklad: Práce s daty v notebooku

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

### Ukládání práce

- Jupyter automaticky ukládá v pravidelných intervalech
- Uložit ručně: stiskněte `Ctrl + S` (nebo `Cmd + S` v systému macOS)
- Váš pokrok se ukládá do souboru `.ipynb` soubor

## Používání kvízové aplikace

### Místní spuštění kvízové aplikace

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Vyplňování kvízů

1. Odkazy na kvízy před lekcí jsou v horní části každé lekce
2. Odkazy na kvízy po lekci jsou v dolní části každé lekce
3. Každý kvíz obsahuje 3 otázky
4. Kvízy jsou určeny k upevnění znalostí, nikoli k vyčerpávajícímu testování

### Číslování kvízů

- Kvízy jsou očíslovány od 0 do 39 (Celkem 40 kvízů)
- Každá lekce má obvykle kvíz před lekcí i po ní
- Adresy URL kvízů obsahují jejich číslo: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Běžné pracovní postupy

### Postup 1: Cesta pro úplné začátečníky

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

### Postup 2: Studium konkrétního tématu

Pokud vás zajímá konkrétní téma:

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

### Postup 3: Učení založené na projektech

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Postup 4: Datová věda v cloudu

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Tato cesta využívá klasické strojové učení v Azure ML Studio a Azure ML
SDK v2. Generativní AI je samostatné nepovinné téma: použijte
[Generativní AI pro začátečníky](https://github.com/microsoft/generative-ai-for-beginners)
jako úvod do generativní AI a Microsoft Foundry. Není to
předpoklad pro dokončení těchto lekcí.

## Tipy pro samouky

### Udržujte si přehled

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Pravidelně procvičujte

- Vyhraďte si každý den nebo týden čas na studium
- Dokončete alespoň jednu lekci týdně
- Pravidelně si opakujte předchozí lekce

### Zapojte se do komunity

- Připojte se na [vyhrazený kanál na Discordu](https://aka.ms/foundry/discord)
- Sdílejte svůj pokrok a pokládejte otázky

### Vytvářejte vlastní projekty

Po dokončení lekcí uplatněte získané poznatky ve vlastních projektech:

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

## Tipy pro učitele

### Příprava výuky

1. Projděte si [for-teachers.md](for-teachers.md) s podrobnými pokyny
2. Zvolte sdílené prostředí, například Codespaces, a podporovaný nástroj pro správu zadání. GitHub Classroom byl vyřazen v srpnu 2026; viz [for-teachers.md](for-teachers.md).
3. Zřiďte komunikační kanál (Discord, Slack nebo Teams)

### Plánování lekcí

**Doporučený plán na 10 týdnů:**

- **1.–2. týden**: Úvod (Lekce 1–4)
- **3.–4. týden**: Práce s daty (Lekce 5–8)
- **5.–6. týden**: Vizualizace dat (Lekce 9–13)
- **7.–8. týden**: Životní cyklus datové vědy (Lekce 14–16)
- **9. týden**: Datová věda v cloudu (Lekce 17–19)
- **10. týden**: Aplikace v reálném světě a závěrečné projekty (Lekce 20)

### Spuštění Docsify pro offline přístup

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Hodnocení zadání

- Zkontrolujte, zda studenti dokončili cvičení v noteboocích
- Ověřte porozumění podle výsledků kvízů
- Zhodnoťte závěrečné projekty podle principů životního cyklu datové vědy

### Vytváření zadání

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

## Práce offline

### Stažení prostředků

Přibalené místní datové sady a nainstalované knihovny Pythonu lze používat bez připojení k síti. Web dokumentace stále načítá prostředky ze sítí CDN a vzdálené notebooky, videa, kvízy hostované jinde i cvičení Azure mají vlastní požadavky na připojení. Předem si offline vyzkoušejte plánované aktivity ve třídě a nepředpokládejte, že klon obsahuje všechny potřebné prostředky.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Místní spuštění dokumentace

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Místní spuštění kvízové aplikace

```bash
cd quiz-app
npm run serve
```

## Přístup k přeloženému obsahu

Překlady jsou k dispozici ve více než 40 jazycích:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Každý překlad zachovává stejnou strukturu jako anglická verze.

## Další zdroje

### Pokračujte ve studiu s kurikuly Microsoftu

- [Strojové učení pro začátečníky](https://github.com/microsoft/ML-For-Beginners): po lekcích o přípravě dat si prohloubíte znalosti klasické regrese, klasifikace, shlukování a vyhodnocování modelů.
- [AI pro začátečníky](https://github.com/microsoft/AI-For-Beginners): po osvojení základních postupů práce s daty prozkoumáte neuronové sítě, počítačové vidění a zpracování jazyka.
- [Vývoj webových aplikací pro začátečníky](https://github.com/microsoft/Web-Dev-For-Beginners): osvojte si HTML, CSS a JavaScript, než rozšíříte interaktivní vizualizaci z lekce 13.

Jde o nepovinné další kroky, nikoli o předpoklady pro každou lekci. Cloudová cesta v tomto kurzu nadále využívá **Azure Machine Learning** pro klasické tabulkové strojové učení s aktuálními postupy v Studio a SDK v2; nepřechází na jinou platformu AI.

### Pokračujte v učení

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Další studijní cesty
- [Studentské centrum](https://docs.microsoft.com/learn/student-hub) - Zdroje pro studenty
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Nepovinné komunitní fórum o AI, oddělené od klasické cesty Azure ML v tomto kurzu

### Související kurikula

- [AI pro začátečníky](https://aka.ms/ai-beginners)
- [Strojové učení pro začátečníky](https://aka.ms/ml-beginners)
- [Vývoj webových aplikací pro začátečníky](https://aka.ms/webdev-beginners)
- [Generativní AI pro začátečníky](https://aka.ms/genai-beginners)

## Kde získat pomoc

- Podívejte se do souboru [TROUBLESHOOTING.md](TROUBLESHOOTING.md) s běžnými problémy
- Prohledejte [problémy na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Připojte se na [Discord](https://aka.ms/ds4beginners/discord)
- Projděte si soubor [CONTRIBUTING.md](CONTRIBUTING.md) a nahlaste problémy nebo přispějte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->