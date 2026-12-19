# تناسب کو بصری شکل میں دکھانا

|![ اسکیچ نوٹ از [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ur/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|تناسب کو بصری شکل میں دکھانا - _اسکیچ نوٹ از [@nitya](https://twitter.com/nitya)_ |

اس سبق میں آپ بصری شکل میں دکھائیں گے **تناسب**: زمرہ وار تعداد کو مشاہدات کی کل تعداد سے تقسیم کرنے پر حاصل ہونے والے نتائج۔ Agaricus/Lepiota مشروم کے ڈیٹاسیٹ میں 23 کالموں کے ساتھ 8,124 فرضی نمونے ہیں۔ قطاروں کی تعداد سے مراد منفرد انواع کی تعداد یا فطرت میں ان کی کثرت کا تخمینہ نہیں ہے۔

یہ نمونے ڈیٹا کے تجزیے کی مشق کے لیے ہیں، نہ کہ یہ فیصلہ کرنے کے لیے کہ کوئی حقیقی مشروم کھانے کے لیے محفوظ ہے یا نہیں۔ آپ پورے کے حصوں کو دکھانے کے تین طریقوں کا موازنہ کریں گے:

- پائی چارٹس 🥧
- ڈونٹ چارٹس 🍩
- وافل چارٹس 🧇

> 💡 مشروم کے ڈیٹاسیٹ کو دریافت کرنے کے لیے اس سبق میں Matplotlib اور PyWaffle کی مثالیں استعمال کریں۔ Microsoft کا [Charticulator ذخیرہ](https://github.com/microsoft/charticulator) محفوظ شدہ حالت میں ہے؛ اس کے تاریخی ٹیوٹوریلز سیکھنے کا لازمی یا برقرار رکھا جانے والا راستہ نہیں ہیں۔

## [لیکچر سے پہلے کا کوئز](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## اپنے مشرومز سے واقف ہوں 🍄

مشروم بہت دلچسپ ہوتے ہیں۔ آئیے ان کا مطالعہ کرنے کے لیے ایک ڈیٹاسیٹ درآمد کریں:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

تجزیے کے لیے عمدہ ڈیٹا کے ساتھ ایک جدول پرنٹ کیا گیا ہے:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

کالم متنی الفاظ کے ذریعے زمروں کی وضاحت کرتے ہیں۔ تناسب کا چارٹ بنانے کے لیے ہر زمرے کی قطاریں گنیں؛ زمرے کے ناموں کو من مانے اعداد دینے کی ضرورت نہیں۔ کورس کے pandas 2.3 تدریسی پروفائل میں یہ متنی کالم یہ استعمال کرتے ہیں `object` dtype (ڈیٹا ٹائپ):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

نتیجہ یہ ہے:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

pandas کے نئے ورژنز اس کے بجائے مخصوص string dtype اخذ کر سکتے ہیں، اس لیے اوپر دی گئی فہرست مختلف ہو سکتی ہے۔ درج ذیل اختیاری تبدیلی سے شناخت شدہ متنی کالم pandas کے `category` dtype میں بدل جاتے ہیں؛ گنتی کے مراحل متنی یا زمرہ جاتی، دونوں طرح کے کالموں کے ساتھ کام کرتے ہیں۔

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ایک نیا خلاصہ ہے، جسے خوردنی/اور زہریلے زمرے کے لحاظ سے گروپ کیا گیا ہے؛ اصل قطاریں `mushrooms` میں دستیاب رہتی ہیں۔ `count()` ہر کالم میں غیر مفقود اندراجات گنتا ہے۔ یہاں یہ تعدادیں برابر ہیں، کیونکہ ان چارٹس کے لیے استعمال ہونے والے کالموں میں کوئی اندراج مفقود نہیں۔


| زمرہ | نمونوں کی تعداد | 8,124 نمونوں کا تناسب |
| --- | ---: | ---: |
| Edible | 4,208 | 51.8% |
| Poisonous | 3,916 | 48.2% |

یہ مختصر جدول ذیل میں استعمال ہونے والی تعدادوں کا خلاصہ پیش کرتا ہے۔ ماخذ کا `population` کالم زمرے کے لیبل رکھتا ہے، جیسے “Scattered”؛ `edibleclass['population']` میں شامل ہے **غیر مفقود اندراجات کی تعداد**, مشرومز کی پیمائش شدہ آبادی نہیں۔

اگر آپ اس جدول میں دی گئی ترتیب کے مطابق اپنے زمرہ جاتی لیبل بنائیں، تو آپ پائی چارٹ بنا سکتے ہیں:

## پائی چارٹس!

ایک **پائی چارٹ** دائرے کو تعداد کے تناسب سے حصوں میں تقسیم کرتا ہے۔ ایسے زمروں کا استعمال کریں جو ایک دوسرے سے الگ ہوں اور مل کر بیان کردہ کل بناتے ہوں۔ چارٹ کے ساتھ تعدادوں کی ایک جدول بھی رکھیں تاکہ قارئین کو حصوں کے زاویوں سے قدروں کا اندازہ نہ لگانا پڑے۔

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

دیکھیں، یہ پائی چارٹ مشرومز کے ان دو زمروں کے مطابق اس ڈیٹا کے تناسب دکھاتا ہے۔ لیبلز کی ترتیب درست رکھنا خاص طور پر یہاں بہت اہم ہے، اس لیے لیبلز کی صف تیار کرنے کی ترتیب کی تصدیق ضرور کریں!

![پائی چارٹ](../../../../translated_images/ur/pie1-wb.e201f2fcc3354131.webp)

## ڈونٹ چارٹس!

پائی چارٹ کی ایک قدرے زیادہ دل چسپ شکل ڈونٹ چارٹ ہے، جو درمیان میں سوراخ والا پائی چارٹ ہوتا ہے۔ آئیے اس طریقے سے اپنا ڈیٹا دیکھتے ہیں۔

مشرومز کے اگنے کے مختلف مساکن پر ایک نظر ڈالیں:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

یہاں آپ اپنے ڈیٹا کو مسکن کے لحاظ سے گروپ کر رہے ہیں۔ فہرست میں 7 مساکن ہیں، اس لیے انہیں اپنے ڈونٹ چارٹ کے لیبلز کے طور پر استعمال کریں:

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

![ڈونٹ چارٹ](../../../../translated_images/ur/donut-wb.be3c12a22712302b.webp)

یہ کوڈ پائی کے مرکز پر ایک سفید دائرہ بناتا ہے۔ تبدیل کریں `0.40` تاکہ سوراخ کا رداس بدلے، نہ کہ بنیادی تناسب۔ سات زمروں کے لیے، لیبلز والا افقی بار چارٹ اکثر حصوں کے مقابلے میں آسانی سے موازنہ کرنے دیتا ہے۔

لیبلز بدلنے کے لیے ڈونٹ چارٹس کو کئی طریقوں سے حسبِ ضرورت بنایا جا سکتا ہے۔ خاص طور پر لیبلز کو نمایاں کیا جا سکتا ہے تاکہ انہیں پڑھنا آسان ہو۔ مزید جاننے کے لیے دیکھیں [دستاویزات](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

اب جب آپ جانتے ہیں کہ اپنے ڈیٹا کو گروپ کرکے پائی یا ڈونٹ چارٹ کی صورت میں کیسے دکھانا ہے، تو آپ چارٹس کی دوسری اقسام بھی دریافت کر سکتے ہیں۔ وافل چارٹ آزمائیں، جو مقدار کو دریافت کرنے کا ایک مختلف طریقہ ہے۔

## وافل چارٹس!

’وافل‘ چارٹ تناسب کو مربعوں کے جال کی صورت میں دکھاتا ہے۔ استعمال کریں [PyWaffle](https://pywaffle.readthedocs.io/) اسے حاصل کرنے کے لیے [کورس کے مشترکہ ماحول](../../INSTALLATION.md)میں موجود ہے؛ نوٹ بک کھولنے سے پہلے اسے تیار کریں، تجزیے کے سیلز کے اندر پیکیجز انسٹال نہ کریں۔

گروپ بنانے کے لیے اپنے ڈیٹا کا ایک حصہ منتخب کریں:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

لیبلز بنا کر اور پھر اپنے ڈیٹا کو گروپ کرکے وافل چارٹ بنائیں:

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

1,000 ٹائلوں میں سے ہر ایک تقریباً 0.1% مشاہدات کی نمائندگی کرتی ہے۔ عین تناسب کو نیچے کی طرف گول کرنے اور باقی ٹائلیں سب سے بڑے اعشاری باقیات کے مطابق دینے سے کل تعداد ٹھیک 1,000 رہتی ہے؛ ہر زمرے میں عین تناسب سے فرق ایک ٹائل سے کم ہوتا ہے۔ لیبلز اور رنگ ایک ہی زمرہ جاتی اشاریے کی پیروی کرتے ہیں، اس لیے ان کی مطابقت خاموشی سے بگڑ نہیں سکتی۔ یہ فرضی نمونے تجزیے کے لیے ہیں، مشروم کے خوردنی ہونے سے متعلق رہنمائی کے لیے ہرگز نہیں۔

![وافل چارٹ](../../../../translated_images/ur/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle اپنے ساتھ شامل Font Awesome وسائل کے آئیکنز کو بھی سپورٹ کرتا ہے؛ دستیاب آئیکنز انسٹال شدہ ورژن پر منحصر ہیں۔ اگر آپ آئیکنز آزمائیں تو ان کا سائز یکساں رکھیں اور صرف رنگ پر انحصار کرنے کے بجائے تعدادیں یا فی صد متن میں بھی دیں۔

آپ نے پورے کے حصوں کو دکھانے کے تین طریقوں کی مشق کی ہے۔ کسی ایک کا انتخاب کرنے سے پہلے دیکھیں کہ زمرے ایک دوسرے سے متداخل نہیں ہوتے اور ان کی تعدادیں بیان کردہ کل کے برابر ہیں۔ عین تعدادیں دستیاب رکھیں اور جب حصوں کے تناسب کے منظر سے زیادہ درست موازنہ اہم ہو تو بار چارٹ استعمال کریں۔

## 🚀 چیلنج

Matplotlib استعمال کرکے ایک ہی زمرہ جاتی تعدادوں کا پائی چارٹ اور بار چارٹ میں موازنہ کریں۔ زمرہ جاتی لیبلز اور رنگوں کو یکساں رکھیں، اور وضاحت کریں کہ چھوٹے فرقوں کا موازنہ کس چارٹ میں زیادہ آسان ہے۔

## [لیکچر کے بعد کا کوئز](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## دہرائی اور خود مطالعہ

کبھی کبھی یہ واضح نہیں ہوتا کہ پائی، ڈونٹ یا وافل چارٹ کب استعمال کرنا چاہیے۔ اس موضوع پر پڑھنے کے لیے یہاں کچھ مضامین ہیں:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

اس مشکل فیصلے کے بارے میں مزید معلومات تلاش کرنے کے لیے کچھ تحقیق کریں۔

## اسائنمنٹ

[اسے Excel میں آزمائیں](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->