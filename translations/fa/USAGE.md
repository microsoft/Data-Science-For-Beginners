# راهنمای استفاده

این راهنما نمونه‌ها و گردش‌کارهای رایج استفاده از برنامهٔ درسی علم داده برای مبتدیان را ارائه می‌کند.

## فهرست مطالب

- [نحوهٔ استفاده از این برنامهٔ درسی](#how-to-use-this-curriculum)
- [کار با درس‌ها](#working-with-lessons)
- [کار با دفترچه‌های Jupyter](#working-with-jupyter-notebooks)
- [استفاده از برنامهٔ آزمون](#using-the-quiz-application)
- [گردش‌کارهای رایج](#common-workflows)
- [نکاتی برای یادگیرندگان خودآموز](#tips-for-self-learners)
- [نکاتی برای آموزگاران](#tips-for-teachers)

## نحوهٔ استفاده از این برنامهٔ درسی

این برنامهٔ درسی انعطاف‌پذیر طراحی شده و می‌توان از آن به روش‌های مختلف استفاده کرد:

- **یادگیری با سرعت دلخواه**: درس‌ها را به‌طور مستقل و با سرعت دلخواه خود پیش ببرید
- **آموزش در کلاس**: از آن به‌عنوان دوره‌ای ساختارمند با آموزش هدایت‌شده استفاده کنید
- **گروه‌های مطالعه**: با همتایان خود به‌صورت مشارکتی یاد بگیرید
- **قالب کارگاه**: جلسه‌های یادگیری فشرده و کوتاه‌مدت

## کار با درس‌ها

هر درس ساختاری یکسان دارد تا یادگیری به حداکثر برسد:

### ساختار درس

1. **آزمون پیش از درس**: دانسته‌های فعلی خود را بسنجید
2. **یادداشت تصویری** (اختیاری): خلاصه‌ای تصویری از مفاهیم کلیدی
3. **ویدئو** (اختیاری): محتوای ویدئویی تکمیلی
4. **درس نوشتاری**: مفاهیم اصلی و توضیحات
5. **دفترچهٔ Jupyter**: تمرین‌های کدنویسی عملی
6. **تکلیف**: آنچه را آموخته‌اید تمرین کنید
7. **آزمون پس از درس**: درک خود را تقویت کنید

### نمونهٔ گردش‌کار یک درس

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

## کار با دفترچه‌های Jupyter

### راه‌اندازی Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### اجرای سلول‌های دفترچه

1. **اجرای یک سلول**: فشار دهید `Shift + Enter` یا روی دکمهٔ «Run» کلیک کنید
2. **اجرای همهٔ سلول‌ها**: در JupyterLab، گزینهٔ «Run» ← «Run All Cells» را انتخاب کنید
3. **راه‌اندازی مجدد هسته**: اگر با مشکلی روبه‌رو شدید، «Kernel» ← «Restart» را انتخاب کنید

### نمونه: کار با داده‌ها در یک دفترچه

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

### ذخیرهٔ کارتان

- Jupyter به‌طور خودکار و دوره‌ای ذخیره می‌کند
- ذخیرهٔ دستی: فشار دهید `Ctrl + S` (یا `Cmd + S` در macOS)
- پیشرفت شما در فایل `.ipynb` ذخیره می‌شود

## استفاده از برنامهٔ آزمون

### اجرای محلی برنامهٔ آزمون

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### شرکت در آزمون‌ها

1. پیوند آزمون‌های پیش از درس در بالای هر درس قرار دارد
2. پیوند آزمون‌های پس از درس در پایین هر درس قرار دارد
3. هر آزمون ۳ پرسش دارد
4. آزمون‌ها برای تقویت یادگیری طراحی شده‌اند، نه برای سنجش جامع

### شماره‌گذاری آزمون‌ها

- شمارهٔ آزمون‌ها از ۰ تا ۳۹ است (در مجموع ۴۰ آزمون)
- هر درس معمولاً یک آزمون پیش از درس و یک آزمون پس از درس دارد
- نشانی‌های اینترنتی آزمون شامل شمارهٔ آزمون هستند: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## گردش‌کارهای رایج

### گردش‌کار ۱: مسیر مبتدیان کامل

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

### گردش‌کار ۲: یادگیری موضوعی

اگر به موضوع خاصی علاقه‌مند هستید:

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

### گردش‌کار ۳: یادگیری مبتنی بر پروژه

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### گردش‌کار ۴: علم دادهٔ مبتنی بر ابر

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

این مسیر از یادگیری ماشین کلاسیک در Azure ML Studio و Azure ML
SDK v2 استفاده می‌کند. هوش مصنوعی مولد موضوعی جداگانه و اختیاری است: از
[هوش مصنوعی مولد برای مبتدیان](https://github.com/microsoft/generative-ai-for-beginners)
برای آشنایی با هوش مصنوعی مولد و Microsoft Foundry استفاده کنید. این موضوع
پیش‌نیاز تکمیل این درس‌ها نیست.

## نکاتی برای یادگیرندگان خودآموز

### منظم بمانید

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### به‌طور منظم تمرین کنید

- هر روز یا هر هفته زمانی مشخص را به یادگیری اختصاص دهید
- دست‌کم هفته‌ای یک درس را به پایان برسانید
- درس‌های پیشین را هر از گاهی مرور کنید

### با جامعهٔ یادگیرندگان همراه شوید

- به کانال اختصاصی [Discord بپیوندید](https://aka.ms/foundry/discord)
- پیشرفت خود را به اشتراک بگذارید و پرسش‌هایتان را مطرح کنید

### پروژه‌های خودتان را بسازید

پس از تکمیل درس‌ها، مفاهیم را در پروژه‌های شخصی به کار ببرید:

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

## نکاتی برای آموزگاران

### آماده‌سازی کلاس

1. برای راهنمایی‌های بیشتر، [for-teachers.md](for-teachers.md) را مرور کنید
2. یک محیط مشترک، مانند Codespaces، و ابزاری پشتیبانی‌شده برای مدیریت تکالیف انتخاب کنید. GitHub Classroom در اوت ۲۰۲۶ بازنشسته شد؛ به [for-teachers.md](for-teachers.md).
3. یک کانال ارتباطی ایجاد کنید (Discord، Slack یا Teams)

### برنامه‌ریزی درس‌ها

**برنامهٔ پیشنهادی ۱۰ هفته‌ای:**

- **هفتهٔ ۱ تا ۲**: مقدمه (درس‌های ۱ تا ۴)
- **هفتهٔ ۳ تا ۴**: کار با داده‌ها (درس‌های ۵ تا ۸)
- **هفتهٔ ۵ تا ۶**: مصورسازی داده‌ها (درس‌های ۹ تا ۱۳)
- **هفتهٔ ۷ تا ۸**: چرخهٔ حیات علم داده (درس‌های ۱۴ تا ۱۶)
- **هفتهٔ ۹**: علم دادهٔ ابری (درس‌های ۱۷ تا ۱۹)
- **هفتهٔ ۱۰**: کاربردهای دنیای واقعی و پروژه‌های پایانی (درس ۲۰)

### اجرای Docsify برای دسترسی آفلاین

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### ارزیابی تکالیف

- دفترچه‌های دانشجویان را از نظر تکمیل تمرین‌ها بررسی کنید
- با بررسی نمره‌های آزمون، میزان درک را بسنجید
- پروژه‌های پایانی را بر اساس اصول چرخهٔ حیات علم داده ارزیابی کنید

### ایجاد تکلیف‌ها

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

## کار به‌صورت آفلاین

### دریافت منابع

مجموعه‌داده‌های محلی همراه و کتابخانه‌های نصب‌شدهٔ Python را می‌توان بدون اتصال به شبکه به کار برد. وب‌سایت مستندات همچنان منابع CDN را بارگیری می‌کند و دفترچه‌های راه دور، ویدئوها، آزمون‌های میزبانی‌شده در جاهای دیگر و تمرین‌های Azure نیازهای شبکهٔ جداگانه‌ای دارند. فعالیت‌های کلاسی برنامه‌ریزی‌شدهٔ خود را از قبل به‌صورت آفلاین آزمایش کنید و فرض نکنید که یک نسخهٔ کلون‌شده همهٔ منابع را در بر دارد.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### اجرای مستندات به‌صورت محلی

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### اجرای محلی برنامهٔ آزمون

```bash
cd quiz-app
npm run serve
```

## دسترسی به محتوای ترجمه‌شده

ترجمه‌ها به بیش از ۴۰ زبان در دسترس هستند:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

ساختار هر ترجمه با نسخهٔ انگلیسی یکسان است.

## منابع بیشتر

### یادگیری را با برنامه‌های درسی Microsoft ادامه دهید

- [یادگیری ماشین برای مبتدیان](https://github.com/microsoft/ML-For-Beginners): پس از درس‌های آماده‌سازی داده، دانش خود را دربارهٔ رگرسیون کلاسیک، طبقه‌بندی، خوشه‌بندی و ارزیابی مدل عمیق‌تر کنید.
- [هوش مصنوعی برای مبتدیان](https://github.com/microsoft/AI-For-Beginners): پس از آشنایی با جریان‌کار بنیادی داده، شبکه‌های عصبی، بینایی رایانه‌ای و پردازش زبان را بررسی کنید.
- [توسعهٔ وب برای مبتدیان](https://github.com/microsoft/Web-Dev-For-Beginners): پیش از گسترش مصورسازی تعاملی درس ۱۳، مهارت‌های HTML، CSS و JavaScript را بیاموزید.

این‌ها گام‌های بعدی اختیاری هستند، نه پیش‌نیاز همهٔ درس‌ها. مسیر ابری این دوره همچنان بر **Azure Machine Learning** برای یادگیری ماشین کلاسیک روی داده‌های جدولی متکی است و از جریان‌کارهای فعلی Studio و SDK v2 استفاده می‌کند؛ این مسیر به سکوی هوش مصنوعی دیگری تغییر نمی‌کند.

### یادگیری را ادامه دهید

- [Microsoft Learn](https://docs.microsoft.com/learn/) - مسیرهای یادگیری بیشتر
- [مرکز دانشجویان](https://docs.microsoft.com/learn/student-hub) - منابعی برای دانشجویان
- [Microsoft Foundry](https://aka.ms/foundry/forum) - انجمن اختیاری هوش مصنوعی، جدا از مسیر کلاسیک Azure ML این دوره

### برنامه‌های درسی مرتبط

- [هوش مصنوعی برای مبتدیان](https://aka.ms/ai-beginners)
- [یادگیری ماشین برای مبتدیان](https://aka.ms/ml-beginners)
- [توسعهٔ وب برای مبتدیان](https://aka.ms/webdev-beginners)
- [هوش مصنوعی مولد برای مبتدیان](https://aka.ms/genai-beginners)

## دریافت راهنمایی

- برای یافتن راه‌حل مشکلات رایج، [TROUBLESHOOTING.md](TROUBLESHOOTING.md) را بررسی کنید
- در [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- جست‌وجو کنید [به](https://aka.ms/ds4beginners/discord)
- Discord ما بپیوندید [برای گزارش مشکلات یا مشارکت،](CONTRIBUTING.md) CONTRIBUTING.md را مرور کنید

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->