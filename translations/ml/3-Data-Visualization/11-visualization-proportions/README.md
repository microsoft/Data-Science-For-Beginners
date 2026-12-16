# അനുപാതങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ml/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|അനുപാതങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

ഈ പാഠത്തിൽ നിങ്ങൾ ദൃശ്യവൽക്കരിക്കുന്ന **അനുപാതങ്ങൾ**: ആകെ നിരീക്ഷണങ്ങളുടെ എണ്ണം കൊണ്ട് ഹരിച്ച വിഭാഗങ്ങളുടെ എണ്ണങ്ങളാണ്. Agaricus/Lepiota കൂൺ ഡാറ്റാസെറ്റിൽ 8,124 സാങ്കൽപ്പിക സാമ്പിളുകളും 23 നിരകളും ഉണ്ട്. വരികളുടെ എണ്ണം വ്യത്യസ്ത ഇനങ്ങളുടെ എണ്ണമോ പ്രകൃതിയിലെ അവയുടെ സമൃദ്ധിയുടെ കണക്കുകൂട്ടലോ അല്ല.

ഈ ഉദാഹരണങ്ങൾ ഡാറ്റാ വിശകലനം പഠിക്കാനാണ്, യഥാർത്ഥ കൂൺ കഴിക്കാൻ സുരക്ഷിതമാണോ എന്ന് തീരുമാനിക്കാനല്ല. ഒരു മൊത്തത്തിന്റെ ഭാഗങ്ങൾ പ്രദർശിപ്പിക്കുന്ന മൂന്ന് രീതികൾ നിങ്ങൾ താരതമ്യം ചെയ്യും:

- പൈ ചാർട്ടുകൾ 🥧
- ഡോണട്ട് ചാർട്ടുകൾ 🍩
- വാഫിൾ ചാർട്ടുകൾ 🧇

