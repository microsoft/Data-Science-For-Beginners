# استعمال کی رہنما

یہ رہنما Data Science for Beginners نصاب کے استعمال کے لیے مثالیں اور عام طریقۂ کار فراہم کرتی ہے۔

## فہرستِ مضامین

- [اس نصاب کو کیسے استعمال کریں](#how-to-use-this-curriculum)
- [اسباق کے ساتھ کام کرنا](#working-with-lessons)
- [Jupyter Notebooks کے ساتھ کام کرنا](#working-with-jupyter-notebooks)
- [کوئز ایپلیکیشن استعمال کرنا](#using-the-quiz-application)
- [عام طریقۂ کار](#common-workflows)
- [خود سیکھنے والوں کے لیے تجاویز](#tips-for-self-learners)
- [اساتذہ کے لیے تجاویز](#tips-for-teachers)

## اس نصاب کو کیسے استعمال کریں

یہ نصاب لچکدار انداز میں ترتیب دیا گیا ہے اور اسے کئی طریقوں سے استعمال کیا جا سکتا ہے:

- **اپنی رفتار سے سیکھنا**: اسباق کو اپنی رفتار سے خود مکمل کریں
- **کلاس روم میں تدریس**: رہنمائی کے ساتھ تدریس پر مبنی منظم کورس کے طور پر استعمال کریں
- **مطالعے کے گروپ**: ساتھیوں کے ساتھ مل کر سیکھیں
- **ورکشاپ کی صورت**: مختصر مدت کے گہری مطالعے کے سیشن

## اسباق کے ساتھ کام کرنا

سیکھنے کو زیادہ سے زیادہ مؤثر بنانے کے لیے ہر سبق کا ڈھانچہ یکساں ہے:

### سبق کا ڈھانچہ

1. **سبق سے پہلے کا کوئز**: اپنے موجودہ علم کو جانچیں
2. **اسکیچ نوٹ** (اختیاری): اہم تصورات کا بصری خلاصہ
3. **ویڈیو** (اختیاری): اضافی ویڈیو مواد
4. **تحریری سبق**: بنیادی تصورات اور وضاحتیں
5. **Jupyter Notebook**: عملی کوڈنگ کی مشقیں
6. **اسائنمنٹ**: جو کچھ سیکھا ہے اس کی مشق کریں
7. **سبق کے بعد کا کوئز**: اپنی سمجھ کو پختہ کریں

### سبق مکمل کرنے کا مثالی طریقۂ کار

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

## Jupyter Notebooks کے ساتھ کام کرنا

### Jupyter شروع کرنا

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### نوٹ بک کے سیلز چلانا

1. **ایک سیل چلائیں**: دبائیں `Shift + Enter` یا "Run" بٹن پر کلک کریں
2. **تمام سیلز چلائیں**: JupyterLab میں، "Run" → "Run All Cells" منتخب کریں
3. **کرنل دوبارہ شروع کریں**: اگر مسائل پیش آئیں تو "Kernel" → "Restart" منتخب کریں

### مثال: نوٹ بک میں ڈیٹا کے ساتھ کام کرنا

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

### اپنا کام محفوظ کرنا

- Jupyter وقفے وقفے سے خودکار طور پر محفوظ کرتا ہے
- دستی طور پر محفوظ کریں: دبائیں `Ctrl + S` (یا `Cmd + S` macOS پر)
- آپ کی پیش رفت اس `.ipynb` فائل میں محفوظ ہوتی ہے

## کوئز ایپلیکیشن استعمال کرنا

### کوئز ایپ کو مقامی طور پر چلانا

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### کوئز دینا

1. سبق سے پہلے کے کوئز ہر سبق کے آغاز میں منسلک ہیں
2. سبق کے بعد کے کوئز ہر سبق کے آخر میں منسلک ہیں
3. ہر کوئز میں 3 سوالات ہوتے ہیں
4. کوئز سیکھنے کو مضبوط بنانے کے لیے بنائے گئے ہیں، جامع جانچ کے لیے نہیں

### کوئز کی نمبرنگ

- کوئز کے نمبر 0-39 ہیں (کل 40 کوئز)
- عام طور پر ہر سبق میں سبق سے پہلے اور بعد کا ایک ایک کوئز ہوتا ہے
- کوئز کے URL میں کوئز کا نمبر شامل ہوتا ہے: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## عام طریقۂ کار

### طریقۂ کار 1: بالکل نئے سیکھنے والوں کا راستہ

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

### طریقۂ کار 2: مخصوص موضوع پر سیکھنا

اگر آپ کسی مخصوص موضوع میں دلچسپی رکھتے ہیں:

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

### طریقۂ کار 3: منصوبے پر مبنی سیکھنا

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### طریقۂ کار 4: کلاؤڈ پر مبنی ڈیٹا سائنس

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

اس راستے میں Azure ML Studio اور Azure ML میں روایتی مشین لرننگ استعمال ہوتی ہے
SDK v2۔ جنریٹو AI ایک الگ، اختیاری موضوع ہے: استعمال کریں
[ابتدائی افراد کے لیے جنریٹو AI](https://github.com/microsoft/generative-ai-for-beginners)
جنریٹو AI اور Microsoft Foundry کا تعارف حاصل کرنے کے لیے۔ یہ
ان اسباق کو مکمل کرنے کی لازمی شرط نہیں ہے۔

## خود سیکھنے والوں کے لیے تجاویز

### منظم رہیں

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### باقاعدگی سے مشق کریں

- ہر روز یا ہفتے میں مخصوص وقت نکالیں
- ہر ہفتے کم از کم ایک سبق مکمل کریں
- پچھلے اسباق کا وقفے وقفے سے جائزہ لیں

### کمیونٹی کے ساتھ جڑیں

- شامل ہوں [مخصوص Discord چینل میں](https://aka.ms/foundry/discord)
- اپنی پیش رفت بتائیں اور سوالات پوچھیں

### اپنے منصوبے بنائیں

اسباق مکمل کرنے کے بعد، تصورات کو اپنے ذاتی منصوبوں میں استعمال کریں:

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

## اساتذہ کے لیے تجاویز

### کلاس روم کی تیاری

1. جائزہ لیں [for-teachers.md](for-teachers.md) تفصیلی رہنمائی کے لیے
2. مشترکہ ماحول، مثلاً Codespaces، اور معاون اسائنمنٹ مینجمنٹ ٹول منتخب کریں۔ GitHub Classroom اگست 2026 میں بند کر دیا گیا؛ ملاحظہ کریں [for-teachers.md](for-teachers.md).
3. رابطے کا ذریعہ مقرر کریں (Discord، Slack یا Teams)

### سبق کی منصوبہ بندی

**تجویز کردہ 10 ہفتوں کا شیڈول:**

- **ہفتہ 1-2**: تعارف (اسباق 1-4)
- **ہفتہ 3-4**: ڈیٹا کے ساتھ کام کرنا (اسباق 5-8)
- **ہفتہ 5-6**: ڈیٹا کی بصری پیشکش (اسباق 9-13)
- **ہفتہ 7-8**: ڈیٹا سائنس کا لائف سائیکل (اسباق 14-16)
- **ہفتہ 9**: کلاؤڈ ڈیٹا سائنس (اسباق 17-19)
- **ہفتہ 10**: حقیقی دنیا میں اطلاق اور آخری منصوبے (سبق 20)

### آف لائن رسائی کے لیے Docsify چلانا

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### اسائنمنٹس کی جانچ

- مکمل شدہ مشقوں کے لیے طلبہ کی نوٹ بکس کا جائزہ لیں
- کوئز کے اسکور کے ذریعے سمجھ بوجھ جانچیں
- ڈیٹا سائنس کے لائف سائیکل کے اصولوں کے مطابق آخری منصوبوں کا جائزہ لیں

### اسائنمنٹس بنانا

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

## آف لائن کام کرنا

### وسائل ڈاؤن لوڈ کریں

بنڈل میں شامل مقامی ڈیٹاسیٹس اور انسٹال کردہ Python لائبریریاں نیٹ ورک کنکشن کے بغیر استعمال کی جا سکتی ہیں۔ دستاویزی ویب سائٹ پھر بھی CDN اثاثے لوڈ کرتی ہے، اور دور دراز نوٹ بکس، ویڈیوز، دوسری جگہ میزبان کیے گئے کوئز، اور Azure مشقوں کے لیے الگ نیٹ ورک تقاضے ہیں۔ پہلے سے یہ فرض کرنے کے بجائے کہ کلون میں ہر وسیلہ موجود ہے، اپنی طے شدہ کلاس روم سرگرمیوں کو آف لائن آزما لیں۔

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### دستاویزات مقامی طور پر چلائیں

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### کوئز ایپ مقامی طور پر چلائیں

```bash
cd quiz-app
npm run serve
```

## ترجمہ شدہ مواد تک رسائی

ترجمے 40 سے زیادہ زبانوں میں دستیاب ہیں:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

ہر ترجمے میں انگریزی نسخے جیسا ہی ڈھانچہ برقرار رکھا گیا ہے۔

## اضافی وسائل

### Microsoft کے نصاب کے ساتھ آگے بڑھیں

- [ابتدائی افراد کے لیے مشین لرننگ](https://github.com/microsoft/ML-For-Beginners): ڈیٹا کی تیاری کے اسباق کے بعد روایتی ریگریشن، درجہ بندی، کلسٹرنگ، اور ماڈل کی جانچ کے بارے میں مزید سیکھیں۔
- [ابتدائی افراد کے لیے AI](https://github.com/microsoft/AI-For-Beginners): بنیادی ڈیٹا ورک فلو سمجھنے کے بعد نیورل نیٹ ورکس، کمپیوٹر وژن، اور زبان کی پراسیسنگ دریافت کریں۔
- [ابتدائی افراد کے لیے ویب ڈیولپمنٹ](https://github.com/microsoft/Web-Dev-For-Beginners): سبق 13 کے انٹرایکٹو ویژولائزیشن میں مزید اضافہ کرنے سے پہلے HTML، CSS، اور JavaScript کی مہارتیں حاصل کریں۔

یہ اختیاری اگلے مراحل ہیں، ہر سبق کے لیے لازمی شرائط نہیں۔ اس کورس کا کلاؤڈ راستہ بدستور **Azure Machine Learning** روایتی ٹیبلر ML کے لیے استعمال کرتا ہے، جس میں موجودہ Studio ورک فلو اور SDK v2 شامل ہیں؛ یہ کسی دوسرے AI پلیٹ فارم پر منتقل نہیں ہوتا۔

### سیکھنا جاری رکھیں

- [Microsoft Learn](https://docs.microsoft.com/learn/) - سیکھنے کے اضافی راستے
- [طلبہ کا مرکز](https://docs.microsoft.com/learn/student-hub) - طلبہ کے لیے وسائل
- [Microsoft Foundry](https://aka.ms/foundry/forum) - اختیاری AI کمیونٹی فورم، اس کورس کے روایتی Azure ML راستے سے الگ

### متعلقہ نصاب

- [ابتدائی افراد کے لیے AI](https://aka.ms/ai-beginners)
- [ابتدائی افراد کے لیے ML](https://aka.ms/ml-beginners)
- [ابتدائی افراد کے لیے ویب ڈیولپمنٹ](https://aka.ms/webdev-beginners)
- [ابتدائی افراد کے لیے جنریٹو AI](https://aka.ms/genai-beginners)

## مدد حاصل کرنا

- دیکھیں [TROUBLESHOOTING.md](TROUBLESHOOTING.md) عام مسائل کے لیے
- تلاش کریں [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- شامل ہوں [Discord پر](https://aka.ms/ds4beginners/discord)
- جائزہ لیں [CONTRIBUTING.md](CONTRIBUTING.md) مسائل کی اطلاع دینے یا تعاون کرنے کے لیے

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->