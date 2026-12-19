# Mwongozo wa Matumizi

Mwongozo huu unatoa mifano na mtiririko wa kawaida wa kazi kwa kutumia mtaala wa Sayansi ya Data kwa Wanaoanza.

## Yaliyomo

- [Jinsi ya Kutumia Mtaala Huu](#how-to-use-this-curriculum)
- [Kufanya Kazi na Masomo](#working-with-lessons)
- [Kufanya Kazi na Daftari za Jupyter](#working-with-jupyter-notebooks)
- [Kutumia Programu ya Maswali](#using-the-quiz-application)
- [Mtiririko wa Kawaida wa Kazi](#common-workflows)
- [Vidokezo kwa Wanaojifunza Binafsi](#tips-for-self-learners)
- [Vidokezo kwa Walimu](#tips-for-teachers)

## Jinsi ya Kutumia Mtaala Huu

Mtaala huu umeundwa uweze kunyumbulika na kutumiwa kwa njia mbalimbali:

- **Kujifunza kwa kasi yako mwenyewe**: Jifunze masomo kwa kujitegemea, kwa kasi yako mwenyewe
- **Mafunzo darasani**: Tumia kama kozi iliyopangwa yenye maelekezo ya mwalimu
- **Vikundi vya kujifunza**: Jifunzeni pamoja na wenzako
- **Muundo wa warsha**: Vipindi vifupi vya kujifunza kwa kina

## Kufanya Kazi na Masomo

Kila somo lina muundo unaofanana ili kuongeza ufanisi wa kujifunza:

### Muundo wa Somo

1. **Jaribio la Kabla ya Somo**: Pima maarifa yako ya awali
2. **Mchoro wa Muhtasari** (Si lazima): Muhtasari wa kuona wa dhana muhimu
3. **Video** (Si lazima): Maudhui ya ziada ya video
4. **Somo Lililoandikwa**: Dhana kuu na maelezo yake
5. **Daftari la Jupyter**: Mazoezi ya vitendo ya kuandika msimbo
6. **Kazi**: Fanyia mazoezi yale uliyojifunza
7. **Jaribio la Baada ya Somo**: Imarisha uelewa wako

### Mfano wa Mtiririko wa Kazi wa Somo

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

## Kufanya Kazi na Daftari za Jupyter

### Kuanzisha Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Kuendesha Visanduku vya Daftari

1. **Tekeleza kisanduku**: Bonyeza `Shift + Enter` au bofya kitufe cha "Run"
2. **Tekeleza visanduku vyote**: Katika JupyterLab, chagua "Run" → "Run All Cells"
3. **Anzisha upya kernel**: Chagua "Kernel" → "Restart" ukikumbana na matatizo

### Mfano: Kufanya Kazi na Data katika Daftari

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

### Kuhifadhi Kazi Yako

- Jupyter huhifadhi kiotomatiki mara kwa mara
- Hifadhi mwenyewe: Bonyeza `Ctrl + S` (au `Cmd + S` kwenye macOS)
- Maendeleo yako yamehifadhiwa katika `.ipynb` faili

## Kutumia Programu ya Maswali

### Kuendesha Programu ya Maswali Ndani ya Kompyuta Yako

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Kufanya Majaribio

1. Viungo vya majaribio ya kabla ya somo viko juu ya kila somo
2. Viungo vya majaribio ya baada ya somo viko chini ya kila somo
3. Kila jaribio lina maswali 3
4. Majaribio yamekusudiwa kuimarisha ujifunzaji, si kupima kila kitu kwa kina

### Uwekaji Nambari wa Majaribio

- Majaribio yana nambari kuanzia 0 hadi 39 (Jumla ya majaribio 40)
- Kwa kawaida kila somo lina jaribio la kabla na la baada
- URL za majaribio zinajumuisha nambari ya jaribio: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Mtiririko wa Kawaida wa Kazi

### Mtiririko wa Kazi wa 1: Njia ya Wanaoanza Kabisa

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

### Mtiririko wa Kazi wa 2: Kujifunza Mada Maalum

Ikiwa unapendezwa na mada maalum:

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

### Mtiririko wa Kazi wa 3: Kujifunza kwa Kutegemea Miradi

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Mtiririko wa Kazi wa 4: Sayansi ya Data kwenye Wingu

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Njia hii hutumia ujifunzaji wa mashine wa kawaida katika Azure ML Studio na Azure ML
SDK v2. AI zalishi ni mada tofauti na ya hiari: tumia
[AI Zalishi kwa Wanaoanza](https://github.com/microsoft/generative-ai-for-beginners)
kwa utangulizi wa AI zalishi na Microsoft Foundry. Hili si
sharti la kukamilisha masomo haya.

## Vidokezo kwa Wanaojifunza Binafsi

### Jipange

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Fanya Mazoezi Mara kwa Mara

- Tenga muda maalum kila siku au kila wiki
- Kamilisha angalau somo moja kwa wiki
- Pitia masomo yaliyotangulia mara kwa mara

### Shiriki na Jumuiya

- Jiunge na [chaneli maalum ya Discord](https://aka.ms/foundry/discord)
- Shiriki maendeleo yako na uulize maswali

### Tengeneza Miradi Yako Mwenyewe

Baada ya kukamilisha masomo, tumia dhana ulizojifunza katika miradi yako binafsi:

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

## Vidokezo kwa Walimu

### Maandalizi ya Darasa

1. Pitia [for-teachers.md](for-teachers.md) kwa mwongozo wa kina
2. Chagua mazingira ya pamoja, kama Codespaces, na zana inayotumika ya kusimamia kazi. GitHub Classroom ilisitishwa mnamo Agosti 2026; tazama [for-teachers.md](for-teachers.md).
3. Weka chaneli ya mawasiliano (Discord, Slack, au Teams)

### Kupanga Masomo

**Ratiba Inayopendekezwa ya Wiki 10:**

- **Wiki 1-2**: Utangulizi (Masomo 1-4)
- **Wiki 3-4**: Kufanya Kazi na Data (Masomo 5-8)
- **Wiki 5-6**: Uwasilishaji wa Data kwa Vielelezo (Masomo 9-13)
- **Wiki 7-8**: Mzunguko wa Maisha wa Sayansi ya Data (Masomo 14-16)
- **Wiki ya 9**: Sayansi ya Data kwenye Wingu (Masomo 17-19)
- **Wiki ya 10**: Matumizi ya Ulimwengu Halisi na Miradi ya Mwisho (Somo la 20)

### Kuendesha Docsify ili Kufikia Bila Mtandao

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Kukagua Kazi

- Kagua daftari za wanafunzi ili kuona kama mazoezi yamekamilika
- Pima uelewa kwa kutumia alama za majaribio
- Tathmini miradi ya mwisho kwa kutumia kanuni za mzunguko wa maisha wa sayansi ya data

### Kuunda Kazi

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

## Kufanya Kazi Bila Mtandao

### Pakua Rasilimali

Seti za data za ndani zilizounganishwa na maktaba za Python zilizosakinishwa zinaweza kutumiwa bila muunganisho wa mtandao. Tovuti ya nyaraka bado hupakia vipengee kutoka CDN, na daftari za mbali, video, majaribio yanayopangishwa kwingineko, na mazoezi ya Azure yana mahitaji tofauti ya mtandao. Jaribu mapema shughuli za darasani unazopanga kufanya bila mtandao badala ya kudhani kuwa nakala iliyopakuliwa ina rasilimali zote.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Endesha Nyaraka Kwenye Kompyuta Yako

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Endesha Programu ya Maswali Kwenye Kompyuta Yako

```bash
cd quiz-app
npm run serve
```

## Kufikia Maudhui Yaliyotafsiriwa

Tafsiri zinapatikana katika lugha zaidi ya 40:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Kila tafsiri ina muundo uleule wa toleo la Kiingereza.

## Rasilimali za Ziada

### Endelea na mitaala ya Microsoft

- [Kujifunza kwa Mashine kwa Wanaoanza](https://github.com/microsoft/ML-For-Beginners): boresha maarifa kuhusu urejeshaji, uainishaji, upangaji katika makundi na tathmini ya modeli za kawaida baada ya masomo ya maandalizi ya data.
- [AI kwa Wanaoanza](https://github.com/microsoft/AI-For-Beginners): jifunze kuhusu mitandao ya neva, kuona kwa kompyuta na uchakataji wa lugha baada ya kuelewa mtiririko wa msingi wa kazi za data.
- [Utengenezaji wa Tovuti kwa Wanaoanza](https://github.com/microsoft/Web-Dev-For-Beginners): jenga ujuzi wa HTML, CSS na JavaScript kabla ya kupanua uwasilishaji shirikishi wa somo la 13.

Hatua hizi zinazofuata ni za hiari, si sharti la kila somo. Njia ya wingu katika kozi hii bado hutumia **Azure Machine Learning** kwa ML ya kawaida ya data ya jedwali, kwa kutumia mitiririko ya sasa ya kazi ya Studio na SDK v2; haihamii kwenye jukwaa tofauti la AI.

### Endelea Kujifunza

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Njia za ziada za kujifunza
- [Kituo cha Wanafunzi](https://docs.microsoft.com/learn/student-hub) - Rasilimali za wanafunzi
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Jukwaa la jumuiya ya AI la hiari, tofauti na njia ya kawaida ya Azure ML ya kozi hii

### Mitaala Inayohusiana

- [AI kwa Wanaoanza](https://aka.ms/ai-beginners)
- [ML kwa Wanaoanza](https://aka.ms/ml-beginners)
- [Utengenezaji wa Tovuti kwa Wanaoanza](https://aka.ms/webdev-beginners)
- [AI Zalishi kwa Wanaoanza](https://aka.ms/genai-beginners)

## Kupata Usaidizi

- Angalia [TROUBLESHOOTING.md](TROUBLESHOOTING.md) kwa matatizo ya kawaida
- Tafuta katika [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Jiunge na [Discord](https://aka.ms/ds4beginners/discord)
- Pitia [CONTRIBUTING.md](CONTRIBUTING.md) ili kuripoti matatizo au kuchangia

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->