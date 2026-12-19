# המחשת התפלגויות

|![ סקיצת המחשה מאת [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/he/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| המחשת התפלגויות – _סקיצת המחשה מאת [@nitya](https://twitter.com/nitya)_ |

בשיעור הקודם בדקתם ערכי מוטת כנפיים חשודים והשוויתם בין קטגוריות של עופות לפי אורך. כאן תבדקו כיצד המדידות מתפלגות בין המינים הרשומים. ערך חשוד ראוי לבדיקה; חריג אינו בהכרח שגיאה.

## [בחן לפני ההרצאה](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## חקרו את מערך הנתונים של העופות

דרך נוספת לחקור נתונים היא לבחון את ההתפלגות שלהם, כלומר את האופן שבו הנתונים מאורגנים לאורך ציר. למשל, אולי תרצו ללמוד על ההתפלגות הכללית של מוטת הכנפיים המרבית או של מסת הגוף המרבית של עופות ממינסוטה במערך הנתונים הזה. 

בואו נגלה כמה עובדות על התפלגויות הנתונים במערך הנתונים הזה. בקובץ _notebook.ipynb_ שבתיקיית השורש של תיקיית השיעור, ייבאו את Pandas, את Matplotlib ואת הנתונים שלכם:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | ברווז שורק שחור-בטן | Dendrocygna autumnalis | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | ברווז שורק חום       | Dendrocygna bicolor    | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | אווז שלג                   | Anser caerulescens     | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | אווז רוס                 | Anser rossii           | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | אווז לבן-מצח גדול  | Anser albifrons        | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


באופן כללי, אפשר להתרשם במהירות מאופן התפלגות הנתונים באמצעות תרשים פיזור, כפי שעשינו בשיעור הקודם:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![האורך המרבי לפי סדר](../../../../translated_images/he/scatter-wb.9d98b0ed7f0388af.webp)

כל נקודה מייצגת את האורך המרבי בסנטימטרים של מין אחד, בקיבוץ לפי סדר ביולוגי. כדי לראות כמה מינים נופלים בכל טווח מדידה, השתמשו בהיסטוגרמה.

## עבודה עם היסטוגרמות

היסטוגרמה **היסטוגרמה** מחלקת ערכים מספריים למרווחים הנקראים **מחלקות**, ואז סופרת את התצפיות בכל מרווח. בניגוד לתרשים עמודות של קטגוריות בעלות שמות, הציר האופקי שלה מבוסס על סולם מספרי. כאן, `kind='hist'` מציירת היסטוגרמה של מסת הגוף המרבית; כל שורה סופרת מין אחד, ולא עוף בודד.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![התפלגות בכל מערך הנתונים](../../../../translated_images/he/dist1-wb.0d0cac82e2974fbb.webp)

לרוב המינים הרשומים מסת גוף מרבית הנמוכה מ־2,000 גרם. נסו להשתמש ב־30 מחלקות במקום ב־10 כדי לראות פרטים עדינים יותר. בחירת המחלקות משנה את התצוגה, אך לא את התצפיות שבבסיס הנתונים:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![התפלגות בכל מערך הנתונים עם פרמטר מחלקות גדול יותר](../../../../translated_images/he/dist2-wb.2c0a7a3499b2fbf5.webp)

ההתפלגות המלאה היא **מוטה ימינה**: רוב התצפיות נמצאות בקצה הנמוך, עם זנב ארוך לכיוון המסות הגדולות יותר. כדי לחקור מינים קטנים יותר, בחרו תת־קבוצה — אך תארו בבירור את המסנן, כי התרשים החדש כבר אינו מייצג את כל המינים.

בחרו מינים שמסת הגוף המרבית שלהם גדולה מ־1 גרם וקטנה מ־60 גרם, והשתמשו ב־40 מחלקות:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![היסטוגרמה מסוננת](../../../../translated_images/he/dist3-wb.64b88db7f9780200.webp)

✅ כדי לחזור להתפלגות המלאה, הציגו `birds['MaxBodyMass']` במקום `filteredBirds['MaxBodyMass']`. בחירת עמודה וסינון שורות הן פעולות שונות.

אפשר גם לנסות כמה שיפורים נחמדים לצבעים ולתוויות בהיסטוגרמה:

היסטוגרמה **היסטוגרמה דו־ממדית** מחלקת שני צירים מספריים לתאים מלבניים. צבעו של כל מלבן מראה כמה תצפיות נמצאות בצמד הטווחים הזה. השוו בין מסת הגוף המרבית בגרמים לבין האורך המרבי בסנטימטרים:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

סרגל הצבעים מציג את מספר המינים, ולא את עוצמת המתאם. בדקו היכן התצפיות מתקבצות, ואז בדקו אם הקשר הנראה לעין נשמר גם בבחירות שונות של מחלקות.

![תרשים דו־ממדי](../../../../translated_images/he/2D-wb.ae22fdd33936507a.webp)

היסטוגרמות מתאימות היטב כברירת מחדל לנתונים מספריים. מה עושים אם רוצים לראות התפלגויות לפי נתוני טקסט? 

## חקרו התפלגויות במערך הנתונים באמצעות נתוני טקסט 

מערך הנתונים הזה כולל גם מידע שימושי על קטגוריית העוף ועל הסוג, המין והמשפחה שלו, וכן על מצב השימור שלו. בואו נעמיק במידע הזה על השימור. כיצד העופות מתפלגים לפי מצב השימור שלהם?

> ✅ במערך הנתונים נעשה שימוש בכמה ראשי תיבות לתיאור מצב השימור. ראשי התיבות האלה לקוחים מ [קטגוריות הרשימה האדומה של IUCN](https://www.iucnredlist.org/), ארגון המתעד את מצבם של מינים.
> 
> - CR: בסכנת הכחדה חמורה
> - EN: בסכנת הכחדה
> - EX: נכחד
> - LC: ללא חשש
> - NT: קרוב לסיכון
> - VU: פגיע

קבצו את מוטות הכנפיים המזעריות המספריות לפי מצב שימור. השתמשו באותם גבולות מחלקות לכל הקבוצות, כדי שאפשר יהיה להשוות בין הספירות. כאן אנחנו **מערימים** את הספירות: הגובה הכולל מייצג את מספר כל המינים באותה מחלקה. לעומת זאת, **הצבה בשכבות**, מציירת סרגלים שקופים זה על גבי זה, בלי לחבר את הגבהים שלהם. ציר ה־y מציג ספירה, ולא מוטת כנפיים או מסה.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![מוטת כנפיים ומצב שימור בקיבוץ](../../../../translated_images/he/histogram-conservation-wb.3c40450eb072c14d.webp)

המדגם המסונן כולל 179 מינים בקטגוריית LC, 10 ב־NT, 3 ב־VU ואחד ב־EN; בקטגוריות EX ו־CR אין תצפיות. לכן הספירות הגולמיות משקפות בעיקר את קבוצת LC, ולא מעידות על כך שמוטת כנפיים מנבאת מצב שימור. בדקו שיעורים או מסננים אחרים לפני שתגבשו מסקנה. האיור ההיסטורי שלמעלה קדם לגרסה עם מחלקות משותפות ועמודות מוערמות; התרשים הנוכחי שלכם אמור להציג את התוויות והספירות המצוינות בקוד.

## תרשימי צפיפות

אומדן צפיפות **אומדן צפיפות גרעיני (KDE)** מצייר אומדן חלק של התפלגות מספרית. הציר האנכי הוא צפיפות הסתברות, ולא ספירה: השטח מתחת לעקומה מנורמלת הוא 1. אין לכך קשר לצפיפות אוכלוסיית העופות, שלצורך חישובה דרוש מספר העופות הבודדים ליחידת שטח.

כדי לעבוד עם תרשימי צפיפות, הכירו ספריית תרשימים חדשה, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

טענו את Seaborn ונסו תרשים צפיפות בסיסי:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![תרשים צפיפות](../../../../translated_images/he/density1.8801043bd4af2567.webp)

העקומה מסכמת את אותם ערכי מוטת כנפיים מזערית כמו ההיסטוגרמה, אך אי אפשר להשוות ישירות את גובהה לגובה של עמודת ספירה. כפי ש [התיעוד של Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) מסביר, החלקה עלולה להסתיר מבנה או לחרוג מגבולות תקפים. תצפיות חריגות הן סיבה לבדוק את הנתונים, ולא סיבה אוטומטית להסיר אותן.

כעת אמדו את ההתפלגות של מסת הגוף המרבית. האומדן מחשב צפיפות מהתצפיות המקוריות; הוא אינו מחליק את הגבהים של היסטוגרמה קיימת:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![קו מסת גוף מוחלק](../../../../translated_images/he/density2.8e7647257060ff54.webp)

רוחב הפס **רוחב הפס** קובע את מידת ההחלקה. ערך קטן יותר `bw_adjust` חושף יותר שונות מקומית; ערך גדול יותר מחליק יותר. אף אחת מההגדרות אינה מדויקת יותר באופן אוטומטי:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![קו מסת גוף פחות מוחלק](../../../../translated_images/he/density3.84ae27da82f31e6b.webp)

✅ קראו על הפרמטרים הזמינים לסוג תרשים זה והתנסו!

השוו התפלגויות של מסת גוף לפי סדר ביולוגי. עם `common_norm=False`, השטח מתחת לעקומה של כל קבוצה הוא 1, ולכן משווים צורות ולא גדלי קבוצות. השאירו לצד התרשים טבלת ספירות שתציג כמה נתונים תומכים בכל עקומה:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![מסת גוף לפי סדר](../../../../translated_images/he/density4.e9d6c033f15c500f.webp)

אפשר גם להשוות בין שני משתנים. אומדן צפיפות גרעיני (KDE) דורש מספיק תצפיות משתנות. השאירו את כל המינים כנקודות, אך אמדו צפיפות רק לקבוצות שיש בהן לפחות חמש תצפיות ומטריצת שונות משותפת שאינה סינגולרית (שונות בשני הכיוונים). תנאי הסף הזה לצורכי לימוד אינו מבטיח אמינות סטטיסטית.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![כמה צפיפויות זו על גבי זו](../../../../translated_images/he/multi.56548caa9eae8d0f.webp)

שלוש התצפיות בקטגוריית VU והתצפית היחידה בקטגוריית EN נשארות גלויות כנקודות, ולא כקווי מתאר של צפיפות שאינם אמינים. בדקו אם מדגם גדול יותר יתמוך בקיבוץ הנראה לעין לפני שתפרשו אותו.

## 🚀 אתגר

מצאו דוגמאות להיסטוגרמות מתחום אחר. איזו מדידה מוצגת, מה סופרת כל מחלקה, וכיצד רוחב המחלקה משפיע על הסיפור? תרשים מורכב יותר אינו בהכרח שימושי יותר.

## [בחן לאחר ההרצאה](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## חזרה ולימוד עצמי

בשיעור הזה השתמשתם ב־Matplotlib והתחלתם לעבוד עם Seaborn כדי להציג תרשימים מתוחכמים יותר. חקרו את הנושא `kdeplot` ב־Seaborn, "עקומת צפיפות הסתברות רציפה בממד אחד או יותר". עברו על [התיעוד](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) כדי להבין כיצד היא פועלת.

## מטלה

[יישמו את המיומנויות שלכם](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->