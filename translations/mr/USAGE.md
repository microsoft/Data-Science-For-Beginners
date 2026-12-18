# वापर मार्गदर्शक

हा मार्गदर्शक नवशिक्यांसाठी डेटा सायन्स अभ्यासक्रम वापरण्याची उदाहरणे आणि सामान्य कार्यप्रवाह देतो.

## अनुक्रमणिका

- [हा अभ्यासक्रम कसा वापरावा](#how-to-use-this-curriculum)
- [धड्यांसह काम करणे](#working-with-lessons)
- [Jupyter नोटबुकसह काम करणे](#working-with-jupyter-notebooks)
- [क्विझ अनुप्रयोग वापरणे](#using-the-quiz-application)
- [सामान्य कार्यप्रवाह](#common-workflows)
- [स्वतः शिकणाऱ्यांसाठी टिपा](#tips-for-self-learners)
- [शिक्षकांसाठी टिपा](#tips-for-teachers)

## हा अभ्यासक्रम कसा वापरावा

हा अभ्यासक्रम लवचिक पद्धतीने वापरता यावा म्हणून तयार केला आहे आणि तो अनेक प्रकारे वापरता येतो:

- **स्वतःच्या गतीने शिकणे**: धडे स्वतंत्रपणे, स्वतःच्या गतीने पूर्ण करा
- **वर्गातील अध्यापन**: मार्गदर्शित अध्यापनासह संरचित अभ्यासक्रम म्हणून वापरा
- **अभ्यास गट**: सहकाऱ्यांसोबत मिळून शिका
- **कार्यशाळा स्वरूप**: अल्पकालीन सघन अध्ययन सत्रे

## धड्यांसह काम करणे

शिकणे अधिक परिणामकारक करण्यासाठी प्रत्येक धड्याची रचना एकसारखी आहे:

### धड्याची रचना

1. **धड्यापूर्वीची क्विझ**: तुमच्या विद्यमान ज्ञानाची चाचणी घ्या
2. **स्केच नोट** (ऐच्छिक): मुख्य संकल्पनांचा दृश्यात्मक सारांश
3. **व्हिडिओ** (ऐच्छिक): पूरक व्हिडिओ सामग्री
4. **लिखित धडा**: मुख्य संकल्पना आणि स्पष्टीकरणे
5. **Jupyter नोटबुक**: प्रत्यक्ष कोडिंगचे सराव
6. **असाइनमेंट**: तुम्ही शिकलेल्या गोष्टींचा सराव करा
7. **धड्यानंतरची क्विझ**: तुमची समज दृढ करा

### धड्यासाठी उदाहरणार्थ कार्यप्रवाह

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

## Jupyter नोटबुकसह काम करणे

### Jupyter सुरू करणे

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### नोटबुकमधील सेल चालवणे

1. **सेल चालवा**: दाबा `Shift + Enter` किंवा “Run” बटणावर क्लिक करा
2. **सर्व सेल चालवा**: JupyterLab मध्ये, “Run” → “Run All Cells” निवडा
3. **कर्नल रीस्टार्ट करा**: समस्या आल्यास “Kernel” → “Restart” निवडा

### उदाहरण: नोटबुकमध्ये डेटासह काम करणे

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

### तुमचे काम जतन करणे

- Jupyter ठरावीक वेळाने आपोआप जतन करते
- स्वतः जतन करण्यासाठी दाबा: `Ctrl + S` (किंवा `Cmd + S` macOS वर)
- तुमची प्रगती या फाइलमध्ये जतन होते `.ipynb` फाइल

## क्विझ अनुप्रयोग वापरणे

### क्विझ अॅप स्थानिक पातळीवर चालवणे

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### क्विझ देणे

1. धड्याच्या सुरुवातीला धड्यापूर्वीच्या क्विझच्या लिंक्स दिलेल्या असतात
2. धड्याच्या शेवटी धड्यानंतरच्या क्विझच्या लिंक्स दिलेल्या असतात
3. प्रत्येक क्विझमध्ये 3 प्रश्न असतात
4. क्विझचा उद्देश शिकणे दृढ करणे हा आहे; सर्वसमावेशक परीक्षा घेणे हा नाही

### क्विझ क्रमांक

- क्विझचे क्रमांक 0-39 आहेत (एकूण 40 क्विझ)
- सामान्यतः प्रत्येक धड्याला धड्यापूर्वीची आणि धड्यानंतरची क्विझ असते
- क्विझच्या URL मध्ये क्विझ क्रमांक असतो: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## सामान्य कार्यप्रवाह

### कार्यप्रवाह 1: पूर्ण नवशिक्यांसाठीचा मार्ग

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

### कार्यप्रवाह 2: विशिष्ट विषयाचे अध्ययन

तुम्हाला एखाद्या विशिष्ट विषयात रस असल्यास:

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

### कार्यप्रवाह 3: प्रकल्पाधारित अध्ययन

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### कार्यप्रवाह 4: क्लाउड-आधारित डेटा सायन्स

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

या मार्गात Azure ML Studio आणि Azure ML मधील पारंपरिक मशीन लर्निंग वापरले जाते
SDK v2. जनरेटिव्ह AI हा वेगळा, ऐच्छिक विषय आहे: वापरा
[नवशिक्यांसाठी जनरेटिव्ह AI](https://github.com/microsoft/generative-ai-for-beginners)
जनरेटिव्ह AI आणि Microsoft Foundry ची ओळख करून घेण्यासाठी. हे
हे धडे पूर्ण करण्यासाठी पूर्वअट नाही.

## स्वतः शिकणाऱ्यांसाठी टिपा

### नियोजनबद्ध राहा

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### नियमित सराव करा

- दररोज किंवा दर आठवड्याला ठरावीक वेळ राखून ठेवा
- दर आठवड्याला किमान एक धडा पूर्ण करा
- मागील धड्यांची वेळोवेळी उजळणी करा

### समुदायाशी सहभागी व्हा

- सामील व्हा: [समर्पित Discord चॅनेल](https://aka.ms/foundry/discord)
- तुमची प्रगती शेअर करा आणि प्रश्न विचारा

### स्वतःचे प्रकल्प तयार करा

धडे पूर्ण केल्यानंतर, संकल्पना वैयक्तिक प्रकल्पांमध्ये वापरा:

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

## शिक्षकांसाठी टिपा

### वर्गाची तयारी

1. पहा [for-teachers.md](for-teachers.md) तपशीलवार मार्गदर्शनासाठी
2. Codespaces सारखे सामायिक वातावरण आणि समर्थित असाइनमेंट-व्यवस्थापन साधन निवडा. GitHub Classroom ऑगस्ट 2026 मध्ये बंद झाले; यासाठी पहा [for-teachers.md](for-teachers.md).
3. संवादाचे माध्यम निश्चित करा (Discord, Slack किंवा Teams)

### धड्यांचे नियोजन

**सुचवलेले 10 आठवड्यांचे वेळापत्रक:**

- **आठवडा 1-2**: परिचय (धडे 1-4)
- **आठवडा 3-4**: डेटासह काम करणे (धडे 5-8)
- **आठवडा 5-6**: डेटाचे दृश्यीकरण (धडे 9-13)
- **आठवडा 7-8**: डेटा सायन्स जीवनचक्र (धडे 14-16)
- **आठवडा 9**: क्लाउड डेटा सायन्स (धडे 17-19)
- **आठवडा 10**: वास्तविक जगातील उपयोग आणि अंतिम प्रकल्प (धडा 20)

### ऑफलाइन वापरासाठी Docsify चालवणे

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### असाइनमेंटचे मूल्यमापन

- विद्यार्थ्यांच्या नोटबुकमधील पूर्ण केलेले सराव तपासा
- क्विझच्या गुणांद्वारे समज तपासा
- डेटा सायन्स जीवनचक्राच्या तत्त्वांचा वापर करून अंतिम प्रकल्पांचे मूल्यमापन करा

### असाइनमेंट तयार करणे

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

## ऑफलाइन काम करणे

### संसाधने डाउनलोड करा

एकत्रित स्थानिक डेटासेट आणि स्थापित Python लायब्ररी नेटवर्क कनेक्शनशिवाय वापरता येतात. दस्तऐवजीकरण वेबसाइटसाठी अजूनही CDN मालमत्ता लोड होतात; तसेच रिमोट नोटबुक, व्हिडिओ, इतरत्र होस्ट केलेल्या क्विझ आणि Azure सराव यांसाठी नेटवर्कच्या स्वतंत्र आवश्यकता आहेत. क्लोनमध्ये प्रत्येक संसाधन आहे असे गृहीत धरण्याऐवजी, नियोजित वर्गातील उपक्रम आधीच ऑफलाइन तपासा.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### दस्तऐवजीकरण स्थानिक पातळीवर चालवा

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### क्विझ अॅप स्थानिक पातळीवर चालवा

```bash
cd quiz-app
npm run serve
```

## अनुवादित सामग्री वापरणे

40 हून अधिक भाषांमध्ये अनुवाद उपलब्ध आहेत:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

प्रत्येक अनुवादात इंग्रजी आवृत्तीची रचना कायम ठेवली आहे.

## अतिरिक्त संसाधने

### Microsoft अभ्यासक्रमांसह पुढे सुरू ठेवा

- [नवशिक्यांसाठी मशीन लर्निंग](https://github.com/microsoft/ML-For-Beginners): डेटा तयार करण्याच्या धड्यांनंतर पारंपरिक प्रतिगमन, वर्गीकरण, क्लस्टरिंग आणि मॉडेल मूल्यमापन यांचा अधिक सखोल अभ्यास करा.
- [नवशिक्यांसाठी AI](https://github.com/microsoft/AI-For-Beginners): मूलभूत डेटा कार्यप्रवाह समजल्यानंतर न्यूरल नेटवर्क, संगणक दृष्टी आणि भाषा प्रक्रिया यांचा अभ्यास करा.
- [नवशिक्यांसाठी वेब विकास](https://github.com/microsoft/Web-Dev-For-Beginners): धडा 13 मधील परस्परसंवादी दृश्यीकरणाचा विस्तार करण्यापूर्वी HTML, CSS आणि JavaScript कौशल्ये विकसित करा.

हे ऐच्छिक पुढील टप्पे आहेत; प्रत्येक धड्यासाठी त्या पूर्वअटी नाहीत. या अभ्यासक्रमातील क्लाउड मार्गात **Azure Machine Learning** पारंपरिक सारणीबद्ध ML साठी वापरले जाते; यात सध्याचे Studio कार्यप्रवाह आणि SDK v2 वापरले जातात, तसेच वेगळ्या AI प्लॅटफॉर्मकडे वळत नाही.

### शिकत राहा

- [Microsoft Learn](https://docs.microsoft.com/learn/) - अतिरिक्त शिक्षण मार्ग
- [विद्यार्थी केंद्र](https://docs.microsoft.com/learn/student-hub) - विद्यार्थ्यांसाठी संसाधने
- [Microsoft Foundry](https://aka.ms/foundry/forum) - ऐच्छिक AI समुदाय मंच; या अभ्यासक्रमाच्या पारंपरिक Azure ML मार्गापासून वेगळा

### संबंधित अभ्यासक्रम

- [नवशिक्यांसाठी AI](https://aka.ms/ai-beginners)
- [नवशिक्यांसाठी ML](https://aka.ms/ml-beginners)
- [नवशिक्यांसाठी वेब विकास](https://aka.ms/webdev-beginners)
- [नवशिक्यांसाठी जनरेटिव्ह AI](https://aka.ms/genai-beginners)

## मदत मिळवा

- तपासा [TROUBLESHOOTING.md](TROUBLESHOOTING.md) सामान्य समस्यांसाठी
- शोधा [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- सामील व्हा [Discord](https://aka.ms/ds4beginners/discord)
- पहा [CONTRIBUTING.md](CONTRIBUTING.md) समस्या कळवण्यासाठी किंवा योगदान देण्यासाठी

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->