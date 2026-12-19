# Vizualizacija odnosov: vse o medu 🍯

|![ Sketchnote: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizacija odnosov – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Nadaljujmo primere, povezane z naravo, in raziščimo odnose med pridelavo medu, številom čebeljih družin, donosom in ceno z uporabo nabora podatkov, pridobljenega od [Ministrstva za kmetijstvo Združenih držav Amerike](https://www.nass.usda.gov/About_NASS/index.php). Vrstice opisujejo zvezne države in leta, ne pa vrst medu.

Ta zgodovinski nabor podatkov vsebuje 626 opazovanj iz 44 zveznih držav ZDA v obdobju 1998–2012, pri čemer je vsaka vrstica namenjena eni državi poročevalki za posamezno/leto. Pokritost se med leti razlikuje. Cene so nominalne vrednosti v ameriških dolarjih na funt (in niso prilagojene inflaciji); pridelava je izražena v funtih, donos pa v funtih na čebeljo družino. Ta opazovanja lahko pokažejo povezave, ne morejo pa ugotoviti, kaj je povzročilo spremembe v zdravju čebel, ali opisati današnjih razmer.

Raziščete lahko, kako se pridelava in cena spreminjata znotraj posamezne zvezne države, ali pa primerjate donos na čebeljo družino med zveznimi državami. Obdobje se prekriva s poročili o pojavu [sindroma propadanja čebeljih družin](https://npic.orst.edu/envir/ccd.html), vendar ta nabor podatkov ne vsebuje neposrednih meritev tega pojava, bolezni ali zdravja posameznih čebel.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/22)

V tej lekciji lahko za vizualizacijo odnosov med spremenljivkami uporabite Seaborn, ki ste ga že spoznali. Še posebej zanimiva je uporaba Seabornove `relplot` funkcije, ki omogoča hitro vizualizacijo »[statističnih odnosov](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)« z raztresenimi in črtnimi grafikoni ter podatkovnim znanstvenikom pomaga bolje razumeti medsebojne odnose med spremenljivkami.

## Raztreseni grafikoni

Z raztresenim grafikonom prikažite, kako se je cena medu spreminjala iz leta v leto v posamezni zvezni državi. Seaborn z uporabo `relplot`priročno združi podatke po zveznih državah in prikaže podatkovne točke za kategorične in številske podatke. 

Začnimo z uvozom podatkov in knjižnice Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Vidite, da podatki o medu vsebujejo več zanimivih stolpcev, med drugim leto in ceno na funt. Raziščimo te podatke, razvrščene po zveznih državah ZDA:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Ustvarite osnovni raztreseni grafikon, ki prikaže odnos med ceno medu na funt in zvezno državo njegovega izvora. Os naj bo dovolj visoka, da prikaže vse zvezne države: `y` os

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![razpršeni grafikon 1](../../../../translated_images/sl/scatter1.5e1aa5fd6706c5d1.webp)

Zdaj iste podatke prikažite z barvno lestvico v odtenkih medu, da pokažete spreminjanje cene skozi leta. To lahko naredite tako, da dodate parameter »hue«, ki prikaže spremembo iz leta v leto:

> ✅ Za urejene vrednosti, kot je leto, izberite zaporedno barvno lestvico z jasnim prehodom od svetlih do temnih odtenkov. Oglejte si [Seabornov vodnik po barvnih paletah](https://seaborn.pydata.org/tutorial/color_palettes.html). Ohranite legendo in tabelarično alternativo; barva sama po sebi ni dostopna vsem bralcem.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![razpršeni grafikon 2](../../../../translated_images/sl/scatter2.c0041a58621ca702.webp)

Preverite dejanske vrednosti za posamezno zvezno državo, namesto da se zanašate samo na barve. Nominalna cena v Arizoni je ob koncu obdobja višja kot na začetku, vendar se ne zvišuje vsako leto:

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


Leto lahko prikažete tudi z velikostjo točk namesto z barvo. Večje točke predstavljajo poznejša leta, ne višjih cen; vodoravni položaj še vedno prikazuje ceno. Legenda velikosti bralcem pomaga razločiti obe vizualni kodiranji:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Vidite lahko, da se točke postopoma večajo.

![razpršeni grafikon 3](../../../../translated_images/sl/scatter3.3c160a3d1dcb36b3.webp)

Bi lahko spremembe v pridelavi pomagale pojasniti vzorce cen? To je vprašanje za raziskovanje, ne sklep. Samo ti zapisi ne omogočajo ločevanja med ponudbo, povpraševanjem, inflacijo, spremembami pri poročanju ali vplivi okolja. Najprej primerjajte letne povzetke.

## Črtni grafikoni

Vprašanje: Ali se cena medu na funt iz leta v leto očitno zvišuje? To najlažje ugotovite z izdelavo enega samega črtnega grafikona:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Povprečna cena po zveznih državah se v celotnem obdobju na splošno zvišuje, vendar ne vsako leto. Na primer, zraste z okoli $1.37/na funt leta 2002 na $1.49/na funt leta 2003, nato pa pade na $1.28/na funt leta 2004. Število držav poročevalk se leta 2004 prav tako spremeni s 44 na 41.

![črtni grafikon 1](../../../../translated_images/sl/line1.f36eb465229a3b1f.webp)

✅ Podatke pred prikazom izrecno združimo: `mean_price` je neuteženo povprečje cen v državah poročevalkah in ne povprečna cena za celotno državo, utežena s pridelavo. `totalprod` in `numcol` sta vsoti za države poročevalke. `yieldpercol` je skupna pridelava, deljena s skupnim številom čebeljih družin (donos, utežen s številom čebeljih družin). `estimator=None, errorbar=None` prepreči ponovno združevanje podatkov ali izračun intervala zaupanja z metodo bootstrap. Interval okoli povprečja držav ne bi izražal negotovosti glede skupne vrednosti za celotno državo. Oglejte si [Seabornov vodič po relacijskih grafikonih](https://seaborn.pydata.org/tutorial/relational.html).

Se je pridelava medu v državah poročevalkah od leta 2002 do 2003 povečala ali zmanjšala? Primerjajte letne vsote:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![črtni grafikon 2](../../../../translated_images/sl/line2.a5b3493dc01058af.webp)

Pridelava se poveča s 171.265.000 lb leta 2002 na 181.372.000 lb leta 2003, pri čemer je bilo v obeh letih 44 držav poročevalk. V tem obdobju sta se povečali tako pridelava kot povprečna cena po zveznih državah; preprosta razlaga »manjša pridelava pomeni višjo ceno« tega primera ne pojasni.

Ta primerjava ne pokaže vzroka spremembe cene. Nato si oglejte podatke za posamezne zvezne države in preverite, kateri vzorci se skrivajo za letnimi vsotami.

## Mreže fasetnih grafikonov

Mreža **fasetnih grafikonov** ponavlja isti grafikon na ločenih ploščah za skupine opazovanj. Tukaj vsaka plošča prikazuje eno leto z enakimi spremenljivkami in merili osi, kar olajša primerjavo. Petnajst letnih plošč je že veliko: podatkov ne razdelite hkrati po zvezni državi in letu, razen če lahko bralci še vedno sledijo rezultatom.

Ustvarite mrežo fasetnih grafikonov in še naprej uporabljajte `relplot` kot priporoča [Seabornova dokumentacija](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Vsaka točka predstavlja opazovanje za zvezno državo/leto. Ne povezujte različnih zveznih držav s črto: na tej osi nimajo naravnega zaporedja. Primerjajte donos in število čebeljih družin za vsako leto, s tremi fasetami v vsaki vrstici:

![mreža fasetnih grafikonov](../../../../translated_images/sl/facet.6a34851dcd540050.webp)

Poiščite zvezne države z neobičajno velikim številom čebeljih družin ali visokim donosom in zanimive točke preverite v tabeli. Podobnost med ploščami ne dokazuje, da so razmere ostale nespremenjene.

## Grafikoni z dvema črtama

Grafikon z **dvema osema** ima skupno vodoravno os, za vsako serijo podatkov pa uporablja ločeno navpično merilo. Matplotlibov [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) omogoča primerjavo skupnega števila čebeljih družin z donosom na čebeljo družino, ki sta izražena v različnih enotah. Vsako črto odčitajte glede na njeno označeno os:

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

![prekrivajoča se grafikona](../../../../translated_images/sl/dual-line.a4c28ce659603fab.webp)

Osi z neodvisno izbranimi merili: križanje črt ne pomeni enakih vrednosti ali vzročnosti. Kot manj dvoumno možnost poskusite ločene, navpično poravnane grafikone. Zgodovinske slike zgoraj prikazujejo starejše različice; izvedljivi primeri zdaj izrecno prikazujejo skupne vrednosti za države poročevalke, uteženi donos in fasetne raztresene grafikone. Razlagajte samo obdobje 1998–2012 in preverite `annual['states']` spremembe v pokritosti.

Naprej, čebele, naprej!!

🐝❤️

## 🚀 Izziv

V tej lekciji ste spoznali še nekaj drugih načinov uporabe raztresenih grafikonov in mrež črtnih grafikonov, vključno z mrežami fasetnih grafikonov. Preizkusite se v izdelavi mreže fasetnih grafikonov z drugim naborom podatkov, morda s katerim od tistih, ki ste jih uporabili pred temi lekcijami. Bodite pozorni na to, koliko časa vzame njihova izdelava in kako paziti na število mrež, ki jih ustvarite s temi tehnikami.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ponovitev in samostojno učenje

Črtni grafikoni so lahko preprosti ali precej zapleteni. Nekaj preberite v [Seabornovi dokumentaciji](https://seaborn.pydata.org/generated/seaborn.lineplot.html) o različnih načinih njihove izdelave. Poskusite črtne grafikone iz te lekcije izboljšati z drugimi metodami, navedenimi v dokumentaciji.

## Naloga

[Raziščite čebelji panj](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->