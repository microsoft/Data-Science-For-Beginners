# המחשות חזותיות

![דבורה על פרח לבנדר](../../../translated_images/he/bee.0aa1d91132b12e3a.webp)
> צילום מאת <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> ב־ <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


המחשת נתונים היא אחת המשימות החשובות ביותר של מדען נתונים. תמונות שוות אלף מילים, והמחשה חזותית יכולה לעזור לכם לזהות בנתונים שלכם כל מיני דברים מעניינים, כגון קפיצות, חריגים, קבוצות ומגמות, ועוד — דברים שיכולים לעזור לכם להבין את הסיפור שהנתונים שלכם מנסים לספר.

בחמשת השיעורים האלה תגלו נתונים שמקורם בטבע ותיצרו המחשות חזותיות מעניינות ויפהפיות באמצעות מגוון טכניקות.

הגדירו את [סביבת Python המשותפת](../INSTALLATION.md) לפני פתיחת המחברות (pandas, NumPy, Matplotlib, Seaborn ו-PyWaffle). הריצו כל מחברת כאשר התיקייה שלה היא תיקיית העבודה: דוגמאות ה-README של השיעורים משתמשות ב- `../../data`, ואילו מחברות העיון שב- `solution` משתמשות ב- `../../../data`. מחברות הפתיחה, שכוללות כותרות בלבד, משאירות את הניתוח לכם. לקבלת מידע על חבילות R, תיקיות עבודה ובדיקות הרצה, פעלו לפי [מדריך ההגדרה של R](R/README.md).

הריצו את הבדיקות הממוקדות של Python משורש המאגר באמצעות `python -m unittest discover -s 3-Data-Visualization/tests -v`. הן מריצות את ארבע מחברות העיון, את מחברת המתאמים ואת קטעי הקוד באנגלית בשיעורי Python, שומרות תרשימים שנוצרו תחת `artifacts`, ובודקות תוצאות מספריות. לתרגול נוסף של חיזוי קלאסי, הקורס של Microsoft [למידת מכונה למתחילים](https://github.com/microsoft/ML-For-Beginners) ממשיך לפתח את מיומנויות חקר הנתונים האלה.

| מספר הנושא | נושא | שיעור מקושר | מחבר/ת |
| :-----------: | :--: | :-----------: | :----: |
| 1. | המחשת כמויות | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | המחשת התפלגות | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | המחשת פרופורציות | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | המחשת קשרים | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | יצירת המחשות חזותיות בעלות משמעות | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## קרדיטים

שיעורי ההמחשה החזותית האלה נכתבו באהבה 🌸 על ידי [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) ו- [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 הנתונים על ייצור דבש בארצות הברית לקוחים מהפרויקט של Jessica Li ב- [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). ה [נתונים](https://usda.library.cornell.edu/concern/publications/rn301137d) מבוססים על נתוני [משרד החקלאות של ארצות הברית](https://www.nass.usda.gov/About_NASS/index.php).

🍄 נתוני הפטריות Agaricus/ו-Lepiota לקוחים מ- [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), ועובדו מחדש בידי Hatteras Dunton. הם מתארים דגימות היפותטיות של 23 מינים של פטריות בעלות זימים, על סמך הספר *The Audubon Society Field Guide to North American Mushrooms* (1981). מערך הנתונים המקורי נתרם למאגר UCI Machine Learning Repository בשנת 1987. זהו תרגיל בניתוח נתונים, ולא מדריך לזיהוי פטריות אכילות.

🦆 הנתונים על ציפורים במינסוטה לקוחים מ- [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ונאספו מתוך [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) בידי Hannah Collins.

כל מערכי הנתונים האלה מופצים ברישיון [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->