# Vizualizacija porazdelitev

|![ Sketchnote: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizacija porazdelitev – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

V prejšnji lekciji ste raziskali sumljive vrednosti razpona kril in primerjali kategorije ptic glede na dolžino. Tukaj boste raziskali porazdelitev meritev pri navedenih vrstah. Sumljivo vrednost je vredno raziskati; osamelec ni samodejno napaka.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Raziščite nabor podatkov o pticah

Podatke lahko podrobneje raziščete tudi tako, da si ogledate njihovo porazdelitev oziroma to, kako so razporejeni vzdolž osi. Morda bi na primer želeli spoznati splošno porazdelitev največjega razpona kril ali največje telesne mase ptic v Minnesoti v tem naboru podatkov. 

Odkrijmo nekaj dejstev o porazdelitvah podatkov v tem naboru podatkov. V datoteki _notebook.ipynb_ v korenski mapi te lekcije uvozite Pandas, Matplotlib in svoje podatke:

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


Na splošno si lahko hitro ogledate porazdelitev podatkov z uporabo raztresenega grafikona, kot smo to storili v prejšnji lekciji:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![največja dolžina po redu](../../../../translated_images/sl/scatter-wb.9d98b0ed7f0388af.webp)

Vsaka točka predstavlja največjo dolžino ene vrste v centimetrih, razvrščeno po biološkem redu. Če želite videti, koliko vrst spada v posamezni razpon meritve, uporabite histogram.

## Delo s histogrami

A **histogram** razdeli številske vrednosti na intervale, imenovane **razredi**, in nato prešteje opazovanja v vsakem intervalu. Za razliko od stolpčnega grafikona z imenovanimi kategorijami njegova vodoravna os sledi številskemu merilu. Tukaj `kind='hist'` prikaže histogram največje telesne mase; vsaka vrstica šteje eno vrsto, ne ene posamezne ptice.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![porazdelitev v celotnem naboru podatkov](../../../../translated_images/sl/dist1-wb.0d0cac82e2974fbb.webp)

Večina navedenih vrst ima največjo telesno maso manjšo od 2.000 g. Za podrobnejši prikaz poskusite namesto 10 uporabiti 30 razredov. Izbira razredov spremeni prikaz, ne pa osnovnih opazovanj:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![porazdelitev v celotnem naboru podatkov z večjimi razredi](../../../../translated_images/sl/dist2-wb.2c0a7a3499b2fbf5.webp)

Celotna porazdelitev je **asimetrična v desno**: večina opazovanj je blizu spodnjega konca, z dolgim repom proti večjim masam. Če želite preučiti manjše vrste, izberite podmnožico, vendar jasno opišite filter, saj novi grafikon ne predstavlja več vseh vrst.

Izberite vrste z največjo telesno maso nad 1 g in pod 60 g ter uporabite 40 razredov:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrirani histogram](../../../../translated_images/sl/dist3-wb.64b88db7f9780200.webp)

✅ Če se želite vrniti na celotno porazdelitev, namesto `birds['MaxBodyMass']` uporabite `filteredBirds['MaxBodyMass']`. Izbira stolpca in filtriranje vrstic sta različni operaciji.

Histogramu lahko poskusite dodati tudi nekaj lepih barvnih in označevalnih izboljšav:

2D **histogram** razdeli dve številski osi na pravokotne razrede. Barva vsakega pravokotnika prikazuje število opazovanj, ki spadajo v ta par razponov. Primerjajte največjo telesno maso v gramih z največjo dolžino v centimetrih:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Barvna lestvica prikazuje število vrst, ne pa moči korelacije. Preverite, kje se opazovanja kopičijo, nato pa preverite, ali se navidezna povezava ohrani pri različnih izbirah razredov.

![2D-grafikon](../../../../translated_images/sl/2D-wb.ae22fdd33936507a.webp)

Histogrami se privzeto dobro obnesejo pri številskih podatkih. Kaj pa, če želite prikazati porazdelitve glede na besedilne podatke? 

## Raziščite porazdelitve besedilnih podatkov v naboru 

Ta nabor podatkov vsebuje tudi koristne informacije o kategoriji ptic, njihovem rodu, vrsti in družini ter o njihovem statusu ohranjenosti. Podrobneje raziščimo te podatke o ohranjenosti. Kakšna je porazdelitev ptic glede na njihov status ohranjenosti?

