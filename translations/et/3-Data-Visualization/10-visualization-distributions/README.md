# Jaotuste visualiseerimine

|![ Visuaalmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Jaotuste visualiseerimine – _Visuaalmärkme autor [@nitya](https://twitter.com/nitya)_ |

Eelmises õppetunnis uurisid kahtlasi tiibade siruulatuse väärtusi ja võrdlesid linnurühmi pikkuse järgi. Siin uurid, kuidas mõõtmised loetletud liikide vahel jaotuvad. Kahtlane väärtus väärib uurimist; erandlik väärtus ei ole automaatselt viga.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Tutvu lindude andmestikuga

Teine viis andmetesse süveneda on vaadata nende jaotust ehk seda, kuidas andmed telje ulatuses paiknevad. Näiteks võid soovida teada, milline on selles andmestikus Minnesota lindude suurima tiibade siruulatuse või suurima kehamassi üldine jaotus. 

Avastame selle andmestiku andmete jaotuste kohta mõned faktid. Selle õppetunni kausta juurkaustas olevas failis _notebook.ipynb_ impordi Pandas, Matplotlib ja oma andmed:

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


Üldiselt saad andmete jaotust kiiresti vaadata hajuvusdiagrammi abil, nagu tegime eelmises õppetunnis:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![suurim pikkus seltside kaupa](../../../../translated_images/et/scatter-wb.9d98b0ed7f0388af.webp)

Iga punkt tähistab ühe liigi suurimat pikkust sentimeetrites, rühmitatuna bioloogilise seltsi järgi. Et näha, kui palju liike mõõtmisvahemikku jääb, kasuta histogrammi.

## Histogrammidega töötamine

Üks **histogramm** jagab arvväärtused intervallideks, mida nimetatakse **klassideks**, ning loendab seejärel igas intervallis olevad vaatlused. Erinevalt nimetatud kategooriate tulpdiagrammist järgib selle horisontaaltelg arvulist skaalat. Siin `kind='hist'` joonistab suurima kehamassi histogrammi; iga rida loendab üht liiki, mitte üht lindu.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![jaotus kogu andmestikus](../../../../translated_images/et/dist1-wb.0d0cac82e2974fbb.webp)

Enamiku loetletud liikide suurim kehamass jääb alla 2000 g. Peenema detailsuse nägemiseks proovi 10 asemel 30 klassi. Klasside valik muudab kuva, mitte algseid vaatlusi:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![jaotus kogu andmestikus suurema klasside arvuga](../../../../translated_images/et/dist2-wb.2c0a7a3499b2fbf5.webp)

Kogu jaotus on **paremale kaldu**: enamik vaatlusi paikneb väiksemate väärtuste juures ning suuremate masside suunas ulatub pikk saba. Väiksemate liikide uurimiseks vali alamhulk, kuid kirjelda filtrit selgelt, sest uus diagramm ei esinda enam kõiki liike.

Vali liigid, kelle suurim kehamass on üle 1 g ja alla 60 g, ning kasuta 40 klassi:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtreeritud histogramm](../../../../translated_images/et/dist3-wb.64b88db7f9780200.webp)

✅ Kogu jaotuse juurde naasmiseks joonista `birds['MaxBodyMass']` mitte `filteredBirds['MaxBodyMass']`. Veeru valimine ja ridade filtreerimine on erinevad toimingud.

Histogrammi puhul saad proovida ka mõningaid toredaid värvi- ja silditäiustusi:

Kahemõõtmeline **histogramm** jagab kaks arvulist telge ristkülikukujulisteks klassideks. Iga ristküliku värv näitab, mitu vaatlust jääb vastavasse vahemike paari. Võrdle suurimat kehamassi grammides ja suurimat pikkust sentimeetrites:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Värviriba näitab liikide arvu, mitte korrelatsiooni tugevust. Vaata, kuhu vaatlused koonduvad, ja kontrolli seejärel, kas näiline seos püsib erinevate klasside valikute korral.

![2D-diagramm](../../../../translated_images/et/2D-wb.ae22fdd33936507a.webp)

Histogrammid sobivad arvandmete puhul vaikimisi hästi. Aga mis siis, kui soovid näha jaotusi tekstandmete alusel? 

## Uuri tekstandmete jaotusi andmestikus 

See andmestik sisaldab ka head teavet lindude kategooria, perekonna, liigi ja sugukonna ning kaitsestaatuse kohta. Süveneme sellesse kaitsega seotud teabesse. Milline on lindude jaotus kaitsestaatuse järgi?

> ✅ Andmestikus kasutatakse kaitsestaatuse kirjeldamiseks mitut lühendit. Need lühendid pärinevad organisatsiooni [IUCNi ohustatud liikide punase nimestiku kategooriatest](https://www.iucnredlist.org/), mis kataloogib liikide staatust.
> 
> - CR: kriitilises ohus
> - EN: ohustatud
> - EX: väljasurnud
> - LC: soodsas seisundis
> - NT: ohulähedane
> - VU: ohualdis

Rühmita tiibade siruulatuse arvulised miinimumväärtused kaitsestaatuse järgi. Kasuta igas rühmas samu klassipiire, et loendused oleksid võrreldavad. Siin me **ladume** loendused üksteise peale: kogukõrgus näitab kõigi sellesse klassi jäävate liikide arvu. Seevastu **üksteise peale asetatud**, tulpade puhul joonistatakse läbipaistvad tulbad üksteise peale, ilma nende kõrgusi liitmata. Y-telg näitab loendust, mitte tiibade siruulatust ega massi.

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

![tiibade siruulatuse ja kaitsestaatuse koondvaade](../../../../translated_images/et/histogram-conservation-wb.3c40450eb072c14d.webp)

Filtreeritud valimis on 179 LC-, 10 NT-, 3 VU- ja 1 EN-liiki; EX- ja CR-staatusega vaatlusi pole. Seetõttu peegeldavad toorarvud enamasti LC-rühma, mitte tõendit selle kohta, et tiibade siruulatus ennustab kaitsestaatust. Enne järelduse tegemist võrdle osakaale või kasuta muid filtreid. Ülaltoodud ajalooline illustratsioon eelneb ühiste klassipiiride ja kuhjatud versiooni kasutuselevõtule; sinu praegusel diagrammil peaksid olema koodis määratud sildid ja arvud.

## Tihedusdiagrammid

Tuumatiheduse hinnang ehk **tuumatiheduse hinnang (KDE)** joonistab arvjaotuse sujuva hinnangu. Selle vertikaaltelg näitab tõenäosustihedust, mitte loendust: normaliseeritud kõvera alune pindala on 1. See ei ole seotud lindude asustustihedusega, mille arvutamiseks oleks vaja teada lindude arvu pindalaühiku kohta.

Tihedusdiagrammidega töötamiseks tutvu uue diagrammide joonistamise teegiga, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Laadi Seaborn ja proovi lihtsat tihedusdiagrammi:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Tihedusdiagramm](../../../../translated_images/et/density1.8801043bd4af2567.webp)

Kõver võtab kokku samad tiibade siruulatuse miinimumväärtused nagu histogramm, kuid selle kõrgus ei ole vahetult võrreldav loendust näitava tulbaga. Nagu [Seaborni dokumentatsioonis](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) selgitatakse, võib silumine struktuuri varjata või ulatuda väljapoole kehtivaid piire. Ebatavalised vaatlused annavad põhjust andmeid uurida, mitte neid automaatselt eemaldada.

Hinda nüüd suurima kehamassi jaotust. See hindab tihedust algsete vaatluste põhjal ega silu olemasoleva histogrammi tulpi:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![kehamassi vähem silutud kõver](../../../../translated_images/et/density2.8e7647257060ff54.webp)

Silumislaius ehk **silumislaius** määrab silumise. Väiksem `bw_adjust` toob esile rohkem kohalikke erinevusi; suurem väärtus silub rohkem. Kumbki seadistus pole automaatselt täpsem:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![kehamassi veel vähem silutud kõver](../../../../translated_images/et/density3.84ae27da82f31e6b.webp)

✅ Loe selle diagrammitüübi saadaolevate parameetrite kohta ja katseta!

Võrdle kehamassi jaotusi bioloogiliste seltside kaupa. Kuna `common_norm=False`iga rühma kõvera alune pindala on 1, saad võrrelda kujusid, mitte rühmade suurusi. Lisa diagrammi kõrvale loendustabel, mis näitab, kui palju andmeid iga kõvera aluseks on:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![kehamass seltside kaupa](../../../../translated_images/et/density4.e9d6c033f15c500f.webp)

Võid võrrelda ka kahte muutujat. Tuumatiheduse hinnangu ehk (KDE) jaoks on vaja piisavalt varieeruvaid vaatlusi. Jäta kõik liigid punktidena alles, kuid hinda tihedust ainult rühmades, kus on vähemalt viis vaatlust ja mittesingulaarne kovariatsioonimaatriks (mõlemas suunas varieeruvus). See õppematerjali piirang ei taga statistilist usaldusväärsust.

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

![mitu üksteise peale asetatud tihedusdiagrammi](../../../../translated_images/et/multi.56548caa9eae8d0f.webp)

Kolm ohualti liigi vaatlust ja üks ohustatud liigi vaatlus jäävad nähtavaks punktidena, mitte ebausaldusväärsete tiheduskontuuridena. Enne nähtava rühmitumise tõlgendamist uuri, kas suurem valim seda toetaks.

## 🚀 Väljakutse

Leia näiteid histogrammide kasutamisest mõnes muus valdkonnas. Millist mõõdikut kujutatakse, mida iga klass loendab ja kuidas mõjutab klassi laius tõlgendust? Keerukam diagramm pole automaatselt kasulikum.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ülevaade ja iseseisev õppimine

Selles õppetunnis kasutasid Matplotlibi ja hakkasid kasutama Seaborni keerukamate diagrammide loomiseks. Uuri lähemalt, mida tähendab `kdeplot` Seabornis „pidev tõenäosustiheduskõver ühes või mitmes mõõtmes“. Loe [dokumentatsiooni](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) et mõista, kuidas see töötab.

## Ülesanne

[Rakenda oma oskusi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->