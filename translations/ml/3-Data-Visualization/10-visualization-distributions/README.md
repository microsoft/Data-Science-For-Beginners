# വിതരണങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ml/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| വിതരണങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

മുൻ പാഠത്തിൽ, സംശയാസ്പദമായ ചിറകുവിസ്താര മൂല്യങ്ങൾ പരിശോധിക്കുകയും നീളമനുസരിച്ച് പക്ഷിവർഗങ്ങളെ താരതമ്യം ചെയ്യുകയും ചെയ്തു. ഇവിടെ പട്ടികപ്പെടുത്തിയ ഇനങ്ങളിലുടനീളം അളവുകൾ എങ്ങനെ വിതരണം ചെയ്തിരിക്കുന്നുവെന്ന് നിങ്ങൾ പരിശോധിക്കും. സംശയാസ്പദമായ ഒരു മൂല്യം പരിശോധിക്കേണ്ടതാണ്; ഒരു ഔട്ട്‌ലൈയർ സ്വതേ പിശകല്ല.

## [പാഠം മുൻകൂർ ക്വിസ്](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## പക്ഷികളുടെ ഡാറ്റാസെറ്റ് പരിശോധിക്കുക

ഡാറ്റയിൽ കൂടുതൽ ആഴത്തിൽ നോക്കാനുള്ള മറ്റൊരു മാർഗം അതിന്റെ വിതരണത്തെ, അല്ലെങ്കിൽ ഡാറ്റ ഒരു അക്ഷം അനുസരിച്ച് എങ്ങനെ ക്രമീകരിച്ചിരിക്കുന്നുവെന്ന് നോക്കുകയാണ്. ഉദാഹരണത്തിന്, മിന്നസോട്ടയിലെ പക്ഷികളുടെ പരമാവധി വിങ്‌സ്‌പാൻ അല്ലെങ്കിൽ പരമാവധി ശരീരഭാരം എന്നിങ്ങനെ ഈ ഡാറ്റാസെറ്റിന്റെ പൊതുവായ വിതരണത്തെക്കുറിച്ച് നിങ്ങൾ അറിയാൻ ആഗ്രഹിക്കാം.

ഈ ഡാറ്റാസെറ്റിലെ ഡാറ്റയുടെ വിതരണങ്ങളെക്കുറിച്ച് ചില വസ്തുതകൾ കണ്ടെത്താം. ഈ പാഠം ഫോൾഡറിന്റെ റൂട്ടിലുള്ള _notebook.ipynb_ ഫയലിൽ, Pandas, Matplotlib, നിങ്ങളുടെ ഡാറ്റ എന്നിവ ഇറക്കുമതി ചെയ്യുക:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


സാധാരണയായി, മുൻപത്തെ പാഠത്തിൽ ചെയ്തതുപോലെ സ്കാറ്റർ പ്ലോട്ട് ഉപയോഗിച്ച് ഡാറ്റ എങ്ങനെ വിതരണം ചെയ്തിട്ടുള്ളതെന്ന് നിങ്ങൾക്ക് വേഗത്തിൽ നോക്കാം:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![max length per order](../../../../translated_images/ml/scatter-wb.9d98b0ed7f0388af.webp)

ഓരോ പോയിന്റും ഒരു ജീവിവർഗത്തിന്റെ പരമാവധി നീളം സെന്റിമീറ്ററിൽ കാണിക്കുന്നു; അവയെ ജീവശാസ്ത്രപരമായ ക്രമം അനുസരിച്ച് ഗ്രൂപ്പുകളാക്കിയിരിക്കുന്നു. ഒരു അളവിന്റെ ഓരോ പരിധിയിലും എത്ര ജീവിവർഗങ്ങൾ വരുന്നു എന്ന് കാണാൻ ഹിസ്റ്റോഗ്രാം ഉപയോഗിക്കുക.

## ഹിസ്റ്റോഗ്രാമുകളുമായി പ്രവർത്തിക്കൽ

ഒരു **ഹിസ്റ്റോഗ്രാം** സംഖ്യാ മൂല്യങ്ങളെ ഇടവേളകളായി വിഭജിക്കുന്നു; അവയെ **ബിന്നുകൾ**, എന്ന് വിളിക്കുന്നു; തുടർന്ന് ഓരോ ഇടവേളയിലുമുള്ള നിരീക്ഷണങ്ങളുടെ എണ്ണം കണക്കാക്കുന്നു. പേരുള്ള വിഭാഗങ്ങളുള്ള ബാർ ചാർട്ടിൽ നിന്ന് വ്യത്യസ്തമായി, അതിന്റെ തിരശ്ചീന അക്ഷം സംഖ്യാ സ്കെയിൽ പിന്തുടരുന്നു. ഇവിടെ, `kind='hist'` പരമാവധി ശരീരഭാരത്തിന്റെ ഒരു ഹിസ്റ്റോഗ്രാം വരയ്ക്കുന്നു; ഓരോ നിരയും ഒരു വ്യക്തിഗത പക്ഷിയെയല്ല, ഒരു സ്പീഷീസിനെയാണ് എണ്ണുന്നത്.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset](../../../../translated_images/ml/dist1-wb.0d0cac82e2974fbb.webp)

