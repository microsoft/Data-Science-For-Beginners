# Vizualizacija količin

|![ Sketchnote: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizacija količin – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

V tej lekciji boste s Pythonom primerjali meritve in prešteli kategorije v naboru podatkov o vrstah ptic v Minnesoti. Vsaka od 443 vrstic opisuje vrsto, ne posamezne ptice ali popisa populacije. Raziskali boste tudi sumljive meritve, namesto da bi predpostavljali, da je pripravljen nabor podatkov brez napak.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Opazovanje razpona kril z Matplotlibom

Odlična knjižnica za ustvarjanje preprostih in dovršenih grafov ter diagramov različnih vrst je [Matplotlib](https://matplotlib.org/stable/index.html). Na splošno postopek prikazovanja podatkov s temi knjižnicami vključuje določitev delov podatkovnega okvirja, ki jih želite obravnavati, izvedbo potrebnih pretvorb podatkov, določitev vrednosti na osi x in y, izbiro vrste grafa ter njegov prikaz. Matplotlib ponuja veliko različnih vizualizacij, v tej lekciji pa se osredotočimo na tiste, ki so najprimernejše za prikaz količin: črtne diagrame, razsevne diagrame in stolpčne diagrame.

> ✅ Izberite graf, ki najbolj ustreza strukturi vaših podatkov in zgodbi, ki jo želite povedati. 
>
> - Za analizo trendov skozi čas: črtni diagram
> - Za primerjavo vrednosti kategorij: stolpčni diagram
> - Za prikaz razmerja med deli in celoto: tortni diagram
> - Za prikaz porazdelitve številčnih vrednosti: histogram ali škatlasti diagram
> - Za prikaz povezav med dvema meritvama: razsevni diagram

Če imate nabor podatkov in želite ugotoviti, koliko določene stvari vsebuje, je ena prvih nalog, da pregledate njegove vrednosti. 

✅ Za Matplotlib so na voljo zelo dobri »plonk listki« [tukaj](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Ustvarite črtni diagram vrednosti razpona ptičjih kril

Odprite `notebook.ipynb` v korenski mapi te lekcije in dodajte celico.

> Opomba: podatki so shranjeni v korenski mapi tega repozitorija, v mapi `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Ti podatki vsebujejo kombinacijo besedila in številk:


|      | Ime                         | ScientificName         | Kategorija              | Red        | Družina   | Rod       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Prikažimo največje vrednosti razpona kril. Ta prva črta povezuje vrstice v vrstnem redu nabora podatkov, ne v časovnem zaporedju: povezovalni odseki so prikaz grafa, ne dokaz trenda. Dolžine in razponi kril so izraženi v centimetrih (cm), telesna masa pa v gramih (g), sumljive vrednosti pa bomo raziskali spodaj.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Največji razpon kril](../../../../translated_images/sl/max-wingspan-02.e79fd847b2640b89.webp)

Kaj takoj opazite? Videti je, da je vsaj ena vrednost osamelka – to je res velik razpon kril! Razpon kril 2300 centimetrov je enak 23 metrom – ali po Minnesoti potikajo pterodaktili? Raziščimo.

Te nenavadne vrednosti lahko poiščete tako, da meritve razvrstite v Excelu. Tukaj jih še naprej raziskujte neposredno na grafu; ne popravljajte jih, ne da bi preverili vir in enote.

Oznakam na osi x dodajte podatke o tem, za katere ptice gre:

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

![razpon kril z oznakami](../../../../translated_images/sl/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Tudi če so oznake zasukane za 45 stopinj, jih je preveč, da bi jih lahko prebrali. Poskusimo z drugo strategijo: označimo samo osamelce in oznake postavimo znotraj grafa. Z razsevnim diagramom lahko zagotovite več prostora za oznake:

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

Kaj se dogaja tukaj? Uporabili ste `tick_params` za skrivanje oznak na spodnji osi, nato pa ustvarili zanko čez nabor podatkov o pticah. Graf ste izrisali z majhnimi okroglimi modrimi pikami z uporabo `bo`, preverili, ali ima katera ptica največji razpon kril nad 500, in ob piki prikazali njeno oznako, če je to veljalo. Oznake ste nekoliko zamaknili na osi y (`y * (1 - 0.05)`) in za oznako uporabili ime ptice.

Kaj ste odkrili?

![osamelci](../../../../translated_images/sl/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrirajte podatke

Beloglavi orel in prerijski sokol imata nenavadno velike zabeležene razpone kril. Osamelec **je** vrednost, ki se močno razlikuje od večine drugih vrednosti; morda gre za neusklajenost enot, napako pri beleženju ali pa za resnično opažanje. Sam graf nam ne more povedati, za kaj gre. Za primerjavo narišite graf, pri katerem začasno izpustite ti dve vrsti:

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

Ta graf začasno izključuje dva sumljiva razpona kril; ne spreminja `birds`. Preden popravite meritve, preverite enote v viru. Pri štetju in dolžinah, na katere te razpone kril ne vplivajo, ohranite vse ptice.

![razsevni diagram razponov kril](../../../../translated_images/sl/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Ko je preostale razpone kril lažje primerjati, se vrnite k celotnemu naboru podatkov in raziščite druga vprašanja.

Črtni in razsevni diagrami lahko prikazujejo podatkovne vrednosti in njihove porazdelitve, nas pa zanimajo tudi vrednosti, ki izhajajo iz tega nabora podatkov. Z vizualizacijami bi lahko odgovorili na naslednja vprašanja o količinah:

> - Koliko navedenih vrst spada v posamezno kategorijo ptic?
> - Koliko navedenih vrst ima posamezen zabeleženi status ohranjenosti?
> - Koliko navedenih vrst spada v posamezen rod ali red (skupine biološke klasifikacije)?

## Raziščite stolpčne diagrame

Stolpčni diagrami so uporabni, kadar želite prikazati skupine podatkov. Raziščimo kategorije ptic v tem naboru podatkov in ugotovimo, katera je po številu najpogostejša.

V datoteki z beležnico ustvarite osnovni stolpčni diagram.

✅ Za štetje kategorij uporabite vseh 443 zapisov o vrstah. Sumljiv razpon kril ne izniči veljavnosti kategorije vrste.

Izberite količino z eno jasno določeno enoto. Preštejte vrste v vsaki kategoriji, namesto da bi združevali dolžine in mase, ki jih ni mogoče smiselno seštevati:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Imena številnih kategorij zapolnijo vodoravno os. Obrnite stolpce vodoravno, da bodo oznake lažje berljive, ne da bi spremenili števila.

✅ Opazite, da za upravljanje podatkov uporabljate Pandas, nato pa za risanje grafov poskrbi Matplotlib.

Ker je kategorij veliko, postavite njihove oznake na navpično os in uporabite vodoravne stolpce:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategorija in dolžina](../../../../translated_images/sl/category-counts-02.0b9a0a4de42275ae.webp)

kategorija Ducks/Geese/Waterfowl ima največ navedenih vrst: 45. To ne pomeni, da je v Minnesoti največ posameznih ptic te kategorije; nabor podatkov ne meri številčnosti. Poleg grafa vključite tabelo s številom vrst po kategorijah, da lahko bralci razberejo natančne vrednosti, ne da bi se zanašali na sliko.

✅ Poskusite prešteti še kaj drugega v tem naboru podatkov. Vas kaj preseneti?

## Primerjava podatkov

Ustvarite lahko nove osi in preizkusite različne primerjave združenih podatkov. Poskusite primerjati MaxLength ptic glede na njihovo kategorijo:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![primerjava podatkov](../../../../translated_images/sl/category-length-02.7304bf519375c980.webp)

Vrednosti primerjajte s svojimi pričakovanji o teh pticah, vendar pred sprejetjem rezultatov preverite tabelo. Verjetno videti graf še ne dokazuje, da so osnovne meritve pravilne.

Z nalaganjem podatkovnih nizov enega čez drugega lahko ustvarite zanimivejše stolpčne diagrame. Na kategoriji ptic prikažimo najmanjšo in največjo dolžino:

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

Vsaka kategorija ima en stolpec za največjo največjo dolžino in drugega za najmanjšo najmanjšo dolžino. Ti skrajni vrednosti lahko pripadata različnima vrstama, zato razlika med njima ne predstavlja razpona rasti posamezne ptice. Zgodovinske slike prikazujejo starejše različice; uporabite izrecno združevanje in legendo v trenutni kodi.

![prekrivajoče se vrednosti](../../../../translated_images/sl/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Izziv

Ta nabor podatkov o pticah ponuja veliko informacij o različnih vrstah ptic v določenem ekosistemu. Poiščite še druge nabore podatkov o pticah na spletu. Vadite ustvarjanje diagramov in grafov o teh pticah ter odkrijte dejstva, ki jih doslej niste poznali.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ponovitev in samostojno učenje

V tej prvi lekciji ste spoznali nekaj načinov uporabe Matplotliba za vizualizacijo količin. Raziščite še druge načine uporabe naborov podatkov za vizualizacijo. [Plotly](https://github.com/plotly/plotly.py) v teh lekcijah ne bomo obravnavali, zato si oglejte, kaj ponuja.

## Naloga

[Črte, razsevni in stolpčni diagrami](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->