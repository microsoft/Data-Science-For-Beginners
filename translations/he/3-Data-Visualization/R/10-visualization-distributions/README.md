# המחשת התפלגויות

|![סקצ'נוט המסכם התפלגויות והיסטוגרמות](../../../../../translated_images/he/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| המחשת התפלגויות – _סקצ'נוט מאת [@nitya](https://twitter.com/nitya)_ |

בשיעור הקודם בדקתם ערכים חשודים של מוטת כנפיים והשוויתם בין קטגוריות של ציפורים לפי אורך. כאן תבדקו כיצד המדידות מתפלגות בין המינים המופיעים ברשימה. ערך חשוד ראוי לבדיקה; חריג אינו בהכרח שגיאה.

## [בוחן לפני השיעור](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## בדיקת מערך הנתונים של הציפורים

דרך נוספת להעמיק בנתונים היא לבחון את ההתפלגות שלהם, כלומר כיצד הם מסודרים לאורך ציר. למשל, אולי תרצו ללמוד על ההתפלגות הכללית של מוטת הכנפיים המרבית או של מסת הגוף המרבית של הציפורים במינסוטה במערך הנתונים הזה. 

הפעילו את R בתיקיית השיעור הזו, כאשר `ggplot2` כבר מותקן (עיינו ב [מדריך להתקנה ולאימות של R](../README.md)). השאירו את כל הציפורים עבור היסטוגרמות של מסת הגוף: הסינון לפי מוטת כנפיים בלבד משיעור 09 אינו חל על מסת הגוף.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | שם                         | ScientificName         | קטגוריה              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | ברווז שורק שחור-בטן | Dendrocygna autumnalis | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | ברווז שורק חום       | Dendrocygna bicolor    | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | אווז השלג                   | Anser caerulescens     | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | אווז רוס                 | Anser rossii           | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | אווז לבן-מצח גדול  | Anser albifrons        | ברווזים/אווזים/עופות מים | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

באופן כללי, אפשר להתרשם במהירות מהתפלגות הנתונים באמצעות תרשים פיזור, כפי שעשינו בשיעור הקודם:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![האורך המרבי לפי סדר טקסונומי](../../../../../translated_images/he/max-length-per-order.e5b283d952c78c12.webp)

כל נקודה מייצגת את האורך המרבי של מין אחד, בסנטימטרים, לפי סדר טקסונומי. כדי לראות כמה מינים נמצאים בכל טווח של מדידה, השתמשו בהיסטוגרמה.

## עבודה עם היסטוגרמות

ה **היסטוגרמה** מחלקת ערכים מספריים למרווחים הנקראים **מחלקות**, ואז סופרת את התצפיות בכל מרווח. בניגוד לתרשים עמודות של קטגוריות בעלות שמות, הציר האופקי שלה מבוסס על סולם מספרי. ב-ggplot2, `geom_histogram()` יוצר את העמודות האלה. כאן, כל שורה סופרת מין אחד, ולא ציפור בודדת.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![התפלגות על פני מערך הנתונים כולו](../../../../../translated_images/he/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

לרוב המינים ברשימה מסת גוף מרבית הנמוכה מ-2,000 גרם. נסו להשתמש ב-30 מחלקות במקום ב-10 כדי לראות פרטים עדינים יותר. בחירת המחלקות משנה את התצוגה, לא את התצפיות עצמן:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![התפלגות-30-מחלקות](../../../../../translated_images/he/distribution-30bins.6a3921ea7a421bf7.webp)

ההתפלגות המלאה היא **מוטה ימינה**: רוב התצפיות נמצאות בקצה הנמוך, עם זנב ארוך לעבר מסות גדולות יותר. כדי לבחון מינים קטנים יותר, בחרו תת-קבוצה — אך תארו בבירור את הסינון, כי התרשים החדש כבר אינו מייצג את כל המינים.

סננו את הנתונים כך שיכללו רק ציפורים שמסת גופן המרבית גדולה מ-1 גרם וקטנה מ-60 גרם, והציגו 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![היסטוגרמה מסוננת](../../../../../translated_images/he/filtered-histogram.6bf5d2bfd8253322.webp)

✅ כדי לחזור לכל 443 המינים, השתמשו ב `data=birds` במקום ב `data=birds_filtered_1`. השאירו את `aes(x=MaxBodyMass)` כדי לבחור באותה מדידה.

אפשר גם לנסות להוסיף להיסטוגרמה צבע ותוויות:

היסטוגרמה **דו-ממדית** מחלקת שני צירים מספריים למחלקות מלבניות. הצבע של כל מלבן מציג כמה תצפיות נמצאות בצמד הטווחים המתאים. השוו בין מסת הגוף המרבית בגרמים לאורך המרבי בסנטימטרים:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

סולם הצבעים מציג את מספר המינים, ולא את עוצמת המתאם. בדקו היכן התצפיות מתקבצות, ואז בדקו אם קשר לכאורה נשמר גם כשמשנים את בחירת המחלקות.

![תרשים דו-ממדי](../../../../../translated_images/he/2d-plot.c504786f439bd7eb.webp)

היסטוגרמות מתאימות היטב כברירת מחדל לנתונים מספריים. מה עושים אם רוצים לראות התפלגויות לפי נתוני טקסט? 

## בחינת התפלגויות של נתוני טקסט במערך הנתונים 

מערך הנתונים הזה כולל גם מידע טוב על קטגוריית הציפור ועל הסוג, המין והמשפחה שלה, וכן על מצב השימור שלה. בואו נעמיק במידע על מצב השימור. מהי התפלגות הציפורים לפי מצב השימור שלהן?

> ✅ במערך הנתונים נעשה שימוש בכמה ראשי תיבות לתיאור מצב השימור. ראשי התיבות האלה מגיעים מ [הקטגוריות של הרשימה האדומה של IUCN](https://www.iucnredlist.org/), ארגון המקטלג את מצבם של מינים.
> 
> - CR: בסכנת הכחדה חמורה
> - EN: בסכנת הכחדה
> - EX: נכחד
> - LC: ללא חשש
> - NT: קרוב לסיכון
> - VU: פגיע

קבצו את מוטות הכנפיים המזעריות לפי מצב שימור, תוך שימוש בקצוות משותפים למחלקות. היסטוגרמה מוערמת מוסיפה את הספירות זו על גבי זו; היסטוגרמת שכבות מציגה עמודות שקופות זו על גבי זו בלי להוסיף את הגבהים. השאירו את קודי מצב השימור המקוריים ומפו את התוויות לפי שם, ולא לפי הסדר המקרי שלהן.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![איגוד מוטת כנפיים ומצב שימור](../../../../../translated_images/he/wingspan-conservation-collation.4024e9aa6910866a.webp)

תת-הקבוצה הכוללת 193 מינים מכילה LC=179, NT=10, VU=3 ו-EN=1. הספירות הגולמיות משקפות בעיקר את קבוצת LC; הן אינן מוכיחות שמוטת כנפיים מנבאת את מצב השימור. התמונות ההיסטוריות מציגות גרסאות קודמות; השתמשו בתוויות ובסיכומים של המחלקות המשותפות בקוד הנוכחי.

## תרשימי צפיפות

אומדן **צפיפות גרעיני (KDE)** מציג אומדן חלק של התפלגות מספרית. הציר האנכי הוא צפיפות הסתברות, ולא ספירה: השטח שמתחת לעקומה מנורמלת הוא 1. אין לכך קשר לצפיפות אוכלוסיית ציפורים, שלצורך חישובה יש לספור ציפורים בודדות ליחידת שטח.

השתמשו ב `geom_density()` כדי לאמוד את ההתפלגות של מוטת הכנפיים המזערית:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![תרשים צפיפות](../../../../../translated_images/he/density-plot.675ccf865b76c690.webp)

העקומה מסכמת את אותן תצפיות של מוטת הכנפיים המזערית כמו ההיסטוגרמה, אך הגובה שלה אינו ניתן להשוואה ישירה לעמודת ספירה. החלקה עלולה להסתיר מבנה או לחרוג מגבולות המדידה התקפים. כעת אמדו את ההתפלגות של מסת הגוף המרבית על סמך התצפיות שלה:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![צפיפות מסת גוף](../../../../../translated_images/he/bodymass-smooth.d31ce526d82b0a1f.webp)

רוחב ה **פס** קובע את מידת ההחלקה. ערך קטן יותר של `adjust` חושף יותר שונות מקומית; ערך גדול יותר מחליק במידה רבה יותר. אף אחת מההגדרות אינה מדויקת יותר באופן אוטומטי:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![מסת גוף פחות מוחלקת](../../../../../translated_images/he/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ קראו על הפרמטרים הזמינים לסוג התרשים הזה והתנסו בהם!

השוו בין התפלגויות מסת הגוף לפי סדר טקסונומי. השטח שמתחת לעקומה של כל קבוצה הוא 1, לכן משווים בין הצורות ולא בין גדלי הקבוצות. הציגו לצד התרשים טבלת ספירות כדי להראות כמה נתונים תומכים בכל עקומה:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

עקומת צפיפות מוצגת רק לקבוצות שיש בהן לפחות חמש תצפיות משתנות. אמצעי הזהירות ההוראתי הזה מונע התאמת עקומה חלקה לתצפית יחידה; הוא אינו ערובה סטטיסטית. בדקו קבוצות קטנות באמצעות נקודות במקום זאת.
![מסת גוף לפי סדר טקסונומי](../../../../../translated_images/he/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 אתגר

מצאו דוגמאות לשימוש בהיסטוגרמות בתחום אחר. איזו מדידה מוצגת, מה נספר בכל מחלקה, וכיצד רוחב המחלקה משפיע על הסיפור? תרשים מורכב יותר אינו בהכרח שימושי יותר.

## [בוחן לאחר השיעור](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## חזרה ולימוד עצמי

השתמשתם ב `ggplot2` כדי להשוות בין התפלגויות מספריות. לתרגול נוסף, בדקו את `geom_density_2d()`, שמצייר קווי גובה של צפיפות משוערת עבור שני משתנים מספריים. קראו את [התיעוד](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) והשוו בין קווי הגובה לתרשים פיזור של אותן תצפיות.

## מטלה

[יישמו את המיומנויות שלכם](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->