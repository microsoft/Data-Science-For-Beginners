# Ryšių vizualizavimas: visa About Honey 🍯

|![ Sketchnpastabą parengė [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Ryšių vizualizavimas – _Sketchnote parengė [@nitya](https://twitter.com/nitya)_ |

Tęsdami gamtos tematikos pavyzdžius, panagrinėkite ryšius tarp medaus gamybos, bičių šeimų skaičiaus, derlingumo ir kainos, naudodami duomenų rinkinį, sudarytą remiantis [Jungtinių Valstijų žemės ūkio departamentu](https://www.nass.usda.gov/About_NASS/index.php). Eilutėse nurodomos valstijos ir metai, o ne medaus rūšys.

Šiame istoriniame duomenų rinkinyje yra 626 stebėjimai iš 44 JAV valstijų 1998–2012 m.; kiekviena eilutė atitinka vienos valstijos ataskaitinius/metus. Duomenų aprėptis skiriasi pagal metus. Kainos nurodytos nominaliais JAV doleriais už svarą (neatsižvelgiant į infliaciją); gamyba matuojama svarais, o derlingumas – svarais vienai bičių šeimai. Šie stebėjimai gali parodyti sąsajas, tačiau neįrodo, kas sukėlė bičių sveikatos pokyčius, ir neapibūdina dabartinės padėties.

Galite nagrinėti, kaip gamyba ir kaina kinta vienoje valstijoje, arba palyginti derlingumą vienai bičių šeimai skirtingose valstijose. Šis laikotarpis sutampa su pranešimais apie [bičių šeimų nykimo sindromą](https://npic.orst.edu/envir/ccd.html), tačiau šiame duomenų rinkinyje nėra tiesioginių duomenų apie šį sindromą, ligas ar atskirų bičių sveikatą.

## [Prieš paskaitą – testas](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Šioje pamokoje galite naudoti anksčiau išbandytą biblioteką Seaborn, kuri puikiai tinka kintamųjų ryšiams vizualizuoti. Ypač įdomu tai, kad Seaborn turi `relplot` funkciją, leidžiančią greitai vizualizuoti „[statistinius ryšius](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)“ sklaidos ir linijinėmis diagramomis, padedančiomis duomenų analitikui geriau suprasti, kaip kintamieji susiję tarpusavyje.

## Sklaidos diagramos

Naudokite sklaidos diagramą, kad parodytumėte, kaip medaus kaina kito kiekvienais metais kiekvienoje valstijoje. Seaborn, naudodama `relplot`, patogiai sugrupuoja valstijų duomenis ir pateikia tiek kategorinių, tiek skaitinių duomenų taškus. 

Pradėkime nuo duomenų ir Seaborn importavimo:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Matote, kad medaus duomenyse yra keli įdomūs stulpeliai, įskaitant metus ir kainą už svarą. Panagrinėkime šiuos duomenis, sugrupuotus pagal JAV valstiją:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Sukurkite paprastą sklaidos diagramą, kad parodytumėte ryšį tarp medaus kainos už svarą ir JAV valstijos, kurioje jis pagamintas. Nustatykite tokį `y` ašies aukštį, kad joje tilptų visos valstijos:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![1 sklaidos diagrama](../../../../translated_images/lt/scatter1.5e1aa5fd6706c5d1.webp)

Dabar tuos pačius duomenis pateikite naudodami medaus spalvų schemą, kad parodytumėte, kaip kaina kito bėgant metams. Tam pridėkite parametrą „hue“, kuris rodys pokyčius kiekvienais metais:

> ✅ Rikiuotoms reikšmėms, pavyzdžiui, metams, rinkitės nuoseklią paletę, kurioje spalvos aiškiai pereina nuo šviesių prie tamsių. Žr. [Seaborn spalvų palečių vadovą](https://seaborn.pydata.org/tutorial/color_palettes.html). Palikite legendą ir lentelės alternatyvą; spalva viena pati nėra prieinama kiekvienam skaitytojui.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![2 sklaidos diagrama](../../../../translated_images/lt/scatter2.c0041a58621ca702.webp)

Patikrinkite konkrečios valstijos faktines reikšmes, o ne pasikliaukite vien spalvomis. Nominali kaina Arizonoje laikotarpio pabaigoje didesnė nei pradžioje, tačiau ji kilo ne kiekvienais metais:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Metus galima vaizduoti ir taškų dydžiu, o ne spalva. Didesni taškai reiškia vėlesnius metus, o ne aukštesnes kainas; horizontali padėtis vis dar rodo kainą. Dydžių legenda padeda skaitytojams atskirti šiuos du vaizdavimo būdus:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Matote, kad taškai pamažu didėja.

![3 sklaidos diagrama](../../../../translated_images/lt/scatter3.3c160a3d1dcb36b3.webp)

Ar gamybos pokyčiai galėtų padėti paaiškinti kainų tendencijas? Tai klausimas, kurį verta ištirti, o ne išvada. Vien iš šių įrašų neįmanoma atskirti pasiūlos, paklausos, infliacijos, ataskaitų teikimo pokyčių ar aplinkos poveikio. Pradėkite palygindami metines suvestines.

## Linijinės diagramos

Klausimas: ar medaus svaro kaina aiškiai kyla kiekvienais metais? Lengviausia tai išsiaiškinti sudarius vieną linijinę diagramą:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Vidutinė valstijų kaina per visą laikotarpį paprastai kyla, bet ne kiekvienais metais. Pavyzdžiui, ji padidėja nuo maždaug $1.37/svaro 2002 m. iki $1.49/svaro 2003 m., o 2004 m. sumažėja iki $1.28/svaro. 2004 m. taip pat pasikeičia ataskaitas pateikusių valstijų skaičius – nuo 44 iki 41.

![1 linijinė diagrama](../../../../translated_images/lt/line1.f36eb465229a3b1f.webp)

✅ Prieš braižydami aiškiai apskaičiuojame suvestinius rodiklius: `mean_price` yra paprastas ataskaitas pateikusių valstijų kainų vidurkis, o ne pagal gamybos apimtį svertinė šalies kaina. `totalprod` ir `numcol` yra visų ataskaitas pateikusių valstijų bendros sumos. `yieldpercol` yra bendra gamyba, padalyta iš bendro bičių šeimų skaičiaus (svertinis pagal bičių šeimų skaičių derlingumas). `estimator=None, errorbar=None` padeda išvengti pakartotinio agregavimo arba pasikliautinio intervalo skaičiavimo taikant saviranką. Valstijų vidurkio intervalas neatspindėtų neapibrėžtumo dėl šalies bendros sumos. Žr. [Seaborn ryšių diagramų vadovą](https://seaborn.pydata.org/tutorial/relational.html).

Ar 2002–2003 m. medaus gamyba ataskaitas pateikusiose valstijose padidėjo, ar sumažėjo? Palyginkite metines sumas:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![2 linijinė diagrama](../../../../translated_images/lt/line2.a5b3493dc01058af.webp)

Gamyba padidėjo nuo 171 265 000 svarų 2002 m. iki 181 372 000 svarų 2003 m.; abiem metais duomenis pateikė 44 valstijos. Per šį laikotarpį išaugo ir gamyba, ir vidutinė valstijų kaina, tad paprastas paaiškinimas „mažesnė gamyba reiškia didesnę kainą“ šio palyginimo neapibūdina.

Šis palyginimas neatskleidžia kainos pokyčio priežasties. Toliau apžvelkite atskirų valstijų stebėjimus ir pažiūrėkite, kokius dėsningumus slepia metinės sumos.

## Skydelių tinkleliai

A **skydelių tinklelis** atskiruose skydeliuose pakartoja tą pačią diagramą skirtingoms stebėjimų grupėms. Čia kiekviename skydelyje pateikiami vieni metai, naudojant tuos pačius ašių kintamuosius ir skales, todėl palyginti lengviau. Penkiolika metinių skydelių jau yra nemažai: venkite skaidyti ir pagal valstiją, ir pagal metus, nebent skaitytojai vis tiek galėtų suprasti pateiktus rezultatus.

Sukurkite skydelių tinklelį ir toliau naudokite `relplot` kaip rekomenduojama [Seaborn dokumentacijoje](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Kiekvienas taškas žymi valstijos/ir metų stebėjimą. Nesujunkite skirtingų valstijų linija: šioje ašyje jos neturi natūralios tvarkos. Palyginkite kiekvienų metų derlingumą ir bičių šeimų skaičių, vienoje eilutėje pateikdami po tris skydelius:

![skydelių tinklelis](../../../../translated_images/lt/facet.6a34851dcd540050.webp)

Ieškokite valstijų, kuriose bičių šeimų skaičius arba derlingumas neįprastai didelis, o dominančius taškus patikrinkite pagal lentelę. Panašiai atrodančios diagramos neįrodo, kad sąlygos nepakito.

## Dvigubų ašių linijinės diagramos

A **dvigubų ašių linijinė diagrama** naudoja vieną horizontaliąją ašį, bet kiekvienai duomenų sekai priskiria atskirą vertikaliąją skalę. Matplotlib [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) leidžia palyginti bendrą bičių šeimų skaičių ir derlingumą vienai bičių šeimai, kurių matavimo vienetai skiriasi. Kiekvieną liniją skaitykite pagal jos atskirai pažymėtą ašį:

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

![uždėtos viena ant kitos diagramos](../../../../translated_images/lt/dual-line.a4c28ce659603fab.webp)

Dvigubų ašių skalės parenkamos nepriklausomai: linijų susikirtimas nereiškia nei vienodų reikšmių, nei priežastinio ryšio. Išbandykite atskiras vertikaliai sulygiuotas diagramas – jos mažiau dviprasmiškos. Aukščiau pateikti istoriniai vaizdai rodo ankstesnes versijas; vykdomuosiuose pavyzdžiuose dabar aiškiai nurodomos ataskaitas pateikusių valstijų sumos, svertinis derlingumas ir sklaidos diagramos su skydeliais. Interpretuokite tik 1998–2012 m. laikotarpį ir patikrinkite `annual['states']` aprėpties pokyčius.

Pirmyn, bitės!!

🐝❤️

## 🚀 Iššūkis

Šioje pamokoje daugiau sužinojote apie įvairius sklaidos diagramų ir linijinių grafikų tinklelių, įskaitant skydelių tinklelius, panaudojimo būdus. Išbandykite sukurti skydelių tinklelį naudodami kitą duomenų rinkinį, galbūt tą, kurį naudojote prieš šias pamokas. Atkreipkite dėmesį, kiek laiko užtrunka jį sukurti ir kodėl reikia gerai apgalvoti, kiek tinklelių sudaryti naudojant šiuos metodus.

## [Po paskaitos – testas](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Apžvalga ir savarankiškas mokymasis

Linijinės diagramos gali būti paprastos arba gana sudėtingos. Paskaitykite [Seaborn dokumentaciją](https://seaborn.pydata.org/generated/seaborn.lineplot.html) apie įvairius jų sudarymo būdus. Išbandykite šioje pamokoje sukurtas linijines diagramas patobulinti kitais dokumentacijoje aprašytais metodais.

## Užduotis

[Pasinerkite į avilį](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->