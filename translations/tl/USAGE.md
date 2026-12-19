# Gabay sa Paggamit

Nagbibigay ang gabay na ito ng mga halimbawa at karaniwang daloy ng trabaho para sa paggamit ng kurikulum na Data Science for Beginners.

## Talaan ng mga Nilalaman

- [Paano Gamitin ang Kurikulum na Ito](#how-to-use-this-curriculum)
- [Paggamit ng mga Aralin](#working-with-lessons)
- [Paggamit ng mga Jupyter Notebook](#working-with-jupyter-notebooks)
- [Paggamit ng Quiz Application](#using-the-quiz-application)
- [Mga Karaniwang Daloy ng Trabaho](#common-workflows)
- [Mga Tip para sa mga Nag-aaral nang Mag-isa](#tips-for-self-learners)
- [Mga Tip para sa mga Guro](#tips-for-teachers)

## Paano Gamitin ang Kurikulum na Ito

Dinisenyo ang kurikulum na ito upang maging flexible at magamit sa iba’t ibang paraan:

- **Pag-aaral sa sariling bilis**: Pag-aralan ang mga aralin nang mag-isa sa sarili mong bilis
- **Pagtuturo sa silid-aralan**: Gamitin bilang organisadong kurso na may gabay ng guro
- **Mga pangkat sa pag-aaral**: Makipagtulungan sa mga kapwa mag-aaral
- **Pormat na workshop**: Masinsing mga sesyon ng pag-aaral sa maikling panahon

## Paggamit ng mga Aralin

May pare-parehong kayarian ang bawat aralin upang mapahusay ang pagkatuto:

### Kayarian ng Aralin

1. **Pagsusulit bago ang aralin**: Subukin ang dati mo nang kaalaman
2. **Sketchnote** (Opsyonal): Biswal na buod ng mahahalagang konsepto
3. **Video** (Opsyonal): Karagdagang nilalaman sa video
4. **Nakasulat na Aralin**: Mga pangunahing konsepto at paliwanag
5. **Jupyter Notebook**: Mga pagsasanay sa coding na aktuwal na gagawin
6. **Takdang-aralin**: Isagawa ang iyong natutuhan
7. **Pagsusulit pagkatapos ng aralin**: Patatagin ang iyong pag-unawa

### Halimbawang Daloy ng Trabaho para sa Isang Aralin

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

## Paggamit ng mga Jupyter Notebook

### Pagsisimula sa Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Pagpapatakbo ng mga Cell sa Notebook

1. **Magpatakbo ng isang cell**: Pindutin ang `Shift + Enter` o i-click ang button na "Run"
2. **Patakbuhin ang lahat ng cell**: Sa JupyterLab, piliin ang "Run" → "Run All Cells"
3. **I-restart ang kernel**: Piliin ang "Kernel" → "Restart" kung makaranas ka ng mga problema

### Halimbawa: Paggamit ng Data sa isang Notebook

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

### Pag-save ng Iyong Ginawa

- Awtomatikong nagse-save ang Jupyter nang pana-panahon
- Manu-manong mag-save: Pindutin ang `Ctrl + S` (o `Cmd + S` sa macOS)
- Naka-save ang iyong progreso sa `.ipynb` file

## Paggamit ng Quiz Application

### Pagpapatakbo ng Quiz App nang Lokal

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Pagsagot sa mga Pagsusulit

1. May mga link papunta sa mga pagsusulit bago ang aralin sa itaas ng bawat aralin
2. May mga link papunta sa mga pagsusulit pagkatapos ng aralin sa ibaba ng bawat aralin
3. May 3 tanong ang bawat pagsusulit
4. Dinisenyo ang mga pagsusulit upang patibayin ang pagkatuto, hindi upang lubusang subukin ang kaalaman

### Pagkakasunod-sunod ng mga Pagsusulit

- May bilang na 0-39 ang mga pagsusulit (40 na pagsusulit lahat)
- Karaniwang may pagsusulit bago at pagkatapos ang bawat aralin
- Kasama sa mga URL ng pagsusulit ang numero ng pagsusulit: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Mga Karaniwang Daloy ng Trabaho

### Daloy ng Trabaho 1: Landas para sa Ganap na Baguhan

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

### Daloy ng Trabaho 2: Pag-aaral ng Partikular na Paksa

Kung interesado ka sa isang partikular na paksa:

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

### Daloy ng Trabaho 3: Pag-aaral na Nakabatay sa Proyekto

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Daloy ng Trabaho 4: Data Science na Nakabatay sa Cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Gumagamit ang landas na ito ng klasikong machine learning sa Azure ML Studio at sa Azure ML
SDK v2. Hiwalay at opsyonal na paksa ang Generative AI: gamitin ang
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
para sa panimula sa generative AI at Microsoft Foundry. Hindi ito
kinakailangan upang matapos ang mga araling ito.

## Mga Tip para sa mga Nag-aaral nang Mag-isa

### Maging Organisado

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Regular na Magsanay

- Maglaan ng oras bawat araw o linggo para sa pag-aaral
- Tapusin ang kahit isang aralin bawat linggo
- Balikan paminsan-minsan ang mga naunang aralin

### Makilahok sa Komunidad

- Sumali sa [nakalaang Discord channel](https://aka.ms/foundry/discord)
- Ibahagi ang iyong progreso at magtanong

### Bumuo ng Sarili Mong mga Proyekto

Pagkatapos ng mga aralin, gamitin ang mga konsepto sa sarili mong mga proyekto:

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

## Mga Tip para sa mga Guro

### Paghahanda ng Silid-aralan

1. Basahin ang [for-teachers.md](for-teachers.md) para sa detalyadong gabay
2. Pumili ng pinagsasaluhang kapaligiran, gaya ng Codespaces, at suportadong tool sa pamamahala ng mga takdang-aralin. Itinigil ang GitHub Classroom noong Agosto 2026; tingnan ang [for-teachers.md](for-teachers.md).
3. Magtatag ng channel para sa komunikasyon (Discord, Slack, o Teams)

### Pagpaplano ng Aralin

**Iminungkahing Iskedyul na 10 Linggo:**

- **Linggo 1-2**: Panimula (Mga Aralin 1-4)
- **Linggo 3-4**: Paggamit ng Data (Mga Aralin 5-8)
- **Linggo 5-6**: Paglalarawan sa Data (Mga Aralin 9-13)
- **Linggo 7-8**: Siklo ng Buhay ng Data Science (Mga Aralin 14-16)
- **Linggo 9**: Data Science sa Cloud (Mga Aralin 17-19)
- **Linggo 10**: Mga Aplikasyon sa Tunay na Mundo at mga Panghuling Proyekto (Aralin 20)

### Pagpapatakbo ng Docsify para Magamit nang Walang Internet

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Pagmamarka ng mga Takdang-aralin

- Suriin ang mga notebook ng mag-aaral kung nakumpleto ang mga pagsasanay
- Suriin ang pag-unawa batay sa mga marka sa pagsusulit
- Suriin ang mga panghuling proyekto gamit ang mga prinsipyo ng siklo ng buhay ng data science

### Paglikha ng mga Takdang-aralin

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

## Paggamit nang Walang Internet

### Pag-download ng mga Resource

Magagamit nang walang koneksyon sa network ang mga lokal na dataset na kasama sa package at ang mga naka-install na Python library. Naglo-load pa rin ng mga CDN asset ang website ng dokumentasyon, at may magkakahiwalay na kinakailangan sa network ang mga remote notebook, video, pagsusulit na naka-host sa ibang lugar, at mga pagsasanay sa Azure. Subukan muna ang mga nakaplano mong gawain sa silid-aralan habang walang internet; huwag ipagpalagay na kasama sa na-clone na repositoryo ang lahat ng resource.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Patakbuhin nang Lokal ang Dokumentasyon

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Patakbuhin nang Lokal ang Quiz App

```bash
cd quiz-app
npm run serve
```

## Pag-access sa Isinaling Nilalaman

May mga salin sa mahigit 40 wika:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Kapareho ng bersiyong Ingles ang kayarian ng bawat salin.

## Mga Karagdagang Resource

### Magpatuloy sa mga kurikulum ng Microsoft

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): palalimin ang kaalaman sa klasikong regression, classification, clustering, at pagsusuri ng modelo pagkatapos ng mga aralin tungkol sa paghahanda ng data.
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): tuklasin ang mga neural network, computer vision, at pagpoproseso ng wika kapag naunawaan mo na ang mga pangunahing daloy ng trabaho sa data.
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): matuto ng HTML, CSS, at JavaScript bago palawakin ang interactive na visualization sa aralin 13.

Opsyonal ang mga susunod na hakbang na ito at hindi kinakailangan sa bawat aralin. Nanatiling nakabatay sa **Azure Machine Learning** ang cloud track ng kursong ito para sa klasikong tabular ML, gamit ang kasalukuyang mga daloy ng trabaho sa Studio at SDK v2; hindi ito lilipat sa ibang platform ng AI.

### Magpatuloy sa Pag-aaral

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Karagdagang mga landas sa pag-aaral
- [Student Hub](https://docs.microsoft.com/learn/student-hub) - Mga resource para sa mga mag-aaral
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Opsyonal na forum ng komunidad tungkol sa AI, hiwalay sa klasikong Azure ML track ng kursong ito

### Mga Kaugnay na Kurikulum

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## Paghingi ng Tulong

- Tingnan ang [TROUBLESHOOTING.md](TROUBLESHOOTING.md) para sa mga karaniwang problema
- Maghanap sa [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Sumali sa aming [Discord](https://aka.ms/ds4beginners/discord)
- Tingnan ang [CONTRIBUTING.md](CONTRIBUTING.md) upang mag-ulat ng mga problema o mag-ambag

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->