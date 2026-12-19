# Vizualizácia rozdelení

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizácia rozdelení – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V predchádzajúcej lekcii ste skúmali podozrivé hodnoty rozpätia krídel a porovnávali kategórie vtákov podľa dĺžky. Tu preskúmate, ako sú merania rozdelené medzi uvedené druhy. Podozrivá hodnota si zaslúži preskúmanie; odľahlá hodnota však automaticky neznamená chybu.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Preskúmajte súbor údajov o vtákoch

Ďalším spôsobom, ako preniknúť do údajov, je preskúmať ich rozdelenie, teda spôsob, akým sú údaje usporiadané pozdĺž osi. Možno sa napríklad chcete dozvedieť, aké je v tomto súbore údajov všeobecné rozdelenie maximálneho rozpätia krídel alebo maximálnej telesnej hmotnosti vtákov z Minnesoty. 

Objavme niekoľko zaujímavostí o rozdelení údajov v tomto súbore údajov. V súbore _notebook.ipynb_ v koreňovom priečinku tejto lekcie importujte Pandas, Matplotlib a svoje údaje:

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


Vo všeobecnosti sa môžete rýchlo pozrieť na rozdelenie údajov pomocou bodového grafu, ako sme to urobili v predchádzajúcej lekcii:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maximálna dĺžka podľa radu](../../../../translated_images/sk/scatter-wb.9d98b0ed7f0388af.webp)

Každý bod predstavuje maximálnu dĺžku jedného druhu v centimetroch, zoskupenú podľa biologického radu. Ak chcete zistiť, koľko druhov spadá do jednotlivých rozsahov merania, použite histogram.

## Práca s histogramami

A **histogram** rozdeľuje číselné hodnoty do intervalov nazývaných **koše**, a potom spočíta pozorovania v každom intervale. Na rozdiel od stĺpcového grafu pomenovaných kategórií má jeho vodorovná os číselnú mierku. Tu `kind='hist'` vykresľuje histogram maximálnej telesnej hmotnosti; každý riadok predstavuje jeden druh, nie jedného vtáka.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![rozdelenie v celom súbore údajov](../../../../translated_images/sk/dist1-wb.0d0cac82e2974fbb.webp)

Väčšina uvedených druhov má maximálnu telesnú hmotnosť nižšiu ako 2 000 g. Skúste namiesto 10 použiť 30 košov, aby ste videli podrobnejšie rozdelenie. Voľba košov mení zobrazenie, nie podkladové pozorovania:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![rozdelenie v celom súbore údajov s väčším počtom košov](../../../../translated_images/sk/dist2-wb.2c0a7a3499b2fbf5.webp)

Celé rozdelenie je **zošikmené doprava**: väčšina pozorovaní je pri dolnom konci a smerom k vyšším hmotnostiam sa tiahne dlhý chvost. Ak chcete skúmať menšie druhy, vyberte podmnožinu, ale filter jasne opíšte, pretože nový graf už nebude predstavovať všetky druhy.

Vyberte druhy, ktorých maximálna telesná hmotnosť je väčšia ako 1 g a menšia ako 60 g, a použite 40 košov:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrovaný histogram](../../../../translated_images/sk/dist3-wb.64b88db7f9780200.webp)

✅ Ak sa chcete vrátiť k celému rozdeleniu, vykreslite `birds['MaxBodyMass']` namiesto `filteredBirds['MaxBodyMass']`. Výber stĺpca a filtrovanie riadkov sú dve odlišné operácie.

Histogramu môžete vyskúšať pridať aj niekoľko pekných úprav farieb a popisov:

A **2D histogram** rozdeľuje dve číselné osi na obdĺžnikové koše. Farba každého obdĺžnika znázorňuje počet pozorovaní spadajúcich do príslušnej dvojice rozsahov. Porovnajte maximálnu telesnú hmotnosť v gramoch s maximálnou dĺžkou v centimetroch:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Farebná škála uvádza počty druhov, nie silu korelácie. Pozrite sa, kde sa pozorovania zoskupujú, a potom overte, či zdanlivý vzťah pretrváva aj pri rôznych voľbách košov.

![2D graf](../../../../translated_images/sk/2D-wb.ae22fdd33936507a.webp)

Histogramy štandardne dobre fungujú pri číselných údajoch. Čo ak potrebujete zobraziť rozdelenia podľa textových údajov? 

## Preskúmajte rozdelenia v súbore údajov pomocou textových údajov 

Tento súbor údajov obsahuje aj užitočné informácie o kategórii vtákov, ich rode, druhu a čeľadi, ako aj o ich stave ochrany. Pozrime sa bližšie na tieto informácie o ochrane. Aké je rozdelenie vtákov podľa ich stavu ochrany?

