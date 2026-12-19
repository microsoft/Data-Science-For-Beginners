# Vizualizácia podielov

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizácia podielov – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V tejto lekcii si znázorníte **podiely**: počty kategórií vydelené celkovým počtom pozorovaní. Súbor údajov o hubách Agaricus/Lepiota obsahuje 8 124 hypotetických vzoriek s 23 stĺpcami. Počet riadkov nepredstavuje počet rôznych druhov ani odhad ich hojnosti v prírode.

Tieto vzorky slúžia na výučbu analýzy údajov, nie na rozhodovanie o tom, či je skutočná huba bezpečná na konzumáciu. Porovnáte tri spôsoby znázornenia častí celku:

- Koláčové grafy 🥧
- Prstencové grafy 🍩
- Vafľové grafy 🧇

> 💡 Pomocou príkladov s Matplotlib a PyWaffle v tejto lekcii preskúmajte súbor údajov o hubách. Repozitár Microsoftu [Charticulator](https://github.com/microsoft/charticulator) je archivovaný; jeho staršie návody nie sú povinnou ani udržiavanou súčasťou vzdelávacej cesty.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Spoznajte svoje huby 🍄

Huby sú veľmi zaujímavé. Naštudujme si ich pomocou importovaného súboru údajov:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Vytlačí sa tabuľka so skvelými údajmi na analýzu:


| trieda     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Jedovatá | Vypuklý    | Hladký      | Hnedý     | Po otlačení mení farbu | Štipľavý | Voľné            | Tesné        | Úzke    | Čierny      | Zväčšujúci sa   | Rovnaký      | Hladký                   | Hladký                   | Biely                  | Biely                  | Čiastočný   | Biely      | Jeden         | Závesný   | Čierny             | Rozptýlené  | Mestské prostredie   |
| Jedlá    | Vypuklý    | Hladký      | Žltý    | Po otlačení mení farbu | Mandľový  | Voľné            | Tesné        | Široké     | Čierny      | Zväčšujúci sa   | Kyjakovitý       | Hladký                   | Hladký                   | Biely                  | Biely                  | Čiastočný   | Biely      | Jeden         | Závesný   | Hnedý             | Početné   | Trávy |
| Jedlá    | Zvončekovitý      | Hladký      | Biely     | Po otlačení mení farbu | Anízový   | Voľné            | Tesné        | Široké     | Hnedý      | Zväčšujúci sa   | Kyjakovitý       | Hladký                   | Hladký                   | Biely                  | Biely                  | Čiastočný   | Biely      | Jeden         | Závesný   | Hnedý             | Početné   | Lúky |
| Jedovatá | Vypuklý    | Šupinatý       | Biely     | Po otlačení mení farbu | Štipľavý | Voľné            | Tesné        | Úzke    | Hnedý      | Zväčšujúci sa   | Rovnaký      | Hladký                   | Hladký                   | Biely                  | Biely                  | Čiastočný   | Biely      | Jeden         | Závesný   | Čierny             | Rozptýlené  | Mestské prostredie   |

Stĺpce opisujú kategórie textom. Ak chcete vykresliť podiely, spočítajte riadky v každej kategórii; názvom kategórií nemusíte priraďovať ľubovoľné čísla. Vo výučbovom profile pandas 2.3 v kurze majú tieto textové stĺpce typ `object` dtype (typ údajov):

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

Novšie verzie pandas môžu namiesto toho odvodiť vyhradený typ string, takže zoznam uvedený vyššie sa môže líšiť. Nasledujúca voliteľná konverzia zmení zistené textové stĺpce na typ pandas `category` dtype; počítanie funguje rovnako pri textových aj kategorických stĺpcoch.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` je nový súhrn zoskupený podľa triedy jedlých a/jedovatých húb; pôvodné riadky v `mushrooms` zostávajú k dispozícii. `count()` počíta neprázdne položky v každom stĺpci. Tu sa tieto počty zhodujú, pretože stĺpce použité v týchto grafoch neobsahujú chýbajúce hodnoty.


| Trieda | Počet vzoriek | Podiel z 8 124 vzoriek |
| --- | ---: | ---: |
| Jedlé | 4,208 | 51.8% |
| Jedovaté | 3,916 | 48.2% |

Táto stručná tabuľka sumarizuje počty použité nižšie. Zdrojový stĺpec `population` obsahuje označenia kategórií, napríklad „Rozptýlené“; `edibleclass['population']` obsahuje **počet neprázdnych položiek**, nejde o nameranú populáciu húb.

Ak pri vytváraní označení kategórií tried použijete poradie uvedené v tejto tabuľke, môžete zostaviť koláčový graf:

## Koláčové grafy!

Koláčový **graf** rozdeľuje kruh na výseky úmerné počtom. Používajte kategórie, ktoré sa navzájom vylučujú a spolu tvoria uvedený celok. Vedľa grafu ponechajte tabuľku s počtami, aby čitatelia nemuseli odhadovať hodnoty podľa uhlov výsekov.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

A je to, koláčový graf znázorňujúci podiely týchto údajov podľa dvoch tried húb. Správne poradie označení je veľmi dôležité, najmä v tomto prípade, preto si overte poradie, v akom sa zostavuje pole označení!

![koláčový graf](../../../../translated_images/sk/pie1-wb.e201f2fcc3354131.webp)

## Prstencové grafy!

O niečo vizuálne zaujímavejší koláčový graf je prstencový graf, ktorý má v strede otvor. Pozrime sa na naše údaje pomocou tejto metódy.

Pozrite sa na rôzne biotopy, v ktorých huby rastú:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Tu zoskupujete údaje podľa biotopu. Je ich uvedených 7, použite ich teda ako označenia prstencového grafu:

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

![prstencový graf](../../../../translated_images/sk/donut-wb.be3c12a22712302b.webp)

Tento kód pridá nad stred koláčového grafu biely kruh. Zmeňte `0.40` a upravte tak polomer otvoru, nie podiely v grafe. Pri siedmich kategóriách sa označený vodorovný stĺpcový graf často porovnáva ľahšie než výseky.

Prstencové grafy možno rôznymi spôsobmi upraviť tak, aby sa zmenili označenia. Zvýraznenie označení môže zlepšiť ich čitateľnosť. Viac sa dozviete v [dokumentácii](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Teraz už viete, ako zoskupiť údaje a zobraziť ich pomocou koláčového alebo prstencového grafu. Môžete preskúmať aj iné typy grafov. Vyskúšajte vafľový graf, ktorý predstavuje iný spôsob skúmania množstiev.

## Vafľové grafy!

Vafľový graf znázorňuje podiely ako mriežku štvorčekov. Použite [PyWaffle](https://pywaffle.readthedocs.io/) zo [zdieľaného prostredia kurzu](../../INSTALLATION.md); pripravte ho pred otvorením notebooku, namiesto inštalovania balíkov v bunkách analýzy.

Vyberte časť údajov, ktorú chcete zoskupiť:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Vytvorte vafľový graf tak, že pripravíte označenia a potom zoskupíte údaje:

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

Každá z 1 000 dlaždíc predstavuje približne 0,1 % pozorovaní. Zaokrúhlením presných kvót nadol a pridelením zostávajúcich dlaždíc kategóriám s najväčšími zlomkovými zvyškami dosiahnete celkový počet presne 1 000; podiel každej kategórie sa od jej presného podielu líši o menej než jednu dlaždicu. Označenia a farby používajú rovnaký index kategórie, takže sa nemôžu nepozorovane rozísť. Tieto hypotetické vzorky slúžia na analýzu, nikdy nie ako návod na určenie jedlosti húb.

![vafľový graf](../../../../translated_images/sk/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle podporuje aj ikony z priložených zdrojov Font Awesome; dostupné ikony závisia od nainštalovanej verzie. Ak ikony vyskúšate, zachovajte ich jednotnú veľkosť a uveďte počty alebo percentá v texte, namiesto toho, aby ste sa spoliehali iba na farby.

Vyskúšali ste si tri spôsoby znázornenia častí celku. Pred výberom jedného z nich skontrolujte, či sa kategórie neprekrývajú a či ich počty dávajú uvedený celkový počet. Uvádzajte aj presné počty a ak sú dôležitejšie presné porovnania než pohľad na časti celku, použite stĺpcový graf.

## 🚀 Výzva

Pomocou Matplotlib porovnajte počty tej istej kategórie v koláčovom a stĺpcovom grafe. Zachovajte rovnaké označenia a farby kategórií a vysvetlite, ktorý graf uľahčuje porovnávanie malých rozdielov.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Opakovanie a samoštúdium

Niekedy nie je jasné, kedy použiť koláčový, prstencový alebo vafľový graf. Prečítajte si niektoré z týchto článkov o tejto téme:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Preskúmajte túto zložitú otázku a nájdite ďalšie informácie.

## Zadanie

[Vyskúšajte si to v Exceli](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->