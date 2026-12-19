# အချိုးအစားများကို မြင်သာအောင် ဖော်ပြခြင်း

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/my/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|အချိုးအစားများကို မြင်သာအောင် ဖော်ပြခြင်း - _Sketchnote ရေးဆွဲသူ [@nitya](https://twitter.com/nitya)_ |

ဤသင်ခန်းစာတွင် သင်သည် **အချိုးအစားများ**: အမျိုးအစားတစ်ခုစီ၏ အရေအတွက်ကို လေ့လာမှုအတွင်းရှိ စုစုပေါင်းအချက်အလက်အရေအတွက်ဖြင့် စားထားခြင်းကို မြင်သာအောင် ဖော်ပြပါမည်။ Agaricus/Lepiota မှိုဒေတာအစုတွင် ကော်လံ ၂၃ ခုနှင့် စိတ်ကူးဖြင့် ဖန်တီးထားသော နမူနာ ၈,၁၂၄ ခု ပါဝင်သည်။ အတန်းအရေအတွက်သည် မတူညီသော မျိုးစိတ်အရေအတွက်ကို ရေတွက်ထားခြင်းမဟုတ်သကဲ့သို့ သဘာဝတွင် ၎င်းတို့ မည်မျှပေါများသည်ကို ခန့်မှန်းထားခြင်းလည်း မဟုတ်ပါ။

ဤနမူနာများသည် ဒေတာခွဲခြမ်းစိတ်ဖြာမှုကို သင်ယူရန်အတွက်သာဖြစ်ပြီး တကယ့်မှိုတစ်မျိုးကို စားရန် ဘေးကင်းမကင်း ဆုံးဖြတ်ရန်အတွက် မဟုတ်ပါ။ အစုတစ်ခုလုံး၏ အစိတ်အပိုင်းများကို ဖော်ပြသည့် နည်းလမ်းသုံးမျိုးကို နှိုင်းယှဉ်လေ့လာပါမည်။

- Pie ဇယားများ 🥧
- Donut ဇယားများ 🍩
- Waffle ဇယားများ 🧇

> 💡 မှိုဒေတာအစုကို လေ့လာရန် ဤသင်ခန်းစာရှိ Matplotlib နှင့် PyWaffle နမူနာများကို အသုံးပြုပါ။ Microsoft ၏ [Charticulator repository](https://github.com/microsoft/charticulator) ကို သိမ်းဆည်းထားပြီးဖြစ်သည်။ ၎င်း၏ ယခင်ကရေးသားခဲ့သော သင်ခန်းစာများသည် လက်ရှိသင်ယူမှုလမ်းကြောင်းတွင် မပါဝင်သကဲ့သို့ ထိန်းသိမ်းပြုပြင်မှုလည်း မရှိပါ။

## [သင်ခန်းစာမတိုင်မီ စစ်ဆေးမေးခွန်း](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## သင့်မှိုများအကြောင်း သိကျွမ်းကြပါစို့ 🍄

မှိုများသည် အလွန်စိတ်ဝင်စားဖွယ်ကောင်းပါသည်။ လေ့လာရန် ဒေတာအစုတစ်ခုကို တင်သွင်းကြည့်ရအောင်။

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

ခွဲခြမ်းစိတ်ဖြာရန် အသုံးဝင်သော ဒေတာများပါဝင်သည့် ဇယားတစ်ခုကို ပုံနှိပ်ဖော်ပြထားသည်။


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

ကော်လံများတွင် အမျိုးအစားများကို စာသားဖြင့် ဖော်ပြထားသည်။ အချိုးအစားများကို ပုံဖော်ရန် အမျိုးအစားတစ်ခုစီရှိ အတန်းများကို ရေတွက်ပါ။ အမျိုးအစားအမည်များကို မိမိသဘောဖြင့် ကိန်းဂဏန်းများ သတ်မှတ်ပေးရန် မလိုပါ။ သင်ခန်းစာတွင် အသုံးပြုသော pandas 2.3 သင်ကြားရေးပရိုဖိုင်၌ ဤစာသားကော်လံများသည် `object` dtype (ဒေတာအမျိုးအစား):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

ရလဒ်မှာ အောက်ပါအတိုင်းဖြစ်သည်။

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

pandas ဗားရှင်းအသစ်များသည် သီးခြား string dtype တစ်မျိုးကို အလိုအလျောက် ခန့်မှန်းသတ်မှတ်နိုင်သောကြောင့် အထက်ပါစာရင်းနှင့် ကွဲပြားနိုင်သည်။ အောက်ပါ ရွေးချယ်နိုင်သော ပြောင်းလဲမှုသည် တွေ့ရှိထားသော စာသားကော်လံများကို pandas ၏ `category` dtype သို့ ပြောင်းပေးသည်။ ရေတွက်သည့်အဆင့်များသည် စာသားကော်လံများနှင့် အမျိုးအစားကော်လံများ နှစ်မျိုးစလုံးတွင် အလုပ်လုပ်သည်။

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` စားသုံးနိုင်သော/အဆိပ်ရှိသော class အလိုက် အုပ်စုဖွဲ့ထားသော အကျဉ်းချုပ်အသစ်ဖြစ်သည်။ မူရင်းအတန်းများကို `mushrooms` တွင် ဆက်လက်ရရှိနိုင်သည်။ `count()` ကော်လံတစ်ခုစီရှိ ပျောက်ဆုံးမနေသော တန်ဖိုးများကို ရေတွက်သည်။ ဤနေရာတွင် ဇယားများအတွက် အသုံးပြုသည့် ကော်လံများတွင် ပျောက်ဆုံးတန်ဖိုးမရှိသောကြောင့် ထိုရေတွက်မှုများသည် တူညီသည်။


| အမျိုးအစား | နမူနာအရေအတွက် | နမူနာ ၈,၁၂၄ ခု၏ အချိုး |
| --- | ---: | ---: |
| စားသုံးနိုင်သော | 4,208 | 51.8% |
| အဆိပ်ရှိသော | 3,916 | 48.2% |

ဤဇယားကျစ်လျစ်လေးသည် အောက်တွင်အသုံးပြုမည့် အရေအတွက်များကို အကျဉ်းချုပ်ပြထားသည်။ မူရင်း `population` ကော်လံတွင် “Scattered” ကဲ့သို့သော အမျိုးအစားအညွှန်းများ ပါဝင်သည်။ `edibleclass['population']` တွင် **ပျောက်ဆုံးမနေသော တန်ဖိုးအရေအတွက်**, ပါဝင်ပြီး မှိုလူဦးရေကို တိုင်းတာထားခြင်း မဟုတ်ပါ။

ဤဇယားတွင် ဖော်ပြထားသော အစီအစဉ်အတိုင်း သင့်အမျိုးအစားအညွှန်းများကို ဖန်တီးပါက pie ဇယားတစ်ခု ပြုလုပ်နိုင်သည်။

## Pie ဇယား!

A **pie ဇယား** သည် စက်ဝိုင်းတစ်ခုကို အရေအတွက်နှင့် အချိုးကျသော အပိုင်းများအဖြစ် ခွဲပြသည်။ တစ်ခုနှင့်တစ်ခု ထပ်မနေဘဲ ဖော်ပြထားသော အစုတစ်ခုလုံးကို အတူတကွ ပြည့်စုံစေသည့် အမျိုးအစားများကို အသုံးပြုပါ။ အပိုင်းများ၏ ထောင့်များကို ခန့်မှန်းစရာမလိုစေရန် ဇယားဘေးတွင် အရေအတွက်ဇယားကို ထားပါ။

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

ကဲ၊ ဤဒေတာ၏ အချိုးအစားများကို မှိုအမျိုးအစားနှစ်မျိုးအလိုက် ပြသထားသော pie ဇယားကို ကြည့်ပါ။ အညွှန်းများ၏ အစီအစဉ်ကို မှန်ကန်စွာ သတ်မှတ်ရန် အထူးသဖြင့် ဤနေရာတွင် အလွန်အရေးကြီးသည်။ ထို့ကြောင့် အညွှန်း array ကို တည်ဆောက်ရာတွင် အသုံးပြုသော အစီအစဉ်ကို သေချာစစ်ဆေးပါ။!

![pie ဇယား](../../../../translated_images/my/pie1-wb.e201f2fcc3354131.webp)

## Donut ဇယားများ!

အလယ်တွင် အပေါက်ပါသော pie ဇယားဖြစ်သည့် donut ဇယားသည် အမြင်အားဖြင့် ပိုမိုစိတ်ဝင်စားဖွယ်ကောင်းသော pie ဇယားတစ်မျိုးဖြစ်သည်။ ဤနည်းလမ်းဖြင့် ကျွန်ုပ်တို့၏ဒေတာကို ကြည့်ကြရအောင်။

မှိုများပေါက်ရောက်သည့် နေရာအမျိုးမျိုးကို ကြည့်ပါ။

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

ဤနေရာတွင် ဒေတာကို နေထိုင်ရာဒေသအလိုက် အုပ်စုဖွဲ့ထားသည်။ ဖော်ပြထားသော ဒေသ ၇ ခုရှိသဖြင့် donut ဇယားအတွက် အညွှန်းများအဖြစ် အသုံးပြုပါ။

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

![donut ဇယား](../../../../translated_images/my/donut-wb.be3c12a22712302b.webp)

ဤကုဒ်သည် pie ဇယား၏ အလယ်ဗဟိုပေါ်တွင် အဖြူရောင်စက်ဝိုင်းတစ်ခု ထပ်တင်ပေးသည်။ `0.40` ကို ပြောင်းလဲခြင်းဖြင့် အပေါက်၏ အချင်းဝက်ကို ချိန်ညှိနိုင်ပြီး အောက်ခံအချိုးအစားများကို မပြောင်းလဲပါ။ အမျိုးအစား ခုနစ်ခုအတွက် အညွှန်းပါသော အလျားလိုက် ဘားဇယားသည် အပိုင်းများထက် နှိုင်းယှဉ်ရန် ပိုမိုလွယ်ကူလေ့ရှိသည်။

အညွှန်းများကို ပြောင်းလဲရန် donut ဇယားများကို နည်းလမ်းအမျိုးမျိုးဖြင့် ချိန်ညှိနိုင်သည်။ အထူးသဖြင့် ဖတ်ရှုရလွယ်ကူစေရန် အညွှန်းများကို ထင်ရှားအောင် ပြုလုပ်နိုင်သည်။ ပိုမိုလေ့လာရန် [စာရွက်စာတမ်းများ](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

ဒေတာကို အုပ်စုဖွဲ့ပြီး pie သို့မဟုတ် donut အဖြစ် ဖော်ပြနည်းကို သိရှိပြီးပြီဖြစ်သောကြောင့် အခြားဇယားအမျိုးအစားများကိုလည်း စူးစမ်းလေ့လာနိုင်ပါသည်။ ပမာဏကို လေ့လာရန် အခြားနည်းလမ်းတစ်ခုသာဖြစ်သော waffle ဇယားကို စမ်းကြည့်ပါ။

## Waffle ဇယားများ!

‘waffle’ ဇယားသည် အချိုးအစားများကို စတုရန်းကွက်များဖြင့် ဖော်ပြသည်။ [PyWaffle](https://pywaffle.readthedocs.io/) ကို [သင်တန်းများအတွက် မျှဝေသုံးစွဲသော ပတ်ဝန်းကျင်](../../INSTALLATION.md)မှ အသုံးပြုပါ။ မှတ်စုစာအုပ်ကို မဖွင့်မီ ၎င်းကို ပြင်ဆင်ထားပါ။ ခွဲခြမ်းစိတ်ဖြာမှုဆဲလ်များအတွင်း ပက်ကေ့ချ်များကို install မလုပ်ပါနှင့်။

အုပ်စုဖွဲ့ရန် သင့်ဒေတာ၏ အပိုင်းတစ်ခုကို ရွေးပါ။

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

အညွှန်းများဖန်တီးပြီးနောက် ဒေတာကို အုပ်စုဖွဲ့ကာ waffle ဇယားတစ်ခု ပြုလုပ်ပါ။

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

ကွက် ၁,၀၀၀ ခုစီသည် လေ့လာတွေ့ရှိချက်များ၏ ခန့်မှန်းခြေ ၀.၁% ကို ကိုယ်စားပြုသည်။ တိကျသော ခွဲတမ်းများကို အောက်သို့ဖြတ်ယူပြီး ကျန်ကွက်များကို ဒဿမအပိုင်း အကြွင်းအများဆုံးရှိသည့် အမျိုးအစားများသို့ ခွဲဝေပေးခြင်းဖြင့် စုစုပေါင်းကို ၁,၀၀၀ အတိအကျ ထားနိုင်သည်။ အမျိုးအစားတစ်ခုစီသည် ၎င်း၏တိကျသော အချိုးအစားနှင့် ကွက်တစ်ကွက်ထက် မပိုဘဲ ကွာခြားသည်။ အညွှန်းများနှင့် အရောင်များသည် အမျိုးအစားအညွှန်းတစ်ခုတည်းအတိုင်း လိုက်နာသောကြောင့် တစ်ခုနှင့်တစ်ခု တိတ်တဆိတ် ကွဲလွဲသွားခြင်း မဖြစ်နိုင်ပါ။ ဤစိတ်ကူးဖြင့် ဖန်တီးထားသော နမူနာများသည် ခွဲခြမ်းစိတ်ဖြာရန်အတွက်သာဖြစ်ပြီး မှိုစားသုံးနိုင်မှုနှင့်ပတ်သက်၍ လမ်းညွှန်ချက် မဟုတ်ပါ။

![waffle ဇယား](../../../../translated_images/my/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle သည် ၎င်းတွင်ပါဝင်သော Font Awesome ရင်းမြစ်များမှ အိုင်ကွန်များကိုလည်း ပံ့ပိုးပေးသည်။ ရနိုင်သောအိုင်ကွန်များသည် install လုပ်ထားသော ဗားရှင်းပေါ်မူတည်သည်။ အိုင်ကွန်များကို စမ်းသုံးပါက ၎င်းတို့၏ အရွယ်အစားကို တစ်သမတ်တည်းထားပြီး အရောင်တစ်ခုတည်းအပေါ် မမူတည်ဘဲ အရေအတွက် သို့မဟုတ် ရာခိုင်နှုန်းများကို စာသားဖြင့် ဖော်ပြပါ။

အစုတစ်ခုလုံး၏ အစိတ်အပိုင်းများကို ဖော်ပြရန် နည်းလမ်းသုံးမျိုးကို သင်လေ့ကျင့်ခဲ့ပြီးဖြစ်သည်။ တစ်ခုကို ရွေးချယ်မီ အမျိုးအစားများ ထပ်နေခြင်းမရှိကြောင်းနှင့် ၎င်းတို့၏ အရေအတွက်များ ပေါင်းလဒ်သည် ဖော်ပြထားသော စုစုပေါင်းနှင့် ကိုက်ညီကြောင်း စစ်ဆေးပါ။ အတိအကျအရေအတွက်များကို ရရှိနိုင်အောင်ထားပြီး အစိတ်အပိုင်းနှင့် အစုတစ်ခုလုံးအကြား ဆက်နွယ်မှုထက် တိကျသော နှိုင်းယှဉ်မှုများက ပိုအရေးကြီးပါက ဘားဇယားကို အသုံးပြုပါ။

## 🚀 စိန်ခေါ်မှု

တူညီသော အမျိုးအစားအရေအတွက်များကို pie ဇယားနှင့် ဘားဇယားတို့တွင် နှိုင်းယှဉ်ရန် Matplotlib ကို အသုံးပြုပါ။ အမျိုးအစားအညွှန်းများနှင့် အရောင်များကို တစ်သမတ်တည်းထားပြီး ကွာခြားချက်သေးငယ်များကို နှိုင်းယှဉ်ရာတွင် မည်သည့်ဇယားက ပိုမိုလွယ်ကူကြောင်း ရှင်းပြပါ။

## [သင်ခန်းစာပြီးနောက် စစ်ဆေးမေးခွန်း](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## ပြန်လည်သုံးသပ်ခြင်းနှင့် ကိုယ်တိုင်လေ့လာခြင်း

တစ်ခါတစ်ရံ pie၊ donut သို့မဟုတ် waffle ဇယားကို မည်သည့်အချိန်တွင် အသုံးပြုရမည်ဆိုသည်မှာ ရှင်းရှင်းလင်းလင်း မသိသာပါ။ ဤအကြောင်းအရာနှင့်ပတ်သက်၍ ဖတ်ရှုရန် ဆောင်းပါးအချို့မှာ အောက်ပါအတိုင်းဖြစ်သည်။

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ဤခက်ခဲသော ဆုံးဖြတ်ချက်အကြောင်း ပိုမိုသိရှိရန် သုတေသနပြုပါ။

## တာဝန်

[Excel တွင် စမ်းကြည့်ပါ](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->