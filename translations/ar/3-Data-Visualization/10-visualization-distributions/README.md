# تصوير التوزيعات بصريًا

|![ رسم توضيحي من [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ar/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| تصوير التوزيعات بصريًا - _رسم توضيحي من [@nitya](https://twitter.com/nitya)_ |

في الدرس السابق، تحققت من قيم مشبوهة لامتداد الأجنحة وقارنت فئات الطيور بحسب الطول. ستستكشف هنا كيفية توزيع القياسات ضمن الأنواع المدرجة. تستحق القيمة المشبوهة التحقق منها؛ فالقيمة المتطرفة ليست خطأً بالضرورة.

## [اختبار ما قبل المحاضرة](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## استكشف مجموعة بيانات الطيور

من الطرق الأخرى للتعمق في البيانات النظر إلى توزيعها، أي كيفية تنظيم البيانات على محور. فربما ترغب، على سبيل المثال، في معرفة التوزيع العام لأقصى امتداد للأجنحة أو أقصى كتلة جسم لطيور مينيسوتا في مجموعة البيانات هذه. 

لنتعرف إلى بعض الحقائق عن توزيعات البيانات في مجموعة البيانات هذه. في الملف _notebook.ipynb_ الموجود في جذر مجلد هذا الدرس، استورد Pandas وMatplotlib وبياناتك:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | الاسم                         | الاسم العلمي         | الفئة              | الرتبة        | الفصيلة   | الجنس       | حالة الحفظ | أدنى طول | أقصى طول | أدنى كتلة جسم | أقصى كتلة جسم | أدنى امتداد للأجنحة | أقصى امتداد للأجنحة |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | بط صفّار أسود البطن | Dendrocygna autumnalis | البط/الإوز/الطيور المائية | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | بط صفّار أسمر       | Dendrocygna bicolor    | البط/الإوز/الطيور المائية | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | إوز الثلج                   | Anser caerulescens     | البط/الإوز/الطيور المائية | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | إوز روس                 | Anser rossii           | البط/الإوز/الطيور المائية | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | الإوزة كبيرة الجبهة البيضاء  | Anser albifrons        | البط/الإوز/الطيور المائية | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


عمومًا، يمكنك إلقاء نظرة سريعة على كيفية توزيع البيانات باستخدام مخطط مبعثر، كما فعلنا في الدرس السابق:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![أقصى طول بحسب الرتبة](../../../../translated_images/ar/scatter-wb.9d98b0ed7f0388af.webp)

تمثل كل نقطة أقصى طول لنوع واحد بالسنتيمتر، مع تجميع الأنواع بحسب رتبتها البيولوجية. لمعرفة عدد الأنواع التي تقع ضمن كل نطاق من القياس، استخدم مدرجًا تكراريًا.

## العمل باستخدام المدرجات التكرارية

يقسم **المدرج التكراري** القيم العددية إلى فترات تُسمى **فئات**, ثم يحصي المشاهدات في كل فترة. وعلى عكس المخطط الشريطي للفئات المسماة، يتبع محوره الأفقي مقياسًا عدديًا. هنا، `kind='hist'` يرسم مدرجًا تكراريًا لأقصى كتلة جسم؛ إذ يمثل كل صف نوعًا واحدًا، لا طائرًا واحدًا.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![التوزيع على مجموعة البيانات بأكملها](../../../../translated_images/ar/dist1-wb.0d0cac82e2974fbb.webp)

أقصى كتلة جسم لدى معظم الأنواع المدرجة أقل من 2,000 غرام. جرّب استخدام 30 فئة بدلًا من 10 لرؤية تفاصيل أدق. يغيّر اختيار الفئات طريقة العرض، لا المشاهدات الأساسية:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![التوزيع على مجموعة البيانات بأكملها باستخدام معلمة فئات أكبر](../../../../translated_images/ar/dist2-wb.2c0a7a3499b2fbf5.webp)

التوزيع الكامل **منحرف إلى اليمين**: تقع معظم المشاهدات عند الطرف المنخفض، مع ذيل طويل باتجاه الكتل الأكبر. لدراسة الأنواع الأصغر، حدّد مجموعة فرعية، لكن وضّح عامل التصفية بجلاء، لأن المخطط الجديد لم يعد يمثل جميع الأنواع.

حدّد الأنواع التي تزيد أقصى كتلة جسم لديها على 1 غرام وتقل عن 60 غرامًا، واستخدم 40 فئة:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![مدرج تكراري بعد التصفية](../../../../translated_images/ar/dist3-wb.64b88db7f9780200.webp)

✅ للعودة إلى التوزيع الكامل، ارسم `birds['MaxBodyMass']` بدلًا من `filteredBirds['MaxBodyMass']`. يختلف تحديد عمود عن تصفية الصفوف.

يتيح المدرج التكراري أيضًا تجربة تحسينات جميلة على الألوان والتسميات:

يقسم **المدرج التكراري ثنائي الأبعاد** محورين عدديين إلى فئات مستطيلة. يوضح لون كل مستطيل عدد المشاهدات الواقعة ضمن ذلك الزوج من النطاقات. قارن أقصى كتلة جسم بالغرام مع أقصى طول بالسنتيمتر:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

يعرض شريط الألوان أعداد الأنواع، لا قوة الارتباط. تفحّص مواضع تكتل المشاهدات، ثم تحقق مما إذا كانت العلاقة الظاهرة تستمر عند تغيير خيارات الفئات.

![مخطط ثنائي الأبعاد](../../../../translated_images/ar/2D-wb.ae22fdd33936507a.webp)

تعمل المدرجات التكرارية جيدًا افتراضيًا مع البيانات العددية. ماذا لو احتجت إلى رؤية التوزيعات بحسب البيانات النصية؟ 

## استكشف توزيعات مجموعة البيانات باستخدام البيانات النصية 

تتضمن مجموعة البيانات هذه أيضًا معلومات جيدة عن فئة الطائر وجنسه ونوعه وفصيلته، بالإضافة إلى حالة حفظه. لنتعمق في معلومات الحفظ هذه. كيف تتوزع الطيور بحسب حالة حفظها؟

> ✅ تُستخدم في مجموعة البيانات عدة اختصارات لوصف حالة الحفظ. وهذه الاختصارات مأخوذة من [فئات القائمة الحمراء للاتحاد الدولي لحفظ الطبيعة](https://www.iucnredlist.org/)، وهي منظمة تصنف حالة الأنواع.
> 
> - CR: مهدد بالانقراض بدرجة حرجة
> - EN: مهدد بالانقراض
> - EX: منقرض
> - LC: غير مهدد
> - NT: قريب من التهديد
> - VU: معرض للخطر

جمّع الحد الأدنى لامتداد الأجنحة العددي بحسب حالة الحفظ. استخدم حدود الفئات نفسها لكل مجموعة لتكون الأعداد قابلة للمقارنة. هنا، **نكدّس** الأعداد؛ إذ يمثل الارتفاع الإجمالي عدد الأنواع في تلك الفئة. أما **التراكب**, في المقابل، فيرسم أشرطة شفافة فوق بعضها من دون جمع ارتفاعاتها. المحور ص يمثل عددًا، لا امتداد الأجنحة ولا الكتلة.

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

![تجميع امتداد الأجنحة وحالة الحفظ](../../../../translated_images/ar/histogram-conservation-wb.3c40450eb072c14d.webp)

تضم العينة المصفاة 179 نوعًا من فئة LC، و10 من NT، و3 من VU، ونوعًا واحدًا من EN؛ أما فئتا EX وCR فلا تتضمنان أي مشاهدات. لذا تعكس الأعداد الخام في الغالب مجموعة LC، ولا تدل على أن امتداد الأجنحة يتنبأ بحالة الحفظ. قارن النسب أو جرّب عوامل تصفية أخرى قبل استخلاص نتيجة. يسبق الرسم التوضيحي التاريخي أعلاه النسخة المكدسة ذات الفئات المشتركة؛ وينبغي أن يتضمن مخططك الحالي التسميات والأعداد المحددة في الشيفرة.

## مخططات الكثافة

يرسم **تقدير كثافة النواة ((KDE))** تقديرًا سلسًا لتوزيع عددي. محوره الرأسي هو كثافة الاحتمال، لا العدد؛ فالمساحة تحت المنحنى المُطبّع تساوي 1. وهذا لا علاقة له بالكثافة السكانية للطيور، التي تتطلب حساب أعداد الطيور الفردية لكل وحدة مساحة.

للعمل بمخططات الكثافة، تعرّف إلى مكتبة جديدة للرسم البياني، وهي [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

حمّل Seaborn وجرّب مخطط كثافة أساسيًا:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![مخطط كثافة](../../../../translated_images/ar/density1.8801043bd4af2567.webp)

يلخص المنحنى قيم الحد الأدنى لامتداد الأجنحة نفسها التي يعرضها المدرج التكراري، لكن ارتفاعه لا يقارن مباشرة بعمود العدد. وكما [توضح وثائق Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) قد يخفي التنعيم البنية أو يمتد إلى ما وراء الحدود الصالحة. تستدعي المشاهدات غير المعتادة التحقق من البيانات، لا حذفها تلقائيًا.

قدّر الآن توزيع أقصى كتلة الجسم. يقدّر هذا كثافة المشاهدات الأصلية؛ ولا ينعّم ارتفاعات مدرج تكراري موجود:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![منحنى كتلة الجسم الأكثر سلاسة](../../../../translated_images/ar/density2.8e7647257060ff54.webp)

يتحكم **عرض النطاق** في التنعيم. وتكشف قيمة أصغر `bw_adjust` مزيدًا من التباين المحلي؛ أما القيمة الأكبر فتزيد التنعيم. ولا يكون أي من الخيارين أدق تلقائيًا:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![منحنى كتلة الجسم الأقل سلاسة](../../../../translated_images/ar/density3.84ae27da82f31e6b.webp)

✅ اقرأ عن المعلمات المتاحة لهذا النوع من المخططات وجرّبها!

قارن توزيعات كتلة الجسم بحسب الرتبة البيولوجية. عند استخدام `common_norm=False`، تكون مساحة منحنى كل مجموعة 1، لذا تقارن الأشكال بدلًا من أحجام المجموعات. احتفظ بجدول للأعداد بجانب المخطط ليوضح مقدار البيانات التي يستند إليها كل منحنى:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![كتلة الجسم بحسب الرتبة](../../../../translated_images/ar/density4.e9d6c033f15c500f.webp)

يمكنك أيضًا مقارنة متغيرين. يتطلب تقدير كثافة النواة ((KDE)) عددًا كافيًا من المشاهدات المتنوعة. احتفظ بجميع الأنواع كنقاط، لكن قدّر الكثافة للمجموعات التي تضم خمس مشاهدات على الأقل ولها مصفوفة تغاير غير مفردة (وتباين في كلا الاتجاهين). هذا الشرط التعليمي لا يضمن موثوقية إحصائية.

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

![كثافات متعددة متراكبة](../../../../translated_images/ar/multi.56548caa9eae8d0f.webp)

تظل المشاهدات الثلاث لفئة «معرض للخطر» والمشاهدة الوحيدة لفئة «مهدد بالانقراض» ظاهرة كنقاط، لا كخطوط كنتور للكثافة غير الموثوقة. ابحث فيما إذا كانت عينة أكبر ستدعم التجمع الظاهر قبل تفسيره.

## 🚀 تحدٍ

اعثر على أمثلة لمدرجات تكرارية مستخدمة في مجال آخر. ما القياس المرسوم؟ وما الذي تحصيه كل فئة؟ وكيف يؤثر عرض الفئة في الانطباع؟ المخطط الأكثر تعقيدًا ليس بالضرورة أكثر فائدة.

## [اختبار ما بعد المحاضرة](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## مراجعة ودراسة ذاتية

استخدمت في هذا الدرس Matplotlib وبدأت العمل باستخدام Seaborn لإنشاء مخططات أكثر تطورًا. ابحث عن `kdeplot` في Seaborn، وهو «منحنى كثافة احتمالية مستمرة في بُعد واحد أو أكثر». اطّلع على [الوثائق](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) لفهم طريقة عمله.

## الواجب

[طبّق مهاراتك](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->