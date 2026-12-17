# ការបង្ហាញចែកចាយទិន្នន័យ

|![ ស្កេតឈូកដោយ [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/km/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| ការបង្ហាញចែកចាយទិន្នន័យ - _ស្កេតឈូកដោយ [@nitya](https://twitter.com/nitya)_ |

ក្នុងមេរៀនមុន អ្នកបានពិនិត្យតម្លៃប្រវែងស្លាបដែលគួរឱ្យសង្ស័យ និងប្រៀបធៀបប្រភេទបក្សីតាមប្រវែង។ នៅទីនេះ អ្នកនឹងស្វែងយល់ថា រង្វាស់ទាំងឡាយត្រូវបានចែកចាយយ៉ាងដូចម្តេចនៅទូទាំងប្រភេទសត្វដែលបានរាយបញ្ជី។ តម្លៃដែលគួរឱ្យសង្ស័យគួរត្រូវបានពិនិត្យស្រាវជ្រាវ ប៉ុន្តែតម្លៃខុសពីគេមិនមែនជាកំហុសដោយស្វ័យប្រវត្តិទេ។

## [សំណួរលំហាត់មុនវគ្គសិក្សា](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## ស្រាវជ្រាវសំណុំទិន្នន័យបក្សី

វិធីមួយផ្សេងទៀតក្នុងការចូលទៅក្នុងទិន្នន័យគឺដោយមើលការចែកចាយរបស់វា ឬរបៀបដែលទិន្នន័យត្រូវបានរៀបចំតាមអ័ក្សមួយ។ ប្រហែលជាអ្នកចង់រៀនអំពីការចែកចាយទូទៅ សម្រាប់សំណុំទិន្នន័យនេះ អំពីកម្រិតអតិបរមានៃបណ្តោយ​ស្លាប ឬ massas សារពាង្គកាយអតិបរមាសម្រាប់បក្សីនៅ Minnesota។

យើងត្រូវស្វែងយល់ពីព័ត៌មានខ្លះក៏អំពីការចែកចាយទិន្នន័យក្នុងសំណុំទិន្នន័យនេះ។ នៅក្នុងឯកសារ _notebook.ipynb_ នៅដើមថតមេរៀននេះ សូមនាំចូល Pandas, Matplotlib និងទិន្នន័យរបស់អ្នក៖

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


ដោយទូទៅ អ្នកអាចមើលឲ្យឆាប់រហ័សពីរបៀបដែលទិន្នន័យត្រូវបានចែកចាយ ដោយប្រើរចនាប័ទ្ម scatter plot ដូចដែលយើងបានធ្វើក្នុងមេរៀនមុន៖

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![max length per order](../../../../translated_images/km/scatter-wb.9d98b0ed7f0388af.webp)

ចំណុចនីមួយៗតំណាងឱ្យប្រវែងអតិបរមារបស់ប្រភេទសត្វមួយ គិតជាសង់ទីម៉ែត្រ និងត្រូវបានដាក់ជាក្រុមតាមលំដាប់ជីវសាស្ត្រ។ ដើម្បីមើលថាមានប្រភេទសត្វប៉ុន្មានស្ថិតក្នុងចន្លោះនីមួយៗនៃការវាស់វែង សូមប្រើអ៊ីស្តូក្រាម។

## ការដំណើរការជាមួយ histograms

មួយ **អ៊ីស្តូក្រាម** បែងចែកតម្លៃជាលេខទៅជាចន្លោះដែលហៅថា **ថ្នាក់**, បន្ទាប់មករាប់ចំនួនការសង្កេតក្នុងចន្លោះនីមួយៗ។ ខុសពីគំនូសតាងសសរនៃប្រភេទដែលមានឈ្មោះ អ័ក្សផ្ដេករបស់វាប្រើមាត្រដ្ឋានលេខ។ នៅទីនេះ, `kind='hist'` គូសអ៊ីស្តូក្រាមនៃម៉ាសរាងកាយអតិបរមា; ជួរនីមួយៗរាប់ប្រភេទសត្វមួយ មិនមែនសត្វស្លាបមួយក្បាលទេ។

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset](../../../../translated_images/km/dist1-wb.0d0cac82e2974fbb.webp)

ប្រភេទសត្វភាគច្រើនដែលបានរាយបញ្ជីមានម៉ាសរាងកាយអតិបរមាក្រោម 2,000 g។ សាកល្បងប្រើចន្លោះ 30 ជំនួសឱ្យ 10 ដើម្បីមើលព័ត៌មានលម្អិតកាន់តែច្បាស់។ ការជ្រើសរើសចន្លោះផ្លាស់ប្តូរការបង្ហាញប៉ុណ្ណោះ មិនផ្លាស់ប្តូរការសង្កេតដើមទេ៖

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset with larger bins param](../../../../translated_images/km/dist2-wb.2c0a7a3499b2fbf5.webp)

ការចែកចាយទាំងមូលគឺ **លំអៀងទៅខាងស្តាំ**: ការសង្កេតភាគច្រើនស្ថិតនៅជិតចុងតម្លៃទាប ដោយមានកន្ទុយវែងឆ្ពោះទៅរកម៉ាសធំជាង។ ដើម្បីសិក្សាប្រភេទសត្វតូចៗ សូមជ្រើសរើសសំណុំរងមួយ—ប៉ុន្តែត្រូវពណ៌នាតម្រងឱ្យច្បាស់ ព្រោះគំនូសតាងថ្មីនេះលែងតំណាងឱ្យប្រភេទសត្វទាំងអស់ទៀតហើយ។

ជ្រើសរើសប្រភេទសត្វដែលមានម៉ាសរាងកាយអតិបរមាធំជាង 1 g និងតិចជាង 60 g ហើយប្រើចន្លោះចែកជា 40 ក្រុម:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtered histogram](../../../../translated_images/km/dist3-wb.64b88db7f9780200.webp)

