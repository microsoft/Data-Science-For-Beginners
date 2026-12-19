# Suhete visualiseerimine: kõik meest 🍯

|![ Visuaalne konspekti autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Suhete visualiseerimine – _Visuaalne konspekti autor [@nitya](https://twitter.com/nitya)_ |

Jätkates loodusteemaliste näidetega, uurime mee tootmise, mesilasperede arvu, saagikuse ja hinna vahelisi seoseid andmestiku abil, mis pärineb [Ameerika Ühendriikide põllumajandusministeeriumilt](https://www.nass.usda.gov/About_NASS/index.php). Read kirjeldavad osariike ja aastaid, mitte meesorte.

See ajalooline andmestik sisaldab 626 vaatlust 44 USA osariigist aastatel 1998–2012, üks rida iga andmeid esitava osariigi kohta/aastas. Andmete katvus varieerub aastati. Hinnad on nominaalsed USA dollarid naela kohta (ja neid pole inflatsiooniga korrigeeritud); toodangut mõõdetakse naeltes ja saagikust naeltes mesilaspere kohta. Need vaatlused võivad näidata seoseid, kuid ei võimalda kindlaks teha, mis põhjustas muutusi mesilaste tervises, ega kirjeldada tänapäevaseid olusid.

Võid uurida, kuidas toodang ja hind osariigi piires varieeruvad, või võrrelda saagikust mesilaspere kohta eri osariikides. See ajavahemik kattub teadetega nähtuse kohta, mida nimetatakse [mesilasperede hukkumise sündroomiks](https://npic.orst.edu/envir/ccd.html), kuid see andmestik ei sisalda otseseid mõõdikuid selle sündroomi, haiguste ega üksikute mesilaste tervise kohta.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Selles õppetunnis saad kasutada Seabornit, mida oled juba varem kasutanud. See on hea teek muutu­jatevaheliste seoste visualiseerimiseks. Eriti huvitav on Seaborni `relplot` funktsioon, mis võimaldab hajuvus- ja joondiagrammide abil kiiresti visualiseerida „[statistilisi seoseid](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, mis aitavad andmeteadlasel paremini mõista, kuidas muutujad üksteisega seotud on.

## Hajuvusdiagrammid

Kasuta hajuvusdiagrammi, et näidata, kuidas mee hind on igas osariigis aasta-aastalt muutunud. Seaborn rühmitab funktsiooni `relplot`abil osariikide andmed mugavalt ning kuvab nii kategooriliste kui ka arvuliste andmete punkte. 

Alustame andmete ja Seaborni importimisest:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Näed, et meeandmetes on mitu huvitavat veergu, sealhulgas aasta ja hind naela kohta. Uurime neid andmeid USA osariikide kaupa rühmitatuna:

| osariik | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | aasta |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Loo lihtne hajuvusdiagramm, mis näitab seost mee hinna naela kohta ja selle päritolu-USA osariigi vahel. Määra `y` telg piisavalt kõrgeks, et kuvada kõik osariigid:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![hajuvusdiagramm 1](../../../../translated_images/et/scatter1.5e1aa5fd6706c5d1.webp)

Nüüd kuva samad andmed meekarva paletiga, et näidata, kuidas hind aastate jooksul muutub. Selleks lisa parameeter „hue”, mis näitab muutust aasta-aastalt:

> ✅ Järjestatud väärtuste, näiteks aastate puhul vali järjestikpalett, mille toonid muutuvad selgelt heledast tumedaks. Vaata [Seaborni värvipalettide juhendit](https://seaborn.pydata.org/tutorial/color_palettes.html). Lisa legend ja tabelina esitatud alternatiiv; värv üksi pole kõigile lugejatele ligipääsetav.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![hajuvusdiagramm 2](../../../../translated_images/et/scatter2.c0041a58621ca702.webp)

Kontrolli osariigi tegelikke väärtusi, mitte ära tugine ainult värvidele. Arizona nominaalne hind on perioodi lõpus kõrgem kui alguses, kuid see ei tõuse igal aastal:

| osariik | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | aasta |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Teine viis aasta kujutamiseks on kasutada värvi asemel punktide suurust. Suuremad punktid tähistavad hilisemaid aastaid, mitte kõrgemaid hindu; horisontaalne asukoht näitab endiselt hinda. Suuruse legend aitab lugejal neid kaht kujutamisviisi eristada:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Näed, kuidas punktid tasapisi suurenevad.

![hajuvusdiagramm 3](../../../../translated_images/et/scatter3.3c160a3d1dcb36b3.webp)

Kas toodangu muutused aitavad hinnamustreid selgitada? Seda tasub uurida, kuid see pole järeldus. Ainuüksi nende kirjete põhjal ei saa eristada pakkumise, nõudluse, inflatsiooni, aruandlusmuutuste ega keskkonnamõjude mõju. Alusta aastakokkuvõtete võrdlemisest.

## Joondiagrammid

Küsimus: kas mee naelapõhises hinnas on aasta-aastalt selge tõus? Kõige lihtsam on seda uurida ühe joondiagrammi abil:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Osariikide keskmine hind tõuseb kogu perioodi jooksul üldjoontes, kuid mitte igal aastal. Näiteks tõuseb see ligikaudu $1.37/naelalt 2002. aastal $1.49/naelani 2003. aastal, seejärel langeb $1.28/naelani 2004. aastal. Andmeid esitavate osariikide arv muutub samuti: 44-lt 41-le 2004. aastal.

![joondiagramm 1](../../../../translated_images/et/line1.f36eb465229a3b1f.webp)

✅ Koondame andmed enne joonistamist selgesõnaliselt: `mean_price` on andmeid esitavate osariikide hindade kaalumata keskmine, mitte toodanguga kaalutud riiklik hind. `totalprod` ja `numcol` on andmeid esitavate osariikide kogusummad. `yieldpercol` on kogutoodang jagatud mesilasperede koguarvuga (mesilasperede arvuga kaalutud saagikus). `estimator=None, errorbar=None` väldib teistkordset agregeerimist või bootstrap-usaldusvahemikku. Osariikide keskmise ümber arvutatud vahemik ei väljendaks riikliku kogunäitaja määramatust. Vaata [Seaborni seoste visualiseerimise õpetust](https://seaborn.pydata.org/tutorial/relational.html).

Kas andmeid esitavate osariikide meetoodang suurenes või vähenes aastatel 2002–2003? Võrdle aastakokkuvõtteid:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![joondiagramm 2](../../../../translated_images/et/line2.a5b3493dc01058af.webp)

Toodang suureneb 171 265 000 naelalt 2002. aastal 181 372 000 naelani 2003. aastal; mõlemal aastal esitasid andmeid 44 osariiki. Selle ajavahemiku jooksul suurenesid nii toodang kui ka osariikide keskmine hind; lihtne seletus „väiksem toodang tähendab kõrgemat hinda” ei kirjelda seda võrdlust.

See võrdlus ei selgita hinnamuutuse põhjust. Järgmisena vaatleme osariikide tasandi vaatlusi, et näha, millised mustrid jäävad aastakokkuvõtetes varju.

## Tahvlivõrgud

Tahvli **võrgustik** kuvab sama diagrammi vaatlusrühmade kaupa eraldi paneelides. Siin näitab iga paneel üht aastat, kasutades samu telgede muutujaid ja skaalasid, mis hõlbustab võrdlemist. Viisteist aastapaneeli on juba palju: ära jaga andmeid nii osariigi kui ka aasta järgi, kui lugejad ei suuda tulemust enam jälgida.

Loo tahvlivõrgustik, kasutades edasi `relplot` nagu soovitab [Seaborni dokumentatsioon](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Iga punkt tähistab osariigi/ja aasta vaatlust. Ära ühenda eri osariikide punkte joonega: nende teljel puudub loomulik järjestus. Võrdle igal aastal saagikust ja mesilasperede arvu, kuvades igas reas kolm tahvlit:

![tahvlivõrgustik](../../../../translated_images/et/facet.6a34851dcd540050.webp)

Otsi ebatavaliselt suure mesilasperede arvu või saagikusega osariike ning kontrolli huvipakkuvaid punkte tabeli abil. Sarnase välimusega paneelid ei tõesta, et tingimused püsisid muutumatuna.

## Kahe joonega diagrammid

Kahe **teljega joondiagramm** kasutab ühist horisontaaltelge, kuid kummalgi andmereal on eraldi vertikaaltelg. Matplotlibi [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) abil saad võrrelda mesilasperede koguarvu saagikusega mesilaspere kohta, mille mõõtühikud on erinevad. Loe kumbagi joont selle enda tähistatud telje järgi:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![ülestikku asetatud diagrammid](../../../../translated_images/et/dual-line.a4c28ce659603fab.webp)

Kahe telje skaalad valitakse teineteisest sõltumatult: joonte ristumine ei tähenda võrdseid väärtusi ega põhjuslikkust. Proovi vähem mitmetähendusliku alternatiivina eraldi, vertikaalselt joondatud diagramme. Ülaltoodud ajaloolised pildid illustreerivad varasemaid versioone; käivitatavad näited kasutavad nüüd selgesõnaliselt andmeid esitavate osariikide kogunäitajaid, kaalutud saagikust ja tahvliteks jaotatud hajuvusdiagramme. Tõlgenda ainult perioodi 1998–2012 andmeid ning kontrolli `annual['states']` andmete katvuse muutusi.

Läki, mesilased, läki!!

🐝❤️

## 🚀 Väljakutse

Selles õppetunnis tutvusid lähemalt hajuvusdiagrammide ja joondiagrammide eri kasutusviisidega, sealhulgas tahvlivõrgustikega. Proovi luua tahvlivõrgustik mõne muu andmestiku põhjal, näiteks sellise, mida kasutasid enne neid õppetunde. Pane tähele, kui kaua nende loomine aega võtab, ning mõtle hoolikalt, mitu võrgustikku nende meetoditega joonistada tasub.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Kordamine ja iseseisev õppimine

Joondiagrammid võivad olla lihtsad või üsna keerukad. Loe veidi [Seaborni dokumentatsioonist](https://seaborn.pydata.org/generated/seaborn.lineplot.html) eri viiside kohta, kuidas neid luua. Proovi selles õppetunnis koostatud joondiagramme dokumentatsioonis kirjeldatud meetoditega täiendada.

## Ülesanne

[Sukeldu mesitarusse](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->