പട്ടികപ്പെടുത്തിയ മിക്ക ജീവിവർഗങ്ങളുടെയും പരമാവധി ശരീരഭാരം 2,000 g-ൽ താഴെയാണ്. കൂടുതൽ സൂക്ഷ്മമായ വിശദാംശങ്ങൾ കാണാൻ 10-ന് പകരം 30 ബിന്നുകൾ പരീക്ഷിക്കുക. ബിൻ തിരഞ്ഞെടുപ്പുകൾ പ്രദർശനത്തെ മാറ്റും, അടിസ്ഥാന നിരീക്ഷണങ്ങളെ അല്ല:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset with larger bins param](../../../../translated_images/ml/dist2-wb.2c0a7a3499b2fbf5.webp)

മുഴുവൻ വിതരണവും **വലത്തോട്ട് ചരിഞ്ഞതാണ്**: മിക്ക നിരീക്ഷണങ്ങളും താഴ്ന്ന അറ്റത്തോടടുത്താണ്; പിണ്ഡം കൂടുതലുള്ളവയിലേക്കായി നീളുന്ന ഒരു വാലുമുണ്ട്. ചെറിയ ഇനങ്ങളെ പഠിക്കാൻ, ഒരു ഉപസമുച്ചയം തിരഞ്ഞെടുക്കുക—എന്നാൽ ഫിൽട്ടർ വ്യക്തമായി വിവരിക്കുക, കാരണം പുതിയ ചാർട്ട് ഇനി എല്ലാ ഇനങ്ങളെയും പ്രതിനിധീകരിക്കുന്നില്ല.

പരമാവധി ശരീരഭാരം 1 g-ൽ കൂടുതലും 60 g-ൽ കുറവുമായ സ്പീഷീസുകൾ തിരഞ്ഞെടുത്ത് 40 ബിന്നുകൾ ഉപയോഗിക്കുക:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtered histogram](../../../../translated_images/ml/dist3-wb.64b88db7f9780200.webp)

✅ പൂർണ്ണ വിതരണത്തിലേക്ക് മടങ്ങാൻ, പ്ലോട്ട് ചെയ്യുക `birds['MaxBodyMass']` എന്നതിനുപകരം `filteredBirds['MaxBodyMass']`. ഒരു കോളം തിരഞ്ഞെടുക്കുന്നതും വരികൾ ഫിൽട്ടർ ചെയ്യുന്നതും വ്യത്യസ്ത പ്രവർത്തനങ്ങളാണ്.

ഹിസ്റ്റോഗ്രാം ചില നല്ല നിറവും ലേബലിംഗും നൽകുന്നു:

ഒരു **2D ഹിസ്റ്റോഗ്രാം** രണ്ട് സംഖ്യാത്മക അക്ഷങ്ങളെ ചതുരാകൃതിയിലുള്ള ബിന്നുകളായി വിഭജിക്കുന്നു. ഓരോ ചതുരത്തിന്റെയും നിറം ആ രണ്ട് പരിധികളിൽപ്പെടുന്ന നിരീക്ഷണങ്ങളുടെ എണ്ണം കാണിക്കുന്നു. ഗ്രാമിലുള്ള പരമാവധി ശരീരഭാരവും സെന്റിമീറ്ററിലുള്ള പരമാവധി നീളവും താരതമ്യം ചെയ്യുക:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

വർണ്ണപ്പട്ടി സഹസംബന്ധത്തിന്റെ ശക്തിയല്ല, ജീവിവർഗങ്ങളുടെ എണ്ണമാണ് കാണിക്കുന്നത്. നിരീക്ഷണങ്ങൾ എവിടെയാണ് കൂട്ടമായി കാണപ്പെടുന്നതെന്ന് പരിശോധിക്കുക; തുടർന്ന് വ്യത്യസ്ത ബിൻ തിരഞ്ഞെടുപ്പുകളിലും പ്രകടമായ ബന്ധം നിലനിൽക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കുക.

![2D plot](../../../../translated_images/ml/2D-wb.ae22fdd33936507a.webp)

