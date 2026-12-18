# Vizualizace veličin

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizace veličin – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V této lekci použijete Python k porovnávání měření a počítání kategorií v datové sadě druhů ptáků z Minnesoty. Každý ze 443 řádků popisuje druh, nikoli jednotlivého ptáka nebo průzkum populace. Prozkoumáte také podezřelá měření, místo abyste předpokládali, že připravená datová sada neobsahuje chyby.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Pozorování rozpětí křídel pomocí Matplotlibu

Skvělou knihovnou pro tvorbu jednoduchých i propracovaných grafů a diagramů různých druhů je [Matplotlib](https://matplotlib.org/stable/index.html). Obecně proces vykreslování dat pomocí těchto knihoven zahrnuje určení částí datového rámce, které chcete použít, provedení potřebných transformací dat, přiřazení hodnot osám x a y, rozhodnutí o typu grafu a jeho následné zobrazení. Matplotlib nabízí širokou škálu vizualizací, ale v této lekci se zaměříme na ty nejvhodnější pro vizualizaci množství: spojnicové grafy, bodové grafy a sloupcové grafy.

> ✅ Vyberte graf, který nejlépe odpovídá struktuře vašich dat a příběhu, který chcete vyprávět. 
>
> - K analýze trendů v čase: spojnicový graf
> - K porovnání hodnot kategorií: sloupcový graf nebo graf se svislými sloupci
> - K znázornění vztahu částí k celku: výsečový graf
> - K znázornění číselného rozdělení: histogram nebo krabicový graf
> - K zobrazení vztahů mezi dvěma měřeními: bodový graf

Pokud máte datovou sadu a potřebujete zjistit, kolik určité položky obsahuje, jedním z prvních úkolů bude prohlédnout si její hodnoty. 

✅ Pro Matplotlib jsou k dispozici velmi dobré „taháky“ [zde](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Vytvořte spojnicový graf hodnot rozpětí křídel ptáků

Otevřete `notebook.ipynb` soubor v kořenové složce této složky lekce a přidejte buňku.

> Poznámka: data jsou uložena v kořenové složce tohoto repozitáře ve složce `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Tato data jsou kombinací textu a čísel:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vykresleme hodnot maximálního rozpětí křídel. Tato první čára propojuje řádky v pořadí, v jakém jsou v datové sadě, nikoli v časovém pořadí: spojovací úseky slouží jen jako ukázka vykreslení a nedokládají žádný trend. Délky a rozpětí křídel se uvádějí v centimetrech (cm), hmotnost těla v gramech (g); podezřelé hodnoty prozkoumáme níže.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maximální rozpětí křídel](../../../../translated_images/cs/max-wingspan-02.e79fd847b2640b89.webp)

Čeho jste si všimli jako prvního? Zdá se, že tu je alespoň jedna odlehlá hodnota – to je opravdu velké rozpětí křídel! Rozpětí křídel 2 300 centimetrů odpovídá 23 metrům – potulují se po Minnesotě ptakoještěři? Pojďme to prozkoumat.

Tyto neobvyklé hodnoty byste mohli najít seřazením měření v Excelu. Zde v jejich zkoumání pokračujte přímo v grafu; neprovádějte opravy, dokud neověříte zdroj a jednotky.

Přidejte popisky osy x, aby bylo vidět, o jaké ptáky jde:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![rozpětí křídel s popisky](../../../../translated_images/cs/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

I když jsou popisky otočené o 45 stupňů, je jich příliš mnoho a nedají se přečíst. Zkusme jiný postup: popišme pouze odlehlé hodnoty a umístěme popisky dovnitř grafu. Více prostoru pro popisky získáte pomocí bodového grafu:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Co se tu děje? Použili jste `tick_params` ke skrytí popisků dole a pak jste vytvořili cyklus přes datovou sadu ptáků. Vykreslením grafu pomocí malých modrých koleček prostřednictvím `bo`, jste vyhledali ptáky s maximálním rozpětím křídel nad 500 a v takovém případě zobrazili vedle tečky jejich popisek. Popisky jste na ose y mírně posunuli (`y * (1 - 0.05)`) a jako popisek použili název ptáka.

Na co jste přišli?

![odlehlé hodnoty](../../../../translated_images/cs/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrujte data

Orel bělohlavý a sokol prériový mají zaznamenané neobvykle velké rozpětí křídel. Odlehlá hodnota **odlehlá hodnota** je hodnota, která se výrazně liší od většiny ostatních; může jít o nesoulad jednotek, chybu při zaznamenávání nebo skutečné pozorování. Samotný graf nám neřekne, o kterou možnost jde. Pro srovnání vykreslete graf, ve kterém tyto dva druhy dočasně vynecháte:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Tento graf dočasně vynechává dvě podezřelé hodnoty rozpětí křídel; nemění `birds`. Před opravou měření ověřte jednotky ve zdroji. Pro počítání a délky ponechte všechny ptáky, protože na těchto hodnotách rozpětí křídel nezávisí.

![bodový graf rozpětí křídel](../../../../translated_images/cs/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Teď, když se zbývající rozpětí křídel porovnávají snáze, vraťte se k úplné datové sadě a podívejte se na další otázky.

Spojnicové a bodové grafy mohou zobrazovat informace o hodnotách dat a jejich rozdělení; nás však zajímají také samotné hodnoty obsažené v této datové sadě. Můžete vytvořit vizualizace, které zodpoví následující otázky o počtech:

> - Kolik uvedených druhů patří do jednotlivých kategorií ptáků?
> - Kolik uvedených druhů má jednotlivé zaznamenané stavy ochrany?
> - Kolik uvedených druhů patří do jednotlivých rodů nebo řádů (skupin biologické klasifikace)?

## Prozkoumejte sloupcové grafy

Sloupcové grafy se hodí, když potřebujete zobrazit skupiny dat. Prozkoumejme kategorie ptáků v této datové sadě a zjistěme, která z nich je podle počtu nejčastější.

V souboru notebooku vytvořte základní sloupcový graf.

✅ Pro počítání kategorií použijte všech 443 záznamů druhů. Podezřelé rozpětí křídel nezneplatňuje kategorii daného druhu.

Vyberte veličinu s jednou jasnou jednotkou. Spočítejte druhy v jednotlivých kategoriích, místo abyste skládali délky a hmotnosti, které nelze smysluplně sčítat:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Na vodorovné ose se tísní příliš mnoho názvů kategorií. Otočte sloupce vodorovně, aby se popisky četly snáze, aniž by se změnily počty.

✅ Všimněte si, že k práci s daty používáte Pandas a vykreslování grafu pak přenecháte Matplotlibu.

Protože je kategorií mnoho, umístěte jejich popisky na svislou osu a použijte vodorovné sloupce:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategorie a délka](../../../../translated_images/cs/category-counts-02.0b9a0a4de42275ae.webp)

Kategorie kachen/hus/a vodního ptactva má nejvíce uvedených druhů: 45. Neznamená to, že v Minnesotě žije nejvíce jednotlivých ptáků právě v této kategorii; datová sada početnost neměří. Uveďte počty kategorií v tabulce vedle grafu, aby čtenáři mohli zjistit přesné hodnoty, aniž by se museli spoléhat na obrázek.

✅ Zkuste v této datové sadě spočítat i jiné věci. Překvapilo vás něco?

## Porovnávání dat

Můžete vyzkoušet různá porovnání skupinových dat vytvořením nových os. Zkuste porovnat hodnotu MaxLength ptáka podle jeho kategorie:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![porovnávání dat](../../../../translated_images/cs/category-length-02.7304bf519375c980.webp)

Porovnejte hodnoty s tím, co o těchto ptácích očekáváte, ale než výsledku uvěříte, zkontrolujte tabulku. Graf, který vypadá věrohodně, nedokazuje, že jsou správná i podkladová měření.

Zajímavější vizualizace pomocí sloupcových grafů můžete vytvořit překrytím dat. Zkusme pro danou kategorii ptáků překrýt minimální a maximální délku:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Každá kategorie má jeden sloupec pro nejvyšší maximální hodnotu a další pro nejnižší minimální hodnotu. Tyto krajní hodnoty mohou pocházet od různých druhů, takže rozdíl nepředstavuje rozsah růstu jednoho ptáka. Historické obrázky zobrazují starší verze; v aktuálním kódu použijte výslovně uvedenou agregaci a legendu.

![překryté hodnoty](../../../../translated_images/cs/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Výzva

Tato datová sada o ptácích nabízí velké množství informací o různých typech ptáků v konkrétním ekosystému. Zkuste na internetu najít další datové sady zaměřené na ptáky. Procvičte si tvorbu grafů a diagramů s těmito daty a objevte skutečnosti, které jste dosud neznali.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Opakování a samostudium

V této první lekci jste se dozvěděli, jak pomocí Matplotlibu vizualizovat veličiny. Prozkoumejte další způsoby práce s datovými sadami za účelem jejich vizualizace. [Plotly](https://github.com/plotly/plotly.py) je jedním z nástrojů, kterým se v těchto lekcích věnovat nebudeme, proto se podívejte, co nabízí.

## Zadání

[Spojnicové, bodové a sloupcové grafy](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->