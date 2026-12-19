# Vizualizacija distribucija

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizacija distribucija – _Sketchnote autora [@nitya](https://twitter.com/nitya)_ |

U prethodnoj ste lekciji istražili sumnjive vrijednosti raspona krila i usporedili duljine kategorija ptica. Ovdje ćete istražiti kako su mjerenja raspoređena među navedenim vrstama. Sumnjiva vrijednost zaslužuje istraživanje; izdvojena vrijednost nije automatski pogreška.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Istražite skup podataka o pticama

Podatke možemo detaljnije istražiti i promatranjem njihove distribucije, odnosno načina na koji su podaci raspoređeni duž osi. Možda biste, primjerice, željeli saznati opću distribuciju najvećeg raspona krila ili najveće tjelesne mase ptica iz Minnesote u ovom skupu podataka. 

Otkrijmo nekoliko činjenica o distribucijama podataka u ovom skupu podataka. U datoteci _notebook.ipynb_ u korijenskoj mapi ove lekcije uvezite Pandas, Matplotlib i svoje podatke:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Crnotrba zviždara | Dendrocygna autumnalis | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Žutosmeđa zviždara       | Dendrocygna bicolor    | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snježna guska                   | Anser caerulescens     | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossova guska                 | Anser rossii           | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Velika lisasta guska  | Anser albifrons        | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Općenito, način raspodjele podataka možete brzo promotriti pomoću dijagrama raspršenja, kao što smo učinili u prethodnoj lekciji:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![najveća duljina prema redu](../../../../translated_images/hr/scatter-wb.9d98b0ed7f0388af.webp)

Svaka točka predstavlja najveću duljinu jedne vrste, izraženu u centimetrima, grupirane prema biološkom redu. Da biste vidjeli koliko vrsta pripada svakom rasponu mjerenja, upotrijebite histogram.

## Rad s histogramima

A **histogram** dijeli numeričke vrijednosti na intervale koji se nazivaju **razredi**, i zatim broji opažanja u svakom intervalu. Za razliku od stupčastog grafikona s imenovanim kategorijama, njegova vodoravna os slijedi numeričku ljestvicu. Ovdje `kind='hist'` crta histogram najveće tjelesne mase; svaki redak broji jednu vrstu, a ne jednu pojedinačnu pticu.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribucija u cijelom skupu podataka](../../../../translated_images/hr/dist1-wb.0d0cac82e2974fbb.webp)

Najveća tjelesna masa većine navedenih vrsta manja je od 2 000 g. Isprobajte 30 razreda umjesto 10 da biste vidjeli više pojedinosti. Odabir razreda mijenja prikaz, a ne temeljna opažanja:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribucija u cijelom skupu podataka s parametrom većeg broja razreda](../../../../translated_images/hr/dist2-wb.2c0a7a3499b2fbf5.webp)

Cjelokupna distribucija je **asimetrična udesno**: većina opažanja nalazi se pri nižim vrijednostima, a dugi se rep proteže prema većim masama. Da biste proučili manje vrste, odaberite podskup, ali jasno opišite filtar jer novi grafikon više ne prikazuje sve vrste.

Odaberite vrste čija je najveća tjelesna masa veća od 1 g i manja od 60 g te upotrijebite 40 razreda:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrirani histogram](../../../../translated_images/hr/dist3-wb.64b88db7f9780200.webp)

✅ Za povratak na cjelokupnu distribuciju prikažite `birds['MaxBodyMass']` umjesto `filteredBirds['MaxBodyMass']`. Odabir stupca i filtriranje redaka dvije su različite radnje.

Histogramu možete dodati i nekoliko zgodnih poboljšanja boja i oznaka:

A **2D histogram** dijeli dvije numeričke osi na pravokutne razrede. Boja svakog pravokutnika prikazuje broj opažanja koja pripadaju tom paru raspona. Usporedite najveću tjelesnu masu u gramima s najvećom duljinom u centimetrima:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Traka boja prikazuje broj vrsta, a ne snagu korelacije. Pregledajte gdje se opažanja grupiraju, a zatim provjerite postoji li prividna povezanost i pri drukčijem odabiru razreda.

![2D grafikon](../../../../translated_images/hr/2D-wb.ae22fdd33936507a.webp)

Histogrami su prema zadanim postavkama prikladni za numeričke podatke. Što ako distribucije želite prikazati prema tekstualnim podacima? 

## Istražite distribucije tekstualnih podataka u skupu podataka 

Ovaj skup podataka sadrži i korisne informacije o kategoriji ptice, njezinu rodu, vrsti i porodici te statusu očuvanosti. Istražimo te informacije o očuvanosti. Kakva je distribucija ptica prema njihovu statusu očuvanosti?