ഹിസ്റ്റോഗ്രാമുകൾ സംഖ്യാത്മക ഡാറ്റയ്ക്ക് സാധാരണയായി നല്ലതാണ്. ടെക്സ്റ്റ് ഡാറ്റ അനുസരിച്ച് വിതരണങ്ങൾ കാണേണ്ടത് എങ്കിൽ?

## ടെക്സ്റ്റ് ഡാറ്റ ഉപയോഗിച്ച് വിതരണങ്ങൾ പരിശോധിക്കുക

ഈ ഡാറ്റാസെറ്റിൽ പക്ഷി വിഭാഗം, ജനുസ്, സ്പീഷീസ്, കുടുംബം, സംരക്ഷണ നില എന്നിവയെക്കുറിച്ചും നല്ല വിവരങ്ങൾ ഉൾക്കൊള്ളുന്നു. സംരക്ഷണ വിവരങ്ങൾ പരിശോധിക്കാം. പക്ഷികളുടെ സംരക്ഷണ നില അനുസരിച്ച് വിതരണങ്ങൾ എങ്ങനെയാണ്?

> ✅ ഡാറ്റാസെറ്റിൽ, സംരക്ഷണ നില വിവരിക്കാൻ പല ചുരുക്കപ്പേരുകളും ഉപയോഗിക്കുന്നു. ഈ ചുരുക്കപ്പേരുകൾ [IUCN Red List Categories](https://www.iucnredlist.org/) എന്ന സംഘടനയിൽ നിന്നാണ്.
> 
> - CR: അത്യന്തം അപകടത്തിൽ
> - EN: അപകടത്തിൽ
> - EX: നശിച്ചുപോയ
> - LC: കുറഞ്ഞ ആശങ്ക
> - NT: അടുത്ത ഭീഷണി
> - VU: അപകടസാധ്യതയുള്ള

സംഖ്യാത്മകമായ ഏറ്റവും കുറഞ്ഞ ചിറകുവിസ്താരങ്ങളെ സംരക്ഷണ നിലപ്രകാരം ഗ്രൂപ്പുചെയ്യുക. എല്ലാ ഗ്രൂപ്പുകൾക്കും ഒരേ ബിൻ അതിരുകൾ ഉപയോഗിക്കുക, അങ്ങനെ എണ്ണങ്ങൾ താരതമ്യപ്പെടുത്താനാകും. ഇവിടെ നാം **സ്റ്റാക്ക്** ചെയ്യുന്നത് എണ്ണങ്ങളെയാണ്: ആ ബിന്നിലെ മൊത്തം ഉയരം എല്ലാ ഇനങ്ങളെയും എണ്ണുന്നു. ഒരു **ഓവർലേ**, ഇതിന് വിപരീതമായി, അവയുടെ ഉയരങ്ങൾ കൂട്ടിച്ചേർക്കാതെ സുതാര്യമായ ബാറുകൾ ഒന്നിനുമുകളിൽ മറ്റൊന്നായി വരയ്ക്കുന്നു. y-അക്ഷം ഒരു എണ്ണമാണ്, ചിറകുവിസ്താരമോ ഭാരമോ അല്ല.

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

![wingspan and conservation collation](../../../../translated_images/ml/histogram-conservation-wb.3c40450eb072c14d.webp)

ഫിൽട്ടർ ചെയ്ത സാമ്പിളിൽ 179 LC, 10 NT, 3 VU, 1 EN ഇനങ്ങളുണ്ട്; EX, CR വിഭാഗങ്ങളിൽ നിരീക്ഷണങ്ങളൊന്നുമില്ല. അതിനാൽ, ചിറകുവിസ്തൃതി സംരക്ഷണനില പ്രവചിക്കുന്നു എന്നതിന് തെളിവാകാതെ, അസംസ്കൃത എണ്ണങ്ങൾ പ്രധാനമായും LC വിഭാഗത്തെ പ്രതിഫലിപ്പിക്കുന്നു. ഒരു നിഗമനത്തിലെത്തുന്നതിന് മുമ്പ് അനുപാതങ്ങളോ മറ്റ് ഫിൽട്ടറുകളോ താരതമ്യം ചെയ്യുക. മുകളിലെ ചരിത്രപരമായ ചിത്രം പങ്കിട്ട ബിന്നുകളും സ്റ്റാക്ക് ചെയ്ത രൂപവും വരുന്നതിന് മുമ്പുള്ളതാണ്; നിങ്ങളുടെ നിലവിലെ ചാർട്ടിൽ കോഡിൽ വ്യക്തമാക്കിയ ലേബലുകളും എണ്ണങ്ങളും ഉണ്ടായിരിക്കണം.

## ഡെൻസിറ്റി പ്ലോട്ടുകൾ

ഒരു **കേർണൽ സാന്ദ്രതാ എസ്റ്റിമേറ്റ് (KDE)** സംഖ്യാത്മക വിതരണത്തിന്റെ മിനുസമുള്ള ഒരു എസ്റ്റിമേറ്റ് വരയ്ക്കുന്നു. ഇതിന്റെ ലംബ അക്ഷം പ്രോബബിലിറ്റി സാന്ദ്രതയാണ്, എണ്ണമല്ല: നോർമലൈസ് ചെയ്ത ഒരു വക്രരേഖയ്ക്ക് കീഴിലുള്ള വിസ്തീർണം 1 ആണ്. ഇത് പക്ഷികളുടെ ജനസാന്ദ്രതയുമായി ബന്ധപ്പെട്ടതല്ല; അതിന് ഒരു യൂണിറ്റ് വിസ്തീർണത്തിലെ പക്ഷികളുടെ എണ്ണം ആവശ്യമാണ്.

ഡെൻസിറ്റി പ്ലോട്ടുകളുമായി പ്രവർത്തിക്കാൻ, പുതിയ പ്ലോട്ടിംഗ് ലൈബ്രറി [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) പരിചയപ്പെടുക.

Seaborn ലോഡ് ചെയ്ത് ഒരു അടിസ്ഥാന ഡെൻസിറ്റി പ്ലോട്ട് പരീക്ഷിക്കുക:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Density plot](../../../../translated_images/ml/density1.8801043bd4af2567.webp)

