# Duomenų pasiskirstymų vizualizavimas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Duomenų pasiskirstymų vizualizavimas – _Sketchnote autorė: [@nitya](https://twitter.com/nitya)_ |

Ankstesnėje pamokoje nagrinėjote įtartinas sparnų ilgio reikšmes ir lyginote paukščių kategorijas pagal ilgį. Čia išsiaiškinsite, kaip matavimai pasiskirstę tarp išvardytų rūšių. Įtartiną reikšmę verta ištirti, tačiau išskirtinė reikšmė nebūtinai yra klaida.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Susipažinkite su paukščių duomenų rinkiniu

Dar vienas būdas išsamiau nagrinėti duomenis – peržiūrėti jų pasiskirstymą, t. y. kaip duomenys išsidėstę pagal ašį. Pavyzdžiui, galbūt norite sužinoti, kaip šiame duomenų rinkinyje pasiskirstęs didžiausias Minesotos paukščių sparnų mojis arba didžiausia kūno masė. 

Išsiaiškinkime keletą faktų apie šio duomenų rinkinio duomenų pasiskirstymą. Pamokos aplanko šakniniame kataloge esančiame faile _notebook.ipynb_ importuokite Pandas, Matplotlib ir savo duomenis:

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


Paprastai duomenų pasiskirstymą galima greitai peržiūrėti naudojant sklaidos diagramą, kaip darėme ankstesnėje pamokoje:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![didžiausias ilgis pagal būrį](../../../../translated_images/lt/scatter-wb.9d98b0ed7f0388af.webp)

Kiekvienas taškas žymi vienos rūšies didžiausią ilgį centimetrais, sugrupuotą pagal biologinį būrį. Norėdami pamatyti, kiek rūšių patenka į kiekvieną matavimo intervalą, naudokite histogramą.

## Darbas su histogramomis

A **histograma** padalija skaitines reikšmes į intervalus, vadinamus **stulpeliais**, ir suskaičiuoja kiekvieno intervalo stebėjimus. Skirtingai nei kategorijų stulpelinėje diagramoje, kurios kategorijos įvardytos, horizontaliojoje ašyje naudojama skaitinė skalė. Čia `kind='hist'` braižo didžiausios kūno masės histogramą; kiekvienoje eilutėje skaičiuojama viena rūšis, o ne vienas atskiras paukštis.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![visas duomenų rinkinys](../../../../translated_images/lt/dist1-wb.0d0cac82e2974fbb.webp)

Daugumos išvardytų rūšių didžiausia kūno masė nesiekia 2 000 g. Pabandykite naudoti 30 stulpelių vietoj 10, kad pamatytumėte daugiau detalių. Pasirinkti stulpeliai keičia vaizdą, bet ne pradinius stebėjimus:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![viso duomenų rinkinio pasiskirstymas su didesniu stulpelių parametru](../../../../translated_images/lt/dist2-wb.2c0a7a3499b2fbf5.webp)

Visas pasiskirstymas yra **pasviręs į dešinę**: dauguma stebėjimų yra arčiau mažesnių reikšmių, o link didesnės masės driekiasi ilga uodega. Norėdami ištirti mažesnes rūšis, pasirinkite jų poaibį, tačiau aiškiai aprašykite filtrą, nes naujoji diagrama nebeatspindės visų rūšių.

Pasirinkite rūšis, kurių didžiausia kūno masė yra didesnė nei 1 g ir mažesnė nei 60 g, ir naudokite 40 stulpelių:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtruotų duomenų histograma](../../../../translated_images/lt/dist3-wb.64b88db7f9780200.webp)

✅ Norėdami grįžti prie viso pasiskirstymo, braižykite `birds['MaxBodyMass']` vietoj `filteredBirds['MaxBodyMass']`. Stulpelio pasirinkimas ir eilučių filtravimas yra skirtingos operacijos.

Histogramą taip pat galite patobulinti spalvomis ir žymomis:

Dvimatė **histograma** padalija dvi skaitines ašis į stačiakampius stulpelius. Kiekvieno stačiakampio spalva parodo, kiek stebėjimų patenka į atitinkamą intervalų porą. Palyginkite didžiausią kūno masę gramais su didžiausiu ilgiu centimetrais:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Spalvų skalė rodo rūšių skaičių, o ne koreliacijos stiprumą. Peržiūrėkite, kur telkiasi stebėjimai, tada patikrinkite, ar tariamas ryšys išlieka pakeitus stulpelių skaičių.

![2D diagrama](../../../../translated_images/lt/2D-wb.ae22fdd33936507a.webp)

Skaitiniams duomenims histogramos paprastai tinka. O ką daryti, jei pasiskirstymus norite pamatyti pagal tekstinius duomenis? 

## Išnagrinėkite tekstinių duomenų pasiskirstymus 

Šiame duomenų rinkinyje taip pat pateikiama informacija apie paukščių kategoriją, gentį, rūšį ir šeimą, taip pat apie jų apsaugos būklę. Panagrinėkime šią informaciją apie apsaugą. Kaip paukščiai pasiskirstę pagal apsaugos būklę?

