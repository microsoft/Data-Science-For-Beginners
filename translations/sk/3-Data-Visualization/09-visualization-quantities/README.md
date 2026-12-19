# Vizualizácia množstiev

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizácia množstiev – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V tejto lekcii pomocou Pythonu porovnáte merania a spočítate kategórie v súbore údajov o druhoch vtákov v Minnesote. Každý zo 443 riadkov opisuje druh, nie jednotlivého vtáka ani populačný prieskum. Preskúmate aj podozrivé merania, namiesto toho, aby ste predpokladali, že pripravený súbor údajov je bez chýb.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Pozorovanie rozpätia krídel pomocou Matplotlib

Výborná knižnica na tvorbu jednoduchých aj zložitých grafov a diagramov rôznych typov je [Matplotlib](https://matplotlib.org/stable/index.html). Vo všeobecnosti proces vykresľovania údajov pomocou týchto knižníc zahŕňa určenie častí dátového rámca, na ktoré sa chcete zamerať, vykonanie potrebných transformácií údajov, priradenie hodnôt k osi x a osi y, rozhodnutie o type grafu a následné zobrazenie grafu. Matplotlib ponúka širokú škálu vizualizácií, no v tejto lekcii sa zameriame na tie najvhodnejšie na vizualizáciu množstva: čiarové grafy, bodové grafy a stĺpcové grafy.

> ✅ Vyberte graf, ktorý najlepšie zodpovedá štruktúre vašich údajov a príbehu, ktorý chcete vyrozprávať. 
>
> - Na analýzu trendov v čase: čiarový graf
> - Na porovnávanie hodnôt kategórií: stĺpcový graf
> - Na znázornenie vzťahu častí k celku: koláčový graf
> - Na znázornenie číselného rozdelenia: histogram alebo krabicový graf
> - Na znázornenie vzťahov medzi dvoma meraniami: bodový graf

Ak máte súbor údajov a potrebujete zistiť, aké množstvo určitej položky obsahuje, jednou z prvých úloh bude preskúmať jeho hodnoty. 

✅ Pre Matplotlib sú k dispozícii veľmi dobré „ťaháky“ [tu](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Vytvorenie čiarového grafu hodnôt rozpätia krídel vtákov

Otvorte `notebook.ipynb` súbor v koreňovom priečinku tohto priečinka lekcie a pridajte bunku.

> Poznámka: údaje sú uložené v koreňovom priečinku tohto repozitára, v priečinku `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Tieto údaje sú zmesou textu a čísel:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vykreslime hodnoty maximálneho rozpätia krídel. Táto prvá čiara spája riadky v poradí, v akom sú uvedené v súbore údajov, nie podľa času: spojovacie úseky slúžia na ukážku vykresľovania a nepredstavujú dôkaz trendu. Dĺžky a rozpätia krídel sú uvedené v centimetroch (cm), hmotnosť tela v gramoch (g); podozrivé hodnoty preskúmame nižšie.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maximálne rozpätie krídel](../../../../translated_images/sk/max-wingspan-02.e79fd847b2640b89.webp)

Čo ste si všimli ako prvé? Zdá sa, že tu je aspoň jedna odľahlá hodnota – také rozpätie krídel je naozaj veľké! Rozpätie krídel 2 300 centimetrov zodpovedá 23 metrom – potulujú sa po Minnesote pterodaktyly? Preskúmajme to.

Tieto nezvyčajné hodnoty môžete nájsť zoradením meraní v Exceli. Tu pokračujte v ich skúmaní priamo v grafe; neopravujte ich bez toho, aby ste overili zdroj a jednotky.

Pridajte na os x popisy, ktoré ukážu, o aké vtáky ide:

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

![rozpätie krídel s popismi](../../../../translated_images/sk/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Aj keď sú popisy otočené o 45 stupňov, je ich priveľa na to, aby sa dali prečítať. Skúsme inú stratégiu: označme iba odľahlé hodnoty a umiestnime popisy do grafu. Bodový graf poskytne viac miesta na popisy:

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

Čo sa tu deje? Použili ste `tick_params` na skrytie popisov naspodku a potom ste vytvorili cyklus cez súbor údajov o vtákoch. Pri vykresľovaní grafu pomocou malých modrých bodiek ste použili `bo`, skontrolovali ste, či niektorý vták nemá maximálne rozpätie krídel väčšie než 500, a ak áno, zobrazili ste vedľa bodky jeho popis. Popisy ste na osi y mierne posunuli (`y * (1 - 0.05)`) a ako popis ste použili názov vtáka.

Čo ste zistili?

![odľahlé hodnoty](../../../../translated_images/sk/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrovanie údajov

Orliak bielohlavý a sokol prériový majú nezvyčajne veľké zaznamenané rozpätia krídel. Odľahlá **hodnota** je hodnota, ktorá sa výrazne líši od väčšiny ostatných; môže ísť o nesúlad jednotiek, chybu v zázname alebo skutočné pozorovanie. Samotný graf nám nepovie, o čo ide. Na porovnanie vykreslite graf, v ktorom sa tieto dva druhy dočasne vynechajú:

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

Tento graf dočasne vynecháva dve podozrivé hodnoty rozpätia krídel; nemení `birds`. Pred opravou meraní overte jednotky v zdroji. Pri počítaní a porovnávaní dĺžok, ktoré od týchto rozpätí nezávisia, ponechajte všetky vtáky.

![bodový graf rozpätí krídel](../../../../translated_images/sk/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Keď sa zostávajúce rozpätia krídel dajú ľahšie porovnať, vráťte sa ku kompletnému súboru údajov a preskúmajte ďalšie otázky.

Čiarové a bodové grafy síce dokážu zobraziť informácie o hodnotách údajov a ich rozdelení, no zaujímajú nás aj hodnoty obsiahnuté v tomto súbore údajov. Pomocou vizualizácií môžete odpovedať na nasledujúce otázky o množstvách:

> - Koľko uvedených druhov patrí do každej kategórie vtákov?
> - Koľko uvedených druhov má jednotlivé zaznamenané stupne ochrany?
> - Koľko uvedených druhov patrí do každého rodu alebo radu (skupiny biologickej klasifikácie)?

## Preskúmanie stĺpcových grafov

Stĺpcové grafy sa hodia na znázornenie skupín údajov. Pozrime sa na kategórie vtákov v tomto súbore údajov a zistime, ktorá z nich je podľa počtu najpočetnejšia.

V súbore notebooku vytvorte základný stĺpcový graf.

✅ Na počítanie kategórií použite záznamy všetkých 443 druhov. Podozrivé rozpätie krídel nespochybňuje kategóriu daného druhu.

Vyberte množstvo s jednou jednoznačnou jednotkou. Spočítajte druhy v každej kategórii namiesto skladania dĺžok a hmotností, ktoré sa nedajú zmysluplne sčítať:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Na vodorovnej osi je priveľa názvov kategórií. Otočte stĺpce vodorovne, aby sa popisy dali ľahšie čítať bez zmeny počtov.

✅ Všimnite si, že na správu údajov používate Pandas a tvorbu grafu prenechávate Matplotlib.

Keďže kategórií je veľa, umiestnite ich popisy na zvislú os a použite vodorovné stĺpce:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategória a dĺžka](../../../../translated_images/sk/category-counts-02.0b9a0a4de42275ae.webp)

kategória Ducks/Geese/Waterfowl má najviac uvedených druhov: 45. Neznamená to, že v Minnesote žije najviac jedincov práve v tejto kategórii; súbor údajov nemeria početnosť populácií. Vedľa grafu uveďte počty kategórií aj v tabuľke, aby si čitatelia mohli zistiť presné hodnoty bez spoliehania sa na obrázok.

✅ Vyskúšajte v tomto súbore údajov aj iné počty. Prekvapí vás niečo?

## Porovnávanie údajov

Môžete skúsiť rôzne porovnania zoskupených údajov vytvorením nových osí. Skúste porovnať MaxLength vtákov podľa ich kategórie:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![porovnávanie údajov](../../../../translated_images/sk/category-length-02.7304bf519375c980.webp)

Porovnajte hodnoty s tým, čo o týchto vtákoch očakávate, ale pred prijatím výsledku si skontrolujte tabuľku. Graf, ktorý vyzerá vierohodne, nedokazuje, že podkladové merania sú správne.

Zaujímavejšie stĺpcové grafy môžete vytvoriť aj prekrytím údajov. Prekryme minimálnu a maximálnu dĺžku v danej kategórii vtákov:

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

Každá kategória má jeden stĺpec pre najväčšiu maximálnu hodnotu a druhý pre najmenšiu minimálnu hodnotu. Tieto krajné hodnoty môžu pochádzať z rôznych druhov, takže rozdiel medzi nimi nepredstavuje rozsah rastu jedného vtáka. Historické obrázky zobrazujú staršie verzie; v aktuálnom kóde použite explicitnú agregáciu a legendu.

![prekryté hodnoty](../../../../translated_images/sk/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Výzva

Tento súbor údajov o vtákoch obsahuje množstvo informácií o rôznych druhoch vtákov v konkrétnom ekosystéme. Skúste na internete nájsť ďalšie súbory údajov zamerané na vtáky. Precvičte si tvorbu grafov a diagramov z týchto údajov a objavte skutočnosti, ktoré ste dosiaľ nepoznali.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Opakovanie a samostatné štúdium

V tejto prvej lekcii ste sa dozvedeli, ako používať Matplotlib na vizualizáciu množstiev. Preskúmajte ďalšie spôsoby práce so súbormi údajov pri vizualizácii. [Plotly](https://github.com/plotly/plotly.py) je knižnica, ktorej sa v týchto lekciách nebudeme venovať, preto sa pozrite, čo ponúka.

## Zadanie

[Čiary, bodové a stĺpcové grafy](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->