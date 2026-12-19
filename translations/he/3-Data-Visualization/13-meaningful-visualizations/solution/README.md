# פרויקט להמחשת נתונים של קשרים מסוכנים

בחרו גרסת Node.js נתמכת מתוך הפרופיל הכללי של המאגר שבקובץ [INSTALLATION.md](../../../INSTALLATION.md), שעומדת גם בדרישת הגרסה של האפליקציה. npm כלול ב-Node.js. הריצו את הפקודות הבאות מתוך ה `solution` ספרייה.

## הגדרת הפרויקט

```shell
npm ci
```

### קומפילציה וטעינה מחדש חמה לצורכי פיתוח

```shell
npm run serve
```

### קומפילציה ומזעור לצורכי הפקה

```shell
npm run build
```

### בדיקת הקוד באמצעות ESLint

```shell
npm run lint
```

### התאמה אישית של התצורה

ראו את [הפניה לתצורת Vite](https://vite.dev/config/).
שרת הפיתוח מאזין רק ב-localhost. קובצי ההפקה נכתבים אל `dist`.
בניית התאימות של Vue משאירה את הרכיב `vue-d3-network` של השיעור פעיל
בלי לשמר את שרשרת התלויות המיושנת של Vue CLI.

### אמת את הגרף

הרץ `npm test` כאן לבדיקות זהות בשני מערכי הנתונים (176 אותיות ו־15 תווים, כולל האות 1) ולדחיית שמות לא מוכרים. של פרויקט ההתחלה `createLinks()` עדיין נותר בגדר תרגיל. מתאם D3 מעתיק צמתים וקישורים למצב סימולציה לא־תגובתי, כך שעדכוני הקואורדינטות של D3 אינם מפעילים שוב ושוב את משגיחי הקלט של Vue; קריאת החזרה של ה־tick שלו מרעננת את הגרף המוצג, ופירוק הרכיב עוצר את הסימולציה.

לבדיקות בדפדפן, הכינו את Chromium של Playwright באמצעות תהליך התקנת הדפדפן המאושר שלכם. תוכלו להפנות `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` אל קובץ הפעלה קיים של Chromium במקום להוריד אותו. משורש המאגר, בנו את שתי האפליקציות מחוץ לתיקיות פלט המקור, ואז הריצו:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

הבדיקה מפעילה שרת loopback בלבד, חוסמת בקשות חיצוניות של הדפדפן, בודקת צמתים/קישורים, אנימציה, שינוי גודל וניקוי, ושומרת צילומי מסך תחת `3-Data-Visualization/artifacts`, וסוגרת את הדפדפן ואת השרת. יש להתקין תלויות בשתי תיקיות האפליקציה לפני הבנייה; Playwright היא תלות פיתוח של הפתרון בלבד.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->