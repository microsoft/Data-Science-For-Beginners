# מדע הנתונים בענן

![תמונת ענן](../../../translated_images/he/cloud-picture.f5526de3c6c6387b.webp)

> צילום מאת [Jelleke Vanooteghem](https://unsplash.com/@ilumire) מאת [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

כשנתונים או עומסי עבודה לאימון חורגים ממה שמחשב נייד יכול להתמודד איתו, משאבי ענן יכולים לעזור.
שלושת השיעורים האלה מציגים את הענן, ואז בוחנים סיווג טבלאי קלאסי
באמצעות Azure Machine Learning Studio ו־Python SDK הנתמך
v2 (`azure-ai-ml`). מערך הנתונים ההיסטורי על אי־ספיקת לב מתעד **מוות במהלך
המעקב בקרב מטופלים עם אי־ספיקת לב**, ולא התקפי לב או הופעה של
אי־ספיקת לב. זו דוגמה לימודית, לא כלי לקבלת החלטות קליניות.

לשתי הגישות יש חוזה סכמת נתונים משותף/ופריסה מנוהלת אופציונלית באמצעות HTTPS.
הכנה מקומית ובדיקות של אובייקטים ב־SDK אינן דורשות חשבון Azure. אימון פעיל
ופריסה דורשים אישור מפורש של סביבת העבודה, ההרשאות, המכסה והתקציב; הם
קיבלו אישור; הם **לא** אומתו בבדיקות הלא־מקוונות.

![סכמת הפרויקט](../../../translated_images/he/project-schema.420e56d495624541.webp)

## נושאים

1. [למה להשתמש בענן למדעי הנתונים?](17-Introduction/README.md)
2. [מדע הנתונים בענן: גישת ״מעט קוד/או ללא קוד״ ](18-Low-Code/README.md)
3. [מדע הנתונים בענן: גישת ״Azure ML SDK״ ](19-Azure/README.md)

## למידה נוספת (רשות)

של Microsoft [בינה מלאכותית יוצרת למתחילים](https://github.com/microsoft/generative-ai-for-beginners)
עוסק בבניית יישומים של בינה מלאכותית יוצרת. זהו מסלול למידה נפרד ואופציונלי
—לא תנאי מקדים או תחליף ללמידת ML טבלאית קלאסית במודול הזה
באמצעות Azure Machine Learning Studio ו־SDK v2.

## תודות

השיעורים האלה נכתבו עם ☁️ ו־💕 על ידי [Maud Levy](https://twitter.com/maudstweets) ו־ [Tiffany Souterre](https://twitter.com/TiffanySouterre)

בדוגמאות הענן נעשה שימוש במערך הנתונים [UCI Heart failure clinical records](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
ברישיון [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
שיעור 19 מציין את קובץ המקור המדויק ואת סכום הביקורת שבהם נעשה שימוש בשני שיעורי הענן. למערך הנתונים יש גם
עותק מראה ב־Kaggle ששותף על ידי Larxel [עותק מראה ב־Kaggle ששותף על ידי Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
אין להחליף בשקט את הבתים של עותק מראה בבתים של מקור הנתונים שנבדק.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->