# Vizualizacija deležev

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizacija deležev – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

V tej lekciji boste vizualizirali **deleže**: število primerov v kategoriji, deljeno s skupnim številom opazovanj. Nabor podatkov o gobah Agaricus/Lepiota vsebuje 8.124 hipotetičnih vzorcev z 23 stolpci. Število vrstic ne predstavlja števila različnih vrst ali ocene njihove pogostosti v naravi.

Ti vzorci so namenjeni učenju analize podatkov, ne pa odločanju o tem, ali je prava goba varna za uživanje. Primerjali boste tri načine prikaza delov celote:

- Tortni grafikoni 🥧
- Kolobarni grafikoni 🍩
- Grafikoni waffle 🧇

> 💡 Za raziskovanje nabora podatkov o gobah uporabite primere z Matplotlib in PyWaffle v tej lekciji. Microsoftov [repozitorij Charticulator](https://github.com/microsoft/charticulator) je arhiviran; njegove starejše vadnice niso obvezna ali vzdrževana učna pot.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Spoznajmo gobe 🍄

Gobe so zelo zanimive. Uvozimo nabor podatkov in ga preučimo:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Izpiše se tabela z nekaj odličnimi podatki za analizo:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Strupena | Izbočena    | Gladka      | Rjava     | Ima poškodbe | Oster | Prosto            | Tesno        | Ozka    | Črna      | Razširjajoč se   | Enaka      | Gladka                   | Gladka                   | Bela                  | Bela                  | Delna   | Bela      | Ena         | Viseča   | Črna             | Razpršena  | Urbano   |
| Užitna    | Izbočena    | Gladka      | Rumena    | Ima poškodbe | Mandljeva  | Prosto            | Tesno        | Široka     | Črna      | Razširjajoč se   | Kijasta       | Gladka                   | Gladka                   | Bela                  | Bela                  | Delna   | Bela      | Ena         | Viseča   | Rjava             | Številna   | Trave |
| Užitna    | Zvonasta      | Gladka      | Bela     | Ima poškodbe | Janeževa   | Prosto            | Tesno        | Široka     | Rjava      | Razširjajoč se   | Kijasta       | Gladka                   | Gladka                   | Bela                  | Bela                  | Delna   | Bela      | Ena         | Viseča   | Rjava             | Številna   | Travniki |
| Strupena | Izbočena    | Luskasta       | Bela     | Ima poškodbe | Oster | Prosto            | Tesno        | Ozka    | Rjava      | Razširjajoč se   | Enaka      | Gladka                   | Gladka                   | Bela                  | Bela                  | Delna   | Bela      | Ena         | Viseča   | Črna             | Razpršena  | Urbano   |

Stolpci opisujejo kategorije z besedilom. Za prikaz deležev preštejte vrstice v vsaki kategoriji; imen kategorij vam ni treba poljubno pretvoriti v števila. V učnem okolju tečaja s pandas 2.3 ti besedilni stolpci uporabljajo `object` dtype (podatkovni tip):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Izpis je:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Novejše različice pandas lahko namesto tega samodejno sklepajo na namenski besedilni dtype, zato se zgornji seznam lahko razlikuje. Z naslednjo neobvezno pretvorbo zaznane besedilne stolpce pretvorite v pandasov `category` dtype; koraki štetja delujejo tako z besedilnimi kot s kategoričnimi stolpci.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` je nov povzetek, razvrščen po razredu užitnosti/strupenosti; izvirne vrstice v `mushrooms` ostanejo na voljo. `count()` prešteje neprazne vnose v vsakem stolpcu. Tukaj se ta števila ujemajo, ker v stolpcih, uporabljenih za te grafikone, ni manjkajočih vnosov.


| Razred | Število vzorcev | Delež od 8.124 vzorcev |
| --- | ---: | ---: |
| Užitna | 4,208 | 51.8% |
| Strupena | 3,916 | 48.2% |

Ta pregledna tabela povzema števila, uporabljena spodaj. Izvorni stolpec `population` vsebuje oznake kategorij, kot je »Razpršena«; `edibleclass['population']` vsebuje **število nepraznih vnosov,**, ne pa izmerjene populacije gob.

Če za oznake kategorij uporabite vrstni red iz te tabele, lahko izdelate tortni grafikon:

## Tortni grafikoni!

Tortni **grafikon** krog razdeli na izseke, sorazmerne s števili. Uporabite kategorije, ki se medsebojno izključujejo in skupaj sestavljajo navedeno celoto. Ob grafikonu prikažite tudi tabelo s števili, da bralcem ne bo treba ocenjevati vrednosti glede na kote izsekov.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, tortni grafikon prikazuje deleže teh podatkov glede na ta dva razreda gob. Zelo pomembno je, da je vrstni red oznak pravilen, še posebej tukaj, zato preverite vrstni red pri sestavljanju polja z oznakami!

![tortni grafikon](../../../../translated_images/sl/pie1-wb.e201f2fcc3354131.webp)

## Kolobarni grafikoni!

Kolobarni grafikon je nekoliko zanimivejši tortni grafikon z luknjo na sredini. Oglejmo si podatke s to metodo.

Oglejte si različna okolja, v katerih rastejo gobe:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Tukaj podatke razvrstite po okolju. Na seznamu je 7 okolij, zato jih uporabite kot oznake za kolobarni grafikon:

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

![kolobarni grafikon](../../../../translated_images/sl/donut-wb.be3c12a22712302b.webp)

Ta koda čez sredino tortnega grafikona nariše bel krog. Spremenite `0.40` za prilagoditev polmera luknje, ne pa osnovnih deležev. Pri sedmih kategorijah je označeni vodoravni stolpčni grafikon pogosto lažje primerjati kot izseke.

Kolobarne grafikone lahko na več načinov prilagodite, da spremenite oznake. Zlasti oznake lahko poudarite, da so lažje berljive. Več informacij najdete v [dokumentaciji](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Zdaj, ko veste, kako razvrstiti podatke in jih prikazati kot tortni ali kolobarni grafikon, lahko raziščete še druge vrste grafikonov. Preizkusite grafikon waffle, ki je le drugačen način prikaza količin.

## Grafikoni waffle!

Grafikon »waffle« prikazuje deleže kot mrežo kvadratkov. Uporabite [PyWaffle](https://pywaffle.readthedocs.io/) iz [skupnega okolja tečaja](../../INSTALLATION.md); pripravite ga pred odpiranjem zvezka, namesto da pakete nameščate v celicah za analizo.

Izberite segment podatkov za razvrščanje:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Izdelajte grafikon waffle tako, da ustvarite oznake in nato razvrstite podatke:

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

Vsaka od 1.000 ploščic predstavlja približno 0,1 % opazovanj. Če zaokrožite natančne kvote navzdol in preostale ploščice dodelite kategorijam z največjimi ulomljenimi ostanki, bo skupno število natančno 1.000; delež vsake kategorije se bo od njenega natančnega deleža razlikoval za manj kot eno ploščico. Oznake in barve sledijo istemu indeksu kategorije, zato se ne morejo neopazno razhajati. Ti hipotetični vzorci so namenjeni analizi, nikoli pa presoji o užitnosti gob.

![grafikon waffle](../../../../translated_images/sl/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle podpira tudi ikone iz priloženih virov Font Awesome; razpoložljive ikone so odvisne od nameščene različice. Če preizkusite ikone, ohranite njihovo velikost enotno ter poleg njih navedite števila ali odstotke v besedilu, namesto da se zanašate samo na barve.

Vadili ste tri načine prikazovanja delov celote. Preden izberete enega, preverite, ali se kategorije ne prekrivajo in ali se njihova števila seštejejo v navedeno skupno vrednost. Omogočite dostop do natančnih števil in uporabite stolpčni grafikon, kadar so natančne primerjave pomembnejše od prikaza delov celote.

## 🚀 Izziv

Z Matplotlib primerjajte števila za iste kategorije v tortnem in stolpčnem grafikonu. Ohranite enake oznake kategorij in barve ter pojasnite, s katerim grafikonom lažje primerjamo majhne razlike.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ponovitev in samostojni študij

Včasih ni očitno, kdaj uporabiti tortni, kolobarni ali grafikon waffle. Preberite nekaj člankov o tej temi:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Raziščite še druge vire, da izveste več o tej zapleteni odločitvi.

## Naloga

[Preizkusite v Excelu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->