ഈ വക്രരേഖ ഹിസ്റ്റോഗ്രാമിലേതേ കുറഞ്ഞ ചിറകുവിസ്താര മൂല്യങ്ങളാണ് സംഗ്രഹിക്കുന്നത്; എന്നാൽ അതിന്റെ ഉയരം എണ്ണത്തെ സൂചിപ്പിക്കുന്ന ബാറിന്റെ ഉയരവുമായി നേരിട്ട് താരതമ്യം ചെയ്യാനാവില്ല. ഇതിനെ [Seaborn ഡോക്യുമെന്റേഷൻ](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) വിശദീകരിക്കുന്നതുപോലെ, മിനുസപ്പെടുത്തൽ ഘടന മറച്ചുവെക്കുകയോ സാധുവായ പരിധികൾക്കപ്പുറം നീളുകയോ ചെയ്യാം. അസാധാരണമായ നിരീക്ഷണങ്ങൾ ഡാറ്റ പരിശോധിക്കാനുള്ള കാരണമാണ്; അവ നീക്കം ചെയ്യാനുള്ള യാന്ത്രിക കാരണമല്ല.

ഇപ്പോൾ പരമാവധി ശരീരഭാരത്തിന്റെ വിതരണം കണക്കാക്കുക. ഇത് യഥാർത്ഥ നിരീക്ഷണങ്ങളിൽ നിന്ന് സാന്ദ്രത കണക്കാക്കുന്നു; നിലവിലുള്ള ഹിസ്റ്റോഗ്രാമിന്റെ ഉയരങ്ങൾ മിനുസപ്പെടുത്തുന്നില്ല:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![smooth bodymass line](../../../../translated_images/ml/density2.8e7647257060ff54.webp)

ഈ **ബാൻഡ്‌വിഡ്ത്ത്** മിനുസപ്പെടുത്തൽ നിയന്ത്രിക്കുന്നു. കുറഞ്ഞൊരു `bw_adjust` കൂടുതൽ പ്രാദേശിക വ്യതിയാനങ്ങൾ വ്യക്തമാക്കുന്നു; വലിയൊരു മൂല്യം കൂടുതൽ മിനുസപ്പെടുത്തുന്നു. രണ്ട് ക്രമീകരണങ്ങളിൽ ഒന്നും സ്വതവേ കൂടുതൽ കൃത്യമല്ല:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![less smooth bodymass line](../../../../translated_images/ml/density3.84ae27da82f31e6b.webp)

✅ ഈ തരത്തിലുള്ള പ്ലോട്ടിനുള്ള പാരാമീറ്ററുകൾക്കുറിച്ച് വായിച്ച് പരീക്ഷിക്കുക!

