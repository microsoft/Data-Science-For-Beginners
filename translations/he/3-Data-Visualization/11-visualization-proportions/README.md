# המחשת יחסים

|![ סקצ׳נוט מאת [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/he/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|המחשת יחסים – _סקצ׳נוט מאת [@nitya](https://twitter.com/nitya)_ |

בשיעור הזה תמחישו **יחסים**: ספירות הקטגוריות מחולקות במספר התצפיות הכולל. מערך הנתונים של פטריות Agaricus/ו־Lepiota מכיל 8,124 דגימות היפותטיות ו־23 עמודות. מספר השורות אינו ספירה של מינים נפרדים ואינו אומדן לשכיחותם בטבע.

הדגימות האלה מיועדות ללימוד ניתוח נתונים, ולא להחלטה אם פטרייה אמיתית בטוחה לאכילה. תשוו בין שלוש דרכים להצגת חלקים מתוך שלם:

- תרשימי עוגה 🥧
- תרשימי טבעת 🍩
- תרשימי וופל 🧇

> 💡 השתמשו בדוגמאות של Matplotlib ושל PyWaffle בשיעור הזה כדי לחקור את מערך הנתונים של הפטריות. המאגר של Microsoft, [מאגר Charticulator](https://github.com/microsoft/charticulator) נשמר בארכיון; המדריכים ההיסטוריים שבו אינם מסלול לימוד נדרש או מתוחזק.

## [בוחן לפני השיעור](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## הכירו את הפטריות שלכם 🍄

פטריות הן דבר מעניין מאוד. בואו נייבא מערך נתונים כדי ללמוד אותו:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

מודפסת טבלה עם נתונים נהדרים לניתוח:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

העמודות מתארות קטגוריות באמצעות טקסט. כדי לשרטט יחסים, ספרו את השורות בכל קטגוריה; אין צורך לשייך מספרים שרירותיים לשמות הקטגוריות. בפרופיל הלימודי של הקורס ל־pandas 2.3, עמודות הטקסט האלה משתמשות בסוג `object` נתונים (סוג נתונים):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

הפלט הוא:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

גרסאות חדשות יותר של pandas עשויות להסיק סוג נתונים ייעודי למחרוזות, ולכן הרשימה שלמעלה עשויה להיות שונה. ההמרה האופציונלית הבאה משנה את עמודות הטקסט שזוהו לסוג `category` ; שלבי הספירה פועלים עם עמודות טקסט או עמודות קטגוריות.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` היא סיכום חדש המקובץ לפי מחלקת/האכילות או הרעילות; השורות המקוריות ב־ `mushrooms` עדיין זמינות. `count()` סופרת רשומות שאינן חסרות בכל עמודה. כאן הספירות האלה זהות, כי בעמודות המשמשות לתרשימים האלה אין ערכים חסרים.


| מחלקה | מספר דגימות | חלק מתוך 8,124 דגימות |
| --- | ---: | ---: |
| Edible | 4,208 | 51.8% |
| Poisonous | 3,916 | 48.2% |

הטבלה התמציתית הזאת מסכמת את הספירות שמשמשות בהמשך. העמודה `population` המקורית מכילה תוויות קטגוריה כגון ״Scattered״; `edibleclass['population']` מכילה את **מספר הרשומות שאינן חסרות**, ולא אוכלוסיית פטריות שנמדדה.

אם תפעלו לפי הסדר שמוצג בטבלה הזאת כדי ליצור את תוויות הקטגוריות, תוכלו לבנות תרשים עוגה:

## עוגה!

תרשים **עוגה** מחלק עיגול לפרוסות ביחס לספירות. השתמשו בקטגוריות שאינן חופפות זו לזו ושביחד מרכיבות את השלם המצוין. הציגו לצד התרשים טבלת ספירות, כדי שהקוראים לא יצטרכו לאמוד ערכים לפי זוויות הפרוסות.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

והנה, תרשים עוגה המציג את היחסים בנתונים האלה לפי שתי מחלקות הפטריות. חשוב מאוד להגדיר את סדר התוויות נכון, במיוחד כאן, לכן הקפידו לבדוק את הסדר שבו נבנה מערך התוויות!

![תרשים עוגה](../../../../translated_images/he/pie1-wb.e201f2fcc3354131.webp)

## סופגניות!

תרשים עוגה מעניין יותר מבחינה חזותית הוא תרשים טבעת, שהוא תרשים עוגה עם חור במרכז. בואו נבחן את הנתונים שלנו בשיטה הזאת.

בדקו את בתי הגידול השונים שבהם צומחות פטריות:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

כאן הנתונים מקובצים לפי בית גידול. יש 7 בתי גידול ברשימה, לכן השתמשו בהם כתוויות לתרשים הטבעת:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![תרשים טבעת](../../../../translated_images/he/donut-wb.be3c12a22712302b.webp)

הקוד הזה מוסיף עיגול לבן מעל מרכז העוגה. שנו את `0.40` כדי לכוונן את רדיוס החור, ולא את היחסים שבנתונים. כשיש שבע קטגוריות, לרוב קל יותר להשוות ביניהן באמצעות תרשים עמודות אופקי עם תוויות מאשר באמצעות פרוסות.

אפשר לשנות תרשימי טבעת בכמה דרכים, למשל את התוויות. בפרט, אפשר להדגיש את התוויות כדי שיהיה קל יותר לקרוא אותן. מידע נוסף זמין ב־ [תיעוד](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

עכשיו, אחרי שלמדתם לקבץ את הנתונים ולהציג אותם כתרשים עוגה או טבעת, תוכלו לחקור סוגי תרשימים נוספים. נסו תרשים וופל, שהוא פשוט דרך אחרת לבחון כמויות.

## וופלים!

תרשים ״וופל״ מציג יחסים כרשת של ריבועים. השתמשו ב־ [PyWaffle](https://pywaffle.readthedocs.io/) מתוך [סביבת הקורס המשותפת](../../INSTALLATION.md); הכינו אותה לפני פתיחת המחברת, במקום להתקין חבילות בתוך תאי הניתוח.

בחרו מקטע מהנתונים שלכם כדי לקבץ:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

צרו תרשים וופל על ידי יצירת תוויות ואז קיבוץ הנתונים:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

כל אחד מ־1,000 האריחים מייצג כ־0.1% מהתצפיות. עיגול כלפי מטה של המכסות המדויקות והקצאת האריחים הנותרים לשאריות השבריות הגדולות ביותר מבטיחים שהסכום יהיה בדיוק 1,000; ההפרש בין כל קטגוריה לחלקה המדויק קטן מאריח אחד. התוויות והצבעים משתמשים באותו אינדקס קטגוריה, ולכן הם אינם יכולים לסטות זה מזה בלי שתבחינו בכך. הדגימות ההיפותטיות האלה נועדו לניתוח בלבד, ואינן מדריך לקביעה אם פטרייה ראויה למאכל.

![תרשים וופל](../../../../translated_images/he/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle תומכת גם בסמלים ממשאבי Font Awesome הכלולים בחבילה; הסמלים הזמינים תלויים בגרסה המותקנת. אם תנסו סמלים, שמרו על גודל אחיד והציגו ספירות או אחוזים בטקסט, במקום להסתמך על צבע בלבד.

תרגלתם שלוש דרכים להצגת חלקים מתוך שלם. לפני שתבחרו באחת מהן, בדקו שהקטגוריות אינן חופפות ושהספירות שלהן מסתכמות בסך הכול המצוין. הציגו את הספירות המדויקות, והשתמשו בתרשים עמודות כאשר השוואה מדויקת חשובה יותר מהצגת חלקים מתוך שלם.

## 🚀 אתגר

השתמשו ב־Matplotlib כדי להשוות את ספירות הקטגוריות באמצעות תרשים עוגה ותרשים עמודות. שמרו על עקביות בתוויות ובצבעים של הקטגוריות, והסבירו באיזה תרשים קל יותר להשוות הבדלים קטנים.

## [בוחן לאחר השיעור](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## חזרה ולימוד עצמי

לפעמים לא ברור מתי כדאי להשתמש בתרשים עוגה, טבעת או וופל. הנה כמה מאמרים בנושא:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

חפשו מידע נוסף על ההחלטה המורכבת הזאת.

## מטלה

[נסו זאת ב־Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->