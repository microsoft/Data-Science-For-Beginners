# Vizualizace rozdělení

|![ Sketchnote vytvořil [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizace rozdělení – _Sketchnote vytvořil [@nitya](https://twitter.com/nitya)_ |

V předchozí lekci jste zkoumali podezřelé hodnoty rozpětí křídel a porovnávali délky kategorií ptáků. Zde prozkoumáte rozložení měření u uvedených druhů. Podezřelá hodnota si zaslouží prověření; odlehlá hodnota nemusí být automaticky chybou.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Prozkoumejte dataset ptáků

Dalším způsobem, jak zkoumat data, je podívat se na jejich rozdělení, tedy na to, jak jsou data uspořádána podél osy. Možná byste například chtěli zjistit, jaké je v tomto datasetu obecné rozdělení maximálního rozpětí křídel nebo maximální tělesné hmotnosti ptáků v Minnesotě. 

Pojďme zjistit několik skutečností o rozdělení dat v tomto datasetu. V souboru _notebook.ipynb_ v kořenové složce této lekce importujte Pandas, Matplotlib a svá data:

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


Obecně lze rychle zjistit, jak jsou data rozložena, pomocí bodového grafu, jak jsme to udělali v předchozí lekci:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maximální délka podle řádu](../../../../translated_images/cs/scatter-wb.9d98b0ed7f0388af.webp)

Každý bod představuje maximální délku jednoho druhu v centimetrech, seskupeného podle biologického řádu. Chcete-li zjistit, kolik druhů spadá do jednotlivých rozsahů měření, použijte histogram.

## Práce s histogramy

Jeden **histogram** rozděluje číselné hodnoty do intervalů zvaných **binů**, a poté počítá pozorování v každém intervalu. Na rozdíl od sloupcového grafu pojmenovaných kategorií má jeho vodorovná osa číselnou stupnici. Zde `kind='hist'` vykresluje histogram maximální tělesné hmotnosti; každý řádek počítá jeden druh, nikoli jednoho jednotlivého ptáka.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![rozdělení v celém datasetu](../../../../translated_images/cs/dist1-wb.0d0cac82e2974fbb.webp)

Většina uvedených druhů má maximální tělesnou hmotnost nižší než 2 000 g. Zkuste místo 10 použít 30 binů, abyste viděli podrobnější rozložení. Volba binů mění zobrazení, nikoli původní pozorování:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![rozdělení v celém datasetu s větším počtem binů](../../../../translated_images/cs/dist2-wb.2c0a7a3499b2fbf5.webp)

Celé rozdělení je **pravostranně zešikmené**: většina pozorování se nachází u dolního konce, s dlouhým ocasem směrem k vyšším hmotnostem. Chcete-li zkoumat menší druhy, vyberte podmnožinu, ale filtr jasně popište, protože nový graf už nereprezentuje všechny druhy.

Vyberte druhy, jejichž maximální tělesná hmotnost je větší než 1 g a menší než 60 g, a použijte 40 binů:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrovaný histogram](../../../../translated_images/cs/dist3-wb.64b88db7f9780200.webp)

✅ Chcete-li se vrátit k úplnému rozdělení, vykreslete `birds['MaxBodyMass']` místo `filteredBirds['MaxBodyMass']`. Výběr sloupce a filtrování řádků jsou různé operace.

Histogram nabízí také několik pěkných vylepšení barev a popisků, která můžete vyzkoušet:

Dvourozměrný **histogram** rozděluje dvě číselné osy do obdélníkových binů. Barva každého obdélníku ukazuje, kolik pozorování spadá do dané dvojice rozsahů. Porovnejte maximální tělesnou hmotnost v gramech s maximální délkou v centimetrech:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Barevná škála udává počty druhů, nikoli sílu korelace. Prohlédněte si, kde se pozorování shlukují, a poté ověřte, zda zdánlivý vztah přetrvává i při různých volbách binů.

![2D graf](../../../../translated_images/cs/2D-wb.ae22fdd33936507a.webp)

Histogramy ve výchozím nastavení dobře fungují pro číselná data. Co když potřebujete zobrazit rozdělení podle textových dat? 

## Prozkoumejte rozdělení v datasetu pomocí textových dat 

Tento dataset obsahuje také užitečné informace o kategorii ptáka, jeho rodu, druhu a čeledi i o jeho stavu ochrany. Pojďme prozkoumat tyto informace o ochraně. Jaké je rozdělení ptáků podle jejich stavu ochrany?

> ✅ V datasetu se k popisu stavu ochrany používá několik zkratek. Tyto zkratky pocházejí z [kategorií Červeného seznamu IUCN](https://www.iucnredlist.org/), organizace, která eviduje stav druhů.
> 
> - CR: kriticky ohrožený
> - EN: ohrožený
> - EX: vyhynulý
> - LC: málo dotčený
> - NT: téměř ohrožený
> - VU: zranitelný

Seskupte číselné minimální rozpětí křídel podle stavu ochrany. Pro všechny skupiny použijte stejné hranice binů, aby byly počty srovnatelné. Zde počty **skládáme** : celková výška udává počet všech druhů v daném binu. Naproti tomu **překrytí**, vykreslí průhledné sloupce přes sebe, aniž by se jejich výšky sčítaly. Osa y udává počet, nikoli rozpětí křídel nebo hmotnost.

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

![seskupení rozpětí křídel a stavu ochrany](../../../../translated_images/cs/histogram-conservation-wb.3c40450eb072c14d.webp)

Ve filtrovaném vzorku je 179 druhů LC, 10 NT, 3 VU a 1 EN; u EX a CR nejsou žádná pozorování. Hrubé počty proto odrážejí především skupinu LC, nikoli důkaz, že rozpětí křídel předpovídá stav ochrany. Než učiníte závěr, porovnejte podíly nebo použijte jiné filtry. Historická ilustrace výše předchází verzi se sdílenými hranicemi binů a skládanými sloupci; váš aktuální graf by měl mít popisky a počty uvedené v kódu.

## Grafy hustoty

Odhad **jádrové hustoty (KDE)** vykresluje hladký odhad číselného rozdělení. Svislá osa udává hustotu pravděpodobnosti, nikoli počet: plocha pod normalizovanou křivkou je 1. To nesouvisí s hustotou populace ptáků, k jejímuž určení by byly potřeba počty jednotlivých ptáků na jednotku plochy.

Chcete-li pracovat s grafy hustoty, seznamte se s novou knihovnou pro vykreslování, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Načtěte Seaborn a zkuste jednoduchý graf hustoty:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Graf hustoty](../../../../translated_images/cs/density1.8801043bd4af2567.webp)

Křivka shrnuje stejné hodnoty minimálního rozpětí křídel jako histogram, její výška však není přímo srovnatelná s výškou sloupce udávajícího počet. Jak vysvětluje [dokumentace Seabornu](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , vyhlazování může zakrýt strukturu nebo přesahovat platné meze. Neobvyklá pozorování jsou důvodem k prozkoumání dat, nikoli důvodem k jejich automatickému odstranění.

Nyní odhadněte rozdělení maximální tělesné hmotnosti. Hustota se zde odhaduje z původních pozorování; nevyhlazují se výšky sloupců již existujícího histogramu:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![vyhlazená křivka tělesné hmotnosti](../../../../translated_images/cs/density2.8e7647257060ff54.webp)

Šířka **pásma** řídí míru vyhlazení. Menší `bw_adjust` hodnota odhalí více místních odchylek; větší hodnota více vyhlazuje. Ani jedno nastavení není automaticky přesnější:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![méně vyhlazená křivka tělesné hmotnosti](../../../../translated_images/cs/density3.84ae27da82f31e6b.webp)

✅ Přečtěte si o parametrech dostupných pro tento typ grafu a experimentujte!

Porovnejte rozdělení tělesné hmotnosti podle biologického řádu. Při použití `common_norm=False`má křivka každé skupiny plochu 1, takže porovnáváte tvary, nikoli velikosti skupin. Vedle grafu mějte tabulku počtů, která ukazuje, kolik dat podporuje každou křivku:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![tělesná hmotnost podle řádu](../../../../translated_images/cs/density4.e9d6c033f15c500f.webp)

Můžete také porovnat dvě proměnné. Odhad hustoty jádrovou funkcí (KDE) vyžaduje dostatek proměnlivých pozorování. Ponechte všechny druhy zobrazené jako body, ale hustotu odhadujte pouze pro skupiny s alespoň pěti pozorováními a nesingulární kovariancí (proměnlivost v obou směrech). Tato výuková podmínka nezaručuje statistickou spolehlivost.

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

![několik překrytých hustot](../../../../translated_images/cs/multi.56548caa9eae8d0f.webp)

Tři pozorování druhu VU a jediné pozorování druhu EN zůstávají zobrazeny jako body, nikoli jako nespolehlivé vrstevnice hustoty. Než budete zdánlivé seskupení interpretovat, zjistěte, zda by jej podpořil větší vzorek.

## 🚀 Výzva

Najděte příklady použití histogramů v jiném oboru. Jaká veličina je v grafu zobrazena, co počítá každý bin a jak šířka binu ovlivňuje interpretaci? Složitější graf nemusí být automaticky užitečnější.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Opakování a samostudium

V této lekci jste použili Matplotlib a začali pracovat se Seabornem, abyste vytvářeli propracovanější grafy. Prozkoumejte `kdeplot` v Seabornu pojem „křivka spojité hustoty pravděpodobnosti v jedné nebo více dimenzích“. Projděte si [dokumentaci](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) a zjistěte, jak funguje.

## Zadání

[Uplatněte své dovednosti](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->