ജൈവക്രമം അനുസരിച്ചുള്ള ശരീരഭാര വിതരണങ്ങൾ താരതമ്യം ചെയ്യുക. ഉപയോഗിച്ച് `common_norm=False`, ഓരോ ഗ്രൂപ്പിന്റെയും വക്രരേഖയ്ക്ക് 1 വിസ്തീർണമുള്ളതിനാൽ, ഗ്രൂപ്പുകളുടെ വലുപ്പങ്ങളേക്കാൾ അവയുടെ ആകൃതികളാണ് താരതമ്യം ചെയ്യുന്നത്. ഓരോ വക്രരേഖയ്ക്കും പിന്തുണയാകുന്ന ഡാറ്റയുടെ അളവ് കാണിക്കാൻ പ്ലോട്ടിനരികിൽ ഒരു എണ്ണപ്പട്ടികയും സൂക്ഷിക്കുക:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![bodymass per order](../../../../translated_images/ml/density4.e9d6c033f15c500f.webp)

നിങ്ങൾക്ക് രണ്ട് വേരിയബിളുകളെയും താരതമ്യം ചെയ്യാം. ഒരു കേർണൽ ഡെൻസിറ്റി എസ്റ്റിമേറ്റ് (KDE) മതിയായ വ്യതിയാനമുള്ള നിരീക്ഷണങ്ങൾ ആവശ്യമാണ്. എല്ലാ സ്പീഷീസുകളെയും പോയിന്റുകളായി നിലനിർത്തുക, എന്നാൽ കുറഞ്ഞത് അഞ്ച് നിരീക്ഷണങ്ങളും സിംഗുലർ അല്ലാത്ത കോവേരിയൻസുമുള്ള ഗ്രൂപ്പുകൾക്ക് മാത്രമായി സാന്ദ്രത കണക്കാക്കുക (രണ്ട് ദിശകളിലുമുള്ള വ്യതിയാനം). ഈ അധ്യാപനപരമായ മുൻകരുതൽ സ്ഥിതിവിവരശാസ്ത്രപരമായ വിശ്വാസ്യത ഉറപ്പുനൽകുന്നില്ല.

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

![multiple densities, superimposed](../../../../translated_images/ml/multi.56548caa9eae8d0f.webp)

വിശ്വസനീയമല്ലാത്ത സാന്ദ്രതാ കോൺടൂറുകളായല്ല, മൂന്ന് ദുർബലാവസ്ഥയിലുള്ള നിരീക്ഷണങ്ങളും ഒരു വംശനാശഭീഷണിയിലുള്ള നിരീക്ഷണവും ബിന്ദുക്കളായി തുടർന്നും കാണപ്പെടുന്നു. അതിനെ വ്യാഖ്യാനിക്കുന്നതിന് മുമ്പ്, കൂടുതൽ വലിയൊരു സാമ്പിൾ ഈ പ്രത്യക്ഷമായ കൂട്ടത്തെ പിന്തുണയ്ക്കുമോ എന്ന് പരിശോധിക്കുക.

## 🚀 ചലഞ്ച്

മറ്റൊരു മേഖലയിലെ ഹിസ്റ്റോഗ്രാമുകളുടെ ഉദാഹരണങ്ങൾ കണ്ടെത്തുക. ഏത് അളവാണ് ഗ്രാഫിൽ കാണിച്ചിരിക്കുന്നത്, ഓരോ ബിന്നും എന്താണ് എണ്ണുന്നത്, ബിന്നിന്റെ വീതി വ്യാഖ്യാനത്തെ എങ്ങനെ സ്വാധീനിക്കുന്നു? കൂടുതൽ സങ്കീർണ്ണമായ ചാർട്ട് സ്വതവേ കൂടുതൽ പ്രയോജനകരമാകണമെന്നില്ല.

## [പാഠം ശേഷമുള്ള ക്വിസ്](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## അവലോകനം & സ്വയം പഠനം

ഈ പാഠത്തിൽ, Matplotlib ഉപയോഗിച്ച് പ്രവർത്തിക്കുകയും Seaborn ഉപയോഗിച്ച് കൂടുതൽ സങ്കീർണ്ണമായ ചാർട്ടുകൾ കാണിക്കുകയും ചെയ്തു. Seaborn-ലെ `kdeplot` എന്ന "ഒറ്റ അല്ലെങ്കിൽ കൂടുതൽ ഡൈമെൻഷനുകളിൽ തുടർച്ചയായ പ്രൊബബിലിറ്റി ഡെൻസിറ്റി വളവ്" എന്നതിനെക്കുറിച്ച് കുറച്ച് ഗവേഷണം ചെയ്യുക. [ഡോക്യുമെന്റേഷൻ](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) വായിച്ച് അതിന്റെ പ്രവർത്തനം മനസ്സിലാക്കുക.

## അസൈൻമെന്റ്

[നിങ്ങളുടെ കഴിവുകൾ പ്രയോഗിക്കുക](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->