> ✅ V naboru podatkov je za opis statusa ohranjenosti uporabljenih več kratic. Te kratice izvirajo iz [kategorij Rdečega seznama IUCN](https://www.iucnredlist.org/), organizacije, ki evidentira status vrst.
> 
> - CR: kritično ogrožena
> - EN: ogrožena
> - EX: izumrla
> - LC: najmanj zaskrbljujoča
> - NT: skoraj ogrožena
> - VU: ranljiva

Številske vrednosti najmanjšega razpona kril razvrstite po statusu ohranjenosti. Za vse skupine uporabite enake meje razredov, da bodo števila primerljiva. Tukaj števila **zlagamo** : skupna višina prikazuje število vseh vrst v posameznem razredu. Nasprotno pa **prekrivni prikaz**, riše prosojne stolpce enega na drugega, ne da bi se njihove višine seštevale. Os y prikazuje število, ne razpona kril ali mase.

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

![združena razpona kril in statusi ohranjenosti](../../../../translated_images/sl/histogram-conservation-wb.3c40450eb072c14d.webp)

Filtrirani vzorec vsebuje 179 vrst LC, 10 vrst NT, 3 vrste VU in 1 vrsto EN; pri EX in CR ni opazovanj. Surova števila zato večinoma odražajo skupino LC in ne dokazujejo, da razpon kril napoveduje status ohranjenosti. Preden podate trditev, primerjajte deleže ali uporabite druge filtre. Zgodovinska ilustracija zgoraj je nastala pred različico z enakimi mejami razredov in zloženimi stolpci; trenutni grafikon mora imeti oznake in števila, določena v kodi.

## Grafikoni gostote

Ocena **gostote jedra ((KDE))** prikaže gladko oceno številske porazdelitve. Navpična os prikazuje verjetnostno gostoto, ne števila: ploščina pod normalizirano krivuljo je 1. To ni povezano z gostoto populacije ptic, za katero bi potrebovali število posameznih ptic na enoto površine.

Za delo z grafikoni gostote se seznanite z novo knjižnico za izris grafikonov, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Naložite Seaborn in preizkusite osnovni grafikon gostote:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![grafikon gostote](../../../../translated_images/sl/density1.8801043bd4af2567.webp)

Krivulja povzema iste vrednosti najmanjšega razpona kril kot histogram, vendar njene višine ni mogoče neposredno primerjati z višino stolpca, ki prikazuje število. Kot pojasnjuje dokumentacija [Seaborna](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , lahko glajenje skrije strukturo ali sega prek veljavnih meja. Nenavadna opazovanja so razlog za raziskovanje podatkov, ne pa samodejno za njihovo odstranitev.

Zdaj ocenite porazdelitev največje telesne mase. Gostota je ocenjena iz izvirnih opazovanj; ne gre za glajenje višin že obstoječega histograma:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![zglajena krivulja telesne mase](../../../../translated_images/sl/density2.8e7647257060ff54.webp)

Parameter **širina pasu** določa glajenje. Manjša vrednost `bw_adjust` razkrije več lokalnih variacij, večja pa bolj zgladi krivuljo. Nobena nastavitev ni samodejno natančnejša:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![manj zglajena krivulja telesne mase](../../../../translated_images/sl/density3.84ae27da82f31e6b.webp)

✅ Preberite o parametrih, ki so na voljo za to vrsto grafikona, in preizkusite!

Primerjajte porazdelitve telesne mase po biološkem redu. Ker ima krivulja vsake skupine s `common_norm=False`površino 1, primerjate oblike in ne velikosti skupin. Ob grafikonu imejte še tabelo s številom opazovanj, da bo razvidno, koliko podatkov podpira posamezno krivuljo:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![telesna masa po redu](../../../../translated_images/sl/density4.e9d6c033f15c500f.webp)

Primerjate lahko tudi dve spremenljivki. Ocena gostote jedra ((KDE)) zahteva dovolj raznolikih opazovanj. Vse vrste ohranite kot točke, gostoto pa ocenite samo za skupine z vsaj petimi opazovanji in nesingularno kovariančno matriko, ki kaže (variacije v obeh smereh). Ta varovalni pogoj za učenje ne zagotavlja statistične zanesljivosti.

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

![več prekrivajočih se krivulj gostote](../../../../translated_images/sl/multi.56548caa9eae8d0f.webp)

Tri opazovanja ranljivih vrst in eno opazovanje ogrožene vrste ostanejo vidna kot točke, ne pa kot nezanesljive konture gostote. Preden razložite navidezno združevanje, raziščite, ali bi večji vzorec to ugotovitev podprl.

## 🚀 Izziv

Poiščite primere uporabe histogramov na drugem področju. Katera meritev je prikazana, kaj šteje posamezni razred in kako širina razreda vpliva na zgodbo? Zapletenejši grafikon ni samodejno uporabnejši.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ponovitev in samostojni študij

V tej lekciji ste uporabili Matplotlib in začeli delati s Seabornom za prikaz zahtevnejših grafikonov. Raziščite `kdeplot` v Seabornu, »krivuljo zvezne verjetnostne gostote v eni ali več dimenzijah«. Preberite [dokumentacijo](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) in spoznajte, kako deluje.

## Naloga

[Uporabite svoje znanje](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->