✅ ដើម្បីត្រឡប់ទៅការចែកចាយទាំងមូលវិញ សូមគូសក្រាប `birds['MaxBodyMass']` ជំនួសឱ្យ `filteredBirds['MaxBodyMass']`. ការជ្រើសរើសជួរឈរ និងការត្រងជួរដេក គឺជាប្រតិបត្តិការខុសគ្នា។

histogram ផ្តល់នូវការពណ៌ និងស្លាកដែលស្អាតដើម្បីសាកល្បងផងដែរ៖

A **អ៊ីស្តូក្រាម 2D** បែងចែកអ័ក្សតម្លៃជាលេខពីរទៅជាប៊ីនរាងចតុកោណ។ ពណ៌របស់ចតុកោណនីមួយៗបង្ហាញពីចំនួនទិន្នន័យសង្កេតដែលស្ថិតក្នុងគូជួរតម្លៃនោះ។ ប្រៀបធៀបម៉ាសរាងកាយអតិបរមាគិតជាក្រាម ជាមួយនឹងប្រវែងអតិបរមាគិតជាសង់ទីម៉ែត្រ៖

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

របារពណ៌បង្ហាញចំនួនប្រភេទ មិនមែនកម្រិតខ្លាំងនៃទំនាក់ទំនងជាប់ទាក់ទងទេ។ ពិនិត្យមើលកន្លែងដែលការសង្កេតប្រមូលផ្តុំគ្នា បន្ទាប់មកពិនិត្យថាតើទំនាក់ទំនងដែលមើលទៅមានពិតប្រាកដនោះនៅតែបន្តឬអត់ នៅពេលជ្រើសរើសចំនួនប៊ីនផ្សេងៗគ្នា។

![2D plot](../../../../translated_images/km/2D-wb.ae22fdd33936507a.webp)