> 💡 കൂൺ ഡാറ്റാസെറ്റ് പരിശോധിക്കാൻ ഈ പാഠത്തിലെ Matplotlib, PyWaffle ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുക. Microsoft-ന്റെ [Charticulator ശേഖരം](https://github.com/microsoft/charticulator) ആർക്കൈവ് ചെയ്തിരിക്കുന്നു; അതിന്റെ ചരിത്രപരമായ ട്യൂട്ടോറിയലുകൾ ആവശ്യമായതോ പരിപാലിക്കപ്പെടുന്നതോ ആയ പഠനപാതയല്ല.

## [പ്രീ-ലെക്ചർ ക്വിസ്](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## നിങ്ങളുടെ മഷ്‌റൂമുകളെ പരിചയപ്പെടുക 🍄

മഷ്‌റൂമുകൾ വളരെ രസകരമാണ്. അവ പഠിക്കാൻ ഒരു ഡാറ്റാസെറ്റ് ഇറക്കുമതി ചെയ്യാം:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

ഒരു വിശകലനത്തിനായി ചില മികച്ച ഡാറ്റയോടുകൂടിയ ഒരു പട്ടിക പ്രിന്റ് ചെയ്യുന്നു:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

നിരകൾ വിഭാഗങ്ങളെ വാചകം ഉപയോഗിച്ച് വിവരിക്കുന്നു. അനുപാതങ്ങൾ വരയ്ക്കാൻ, ഓരോ വിഭാഗത്തിലുമുള്ള വരികൾ എണ്ണുക; വിഭാഗങ്ങളുടെ പേരുകൾക്ക് ഇഷ്ടാനുസൃത സംഖ്യകൾ നൽകേണ്ടതില്ല. കോഴ്‌സിന്റെ pandas 2.3 അധ്യാപന പ്രൊഫൈലിൽ, ഈ ടെക്സ്റ്റ് നിരകൾ ഉപയോഗിക്കുന്നത് `object` dtype (ഡാറ്റാ തരം):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

ഫലമായി:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

പുതിയ pandas പതിപ്പുകൾ പകരം പ്രത്യേക string dtype അനുമാനിച്ചേക്കാം, അതിനാൽ മുകളിലെ പട്ടിക വ്യത്യസ്തമായിരിക്കാം. താഴെപ്പറയുന്ന ഐച്ഛിക പരിവർത്തനം കണ്ടെത്തിയ ടെക്സ്റ്റ് കോളങ്ങളെ pandas-ന്റെ `category` dtype-ലേക്ക് മാറ്റുന്നു; എണ്ണൽ ഘട്ടങ്ങൾ ടെക്സ്റ്റ് അല്ലെങ്കിൽ കാറ്റഗറിക്കൽ കോളങ്ങളോടും പ്രവർത്തിക്കും.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ഭക്ഷ്യയോഗ്യമായ വിഭാഗം അനുസരിച്ച് ഗ്രൂപ്പുചെയ്ത പുതിയൊരു സംഗ്രഹമാണ്/വിഷമുള്ള വിഭാഗം; ഇതിലെ യഥാർത്ഥ വരികൾ `mushrooms` ലഭ്യമായി തുടരുന്നു. `count()` ഓരോ നിരയിലെയും ശൂന്യമല്ലാത്ത എൻട്രികളുടെ എണ്ണം കണക്കാക്കുന്നു. ഇവിടെ ആ എണ്ണങ്ങൾ ഒരുപോലെയാണ്, കാരണം ഈ ചാർട്ടുകൾക്കായി ഉപയോഗിച്ച നിരകളിൽ ശൂന്യമായ എൻട്രികളില്ല.


| വർഗം | സാമ്പിളുകളുടെ എണ്ണം | 8,124 സാമ്പിളുകളിൽ വിഹിതം |
| --- | ---: | ---: |
| ഭക്ഷ്യയോഗ്യം | 4,208 | 51.8% |
| വിഷമുള്ള | 3,916 | 48.2% |

ഈ സംക്ഷിപ്ത പട്ടിക താഴെ ഉപയോഗിക്കുന്ന എണ്ണങ്ങളുടെ സംഗ്രഹം നൽകുന്നു. ഉറവിട `population` കോളം “Scattered” പോലുള്ള വിഭാഗ ലേബലുകൾ ഉൾക്കൊള്ളുന്നു; `edibleclass['population']` ഇതിൽ അടങ്ങിയിരിക്കുന്നത് **നഷ്ടമല്ലാത്ത എൻട്രികളുടെ എണ്ണം**, കൂൺ ജനസംഖ്യയുടെ അളവല്ല.

ഈ പട്ടികയിൽ നൽകിയ ക്രമം അനുസരിച്ച് ക്ലാസ് വിഭാഗ ലേബലുകൾ സൃഷ്ടിച്ചാൽ, ഒരു പൈ ചാർട്ട് നിർമ്മിക്കാം:

## പൈ!

ഒരു **പൈ ചാർട്ട്** എണ്ണങ്ങൾക്ക് ആനുപാതികമായി ഒരു വൃത്തത്തെ കഷണങ്ങളായി വിഭജിക്കുന്നു. പരസ്പരം പൊരുത്തപ്പെടാത്തതും കൂടിച്ചേർന്ന് പറഞ്ഞിരിക്കുന്ന മുഴുവൻ തുകയും ഉൾക്കൊള്ളുന്നതുമായ വിഭാഗങ്ങൾ ഉപയോഗിക്കുക. കഷ്ണങ്ങളുടെ കോണുകളിൽ നിന്ന് മൂല്യങ്ങൾ ഊഹിക്കേണ്ടിവരാതിരിക്കാൻ ചാർട്ടിനടുത്ത് ഒരു എണ്ണപ്പട്ടികയും വയ്ക്കുക.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

ഇവിടെ, ഈ ഡാറ്റയുടെ അനുപാതങ്ങൾ ഈ രണ്ട് മഷ്‌റൂം ക്ലാസുകൾ അനുസരിച്ച് കാണിക്കുന്ന ഒരു പൈ ചാർട്ട്. ലേബലുകളുടെ ക്രമം ശരിയാണെന്ന് ഉറപ്പാക്കുന്നത് വളരെ പ്രധാനമാണ്, പ്രത്യേകിച്ച് ഇവിടെ, അതിനാൽ ലേബൽ അറേ എങ്ങനെ നിർമ്മിക്കപ്പെടുന്നു എന്ന് പരിശോധിക്കുക!

![pie chart](../../../../translated_images/ml/pie1-wb.e201f2fcc3354131.webp)

## ഡോണട്ടുകൾ!

കുറച്ച് കൂടുതൽ ദൃശ്യപരമായി ആകർഷകമായ പൈ ചാർട്ട് ഒരു ഡോണട്ട് ചാർട്ടാണ്, ഇത് മധ്യത്തിൽ ഒരു തുരുവുള്ള പൈ ചാർട്ടാണ്. ഈ രീതിയിൽ നമ്മുടെ ഡാറ്റ പരിശോധിക്കാം.

മഷ്‌റൂമുകൾ വളരുന്ന വിവിധ ഹാബിറ്റാറ്റുകൾ നോക്കാം:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

ഇവിടെ, നിങ്ങൾ ഡാറ്റ ഹാബിറ്റാറ്റ് അനുസരിച്ച് ഗ്രൂപ്പുചെയ്യുന്നു. 7 ഹാബിറ്റാറ്റുകൾ പട്ടികപ്പെടുത്തിയിട്ടുണ്ട്, അതിനാൽ അവ ഡോണട്ട് ചാർട്ടിന്റെ ലേബലുകളായി ഉപയോഗിക്കുക:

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

![donut chart](../../../../translated_images/ml/donut-wb.be3c12a22712302b.webp)

ഈ കോഡ് പൈ ചാർട്ടിന്റെ മധ്യത്തിന് മുകളിൽ ഒരു വെളുത്ത വൃത്തം ചേർക്കുന്നു. മാറ്റുക `0.40` ദ്വാരത്തിന്റെ ആരം ക്രമീകരിക്കാൻ, അടിസ്ഥാന അനുപാതങ്ങളെയല്ല. ഏഴ് വിഭാഗങ്ങളുണ്ടെങ്കിൽ, സ്ലൈസുകളേക്കാൾ ലേബലുകളുള്ള തിരശ്ചീന ബാർ ചാർട്ട് താരതമ്യം ചെയ്യാൻ പലപ്പോഴും എളുപ്പമാണ്.

ഡോണട്ട് ചാർട്ടുകൾ ലേബലുകൾ മാറ്റാൻ പലവിധം ക്രമീകരിക്കാം. പ്രത്യേകിച്ച് ലേബലുകൾ വായനാസൗകര്യത്തിന് ഹൈലൈറ്റ് ചെയ്യാം. കൂടുതൽ അറിയാൻ [docs](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut) കാണുക.

ഇപ്പോൾ നിങ്ങൾ ഡാറ്റ ഗ്രൂപ്പുചെയ്യാനും പൈ അല്ലെങ്കിൽ ഡോണട്ട് ആയി പ്രദർശിപ്പിക്കാനും അറിയുന്നു, മറ്റ് ചാർട്ട് തരം പരീക്ഷിക്കാം. വാഫിൾ ചാർട്ട് പരീക്ഷിക്കുക, ഇത് അളവുകൾ പരിശോധിക്കുന്ന മറ്റൊരു രീതി മാത്രമാണ്.

## വാഫിൾസ്!

ഒരു 'വാഫിൾ' ചാർട്ട് അനുപാതങ്ങളെ ചതുരങ്ങളുടെ ഗ്രിഡായി കാണിക്കുന്നു. അതിനായി [PyWaffle](https://pywaffle.readthedocs.io/) പങ്കിട്ട [കോഴ്‌സ് പരിതസ്ഥിതിയിൽ നിന്ന് ഉപയോഗിക്കുക](../../INSTALLATION.md); വിശകലന സെല്ലുകൾക്കുള്ളിൽ പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യുന്നതിന് പകരം, നോട്ട്ബുക്ക് തുറക്കുന്നതിന് മുമ്പ് ഇത് സജ്ജമാക്കുക.

ഡാറ്റയുടെ ഒരു സെഗ്മെന്റ് തിരഞ്ഞെടുക്കുക ഗ്രൂപ്പുചെയ്യാൻ:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

ലേബലുകൾ സൃഷ്ടിച്ച് ഡാറ്റ ഗ്രൂപ്പുചെയ്യുന്നതിലൂടെ വാഫിൾ ചാർട്ട് സൃഷ്ടിക്കുക:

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

1,000 ടൈലുകളിൽ ഓരോന്നും നിരീക്ഷണങ്ങളുടെ ഏകദേശം 0.1% പ്രതിനിധീകരിക്കുന്നു. കൃത്യമായ ക്വോട്ടകൾ താഴേക്ക് പൂർണ്ണസംഖ്യയാക്കി, ശേഷിക്കുന്ന ടൈലുകൾ ഏറ്റവും വലിയ ഭിന്നശേഷികൾക്കായി നൽകുന്നതിലൂടെ ആകെ എണ്ണം കൃത്യമായി 1,000 ആയി നിലനിർത്തുന്നു; ഓരോ വിഭാഗവും അതിന്റെ കൃത്യമായ വിഹിതത്തിൽ നിന്ന് ഒരു ടൈലിൽ താഴെ മാത്രമേ വ്യത്യാസപ്പെടൂ. ലേബലുകളും നിറങ്ങളും ഒരേ വിഭാഗ സൂചികയാണ് പിന്തുടരുന്നത്, അതിനാൽ അവ അറിയാതെ പരസ്പരം പൊരുത്തമില്ലാതാകില്ല. ഈ സാങ്കൽപ്പിക സാമ്പിളുകൾ വിശകലനത്തിനുള്ളതാണ്; കൂണുകൾ ഭക്ഷ്യയോഗ്യമാണോ എന്നതിനെക്കുറിച്ചുള്ള മാർഗനിർദേശത്തിനുള്ളതല്ല.

![waffle chart](../../../../translated_images/ml/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle അതിനൊപ്പം ഉൾപ്പെടുത്തിയിട്ടുള്ള Font Awesome വിഭവങ്ങളിൽ നിന്നുള്ള ഐക്കണുകളെയും പിന്തുണയ്ക്കുന്നു; ലഭ്യമായ ഐക്കണുകൾ ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പിനെ ആശ്രയിച്ചിരിക്കും. ഐക്കണുകൾ പരീക്ഷിക്കുമ്പോൾ, അവയുടെ വലുപ്പം ഒരേപോലെ നിലനിർത്തുകയും നിറത്തെ മാത്രം ആശ്രയിക്കാതെ എണ്ണങ്ങളോ ശതമാനങ്ങളോ ടെക്സ്റ്റിൽ നൽകുകയും ചെയ്യുക.

ഒരു മുഴുവിന്റെ ഭാഗങ്ങൾ പ്രദർശിപ്പിക്കുന്ന മൂന്ന് രീതികൾ നിങ്ങൾ പരിശീലിച്ചു. ഒന്ന് തിരഞ്ഞെടുക്കുന്നതിന് മുമ്പ്, വിഭാഗങ്ങൾ പരസ്പരം ആവർത്തിക്കുന്നില്ലെന്നും അവയുടെ എണ്ണങ്ങൾ പ്രസ്താവിച്ച ആകെ തുകയ്ക്ക് തുല്യമാണെന്നും ഉറപ്പാക്കുക. കൃത്യമായ എണ്ണങ്ങൾ ലഭ്യമാക്കി വയ്ക്കുക; ഭാഗവും മൊത്തവും തമ്മിലുള്ള ബന്ധം കാണിക്കുന്നതിനെക്കാൾ കൃത്യമായ താരതമ്യങ്ങളാണ് പ്രധാനമെങ്കിൽ ബാർ ചാർട്ട് ഉപയോഗിക്കുക.

## 🚀 ചലഞ്ച്

Matplotlib ഉപയോഗിച്ച് ഒരേ വിഭാഗങ്ങളുടെ എണ്ണങ്ങൾ പൈ ചാർട്ടിലും ബാർ ചാർട്ടിലും താരതമ്യം ചെയ്യുക. വിഭാഗങ്ങളുടെ ലേബലുകളും നിറങ്ങളും സ്ഥിരമായി നിലനിർത്തുക, ചെറിയ വ്യത്യാസങ്ങൾ താരതമ്യം ചെയ്യാൻ ഏത് ചാർട്ടാണ് കൂടുതൽ എളുപ്പമാക്കുന്നതെന്ന് വിശദീകരിക്കുക.

## [പോസ്റ്റ്-ലെക്ചർ ക്വിസ്](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## അവലോകനം & സ്വയം പഠനം

എപ്പോൾ പൈ, ഡോണട്ട്, അല്ലെങ്കിൽ വാഫിൾ ചാർട്ട് ഉപയോഗിക്കണമെന്ന് വ്യക്തമല്ല. ഈ വിഷയത്തിൽ വായിക്കാനുള്ള ചില ലേഖനങ്ങൾ:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ഈ ബുദ്ധിമുട്ടുള്ള തീരുമാനത്തെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾ കണ്ടെത്താൻ ഗവേഷണം നടത്തുക.

## അസൈൻമെന്റ്

[Excel-ൽ പരീക്ഷിക്കുക](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->