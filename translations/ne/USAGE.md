# प्रयोग निर्देशिका

यो निर्देशिकामा Data Science for Beginners पाठ्यक्रम प्रयोग गर्ने उदाहरणहरू र सामान्य कार्यप्रवाहहरू दिइएका छन्।

## विषयसूची

- [यो पाठ्यक्रम कसरी प्रयोग गर्ने](#how-to-use-this-curriculum)
- [पाठहरूसँग काम गर्ने](#working-with-lessons)
- [Jupyter Notebook हरूसँग काम गर्ने](#working-with-jupyter-notebooks)
- [क्विज एप्लिकेसन प्रयोग गर्ने](#using-the-quiz-application)
- [सामान्य कार्यप्रवाहहरू](#common-workflows)
- [आफैँ सिक्नेहरूका लागि सुझावहरू](#tips-for-self-learners)
- [शिक्षकहरूका लागि सुझावहरू](#tips-for-teachers)

## यो पाठ्यक्रम कसरी प्रयोग गर्ने

यो पाठ्यक्रम लचिलो हुने गरी बनाइएको छ र यसलाई विभिन्न तरिकाले प्रयोग गर्न सकिन्छ:

- **आफ्नै गतिमा सिकाइ**: आफ्नो गतिमा स्वतन्त्र रूपमा पाठहरू अध्ययन गर्नुहोस्
- **कक्षाकोठामा शिक्षण**: मार्गनिर्देशनसहितको संरचित पाठ्यक्रमका रूपमा प्रयोग गर्नुहोस्
- **अध्ययन समूहहरू**: सहपाठीहरूसँग मिलेर सिक्नुहोस्
- **कार्यशाला ढाँचा**: छोटो अवधिका गहन सिकाइ सत्रहरू

## पाठहरूसँग काम गर्ने

सिकाइलाई अधिकतम बनाउन प्रत्येक पाठको संरचना समान हुन्छ:

### पाठको संरचना

1. **पाठअघिको क्विज**: तपाईंलाई पहिल्यै भएको ज्ञान जाँच्नुहोस्
2. **स्केच नोट** (वैकल्पिक): मुख्य अवधारणाहरूको दृश्य सारांश
3. **भिडियो** (वैकल्पिक): थप भिडियो सामग्री
4. **लिखित पाठ**: मुख्य अवधारणा र व्याख्याहरू
5. **Jupyter Notebook**: आफैँले कोड गर्ने अभ्यासहरू
6. **असाइनमेन्ट**: तपाईंले सिकेका कुराको अभ्यास गर्नुहोस्
7. **पाठपछिको क्विज**: आफ्नो बुझाइलाई अझ बलियो बनाउनुहोस्

### पाठका लागि उदाहरण कार्यप्रवाह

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

## Jupyter Notebook हरूसँग काम गर्ने

### Jupyter सुरु गर्ने

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Notebook का सेलहरू चलाउने

1. **सेल कार्यान्वयन गर्ने**: थिच्नुहोस् `Shift + Enter` वा “Run” बटनमा क्लिक गर्नुहोस्
2. **सबै सेलहरू कार्यान्वयन गर्ने**: JupyterLab मा, “Run” → “Run All Cells” छान्नुहोस्
3. **कर्नेल पुनः सुरु गर्ने**: समस्या आएमा “Kernel” → “Restart” छान्नुहोस्

### उदाहरण: Notebook मा डेटासँग काम गर्ने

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

### आफ्नो काम सुरक्षित गर्ने

- Jupyter ले समयसमयमा स्वतः सुरक्षित गर्छ
- म्यानुअल रूपमा सुरक्षित गर्न थिच्नुहोस् `Ctrl + S` (वा `Cmd + S` macOS मा)
- तपाईंको प्रगति यसमा सुरक्षित हुन्छ `.ipynb` फाइल

## क्विज एप्लिकेसन प्रयोग गर्ने

### क्विज एप स्थानीय रूपमा चलाउने

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### क्विज दिने

1. पाठअघिका क्विजहरू प्रत्येक पाठको माथि लिङ्क गरिएका हुन्छन्
2. पाठपछिका क्विजहरू प्रत्येक पाठको तल लिङ्क गरिएका हुन्छन्
3. प्रत्येक क्विजमा 3 वटा प्रश्न हुन्छन्
4. क्विजहरू सिकाइलाई बलियो बनाउनका लागि बनाइएका हुन्, सबै कुरा विस्तृत रूपमा जाँच्नका लागि होइनन्

### क्विज नम्बर

- क्विजहरूलाई 0-39 सम्म नम्बर दिइएको छ (जम्मा 40 वटा क्विज)
- प्रत्येक पाठमा सामान्यतया पाठअघिको र पाठपछिको क्विज हुन्छ
- क्विजका URL मा क्विज नम्बर समावेश हुन्छ: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## सामान्य कार्यप्रवाहहरू

### कार्यप्रवाह 1: पूर्ण शुरुआतीका लागि मार्ग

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

### कार्यप्रवाह 2: विषयविशेष सिकाइ

यदि तपाईंलाई कुनै खास विषयमा रुचि छ भने:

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

### कार्यप्रवाह 3: परियोजनामा आधारित सिकाइ

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### कार्यप्रवाह 4: क्लाउडमा आधारित Data Science

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

यो मार्गले Azure ML Studio र Azure ML मा परम्परागत मेसिन लर्निङ प्रयोग गर्छ
SDK v2। Generative AI छुट्टै वैकल्पिक विषय हो: प्रयोग गर्नुहोस्
[शुरुआतीहरूका लागि Generative AI](https://github.com/microsoft/generative-ai-for-beginners)
generative AI र Microsoft Foundry को परिचयका लागि। यी पाठहरू पूरा गर्न यो
पूर्वापेक्षा होइन।

## आफैँ सिक्नेहरूका लागि सुझावहरू

### व्यवस्थित रहनुहोस्

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### नियमित अभ्यास गर्नुहोस्

- प्रत्येक दिन वा हप्ता निश्चित समय छुट्याउनुहोस्
- प्रत्येक हप्ता कम्तीमा एउटा पाठ पूरा गर्नुहोस्
- अघिल्ला पाठहरू समयसमयमा दोहोर्‍याएर हेर्नुहोस्

### समुदायसँग सहभागी हुनुहोस्

- यसमा सामेल हुनुहोस् [सम्बन्धित Discord च्यानल](https://aka.ms/foundry/discord)
- आफ्नो प्रगति साझा गर्नुहोस् र प्रश्नहरू सोध्नुहोस्

### आफ्नै परियोजनाहरू बनाउनुहोस्

पाठहरू पूरा गरेपछि, अवधारणाहरूलाई व्यक्तिगत परियोजनाहरूमा प्रयोग गर्नुहोस्:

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

## शिक्षकहरूका लागि सुझावहरू

### कक्षाकोठाको तयारी

1. हेर्नुहोस् [for-teachers.md](for-teachers.md) विस्तृत मार्गदर्शनका लागि
2. Codespaces जस्तो साझा वातावरण र समर्थित असाइनमेन्ट व्यवस्थापन उपकरण छान्नुहोस्। GitHub Classroom अगस्ट 2026 मा बन्द गरिएको थियो; हेर्नुहोस् [for-teachers.md](for-teachers.md).
3. सञ्चारका लागि एउटा माध्यम तय गर्नुहोस् (Discord, Slack वा Teams)

### पाठ योजना

**सुझाव गरिएको 10-हप्ते तालिका:**

- **हप्ता 1-2**: परिचय (पाठ 1-4)
- **हप्ता 3-4**: डेटासँग काम गर्ने (पाठ 5-8)
- **हप्ता 5-6**: डेटा दृश्यीकरण (पाठ 9-13)
- **हप्ता 7-8**: Data Science जीवनचक्र (पाठ 14-16)
- **हप्ता 9**: क्लाउड Data Science (पाठ 17-19)
- **हप्ता 10**: वास्तविक संसारका प्रयोगहरू र अन्तिम परियोजनाहरू (पाठ 20)

### अफलाइन पहुँचका लागि Docsify चलाउने

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### असाइनमेन्टको मूल्याङ्कन

- पूरा गरिएका अभ्यासहरूका लागि विद्यार्थीका Notebook हरू हेर्नुहोस्
- क्विजका अङ्कमार्फत बुझाइ जाँच्नुहोस्
- Data Science जीवनचक्रका सिद्धान्तहरू प्रयोग गरेर अन्तिम परियोजनाहरूको मूल्याङ्कन गर्नुहोस्

### असाइनमेन्टहरू तयार गर्ने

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

## अफलाइन काम गर्ने

### स्रोतहरू डाउनलोड गर्ने

सँगै समावेश गरिएका स्थानीय डेटासेट र स्थापित Python लाइब्रेरीहरू नेटवर्क जडानबिना प्रयोग गर्न सकिन्छ। दस्तावेजीकरण वेबसाइटले अझै पनि CDN का स्रोतहरू लोड गर्छ, र टाढाका Notebook, भिडियो, अन्यत्र होस्ट गरिएका क्विज तथा Azure अभ्यासका लागि छुट्टै नेटवर्क जडान आवश्यक हुन्छ। तपाईंले क्लोनमा सबै स्रोत छन् भनी अनुमान गर्नुको सट्टा, अफलाइन अवस्थामा कक्षाका गतिविधिहरू पहिले नै परीक्षण गर्नुहोस्।

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### दस्तावेजीकरण स्थानीय रूपमा चलाउने

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### क्विज एप स्थानीय रूपमा चलाउने

```bash
cd quiz-app
npm run serve
```

## अनुवादित सामग्री पहुँच गर्ने

अनुवादहरू 40 भन्दा बढी भाषामा उपलब्ध छन्:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

प्रत्येक अनुवादले अंग्रेजी संस्करणकै संरचना कायम राख्छ।

## थप स्रोतहरू

### Microsoft का पाठ्यक्रमहरूबाट सिकाइ जारी राख्नुहोस्

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): डेटा तयारीका पाठहरूपछि परम्परागत regression, classification, clustering र मोडेल मूल्याङ्कनलाई अझ गहिराइमा अध्ययन गर्नुहोस्।
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): आधारभूत डेटा कार्यप्रवाह बुझेपछि neural network, computer vision र भाषा प्रशोधनबारे जान्नुहोस्।
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): पाठ 13 को अन्तरक्रियात्मक दृश्यीकरणलाई विस्तार गर्नुअघि HTML, CSS र JavaScript सीपहरू विकास गर्नुहोस्।

यी वैकल्पिक अर्को चरणहरू हुन्, हरेक पाठका लागि पूर्वापेक्षा होइनन्। यस पाठ्यक्रमको क्लाउड मार्गमा **Azure Machine Learning** परम्परागत tabular ML का लागि प्रयोग गरिन्छ; यसमा हालका Studio कार्यप्रवाह र SDK v2 समावेश छन्, र यो अर्को AI प्लेटफर्ममा सर्दैन।

### सिकाइ जारी राख्नुहोस्

- [Microsoft Learn](https://docs.microsoft.com/learn/) - थप सिकाइ मार्गहरू
- [विद्यार्थी केन्द्र](https://docs.microsoft.com/learn/student-hub) - विद्यार्थीहरूका लागि स्रोतहरू
- [Microsoft Foundry](https://aka.ms/foundry/forum) - वैकल्पिक AI समुदाय मञ्च, यस पाठ्यक्रमको परम्परागत Azure ML मार्गभन्दा अलग

### सम्बन्धित पाठ्यक्रमहरू

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## सहयोग प्राप्त गर्ने

- हेर्नुहोस् [TROUBLESHOOTING.md](TROUBLESHOOTING.md) सामान्य समस्याहरूका लागि
- खोज्नुहोस् [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- सामेल हुनुहोस् [Discord](https://aka.ms/ds4beginners/discord)
- हेर्नुहोस् [CONTRIBUTING.md](CONTRIBUTING.md) समस्या रिपोर्ट गर्न वा योगदान दिनका लागि

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->