Histograms ដំណើរការល្អដោយលំនាំដើមសម្រាប់ទិន្នន័យជាតួចំនួន។ តើប្រសិនបើអ្នកចង់មើលការចែកចាយតាមព័ត៌មានអត្ថបទ?

## ស្រាវជ្រាវសំណុំទិន្នន័យសម្រាប់ការចែកចាយដោយប្រើទិន្នន័យអត្ថបទ

សំណុំទិន្នន័យនេះក៏មានព័ត៌មានល្អទាក់ទងនឹងប្រភេទបក្សី ហើយជាតិ (genus), ប្រភេទ (species), និងគ្រួសារ (family) រួមទាំងស្ថានភាពការការពារ។ យើងនឹងស្វែងយល់អំពីព័ត៌មានការការពារនេះ។ តើការចែកចាយបក្សីនៅតាមស្ថានភាពការការពាររបស់ពួកវាជាតម្លៃបែបណា?

> ✅ នៅក្នុងសំណុំទិន្នន័យនេះ មានអាក្រោមឡើងច្រើនដែលប្រើបញ្ជាក់ស្ថានភាពការការពារ។ អាក្រោមទាំងនេះមានមូលដ្ឋានមកពី [IUCN Red List Categories](https://www.iucnredlist.org/) ដែលជាស្ថាប័នដែលចំណាត់ថ្នាក់ស្ថានភាពប្រភេទសត្វ។
> 
> - CR: Endangered ដ៏វឹកវរ
> - EN: Endangered
> - EX: និស្ស័យ
> - LC: បញ្ហាទាបបំផុត
> - NT: សេសសល់ជិតក្រៃលែង
> - VU: អាចផ្ទុកការប៉ះពាល់

ចាត់ជាក្រុមតាមតម្លៃជាលេខនៃប្រវែងស្លាបអប្បបរមា ដោយផ្អែកលើស្ថានភាពអភិរក្ស។ ប្រើព្រំដែនចន្លោះថ្នាក់ដូចគ្នាសម្រាប់គ្រប់ក្រុម ដើម្បីឱ្យចំនួនអាចប្រៀបធៀបគ្នាបាន។ នៅទីនេះ យើង **ដាក់ជាជង់** ចំនួនរាប់៖ កម្ពស់សរុបបង្ហាញចំនួនប្រភេទសត្វទាំងអស់ក្នុងចន្លោះថ្នាក់នោះ។ ការបង្ហាញ **ត្រួតគ្នា**, ផ្ទុយទៅវិញ គូសបារដែលមានតម្លាភាពពីលើគ្នា ដោយមិនបូកកម្ពស់របស់វាចូលគ្នាទេ។ អ័ក្ស y បង្ហាញចំនួនរាប់ មិនមែនប្រវែងស្លាប ឬម៉ាសទេ។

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

![wingspan and conservation collation](../../../../translated_images/km/histogram-conservation-wb.3c40450eb072c14d.webp)

សំណាកដែលបានត្រងមានប្រភេទ LC ចំនួន 179 ប្រភេទ NT ចំនួន 10 ប្រភេទ VU ចំនួន 3 និងប្រភេទ EN ចំនួន 1; ប្រភេទ EX និង CR គ្មានការសង្កេតទេ។ ដូច្នេះ ចំនួនដើមភាគច្រើនឆ្លុះបញ្ចាំងពីក្រុម LC មិនមែនជាភស្តុតាងថា ស្លាបវែងប៉ុនណាអាចព្យាករណ៍ពីស្ថានភាពអភិរក្សបានទេ។ សូមប្រៀបធៀបសមាមាត្រ ឬប្រើតម្រងផ្សេងទៀត មុននឹងធ្វើការអះអាង។ រូបភាពបង្ហាញជាប្រវត្តិសាស្ត្រខាងលើត្រូវបានបង្កើតមុនកំណែដែលប្រើធុងរួម និងដាក់ជាជង់; គំនូសតាងបច្ចុប្បន្នរបស់អ្នកគួរតែមានស្លាក និងចំនួនដែលបានបញ្ជាក់ក្នុងកូដ។

## រាងផ្ទុកដង់ស៊ីត្តី (Density plots)

មួយ **ការប៉ាន់ប្រមាណដង់ស៊ីតេខឺណែល (KDE)** បង្ហាញការប៉ាន់ប្រមាណរលូននៃការចែកចាយតម្លៃជាលេខ។ អ័ក្សបញ្ឈររបស់វាតំណាងឱ្យដង់ស៊ីតេប្រូបាប៊ីលីតេ មិនមែនចំនួនរាប់ទេ៖ ផ្ទៃក្រោមខ្សែកោងដែលបានធ្វើឱ្យមានន័រម៉ាលមានតម្លៃ 1។ នេះមិនពាក់ព័ន្ធនឹងដង់ស៊ីតេប្រជាជនបក្សីទេ ដែលតម្រូវឱ្យរាប់ចំនួនបក្សីនីមួយៗក្នុងមួយឯកតាផ្ទៃ។

 ដើម្បីធ្វើការដំណើរការជាមួយរាងផ្ទុកដង់ស៊ីត្តី សូមស្គាល់បណ្ណាល័យគូសតារាងថ្មីមួយ គឺ [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html)។

 បន្ទាប់ពីនាំចូល Seaborn សូមសាកល្បងរាងផ្ទុកដង់ស៊ីត្តីមូលដ្ឋាន៖

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Density plot](../../../../translated_images/km/density1.8801043bd4af2567.webp)

