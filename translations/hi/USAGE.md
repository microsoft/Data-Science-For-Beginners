# उपयोग मार्गदर्शिका

यह मार्गदर्शिका शुरुआती लोगों के लिए डेटा साइंस पाठ्यक्रम के उपयोग हेतु उदाहरण और सामान्य कार्यप्रवाह प्रदान करती है।

## विषय-सूची

- [इस पाठ्यक्रम का उपयोग कैसे करें](#how-to-use-this-curriculum)
- [पाठों के साथ काम करना](#working-with-lessons)
- [Jupyter नोटबुक के साथ काम करना](#working-with-jupyter-notebooks)
- [क्विज़ एप्लिकेशन का उपयोग करना](#using-the-quiz-application)
- [सामान्य कार्यप्रवाह](#common-workflows)
- [स्वयं सीखने वालों के लिए सुझाव](#tips-for-self-learners)
- [शिक्षकों के लिए सुझाव](#tips-for-teachers)

## इस पाठ्यक्रम का उपयोग कैसे करें

यह पाठ्यक्रम लचीले ढंग से बनाया गया है और इसका उपयोग कई तरीकों से किया जा सकता है:

- **अपनी गति से सीखना**: अपनी गति से स्वतंत्र रूप से पाठों को पूरा करें
- **कक्षा में शिक्षण**: मार्गदर्शन के साथ संरचित पाठ्यक्रम के रूप में उपयोग करें
- **अध्ययन समूह**: साथियों के साथ सहयोग करके सीखें
- **कार्यशाला प्रारूप**: गहन अल्पकालिक सीखने के सत्र

## पाठों के साथ काम करना

सीखने को अधिकतम करने के लिए प्रत्येक पाठ की संरचना एक जैसी है:

### पाठ की संरचना

1. **पाठ-पूर्व क्विज़**: अपने मौजूदा ज्ञान की जाँच करें
2. **स्केचनोट** (वैकल्पिक): प्रमुख अवधारणाओं का दृश्य सारांश
3. **वीडियो** (वैकल्पिक): अतिरिक्त वीडियो सामग्री
4. **लिखित पाठ**: मुख्य अवधारणाएँ और स्पष्टीकरण
5. **Jupyter नोटबुक**: व्यावहारिक कोडिंग अभ्यास
6. **असाइनमेंट**: सीखी हुई बातों का अभ्यास करें
7. **पाठ-पश्चात क्विज़**: अपनी समझ को मज़बूत करें

### पाठ के लिए उदाहरण कार्यप्रवाह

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

## Jupyter नोटबुक के साथ काम करना

### Jupyter शुरू करना

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### नोटबुक सेल चलाना

1. **सेल चलाएँ**: दबाएँ `Shift + Enter` या "Run" बटन पर क्लिक करें
2. **सभी सेल चलाएँ**: JupyterLab में, "Run" → "Run All Cells" चुनें
3. **कर्नेल पुनः आरंभ करें**: समस्या आने पर "Kernel" → "Restart" चुनें

### उदाहरण: नोटबुक में डेटा के साथ काम करना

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

### अपना काम सहेजना

- Jupyter समय-समय पर अपने आप सहेजता है
- हाथ से सहेजें: दबाएँ `Ctrl + S` (या `Cmd + S` macOS पर)
- आपकी प्रगति इस फ़ाइल में सहेजी जाती है `.ipynb` फ़ाइल

## क्विज़ एप्लिकेशन का उपयोग करना

### क्विज़ ऐप को स्थानीय रूप से चलाना

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### क्विज़ देना

1. पाठ-पूर्व क्विज़ हर पाठ के शीर्ष पर लिंक किए गए हैं
2. पाठ-पश्चात क्विज़ हर पाठ के अंत में लिंक किए गए हैं
3. हर क्विज़ में 3 प्रश्न होते हैं
4. क्विज़ सीखने को मज़बूत करने के लिए बनाए गए हैं, न कि हर बात की व्यापक जाँच करने के लिए

### क्विज़ क्रमांकन

- क्विज़ को 0-39 तक क्रमांकित किया गया है (कुल 40 क्विज़)
- आमतौर पर हर पाठ में एक पाठ-पूर्व और एक पाठ-पश्चात क्विज़ होता है
- क्विज़ URL में क्विज़ संख्या शामिल होती है: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## सामान्य कार्यप्रवाह

### कार्यप्रवाह 1: बिल्कुल शुरुआती लोगों के लिए मार्ग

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

### कार्यप्रवाह 2: किसी विशेष विषय पर सीखना

यदि आपकी रुचि किसी विशेष विषय में है:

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

### कार्यप्रवाह 3: परियोजना-आधारित सीखना

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### कार्यप्रवाह 4: क्लाउड-आधारित डेटा साइंस

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

इस मार्ग में Azure ML Studio और Azure ML में पारंपरिक मशीन लर्निंग का उपयोग किया जाता है
SDK v2। जनरेटिव AI एक अलग, वैकल्पिक विषय है: उपयोग करें
[शुरुआती लोगों के लिए जनरेटिव AI](https://github.com/microsoft/generative-ai-for-beginners)
जनरेटिव AI और Microsoft Foundry का परिचय पाने के लिए। इन पाठों को पूरा करने के लिए यह
पूर्वापेक्षा नहीं है।

## स्वयं सीखने वालों के लिए सुझाव

### व्यवस्थित रहें

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### नियमित अभ्यास करें

- हर दिन या सप्ताह में अभ्यास के लिए तय समय निकालें
- हर सप्ताह कम-से-कम एक पाठ पूरा करें
- समय-समय पर पिछले पाठों की समीक्षा करें

### समुदाय से जुड़ें

- इसमें शामिल हों [समर्पित Discord चैनल](https://aka.ms/foundry/discord)
- अपनी प्रगति साझा करें और प्रश्न पूछें

### अपनी परियोजनाएँ बनाएँ

पाठ पूरे करने के बाद, अवधारणाओं को अपनी परियोजनाओं में लागू करें:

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

## शिक्षकों के लिए सुझाव

### कक्षा की तैयारी

1. समीक्षा करें [for-teachers.md](for-teachers.md) विस्तृत मार्गदर्शन के लिए
2. Codespaces जैसा साझा परिवेश और असाइनमेंट प्रबंधन के लिए कोई समर्थित टूल चुनें। GitHub Classroom अगस्त 2026 में बंद कर दिया गया था; देखें [for-teachers.md](for-teachers.md).
3. संचार का एक माध्यम तय करें (Discord, Slack या Teams)

### पाठ योजना

**सुझाया गया 10-सप्ताह का कार्यक्रम:**

- **सप्ताह 1-2**: परिचय (पाठ 1-4)
- **सप्ताह 3-4**: डेटा के साथ काम करना (पाठ 5-8)
- **सप्ताह 5-6**: डेटा विज़ुअलाइज़ेशन (पाठ 9-13)
- **सप्ताह 7-8**: डेटा साइंस जीवनचक्र (पाठ 14-16)
- **सप्ताह 9**: क्लाउड डेटा साइंस (पाठ 17-19)
- **सप्ताह 10**: वास्तविक दुनिया के अनुप्रयोग और अंतिम परियोजनाएँ (पाठ 20)

### ऑफ़लाइन उपयोग के लिए Docsify चलाना

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### असाइनमेंट का मूल्यांकन

- पूरे किए गए अभ्यासों के लिए विद्यार्थियों की नोटबुक की समीक्षा करें
- क्विज़ के अंकों के माध्यम से समझ की जाँच करें
- डेटा साइंस जीवनचक्र के सिद्धांतों का उपयोग करके अंतिम परियोजनाओं का मूल्यांकन करें

### असाइनमेंट बनाना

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

## ऑफ़लाइन काम करना

### संसाधन डाउनलोड करें

साथ में दिए गए स्थानीय डेटासेट और इंस्टॉल की गई Python लाइब्रेरी का उपयोग नेटवर्क कनेक्शन के बिना किया जा सकता है। दस्तावेज़ीकरण वेबसाइट अब भी CDN एसेट लोड करती है, और दूरस्थ नोटबुक, वीडियो, कहीं और होस्ट किए गए क्विज़ तथा Azure अभ्यासों के लिए अलग-अलग नेटवर्क आवश्यकताएँ हैं। पहले से यह मानने के बजाय कि क्लोन में सभी संसाधन मौजूद हैं, अपनी नियोजित कक्षा गतिविधियों को पहले से ऑफ़लाइन जाँच लें।

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### दस्तावेज़ीकरण स्थानीय रूप से चलाएँ

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### क्विज़ ऐप स्थानीय रूप से चलाएँ

```bash
cd quiz-app
npm run serve
```

## अनुवादित सामग्री तक पहुँच

अनुवाद 40 से अधिक भाषाओं में उपलब्ध हैं:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

हर अनुवाद में अंग्रेज़ी संस्करण जैसी ही संरचना बनी रहती है।

## अतिरिक्त संसाधन

### Microsoft के पाठ्यक्रमों के साथ आगे सीखें

- [शुरुआती लोगों के लिए मशीन लर्निंग](https://github.com/microsoft/ML-For-Beginners): डेटा तैयार करने वाले पाठों के बाद पारंपरिक प्रतिगमन, वर्गीकरण, क्लस्टरिंग और मॉडल मूल्यांकन को और गहराई से सीखें।
- [शुरुआती लोगों के लिए AI](https://github.com/microsoft/AI-For-Beginners): बुनियादी डेटा कार्यप्रवाह समझने के बाद न्यूरल नेटवर्क, कंप्यूटर विज़न और भाषा प्रसंस्करण के बारे में जानें।
- [शुरुआती लोगों के लिए वेब डेवलपमेंट](https://github.com/microsoft/Web-Dev-For-Beginners): पाठ 13 के इंटरैक्टिव विज़ुअलाइज़ेशन को आगे बढ़ाने से पहले HTML, CSS और JavaScript कौशल विकसित करें।

ये वैकल्पिक अगले कदम हैं, हर पाठ की पूर्वापेक्षाएँ नहीं। इस पाठ्यक्रम का क्लाउड मार्ग अब भी **Azure Machine Learning** का उपयोग पारंपरिक सारणीबद्ध ML के लिए करता है, जिसमें मौजूदा Studio कार्यप्रवाह और SDK v2 शामिल हैं; यह किसी दूसरे AI प्लेटफ़ॉर्म पर नहीं जाता।

### सीखना जारी रखें

- [Microsoft Learn](https://docs.microsoft.com/learn/) - अतिरिक्त शिक्षण मार्ग
- [विद्यार्थी हब](https://docs.microsoft.com/learn/student-hub) - विद्यार्थियों के लिए संसाधन
- [Microsoft Foundry](https://aka.ms/foundry/forum) - वैकल्पिक AI समुदाय फ़ोरम, इस पाठ्यक्रम के पारंपरिक Azure ML मार्ग से अलग

### संबंधित पाठ्यक्रम

- [शुरुआती लोगों के लिए AI](https://aka.ms/ai-beginners)
- [शुरुआती लोगों के लिए ML](https://aka.ms/ml-beginners)
- [शुरुआती लोगों के लिए वेब डेवलपमेंट](https://aka.ms/webdev-beginners)
- [शुरुआती लोगों के लिए जनरेटिव AI](https://aka.ms/genai-beginners)

## सहायता प्राप्त करें

- देखें [TROUBLESHOOTING.md](TROUBLESHOOTING.md) सामान्य समस्याओं के लिए
- खोजें [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- हमारे [Discord](https://aka.ms/ds4beginners/discord)
- देखें [CONTRIBUTING.md](CONTRIBUTING.md) समस्याओं की रिपोर्ट करने या योगदान देने के लिए

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->