> ✅ Duomenų rinkinyje apsaugos būklei apibūdinti vartojamos kelios santrumpos. Jos paimtos iš organizacijos [IUCN raudonosios knygos kategorijos](https://www.iucnredlist.org/), kuri registruoja rūšių būklę.
> 
> - CR: ypač didelis pavojus išnykti
> - EN: nykstanti
> - EX: išnykusi
> - LC: nekelianti susirūpinimo
> - NT: arti grėsmės
> - VU: pažeidžiama

Sugrupuokite mažiausią sparnų mojį pagal apsaugos būklę. Visoms grupėms naudokite tas pačias stulpelių ribas, kad skaičius būtų galima palyginti. Čia mes **sukrauname** skaičius: bendras stulpelio aukštis rodo visas rūšis tame intervale. O **perdengtoje diagramoje**, priešingai, skaidrūs stulpeliai uždedami vienas ant kito, jų aukščių nesudedant. Y ašis rodo skaičių, o ne sparnų mojį ar masę.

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

![sparnų mojis ir apsaugos būklės palyginimas](../../../../translated_images/lt/histogram-conservation-wb.3c40450eb072c14d.webp)

Filtruotoje imtyje yra 179 LC, 10 NT, 3 VU ir 1 EN rūšis; EX ir CR stebėjimų nėra. Todėl neapdorotus skaičius daugiausia lemia LC grupė, o ne įrodymai, kad sparnų mojis leidžia numatyti apsaugos būklę. Prieš darydami išvadą palyginkite proporcijas arba išbandykite kitus filtrus. Istorinė iliustracija aukščiau sukurta anksčiau nei bendrų stulpelių ribų ir sukrautų stulpelių versija; dabartinėje diagramoje turi būti kode nurodytos žymos ir skaičiai.

## Tankio diagramos

Branduolio **tankio įvertis (KDE)** pateikia glotnų skaitinio pasiskirstymo įvertį. Vertikalioji ašis rodo tikimybių tankį, o ne skaičių: normalizuotos kreivės plotas lygus 1. Tai nesusiję su paukščių populiacijos tankiu, kuriam apskaičiuoti reikėtų skaičiuoti atskirus paukščius ploto vienete.

Norėdami kurti tankio diagramas, susipažinkite su nauja braižymo biblioteka – [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Įkėlę Seaborn, išbandykite paprastą tankio diagramą:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Tankio diagrama](../../../../translated_images/lt/density1.8801043bd4af2567.webp)

Kreivė apibendrina tas pačias mažiausio sparnų mojio reikšmes kaip ir histograma, tačiau jos aukščio negalima tiesiogiai lyginti su stulpelio skaičiumi. Kaip aiškinama [Seaborn dokumentacijoje](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , glodinimas gali paslėpti struktūrą arba tęstis už galiojančių ribų. Neįprasti stebėjimai yra priežastis ištirti duomenis, o ne automatiškai juos pašalinti.

Dabar įvertinkite didžiausios kūno masės pasiskirstymą. Tankis čia įvertinamas pagal pradinius stebėjimus, o ne glodinant jau sudarytos histogramos stulpelių aukščius:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![glotnesnė kūno masės kreivė](../../../../translated_images/lt/density2.8e7647257060ff54.webp)

Parametras **glodinimo juostos plotis** valdo glodinimą. Mažesnė reikšmė `bw_adjust` atskleidžia daugiau vietinių svyravimų, o didesnė reikšmė glodina stipriau. Nė vienas nustatymas savaime nėra tikslesnis:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![mažiau glotni kūno masės kreivė](../../../../translated_images/lt/density3.84ae27da82f31e6b.webp)

✅ Perskaitykite apie šio tipo diagramai prieinamus parametrus ir eksperimentuokite!

Palyginkite kūno masės pasiskirstymus pagal biologinį būrį. Kai naudojama `common_norm=False`, kiekvienos grupės kreivės plotas lygus 1, todėl lyginate formas, o ne grupių dydžius. Šalia diagramos pateikite skaičių lentelę, kad būtų matyti, kiek duomenų pagrindžia kiekvieną kreivę:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![kūno masė pagal būrį](../../../../translated_images/lt/density4.e9d6c033f15c500f.webp)

Taip pat galite palyginti du kintamuosius. Branduolio tankio įverčiui (KDE) reikia pakankamai kintančių stebėjimų. Palikite visas rūšis kaip taškus, tačiau tankį įvertinkite tik toms grupėms, kuriose yra bent penki stebėjimai ir kovariacija nėra singuliari (abiem kryptimis kintančių reikšmių). Ši mokomoji apsauga negarantuoja statistinio patikimumo.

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

![kelios viena ant kitos uždėtos tankio diagramos](../../../../translated_images/lt/multi.56548caa9eae8d0f.webp)

Trys pažeidžiamos rūšys ir viena nykstanti rūšis lieka matomos kaip taškai, o ne nepatikimi tankio kontūrai. Prieš aiškindami tariamą grupavimą, išsiaiškinkite, ar didesnė imtis jį patvirtintų.

## 🚀 Iššūkis

Raskite kitose srityse naudojamų histogramų pavyzdžių. Koks matavimas pavaizduotas, ką skaičiuoja kiekvienas stulpelis ir kaip stulpelio plotis veikia pasakojimą? Sudėtingesnė diagrama nebūtinai yra naudingesnė.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Apžvalga ir savarankiškas mokymasis

Šioje pamokoje naudojote Matplotlib ir pradėjote dirbti su Seaborn, kad galėtumėte kurti sudėtingesnes diagramas. Pasidomėkite `kdeplot` Seaborn bibliotekoje esančiu „tolydžiu tikimybės tankio kreivės įverčiu vienoje ar keliose dimensijose“. Perskaitykite [dokumentaciją](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ir sužinokite, kaip jis veikia.

## Užduotis

[Pritaikykite savo įgūdžius](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->