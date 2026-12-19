# பயன்பாட்டு வழிகாட்டி

தொடக்கநிலையாளர்களுக்கான தரவு அறிவியல் பாடத்திட்டத்தைப் பயன்படுத்துவதற்கான எடுத்துக்காட்டுகளையும் பொதுவான பணிப்பாய்வுகளையும் இந்த வழிகாட்டி வழங்குகிறது.

## உள்ளடக்க அட்டவணை

- [இந்தப் பாடத்திட்டத்தை எவ்வாறு பயன்படுத்துவது](#how-to-use-this-curriculum)
- [பாடங்களுடன் செயல்படுதல்](#working-with-lessons)
- [Jupyter நோட்புக்குகளுடன் செயல்படுதல்](#working-with-jupyter-notebooks)
- [வினாடி வினா செயலியைப் பயன்படுத்துதல்](#using-the-quiz-application)
- [பொதுவான பணிப்பாய்வுகள்](#common-workflows)
- [சுயமாகக் கற்பவர்களுக்கான உதவிக்குறிப்புகள்](#tips-for-self-learners)
- [ஆசிரியர்களுக்கான உதவிக்குறிப்புகள்](#tips-for-teachers)

## இந்தப் பாடத்திட்டத்தை எவ்வாறு பயன்படுத்துவது

இந்தப் பாடத்திட்டம் நெகிழ்வான வகையில் வடிவமைக்கப்பட்டுள்ளது; இதைப் பல்வேறு வழிகளில் பயன்படுத்தலாம்:

- **சுயவேகக் கற்றல்**: உங்கள் சொந்த வேகத்தில் பாடங்களைத் தனியாகப் படியுங்கள்
- **வகுப்பறை கற்பித்தல்**: வழிகாட்டுதலுடன் கூடிய கட்டமைக்கப்பட்ட பாடத்திட்டமாகப் பயன்படுத்துங்கள்
- **கற்றல் குழுக்கள்**: சக மாணவர்களுடன் இணைந்து கற்றுக்கொள்ளுங்கள்
- **பட்டறை வடிவம்**: குறுகிய காலத் தீவிரக் கற்றல் அமர்வுகள்

## பாடங்களுடன் செயல்படுதல்

கற்றலை அதிகரிப்பதற்காக ஒவ்வொரு பாடமும் ஒரே சீரான கட்டமைப்பைப் பின்பற்றுகிறது:

### பாடத்தின் கட்டமைப்பு

1. **பாடத்திற்கு முந்தைய வினாடி வினா**: உங்களுக்குத் தெரிந்தவற்றைச் சோதித்துப் பாருங்கள்
2. **வரைபடக் குறிப்பு** (விருப்பத்தேர்வு): முக்கியக் கருத்துகளின் காட்சிச் சுருக்கம்
3. **காணொளி** (விருப்பத்தேர்வு): துணைக் காணொளி உள்ளடக்கம்
4. **எழுத்து வடிவிலான பாடம்**: முக்கியக் கருத்துகளும் விளக்கங்களும்
5. **Jupyter நோட்புக்**: நேரடியாகச் செய்து பார்க்கும் குறியீட்டுப் பயிற்சிகள்
6. **பணி**: நீங்கள் கற்றவற்றைப் பயிற்சி செய்யுங்கள்
7. **பாடத்திற்குப் பிந்தைய வினாடி வினா**: உங்கள் புரிதலை வலுப்படுத்துங்கள்

### ஒரு பாடத்திற்கான எடுத்துக்காட்டுப் பணிப்பாய்வு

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

## Jupyter நோட்புக்குகளுடன் செயல்படுதல்

### Jupyter-ஐத் தொடங்குதல்

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### நோட்புக் கலங்களை இயக்குதல்

1. **ஒரு கலத்தை இயக்குதல்**: அழுத்தவும் `Shift + Enter` அல்லது "Run" பொத்தானைக் கிளிக் செய்யவும்
2. **அனைத்து கலங்களையும் இயக்குதல்**: JupyterLab-இல், "Run" → "Run All Cells" என்பதைத் தேர்ந்தெடுக்கவும்
3. **கர்னலை மறுதொடக்கம் செய்தல்**: சிக்கல்கள் ஏற்பட்டால், "Kernel" → "Restart" என்பதைத் தேர்ந்தெடுக்கவும்

### எடுத்துக்காட்டு: நோட்புக்கில் தரவுடன் செயல்படுதல்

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

### உங்கள் வேலையைச் சேமித்தல்

- Jupyter அவ்வப்போது தானாகவே சேமிக்கும்
- கைமுறையாகச் சேமிக்க: அழுத்தவும் `Ctrl + S` (அல்லது `Cmd + S` macOS-இல்)
- உங்கள் முன்னேற்றம் இந்தக் கோப்பில் சேமிக்கப்படும் `.ipynb` கோப்பு

## வினாடி வினா செயலியைப் பயன்படுத்துதல்

### வினாடி வினா செயலியை உள்ளூரில் இயக்குதல்

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### வினாடி வினாக்களில் பங்கேற்றல்

1. ஒவ்வொரு பாடத்தின் மேல்பகுதியிலும் பாடத்திற்கு முந்தைய வினாடி வினாக்களுக்கான இணைப்புகள் உள்ளன
2. ஒவ்வொரு பாடத்தின் கீழ்ப்பகுதியிலும் பாடத்திற்குப் பிந்தைய வினாடி வினாக்களுக்கான இணைப்புகள் உள்ளன
3. ஒவ்வொரு வினாடி வினாவிலும் 3 கேள்விகள் உள்ளன
4. வினாடி வினாக்கள் கற்றலை வலுப்படுத்துவதற்காக வடிவமைக்கப்பட்டுள்ளன; முழுமையாகச் சோதிப்பதற்காக அல்ல

### வினாடி வினா எண்கள்

- வினாடி வினாக்களுக்கு 0-39 வரை எண்கள் வழங்கப்பட்டுள்ளன (மொத்தம் 40 வினாடி வினாக்கள்)
- ஒவ்வொரு பாடத்திற்கும் பொதுவாக, பாடத்திற்கு முந்தைய மற்றும் பிந்தைய வினாடி வினாக்கள் இருக்கும்
- வினாடி வினா URL-களில் வினாடி வினா எண் இடம்பெறும்: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## பொதுவான பணிப்பாய்வுகள்

### பணிப்பாய்வு 1: தொடக்கநிலையாளர்களுக்கான முழுமையான பாதை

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

### பணிப்பாய்வு 2: குறிப்பிட்ட தலைப்பைக் கற்றல்

குறிப்பிட்ட தலைப்பில் உங்களுக்கு ஆர்வம் இருந்தால்:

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

### பணிப்பாய்வு 3: திட்ட அடிப்படையிலான கற்றல்

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### பணிப்பாய்வு 4: மேக அடிப்படையிலான தரவு அறிவியல்

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

இந்தப் பாதையில் Azure ML Studio மற்றும் Azure ML-இல் பாரம்பரிய இயந்திரக் கற்றல் பயன்படுத்தப்படுகிறது
SDK v2. உருவாக்கும் AI என்பது தனியான, விருப்பத்தேர்வுத் தலைப்பு: பயன்படுத்தவும்
[தொடக்கநிலையாளர்களுக்கான உருவாக்கும் AI](https://github.com/microsoft/generative-ai-for-beginners)
உருவாக்கும் AI மற்றும் Microsoft Foundry பற்றிய அறிமுகத்திற்கு. இந்தப் பாடங்களை முடிப்பதற்கு இது
முன்தேவையல்ல.

## சுயமாகக் கற்பவர்களுக்கான உதவிக்குறிப்புகள்

### ஒழுங்காக இருங்கள்

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### தொடர்ந்து பயிற்சி செய்யுங்கள்

- ஒவ்வொரு நாளும் அல்லது வாரமும் பயிற்சிக்கென நேரம் ஒதுக்குங்கள்
- வாரத்திற்கு குறைந்தது ஒரு பாடத்தையாவது முடிக்கவும்
- முந்தைய பாடங்களை அவ்வப்போது மீளாய்வு செய்யுங்கள்

### சமூகத்துடன் ஈடுபடுங்கள்

- சேருங்கள் [இதற்கென உள்ள Discord சேனலில்](https://aka.ms/foundry/discord)
- உங்கள் முன்னேற்றத்தைப் பகிர்ந்து, கேள்விகளைக் கேளுங்கள்

### உங்கள் சொந்தத் திட்டங்களை உருவாக்குங்கள்

பாடங்களை முடித்த பிறகு, தனிப்பட்ட திட்டங்களில் கருத்துகளைப் பயன்படுத்திப் பாருங்கள்:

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

## ஆசிரியர்களுக்கான உதவிக்குறிப்புகள்

### வகுப்பறை அமைப்பு

1. பார்க்கவும் [for-teachers.md](for-teachers.md) விரிவான வழிகாட்டுதலுக்கு
2. Codespaces போன்ற பகிரப்பட்ட சூழலையும் ஆதரிக்கப்படும் பணி மேலாண்மைக் கருவியையும் தேர்ந்தெடுக்கவும். GitHub Classroom ஆகஸ்ட் 2026-இல் நிறுத்தப்பட்டது; பார்க்கவும் [for-teachers.md](for-teachers.md).
3. தகவல் தொடர்புக்கான ஒரு வழியை அமைக்கவும் (Discord, Slack அல்லது Teams)

### பாடத் திட்டமிடல்

**பரிந்துரைக்கப்படும் 10 வார அட்டவணை:**

- **வாரம் 1-2**: அறிமுகம் (பாடங்கள் 1-4)
- **வாரம் 3-4**: தரவுடன் செயல்படுதல் (பாடங்கள் 5-8)
- **வாரம் 5-6**: தரவு காட்சிப்படுத்தல் (பாடங்கள் 9-13)
- **வாரம் 7-8**: தரவு அறிவியல் வாழ்க்கைச் சுழற்சி (பாடங்கள் 14-16)
- **வாரம் 9**: மேகத் தரவு அறிவியல் (பாடங்கள் 17-19)
- **வாரம் 10**: நிஜ உலகப் பயன்பாடுகளும் இறுதித் திட்டங்களும் (பாடம் 20)

### ஆஃப்லைன் அணுகலுக்காக Docsify-ஐ இயக்குதல்

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### பணிகளை மதிப்பிடுதல்

- பயிற்சிகள் முடிக்கப்பட்டுள்ளனவா என மாணவர்களின் நோட்புக்குகளைப் பாருங்கள்
- வினாடி வினா மதிப்பெண்கள் மூலம் புரிதலைச் சரிபாருங்கள்
- தரவு அறிவியல் வாழ்க்கைச் சுழற்சிக் கொள்கைகளைப் பயன்படுத்தி இறுதித் திட்டங்களை மதிப்பிடுங்கள்

### பணிகளை உருவாக்குதல்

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

## ஆஃப்லைனில் செயல்படுதல்

### வளங்களைப் பதிவிறக்குதல்

தொகுப்புடன் வழங்கப்படும் உள்ளூர் தரவுத்தொகுப்புகளையும் நிறுவப்பட்ட Python நூலகங்களையும் இணைய இணைப்பின்றிப் பயன்படுத்தலாம். ஆவணப்படுத்தல் இணையதளம் இன்னும் CDN வளங்களை ஏற்றுகிறது; தொலைநிலை நோட்புக்குகள், காணொளிகள், வேறு இடங்களில் வழங்கப்படும் வினாடி வினாக்கள், Azure பயிற்சிகள் ஆகியவற்றுக்குத் தனித்தனி இணையத் தேவைகள் உள்ளன. உங்கள் வகுப்பறைச் செயல்பாடுகளை முன்கூட்டியே ஆஃப்லைனில் சோதித்துப் பாருங்கள்; ஒரு குளோனில் எல்லா வளங்களும் உள்ளன என்று கருத வேண்டாம்.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### ஆவணங்களை உள்ளூரில் இயக்குதல்

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### வினாடி வினா செயலியை உள்ளூரில் இயக்குதல்

```bash
cd quiz-app
npm run serve
```

## மொழிபெயர்க்கப்பட்ட உள்ளடக்கத்தை அணுகுதல்

40-க்கும் மேற்பட்ட மொழிகளில் மொழிபெயர்ப்புகள் கிடைக்கின்றன:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

ஒவ்வொரு மொழிபெயர்ப்பும் ஆங்கிலப் பதிப்பின் அதே கட்டமைப்பைப் பின்பற்றுகிறது.

## கூடுதல் வளங்கள்

### Microsoft பாடத்திட்டங்களுடன் தொடருங்கள்

- [தொடக்கநிலையாளர்களுக்கான இயந்திரக் கற்றல்](https://github.com/microsoft/ML-For-Beginners): தரவைத் தயாரிக்கும் பாடங்களுக்குப் பிறகு, பாரம்பரிய பின்னடைவு, வகைப்பாடு, தொகுப்பாக்கம் மற்றும் மாதிரி மதிப்பீடு ஆகியவற்றை மேலும் ஆழமாகக் கற்றுக்கொள்ளுங்கள்.
- [தொடக்கநிலையாளர்களுக்கான AI](https://github.com/microsoft/AI-For-Beginners): அடிப்படைத் தரவுப் பணிப்பாய்வைப் புரிந்துகொண்ட பிறகு, நரம்பியல் வலைப்பின்னல்கள், கணினிப் பார்வை மற்றும் மொழிச் செயலாக்கம் ஆகியவற்றை ஆராயுங்கள்.
- [தொடக்கநிலையாளர்களுக்கான இணைய மேம்பாடு](https://github.com/microsoft/Web-Dev-For-Beginners): பாடம் 13-இன் ஊடாடும் காட்சிப்படுத்தலை விரிவுபடுத்துவதற்கு முன் HTML, CSS மற்றும் JavaScript திறன்களை வளர்த்துக்கொள்ளுங்கள்.

இவை விருப்பத்தேர்வான அடுத்த படிகள்; ஒவ்வொரு பாடத்திற்கும் முன்தேவைகள் அல்ல. இந்தப் பாடத்திட்டத்தின் மேகப் பாதை தொடர்ந்து **Azure Machine Learning** பாரம்பரிய அட்டவணைத் தரவு ML-க்காகப் பயன்படுத்துகிறது; தற்போதைய Studio பணிப்பாய்வுகளையும் SDK v2-ஐயும் கொண்டுள்ளது. இது வேறொரு AI தளத்திற்கு மாறுவதில்லை.

### கற்றலைத் தொடருங்கள்

- [Microsoft Learn](https://docs.microsoft.com/learn/) - கூடுதல் கற்றல் பாதைகள்
- [மாணவர் மையம்](https://docs.microsoft.com/learn/student-hub) - மாணவர்களுக்கான வளங்கள்
- [Microsoft Foundry](https://aka.ms/foundry/forum) - விருப்பத்தேர்வான AI சமூக மன்றம்; இந்தப் பாடத்திட்டத்தின் பாரம்பரிய Azure ML பாதையிலிருந்து தனியானது

### தொடர்புடைய பாடத்திட்டங்கள்

- [தொடக்கநிலையாளர்களுக்கான AI](https://aka.ms/ai-beginners)
- [தொடக்கநிலையாளர்களுக்கான ML](https://aka.ms/ml-beginners)
- [தொடக்கநிலையாளர்களுக்கான இணைய மேம்பாடு](https://aka.ms/webdev-beginners)
- [தொடக்கநிலையாளர்களுக்கான உருவாக்கும் AI](https://aka.ms/genai-beginners)

## உதவி பெறுதல்

- பார்க்கவும் [TROUBLESHOOTING.md](TROUBLESHOOTING.md) பொதுவான சிக்கல்களுக்கு
- தேடவும் [GitHub சிக்கல்கள்](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- சேருங்கள் [Discord-இல்](https://aka.ms/ds4beginners/discord)
- பார்க்கவும் [CONTRIBUTING.md](CONTRIBUTING.md) சிக்கல்களைப் புகாரளிக்க அல்லது பங்களிக்க

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->