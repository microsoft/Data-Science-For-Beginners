# Proportsioonide visualiseerimine

|![ Visuaalse konspekti autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proportsioonide visualiseerimine – _Visuaalse konspekti autor [@nitya](https://twitter.com/nitya)_ |

Selles õppetunnis visualiseerid **proportsioone**: kategooriate arvu jagatuna vaatluste koguarvuga. Seente Agaricus/Lepiota andmestik sisaldab 8124 hüpoteetilist näidist 23 veeruga. Ridade arv ei näita eri liikide arvu ega hinda nende arvukust looduses.

Need näidised on mõeldud andmeanalüüsi õppimiseks, mitte selle otsustamiseks, kas päris seeni on ohutu süüa. Võrdled kolme viisi terviku osade kuvamiseks:

- Sektordiagrammid 🥧
- Rõngasdiagrammid 🍩
- Vahvlidiagrammid 🧇

> 💡 Kasuta selle õppetunni Matplotlibi ja PyWaffle'i näiteid seente andmestiku uurimiseks. Microsofti [Charticulatori hoidla](https://github.com/microsoft/charticulator) on arhiveeritud; selle ajaloolised õpetused ei ole nõutav ega ajakohastatav õpitee.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Tutvu oma seentega 🍄

Seened on väga huvitavad. Impordime nende uurimiseks andmestiku:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Väljastatakse tabel, mis sisaldab analüüsi jaoks suurepärast teavet:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Mürgine | Kumer    | Sile      | Pruun     | Muljutud | Terav | Vaba            | Tihe        | Kitsas    | Must      | Laienev   | Võrdne      | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Must             | Hajus  | Linnaline   |
| Söödav    | Kumer    | Sile      | Kollane    | Muljutud | Mandlilõhnaline  | Vaba            | Tihe        | Lai     | Must      | Laienev   | Nuijas       | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Pruun             | Arvukas   | Kõrrelised |
| Söödav    | Kellukakujuline      | Sile      | Valge     | Muljutud | Aniisilõhnaline   | Vaba            | Tihe        | Lai     | Pruun      | Laienev   | Nuijas       | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Pruun             | Arvukas   | Niidud |
| Mürgine | Kumer    | Soomuseline       | Valge     | Muljutud | Terav | Vaba            | Tihe        | Kitsas    | Pruun      | Laienev   | Võrdne      | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Must             | Hajus  | Linnaline   |

Veerud kirjeldavad kategooriaid teksti abil. Proportsioonide joonistamiseks loenda igas kategoorias olevad read; kategooriate nimedele ei ole vaja suvalisi arve omistada. Kursuse pandas 2.3 õppekeskkonnas kasutavad need tekstiveerud andmetüüpi `object` dtype (andmetüüp):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Väljund on järgmine:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Pandas uuemad versioonid võivad selle asemel tuletada spetsiaalse string-andmetüübi, mistõttu ülaltoodud loend võib erineda. Järgmine valikuline teisendus muudab tuvastatud tekstiveerud pandase `category` andmetüübiks; loendamisetapid toimivad nii teksti- kui ka kategooriaveergudega.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` on uus kokkuvõte, mis on rühmitatud söödava/ja mürgise klassi järgi; algsed read `mushrooms` jäävad alles. `count()` loendab igas veerus mittetühjad kirjed. Siin on need arvud võrdsed, sest nendes diagrammides kasutatavatest veergudest puuduvad tühjad väärtused.


| Klass | Näidiste arv | Osakaal 8124 näidisest |
| --- | ---: | ---: |
| Söödav | 4,208 | 51.8% |
| Mürgine | 3,916 | 48.2% |

See kompaktne tabel võtab kokku allpool kasutatud arvud. Lähteandmete `population` veerg sisaldab kategooriasilte, nagu „Hajus”; `edibleclass['population']` sisaldab **mittetühjade kirjete arvu**, mitte mõõdetud seenepopulatsiooni suurust.

Kui kasutad klassikategooriate siltide loomisel tabelis esitatud järjestust, saad koostada sektordiagrammi:

## Sektorid!

Üks **sektordiagramm** jagab ringi sektoriteks, mille suurus on arvudega võrdelises suhtes. Kasuta kategooriaid, mis üksteist välistavad ja moodustavad koos määratletud terviku. Hoia diagrammi kõrval arvutabelit, et lugejad ei peaks väärtusi sektorite nurkade järgi hindama.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilá, sektordiagramm, mis näitab nende andmete proportsioone kahe seeneklassi järgi. Siltide järjestus on eriti oluline just siin, seega kontrolli kindlasti, mis järjekorras siltide massiiv koostatakse!

![sektordiagramm](../../../../translated_images/et/pie1-wb.e201f2fcc3354131.webp)

## Rõngad!

Visuaalselt veidi huvitavam sektordiagramm on rõngasdiagramm, mille keskel on auk. Vaatame oma andmeid selle meetodi abil.

Vaata, millistes elupaikades seened kasvavad:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Siin rühmitad andmed elupaiga järgi. Loendis on neid 7, seega kasuta neid rõngasdiagrammi siltidena:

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

![rõngasdiagramm](../../../../translated_images/et/donut-wb.be3c12a22712302b.webp)

See kood lisab sektordiagrammi keskele valge ringi. Muuda `0.40` augu raadiuse muutmiseks, mitte aluseks olevaid proportsioone. Seitsme kategooria puhul on siltidega horisontaalne tulpdiagramm sageli hõlpsamini võrreldav kui sektorid.

Rõngasdiagramme saab siltide muutmiseks mitmel viisil kohandada. Eelkõige saab silte parema loetavuse huvides esile tõsta. Lisateavet leiad [dokumentatsioonist](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Nüüd, kui oskad andmeid rühmitada ja seejärel sektordiagrammina või rõngasdiagrammina kuvada, saad uurida ka muud tüüpi diagramme. Proovi vahvlidiagrammi – see on lihtsalt teistsugune viis koguste uurimiseks.

## Vahvlid!

Vahvlidiagramm kuvab proportsioonid ruutude ruudustikuna. Kasuta [PyWaffle'it](https://pywaffle.readthedocs.io/) kursuse [ühisest keskkonnast](../../INSTALLATION.md); valmista see ette enne märkmiku avamist, mitte ära installi pakette analüüsilahtrites.

Vali oma andmetest rühm, mida soovid rühmitada:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Koosta vahvlidiagramm, luues sildid ja rühmitades seejärel andmed:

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

Kõik 1000 ruutu tähistavad ligikaudu 0,1% vaatlustest. Täpsete kvootide allapoole ümardamine ja allesjäänud ruutude jagamine suurima murdosalise jäägiga kategooriatele tagab, et kokku on ruute täpselt 1000; iga kategooria erineb oma täpsest osakaalust vähem kui ühe ruudu võrra. Sildid ja värvid järgivad sama kategooriaindeksit, seega ei saa need märkamatult lahkneda. Need hüpoteetilised näidised on mõeldud analüüsiks, mitte kunagi juhiseks seente söödavuse kohta.

![vahvlidiagramm](../../../../translated_images/et/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle toetab ka komplektis olevatest Font Awesome'i ressurssidest pärinevaid ikoone; saadaolevad ikoonid sõltuvad installitud versioonist. Kui proovid ikoone, hoia nende suurus ühtlane ning esita arvud või protsendid tekstina, mitte ära toetu ainult värvile.

Oled harjutanud kolme viisi terviku osade kuvamiseks. Enne ühe valimist kontrolli, et kategooriad ei kattuks ja nende arvud annaksid kokku näidatud koguarvu. Hoia täpsed arvud käepärast ning kasuta tulpdiagrammi, kui täpsed võrdlused on olulisemad kui terviku osade kujutamine.

## 🚀 Väljakutse

Võrdle Matplotlibi abil samu kategooriate arve sektordiagrammil ja tulpdiagrammil. Hoia kategooriate sildid ja värvid ühtsed ning selgita, millise diagrammi abil on väikseid erinevusi lihtsam võrrelda.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Kordamine ja iseseisev õppimine

Mõnikord pole selge, millal kasutada sektordiagrammi, rõngasdiagrammi või vahvlidiagrammi. Siin on mõned selleteemalised artiklid:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Uuri lisateavet selle keerulise valiku kohta.

## Ülesanne

[Proovi Excelis](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->