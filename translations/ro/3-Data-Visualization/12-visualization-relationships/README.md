# Vizualizarea relațiilor: totul despre miere 🍯

|![ Schiță explicativă realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizarea relațiilor - _Schiță explicativă realizată de [@nitya](https://twitter.com/nitya)_ |

Continuând exemplele noastre axate pe natură, explorați relațiile dintre producția de miere, numărul de colonii, randament și preț folosind un set de date derivat de la [Departamentul Agriculturii al Statelor Unite](https://www.nass.usda.gov/About_NASS/index.php). Rândurile descriu state și ani, nu soiuri de miere.

Acest set de date istorice are 626 de observații din 44 de state americane, din perioada 1998–2012, cu câte un rând pentru fiecare combinație stat raportor/– an. Acoperirea variază de la un an la altul. Prețurile sunt exprimate în USD nominali per livră (neajustați în funcție de inflație); producția este măsurată în livre, iar randamentul în livre per colonie. Aceste observații pot evidenția asocieri, dar nu pot stabili ce a cauzat schimbările în sănătatea albinelor și nici nu descriu situația de astăzi.

Puteți analiza cum variază producția și prețul în cadrul unui stat sau puteți compara randamentul per colonie între state. Perioada se suprapune cu relatările despre [sindromul colapsului coloniilor](https://npic.orst.edu/envir/ccd.html), dar acest set de date nu conține măsurători directe ale acestui sindrom, ale bolilor sau ale sănătății fiecărei albine.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/22)

În această lecție, puteți folosi Seaborn, pe care l-ați folosit și înainte, ca bibliotecă utilă pentru vizualizarea relațiilor dintre variabile. Deosebit de interesantă este utilizarea funcției Seaborn `relplot` care permite crearea rapidă a diagramelor de dispersie și a diagramelor liniare pentru vizualizarea „[relațiilor statistice](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, ajutând cercetătorii de date să înțeleagă mai bine cum se raportează variabilele unele la altele.

## Diagrame de dispersie

Folosiți o diagramă de dispersie pentru a arăta cum a evoluat prețul mierii de la un an la altul, pentru fiecare stat. Seaborn, folosind `relplot`, grupează convenabil datele statelor și afișează puncte de date atât pentru date categorice, cât și pentru cele numerice. 

Să începem prin a importa datele și Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Veți observa că datele despre miere au câteva coloane interesante, inclusiv anul și prețul per livră. Să explorăm aceste date, grupate după statul american:

| stat | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Creați o diagramă de dispersie simplă pentru a arăta relația dintre prețul mierii per livră și statul american de proveniență. Faceți `y` axa suficient de înaltă pentru a afișa toate statele:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![diagrama de dispersie 1](../../../../translated_images/ro/scatter1.5e1aa5fd6706c5d1.webp)

Acum, afișați aceleași date folosind o paletă de culori inspirată de miere, pentru a arăta cum evoluează prețul de-a lungul anilor. Puteți face acest lucru adăugând un parametru „hue” pentru a afișa schimbarea de la un an la altul:

> ✅ Pentru valori ordonate, precum anii, alegeți o paletă secvențială cu o trecere clară de la nuanțe deschise la închise. Consultați [ghidul Seaborn pentru paletele de culori](https://seaborn.pydata.org/tutorial/color_palettes.html). Păstrați legenda și o alternativă tabelară; culoarea, singură, nu este accesibilă tuturor cititorilor.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![diagrama de dispersie 2](../../../../translated_images/ro/scatter2.c0041a58621ca702.webp)

Verificați valorile efective ale unui stat, în loc să vă bazați doar pe culori. Prețul nominal din Arizona este mai mare la sfârșitul perioadei decât la început, dar nu crește în fiecare an:

| stat | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


O altă modalitate de a codifica anul este prin dimensiunea punctelor, nu prin culoare. Punctele mai mari reprezintă ani mai târzii, nu prețuri mai mari; poziția orizontală indică în continuare prețul. O legendă a dimensiunilor îi ajută pe cititori să distingă cele două codificări:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Puteți vedea cum dimensiunea punctelor crește treptat.

![diagrama de dispersie 3](../../../../translated_images/ro/scatter3.3c160a3d1dcb36b3.webp)

Ar putea schimbările producției să ajute la explicarea tiparelor de preț? Este o întrebare de investigat, nu o concluzie. Aceste înregistrări, singure, nu pot separa efectele ofertei, cererii, inflației, schimbărilor de raportare sau ale mediului. Începeți prin a compara rezumatele anuale.

## Diagrame liniare

Întrebare: Există o creștere clară a prețului mierii per livră de la un an la altul? Cel mai simplu mod de a afla este să creați o singură diagramă liniară:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Prețul mediu pe stat crește, în general, pe parcursul întregii perioade, dar nu în fiecare an. De exemplu, crește de la aproximativ $1.37/livre în 2002 la $1.49/livre în 2003, apoi scade la $1.28/livre în 2004. Numărul statelor raportoare se schimbă, de asemenea, de la 44 la 41 în 2004.

![diagrama liniară 1](../../../../translated_images/ro/line1.f36eb465229a3b1f.webp)

✅ Agregăm explicit înainte de reprezentarea grafică: `mean_price` este media neponderată a prețurilor raportate de state, nu un preț național ponderat în funcție de producție. `totalprod` și `numcol` sunt totaluri calculate pentru statele raportoare. `yieldpercol` este producția totală împărțită la numărul total de colonii (un randament ponderat în funcție de numărul de colonii). `estimator=None, errorbar=None` împiedică o a doua agregare sau o bandă de încredere bootstrap. Un interval în jurul mediei pe state nu ar exprima incertitudinea privind un total național. Consultați [tutorialul Seaborn despre relații](https://seaborn.pydata.org/tutorial/relational.html).

A crescut sau a scăzut producția de miere raportată de state din 2002 până în 2003? Comparați totalurile anuale:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![diagrama liniară 2](../../../../translated_images/ro/line2.a5b3493dc01058af.webp)

Producția crește de la 171.265.000 lb în 2002 la 181.372.000 lb în 2003, cu 44 de state raportoare în ambii ani. Atât producția, cât și prețul mediu pe stat au crescut în acel interval; explicația simplistă „mai puțină producție înseamnă un preț mai mare” nu descrie această comparație.

Această comparație nu identifică cauza schimbării de preț. Apoi, analizați observațiile la nivel de stat pentru a vedea ce tipare sunt ascunse de totalurile anuale.

## Grile de fațete

O **grilă de fațete** repetă aceeași diagramă în panouri separate pentru grupuri de observații. Aici, fiecare panou prezintă un an, folosind aceleași variabile și scări pe axe, ceea ce facilitează comparațiile. Cincisprezece panouri anuale sunt deja multe: evitați să împărțiți datele atât după stat, cât și după an, cu excepția cazului în care cititorii pot urmări în continuare rezultatul.

Creați o grilă de fațete folosind în continuare `relplot` conform recomandării din [documentația Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Fiecare punct reprezintă o observație stat/– an. Nu uniți state diferite printr-o linie: nu există o succesiune naturală a acestora pe această axă. Comparați randamentul și numărul de colonii pentru fiecare an, cu trei fațete pe rând:

![grilă de fațete](../../../../translated_images/ro/facet.6a34851dcd540050.webp)

Căutați state cu un număr de colonii sau randamente neobișnuit de mari și verificați în tabel orice punct de interes. Panourile care seamănă nu demonstrează că situația a rămas neschimbată.

## Diagrame liniare cu două axe

O **diagramă liniară cu două axe** folosește o singură axă orizontală, dar câte o scară verticală separată pentru fiecare serie. Funcția [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) din Matplotlib vă permite să comparați numărul total de colonii cu randamentul per colonie, care au unități diferite. Citiți fiecare linie raportând-o la propria axă etichetată:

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

![diagrame suprapuse](../../../../translated_images/ro/dual-line.a4c28ce659603fab.webp)

Axele duble au scări alese independent: intersecțiile nu indică valori egale și nici o relație cauzală. Încercați diagrame separate, aliniate vertical, ca alternativă mai puțin ambiguă. Imaginile istorice de mai sus ilustrează versiuni anterioare; exemplele executabile prezintă acum totaluri explicite pentru statele raportoare, randamentul ponderat și fațetele diagramelor de dispersie. Interpretați doar perioada 1998–2012 și verificați `annual['states']` schimbările de acoperire.

Hai, albine, hai!!

🐝❤️

## 🚀 Provocare

În această lecție, ați aflat mai multe despre alte utilizări ale diagramelor de dispersie și ale grilelor de diagrame liniare, inclusiv ale grilelor de fațete. Încercați să creați o grilă de fațete folosind un alt set de date, poate unul folosit înainte de aceste lecții. Observați cât timp vă ia să o creați și cât de atent trebuie să fiți la numărul de grile pe care le generați folosind aceste tehnici.

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Recapitulare și studiu individual

Diagramele liniare pot fi simple sau destul de complexe. Citiți puțin în [documentația Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) despre diferitele modalități de a le construi. Încercați să îmbunătățiți diagramele liniare create în această lecție folosind și alte metode enumerate în documentație.

## Temă

[Scufundați-vă în stup](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->