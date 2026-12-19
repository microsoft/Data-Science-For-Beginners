# מדריך לפתרון בעיות

המדריך הזה מציע פתרונות לבעיות נפוצות שעשויות להתעורר במהלך העבודה עם תוכנית הלימודים Data Science for Beginners.

## תוכן העניינים

- [בעיות ב-Python וב-Jupyter](#python-and-jupyter-issues)
- [בעיות בחבילות ובתלויות](#package-and-dependency-issues)
- [בעיות במחברות Jupyter](#jupyter-notebook-issues)
- [בעיות ביישום החידונים](#quiz-application-issues)
- [בעיות ב-Git וב-GitHub](#git-and-github-issues)
- [בעיות בתיעוד Docsify](#docsify-documentation-issues)
- [בעיות בנתונים ובקבצים](#data-and-file-issues)
- [בעיות בביצועים](#performance-issues)
- [קבלת עזרה נוספת](#getting-additional-help)

## בעיות ב-Python וב-Jupyter

### Python לא נמצא או שגרסתו שגויה

**בעיה:** `python: command not found` או גרסת Python שגויה

**פתרון:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**פתרון ל-Windows:**

1. התקינו מחדש את Python מתוך [python.org](https://www.python.org/)
2. במהלך ההתקנה, סמנו את האפשרות "Add Python to PATH"
3. הפעילו מחדש את המסוף/שורת הפקודה

### בעיות בהפעלת סביבה וירטואלית

**בעיה:** אי אפשר להפעיל את הסביבה הווירטואלית

**פתרון:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**אימות ההפעלה:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### בעיות בליבת Jupyter

**בעיה:** "הליבה לא נמצאה" או "הליבה מפסיקה לפעול שוב ושוב"

**פתרון:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**בעיה:** גרסת Python שגויה ב-Jupyter

**פתרון:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## בעיות בחבילות ובתלויות

### שגיאות ייבוא

**בעיה:** `ModuleNotFoundError: No module named 'pandas'` (או חבילות אחרות)

**פתרון:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### כשלים בהתקנה באמצעות Pip

**בעיה:** `pip install` נכשל עם שגיאות הרשאה

**פתרון:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**בעיה:** `pip install` נכשל עם שגיאות של אישור SSL

**פתרון:**

בדקו את שעון המערכת, את הגדרות שרת ה-proxy ואת שרשרת האישורים. ברשת מנוהלת, בקשו ממנהל המערכת את הגדרות החבילות ואת אישור ה-CA המאושרים. השאירו את אימות האישורים מופעל; אל תשתמשו ב `--trusted-host` כדי לעקוף בדיקת אמון שנכשלה. אל תעתיקו כתובות של מאגרי חבילות פרטיים או פרטי התחברות לקובצי הקורס.

### התנגשויות בין גרסאות של חבילות

**בעיה:** גרסאות חבילות שאינן תואמות

**פתרון:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## בעיות במחברות Jupyter

### Jupyter לא מופעל

**בעיה:** `jupyter lab` הפקודה לא נמצאה

**פתרון:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### המחברת לא נטענת או לא נשמרת

**בעיה:** "טעינת המחברת נכשלה" או שגיאות בשמירה

**פתרון:**

1. בדקו את הרשאות הקובץ

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. בדקו אם הקובץ פגום

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. סגרו את JupyterLab ופתחו אותו מחדש לאחר ששמרתם עותק של העבודה. אם הקובץ עצמו אינו JSON תקין, ניקוי מטמון הדפדפן לא יתקן אותו; השוו אותו לגרסה המקורית במאגר בלי לדרוס עבודה שלא נשמרה.

### תא לא מתבצע

**בעיה:** התא תקוע במצב "In [*]" או שהביצוע נמשך לנצח

**פתרון:**

1. **הפסיקו את פעולת הליבה**: לחצו על הלחצן "Interrupt" או הקישו `I, I`
2. **הפעילו מחדש את הליבה**: בתפריט Kernel → Restart
3. **בדקו אם יש לולאות אינסופיות** בקוד שלכם
4. **נקו את הפלט**: Cell → All Output → Clear

### התרשימים לא מוצגים

**בעיה:** `matplotlib` התרשימים לא מופיעים במחברת

**פתרון:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**תרשימים אינטראקטיביים אופציונליים:** התקינו את `ipympl` המתאים בסביבה שלכם לפני השימוש בפקודת הקסם הבאה, שפועלת רק במחברות. בדיקות הקורס הרגילות משתמשות בתרשימים סטטיים ואינן דורשות זאת.

```python
%matplotlib widget
```

## בעיות ביישום החידונים

### הפקודה npm ci נכשלת

**בעיה:** שגיאות במהלך `npm ci`

**פתרון:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

השאירו את קובץ הנעילה שנכלל במאגר. אל תמחקו אותו ואל תשתמשו ב `--legacy-peer-deps` כדי להסתיר התנגשות בין תלויות. אם השגיאה קשורה לאימות או לרשת, השתמשו בהגדרות החבילות המאושרות של הארגון שלכם. כללו בפנייה לתמיכה את השגיאה המדויקת ואת גרסאות סביבת הריצה, אך הסירו אסימונים ופרטים של מארחים פרטיים.

### יישום החידון לא מופעל

**בעיה:** `npm run serve` נכשל

**פתרון:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### הפורט כבר בשימוש

**בעיה:** פורט ברירת המחדל של יישום החידון, 5173, כבר נמצא בשימוש.

**פתרון:** השתמשו בכתובת ש-Vite מציג, שעשויה להשתמש בפורט אחר, או בחרו במפורש פורט פנוי. אל תסיימו תהליך של יישום אחר רק כדי לפנות פורט.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### החידון לא נטען או שהדף ריק

**בעיה:** יישום החידון נטען, אך מציג דף ריק

**פתרון:**

1. בדקו אם יש שגיאות במסוף הדפדפן (F12)
2. נקו את המטמון ואת קובצי ה-cookie של הדפדפן
3. נסו דפדפן אחר
4. ודאו ש-JavaScript מופעל
5. בדקו אם חוסמי פרסומות מפריעים

```bash
# Rebuild the app
npm run build
npm run serve
```

## בעיות ב-Git וב-GitHub

### Git לא מזוהה

**בעיה:** `git: command not found`

**פתרון:**

**Windows:**

- התקינו את Git מתוך [git-scm.com](https://git-scm.com/)
- הפעילו מחדש את המסוף לאחר ההתקנה

**macOS:**

> **הערה:** אם Homebrew אינו מותקן אצלכם, פעלו לפי ההוראות ב [https://brew.sh/](https://brew.sh/) כדי להתקין אותו תחילה.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### השיבוט נכשל

**בעיה:** `git clone` נכשל עם שגיאות אימות

**פתרון:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### ההרשאה נדחתה (publickey)

**בעיה:** אימות באמצעות מפתח SSH נכשל

**פתרון:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## בעיות בתיעוד Docsify

### הפקודה Docsify לא נמצאה

**בעיה:** `docsify: command not found`

**פתרון:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### התיעוד לא נטען

**בעיה:** Docsify פועל, אך התוכן לא נטען

**פתרון:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### התמונות לא מוצגות

**בעיה:** בתמונות מופיע סמל של קישור שבור

**פתרון:**

1. בדקו שנתיבי התמונות יחסיים
2. ודאו שקובצי התמונות קיימים במאגר
3. נקו את מטמון הדפדפן
4. ודאו שסיומות הקבצים תואמות (בחלק מהמערכות יש הבחנה בין אותיות גדולות לקטנות)

## בעיות בנתונים ובקבצים

### שגיאות של קובץ שלא נמצא

**בעיה:** `FileNotFoundError` בעת טעינת נתונים

**פתרון:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### שגיאות בקריאת CSV

**בעיה:** שגיאות בקריאת קובצי CSV

**פתרון:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### שגיאות זיכרון עם מערכי נתונים גדולים

**בעיה:** `MemoryError` בעת טעינת קבצים גדולים

**פתרון:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## בעיות בביצועים

### ביצועים איטיים של המחברת

**בעיה:** המחברות פועלות לאט מאוד

**פתרון:**

1. **הפעילו מחדש את הליבה ונקו את הפלט**
   - Kernel → Restart & Clear Output

2. **סגרו מחברות שאינן בשימוש**

3. **בצעו אופטימיזציה לקוד:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **דגמו מערכי נתונים גדולים:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### הדפדפן קורס

**בעיה:** הדפדפן קורס או מפסיק להגיב

**פתרון:**

1. סגרו כרטיסיות שאינן בשימוש
2. נקו את מטמון הדפדפן
3. הגדילו את הזיכרון הזמין לדפדפן (Chrome: `chrome://settings/system`)
4. השתמשו ב-JupyterLab במקום:

```bash
pip install jupyterlab
jupyter lab
```

## קבלת עזרה נוספת

### לפני שמבקשים עזרה

1. עיינו במדריך הזה לפתרון בעיות
2. חפשו ב [בעיות ב-GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. עיינו בקובץ [INSTALLATION.md](INSTALLATION.md) ובקובץ [USAGE.md](USAGE.md)
4. נסו לחפש את הודעת השגיאה באינטרנט

### איך לבקש עזרה

כשפותחים דיווח על בעיה או מבקשים עזרה, כללו את הפרטים הבאים:

1. **מערכת הפעלה**: Windows, macOS או Linux (כולל ההפצה)
2. **גרסת Python**: הריצו `python --version`
3. **הודעת שגיאה**: העתיקו את הודעת השגיאה המלאה
4. **שלבים לשחזור**: מה עשיתם לפני שהשגיאה הופיעה
5. **מה כבר ניסיתם**: פתרונות שכבר ניסיתם

**דוגמה:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### משאבי הקהילה

- **בעיות ב-GitHub**: [דווחו על באג שניתן לשחזר בשיעור או בדוגמה](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [שאלו שאלות על הקורס או על ההתקנה בערוץ הייעודי](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [פורומי שאלות ותשובות](https://docs.microsoft.com/answers/)

### תיעוד קשור

- [INSTALLATION.md](INSTALLATION.md) - הוראות התקנה
- [USAGE.md](USAGE.md) - איך להשתמש בתוכנית הלימודים
- [CONTRIBUTING.md](CONTRIBUTING.md) - איך לתרום
- [README.md](README.md) - סקירה כללית של הפרויקט

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->