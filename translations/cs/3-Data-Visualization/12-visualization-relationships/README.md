# Vizualizace vztahů: vše o medu 🍯

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizace vztahů – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Pokračujte v příkladech zaměřených na přírodu a prozkoumejte vztahy mezi produkcí medu, počtem včelstev, výnosem a cenou pomocí datové sady odvozené z údajů [Ministerstva zemědělství Spojených států](https://www.nass.usda.gov/About_NASS/index.php). Řádky popisují státy a roky, nikoli odrůdy medu.

Tato historická datová sada obsahuje 626 pozorování ze 44 států USA z let 1998–2012, přičemž každý řádek odpovídá jednomu vykazujícímu státu a/roku. Pokrytí se v jednotlivých letech liší. Ceny jsou nominální USD za libru (bez úpravy o inflaci); produkce se měří v librách a výnos v librách na včelstvo. Tato pozorování mohou ukázat souvislosti, ale nemohou určit příčinu změn zdraví včel ani popsat současnou situaci.

Můžete zkoumat, jak se v rámci jednoho státu mění produkce a cena, nebo porovnávat výnos na včelstvo mezi státy. Toto období se překrývá se zprávami o [syndromu zhroucení včelstev](https://npic.orst.edu/envir/ccd.html), ale tato datová sada neobsahuje přímé údaje o tomto syndromu, nemocech ani zdraví jednotlivých včel.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/22)

V této lekci můžete k vizualizaci vztahů mezi proměnnými použít Seaborn, se kterým jste se už dříve seznámili. Obzvlášť zajímavé je použití Seabornovy `relplot` funkce, která umožňuje rychle vizualizovat „[statistické vztahy](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)“ pomocí bodových a čárových grafů, jež datovým vědcům pomáhají lépe porozumět vztahům mezi proměnnými.

## Bodové grafy

Bodovým grafem zobrazte, jak se rok od roku měnila cena medu v jednotlivých státech. Seaborn pomocí `relplot`pohodlně seskupuje údaje o státech a zobrazuje datové body pro kategoriální i číselná data. 

Začněme importem dat a Seabornu:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Všimněte si, že údaje o medu obsahují několik zajímavých sloupců, například rok a cenu za libru. Prozkoumejme tato data seskupená podle států USA:

| stát | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | rok |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Vytvořte základní bodový graf znázorňující vztah mezi cenou medu za libru a státem jeho původu v USA. Nastavte `y` osu dostatečně vysokou, aby se zobrazily všechny státy:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![bodový graf 1](../../../../translated_images/cs/scatter1.5e1aa5fd6706c5d1.webp)

Nyní zobrazte stejná data pomocí barevné škály připomínající med, která ukáže, jak se cena v průběhu let měnila. Přidejte parametr „hue“, který znázorní změny v jednotlivých letech:

> ✅ Pro uspořádané hodnoty, jako jsou roky, zvolte sekvenční paletu s jasným přechodem od světlých k tmavým odstínům. Viz [průvodce Seabornem po barevných paletách](https://seaborn.pydata.org/tutorial/color_palettes.html). Ponechte legendu a tabulkovou alternativu; samotné barvy nejsou přístupné všem čtenářům.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![bodový graf 2](../../../../translated_images/cs/scatter2.c0041a58621ca702.webp)

Ověřte skutečné hodnoty pro konkrétní stát a nespoléhejte se pouze na barvy. Nominální cena v Arizoně je na konci období vyšší než na jeho začátku, ale neroste každý rok:

| stát | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | rok |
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


Rok lze znázornit také velikostí bodů místo barvou. Větší body představují pozdější roky, nikoli vyšší ceny; vodorovná poloha stále ukazuje cenu. Legenda velikostí pomáhá čtenářům rozlišit obě vizuální proměnné:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Můžete vidět, jak se velikost bodů postupně zvětšuje.

![bodový graf 3](../../../../translated_images/cs/scatter3.3c160a3d1dcb36b3.webp)

Mohly by změny v produkci pomoci vysvětlit cenové vzorce? To je otázka k prozkoumání, nikoli závěr. Samotné tyto záznamy neumožňují oddělit vliv nabídky, poptávky, inflace, změn ve vykazování ani vliv životního prostředí. Začněte porovnáním ročních souhrnů.

## Čárové grafy

Otázka: Roste cena medu za libru rok od roku zřetelně? Nejjednodušeji to zjistíte vytvořením jediného čárového grafu:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Průměrná cena napříč státy v průběhu celého období obecně roste, ale ne každý rok. Například vzroste přibližně z $1.37/za libru v roce 2002 na $1.49/za libru v roce 2003, a poté klesne na $1.28/za libru v roce 2004. V roce 2004 se také počet vykazujících států změnil ze 44 na 41.

![čárový graf 1](../../../../translated_images/cs/line1.f36eb465229a3b1f.webp)

✅ Před vykreslením data výslovně agregujeme: `mean_price` je nevážený průměr cen ve vykazujících státech, nikoli celostátní cena vážená podle produkce. `totalprod` a `numcol` jsou součty za vykazující státy. `yieldpercol` je celková produkce dělená celkovým počtem včelstev (výnos vážený podle počtu včelstev). `estimator=None, errorbar=None` zabraňuje další agregaci nebo bootstrapovému intervalu spolehlivosti. Interval kolem průměru států by nevyjadřoval nejistotu ohledně celostátního součtu. Viz [tutoriál Seabornu o vztazích](https://seaborn.pydata.org/tutorial/relational.html).

Vzrostla, nebo klesla produkce medu ve vykazujících státech mezi lety 2002 a 2003? Porovnejte roční součty:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![čárový graf 2](../../../../translated_images/cs/line2.a5b3493dc01058af.webp)

Produkce vzrostla ze 171 265 000 lb v roce 2002 na 181 372 000 lb v roce 2003, přičemž v obou letech vykazovalo údaje 44 států. Během tohoto období vzrostla produkce i průměrná cena napříč státy; jednoduché vysvětlení „nižší produkce znamená vyšší cenu“ tento příklad nevystihuje.

Toto srovnání neurčuje příčinu změny ceny. Dále prozkoumejte pozorování na úrovni jednotlivých států a zjistěte, které vzorce roční součty skrývají.

## Mřížky dílčích grafů

Mřížka **dílčích grafů** opakovaně zobrazuje stejný graf v samostatných panelech pro skupiny pozorování. Zde každý panel zobrazuje jeden rok se stejnými proměnnými a měřítky os, což usnadňuje srovnávání. Patnáct ročních panelů je už hodně: nerozdělujte data podle státu i roku zároveň, pokud čtenáři stále dokážou výsledky sledovat.

Vytvořte mřížku dílčích grafů a nadále používejte `relplot` podle doporučení v [dokumentaci Seabornu](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Každý bod představuje pozorování státu/a roku. Nespojujte různé státy čárou: na této ose nemají přirozené pořadí. Porovnejte výnos a počet včelstev v jednotlivých letech, vždy se třemi dílčími grafy v řádku:

![mřížka dílčích grafů](../../../../translated_images/cs/facet.6a34851dcd540050.webp)

Hledejte státy s neobvykle vysokým počtem včelstev nebo výnosem a případný zajímavý bod ověřte v tabulce. Podobně vypadající panely nedokazují, že se podmínky nezměnily.

## Grafy se dvěma čarami

Čárový graf se **dvěma osami** sdílí jednu vodorovnou osu, ale každé datové řadě přiřazuje vlastní svislé měřítko. Funkce [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) v Matplotlibu umožňuje porovnat celkový počet včelstev s výnosem na včelstvo, které mají různé jednotky. Každou čáru odečítejte podle její vlastní popsané osy:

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

![překrývající se grafy](../../../../translated_images/cs/dual-line.a4c28ce659603fab.webp)

Osy se dvěma měřítky mají nezávisle zvolená měřítka: průsečíky neznamenají stejné hodnoty ani příčinnou souvislost. Jako jednoznačnější alternativu zkuste samostatné svisle zarovnané grafy. Historické obrázky výše ilustrují starší verze; spustitelné příklady nyní zobrazují výslovné součty za vykazující státy, vážený výnos a bodové grafy v mřížce dílčích grafů. Vyvozujte závěry pouze pro období 1998–2012 a ověřte `annual['states']` změny v pokrytí dat.

Do toho, včelky!!

🐝❤️

## 🚀 Výzva

V této lekci jste se dozvěděli více o dalších možnostech použití bodových grafů a mřížek čárových grafů, včetně mřížek dílčích grafů. Zkuste vytvořit mřížku dílčích grafů s jinou datovou sadou, třeba s některou, kterou jste použili před těmito lekcemi. Všimněte si, jak dlouho jejich vytvoření trvá a na co si dát pozor při rozhodování, kolik mřížek těmito technikami vykreslit.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Opakování a samostudium

Čárové grafy mohou být jednoduché i poměrně složité. Přečtěte si něco v [dokumentaci Seabornu](https://seaborn.pydata.org/generated/seaborn.lineplot.html) o různých způsobech, jak je vytvářet. Zkuste čárové grafy vytvořené v této lekci vylepšit pomocí dalších metod uvedených v dokumentaci.

## Úkol

[Ponořte se do včelího úlu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->