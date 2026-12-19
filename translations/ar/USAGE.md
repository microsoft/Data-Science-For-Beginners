# دليل الاستخدام

يقدم هذا الدليل أمثلة وسير عمل شائعة لاستخدام منهج علوم البيانات للمبتدئين.

## جدول المحتويات

- [كيفية استخدام هذا المنهج](#how-to-use-this-curriculum)
- [العمل مع الدروس](#working-with-lessons)
- [العمل مع دفاتر Jupyter](#working-with-jupyter-notebooks)
- [استخدام تطبيق الاختبارات](#using-the-quiz-application)
- [سير العمل الشائعة](#common-workflows)
- [نصائح للمتعلمين ذاتيًا](#tips-for-self-learners)
- [نصائح للمعلمين](#tips-for-teachers)

## كيفية استخدام هذا المنهج

صُمم هذا المنهج ليكون مرنًا ويمكن استخدامه بطرق متعددة:

- **التعلّم بالوتيرة الذاتية**: ادرس الدروس بصورة مستقلة وبالسرعة التي تناسبك
- **التدريس الصفي**: استخدمه كدورة منظمة مع توجيه تعليمي
- **مجموعات الدراسة**: تعلّم بالتعاون مع أقرانك
- **صيغة ورشة العمل**: جلسات تعلّم مكثفة وقصيرة الأمد

## العمل مع الدروس

يتبع كل درس بنية متسقة لتعزيز التعلّم إلى أقصى حد:

### بنية الدرس

1. **اختبار ما قبل الدرس**: اختبر معرفتك الحالية
2. **رسم توضيحي** (اختياري): ملخص مرئي للمفاهيم الأساسية
3. **فيديو** (اختياري): محتوى فيديو إضافي
4. **الدرس المكتوب**: المفاهيم والتفسيرات الأساسية
5. **دفتر Jupyter**: تمارين برمجة عملية
6. **واجب**: طبّق ما تعلمته
7. **اختبار ما بعد الدرس**: عزّز استيعابك

### مثال على سير العمل في درس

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

## العمل مع دفاتر Jupyter

### بدء Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### تشغيل خلايا الدفتر

1. **تنفيذ خلية**: اضغط `Shift + Enter` أو انقر على زر "Run"
2. **تنفيذ كل الخلايا**: في JupyterLab، اختر "Run" → "Run All Cells"
3. **إعادة تشغيل النواة**: اختر "Kernel" → "Restart" إذا واجهت مشكلات

### مثال: العمل مع البيانات في دفتر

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

### حفظ عملك

- يحفظ Jupyter عملك تلقائيًا على فترات منتظمة
- للحفظ يدويًا: اضغط `Ctrl + S` (أو `Cmd + S` على macOS)
- يُحفَظ تقدمك في `.ipynb` ملف

## استخدام تطبيق الاختبارات

### تشغيل تطبيق الاختبارات محليًا

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### إجراء الاختبارات

1. توجد روابط اختبارات ما قبل الدرس في أعلى كل درس
2. توجد روابط اختبارات ما بعد الدرس في أسفل كل درس
3. يتكون كل اختبار من 3 أسئلة
4. صُممت الاختبارات لتعزيز التعلّم، لا لاختبارك بصورة شاملة

### ترقيم الاختبارات

- تُرقّم الاختبارات من 0 إلى 39 (40 اختبارًا إجمالًا)
- يتضمن كل درس عادةً اختبارًا قبليًا وآخر بعديًا
- تتضمن عناوين URL للاختبارات رقم الاختبار: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## سير العمل الشائعة

### سير العمل 1: مسار المبتدئين تمامًا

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

### سير العمل 2: التعلّم حسب الموضوع

إذا كنت مهتمًا بموضوع معين:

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

### سير العمل 3: التعلّم القائم على المشاريع

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### سير العمل 4: علوم البيانات المستندة إلى السحابة

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

يستخدم هذا المسار تعلّم الآلة التقليدي في Azure ML Studio وAzure ML
SDK v2. والذكاء الاصطناعي التوليدي موضوع منفصل واختياري: استخدم
[الذكاء الاصطناعي التوليدي للمبتدئين](https://github.com/microsoft/generative-ai-for-beginners)
للتعرّف على الذكاء الاصطناعي التوليدي وMicrosoft Foundry. وهو ليس
متطلبًا أساسيًا لإكمال هذه الدروس.

## نصائح للمتعلمين ذاتيًا

### حافظ على التنظيم

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### تدرّب بانتظام

- خصص وقتًا محددًا كل يوم أو أسبوع
- أكمل درسًا واحدًا على الأقل كل أسبوع
- راجع الدروس السابقة دوريًا

### تفاعل مع المجتمع

- انضم إلى [قناة Discord المخصصة](https://aka.ms/foundry/discord)
- شارك تقدمك واطرح الأسئلة

### أنشئ مشاريعك الخاصة

بعد إكمال الدروس، طبّق المفاهيم على مشاريعك الشخصية:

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

## نصائح للمعلمين

### إعداد الصف

1. راجع [for-teachers.md](for-teachers.md) للحصول على إرشادات مفصلة
2. اختر بيئة مشتركة، مثل Codespaces، وأداة مدعومة لإدارة الواجبات. أُحيل GitHub Classroom إلى التقاعد في أغسطس 2026؛ راجع [for-teachers.md](for-teachers.md).
3. أنشئ قناة للتواصل (Discord أو Slack أو Teams)

### تخطيط الدروس

**جدول مقترح لمدة 10 أسابيع:**

- **الأسبوعان 1-2**: مقدمة (الدروس 1-4)
- **الأسبوعان 3-4**: العمل مع البيانات (الدروس 5-8)
- **الأسبوعان 5-6**: تصور البيانات (الدروس 9-13)
- **الأسبوعان 7-8**: دورة حياة علوم البيانات (الدروس 14-16)
- **الأسبوع 9**: علوم البيانات السحابية (الدروس 17-19)
- **الأسبوع 10**: تطبيقات واقعية ومشاريع نهائية (الدرس 20)

### تشغيل Docsify للوصول دون اتصال بالإنترنت

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### تصحيح الواجبات

- راجع دفاتر الطلاب للتحقق من إكمال التمارين
- تحقق من الاستيعاب من خلال درجات الاختبارات
- قيّم المشاريع النهائية باستخدام مبادئ دورة حياة علوم البيانات

### إنشاء الواجبات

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

## العمل دون اتصال بالإنترنت

### تنزيل الموارد

يمكن استخدام مجموعات البيانات المحلية المضمنة ومكتبات Python المثبتة دون اتصال بالشبكة. ومع ذلك، يظل موقع الوثائق يحمّل أصول CDN، كما تتطلب الدفاتر البعيدة ومقاطع الفيديو والاختبارات المستضافة في أماكن أخرى وتمارين Azure اتصالًا بالشبكة على نحو منفصل. اختبر مسبقًا الأنشطة الصفية التي تخطط لتنفيذها دون اتصال، بدلًا من افتراض أن نسخة المستودع تتضمن جميع الموارد.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### تشغيل الوثائق محليًا

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### تشغيل تطبيق الاختبارات محليًا

```bash
cd quiz-app
npm run serve
```

## الوصول إلى المحتوى المترجم

تتوفر الترجمات بأكثر من 40 لغة:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

تحافظ كل ترجمة على البنية نفسها الموجودة في النسخة الإنجليزية.

## موارد إضافية

### تابع مع مناهج Microsoft

- [تعلّم الآلة للمبتدئين](https://github.com/microsoft/ML-For-Beginners): تعمّق في الانحدار والتصنيف والتجميع التقليدية وتقييم النماذج بعد دروس إعداد البيانات.
- [الذكاء الاصطناعي للمبتدئين](https://github.com/microsoft/AI-For-Beginners): استكشف الشبكات العصبية والرؤية الحاسوبية ومعالجة اللغة بعد فهم سير عمل البيانات التأسيسي.
- [تطوير الويب للمبتدئين](https://github.com/microsoft/Web-Dev-For-Beginners): اكتسب مهارات HTML وCSS وJavaScript قبل توسيع نطاق التصور التفاعلي في الدرس 13.

هذه خطوات تالية اختيارية وليست متطلبات أساسية لكل درس. ويظل المسار السحابي في هذه الدورة معتمدًا على **Azure Machine Learning** لتعلّم الآلة التقليدي للبيانات الجدولية، باستخدام سير العمل الحالي في Studio وSDK v2؛ ولا ينتقل إلى منصة ذكاء اصطناعي أخرى.

### واصل التعلّم

- [Microsoft Learn](https://docs.microsoft.com/learn/) - مسارات تعلّم إضافية
- [مركز الطلاب](https://docs.microsoft.com/learn/student-hub) - موارد للطلاب
- [Microsoft Foundry](https://aka.ms/foundry/forum) - منتدى اختياري لمجتمع الذكاء الاصطناعي، منفصل عن مسار Azure ML التقليدي في هذه الدورة

### مناهج ذات صلة

- [الذكاء الاصطناعي للمبتدئين](https://aka.ms/ai-beginners)
- [تعلّم الآلة للمبتدئين](https://aka.ms/ml-beginners)
- [تطوير الويب للمبتدئين](https://aka.ms/webdev-beginners)
- [الذكاء الاصطناعي التوليدي للمبتدئين](https://aka.ms/genai-beginners)

## الحصول على المساعدة

- راجع [TROUBLESHOOTING.md](TROUBLESHOOTING.md) للاطلاع على المشكلات الشائعة
- ابحث في [مشكلات GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- انضم إلى [Discord](https://aka.ms/ds4beginners/discord)
- راجع [CONTRIBUTING.md](CONTRIBUTING.md) للإبلاغ عن المشكلات أو المساهمة

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->