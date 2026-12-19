# Lucrul cu date: Python și biblioteca Pandas

| ![ Sketchnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Lucrul cu Python - _Sketchnote de [@nitya](https://twitter.com/nitya)_                 |

[![Video introductiv](../../../../translated_images/ro/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

În timp ce bazele de date oferă modalități foarte eficiente pentru stocarea datelor și interogarea acestora folosind limbaje de interogare, cea mai flexibilă metodă de procesare a datelor este scrierea propriului program pentru manipularea datelor. În multe cazuri, efectuarea unei interogări în baza de date ar fi o metodă mai eficientă. Totuși, în unele cazuri când este necesară o procesare mai complexă a datelor, aceasta nu poate fi făcută ușor cu SQL. 
Procesarea datelor poate fi programată în orice limbaj de programare, însă există anumite limbaje care sunt la un nivel mai înalt în ceea ce privește lucrul cu datele. Oamenii de știință în date preferă de obicei unul dintre următoarele limbaje:

* **[Python](https://www.python.org/)**, un limbaj de programare de uz general, considerat adesea una dintre cele mai bune opțiuni pentru începători datorită simplității sale. Python dispune de multe biblioteci suplimentare care vă pot ajuta să rezolvați numeroase probleme practice, cum ar fi extragerea datelor dintr-o arhivă ZIP sau conversia unei imagini în tonuri de gri. Pe lângă știința datelor, Python este folosit adesea și pentru dezvoltarea web. 
* **[R](https://www.r-project.org/)** este un limbaj și un mediu de programare concepute pentru calcul statistic și grafică. Depozitul de pachete CRAN oferă numeroase instrumente pentru analiză.
* **[Julia](https://julialang.org/)** este un limbaj de uz general conceput pentru calcul numeric de înaltă performanță. Performanța depinde de implementare și de volumul de lucru, nu doar de limbaj.

În această lecție, ne vom concentra pe utilizarea Python pentru procesarea simplă a datelor. Vom presupune o familiaritate de bază cu limbajul. Dacă dorești un tur mai aprofundat al Python, poți consulta una dintre următoarele resurse:

* [Învață Python într-un mod distractiv cu grafică Turtle și fractali](https://github.com/shwars/pycourse) - curs introductiv rapid pe GitHub pentru Programarea în Python
* [Fă-ți primii pași cu Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Parcurs de învățare pe [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Datele pot veni în multe forme. În această lecție, vom lua în considerare trei forme de date - **date tabulare**, **text** și **imagini**.

Ne vom concentra pe câteva exemple de prelucrare a datelor, în loc să oferim o prezentare completă a tuturor bibliotecilor conexe. Acest lucru îți va permite să înțelegi ideea principală despre ce este posibil și te va lăsa cu o înțelegere a unde să găsești soluții la problemele tale când ai nevoie.

> **Cel mai util sfat**. Când ai nevoie să faci o anumită operațiune pe date și nu știi cum, încearcă să cauți pe internet. [Stackoverflow](https://stackoverflow.com/) conține de obicei multe exemple utile de cod Python pentru multe sarcini tipice. 



## [Test pre-lecture](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Obiective de învățare și cerințe preliminare

Veți alinia Series după index, veți filtra și grupa DataFrames, veți gestiona numărători indexate temporal și veți extrage coocurențe simple de termeni. Cunoștințele de bază de Python și cerințele din rădăcina proiectului sunt prerechizite. Rulați notebookurile din directorul acestei lecții; folosiți date istorice/sintetice locale înainte de a încerca date externe opționale.

## Date tabulare și Dataframes

Ai întâlnit deja date tabulare când am vorbit despre bazele de date relaționale. Când ai multe date conținute în mai multe tabele diferite legate între ele, cu siguranță are sens să folosești SQL pentru a lucra cu ele. Totuși, există multe cazuri în care avem un tabel de date și avem nevoie să obținem anumite **înțelegeri** sau **informații** despre aceste date, cum ar fi distribuția, corelația între valori, etc. În știința datelor, sunt multe cazuri când trebuie să facem diverse transformări ale datelor originale, urmate de vizualizare. Ambele etape pot fi făcute ușor folosind Python.

Există două biblioteci foarte utile în Python care te pot ajuta să lucrezi cu date tabulare:

* **[Pandas](https://pandas.pydata.org/)** îți permite să manipulezi așa-numitele **Dataframes**, care sunt analogice tabelelor relaționale. Poți avea coloane denumite și poți efectua diferite operațiuni pe rânduri, coloane și Dataframes în general. 
* **[Numpy](https://numpy.org/)** este o bibliotecă pentru lucrul cu **tensorii**, adică **matrice multidimensionale**. Matricea are valori de același tip de bază și este mai simplă decât un Dataframe, dar oferă mai multe operațiuni matematice și creează mai puțin overhead.

Există și câteva alte biblioteci despre care ar trebui să știi:

* **[Matplotlib](https://matplotlib.org/)** este o bibliotecă folosită pentru vizualizarea datelor și trasarea graficelor
* **[SciPy](https://www.scipy.org/)** este o bibliotecă cu câteva funcții științifice suplimentare. Am întâlnit deja această bibliotecă vorbind despre probabilitate și statistică

Iată un fragment de cod pe care l-ai folosi de obicei pentru a importa acele biblioteci la începutul programului tău Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas se bazează pe câteva concepte de bază.

### Serie (Series)

**Serie** este o secvență de valori, similară unei liste sau unui array numpy. Diferența principală este că seria are și un **index** și când operăm pe serii (de exemplu, le adunăm), indexul este luat în considerare. Indexul poate fi un număr întreg simplu (este indexul utilizat implicit când creăm o serie din listă sau array), sau poate avea o structură complexă, cum ar fi interval de date.

> **Notă**: Există niște cod introductiv Pandas în caietul atașat [`notebook.ipynb`](notebook.ipynb). Aici prezentăm doar câteva exemple, dar ești binevenit să verifici întregul caiet.

Consideră un exemplu: vrem să analizăm vânzările locației noastre de înghețată. Să generăm o serie de numere ale vânzărilor (numărul de articole vândute în fiecare zi) pentru o anumită perioadă:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Reprezentare a seriei temporale](../../../../translated_images/ro/timeseries-1.80de678ab1cf727e.webp)

Acum, să presupunem că în fiecare săptămână organizăm o petrecere pentru prieteni și aducem suplimentar 10 pachete de înghețată pentru petrecere. Putem crea o altă serie, indexată după săptămâni, pentru a demonstra acest lucru:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Când adunăm două serii, obținem numărul total:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Reprezentare a seriei temporale](../../../../translated_images/ro/timeseries-2.aae51d575c55181c.webp)

> **Rețineți** că `items_sold + additional_items` ar produce `NaN` (*Nu este un număr*) pentru datele care lipsesc din `additional_items`. pandas aliniază cele două Series după etichetele datelor. Aici `fill_value=0` este potrivit deoarece lipsa unei înregistrări săptămânale înseamnă zero pachete suplimentare, nu un număr necunoscut de vânzări.

Cu seriile temporale, putem și **reasambla (resample)** seria cu intervale de timp diferite. De exemplu, să presupunem că vrem să calculăm media vânzărilor lunar. Putem folosi următorul cod:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Media lunară a seriei temporale](../../../../translated_images/ro/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Un DataFrame este în esență o colecție de serii cu același index. Putem combina mai multe serii într-un DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Aceasta va crea un tabel orizontal ca acesta:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Putem folosi și Serii ca și coloane, și specifica numele coloanelor printr-un dicționar:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Aceasta ne va da un tabel de acest fel:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Notă** că putem obține acest layout al tabelului și prin transpusa tabelului anterior, de exemplu scriind 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Aici `.T` înseamnă operația de transpunere a DataFrame-ului, adică schimbarea rândurilor în coloane și invers, iar `rename` ne permite să redenumim coloanele pentru a corespunde exemplului anterior.

Iată câteva dintre cele mai importante operațiuni pe care le putem face cu DataFrame-urile:

**Selecția coloanelor**. Putem selecta coloane individuale scriind `df['A']` - această operațiune returnează o Serie. Putem de asemenea să selectăm un subset de coloane într-un alt DataFrame scriind `df[['B','A']]` - aceasta returnează un alt DataFrame.

**Filtrarea** doar a anumitor rânduri după criterii. De exemplu, pentru a păstra doar rândurile cu coloana `A` mai mare decât 5, scriem `df[df['A']>5]`.

> **Notă**: Modul în care funcționează filtrarea este următorul. Expresia `df['A']<5` returnează o serie booleană, care indică dacă expresia este `True` sau `False` pentru fiecare element al seriei originale `df['A']`. Când o serie booleană este folosită ca index, returnează un subset de rânduri din DataFrame. Prin urmare, nu este posibil să folosești o expresie booleană arbitrară în Python, de exemplu, scriind `df[df['A']>5 and df['A']<7]` ar fi greșit. În schimb, trebuie să folosești operatorul special `&` pentru seriile booleene, scriind `df[(df['A']>5) & (df['A']<7)]` (*parantezele sunt importante aici*).

**Crearea unor coloane noi calculabile**. Putem crea cu ușurință coloane noi calculabile pentru DataFrame-ul nostru folosind expresii intuitive de acest fel:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Acest exemplu calculează deviația lui A față de valoarea sa medie. Ceea ce se întâmplă aici este că calculăm o serie și apoi îi atribuim rezultatul pe partea stângă, creând o coloană nouă. Prin urmare, nu putem folosi operații care nu sunt compatibile cu serii, de exemplu codul de mai jos este greșit:

```python
# Cod greșit -> df['ADescr'] = "Low" dacă df['A'] < 5 altfel "Hi"
df['LenB'] = len(df['B']) # <- Rezultat greșit
``` 

Ultimul exemplu, deși este corect din punct de vedere sintactic, produce un rezultat greșit deoarece asignează lungimea întregii serii `B` tuturor valorilor din coloană, nu lungimea elementelor individuale, cum intenționam.

Dacă avem nevoie să calculăm expresii complexe ca aceasta, putem folosi funcția `apply`. Ultimul exemplu poate fi scris astfel:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# sau
df['LenB'] = df['B'].apply(len)
```

După operațiile de mai sus, vom ajunge la următorul DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Selectarea rândurilor pe baza numerelor** poate fi făcută folosind constructul `iloc`. De exemplu, pentru a selecta primele 5 rânduri din DataFrame:

```python
df.iloc[:5]
```

**Gruparea** este folosită adesea pentru a obține un rezultat similar cu *tabelele pivot* din Excel. Să presupunem că vrem să calculăm media valorii coloanei `A` pentru fiecare număr dat de `LenB`. Atunci putem grupa DataFrame-ul după `LenB` și apela `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Dacă vrem să calculăm media și numărul de elemente din grup, putem folosi funcția mai complexă `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Aceasta ne oferă următorul tabel:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Obținerea datelor

Am văzut cum se construiesc serii și DataFrame-uri din obiecte Python. Datele pot proveni și dintr-un fișier CSV. Rulând comanda din directorul acestei lecții, încărcați setul de date despre miere inclus în pachet cu:

```python
df = pd.read_csv('../../data/honey.csv')
```

Vom vedea mai multe exemple de încărcare a datelor, inclusiv preluarea acestora de pe site-uri web externe, în secțiunea „Provocare”


### Tipărire și Plotare

Un Data Scientist trebuie adesea să exploreze datele, astfel că este important să putem vizualiza acestea. Când DataFrame-ul este mare, de multe ori vrem doar să ne asigurăm că facem totul corect prin afișarea primelor câteva rânduri. Acest lucru se poate face apelând `df.head()`. Dacă îl rulați din Jupyter Notebook, va afișa DataFrame-ul într-o formă tabelară frumoasă.

Am văzut și utilizarea funcției `plot` pentru a vizualiza anumite coloane. În timp ce `plot` este foarte util pentru multe sarcini și suportă multe tipuri diferite de grafice prin parametrul `kind=`, puteți oricând să folosiți biblioteca brută `matplotlib` pentru a crea ceva mai complex. Vom aborda vizualizarea datelor în detaliu în lecții separate ale cursului.

Această privire de ansamblu acoperă cele mai importante concepte din Pandas, însă biblioteca este foarte bogată și nu există limită la ceea ce puteți face cu ea! Să aplicăm acum aceste cunoștințe pentru a rezolva o problemă specifică.

## 🚀 Provocarea 1: Analiza Răspândirii COVID

Mai întâi, explorați **cazurile istorice raportate de COVID-19**, folosind instantaneul inclus de la Johns Hopkins CSSE, care acoperă **22 ianuarie–15 iunie 2020**. Depozitul [din amonte](https://github.com/CSSEGISandData/COVID-19) nu a mai publicat actualizări zilnice la 10 martie 2023. Acestea sunt numărători raportate, nu toate infecțiile și nici date de supraveghere actuale. Notebookul afișează intervalul de date și citește tabelul local de populație, astfel încât analiza implicită funcționează offline.

Deoarece vrem să demonstrăm cum să lucrăm cu date, vă invităm să deschideți [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) și să îl citiți de la început până la sfârșit. Puteți de asemenea să executați celulele și să rezolvați provocările pe care le-am lăsat pentru voi la final.

![COVID Spread](../../../../translated_images/ro/covidspread.f3d131c4f1d260ab.webp)

> Dacă nu știți cum să rulați cod într-un Jupyter Notebook, consultați [acest articol](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Lucrul cu Date Nestructurate

Deși datele vin foarte des sub formă tabelară, în unele cazuri trebuie să lucrăm cu date mai puțin structurate, de exemplu texte sau imagini. În acest caz, pentru a aplica tehnicile de procesare a datelor pe care le-am văzut mai sus, trebuie cumva să **extragem** date structurate. Iată câteva exemple:

* Extragerea cuvintelor-cheie din text și observarea frecvenței cu care apar
* Utilizarea rețelelor neuronale pentru a extrage informații despre obiectele din imagine
* Extragerea dimensiunilor imaginii sau a etichetelor obiectelor, verificând în același timp permisiunile și incertitudinea

## 🚀 Provocarea 2: Analiza Articolelor despre COVID

Exersați procesarea textului folosind opt **rezumate inventate** incluse în notebook. Acest set mic de date de test, licențiat conform licenței depozitului, face ca exercițiul implicit să fie reproductibil fără o descărcare voluminoasă. Nu este un corpus biomedical real și nu poate susține recomandări de tratament.

Calea opțională cu date reale folosește setul istoric [de date CORD-19](https://github.com/allenai/cord19). Ultima sa versiune a fost **2 iunie 2022**, cu peste un milion de lucrări indexate, potrivit administratorilor săi. Obțineți `metadata.csv` din instrucțiunile oficiale de lansare sau de pe Kaggle (poate fi necesară înregistrarea), examinați licențele setului de date și ale lucrărilor individuale și setați `CORD19_METADATA` la o cale locală către un fișier CSV. Înregistrați URL-ul sursei, data lansării, dimensiunea în octeți și suma de control SHA-256. Arhiva finală completă este listată la **18,7 GB**; evitați descărcarea textelor integrale doar pentru a obține metadatele. Nu are loc automat nicio descărcare externă.

Ambele căi necesită `abstract` și `publish_time` coloane. Rezumatele lipsă devin text gol; datele care nu pot fi interpretate sunt raportate și omise din analizele cronologice, nu din toate numărătorile termenilor. Notebookul numără mențiunile de cuvinte întregi și produce o **matrice de coocurență cu valori nenegative, de 11 × 7**. Menționarea simultană nu dovedește că un medicament tratează o afecțiune; contează negația, biaisul de publicare și volumele în schimbare ale publicațiilor. Numărătorile din ianuarie nu sunt eliminate pentru a face graficele mai netede.

Deschideți [`notebook-papers.ipynb`](notebook-papers.ipynb) și citiți-l de la început până la sfârșit. Puteți de asemenea să executați celulele și să rezolvați provocările pe care le-am lăsat pentru voi la final.

![Covid Medical Treatment](../../../../translated_images/ro/covidtreat.b2ba59f57ca45fbc.webp)

## Procesarea Datelor de Imagine

Recent, au fost dezvoltate modele AI foarte puternice care ne permit să înțelegem imaginile. Există multe sarcini care pot fi rezolvate folosind rețele neurale preantrenate sau servicii cloud. Câteva exemple includ:

* **Clasificarea imaginilor** atribuie o imagine unei categorii predefinite.
* **Detectarea obiectelor** localizează obiecte și le prezice categoriile.
* **Detectarea fețelor** localizează fețe; este diferită de identificarea unei persoane și nu stabilește emoția, identitatea de gen sau vârsta acesteia.

Acestea sunt concepte opționale, nu o cerință pentru furnizarea unui serviciu cloud. Aceste [lecții de viziune computerizată din AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) oferă o cale conceptuală suplimentară. Acest curs păstrează știința datelor clasică și Azure Machine Learning pentru exercițiile sale ulterioare în cloud.

**Notă privind serviciul (revizuită în decembrie 2026):** În cazul Face API, [documentația atributelor sale](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) afirmă că funcționalitățile de detectare a emoțiilor și a genului au fost retrase, iar cele legate de vârstă sunt limitate. Nu urmați atelierele mai vechi care promit inferențe fără restricții. Consultați [prezentarea generală actuală](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) și [politica de acces limitat](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) înainte de a lua în considerare un serviciu biometric. Funcțiile de recunoaștere au cerințe de eligibilitate și aprobare. Obțineți consimțământul corespunzător, reduceți la minimum perioada de păstrare și evitați să deduceți stările interioare ale oamenilor pe baza aspectului lor.

## Concluzie

Indiferent dacă aveți deja date structurate sau nestructurate, folosind Python puteți realiza toate etapele legate de procesarea și înțelegerea datelor. Este probabil cea mai flexibilă modalitate de procesare a datelor, iar acesta este motivul pentru care majoritatea oamenilor de știință în date folosesc Python ca principală unealtă. Învățarea profundă a Python-ului este cu siguranță o idee bună dacă sunteți serioși în călătoria voastră în domeniul științei datelor!

## [Test de evaluare post-lectură](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Recapitulare & Auto-studiu

**Cărți**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Resurse Online**

* Oficial [10 minute pentru Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Documentație despre vizualizarea în Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Învățare automată pentru începători: pregătirea datelor pentru regresie](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) conectează aceste tabele și grafice cu predicția clasică; este un material suplimentar, nu un înlocuitor pentru această lecție.

### Configurarea și rezultatele de referință

Folosiți ghidul principal de [instalare](../../INSTALLATION.md) și cerințele, apoi rulați notebookurile Python din directorul acestei lecții. Niciun notebook nu instalează pachete. Exemplul de grupare de bază selectează explicit coloanele numerice `A` și `DivA` coloanele; numărul total al grupurilor este nouă. `ME` reprezintă frecvența de reeșantionare la sfârșit de lună. Căile COVID și synthetic-papers nu necesită conexiune la rețea.

Opționalul [notebook R](R/notebook.ipynb) utilizează un nucleu R și `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, precum și `repr` pachete. Rulați-l din `R`; utilizează date generate și nu este validat printr-o execuție Python. Instalați dependențele R în afara notebookului, urmând instrucțiunile pentru mediul dvs. R.

Cu `Rscript` și cele șase pachete deja disponibile, rulați etapa de validare fără instalare din rădăcina depozitului:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Runnerul folosește doar biblioteca standard Python pentru a extrage fără modificări fiecare celulă de cod R, apoi invocă `Rscript --vanilla` folosind calea către `R` director ca director de lucru. Verifică datele anilor bisecți, 52 de adăugări de duminică, gestionarea valorilor lipsă, mediile lunare, mediile grupurilor/numărările și cinci grafice PDF de câte o pagină. Expresiile ggplot vizibile sunt afișate explicit, în concordanță cu comportamentul de afișare al notebookului. Nu completează niciodată exercițiile, nu instalează pachete și nu modifică notebookul.

Artefactele sunt stocate într-un director unic aflat sub `2-Working-With-Data/tests/artifacts`; folosiți `--output-dir <directory>` pentru a alege o altă rădăcină pentru artefacte. Absența R sau a pachetelor este raportată ca **BLOCKED** cu un cod de ieșire diferit de zero, nu ca o reușită. Execuția are un timeout de 180 de secunde. Testele structurale pot rula fără R folosind `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, dar ele nu **stabilesc** că exemplele R se execută.

**Învățarea Python**

* [Învață Python într-un mod distractiv cu Turtle Graphics și fractali](https://github.com/shwars/pycourse)
* [Fă-ți primii pași în Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Parcurs de învățare pe [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Temă

[Realizează un studiu mai detaliat al datelor pentru provocările de mai sus](assignment.md)

## Mulțumiri

Această lecție a fost creată cu ♥️ de [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->