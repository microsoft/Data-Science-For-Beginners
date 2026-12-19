# הצגת נתוני נמלי תעופה

סופק לך [מסד נתונים](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) שנבנה על גבי [SQLite](https://sqlite.org/index.html) שמכיל מידע על נמלי תעופה. הסכמה מוצגת להלן. תשתמשו בתוסף [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ב־ [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) כדי להציג מידע על נמלי התעופה בערים שונות.

## הוראות

כדי להתחיל במטלה, יהיה עליכם לבצע כמה צעדים. תצטרכו להתקין כמה כלים ולהוריד את מסד הנתונים לדוגמה.

### הגדרת המערכת

אפשר להשתמש ב־Visual Studio Code ובתוסף SQLite כדי לעבוד עם מסד הנתונים.

1. עברו אל [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ופעלו לפי ההוראות להתקנת Visual Studio Code
1. התקינו את התוסף [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) לפי ההוראות בדף שלו ב־Marketplace

### הורדה ופתיחה של מסד הנתונים

בשלב הבא תורידו ותפתחו את מסד הנתונים.

1. הורידו את [קובץ מסד הנתונים מ־GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ושמרו אותו בתיקייה
1. פתחו את Visual Studio Code
1. פתחו את מסד הנתונים בתוסף SQLite על ידי בחירה ב־ **Ctl-Shift-P** (או **Cmd-Shift-P** ב־Mac) והקלדה של `SQLite: Open database`
1. בחרו באפשרות **Choose database from file** ופתחו את הקובץ **airports.db** שהורדתם קודם לכן
1. לאחר פתיחת מסד הנתונים (לא תראו עדכון על המסך), צרו חלון שאילתה חדש על ידי בחירה ב־ **Ctl-Shift-P** (או **Cmd-Shift-P** ב־Mac) והקלדה של `SQLite: New query`

לאחר פתיחת החלון, תוכלו להשתמש בחלון השאילתה החדש כדי להריץ פקודות SQL מול מסד הנתונים. כדי להריץ שאילתות מול מסד הנתונים, תוכלו להשתמש בפקודה **Ctl-Shift-Q** (או **Cmd-Shift-Q** ב־Mac) .

> [!NOTE] 
> למידע נוסף על תוסף SQLite, תוכלו לעיין ב־ [תיעוד](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## סכמת מסד הנתונים

סכמה של מסד נתונים מתארת את העיצוב והמבנה של הטבלאות שלו. מסד הנתונים **airports** כולל שתי טבלאות, `cities`המכילה רשימה של ערים בבריטניה ובאירלנד, ו־ `airports`המכילה רשימה של כל נמלי התעופה. מכיוון שבערים מסוימות עשויים להיות כמה נמלי תעופה, נוצרו שתי טבלאות לאחסון המידע. בתרגיל הזה תשתמשו בצירופים כדי להציג מידע על ערים שונות.

| Cities           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK ל־id ב־ **Cities**) |

## מטלה

צרו שאילתות שיחזירו את המידע הבא:

1. כל שמות הערים בטבלת `Cities` טבלת
1. כל הערים באירלנד בטבלת `Cities` טבלת
1. כל שמות נמלי התעופה, יחד עם העיר והמדינה שלהם
1. כל נמלי התעופה בלונדון, בריטניה

## מחוון הערכה

| מצטיין | מספק | טעון שיפור |
| --------- | -------- | ----------------- |
| ארבע שאילתות קריאה בלבד שניתן להריץ מחזירות את העמודות והשורות המבוקשות; מוסבר מדוע חלק מנמלי התעופה אינם מתאימים | לפחות שלוש שאילתות פועלות, אך הצירופים או הפרשנות דורשים הבהרה | פחות משלוש שאילתות נכונות, או צירוף ללא מפתח תואם |

## שאילתות ובדיקות לדוגמה

המאגר כבר כולל את `airports.db`; אין צורך להוריד אותו לאחר השכפול. עורך שתומך ב־SQLite או המודול `sqlite3` של ספריית Python הסטנדרטית יכולים להריץ שאילתות מקומיות. אל תערכו את מסד הנתונים כדי להתאים את מספרי הרשומות.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

בגרסה המצורפת, צפויות **170**, **16**, **180** ו־ **6** רשומות, בהתאמה. יש 181 נמלי תעופה, אך לאחד מהם אין עיר תואמת; צירוף פנימי משמיט אותו. מצאו אותו באמצעות `LEFT JOIN` וגם `WHERE cities.id IS NULL`. צירוף יכול גם להגדיל את מספר הרשומות כאשר המפתחות אינם ייחודיים, לכן בדקו תמיד את המפתחות במקום להניח שמספרי הרשומות בשתי הטבלאות זהים.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->