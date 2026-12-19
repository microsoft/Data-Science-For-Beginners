# Vizualizace proporcí

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizace proporcí – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V této lekci budete vizualizovat **proporce**: počty kategorií vydělené celkovým počtem pozorování. Datová sada hub Agaricus/Lepiota obsahuje 8 124 hypotetických vzorků s 23 sloupci. Počet řádků nepředstavuje počet jedinečných druhů ani odhad jejich četnosti v přírodě.

Tyto vzorky slouží k výuce analýzy dat, nikoli k rozhodování, zda je skutečná houba bezpečná k jídlu. Porovnáte tři způsoby zobrazení částí celku:

- Výsečové grafy 🥧
- Prstencové grafy 🍩
- Vaflové grafy 🧇

> 💡 Prozkoumejte datovou sadu hub pomocí příkladů Matplotlib a PyWaffle v této lekci. Úložiště Microsoftu [Charticulator](https://github.com/microsoft/charticulator) je archivováno; jeho historické tutoriály nejsou povinnou ani udržovanou vzdělávací cestou.

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Seznamte se s houbami 🍄

Houby jsou velmi zajímavé. Naimportujme datovou sadu a prozkoumejme ji:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Zobrazí se tabulka se zajímavými daty k analýze:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Jedovatá | Vypouklý    | Hladký      | Hnědý     | S otlaky | Štiplavý | Volný            | Těsný        | Úzký    | Černý      | Rozšiřující se   | Stejný      | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Černý             | Rozptýlený  | Městské prostředí   |
| Jedlá    | Vypouklý    | Hladký      | Žlutý    | S otlaky | Mandlový  | Volný            | Těsný        | Široký     | Černý      | Rozšiřující se   | Kyjovitý       | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Hnědý             | Četné   | Trávy |
| Jedlá    | Zvoncovitý      | Hladký      | Bílý     | S otlaky | Anýzový   | Volný            | Těsný        | Široký     | Hnědý      | Rozšiřující se   | Kyjovitý       | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Hnědý             | Četné   | Louky |
| Jedovatá | Vypouklý    | Šupinatý       | Bílý     | S otlaky | Štiplavý | Volný            | Těsný        | Úzký    | Hnědý      | Rozšiřující se   | Stejný      | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Černý             | Rozptýlený  | Městské prostředí   |

Sloupce popisují kategorie pomocí textu. Chcete-li vykreslit proporce, spočítejte řádky v jednotlivých kategoriích; názvům kategorií nemusíte přiřazovat libovolná čísla. V učebním profilu kurzu s pandas 2.3 používají tyto textové sloupce datový typ `object` dtype (datový typ):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Výstup je:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Novější verze pandas mohou místo toho odvodit vyhrazený datový typ string, takže výše uvedený seznam se může lišit. Následující volitelná konverze změní zjištěné textové sloupce na datový typ pandas `category` dtype; počítání funguje u textových i kategoriálních sloupců.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` je nový souhrn seskupený podle jedlé/nebo jedovaté třídy; původní řádky v `mushrooms` zůstávají k dispozici. `count()` počítá neprázdné položky v každém sloupci. Zde jsou tyto počty stejné, protože sloupce použité pro tyto grafy neobsahují žádné chybějící položky.


| Třída | Počet vzorků | Podíl z 8 124 vzorků |
| --- | ---: | ---: |
| Jedlé | 4,208 | 51.8% |
| Jedovaté | 3,916 | 48.2% |

Tato přehledná tabulka shrnuje níže použité počty. Zdrojový sloupec `population` obsahuje štítky kategorií, například „Scattered“; `edibleclass['population']` obsahuje **počet neprázdných položek**, nikoli naměřenou populaci hub.

Pokud při vytváření štítků kategorií tříd dodržíte pořadí uvedené v této tabulce, můžete vytvořit výsečový graf:

## Výsečové grafy!

Výsečový **graf** rozděluje kruh na výseče úměrné počtům. Používejte kategorie, které se navzájem vylučují a společně tvoří uvedený celek. Vedle grafu uveďte tabulku s počty, aby čtenáři nemuseli hodnoty odhadovat podle úhlů výsečí.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

A je to – výsečový graf znázorňující proporce těchto dat podle dvou tříd hub. Je důležité správně seřadit štítky, zejména v tomto případě, proto ověřte pořadí, v jakém se vytváří pole štítků!

![výsečový graf](../../../../translated_images/cs/pie1-wb.e201f2fcc3354131.webp)

## Prstencové grafy!

Prstencový graf je o něco vizuálně zajímavější výsečový graf s otvorem uprostřed. Podívejme se na naše data touto metodou.

Podívejte se na různá prostředí, ve kterých houby rostou:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Zde seskupujete data podle prostředí. Je jich uvedeno 7, proto je použijte jako štítky prstencového grafu:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![prstencový graf](../../../../translated_images/cs/donut-wb.be3c12a22712302b.webp)

Tento kód přidá přes střed výsečového grafu bílý kruh. Změnou hodnoty `0.40` upravíte poloměr otvoru, nikoli samotné proporce. U sedmi kategorií se často snáze porovnává označený vodorovný sloupcový graf než jednotlivé výseče.

Prstencové grafy lze různými způsoby upravit, například změnit štítky. Štítky lze zejména zvýraznit, aby byly lépe čitelné. Více informací najdete v [dokumentaci](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Teď už víte, jak data seskupit a zobrazit pomocí výsečového nebo prstencového grafu. Můžete prozkoumat i jiné typy grafů. Vyzkoušejte vaflový graf, což je jiný způsob zkoumání množství.

## Vaflové grafy!

Vaflový graf zobrazuje proporce jako mřížku čtverců. Použijte [PyWaffle](https://pywaffle.readthedocs.io/) ze [sdíleného prostředí kurzu](../../INSTALLATION.md); připravte ho před otevřením notebooku místo instalace balíčků v buňkách analýzy.

Vyberte část dat, kterou chcete seskupit:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Vytvořte vaflový graf tak, že připravíte štítky a seskupíte data:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Každá z 1 000 dlaždic představuje přibližně 0,1 % pozorování. Zaokrouhlením přesných kvót dolů a přiřazením zbývajících dlaždic kategoriím s největšími desetinnými zbytky zůstane celkový počet přesně 1 000; každá kategorie se od svého přesného podílu liší o méně než jednu dlaždici. Štítky a barvy používají stejný index kategorie, takže se nemohou nepozorovaně rozcházet. Tyto hypotetické vzorky slouží k analýze, nikdy jako vodítko k tomu, zda jsou houby jedlé.

![vaflový graf](../../../../translated_images/cs/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle podporuje také ikony ze svých přibalených zdrojů Font Awesome; dostupné ikony závisí na nainstalované verzi. Pokud ikony vyzkoušíte, zachovejte jejich jednotnou velikost a uveďte počty nebo procenta v textu, abyste nespoléhali pouze na barvu.

Procvičili jste si tři způsoby zobrazení částí celku. Než si jeden vyberete, ověřte, že se kategorie nepřekrývají a jejich počty dávají dohromady uvedený celkový počet. Uvádějte přesné počty a pokud jsou důležitější přesná porovnání než pohled na části celku, použijte sloupcový graf.

## 🚀 Výzva

Pomocí Matplotlib porovnejte stejné počty kategorií ve výsečovém a sloupcovém grafu. Zachovejte jednotné štítky kategorií a barvy a vysvětlete, ve kterém grafu se snáze porovnávají malé rozdíly.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Opakování a samostudium

Někdy není zřejmé, kdy použít výsečový, prstencový nebo vaflový graf. Přečtěte si články na toto téma:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Proveďte vlastní průzkum a zjistěte o tomto obtížném rozhodování více.

## Úkol

[Vyzkoušejte si to v Excelu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->