# מדריך התקנה

המדריך הזה יעזור לכם להגדיר את הסביבה שלכם לעבודה עם תוכנית הלימודים Data Science for Beginners.

## תוכן העניינים

- [דרישות מקדימות](#prerequisites)
- [אפשרויות להתחלה מהירה](#quick-start-options)
- [התקנה מקומית](#local-installation)
- [אימות ההתקנה](#verify-your-installation)

## דרישות מקדימות

לפני שמתחילים, כדאי שיהיו לכם:

- היכרות בסיסית עם שורת הפקודה/מסוף
- חשבון GitHub (בחינם)
- חיבור אינטרנט יציב להגדרה הראשונית

## אפשרויות להתחלה מהירה

### אפשרות 1: GitHub Codespaces

GitHub Codespaces מספק סביבת פיתוח בדפדפן. המאגר הזה אינו כולל הגדרת Dev Container מותאמת אישית, ולכן פתיחת Codespace **אינה** מתקינה את התלויות של הקורס.

1. נווט אל [המאגר](https://github.com/microsoft/Data-Science-For-Beginners)
2. לחץ על התפריט הנפתח **Code** (קוד)
3. בחר בכרטיסייה **Codespaces** (סביבות קוד)
4. לחץ על **Create codespace on main**
5. המתן עד שהסביבה תאותחל, ואז בצע את שלבים 3–5 להלן במסוף שלה.

בדוק את מכסת Codespaces בחשבון שלך ועצור את סביבת Codespace כשתסיים. פיתוח בדפדפן נוח, אך שימוש במשאבי מחשוב מעבר למכסה שלך עלול להיות כרוך בתשלום.

### אפשרות 2: פיתוח מקומי

כדי לעבוד במחשב שלך, פעל לפי ההוראות המפורטות להלן.

## התקנה מקומית

### שלב 1: התקנת Git

דרוש Git כדי לשכפל את המאגר ולעקוב אחר השינויים שלך.

**Windows:**

- הורד מ- [git-scm.com](https://git-scm.com/download/win)
- הפעל את תוכנית ההתקנה עם הגדרות ברירת המחדל

**macOS:**

- התקן באמצעות Homebrew: `brew install git`
- או הורד מ- [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### שלב 2: שכפול המאגר

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### שלב 3: התקנת Python ו-Jupyter

בסיס ההוראה שניתן לשחזור הוא **CPython 3.13.5**. פרופיל התלויות של הקורס
תומך גם ב-Python 3.12 ובגרסאות תחזוקה עדכניות של Python 3.13;
CI בודק אותן לצד גרסת הבסיס המדויקת ב-Linux וב-Windows.

**הערת אבטחה:** 3.13.5 היא גרסת תיקון ישנה יותר, ולא גרסת האבטחה העדכנית ביותר
שיצאה. אל תחזור לגרסה ישנה יותר של סביבת עבודה קיימת ומתוחזקת רק כדי לעקוב אחר
השיעורים. לעבודה יומיומית חדשה, עדיף להשתמש בגרסת תיקון נתמכת ועדכנית של 3.13; השתמש
בסביבת 3.13.5 מבודדת כשצריך לשחזר בדיוק את בסיס ההוראה הזה.
דף הגרסה של [3.13.5](https://www.python.org/downloads/release/python-3135/)
מספק את תוכניות ההתקנה הרשמיות שלה.

אל תשלב את תלויות הקורס עם סביבת Python גלובלית ישנה.
בשיעורי Azure Machine Learning יש סביבת עבודה נפרדת ורשימת בדיקה של הרשאות
ב- [שיעור 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. הורד תוכנית התקנה נתמכת של Python 3.13 מ- [python.org](https://www.python.org/downloads/), או השתמש בגרסת הבסיס המדויקת המקושרת למעלה.
2. במהלך ההתקנה, סמן את האפשרות "Add Python to PATH"
3. אמת את ההתקנה:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

אם הגרסה אינה בטווח הנתמך 3.12–/3.13, התקן מפרש נתמך
בהתאם להוראות ההפצה שלך או באמצעות מנהל גרסאות מאושר.
אל תחליף את Python שמגיע עם מערכת ההפעלה. ב-macOS/וב-Linux, השתמש בפקודה של
המפרש שאומת (לדוגמה `python3.13`) במקום `python`
כדי ליצור את הסביבה הווירטואלית בהמשך.

### שלב 4: הגדרת סביבת Python

מומלץ להשתמש בסביבה וירטואלית כדי לשמור על התלויות מבודדות.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**שורת הפקודה:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

אם הארגון שלך מגביל את ההפעלה ב-PowerShell, אל תשנה את המדיניות שלו: השתמש ב- `.\venv\Scripts\python.exe` במקום `python` בפקודות הבאות.

### שלב 5: התקנת חבילות Python

התקן את פרופיל התלויות שבמאגר לתוך הסביבה הווירטואלית שלך:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` מפרט את התלויות הישירות; `requirements.txt` מתעד את הגרסאות שנפתרו. השאר את הגדרות החבילות של הארגון שלך מחוץ למאגר הזה. אל תעתיק אסימונים או כתובות של מאגרים פרטיים לקובצי הפרויקט. לשיעורי R דרושה התקנת R נפרדת והחבילות המפורטות ב- [מדריך ההגדרה](3-Data-Visualization/R/README.md); התקנת חבילות Python אינה מתקינה את R.

### שלב 6: התקנת Node.js ו-npm (עבור אפליקציית החידון)

השתמש ב- **Node.js 22.24 או בגרסת LTS נתמכת חדשה יותר שעומדת בדרישה של כל אפליקציה `engines` שלה**, עם npm. נדרש Node עבור החידון, פרויקט האינטרנט להמחשה חזותית וייצוא PDF, אך לא עבור סקריפטי Python למתחילים.

**Windows/macOS:**

- הורד מ- [nodejs.org](https://nodejs.org/) (מומלץ להשתמש בגרסת LTS)
- הפעל את תוכנית ההתקנה

**Linux:**
פעל לפי [הוראות ההתקנה הרשמיות של Node.js](https://nodejs.org/en/download)
עבור ההפצה שלך או השתמש במנהל גרסאות מאושר. ודא שהגרסה שנבחרה
עומדת בדרישת `engines` הפרויקט; גרסת ברירת המחדל של הפצה עשויה
להיות ישנה יותר. אל תעביר הורדה שלא נבדקה אל מעטפת עם הרשאות גבוהות.

```bash
# Verify installation
node --version
npm --version
```

### שלב 7: התקנת התלויות של אפליקציית החידון

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### שלב 8: התקנת Docsify (אופציונלי)

כדי להציג את התיעוד באופן מקומי:

```bash
npm install -g docsify-cli
```

אירוח מקומי אינו זהה לעבודה ללא חיבור לאינטרנט: נכסי CDN של Docsify, סרטונים, קישורים חיצוניים ושירותי ענן עדיין דורשים חיבור לרשת.

## אימות ההתקנה

### בדיקת Python ו-Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

הדפדפן אמור להיפתח עם ממשק Jupyter. פתח קובץ של שיעור ובחר את ליבת Python של הסביבה הווירטואלית. הפעל מחדש את הליבה לפני `.ipynb` הפעלת **הכול**. פעל לפי ההוראות של השיעור לגבי ספריית העבודה: מחברות רבות טוענות נתונים ביחס לספרייה שבה הן נמצאות.

משורש המאגר, אמת את הדוגמאות למתחילים:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

עיין ב- [VALIDATION.md](VALIDATION.md) למידע על גבולות האימות של מחברות באנגלית, R, אינטרנט וענן. בדיקה מקומית שעברה בהצלחה אינה מאמתת פעולות Azure בתשלום.

### בדיקת אפליקציית החידון

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

פתח את הכתובת שהודפסה על ידי Vite, בדרך כלל `http://localhost:5173`. אם הפורט הזה תפוס, ייתכן ש-Vite יבחר פורט אחר.

### בדיקת שרת התיעוד

```bash
# From the root directory of the repository
docsify serve
```

התיעוד אמור להיות זמין בכתובת `http://localhost:3000`.

## שימוש ב-VS Code

התקן את ההרחבות Python ו-Jupyter של VS Code, פתח את המאגר ובחר את המפרש שבתוך `venv`. אפשר להשתמש באותן פקודות כמו בהתקנה המקומית שלמעלה.

אין קובץ הגדרה של `.devcontainer` שנכלל במאגר. אם תבחר ליצור קובץ כזה, התקן את אותו פרופיל תלויות ואמת אותו לפני שתשתף אותו עם כיתה; האפשרות “Reopen in Container” לבדה אינה מספקת הגדרה מלאה של סביבת הקורס.

## השלבים הבאים

- עיין בקובץ [README.md](README.md) לסקירה כללית של תוכנית הלימודים
- קרא את [USAGE.md](USAGE.md) למידע על תהליכי עבודה נפוצים ודוגמאות
- עיין ב- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) אם נתקלת בבעיות
- עיין ב- [CONTRIBUTING.md](CONTRIBUTING.md) אם ברצונך לתרום

## קבלת עזרה

אם נתקלת בבעיות:

1. עיין במדריך [TROUBLESHOOTING.md](TROUBLESHOOTING.md) לפתרון בעיות
2. חפש ב- [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. הצטרף לקהילת [Discord](https://aka.ms/ds4beginners/discord)
4. צור issue חדש עם מידע מפורט על הבעיה שלך

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->