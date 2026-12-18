# Vizualizácia vzťahov: všetko o mede 🍯

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizácia vzťahov – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Pokračujme v príkladoch zameraných na prírodu a preskúmajme vzťahy medzi produkciou medu, počtom včelstiev, výnosom a cenou pomocou súboru údajov odvodeného od [Ministerstva poľnohospodárstva Spojených štátov](https://www.nass.usda.gov/About_NASS/index.php). Riadky opisujú štáty a roky, nie druhy medu.

Tento historický súbor údajov obsahuje 626 pozorovaní zo 44 štátov USA z rokov 1998 – 2012, pričom každý riadok predstavuje jeden vykazovaný štát v danom/roku. Pokrytie sa v jednotlivých rokoch líši. Ceny sú nominálne USD za libru (a nie sú upravené o infláciu); produkcia sa meria v librách a výnos v librách na včelstvo. Tieto pozorovania môžu poukázať na súvislosti, ale nedokážu určiť príčiny zmien zdravotného stavu včiel ani opísať dnešnú situáciu.

Môžete sa pýtať, ako sa v rámci jedného štátu mení produkcia a cena, alebo porovnať výnos na jedno včelstvo medzi štátmi. Toto obdobie sa prekrýva so správami o [syndróme kolapsu včelstiev](https://npic.orst.edu/envir/ccd.html), ale tento súbor údajov neobsahuje priame ukazovatele tohto syndrómu, chorôb ani zdravotného stavu jednotlivých včiel.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/22)

V tejto lekcii môžete použiť knižnicu Seaborn, ktorú už poznáte a ktorá je vhodná na vizualizáciu vzťahov medzi premennými. Zaujímavé je najmä použitie `relplot` funkcie, ktorá umožňuje rýchlo vizualizovať pomocou bodových a čiarových grafov „[štatistické vzťahy](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)“, vďaka čomu môže dátový vedec lepšie pochopiť, ako spolu premenné súvisia.

## Bodové grafy

Pomocou bodového grafu znázornite, ako sa cena medu menila v jednotlivých rokoch v každom štáte. Seaborn pomocou `relplot`pohodlne zoskupí údaje podľa štátu a zobrazí dátové body pre kategorické aj číselné údaje. 

Začnime načítaním údajov a knižnice Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Všimnite si, že údaje o mede obsahujú niekoľko zaujímavých stĺpcov vrátane roku a ceny za libru. Preskúmajme tieto údaje zoskupené podľa štátov USA:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Vytvorte základný bodový graf, ktorý znázorní vzťah medzi cenou medu za libru a štátom jeho pôvodu v USA. Nastavte výšku `y` osi tak, aby sa zobrazili všetky štáty:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![bodový graf 1](../../../../translated_images/sk/scatter1.5e1aa5fd6706c5d1.webp)

Teraz zobrazte tie isté údaje pomocou farebnej škály odtieňov medu, aby ste znázornili, ako sa cena v priebehu rokov mení. Dosiahnete to pridaním parametra „hue“, ktorý zobrazí zmenu v jednotlivých rokoch:

> ✅ Pri usporiadaných hodnotách, ako je rok, vyberte sekvenčnú paletu s jasným prechodom od svetlých po tmavé odtiene. Pozrite si [príručku Seaborn o farebných paletách](https://seaborn.pydata.org/tutorial/color_palettes.html). Ponechajte legendu a aj tabuľkovú alternatívu; farby samy osebe nie sú prístupné každému čitateľovi.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![bodový graf 2](../../../../translated_images/sk/scatter2.c0041a58621ca702.webp)

Overte si skutočné hodnoty konkrétneho štátu a nespoliehajte sa len na farby. Nominálna cena v Arizone je na konci obdobia vyššia než na jeho začiatku, ale nerastie každý rok:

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


Rok možno znázorniť aj veľkosťou bodov namiesto farby. Väčšie body predstavujú neskoršie roky, nie vyššie ceny; vodorovná poloha stále znázorňuje cenu. Legenda veľkostí pomáha čitateľom rozlíšiť tieto dve vizuálne premenné:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Vidíte, že veľkosť bodov sa postupne zväčšuje.

![bodový graf 3](../../../../translated_images/sk/scatter3.3c160a3d1dcb36b3.webp)

Mohli by zmeny v produkcii pomôcť vysvetliť cenové vzorce? Je to otázka na preskúmanie, nie záver. Tieto záznamy samy osebe nedokážu oddeliť vplyv ponuky, dopytu, inflácie, zmien vo vykazovaní ani environmentálnych vplyvov. Začnite porovnaním ročných súhrnov.

## Čiarové grafy

Otázka: Dochádza k jednoznačnému medziročnému rastu ceny medu za libru? Najjednoduchšie to zistíte vytvorením jediného čiarového grafu:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Priemerná cena v jednotlivých štátoch vo všeobecnosti počas celého obdobia rastie, ale nie každý rok. Napríklad vzrastie z približne $1.37/za libru v roku 2002 na $1.49/za libru v roku 2003 a potom klesne na $1.28/za libru v roku 2004. Počet štátov, ktoré poskytli údaje, sa v roku 2004 tiež zmenil zo 44 na 41.

![čiarový graf 1](../../../../translated_images/sk/line1.f36eb465229a3b1f.webp)

✅ Pred vykreslením údaje výslovne agregujeme: `mean_price` je nevážený priemer cien vykázaných jednotlivými štátmi, nie celoštátna cena vážená podľa produkcie. `totalprod` a `numcol` sú súčty za vykazujúce štáty. `yieldpercol` je celková produkcia vydelená celkovým počtom včelstiev (výnos vážený počtom včelstiev). `estimator=None, errorbar=None` zabráni ďalšej agregácii alebo bootstrapovému intervalu spoľahlivosti. Interval okolo priemeru štátov by nevyjadroval neistotu týkajúcu sa celoštátneho súčtu. Pozrite si [návod Seaborn na relačné grafy](https://seaborn.pydata.org/tutorial/relational.html).

Vzrástla alebo klesla produkcia medu vo vykazujúcich štátoch v období od roku 2002 do roku 2003? Porovnajte ročné súčty:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![čiarový graf 2](../../../../translated_images/sk/line2.a5b3493dc01058af.webp)

Produkcia vzrástla zo 171 265 000 lb v roku 2002 na 181 372 000 lb v roku 2003; v oboch rokoch poskytlo údaje 44 štátov. V tomto období vzrástla produkcia aj priemerná cena v jednotlivých štátoch, takže jednoduché vysvetlenie „nižšia produkcia znamená vyššiu cenu“ tento prípad nevystihuje.

Toto porovnanie neurčuje príčinu zmeny ceny. Ďalej preskúmajte údaje na úrovni jednotlivých štátov a zistite, ktoré vzorce sa strácajú v ročných súčtoch.

## Mriežky grafov podľa kategórií

Mriežka **grafov podľa kategórií** opakuje ten istý graf v samostatných paneloch pre rôzne skupiny pozorovaní. Každý panel tu zobrazuje jeden rok s rovnakými premennými osí a rovnakými mierkami, čo uľahčuje porovnávanie. Pätnásť ročných panelov je už dosť veľa: nerozdeľujte údaje zároveň podľa štátu aj roku, pokiaľ čitatelia stále dokážu výsledok sledovať.

Vytvorte mriežku grafov podľa kategórií a naďalej používajte `relplot` podľa odporúčania v [dokumentácii Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Každý bod predstavuje pozorovanie za jeden štát a/rok. Neprepájajte rôzne štáty čiarou: na tejto osi nemajú prirodzené poradie. Porovnajte výnos a počet včelstiev v jednotlivých rokoch a zobrazte tri panely v každom riadku:

![mriežka grafov podľa kategórií](../../../../translated_images/sk/facet.6a34851dcd540050.webp)

Hľadajte štáty s nezvyčajne vysokým počtom včelstiev alebo výnosom a každý zaujímavý bod overte v tabuľke. Podobne vyzerajúce panely nedokazujú, že podmienky zostali nezmenené.

## Grafy s dvoma čiarami

Čiarový graf s **dvoma osami** má jednu spoločnú vodorovnú os, ale pre každý rad používa samostatnú zvislú mierku. Funkcia Matplotlib [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) umožňuje porovnať celkový počet včelstiev s výnosom na jedno včelstvo, hoci tieto veličiny majú odlišné jednotky. Každú čiaru odčítajte podľa jej vlastnej označenej osi:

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

![prekryté grafy](../../../../translated_images/sk/dual-line.a4c28ce659603fab.webp)

Osi majú nezávisle zvolené mierky: priesečníky neznamenajú rovnaké hodnoty ani príčinnú súvislosť. Ako menej nejednoznačnú alternatívu skúste samostatné zvislo zarovnané grafy. Historické obrázky vyššie znázorňujú staršie verzie; spustiteľné príklady teraz zobrazujú výslovne vypočítané súčty za štáty, vážený výnos a bodové grafy v mriežke podľa kategórií. Interpretujte iba obdobie rokov 1998 – 2012 a overte si `annual['states']` zmeny v pokrytí údajmi.

Do toho, včielky!!

🐝❤️

## 🚀 Výzva

V tejto lekcii ste sa dozvedeli viac o ďalších možnostiach využitia bodových grafov a čiarových mriežok vrátane mriežok grafov podľa kategórií. Skúste vytvoriť takúto mriežku pomocou iného súboru údajov, možno niektorého, ktorý ste použili v predchádzajúcich lekciách. Všímajte si, ako dlho jej vytvorenie trvá a prečo je dôležité dôkladne zvážiť, koľko mriežok pomocou týchto techník vytvoríte.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Opakovanie a samostatné štúdium

Čiarové grafy môžu byť jednoduché aj pomerne zložité. Prečítajte si niečo o rôznych možnostiach ich tvorby v [dokumentácii Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) . Skúste čiarové grafy z tejto lekcie vylepšiť pomocou ďalších metód uvedených v dokumentácii.

## Zadanie

[Ponorte sa do úľa](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->