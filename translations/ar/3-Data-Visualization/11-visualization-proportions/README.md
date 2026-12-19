# تصوّر النِّسب

|![ رسم توضيحي من إعداد [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ar/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|تصوّر النِّسب - _رسم توضيحي من إعداد [@nitya](https://twitter.com/nitya)_ |

في هذا الدرس، ستتصوّر **النِّسب**: وهي أعداد الفئات مقسومة على إجمالي عدد الملاحظات. تحتوي مجموعة بيانات فطري Agaricus/Lepiota على 8,124 عينة افتراضية تتضمن 23 عمودًا. عدد الصفوف لا يمثّل عدد الأنواع المميزة ولا تقديرًا لوفرتها في الطبيعة.

هذه العينات مخصصة لتعلّم تحليل البيانات، وليس لاتخاذ قرار بشأن سلامة فطر حقيقي للأكل. ستقارن ثلاث طرق لعرض أجزاء من الكل:

- المخططات الدائرية 🥧
- المخططات الحلقية 🍩
- مخططات الوافل 🧇

> 💡 استخدم أمثلة Matplotlib وPyWaffle في هذا الدرس لاستكشاف مجموعة بيانات الفطر. مستودع [Charticulator](https://github.com/microsoft/charticulator) مؤرشف؛ دروسه القديمة ليست مسارًا تعليميًا مطلوبًا أو تتم صيانته.

## [اختبار ما قبل المحاضرة](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## تعرّف على فطرك 🍄

الفطر مثير للاهتمام للغاية. لنستورد مجموعة بيانات لدراستها:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

سيُطبع جدول يتضمن بيانات رائعة للتحليل:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| سامّ | محدّب    | ناعم      | بني     | به كدمات | لاذع | حرّ            | متقارب        | ضيّق    | أسود      | متّسع   | متساوٍ      | ناعم                   | ناعم                   | أبيض                  | أبيض                  | جزئي   | أبيض      | واحد         | متدلٍّ   | أسود             | متناثر  | حضري   |
| صالح للأكل    | محدّب    | ناعم      | أصفر    | به كدمات | لوزي  | حرّ            | متقارب        | عريض     | أسود      | متّسع   | هراوي       | ناعم                   | ناعم                   | أبيض                  | أبيض                  | جزئي   | أبيض      | واحد         | متدلٍّ   | بني             | كثير   | أعشاب |
| صالح للأكل    | جرسي      | ناعم      | أبيض     | به كدمات | يانسون   | حرّ            | متقارب        | عريض     | بني      | متّسع   | هراوي       | ناعم                   | ناعم                   | أبيض                  | أبيض                  | جزئي   | أبيض      | واحد         | متدلٍّ   | بني             | كثير   | مروج |
| سامّ | محدّب    | حرشفي       | أبيض     | به كدمات | لاذع | حرّ            | متقارب        | ضيّق    | بني      | متّسع   | متساوٍ      | ناعم                   | ناعم                   | أبيض                  | أبيض                  | جزئي   | أبيض      | واحد         | متدلٍّ   | أسود             | متناثر  | حضري   |

تصف الأعمدة الفئات باستخدام نصوص. لرسم النِّسب، احسب عدد الصفوف في كل فئة؛ لا حاجة إلى إسناد أرقام اعتباطية إلى أسماء الفئات. في ملف pandas 2.3 التعليمي للدورة، تستخدم هذه الأعمدة النصية نوع البيانات `object` dtype (نوع البيانات):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

الناتج هو:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

قد تستنتج إصدارات pandas الأحدث نوع string مخصصًا بدلًا من ذلك، لذا قد تختلف القائمة أعلاه. يحوّل التحويل الاختياري التالي أعمدة النص المكتشفة إلى نوع pandas `category` dtype؛ وتعمل خطوات العد مع الأعمدة النصية أو الفئوية على حد سواء.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` هو ملخص جديد مجمّع بحسب فئة الصالح للأكل/والسام؛ وتظل الصفوف الأصلية في `mushrooms` متاحة. `count()` يحصي الإدخالات غير المفقودة في كل عمود. تتطابق هذه الأعداد هنا لأن الأعمدة المستخدمة في هذه المخططات لا تحتوي على إدخالات مفقودة.


| الفئة | عدد العينات | النسبة من 8,124 عينة |
| --- | ---: | ---: |
| صالح للأكل | 4,208 | 51.8% |
| سامّ | 3,916 | 48.2% |

يلخص هذا الجدول الموجز الأعداد المستخدمة أدناه. يحتوي العمود المصدر `population` على تسميات الفئات مثل «متناثر»؛ أما `edibleclass['population']` فيحتوي على **عدد الإدخالات غير المفقودة،**, وليس تعدادًا مقاسًا للفطر.

إذا اتبعت الترتيب الوارد في هذا الجدول لإنشاء تسميات فئات الفطر، يمكنك إنشاء مخطط دائري:

## المخططات الدائرية!

يقسم **المخطط الدائري** الدائرة إلى شرائح تتناسب مع الأعداد. استخدم فئات لا تتداخل معًا وتشكل مجتمعةً الكل المذكور. أرفق جدولًا للأعداد بالمخطط حتى لا يضطر القراء إلى تقدير القيم من زوايا الشرائح.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

ها هو المخطط الدائري الذي يعرض نسب هذه البيانات بحسب هاتين الفئتين من الفطر. من المهم جدًا ترتيب التسميات ترتيبًا صحيحًا، ولا سيما هنا، لذا احرص على التحقق من الترتيب الذي أُنشئت به مصفوفة التسميات!

![مخطط دائري](../../../../translated_images/ar/pie1-wb.e201f2fcc3354131.webp)

## المخططات الحلقية!

المخطط الحلقي أكثر جاذبية بصريًا قليلًا من المخطط الدائري، وهو مخطط دائري به ثقب في الوسط. لنلقِ نظرة على بياناتنا بهذه الطريقة.

ألقِ نظرة على الموائل المختلفة التي ينمو فيها الفطر:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

هنا، تُجمّع بياناتك حسب الموئل. هناك 7 موائل مدرجة، لذا استخدمها تسمياتٍ لمخططك الحلقي:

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

![مخطط حلقي](../../../../translated_images/ar/donut-wb.be3c12a22712302b.webp)

يضيف هذا الرمز دائرة بيضاء فوق مركز المخطط الدائري. غيّر `0.40` لضبط نصف قطر الثقب، لا النسب الأساسية. عند وجود سبع فئات، غالبًا ما يكون مخطط الأعمدة الأفقي ذو التسميات أسهل للمقارنة من الشرائح.

يمكن تعديل المخططات الحلقية بطرق متعددة لتغيير التسميات. ويمكن إبراز التسميات تحديدًا لتحسين سهولة قراءتها. تعرّف على المزيد في [الوثائق](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

بعد أن تعلّمت كيفية تجميع بياناتك ثم عرضها في مخطط دائري أو حلقي، يمكنك استكشاف أنواع أخرى من المخططات. جرّب مخطط الوافل، فهو طريقة مختلفة لاستكشاف الكميات.

## مخططات الوافل!

يعرض مخطط «الوافل» النِّسب على هيئة شبكة من المربعات. استخدم [PyWaffle](https://pywaffle.readthedocs.io/) من [بيئة الدورة المشتركة](../../INSTALLATION.md)؛ جهّزه قبل فتح دفتر الملاحظات بدلًا من تثبيت الحزم داخل خلايا التحليل.

حدّد جزءًا من بياناتك لتجميعه:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

أنشئ مخطط وافل بإنشاء التسميات ثم تجميع بياناتك:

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

تمثل كل واحدة من البلاطات الألف نحو 0.1% من الملاحظات. إن تقريب الحصص الدقيقة إلى الأسفل وإسناد البلاطات المتبقية إلى أكبر البواقي الكسرية يحافظ على الإجمالي عند 1,000 تمامًا؛ ويختلف تمثيل كل فئة عن حصتها الدقيقة بأقل من بلاطة واحدة. تتبع التسميات والألوان فهرس الفئة نفسه، لذا لا يمكن أن تنفصل عن بعضها دون ملاحظة. هذه العينات الافتراضية مخصصة للتحليل، وليست أبدًا إرشادات بشأن صلاحية الفطر للأكل.

![مخطط وافل](../../../../translated_images/ar/waffle.5455dbae4ccf17d5.webp)

✅ يدعم PyWaffle أيضًا الأيقونات من موارد Font Awesome المضمّنة فيه؛ وتختلف الأيقونات المتاحة بحسب الإصدار المثبّت. إذا جرّبت الأيقونات، فحافظ على اتساق أحجامها واعرض الأعداد أو النسب نصيًا بدلًا من الاعتماد على اللون وحده.

تدرّبت على ثلاث طرق لعرض أجزاء من الكل. قبل اختيار إحداها، تحقّق من أن الفئات لا تتداخل وأن أعدادها تساوي الإجمالي المذكور. أتح الأعداد الدقيقة، واستخدم مخططًا شريطيًا عندما تكون المقارنات الدقيقة أهم من عرض الأجزاء بالنسبة إلى الكل.

## 🚀 تحدٍّ

استخدم Matplotlib لمقارنة أعداد الفئات نفسها في مخطط دائري ومخطط شريطي. حافظ على اتساق تسميات الفئات وألوانها، واشرح أي المخططين يجعل مقارنة الفروق الصغيرة أسهل.

## [اختبار ما بعد المحاضرة](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## مراجعة ودراسة ذاتية

ليس من الواضح دائمًا متى ينبغي استخدام مخطط دائري أو حلقي أو وافل. إليك بعض المقالات التي يمكنك قراءتها حول هذا الموضوع:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ابحث عن مزيد من المعلومات حول هذا القرار المحيّر.

## الواجب

[جرّبه في Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->