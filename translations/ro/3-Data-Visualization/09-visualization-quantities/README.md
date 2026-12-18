# Vizualizarea cantităților

|![ Schiță de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizarea cantităților - _Schiță de [@nitya](https://twitter.com/nitya)_ |

În această lecție, vei folosi Python pentru a compara măsurători și a număra categorii într-un set de date despre speciile de păsări din Minnesota. Fiecare dintre cele 443 de rânduri descrie o specie, nu o pasăre individuală sau un recensământ al populației. De asemenea, vei investiga măsurătorile suspecte, în loc să presupui că un set de date pregătit este lipsit de erori.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observarea anvergurii aripilor cu Matplotlib

O bibliotecă excelentă pentru crearea unor diagrame și grafice de diverse tipuri, atât simple, cât și sofisticate, este [Matplotlib](https://matplotlib.org/stable/index.html). În general, procesul de reprezentare grafică a datelor folosind aceste biblioteci presupune identificarea părților din cadrul de date pe care vrei să le vizezi, efectuarea transformărilor necesare asupra acelor date, atribuirea valorilor axelor x și y, alegerea tipului de grafic pe care vrei să-l afișezi și apoi afișarea graficului. Matplotlib oferă o mare varietate de vizualizări, dar în această lecție ne vom concentra asupra celor mai potrivite pentru vizualizarea cantităților: grafice liniare, diagrame de dispersie și grafice cu bare.

> ✅ Alege graficul potrivit structurii datelor tale și poveștii pe care vrei să o spui. 
>
> - Pentru a analiza tendințele în timp: grafic liniar
> - Pentru a compara valorile categoriilor: grafic cu bare sau cu coloane
> - Pentru a arăta cum se raportează părțile la întreg: diagramă circulară
> - Pentru a arăta distribuția numerică: histogramă sau diagramă cu cutie și mustăți
> - Pentru a arăta relațiile dintre două măsurători: diagramă de dispersie

Dacă ai un set de date și vrei să afli cât dintr-un anumit element este inclus, una dintre primele sarcini pe care le ai de îndeplinit este să-i inspectezi valorile. 

✅ Există fișe de referință foarte bune pentru Matplotlib [aici](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Construiește un grafic liniar al valorilor anvergurii aripilor păsărilor

Deschide `notebook.ipynb` fișierul din rădăcina acestui dosar al lecției și adaugă o celulă.

> Notă: datele sunt stocate în rădăcina acestui depozit, în dosarul `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Aceste date combină text și numere:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Să reprezentăm grafic valorile anvergurii maxime a aripilor. Această primă linie conectează rândurile în ordinea din setul de date, nu în ordine cronologică: segmentele de legătură sunt doar o demonstrație de reprezentare grafică, nu o dovadă a unei tendințe. Lungimile și anvergurile aripilor sunt exprimate în centimetri (cm), iar masa corporală în grame (g), iar valorile suspecte sunt investigate mai jos.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Anvergura maximă a aripilor](../../../../translated_images/ro/max-wingspan-02.e79fd847b2640b89.webp)

Ce observi imediat? Se pare că există cel puțin o valoare atipică — anvergura aripilor este într-adevăr foarte mare! O anvergură a aripilor de 2300 de centimetri înseamnă 23 de metri — oare pterodactilii cutreieră Minnesota? Să investigăm.

Ai putea sorta măsurătorile în Excel pentru a localiza aceste valori neobișnuite. Aici, continuă să le investighezi direct în grafic; nu le corecta fără să verifici sursa și unitățile.

Adaugă etichete pe axa x pentru a arăta despre ce fel de păsări este vorba:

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

![anvergura aripilor cu etichete](../../../../translated_images/ro/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Chiar și cu etichetele rotite la 45 de grade, sunt prea multe pentru a fi citite. Să încercăm o altă strategie: etichetează doar valorile atipice și plasează etichetele în interiorul graficului. Poți folosi o diagramă de dispersie pentru a avea mai mult loc pentru etichete:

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

Ce se întâmplă aici? Ai folosit `tick_params` pentru a ascunde etichetele de jos, apoi ai creat o buclă peste setul de date cu păsările. Reprezentând graficul cu puncte mici, rotunde și albastre folosind `bo`, ai verificat dacă vreo pasăre are o anvergură maximă a aripilor de peste 500 și, dacă da, ai afișat eticheta acesteia lângă punct. Ai deplasat puțin etichetele pe axa y (`y * (1 - 0.05)`) și ai folosit numele păsării ca etichetă.

Ce ai descoperit?

![valori atipice](../../../../translated_images/ro/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrează-ți datele

Vulturul pleșuv și șoimul de prerie au valori înregistrate neobișnuit de mari pentru anvergura aripilor. O valoare **atipică** este departe de majoritatea celorlalte valori; poate indica o nepotrivire a unităților, o eroare de înregistrare sau o observație reală. Graficul singur nu ne poate spune care dintre acestea este cazul. Pentru comparație, desenează un grafic care omite temporar aceste două specii:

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

Acest grafic exclude temporar două valori suspecte ale anvergurii aripilor; nu modifică `birds`. Verifică unitățile în raport cu sursa înainte de a corecta măsurătorile. Păstrează toate păsările pentru numărători și lungimi, care nu depind de aceste valori ale anvergurii aripilor.

![diagramă de dispersie a anvergurilor aripilor](../../../../translated_images/ro/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Acum că anvergurile aripilor rămase sunt mai ușor de comparat, revino la setul de date complet pentru a răspunde la alte întrebări.

Deși graficele liniare și diagramele de dispersie pot afișa informații despre valorile datelor și distribuțiile lor, vrem să ne gândim la valorile inerente acestui set de date. Ai putea crea vizualizări pentru a răspunde la următoarele întrebări despre cantități:

> - Câte specii enumerate aparțin fiecărei categorii de păsări?
> - Câte specii enumerate au fiecare dintre stările de conservare înregistrate?
> - Câte specii enumerate aparțin fiecărui gen sau ordin (grupuri de clasificare biologică)?

## Explorează graficele cu bare

Graficele cu bare sunt utile când trebuie să arăți grupări de date. Să explorăm categoriile de păsări din acest set de date pentru a vedea care este cea mai frecventă după număr.

În fișierul notebook, creează un grafic simplu cu bare.

✅ Folosește toate cele 443 de înregistrări ale speciilor pentru a număra categoriile. O valoare suspectă a anvergurii aripilor nu invalidează categoria unei specii.

Alege o cantitate cu o singură unitate clară. Numără speciile din fiecare categorie, în loc să suprapui lungimile și masele, care nu pot fi adunate în mod semnificativ:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Multe nume de categorii aglomerează axa orizontală. Orientează barele pe orizontală, astfel încât etichetele să fie mai ușor de citit, fără a schimba numărătorile.

✅ Observă că folosești Pandas pentru a gestiona datele, apoi lași Matplotlib să creeze graficul.

Deoarece există multe categorii, plasează etichetele acestora pe axa verticală și folosește bare orizontale:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![categorie și lungime](../../../../translated_images/ro/category-counts-02.0b9a0a4de42275ae.webp)

Categoria „Rațe/, gâște/și păsări acvatice” are cele mai multe specii enumerate: 45. Asta nu înseamnă că include cele mai multe păsări individuale din Minnesota; setul de date nu măsoară abundența. Include numărătorile pe categorii într-un tabel alături de grafic, astfel încât cititorii să poată afla valorile exacte fără să se bazeze pe imagine.

✅ Încearcă și alte numărători pentru acest set de date. Te surprinde ceva?

## Compararea datelor

Poți încerca diferite comparații ale datelor grupate creând axe noi. Încearcă să compari MaxLength pentru o pasăre în funcție de categoria acesteia:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![compararea datelor](../../../../translated_images/ro/category-length-02.7304bf519375c980.webp)

Compară valorile cu ceea ce te aștepți să observi la aceste păsări, dar verifică tabelul înainte de a accepta rezultatul. Un grafic care pare plauzibil nu dovedește că măsurătorile de la bază sunt corecte.

Poți crea vizualizări mai interesante cu grafice cu bare suprapunând datele. Să suprapunem lungimea minimă și cea maximă pentru o anumită categorie de păsări:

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

Fiecare categorie are o bară pentru valoarea maximă a celei mai mari lungimi și alta pentru valoarea minimă a celei mai mici lungimi. Aceste valori extreme pot proveni de la specii diferite, așadar diferența nu reprezintă intervalul de creștere al unei singure păsări. Imaginile istorice prezintă versiuni anterioare; folosește agregarea explicită și legenda din codul actual.

![valori suprapuse](../../../../translated_images/ro/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Provocare

Acest set de date despre păsări oferă o mulțime de informații despre diferite tipuri de păsări dintr-un anumit ecosistem. Caută pe internet și vezi dacă poți găsi alte seturi de date despre păsări. Exersează crearea unor diagrame și grafice despre aceste păsări pentru a descoperi lucruri pe care nu le știai.

## [Test de după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Recapitulare și studiu individual

Această primă lecție ți-a oferit câteva informații despre utilizarea Matplotlib pentru vizualizarea cantităților. Documentează-te despre alte modalități de a lucra cu seturi de date în scopul vizualizării. [Plotly](https://github.com/plotly/plotly.py) este o bibliotecă pe care nu o vom aborda în aceste lecții, așa că află ce poate oferi.

## Temă

[Linii, diagrame de dispersie și bare](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->