# מדריך שימוש

המדריך הזה מציג דוגמאות ותהליכי עבודה נפוצים לשימוש בתוכנית הלימודים Data Science for Beginners.

## תוכן העניינים

- [איך להשתמש בתוכנית הלימודים הזאת](#how-to-use-this-curriculum)
- [עבודה עם שיעורים](#working-with-lessons)
- [עבודה עם מחברות Jupyter](#working-with-jupyter-notebooks)
- [שימוש באפליקציית החידונים](#using-the-quiz-application)
- [תהליכי עבודה נפוצים](#common-workflows)
- [טיפים ללומדים עצמאיים](#tips-for-self-learners)
- [טיפים למורים](#tips-for-teachers)

## איך להשתמש בתוכנית הלימודים הזאת

תוכנית הלימודים הזאת תוכננה להיות גמישה, ואפשר להשתמש בה בכמה דרכים:

- **למידה בקצב אישי**: למדו את השיעורים באופן עצמאי ובקצב שלכם
- **הוראה בכיתה**: השתמשו בה כקורס מובנה עם הנחיה
- **קבוצות לימוד**: למדו בשיתוף פעולה עם עמיתים
- **במתכונת של סדנה**: מפגשי למידה אינטנסיביים לטווח קצר

## עבודה עם שיעורים

כל שיעור בנוי במבנה עקבי שנועד למקסם את הלמידה:

### מבנה השיעור

1. **חידון לפני השיעור**: בדקו את הידע הקיים שלכם
2. **סקצ'נוט** (רשות): סיכום חזותי של מושגי המפתח
3. **סרטון** (רשות): תוכן וידאו משלים
4. **השיעור הכתוב**: מושגי יסוד והסברים
5. **מחברת Jupyter**: תרגילי קוד מעשיים
6. **מטלה**: תרגלו את מה שלמדתם
7. **חידון לאחר השיעור**: חזקו את ההבנה שלכם

### תהליך עבודה לדוגמה לשיעור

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

## עבודה עם מחברות Jupyter

### הפעלת Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### הרצת תאים במחברת

1. **הריצו תא**: לחצו על `Shift + Enter` או לחצו על הלחצן "Run"
2. **הריצו את כל התאים**: ב-JupyterLab, בחרו "Run" → "Run All Cells"
3. **הפעילו מחדש את הליבה**: אם נתקלתם בבעיות, בחרו "Kernel" → "Restart"

### דוגמה: עבודה עם נתונים במחברת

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

### שמירת העבודה

- Jupyter שומר אוטומטית מדי פעם
- לשמירה ידנית: לחצו על `Ctrl + S` (או `Cmd + S` ב-macOS)
- ההתקדמות שלכם נשמרת ב `.ipynb` קובץ

## שימוש באפליקציית החידונים

### הפעלת אפליקציית החידונים באופן מקומי

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### מענה על חידונים

1. קישורים לחידונים שלפני השיעור מופיעים בראש כל שיעור
2. קישורים לחידונים שלאחר השיעור מופיעים בתחתית כל שיעור
3. בכל חידון יש 3 שאלות
4. החידונים נועדו לחזק את הלמידה, ולא לבחון באופן ממצה

### מספור החידונים

- החידונים ממוספרים 0-39 (40 חידונים בסך הכול)
- בדרך כלל יש לכל שיעור חידון לפניו וחידון אחריו
- כתובות ה-URL של החידונים כוללות את מספר החידון: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## תהליכי עבודה נפוצים

### תהליך עבודה 1: מסלול למתחילים מוחלטים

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

### תהליך עבודה 2: למידה ממוקדת בנושא מסוים

אם אתם מתעניינים בנושא מסוים:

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

### תהליך עבודה 3: למידה מבוססת פרויקטים

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### תהליך עבודה 4: מדע נתונים בענן

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

המסלול הזה משתמש בלמידת מכונה קלאסית ב-Azure ML Studio וב-Azure ML
SDK v2. בינה מלאכותית גנרטיבית היא נושא נפרד ורשות: השתמשו ב-
[בינה מלאכותית גנרטיבית למתחילים](https://github.com/microsoft/generative-ai-for-beginners)
כדי לקבל מבוא לבינה מלאכותית גנרטיבית ול-Microsoft Foundry. היא אינה
תנאי מקדים להשלמת השיעורים האלה.

## טיפים ללומדים עצמאיים

### שמרו על סדר

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### תרגלו באופן קבוע

- הקדישו זמן קבוע מדי יום או מדי שבוע
- השלימו לפחות שיעור אחד בשבוע
- חזרו מדי פעם על שיעורים קודמים

### השתתפו בקהילה

- הצטרפו לערוץ ה- [הייעודי ב-Discord](https://aka.ms/foundry/discord)
- שתפו את ההתקדמות שלכם ושאלו שאלות

### בנו פרויקטים משלכם

לאחר השלמת השיעורים, יישמו את המושגים בפרויקטים אישיים:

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

## טיפים למורים

### היערכות לכיתה

1. עיינו בקובץ [for-teachers.md](for-teachers.md) לקבלת הנחיות מפורטות
2. בחרו סביבת עבודה משותפת, כמו Codespaces, וכלי נתמך לניהול מטלות. GitHub Classroom הופסק באוגוסט 2026; ראו [for-teachers.md](for-teachers.md).
3. הגדירו ערוץ תקשורת (Discord, Slack או Teams)

### תכנון שיעורים

**לוח זמנים מומלץ ל-10 שבועות:**

- **שבועות 1-2**: מבוא (שיעורים 1-4)
- **שבועות 3-4**: עבודה עם נתונים (שיעורים 5-8)
- **שבועות 5-6**: המחשת נתונים (שיעורים 9-13)
- **שבועות 7-8**: מחזור החיים של מדע הנתונים (שיעורים 14-16)
- **שבוע 9**: מדע נתונים בענן (שיעורים 17-19)
- **שבוע 10**: יישומים מהעולם האמיתי ופרויקטים מסכמים (שיעור 20)

### הפעלת Docsify לגישה לא מקוונת

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### בדיקת מטלות

- בדקו אם התלמידים השלימו את התרגילים במחברות שלהם
- בדקו את מידת ההבנה באמצעות ציוני החידונים
- העריכו את הפרויקטים המסכמים לפי עקרונות מחזור החיים של מדע הנתונים

### יצירת מטלות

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

## עבודה במצב לא מקוון

### הורדת משאבים

אפשר להשתמש במערכי הנתונים המקומיים הכלולים ובספריות Python המותקנות ללא חיבור לרשת. אתר התיעוד עדיין טוען משאבים מ-CDN, ולמחברות מרוחקות, לסרטונים, לחידונים שמתארחים באתרים אחרים ולתרגילי Azure יש דרישות רשת נפרדות. בדקו מראש את הפעילויות המתוכננות לכיתה במצב לא מקוון, במקום להניח שהעותק המקומי כולל את כל המשאבים.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### הפעלת התיעוד באופן מקומי

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### הפעלת אפליקציית החידונים באופן מקומי

```bash
cd quiz-app
npm run serve
```

## גישה לתוכן מתורגם

תרגומים זמינים ביותר מ-40 שפות:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

המבנה של כל תרגום זהה למבנה של הגרסה באנגלית.

## משאבים נוספים

### המשיכו עם תוכניות הלימודים של Microsoft

- [למידת מכונה למתחילים](https://github.com/microsoft/ML-For-Beginners): העמיקו את הידע ברגרסיה קלאסית, בסיווג, באשכולות ובהערכת מודלים לאחר השיעורים בנושא הכנת נתונים.
- [בינה מלאכותית למתחילים](https://github.com/microsoft/AI-For-Beginners): הכירו רשתות נוירונים, ראייה ממוחשבת ועיבוד שפה לאחר שתבינו את תהליך העבודה הבסיסי עם נתונים.
- [פיתוח אתרים למתחילים](https://github.com/microsoft/Web-Dev-For-Beginners): רכשו מיומנויות HTML, CSS ו-JavaScript לפני שתשדרגו את ההמחשה האינטראקטיבית שבשיעור 13.

אלה שלבי המשך רשות, ולא תנאי מקדים לכל שיעור. המסלול בענן בקורס הזה עדיין משתמש ב- **Azure Machine Learning** ללמידת מכונה קלאסית על נתונים טבלאיים, עם תהליכי עבודה עדכניים ב-Studio ו-SDK v2; הוא אינו עובר לפלטפורמת AI אחרת.

### המשיכו ללמוד

- [Microsoft Learn](https://docs.microsoft.com/learn/) - מסלולי למידה נוספים
- [מרכז הסטודנטים](https://docs.microsoft.com/learn/student-hub) - משאבים לסטודנטים
- [Microsoft Foundry](https://aka.ms/foundry/forum) - פורום קהילתי אופציונלי בנושא AI, בנפרד ממסלול Azure ML הקלאסי של הקורס הזה

### תוכניות לימודים קשורות

- [בינה מלאכותית למתחילים](https://aka.ms/ai-beginners)
- [למידת מכונה למתחילים](https://aka.ms/ml-beginners)
- [פיתוח אתרים למתחילים](https://aka.ms/webdev-beginners)
- [בינה מלאכותית גנרטיבית למתחילים](https://aka.ms/genai-beginners)

## קבלת עזרה

- עיינו בקובץ [TROUBLESHOOTING.md](TROUBLESHOOTING.md) לקבלת פתרונות לבעיות נפוצות
- חפשו ב- [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- הצטרפו ל- [Discord](https://aka.ms/ds4beginners/discord)
- עיינו בקובץ [CONTRIBUTING.md](CONTRIBUTING.md) כדי לדווח על בעיות או לתרום

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->