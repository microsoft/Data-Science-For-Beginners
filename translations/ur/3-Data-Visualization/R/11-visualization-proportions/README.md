# تناسب کو بصری شکل میں دکھانا

|![ اسکیچ نوٹ از [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ur/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|تناسب کو بصری شکل میں دکھانا - _اسکیچ نوٹ از [@nitya](https://twitter.com/nitya)_ |

اس سبق میں، آپ بصری طور پر دکھائیں گے **تناسب**: کل مشاہدات کی تعداد سے تقسیم کیے گئے زمرہ وار شمار۔ Agaricus/Lepiota مشروم کے ڈیٹاسیٹ میں 23 کالموں کے ساتھ 8,124 فرضی نمونے شامل ہیں۔ قطاروں کی تعداد منفرد انواع کی تعداد یا فطرت میں ان کی کثرت کا تخمینہ نہیں ہے۔

یہ نمونے ڈیٹا کے تجزیے کی تعلیم کے لیے ہیں، یہ فیصلہ کرنے کے لیے نہیں کہ کوئی حقیقی مشروم کھانے کے لیے محفوظ ہے یا نہیں۔ آپ کل کے حصوں کو دکھانے کے تین طریقوں کا موازنہ کریں گے:

- پائی چارٹس 🥧
- ڈونٹ چارٹس 🍩
- وافل چارٹس 🧇

> 💡 مشروم کے ڈیٹاسیٹ کو دریافت کرنے کے لیے اس سبق میں ggplot2 کی مثالیں استعمال کریں۔ Microsoft کا [Charticulator ریپوزٹری](https://github.com/microsoft/charticulator) محفوظ شدہ حالت میں ہے؛ اس کے تاریخی سبق سیکھنے کا لازمی یا برقرار رکھا جانے والا راستہ نہیں ہیں۔

## [سبق سے پہلے کا کوئز](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## اپنے مشرومز سے واقف ہوں 🍄

اس سبق کی ڈائریکٹری میں R شروع کریں، `ggplot2` اور `dplyr` پہلے سے انسٹال؛ ملاحظہ کریں [R کی ترتیب اور توثیق کی رہنما ہدایات](../README.md)۔ مشروم کے یہ فرضی نمونے تجزیہ سکھانے کے لیے ہیں، محفوظ شناخت یا خوردنی ہونے کا فیصلہ کرنے کے لیے نہیں۔ آئیے انہیں درآمد کریں:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

تجزیے کے لیے کچھ عمدہ ڈیٹا کے ساتھ ایک جدول پرنٹ ہوا ہے:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
کالموں میں زمروں کو متن کے ذریعے بیان کیا گیا ہے۔ تناسب کا گراف بنانے کے لیے ہر زمرے کی قطاریں شمار کریں؛ زمرے کے ناموں کو من مانے اعداد دینے کی ضرورت نہیں۔ `names()` کالم کے ناموں کی فہرست دیتا ہے، ان کے ڈیٹا کی اقسام کی نہیں۔ طے شدہ طور پر، `read.csv()` کالم کے ناموں میں موجود ہائفن کو نقطوں میں تبدیل کرتا ہے، اسی لیے کوڈ میں `cap.color` کے بجائے `cap-color`:

```r
names(mushrooms)
```

نتیجہ یہ ہے:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

قطاروں کو کالم کے مطابق گروپ کریں، `class` پھر استعمال کریں `n()` ہر گروپ کے نمونوں کو شمار کرنے کے لیے:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


نیا خلاصہ پرنٹ کریں `grouped`؛ اصل قطاریں `mushrooms` میں دستیاب رہتی ہیں:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



اگر آپ اپنے زمرہ جاتی لیبل بنانے کے لیے اس جدول میں دی گئی ترتیب اپناتے ہیں، تو آپ پائی چارٹ بنا سکتے ہیں۔ 

## پائی چارٹس!

ایک **پائی چارٹ** دائرے کو شمار کے تناسب سے ٹکڑوں میں تقسیم کرتا ہے۔ دونوں زمرے مل کر 8,124 نمونوں کا کل بناتے ہیں: 51.8% کھانے کے قابل اور 48.2% زہریلے۔ جدول کو چارٹ کے ساتھ رکھیں تاکہ قارئین کو ٹکڑوں کے زاویوں سے قدروں کا اندازہ نہ لگانا پڑے۔

```r
pie(grouped$count,grouped$class, main="Edible?")
```

لیجیے، مشروم کے ان دو زمروں کے مطابق ڈیٹا کے تناسب دکھانے والا پائی چارٹ تیار ہے۔ لیبلز کی ترتیب درست رکھنا خاص طور پر یہاں بہت اہم ہے، اس لیے لیبلز کی ارے کی ترتیب ضرور جانچیں۔!

![پائی چارٹ](../../../../../translated_images/ur/pie1-wb.685df063673751f4.webp)

## ڈونٹ چارٹس!

پائی چارٹ کی نسبت کچھ زیادہ دل چسپ بصری شکل ڈونٹ چارٹ ہے، جو درمیان میں سوراخ والا پائی چارٹ ہوتا ہے۔ آئیے اس طریقے سے اپنا ڈیٹا دیکھتے ہیں۔

مشروم کے اگنے کے مختلف مساکن پر نظر ڈالیں:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

نتیجہ یہ ہے:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


یہاں آپ اپنے ڈیٹا کو مسکن کے لحاظ سے گروپ کر رہے ہیں۔ فہرست میں 7 مساکن ہیں، اس لیے انہیں اپنے ڈونٹ چارٹ کے لیبلز کے طور پر استعمال کریں:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![ڈونٹ چارٹ](../../../../../translated_images/ur/donut-wb.34e6fb275da9d834.webp)

یہ کوڈ صرف ggplot2 استعمال کرتا ہے: قطبی محددات میں ایک اسٹیک شدہ کالم حلقہ بن جاتا ہے۔ لیبلز، شمار کے لیے استعمال ہونے والے اسی habitat کالم سے حاصل ہوتے ہیں۔

سات زمروں کے لیے، لیبلز والا افقی بار چارٹ اکثر ٹکڑوں کے مقابلے میں موازنہ کرنا آسان بناتا ہے۔ کسی بھی چارٹ کے ساتھ مسکن کے شمار کا جدول رکھیں تاکہ رنگوں پر انحصار کیے بغیر قدریں دستیاب رہیں۔

اب جب آپ جانتے ہیں کہ ڈیٹا کو کیسے گروپ کرنا ہے اور پھر اسے پائی یا ڈونٹ چارٹ کے طور پر دکھانا ہے، تو آپ دوسری قسم کے چارٹس بھی آزما سکتے ہیں۔ وافل چارٹ آزمائیں، جو مقدار کو دریافت کرنے کا ایک مختلف طریقہ ہے۔

## وافل چارٹس!

وافل چارٹ تناسب کو مربعوں کے ایک جال کی صورت میں دکھاتا ہے۔ ہم اسے پہلے سے لوڈ شدہ ggplot2 کے ساتھ بنا سکتے ہیں، تجزیے کے دوران کوئی اور پیکیج انسٹال کیے بغیر۔

گروپ بنانے کے لیے اپنے ڈیٹا کا ایک حصہ منتخب کریں:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

لیبلز بنا کر اور پھر اپنے ڈیٹا کو گروپ کر کے وافل چارٹ بنائیں:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

سب سے بڑے باقی ماندہ حصے کا طریقہ پہلے پورے ٹائلز مختص کرتا ہے، پھر بچے ہوئے ٹائلز سب سے بڑے اعشاری حصوں کو دیتا ہے۔ 1,000 ٹائلز کا مجموعہ 100% ہے؛ ہر زمرے کی قدر اپنے بالکل درست حصے سے ایک ٹائل سے بھی کم مختلف ہوتی ہے۔ رنگوں کے نام زمروں سے منسلک ہوتے ہیں، کسی فرضی ترتیب سے نہیں۔

![وافل چارٹ](../../../../../translated_images/ur/waffle.aaa75c5337735a6e.webp)

آپ کل کے حصے دکھانے کے تین طریقوں کی مشق کر چکے ہیں۔ کسی ایک کو منتخب کرنے سے پہلے، تصدیق کریں کہ زمرے ایک دوسرے سے متداخل نہیں ہوتے اور ان کے شمار کا مجموعہ بتائی گئی کل تعداد کے برابر ہے۔ درست شمار دستیاب رکھیں، اور جب مکمل حصوں کے منظر سے زیادہ درست موازنہ اہم ہو تو بار چارٹ استعمال کریں۔

## 🚀 چیلنج

ggplot2 استعمال کرتے ہوئے انہی زمروں کے شمار کا پائی چارٹ اور بار چارٹ میں موازنہ کریں۔ زمرہ جاتی لیبلز اور رنگ یکساں رکھیں، اور وضاحت کریں کہ چھوٹے فرقوں کا موازنہ کون سا چارٹ زیادہ آسان بناتا ہے۔

## [سبق کے بعد کا کوئز](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## جائزہ اور خود مطالعہ

کبھی کبھی یہ واضح نہیں ہوتا کہ پائی، ڈونٹ یا وافل چارٹ کب استعمال کرنا چاہیے۔ اس موضوع پر پڑھنے کے لیے یہاں کچھ مضامین ہیں:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

اس مشکل فیصلے کے بارے میں مزید معلومات حاصل کرنے کے لیے تحقیق کریں۔

## اسائنمنٹ

[اسے Excel میں آزمائیں](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->