> ✅ U skupu podataka koristi se nekoliko kratica za opis statusa očuvanosti. Te kratice potječu iz [kategorija Crvenog popisa IUCN-a](https://www.iucnredlist.org/), organizacije koja vodi evidenciju o statusu vrsta.
> 
> - CR: kritično ugrožena
> - EN: ugrožena
> - EX: izumrla
> - LC: najmanje zabrinjavajuća
> - NT: gotovo ugrožena
> - VU: ranjiva

Grupirajte numeričke vrijednosti najmanjeg raspona krila prema statusu očuvanosti. Upotrijebite iste rubove razreda za svaku grupu kako bi se brojčane vrijednosti mogle uspoređivati. Ovdje **slažemo** brojeve: ukupna visina prikazuje sve vrste u tom razredu. Nasuprot tome, **preklapanje**, prikazuje prozirne stupce jedan preko drugoga bez zbrajanja njihovih visina. Os y prikazuje broj, a ne raspon krila ili masu.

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

![raspon krila i status očuvanosti](../../../../translated_images/hr/histogram-conservation-wb.3c40450eb072c14d.webp)

Filtrirani uzorak sadrži 179 vrsta LC, 10 NT, 3 VU i 1 EN; za EX i CR nema opažanja. Stoga sirovi brojevi uglavnom odražavaju skupinu LC, a ne dokazuju da raspon krila predviđa status očuvanosti. Prije donošenja zaključka usporedite udjele ili primijenite druge filtre. Povijesna ilustracija iznad prethodi verziji sa zajedničkim razredima i složenim prikazom; vaš trenutačni grafikon trebao bi imati oznake i brojčane vrijednosti navedene u kodu.

## Grafikoni gustoće

Procjena **gustoće jezgre (KDE)** prikazuje glatku procjenu numeričke distribucije. Njezina okomita os prikazuje gustoću vjerojatnosti, a ne broj opažanja: površina ispod normalizirane krivulje iznosi 1. To nema veze s gustoćom populacije ptica, za koju bi bili potrebni brojevi pojedinačnih ptica po jedinici površine.

Da biste radili s grafikonima gustoće, upoznajte se s novom bibliotekom za crtanje grafikona, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Učitajte Seaborn i isprobajte osnovni grafikon gustoće:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Grafikon gustoće](../../../../translated_images/hr/density1.8801043bd4af2567.webp)

Krivulja sažima iste vrijednosti najmanjeg raspona krila kao histogram, ali njezina visina nije izravno usporediva s visinom stupca koji prikazuje broj opažanja. Kao što objašnjava [dokumentacija za Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , zaglađivanje može sakriti strukturu ili se protegnuti izvan valjanih granica. Neuobičajena opažanja razlog su za istraživanje podataka, a ne za njihovo automatsko uklanjanje.

Sada procijenite distribuciju najveće tjelesne mase. Gustoća se procjenjuje iz izvornih opažanja; ne zaglađuju se visine postojećeg histograma:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![linija zaglađene tjelesne mase](../../../../translated_images/hr/density2.8e7647257060ff54.webp)

Parametar **širine pojasa** određuje zaglađivanje. Manja vrijednost `bw_adjust` otkriva više lokalnih varijacija, a veća vrijednost više zaglađuje. Nijedna postavka nije automatski točnija:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![linija manje zaglađene tjelesne mase](../../../../translated_images/hr/density3.84ae27da82f31e6b.webp)

✅ Pročitajte o dostupnim parametrima za ovu vrstu grafikona i eksperimentirajte!

Usporedite distribucije tjelesne mase prema biološkom redu. Uz `common_norm=False`, krivulja svake skupine ima površinu 1 pa uspoređujete oblike, a ne veličine skupina. Uz grafikon prikažite i tablicu broja opažanja kako biste pokazali koliko podataka podupire svaku krivulju:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![tjelesna masa prema redu](../../../../translated_images/hr/density4.e9d6c033f15c500f.webp)

Možete usporediti i dvije varijable. Procjena gustoće jezgre (KDE) zahtijeva dovoljno promjenjivih opažanja. Zadržite sve vrste kao točke, ali procijenite gustoću samo za skupine s najmanje pet opažanja i nesingularnom kovarijacijom (varijacija u oba smjera). Ovaj uvjet namijenjen poučavanju ne jamči statističku pouzdanost.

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

![više preklopljenih gustoća](../../../../translated_images/hr/multi.56548caa9eae8d0f.webp)

Tri opažanja ranjivih vrsta i jedno opažanje ugrožene vrste i dalje su vidljivi kao točke, a ne kao nepouzdane konture gustoće. Istražite bi li veći uzorak potvrdio prividno grupiranje prije nego što ga protumačite.

## 🚀 Izazov

Pronađite primjere histograma iz nekog drugog područja. Koja se mjera prikazuje, što broji svaki razred i kako širina razreda utječe na tumačenje? Složeniji grafikon nije automatski korisniji.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ponavljanje i samostalno učenje

U ovoj ste lekciji koristili Matplotlib i počeli raditi sa Seabornom kako biste prikazali naprednije grafikone. Istražite `kdeplot` u Seabornu, „krivulju kontinuirane gustoće vjerojatnosti u jednoj ili više dimenzija”. Pročitajte [dokumentaciju](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) kako biste razumjeli kako funkcionira.

## Zadatak

[Primijenite svoje vještine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->