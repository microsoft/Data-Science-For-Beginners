# Vizualizacija odnosa: sve o medu 🍯

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizacija odnosa – _Sketchnote autorice [@nitya](https://twitter.com/nitya)_ |

Nastavljajući primjere usmjerene na prirodu, istražite odnose između proizvodnje meda, broja pčelinjih zajednica, prinosa i cijene pomoću skupa podataka izvedenog iz podataka [Ministarstva poljoprivrede Sjedinjenih Američkih Država](https://www.nass.usda.gov/About_NASS/index.php). Redci opisuju savezne države i godine, a ne vrste meda.

Ovaj povijesni skup podataka sadrži 626 opažanja iz 44 savezne države SAD-a u razdoblju od 1998. do 2012., pri čemu svaki redak predstavlja jednu saveznu državu za koju su podaci prijavljeni/godinu. Pokrivenost se razlikuje od godine do godine. Cijene su nominalni iznosi u američkim dolarima po funti (i nisu prilagođene inflaciji); proizvodnja se mjeri u funtama, a prinos u funtama po pčelinjoj zajednici. Ova opažanja mogu pokazati povezanosti, ali ne mogu utvrditi što je uzrokovalo promjene u zdravlju pčela niti opisati današnje stanje.

Možete istražiti kako se proizvodnja i cijena mijenjaju unutar pojedine savezne države ili usporediti prinos po pčelinjoj zajednici među saveznim državama. Razdoblje se preklapa s izvješćima o [poremećaju propadanja pčelinjih zajednica](https://npic.orst.edu/envir/ccd.html), no ovaj skup podataka ne sadrži izravne mjere tog poremećaja, bolesti ni zdravlja pojedinačnih pčela.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/22)

U ovoj lekciji možete upotrijebiti Seaborn, koji ste već koristili, kao dobru biblioteku za vizualizaciju odnosa među varijablama. Posebno je zanimljiva upotreba Seabornove `relplot` funkcije koja omogućuje brzu vizualizaciju „[statističkih odnosa](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)” pomoću raspršenih i linijskih dijagrama, što podatkovnim znanstvenicima olakšava razumijevanje međusobnih odnosa varijabli.

## Dijagrami raspršenja

Dijagramom raspršenja prikažite kako se cijena meda mijenjala iz godine u godinu u svakoj saveznoj državi. Seaborn pomoću `relplot`praktično grupira podatke o saveznim državama i prikazuje podatkovne točke za kategoričke i numeričke podatke. 

Započnimo uvozom podataka i biblioteke Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Primijetit ćete da podaci o medu sadrže nekoliko zanimljivih stupaca, uključujući godinu i cijenu po funti. Istražimo te podatke grupirane prema saveznoj državi SAD-a:

| savezna država | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Izradite osnovni dijagram raspršenja koji prikazuje odnos između cijene meda po funti i savezne države SAD-a iz koje potječe. Podesite `y` os tako da bude dovoljno visoka za prikaz svih saveznih država:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![dijagram raspršenja 1](../../../../translated_images/hr/scatter1.5e1aa5fd6706c5d1.webp)

Sada prikažite iste podatke paletom boja meda kako biste prikazali promjenu cijene tijekom godina. To možete učiniti dodavanjem parametra 'hue', kojim se prikazuje promjena iz godine u godinu:

> ✅ Za uređene vrijednosti, primjerice godine, odaberite sekvencijalnu paletu s jasnim prijelazom od svijetlih prema tamnim tonovima. Pogledajte [Seabornov vodič za palete boja](https://seaborn.pydata.org/tutorial/color_palettes.html). Zadržite legendu i tablični prikaz kao alternativu; boja sama po sebi nije pristupačna svakom čitatelju.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![dijagram raspršenja 2](../../../../translated_images/hr/scatter2.c0041a58621ca702.webp)

Provjerite stvarne vrijednosti za pojedinu saveznu državu umjesto da se oslanjate samo na boje. Nominalna cijena u Arizoni na kraju razdoblja viša je nego na početku, ali ne raste svake godine:

| savezna država | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Drugi način prikaza godine jest veličinom točke umjesto bojom. Veće točke predstavljaju kasnije godine, a ne više cijene; vodoravni položaj i dalje prikazuje cijenu. Legenda veličine pomaže čitateljima razlikovati ta dva načina prikaza:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Možete vidjeti kako se točke postupno povećavaju.

![dijagram raspršenja 3](../../../../translated_images/hr/scatter3.3c160a3d1dcb36b3.webp)

Mogu li promjene u proizvodnji pomoći objasniti obrasce cijena? To je pitanje za istraživanje, a ne zaključak. Samo ovi zapisi ne mogu razlučiti učinke ponude, potražnje, inflacije, promjena u izvješćivanju ili okolišnih čimbenika. Započnite usporedbom godišnjih sažetaka.

## Linijski dijagrami

Pitanje: Postoji li jasan godišnji rast cijene meda po funti? Najlakše ćete to utvrditi izradom jednog linijskog dijagrama:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Prosječna cijena po saveznim državama općenito raste tijekom cijelog razdoblja, ali ne svake godine. Primjerice, raste s otprilike $1.37/po funti 2002. na $1.49/po funti 2003., a zatim pada na $1.28/po funti 2004. Broj saveznih država koje su prijavile podatke također se mijenja, s 44 na 41 u 2004.

![linijski dijagram 1](../../../../translated_images/hr/line1.f36eb465229a3b1f.webp)

✅ Prije prikaza izričito agregiramo podatke: `mean_price` neponderirani je prosjek cijena u saveznim državama koje su prijavile podatke, a ne nacionalna cijena ponderirana proizvodnjom. `totalprod` i `numcol` zbrojevi su za savezne države koje su prijavile podatke. `yieldpercol` ukupna je proizvodnja podijeljena ukupnim brojem pčelinjih zajednica (prinos ponderiran brojem pčelinjih zajednica). `estimator=None, errorbar=None` sprječava dodatnu agregaciju ili interval pouzdanosti dobiven ponovnim uzorkovanjem. Interval oko prosjeka cijena saveznih država ne bi prikazivao nesigurnost nacionalnog ukupnog iznosa. Pogledajte [Seabornov vodič za relacijske dijagrame](https://seaborn.pydata.org/tutorial/relational.html).

Je li se proizvodnja meda u saveznim državama koje su prijavile podatke povećala ili smanjila od 2002. do 2003.? Usporedite godišnje zbrojeve:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![linijski dijagram 2](../../../../translated_images/hr/line2.a5b3493dc01058af.webp)

Proizvodnja se povećala s 171 265 000 lb u 2002. na 181 372 000 lb u 2003., a u obje su godine podatke prijavile 44 savezne države. Tijekom tog razdoblja porasle su i proizvodnja i prosječna cijena po saveznoj državi; jednostavno objašnjenje „manja proizvodnja znači višu cijenu” ne opisuje ovu usporedbu.

Ova usporedba ne otkriva uzrok promjene cijene. Zatim pregledajte opažanja na razini saveznih država kako biste vidjeli koji su obrasci skriveni godišnjim zbrojevima.

## Mreže faseta

Mreža **faseta** ponavlja isti grafikon u zasebnim panelima za različite skupine opažanja. Ovdje svaki panel prikazuje jednu godinu s istim varijablama i mjerilima osi, što olakšava usporedbu. Petnaest godišnjih panela već je mnogo: nemojte dijeliti podatke i prema saveznoj državi i prema godini osim ako čitatelji i dalje mogu pratiti prikaz.

Izradite mrežu faseta nastavkom upotrebe `relplot` kako preporučuje [dokumentacija Seaborna](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Svaka točka predstavlja opažanje za jednu saveznu državu i/godinu. Nemojte povezivati različite savezne države linijom: njihov redoslijed na ovoj osi nije prirodno određen. Usporedite prinos i broj pčelinjih zajednica za svaku godinu, s tri fasete u svakom retku:

![mreža faseta](../../../../translated_images/hr/facet.6a34851dcd540050.webp)

Potražite savezne države s neuobičajeno velikim brojem pčelinjih zajednica ili prinosom te svaki zanimljivi podatak provjerite u tablici. Sličnost panela ne dokazuje da se uvjeti nisu mijenjali.

## Dijagrami s dvjema linijama

Dijagram **s dvjema osima** ima jednu zajedničku vodoravnu os, ali svakoj seriji dodjeljuje zasebno okomito mjerilo. Matplotlibov [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) omogućuje usporedbu ukupnog broja pčelinjih zajednica s prinosom po pčelinjoj zajednici, koji se izražavaju u različitim mjernim jedinicama. Svaku liniju čitajte prema njezinoj zasebno označenoj osi:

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

![preklopljeni dijagrami](../../../../translated_images/hr/dual-line.a4c28ce659603fab.webp)

Osi imaju neovisno odabrana mjerila: presijecanje ne znači jednake vrijednosti ni uzročnost. Kao manje dvosmislenu alternativu isprobajte zasebne, okomito poravnate grafikone. Povijesne slike iznad prikazuju ranije verzije; primjeri koji se sada mogu izvršavati prikazuju izričite zbrojeve za savezne države koje su prijavile podatke, ponderirani prinos i fasete raspršenja. Tumačite samo razdoblje od 1998. do 2012. i provjerite `annual['states']` promjene u pokrivenosti podacima.

Naprijed, pčele, naprijed!

🐝❤️

## 🚀 Izazov

U ovoj ste lekciji naučili nešto više o drugim načinima upotrebe dijagrama raspršenja i mreža linijskih grafikona, uključujući mreže faseta. Pokušajte izraditi mrežu faseta koristeći neki drugi skup podataka, možda onaj koji ste upotrebljavali prije ovih lekcija. Obratite pozornost na to koliko je vremena potrebno za izradu i na to da morate pažljivo razmotriti koliko mreža trebate nacrtati primjenom tih tehnika.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ponavljanje i samostalno učenje

Linijski dijagrami mogu biti jednostavni ili prilično složeni. Pročitajte nešto o tome u [dokumentaciji Seaborna](https://seaborn.pydata.org/generated/seaborn.lineplot.html) i raznim načinima na koje ih možete izraditi. Pokušajte poboljšati linijske dijagrame koje ste izradili u ovoj lekciji drugim metodama navedenima u dokumentaciji.

## Zadatak

[Zaronite u košnicu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->