ខ្សែកោងនេះសង្ខេបតម្លៃប្រវែងស្លាបអប្បបរមាដូចគ្នានឹងអ៊ីស្តូក្រាម ប៉ុន្តែកម្ពស់របស់វាមិនអាចប្រៀបធៀបដោយផ្ទាល់នឹងរបាររាប់ចំនួនបានទេ។ ដូចដែល [ឯកសារ Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ពន្យល់ ការធ្វើឱ្យខ្សែកោងរលូនអាចលាក់បាំងរចនាសម្ព័ន្ធ ឬលាតសន្ធឹងហួសពីដែនកំណត់ត្រឹមត្រូវ។ ការសង្កេតមិនធម្មតាជាហេតុផលមួយឱ្យស៊ើបអង្កេតទិន្នន័យ មិនមែនមានន័យថាត្រូវលុបវាចេញដោយស្វ័យប្រវត្តិនោះទេ។

ឥឡូវនេះ ប៉ាន់ប្រមាណការចែកចាយនៃម៉ាសរាងកាយអតិបរមា។ វាប៉ាន់ប្រមាណដង់ស៊ីតេពីការសង្កេតដើម ហើយមិនធ្វើឱ្យកម្ពស់របស់អ៊ីស្តូក្រាមដែលមានស្រាប់រលូនទេ៖

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![smooth bodymass line](../../../../translated_images/km/density2.8e7647257060ff54.webp)

ចំពោះ **កម្រិតបញ្ជូន** គ្រប់គ្រងការធ្វើឱ្យរលូន។ តម្លៃតូចជាង `bw_adjust` បង្ហាញភាពប្រែប្រួលក្នុងតំបន់បានច្រើនជាងមុន។ តម្លៃធំជាងធ្វើឱ្យរលូនជាងមុន។ ការកំណត់ទាំងពីរមិនមានមួយណាត្រឹមត្រូវជាងដោយស្វ័យប្រវត្តិទេ៖

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![less smooth bodymass line](../../../../translated_images/km/density3.84ae27da82f31e6b.webp)

✅ អានអំពីព៉ារ៉ាម៉ែត្រដែលមានសម្រាប់តារាងនេះ ហើយសាកល្បងប្រើ!

ប្រៀបធៀបការបែងចែកម៉ាសរាងកាយតាមលំដាប់ជីវសាស្ត្រ។ ដោយប្រើ `common_norm=False`, ខ្សែកោងរបស់ក្រុមនីមួយៗមានផ្ទៃក្រឡាស្មើនឹង 1 ដូច្នេះអ្នកប្រៀបធៀបរូបរាង ជាជាងទំហំក្រុម។ ដាក់តារាងចំនួននៅក្បែរគំនូស ដើម្បីបង្ហាញថាមានទិន្នន័យប៉ុន្មានគាំទ្រខ្សែកោងនីមួយៗ៖

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![bodymass per order](../../../../translated_images/km/density4.e9d6c033f15c500f.webp)

អ្នកក៏អាចប្រៀបធៀបអថេរពីរបានដែរ។ ការប៉ាន់ប្រមាណដង់ស៊ីតេខឺណែល (KDE) ត្រូវការការសង្កេតដែលមានភាពប្រែប្រួលគ្រប់គ្រាន់។ រក្សាទុកប្រភេទសត្វទាំងអស់ជាចំណុច ប៉ុន្តែប៉ាន់ប្រមាណដង់ស៊ីតេសម្រាប់តែក្រុមដែលមានការសង្កេតយ៉ាងតិចប្រាំ និងមាន covariance មិនឯកវចនៈ (មានភាពប្រែប្រួលតាមទិសទាំងពីរ)។ ការការពារសម្រាប់ការបង្រៀននេះ មិនមែនជាការធានាថាលទ្ធផលមានភាពជឿជាក់ផ្នែកស្ថិតិនោះទេ។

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

![multiple densities, superimposed](../../../../translated_images/km/multi.56548caa9eae8d0f.webp)

ការសង្កេតចំនួនបីប្រភេទងាយរងគ្រោះ និងការសង្កេតចំនួនមួយប្រភេទជិតផុតពូជ នៅតែបង្ហាញជាចំណុច មិនមែនជាខ្សែវណ្ឌវង្កដង់ស៊ីតេដែលមិនគួរឱ្យទុកចិត្តទេ។ សូមស្រាវជ្រាវថាតើគំរូទិន្នន័យដែលមានទំហំធំជាងនេះអាចគាំទ្រការប្រមូលផ្តុំដែលមើលឃើញនេះបានឬអត់ មុននឹងបកស្រាយវា។

## 🚀 챌린지

ស្វែងរកឧទាហរណ៍នៃអ៊ីស្តូក្រាមដែលប្រើក្នុងវិស័យផ្សេងទៀត។ តើការវាស់វែងអ្វីត្រូវបានបង្ហាញលើក្រាប តើប៊ីននីមួយៗរាប់អ្វី ហើយទទឹងប៊ីនប៉ះពាល់ដល់ការបកស្រាយយ៉ាងដូចម្តេច? ក្រាបដែលស្មុគស្មាញជាង មិនមែនមានន័យថាមានប្រយោជន៍ជាងដោយស្វ័យប្រវត្តិនោះទេ។

## [សំណួរលំហាត់បន្ទាប់វគ្គសិក្សា](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## បទបង្ហាញ និងការសិក្សាឯករាជ្យ

ក្នុងមេរៀននេះ អ្នកបានប្រើ Matplotlib ហើយចាប់ផ្តើមការងារជាមួយ Seaborn ដើម្បីបង្ហាញតារាងកាន់តែចំណុចខ្ពស់។ សូមស្រាវជ្រាវអំពី `kdeplot` នៅក្នុង Seaborn ដែលជារាងកាយផ្ទុកប្រហាក់ប្រហែលបន្តបន្ទាប់មួយក្នុងវិមាត្រមួយ ឬច្រើន។ អានតាម [ឯកសារ](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ដើម្បីយល់ពីរបៀបដំណើរការ។

## កិច្ចការស្រីប

[អនុវត្តជំនាញរបស់អ្នក](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->