> ✅ V súbore údajov sa na opis stavu ochrany používa niekoľko skratiek. Tieto skratky pochádzajú zo zoznamu organizácie [Červený zoznam kategórií IUCN](https://www.iucnredlist.org/), ktorá eviduje stav druhov.
> 
> - CR: kriticky ohrozený
> - EN: ohrozený
> - EX: vyhynutý
> - LC: málo dotknutý
> - NT: takmer ohrozený
> - VU: zraniteľný

Zoskupte minimálne rozpätia krídel podľa stavu ochrany. Pre každú skupinu použite rovnaké hranice košov, aby sa dali počty porovnávať. Tu **skladáme na seba** počty: celková výška predstavuje počet všetkých druhov v danom koši. Naproti tomu **prekryvný graf**, kreslí priehľadné stĺpce jeden na druhý bez sčítania ich výšok. Os y vyjadruje počet, nie rozpätie krídel ani hmotnosť.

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

![rozpätie krídel a súhrn údajov o stave ochrany](../../../../translated_images/sk/histogram-conservation-wb.3c40450eb072c14d.webp)

Filtrovaná vzorka obsahuje 179 druhov LC, 10 NT, 3 VU a 1 EN; pri EX a CR nie sú žiadne pozorovania. Surové počty preto odrážajú najmä skupinu LC, nie dôkaz, že rozpätie krídel predpovedá stav ochrany. Pred vyvodením záverov porovnajte podiely alebo použite iné filtre. Historická ilustrácia vyššie predchádza verzii so spoločnými hranicami košov a skladanými stĺpcami; aktuálny graf by mal mať popisy a počty uvedené v kóde.

## Grafy hustoty

Odhad **jadrovej hustoty ((KDE))** zobrazuje vyhladený odhad číselného rozdelenia. Jeho zvislá os predstavuje hustotu pravdepodobnosti, nie počet: plocha pod normalizovanou krivkou je 1. Nesúvisí to s hustotou populácie vtákov, na ktorej výpočet by boli potrebné počty jednotlivých vtákov na jednotku plochy.

Ak chcete pracovať s grafmi hustoty, oboznámte sa s novou knižnicou na vykresľovanie grafov, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Načítajte Seaborn a vyskúšajte jednoduchý graf hustoty:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Graf hustoty](../../../../translated_images/sk/density1.8801043bd4af2567.webp)

Krivka sumarizuje tie isté hodnoty minimálneho rozpätia krídel ako histogram, ale jej výška sa nedá priamo porovnávať s výškou stĺpca vyjadrujúceho počet. Ako vysvetľuje [dokumentácia Seabornu](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , vyhladzovanie môže zakryť štruktúru alebo presahovať platné hranice. Nezvyčajné pozorovania sú dôvodom na preskúmanie údajov, nie na ich automatické odstránenie.

Teraz odhadnite rozdelenie maximálnej telesnej hmotnosti. Hustota sa odhaduje z pôvodných pozorovaní; nevyhladzujú sa tým výšky existujúceho histogramu:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![vyhladená krivka telesnej hmotnosti](../../../../translated_images/sk/density2.8e7647257060ff54.webp)

Parameter **šírka pásma** riadi vyhladzovanie. Menšia hodnota `bw_adjust` odhaľuje viac lokálnych odchýlok; väčšia hodnota vyhladzuje viac. Ani jedno nastavenie nie je automaticky presnejšie:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![menej vyhladená krivka telesnej hmotnosti](../../../../translated_images/sk/density3.84ae27da82f31e6b.webp)

✅ Prečítajte si o dostupných parametroch tohto typu grafu a experimentujte!

Porovnajte rozdelenia telesnej hmotnosti podľa biologického radu. Pri použití `common_norm=False`, má krivka každej skupiny plochu 1, takže porovnávate tvary, nie veľkosti skupín. Vedľa grafu ponechajte tabuľku počtov, ktorá ukáže, koľko údajov podporuje každú krivku:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![telesná hmotnosť podľa radu](../../../../translated_images/sk/density4.e9d6c033f15c500f.webp)

Môžete porovnať aj dve premenné. Odhad jadrovej hustoty ((KDE)) vyžaduje dostatočný počet variabilných pozorovaní. Ponechajte všetky druhy ako body, ale hustotu odhadujte len pre skupiny s aspoň piatimi pozorovaniami a nesingulárnou kovariančnou maticou (s variabilitou v oboch smeroch). Toto výučbové pravidlo nezaručuje štatistickú spoľahlivosť.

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

![viac prekrytých hustôt](../../../../translated_images/sk/multi.56548caa9eae8d0f.webp)

Tri pozorovania zraniteľných druhov a jediné pozorovanie ohrozeného druhu zostávajú zobrazené ako body, nie ako nespoľahlivé vrstevnice hustoty. Pred interpretáciou zdanlivého zoskupenia preskúmajte, či by ho podporila väčšia vzorka.

## 🚀 Výzva

Nájdite príklady histogramov používaných v inom odbore. Aká veličina je zobrazená, čo počíta každý kôš a ako šírka koša ovplyvňuje interpretáciu? Zložitejší graf nie je automaticky užitočnejší.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Zopakujte si učivo a samostatne študujte

V tejto lekcii ste použili Matplotlib a začali pracovať so Seabornom, aby ste vytvárali prepracovanejšie grafy. Zistite viac o `kdeplot` v Seaborne, teda o „krivke spojitej hustoty pravdepodobnosti v jednej alebo viacerých dimenziách“. Prečítajte si [dokumentáciu](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) a zistite, ako funguje.

## Zadanie

[Uplatnite svoje zručnosti](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->