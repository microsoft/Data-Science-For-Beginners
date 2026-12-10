# חידונים

החידונים האלה הם החידונים שלפני ההרצאה ואחריה בתוכנית הלימודים למדעי הנתונים ב-https://aka.ms/datascience-beginners
## הוספת מערכת חידונים מתורגמת

הוסיפו תרגום לחידון על ידי יצירת מבני חידונים תואמים בתיקיות `assets/translations`. החידונים הקנוניים נמצאים ב-`assets/translations/en`. החידונים מחולקים לכמה קבוצות. הקפידו להתאים את המספור למקטע החידון המתאים. בתוכנית הלימודים הזו יש 40 חידונים בסך הכול, והספירה מתחילה ב-0.

לאחר עריכת התרגומים, ערכו את הקובץ index.js בתיקיית התרגום כדי לייבא את כל הקבצים בהתאם למוסכמות שב-`en`.

ערכו את הקובץ `index.js` שב-`assets/translations` כדי לייבא את הקבצים החדשים המתורגמים.

לאחר מכן, ערכו את התפריט הנפתח שב-`App.vue` באפליקציה הזו כדי להוסיף את השפה שלכם. התאימו את הקיצור המקומי לשם התיקייה של השפה שלכם.

לבסוף, ערכו את כל הקישורים לחידונים בשיעורים המתורגמים, אם יש כאלה, כדי לכלול את ההתאמה המקומית הזו כפרמטר שאילתה: לדוגמה, `?loc=fr`.



## הגדרת הפרויקט

השתמשו ב-Node.js 22.13.0+ (22.x), 24+ (24.x), או 26+ וב-npm.
הריצו את הפקודות האלה מתוך `quiz-app`:

```sh
npm ci
```

### קומפילציה וטעינה מחדש חמה לצורכי פיתוח

```
npm run serve
```

### קומפילציה ומזעור לצורכי ייצור

```
npm run build
```

### בדיקת קבצים בעזרת Lint

```sh
npm run lint
```

לתיקונים אוטומטיים, הריצו `npm run lint -- --fix`.

### הרצת בדיקות רגרסיה

```sh
npm test
npm audit
```

הבדיקות מכסות ניתוב לחידונים, בחירת אזור ושפה, משוב על תשובות והשלמה.

### התאמה אישית של התצורה

האפליקציה משתמשת ב-Vue 3, ב-Vue Router 4, ב-vue-i18n 11 וב-Vite. עיינו ב
[הפניה לתצורת Vite](https://vite.dev/config/). אין עוד צורך ב-Vue CLI וב-Babel.
נתוני החידונים נשארים ב-`src/assets/translations`; הם מוצגים
כטקסט פשוט, ולא עוברים קומפילציה כתבניות הודעה של vue-i18n.

ברירת המחדל של הבסיס הציבורי היא `/`. לפריסה בנתיב משנה, הריצו
`npm run build -- --base=/quizzes/` (או `npm run serve -- --base=/quizzes/`
לצורך פיתוח מקומי). היסטוריית הנתב וכתובות הנכסים משתמשות באותו בסיס.
הגדירו את המארח כך שיגיש את `index.html` עבור נתיבי היסטוריה כגון `/quiz/0`;
בפריסה בנתיב משנה, הגדירו את תחום התחולה של ברירת המחדל הזו גם לנתיב המשנה.
הקובץ הקיים `public/routes.json` וה-favicon מועתקים אל `dist` ללא שינוי.
פרסו את `dist`, ולא את תיקיית המקור. הקבצים `dist` שבמעקב נוצרים מחדש
באמצעות `npm run build`; בנו מחדש לאחר שינויים בתלויות או במקור.

גם `?loc=en`, `?loc=es` והתרגום החלקי הקיים של `?loc=fr` נשארים
נתמכים. פרמטרים לא מוכרים או חוזרים של אזור ושפה חוזרים לברירת המחדל באנגלית.
קישורי הבית והחידונים שומרים על אזור השפה שנבחר.

תודות: תודה ליוצרים של הגרסה המקורית של אפליקציית החידונים הזו: https://github.com/arpan45/simple-quiz-vue

## פריסה ב-Azure

הנה מדריך שלב אחר שלב שיעזור לכם להתחיל:

1. צרו Fork של מאגר GitHub
ודאו שקוד אפליקציית האינטרנט הסטטית שלכם נמצא במאגר GitHub שלכם. צרו Fork של המאגר הזה.

2. צרו אפליקציית אינטרנט סטטית ב-Azure
- צרו [חשבון Azure](http://azure.microsoft.com)
- עברו אל [פורטל Azure](https://portal.azure.com) 
- לחצו על “Create a resource” וחפשו “Static Web App”.
- לחצו על “Create”.

3. הגדירו את אפליקציית האינטרנט הסטטית
- יסודות: מינוי: בחרו את מינוי Azure שלכם.
- קבוצת משאבים: צרו קבוצת משאבים חדשה או השתמשו בקבוצה קיימת.
- שם: ספקו שם לאפליקציית האינטרנט הסטטית שלכם.
- אזור: בחרו את האזור הקרוב ביותר למשתמשים שלכם.

- #### פרטי פריסה:
- מקור: בחרו “GitHub”.
- חשבון GitHub: אשרו ל-Azure גישה לחשבון GitHub שלכם.
- ארגון: בחרו את ארגון GitHub שלכם.
- מאגר: בחרו את המאגר שמכיל את אפליקציית האינטרנט הסטטית שלכם.
- ענף: בחרו את הענף שממנו תרצו לפרוס.

- #### פרטי בנייה:
- הגדרות קבועות מראש לבנייה: בחרו את המסגרת שבה נבנתה האפליקציה שלכם (למשל React, Angular, Vue ועוד).
- מיקום האפליקציה: ציינו את התיקייה שמכילה את קוד האפליקציה שלכם (למשל / אם הוא נמצא בתיקיית השורש).
- מיקום ה-API: אם יש לכם API, ציינו את המיקום שלו (אופציונלי).
- מיקום הפלט: ציינו את התיקייה שבה נוצר פלט הבנייה (למשל build או dist).

4. בדקו וצרו
בדקו את ההגדרות שלכם ולחצו על “Create”. Azure יגדיר את המשאבים הנדרשים ויצור תהליך עבודה של GitHub Actions במאגר שלכם.

5. תהליך עבודה של GitHub Actions
Azure ייצור באופן אוטומטי קובץ תהליך עבודה של GitHub Actions במאגר שלכם (.github/workflows/azure-static-web-apps-<name>.yml). תהליך העבודה הזה יטפל בתהליך הבנייה והפריסה.

6. עקבו אחר הפריסה
עברו אל הכרטיסייה “Actions” במאגר GitHub שלכם.
אתם אמורים לראות תהליך עבודה שרץ. תהליך העבודה הזה יבנה ויפרוס את אפליקציית האינטרנט הסטטית שלכם ב-Azure.
לאחר שתהליך העבודה יסתיים, האפליקציה שלכם תהיה זמינה בכתובת Azure שסופקה.

### דוגמה לקובץ תהליך עבודה

הנה דוגמה לאופן שבו עשוי להיראות קובץ תהליך העבודה של GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### משאבים נוספים
- [תיעוד Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [תיעוד GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->