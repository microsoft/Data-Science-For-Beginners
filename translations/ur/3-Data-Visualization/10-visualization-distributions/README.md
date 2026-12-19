# تقسیمات کو بصری شکل میں دکھانا

|![ خاکہ نوٹ از [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ur/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| تقسیمات کو بصری شکل میں دکھانا — _خاکہ نوٹ از [@nitya](https://twitter.com/nitya)_ |

پچھلے سبق میں، آپ نے پروں کے پھیلاؤ کی مشتبہ قدروں کا جائزہ لیا اور پرندوں کے زمروں کا لمبائی کے لحاظ سے موازنہ کیا۔ یہاں آپ درج کردہ انواع میں پیمائشوں کی تقسیم کا جائزہ لیں گے۔ کسی مشتبہ قدر کی چھان بین ضروری ہے؛ کوئی غیر معمولی قدر لازماً غلطی نہیں ہوتی۔

## [سبق سے پہلے کا کوئز](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## پرندوں کے ڈیٹاسیٹ کا جائزہ لیں

ڈیٹا کو سمجھنے کا ایک اور طریقہ یہ ہے کہ اس کی تقسیم دیکھی جائے، یعنی یہ کہ ڈیٹا کسی محور کے ساتھ کس طرح ترتیب دیا گیا ہے۔ مثال کے طور پر، شاید آپ اس ڈیٹاسیٹ میں مینیسوٹا کے پرندوں کے پروں کے زیادہ سے زیادہ پھیلاؤ یا جسم کے زیادہ سے زیادہ وزن کی عمومی تقسیم جاننا چاہیں۔ 

آئیے اس ڈیٹاسیٹ میں ڈیٹا کی تقسیم سے متعلق چند حقائق دریافت کریں۔ اس سبق کے فولڈر کی جڑ میں موجود _notebook.ipynb_ فائل میں، Pandas، Matplotlib اور اپنا ڈیٹا درآمد کریں:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | سیاہ پیٹ والی سیٹی بجانے والی بطخ | Dendrocygna autumnalis | بطخیں/ہنس/آبی پرندے | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | بھورے رنگ کی سیٹی بجانے والی بطخ       | Dendrocygna bicolor    | بطخیں/ہنس/آبی پرندے | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | برفانی ہنس                   | Anser caerulescens     | بطخیں/ہنس/آبی پرندے | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | راس کا ہنس                 | Anser rossii           | بطخیں/ہنس/آبی پرندے | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | بڑا سفید پیشانی والا ہنس  | Anser albifrons        | بطخیں/ہنس/آبی پرندے | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


عمومی طور پر، آپ ڈیٹا کی تقسیم کا انداز تیزی سے دیکھنے کے لیے نقطوں کا چارٹ استعمال کر سکتے ہیں، جیسا کہ ہم نے پچھلے سبق میں کیا تھا:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![ہر آرڈر کے لحاظ سے زیادہ سے زیادہ لمبائی](../../../../translated_images/ur/scatter-wb.9d98b0ed7f0388af.webp)

ہر نقطہ ایک نوع کی سینٹی میٹر میں زیادہ سے زیادہ لمبائی دکھاتا ہے، جسے حیاتیاتی آرڈر کے لحاظ سے گروپ کیا گیا ہے۔ یہ دیکھنے کے لیے کہ پیمائش کی ہر حد میں کتنی انواع آتی ہیں، ہسٹوگرام استعمال کریں۔

## ہسٹوگرام کے ساتھ کام کرنا

ایک **ہسٹوگرام** عددی قدروں کو وقفوں میں تقسیم کرتا ہے جنہیں **بِنز**, کہتے ہیں، پھر ہر وقفے میں مشاہدات گنتا ہے۔ ناموں والے زمروں کے بار چارٹ کے برعکس، اس کا افقی محور عددی پیمانے کے مطابق ہوتا ہے۔ یہاں، `kind='hist'` زیادہ سے زیادہ جسمانی وزن کا ہسٹوگرام بناتا ہے؛ ہر قطار میں ایک انفرادی پرندے کے بجائے ایک نوع شمار ہوتی ہے۔

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![پورے ڈیٹاسیٹ کی تقسیم](../../../../translated_images/ur/dist1-wb.0d0cac82e2974fbb.webp)

درج کردہ بیشتر انواع کا زیادہ سے زیادہ جسمانی وزن 2,000 گرام سے کم ہے۔ مزید باریک تفصیل دیکھنے کے لیے 10 کے بجائے 30 بِنز آزمائیں۔ بِنز کا انتخاب منظر کو بدلتا ہے، بنیادی مشاہدات کو نہیں:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![بڑے بِنز کے ساتھ پورے ڈیٹاسیٹ کی تقسیم](../../../../translated_images/ur/dist2-wb.2c0a7a3499b2fbf5.webp)

مکمل تقسیم **دائیں جانب جھکی ہوئی ہے**: زیادہ تر مشاہدات نچلی حد کے قریب ہیں، جبکہ بڑی کمیتوں کی طرف لمبی دُم ہے۔ چھوٹی انواع کا مطالعہ کرنے کے لیے ذیلی مجموعہ منتخب کریں—لیکن فلٹر کی وضاحت واضح طور پر کریں، کیونکہ نیا چارٹ اب تمام انواع کی نمائندگی نہیں کرتا۔

ایسی انواع منتخب کریں جن کا زیادہ سے زیادہ جسمانی وزن 1 گرام سے زیادہ اور 60 گرام سے کم ہو، اور 40 بِنز استعمال کریں:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![فلٹر شدہ ہسٹوگرام](../../../../translated_images/ur/dist3-wb.64b88db7f9780200.webp)

✅ مکمل تقسیم پر واپس جانے کے لیے، `birds['MaxBodyMass']` کے بجائے `filteredBirds['MaxBodyMass']`کو پلاٹ کریں۔ کالم منتخب کرنا اور قطاروں کو فلٹر کرنا دو الگ کارروائیاں ہیں۔

ہسٹوگرام میں رنگ اور لیبلنگ کی کچھ اچھی بہتریاں بھی آزما سکتے ہیں:

ایک **دو بُعدی ہسٹوگرام** دو عددی محوروں کو مستطیل بِنز میں تقسیم کرتا ہے۔ ہر مستطیل کا رنگ دکھاتا ہے کہ قدروں کی اس جوڑی والی حد میں کتنے مشاہدات ہیں۔ جسم کے زیادہ سے زیادہ وزن کا گرام میں، اور زیادہ سے زیادہ لمبائی کا سینٹی میٹر میں موازنہ کریں:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

رنگوں کی پٹی انواع کی تعداد بتاتی ہے، باہمی تعلق کی قوت نہیں۔ دیکھیں کہ مشاہدات کہاں جمع ہیں، پھر مختلف بِنز آزما کر جانچیں کہ آیا بظاہر نظر آنے والا تعلق برقرار رہتا ہے۔

![دو بُعدی پلاٹ](../../../../translated_images/ur/2D-wb.ae22fdd33936507a.webp)

عددی ڈیٹا کے لیے ہسٹوگرام عموماً پہلے سے اچھی طرح کام کرتے ہیں۔ اگر آپ متنی ڈیٹا کے مطابق تقسیمیں دیکھنا چاہیں تو کیا کریں؟ 

## متنی ڈیٹا کے ذریعے ڈیٹاسیٹ کی تقسیمات کا جائزہ لیں 

اس ڈیٹاسیٹ میں پرندوں کے زمرے، نسل، نوع اور خاندان کے ساتھ ساتھ ان کے تحفظ کی حیثیت کے بارے میں بھی مفید معلومات ہیں۔ آئیے تحفظ سے متعلق اس معلومات کا جائزہ لیتے ہیں۔ تحفظ کی حیثیت کے مطابق پرندوں کی تقسیم کیا ہے؟

> ✅ ڈیٹاسیٹ میں تحفظ کی حیثیت بیان کرنے کے لیے کئی مخففات استعمال کیے گئے ہیں۔ یہ مخففات [IUCN کی سرخ فہرست کے زمرے](https://www.iucnredlist.org/)سے لیے گئے ہیں، جو انواع کی حیثیت کا اندراج کرنے والی ایک تنظیم ہے۔
> 
> - CR: شدید خطرے سے دوچار
> - EN: خطرے سے دوچار
> - EX: معدوم
> - LC: کم تشویش
> - NT: قریب الخطر
> - VU: غیر محفوظ

تحفظ کی حیثیت کے لحاظ سے پروں کے پھیلاؤ کی عددی کم از کم قدروں کو گروپ کریں۔ ہر گروپ کے لیے ایک جیسے بِن کنارے استعمال کریں تاکہ تعداد کا موازنہ کیا جا سکے۔ یہاں ہم تعداد کو **ایک دوسرے کے اوپر رکھتے ہیں** : کل اونچائی اس بِن میں موجود تمام انواع کو شمار کرتی ہے۔ اس کے برعکس، **اوورلے**, شفاف بارز کو ایک دوسرے کے اوپر بناتا ہے، مگر ان کی اونچائیاں جمع نہیں کرتا۔ y محور تعداد دکھاتا ہے، پروں کا پھیلاؤ یا وزن نہیں۔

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

![پروں کے پھیلاؤ اور تحفظ کی حیثیت کا تقابل](../../../../translated_images/ur/histogram-conservation-wb.3c40450eb072c14d.webp)

فلٹر کیے گئے نمونے میں LC کی 179، NT کی 10، VU کی 3 اور EN کی 1 نوع ہے؛ EX اور CR میں کوئی مشاہدہ نہیں۔ اس لیے خام تعدادیں زیادہ تر LC گروپ کی عکاسی کرتی ہیں، اس بات کا ثبوت نہیں کہ پروں کا پھیلاؤ تحفظ کی حیثیت کی پیش گوئی کرتا ہے۔ کوئی دعویٰ کرنے سے پہلے تناسب یا دوسرے فلٹرز کا موازنہ کریں۔ اوپر دی گئی تاریخی مثال مشترکہ بِنز اور ایک دوسرے پر رکھے گئے بارز والے موجودہ ورژن سے پہلے کی ہے؛ آپ کے موجودہ چارٹ میں کوڈ میں بتائے گئے لیبل اور تعداد ہونی چاہیے۔

## کثافت کے پلاٹس

ایک **کرنل کثافت کا تخمینہ (KDE)** عددی تقسیم کا ہموار تخمینہ بناتا ہے۔ اس کا عمودی محور امکانی کثافت دکھاتا ہے، تعداد نہیں: معمول پر لائی گئی منحنی کے نیچے کا رقبہ 1 ہوتا ہے۔ اس کا پرندوں کی آبادی کی کثافت سے کوئی تعلق نہیں، جس کے لیے فی اکائی رقبہ انفرادی پرندوں کی تعداد درکار ہوگی۔

کثافت کے پلاٹس کے ساتھ کام کرنے کے لیے، ایک نئی پلاٹنگ لائبریری سے واقف ہوں، [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Seaborn لوڈ کرکے ایک بنیادی کثافت پلاٹ آزمائیں:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![کثافت کا پلاٹ](../../../../translated_images/ur/density1.8801043bd4af2567.webp)

یہ منحنی ہسٹوگرام والی پروں کے کم از کم پھیلاؤ کی انہی قدروں کا خلاصہ پیش کرتی ہے، لیکن اس کی بلندی کا براہِ راست تعداد والے بار سے موازنہ نہیں کیا جا سکتا۔ جیسا کہ [Seaborn کی دستاویزات](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) بتاتی ہیں، ہموار کرنے سے ساخت چھپ سکتی ہے یا منحنی درست حدود سے آگے بڑھ سکتی ہے۔ غیر معمولی مشاہدات ڈیٹا کی چھان بین کی وجہ ہیں، انہیں خودکار طور پر ہٹانے کی نہیں۔

اب جسم کے زیادہ سے زیادہ وزن کی تقسیم کا تخمینہ لگائیں۔ یہ اصل مشاہدات سے کثافت کا تخمینہ لگاتا ہے؛ موجودہ ہسٹوگرام کی بارز کی اونچائی کو ہموار نہیں کرتا:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![جسمانی وزن کی کم ہموار لکیر](../../../../translated_images/ur/density2.8e7647257060ff54.webp)

یہ **بینڈوِڈتھ** ہموار کرنے کی مقدار کو قابو کرتی ہے۔ چھوٹی `bw_adjust` سے مقامی تغیرات زیادہ ظاہر ہوتے ہیں؛ بڑی قدر زیادہ ہموار کرتی ہے۔ دونوں میں سے کوئی ترتیب خودبخود زیادہ درست نہیں ہوتی:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![جسمانی وزن کی کم ہموار لکیر](../../../../translated_images/ur/density3.84ae27da82f31e6b.webp)

✅ اس قسم کے پلاٹ کے دستیاب پیرامیٹرز کے بارے میں پڑھیں اور تجربہ کریں!

حیاتیاتی آرڈر کے لحاظ سے جسمانی وزن کی تقسیمات کا موازنہ کریں۔ `common_norm=False`کے ساتھ، ہر گروپ کے منحنی کے نیچے کا رقبہ 1 ہوتا ہے، اس لیے آپ گروپوں کے حجم کے بجائے ان کی شکلوں کا موازنہ کرتے ہیں۔ ہر منحنی کو سہارا دینے والے ڈیٹا کی مقدار دکھانے کے لیے پلاٹ کے ساتھ تعداد کی جدول بھی رکھیں:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![آرڈر کے لحاظ سے جسمانی وزن](../../../../translated_images/ur/density4.e9d6c033f15c500f.webp)

آپ دو متغیرات کا موازنہ بھی کر سکتے ہیں۔ کرنل کثافت کے تخمینے (KDE) کے لیے کافی تعداد میں مختلف مشاہدات درکار ہیں۔ تمام انواع کو نقطوں کی صورت میں رکھیں، مگر کثافت کا تخمینہ صرف ان گروپوں کے لیے لگائیں جن میں کم از کم پانچ مشاہدات اور غیر منفرد کوواریئنس ہو (دونوں سمتوں میں تغیر)یہ تدریسی شرط شماریاتی اعتبار کی ضمانت نہیں ہے۔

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

![ایک دوسرے پر دکھائی گئی متعدد کثافتیں](../../../../translated_images/ur/multi.56548caa9eae8d0f.webp)

غیر محفوظ کی تین اور خطرے سے دوچار کی ایک نوع ناقابلِ اعتماد کثافت کے خطوط کے بجائے نقطوں کی صورت میں نظر آتی رہتی ہیں۔ بظاہر نظر آنے والے گروہ بندی کے انداز کی تشریح سے پہلے تحقیق کریں کہ آیا بڑا نمونہ اس کی تائید کرے گا۔

## 🚀 چیلنج

کسی دوسرے شعبے میں استعمال ہونے والے ہسٹوگرام کی مثالیں تلاش کریں۔ کون سی پیمائش دکھائی گئی ہے، ہر بِن میں کیا شمار ہوتا ہے، اور بِن کی چوڑائی کہانی پر کیا اثر ڈالتی ہے؟ زیادہ پیچیدہ چارٹ خودبخود زیادہ مفید نہیں ہوتا۔

## [سبق کے بعد کا کوئز](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## جائزہ اور خود مطالعہ

اس سبق میں، آپ نے Matplotlib استعمال کیا اور زیادہ نفیس چارٹس دکھانے کے لیے Seaborn کے ساتھ کام شروع کیا۔ Seaborn میں `kdeplot` کی تحقیق کریں، جو ایک یا زیادہ ابعاد میں مسلسل امکانی کثافت کا منحنی ہے۔ [دستاویزات](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) کا مطالعہ کریں تاکہ سمجھ سکیں کہ یہ کیسے کام کرتا ہے۔

## اسائنمنٹ

[اپنی مہارتیں بروئے کار لائیں](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->