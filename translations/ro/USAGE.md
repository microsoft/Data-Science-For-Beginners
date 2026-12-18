# Ghid de utilizare

Acest ghid oferă exemple și fluxuri de lucru uzuale pentru utilizarea programei Data Science for Beginners.

## Cuprins

- [Cum se utilizează această programă](#how-to-use-this-curriculum)
- [Lucrul cu lecțiile](#working-with-lessons)
- [Lucrul cu notebookurile Jupyter](#working-with-jupyter-notebooks)
- [Utilizarea aplicației de chestionare](#using-the-quiz-application)
- [Fluxuri de lucru uzuale](#common-workflows)
- [Sfaturi pentru cei care învață individual](#tips-for-self-learners)
- [Sfaturi pentru profesori](#tips-for-teachers)

## Cum se utilizează această programă

Această programă este concepută să fie flexibilă și poate fi utilizată în mai multe moduri:

- **Învățare în ritm propriu**: Parcurgeți lecțiile pe cont propriu, în ritmul dorit
- **Predare la clasă**: Utilizați programa ca pe un curs structurat, cu îndrumare
- **Grupuri de studiu**: Învățați în colaborare cu colegii
- **Format de atelier**: Sesiuni intensive de învățare pe termen scurt

## Lucrul cu lecțiile

Fiecare lecție urmează o structură consecventă pentru a maximiza învățarea:

### Structura lecției

1. **Chestionar înainte de lecție**: Testează-ți cunoștințele actuale
2. **Schiță vizuală** (Opțional): rezumat vizual al conceptelor-cheie
3. **Videoclip** (Opțional): conținut video suplimentar
4. **Lecție scrisă**: Concepte și explicații de bază
5. **Notebook Jupyter**: Exerciții practice de programare
6. **Temă**: Exersează ceea ce ai învățat
7. **Chestionar după lecție**: Consolidează-ți înțelegerea

### Exemplu de flux de lucru pentru o lecție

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

## Lucrul cu notebookurile Jupyter

### Pornirea Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Executarea celulelor din notebook

1. **Execută o celulă**: Apasă `Shift + Enter` sau fă clic pe butonul „Run”
2. **Execută toate celulele**: În JupyterLab, selectează „Run” → „Run All Cells”
3. **Repornește nucleul**: Selectează „Kernel” → „Restart” dacă întâmpini probleme

### Exemplu: lucrul cu date într-un notebook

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

### Salvarea lucrului

- Jupyter salvează automat periodic
- Salvează manual: apasă `Ctrl + S` (sau `Cmd + S` pe macOS)
- Progresul tău este salvat în fișierul `.ipynb` fișier

## Utilizarea aplicației de chestionare

### Rularea locală a aplicației de chestionare

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Susținerea chestionarelor

1. Chestionarele de dinaintea lecției sunt legate în partea de sus a fiecărei lecții
2. Chestionarele de după lecție sunt legate în partea de jos a fiecărei lecții
3. Fiecare chestionar are 3 întrebări
4. Chestionarele sunt concepute pentru a consolida învățarea, nu pentru a testa exhaustiv

### Numerotarea chestionarelor

- Chestionarele sunt numerotate de la 0 la 39 (40 de chestionare în total)
- De obicei, fiecare lecție are un chestionar înainte și unul după
- Adresele URL ale chestionarelor includ numărul acestora: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Fluxuri de lucru uzuale

### Fluxul de lucru 1: parcursul complet pentru începători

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

### Fluxul de lucru 2: învățare axată pe un anumit subiect

Dacă te interesează un anumit subiect:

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

### Fluxul de lucru 3: învățare bazată pe proiecte

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Fluxul de lucru 4: știința datelor în cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Acest parcurs utilizează învățarea automată clasică în Azure ML Studio și Azure ML
SDK v2. IA generativă este un subiect separat și opțional: folosește
[IA generativă pentru începători](https://github.com/microsoft/generative-ai-for-beginners)
pentru o introducere în IA generativă și Microsoft Foundry. Nu este o
condiție prealabilă pentru parcurgerea acestor lecții.

## Sfaturi pentru cei care învață individual

### Organizează-te

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Exersează cu regularitate

- Rezervă-ți timp dedicat în fiecare zi sau săptămână
- Parcurge cel puțin o lecție pe săptămână
- Recapitulează periodic lecțiile anterioare

### Implică-te în comunitate

- Alătură-te canalului Discord [dedicat](https://aka.ms/foundry/discord)
- Împărtășește-ți progresul și pune întrebări

### Creează-ți propriile proiecte

După ce termini lecțiile, aplică conceptele în proiecte personale:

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

## Sfaturi pentru profesori

### Pregătirea clasei

1. Consultă [for-teachers.md](for-teachers.md) pentru instrucțiuni detaliate
2. Alege un mediu comun, precum Codespaces, și un instrument acceptat de gestionare a temelor. GitHub Classroom a fost retras în august 2026; consultă [for-teachers.md](for-teachers.md).
3. Stabilește un canal de comunicare (Discord, Slack sau Teams)

### Planificarea lecțiilor

**Program sugerat pentru 10 săptămâni:**

- **Săptămânile 1-2**: Introducere (Lecțiile 1-4)
- **Săptămânile 3-4**: Lucrul cu datele (Lecțiile 5-8)
- **Săptămânile 5-6**: Vizualizarea datelor (Lecțiile 9-13)
- **Săptămânile 7-8**: Ciclul de viață al științei datelor (Lecțiile 14-16)
- **Săptămâna 9**: Știința datelor în cloud (Lecțiile 17-19)
- **Săptămâna 10**: Aplicații din lumea reală și proiecte finale (Lecția 20)

### Rularea Docsify pentru acces offline

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Evaluarea temelor

- Examinează notebookurile elevilor pentru a verifica exercițiile completate
- Verifică înțelegerea pe baza punctajelor la chestionare
- Evaluează proiectele finale folosind principiile ciclului de viață al științei datelor

### Crearea temelor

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

## Lucrul offline

### Descărcarea resurselor

Seturile de date locale incluse și bibliotecile Python instalate pot fi folosite fără conexiune la rețea. Site-ul documentației încarcă în continuare resurse CDN, iar notebookurile la distanță, videoclipurile, chestionarele găzduite în alte locații și exercițiile Azure au cerințe de rețea separate. Testează dinainte activitățile planificate pentru clasă în modul offline, în loc să presupui că o clonă include toate resursele.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Rularea locală a documentației

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Rularea locală a aplicației de chestionare

```bash
cd quiz-app
npm run serve
```

## Accesarea conținutului tradus

Traducerile sunt disponibile în peste 40 de limbi:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Fiecare traducere păstrează aceeași structură ca versiunea în limba engleză.

## Resurse suplimentare

### Continuă cu programele Microsoft

- [Învățare automată pentru începători](https://github.com/microsoft/ML-For-Beginners): aprofundează regresia clasică, clasificarea, gruparea și evaluarea modelelor după lecțiile despre pregătirea datelor.
- [IA pentru începători](https://github.com/microsoft/AI-For-Beginners): explorează rețelele neuronale, viziunea computerizată și procesarea limbajului după ce înțelegi fluxul fundamental de lucru cu datele.
- [Dezvoltare web pentru începători](https://github.com/microsoft/Web-Dev-For-Beginners): dobândește cunoștințe de HTML, CSS și JavaScript înainte de a extinde vizualizarea interactivă din lecția 13.

Aceștia sunt pași opționali pentru continuarea învățării, nu condiții prealabile pentru fiecare lecție. Parcursul cloud din acest curs rămâne axat pe **Azure Machine Learning** pentru învățarea automată clasică pe date tabelare, cu fluxuri de lucru actuale în Studio și SDK v2; nu trece la o altă platformă de IA.

### Continuă să înveți

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Parcursuri suplimentare de învățare
- [Centrul pentru elevi](https://docs.microsoft.com/learn/student-hub) - Resurse pentru elevi
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Forum opțional al comunității de IA, separat de parcursul Azure ML clasic al acestui curs

### Programe conexe

- [IA pentru începători](https://aka.ms/ai-beginners)
- [Învățare automată pentru începători](https://aka.ms/ml-beginners)
- [Dezvoltare web pentru începători](https://aka.ms/webdev-beginners)
- [IA generativă pentru începători](https://aka.ms/genai-beginners)

## Obținerea ajutorului

- Consultă [TROUBLESHOOTING.md](TROUBLESHOOTING.md) pentru probleme frecvente
- Caută în [problemele GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Alătură-te comunității noastre de pe [Discord](https://aka.ms/ds4beginners/discord)
- Consultă [CONTRIBUTING.md](CONTRIBUTING.md) pentru a raporta probleme sau a contribui

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->