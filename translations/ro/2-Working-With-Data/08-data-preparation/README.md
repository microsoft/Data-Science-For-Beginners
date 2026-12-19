# Lucrul cu datele: pregătirea datelor

|![ Schiță de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Pregătirea datelor - _Schiță de [@nitya](https://twitter.com/nitya)_ |

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/14)



În funcție de sursa lor, datele brute pot conține inconsecvențe care vor îngreuna analiza și modelarea. Cu alte cuvinte, aceste date pot fi clasificate drept „murdare” și vor trebui curățate. Această lecție se concentrează pe tehnici de curățare și transformare a datelor pentru a face față problemelor legate de date lipsă, inexacte sau incomplete. Subiectele abordate în această lecție vor folosi Python și biblioteca Pandas și vor fi [demonstrate în notebook](notebook.ipynb) din acest director.

Folosiți cerințele Python din directorul rădăcină și rulați din directorul acestei lecții. Notebookul generează intenționat o eroare `TypeError` la însumarea unui tablou care conține `None`; citiți explicația, apoi continuați cu celula următoare. Această singură celulă este etichetată `raises-exception` pentru validare limitată. Celulele de exercițiu care conțin doar comentarii și TODO-ul final rămân de rezolvat de către cursanți, nu sunt soluții completate.

Atribuiți explicit coloanele completate, de exemplu `df['age'] = df['age'].fillna(df['age'].median())`. Nu folosiți `df['age'].fillna(..., inplace=True)`: modificarea unei serii selectate nu actualizează în mod fiabil seria părinte, mai ales cu Copy-on-Write din pandas. Completarea înainte și/completarea înapoi folosesc `.ffill()` și `.bfill()`; folosiți-le numai când ordinea rândurilor are o relație semnificativă.

Pentru potriviri aproape identice, `.str.strip()` elimină spațiile de la capete; `.str.replace(r'\s+', ' ', regex=True).str.strip()` elimină și spațiile multiple din interior. Numele care se potrivesc sunt candidate pentru verificare, **nu identificatori unici ai persoanelor**. Notebookul semnalează candidații și păstrează ID-urile distincte și înregistrările de achiziție, în loc să șteargă persoanele fără avertisment.

## Obiectivele lecției și cerințele preliminare

După lecția 07, veți inspecta valorile lipsă, veți alege și justifica o strategie de curățare și veți distinge o înregistrare duplicată de un posibil nume comun. Mediul Python din directorul rădăcină oferă bibliotecile necesare; nu este nevoie de un cont de serviciu. Păstrați valorile originale și explicați fiecare transformare, astfel încât altcineva să vă poată verifica deciziile.

## Importanța curățării datelor

- **Ușurința în utilizare și reutilizare**: Când datele sunt organizate și normalizate corespunzător, este mai ușor să le căutați, să le folosiți și să le partajați cu alte persoane.

- **Consecvență**: În știința datelor este adesea necesar să lucrați cu mai multe seturi de date, care provin din surse diferite și trebuie îmbinate. Asigurarea unei standardizări comune pentru fiecare set de date va garanta că datele rămân utile și după ce sunt îmbinate într-un singur set de date.

- **Calitatea modelului**: O curățare adecvată poate îmbunătăți calitatea modelului; imputarea sau ștergerea nejustificată poate introduce, de asemenea, biais. Ajustați transformările învățate numai pe datele de antrenare și evaluați efectul acestora, în loc să presupuneți că fiecare etapă de curățare este benefică.

## Obiective și strategii comune de curățare

- **Explorarea unui set de date**: Explorarea datelor, abordată într-o [lecție ulterioară](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) vă poate ajuta să descoperiți date care trebuie curățate. Observarea vizuală a valorilor dintr-un set de date vă poate ajuta să vă formați așteptări despre aspectul restului datelor sau să vă faceți o idee despre problemele care pot fi rezolvate. Explorarea poate include interogări de bază, vizualizări și eșantionare.

-  **Formatare**: În funcție de sursă, datele pot prezenta inconsecvențe de formatare. Acest lucru poate crea probleme la căutarea și reprezentarea valorilor, care pot fi prezente în setul de date, dar reprezentate incorect în vizualizări sau în rezultatele interogărilor. Problemele obișnuite de formatare țin de spații albe, date calendaristice și tipuri de date. Rezolvarea problemelor de formatare revine, de obicei, persoanelor care folosesc datele. De exemplu, standardele de reprezentare a datelor calendaristice și a numerelor pot varia de la o țară la alta. 

- **Duplicări**: Rândurile repetate pot apărea în urma unui import accidental repetat, a unui eveniment repetat legitim sau a unei îmbinări de tip unu-la-mai-mulți. Înainte de a elimina ceva, definiți ce reprezintă o înregistrare. Verificați identificatorii și totalurile pentru a distinge înregistrările duplicate de valorile repetate.

- **Date lipsă**: Datele lipsă pot provoca inexactități, precum și rezultate slabe sau părtinitoare. Uneori, problema poate fi rezolvată prin reîncărcarea datelor, completarea valorilor lipsă cu ajutorul calculelor și al codului, de exemplu în Python, sau pur și simplu prin eliminarea valorii și a datelor corespunzătoare. Există numeroase motive pentru care pot lipsi date, iar acțiunile întreprinse pentru a rezolva problema pot depinde de modul și de motivul pentru care acestea au lipsit inițial. 

## Explorarea informațiilor dintr-un DataFrame
>
> **Obiectivul lecției:** La sfârșitul acestei subsecțiuni, ar trebui să puteți găsi cu ușurință informații generale despre datele stocate în DataFrame-urile pandas.

După ce încărcați datele în pandas, cel mai probabil acestea vor fi într-un DataFrame(consultați lecția [anterioară](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) pentru o prezentare detaliată). Totuși, dacă setul de date din DataFrame are 60.000 de rânduri și 400 de coloane, de unde începeți pentru a vă face o idee despre datele cu care lucrați? Din fericire, [pandas](https://pandas.pydata.org/) oferă câteva instrumente utile pentru a examina rapid informațiile generale despre un DataFrame, pe lângă primele și ultimele rânduri.

Pentru a explora această funcționalitate, vom importa biblioteca Python scikit-learn și vom folosi un set de date emblematic: setul de date **Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |lungimea sepalelor (cm)|lățimea sepalelor (cm)|lungimea petalelor (cm)|lățimea petalelor (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Pentru început, metoda `info()` este folosită pentru a afișa un rezumat al conținutului unui `DataFrame`. Să examinăm acest set de date pentru a vedea ce conține:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Din acestea, știm că setul de date *Iris* are 150 de înregistrări în patru coloane, fără valori nule. Toate datele sunt stocate ca numere în virgulă mobilă pe 64 de biți.

- **DataFrame.head()**: Apoi, pentru a verifica conținutul efectiv al `DataFrame`, folosim metoda `head()` . Să vedem cum arată primele câteva rânduri din `iris_df` :

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: În schimb, pentru a verifica ultimele câteva rânduri din `DataFrame`, folosim metoda `tail()` :

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Concluzie:** Chiar și simpla examinare a metadatelor despre informațiile dintr-un DataFrame sau a primelor și ultimelor câteva valori vă poate oferi imediat o idee despre dimensiunea, forma și conținutul datelor cu care lucrați.

## Gestionarea datelor lipsă
>
> **Obiectivul lecției:** La sfârșitul acestei subsecțiuni, ar trebui să știți cum să înlocuiți sau să eliminați valorile nule din DataFrame-uri.

Multe seturi de date conțin valori lipsă. Modul în care le gestionați poate afecta atât analiza, cât și deciziile bazate pe aceasta.

Un marcaj pe care l-ați întâlnit deja este `NaN`, adică Not a Number (nu este un număr). Este o valoare specială în virgulă mobilă pe care pandas o folosește frecvent pentru a reprezenta o observație numerică lipsă.

Marcajul pentru valorile lipsă depinde de tipul de date: coloanele în virgulă mobilă folosesc de obicei `NaN`, coloanele de tip dată și oră folosesc `NaT`, iar tipurile pandas care acceptă valori nule pot folosi `pd.NA`. Python `None` poate apărea, de asemenea, în coloane de tip object sau poate fi convertit în marcajul pentru valori lipsă al coloanei. Folosiți `isna()`/`notna()` în loc să comparați direct valorile cu aceste marcaje și verificați tipul de date înainte de a alege o operație.

Explorați `NaN` și `None` în [notebookul](notebook.ipynb)acestei lecții. Instrucțiunea intenționată `TypeError` demonstrează un tablou NumPy de tip object, nu comportamentul tuturor operațiilor de agregare din pandas.

- **Detectarea valorilor nule**: În `pandas`, metodele `isnull()` și `notnull()` sunt principalele metode pentru detectarea datelor nule. Ambele returnează măști booleene pentru datele dvs. Vom folosi `numpy` pentru valorile `NaN` :

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Priviți cu atenție rezultatul. Zero este un număr valid, nu o valoare lipsă. Șirul gol `''` este, de asemenea, tratat aici ca o valoare prezentă. Dacă sursa dvs. folosește un șir gol pentru a însemna „necunoscut”, documentați această convenție și convertiți explicit șirul într-un marcaj pentru valori lipsă înainte de analiză.

Acum, să inversăm abordarea și să folosim aceste metode într-un mod mai apropiat de utilizarea lor practică. Puteți folosi direct măști booleene ca ``Series`` sau ``DataFrame`` indici, ceea ce poate fi util când lucrați cu valori lipsă (sau prezente) izolate.

> **Concluzie**: Metodele `isnull()` și `notnull()` produc rezultate similare când le folosiți în `DataFrame`uri: afișează rezultatele și indicii acestora, ceea ce vă va fi de mare ajutor în timp ce analizați datele.

- **Eliminarea valorilor nule**: pandas poate elimina intrările lipsă dintr-un `Series` sau rânduri și coloane dintr-un `DataFrame`. Dimensiunea setului de date, de una singură, nu justifică ștergerea: mai întâi, analizați de ce lipsesc valorile și dacă eliminarea lor ar putea denatura rezultatele. Pentru a vedea operația, reveniți la `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Înainte de a atribui rezultatul înapoi, `example1.dropna()` selectează aceleași valori ca `example1[example1.notnull()]`. Atribuirea rezultatului înlocuiește variabila noastră cu seria filtrată; etichetele de index rămase sunt tot 0 și 2.

Deoarece `DataFrame`urile au două dimensiuni, acestea oferă mai multe opțiuni pentru eliminarea datelor.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Ați observat că pandas a convertit două dintre coloane în numere în virgulă mobilă pentru a putea include valorile `NaN`?)

Nu puteți elimina o singură valoare dintr-un `DataFrame`, așa că trebuie să eliminați rânduri sau coloane întregi. În funcție de ceea ce faceți, poate fi necesar să eliminați unele sau altele, iar pandas vă oferă opțiuni pentru ambele cazuri. Deoarece în știința datelor coloanele reprezintă, în general, variabile, iar rândurile reprezintă observații, este mai probabil să eliminați rânduri; setarea implicită pentru `dropna()` elimină toate rândurile care conțin valori nule:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Dacă este necesar, puteți elimina valorile NA din coloane. Folosiți `axis=1` pentru aceasta:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Rețineți că astfel se pot elimina multe date pe care ați dori să le păstrați, mai ales în seturile de date mai mici. Ce se întâmplă dacă doriți să eliminați doar rândurile sau coloanele care conțin mai multe valori nule, ori chiar numai pe cele care conțin exclusiv valori nule? Specificați aceste setări în `dropna` cu parametrii `how` și `thresh` .

În mod implicit, `how='any'`. Folosiți `help(example2.dropna)` pentru a examina opțiunile disponibile. Setarea `how='all'` elimină doar rândurile sau coloanele ale căror valori lipsesc în totalitate. Să adăugăm o coloană complet lipsă în exemplul nostru:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parametrul `thresh` oferă un control mai precis: stabiliți numărul de valori *prezente* necesare într-un rând sau într-o coloană pentru ca acesta să fie păstrat:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Aici, primul și ultimul rând au fost eliminate, deoarece conțin doar două valori care nu sunt nule.

- **Completarea valorilor lipsă**: În funcție de setul de date, uneori poate avea mai mult sens să completezi valorile lipsă cu valori valide decât să le elimini. Ai putea folosi `isnull` pentru a face acest lucru direct, dar poate fi anevoios, mai ales dacă ai multe valori de completat. Deoarece aceasta este o sarcină atât de frecventă în știința datelor, pandas oferă `fillna`, care returnează o copie a `Series` sau `DataFrame` în care valorile lipsă sunt înlocuite cu o valoare aleasă de tine. Să creăm încă un exemplu `Series` pentru a vedea cum funcționează în practică.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Poți completa toate valorile lipsă cu o singură valoare, cum ar fi `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Poți **completa înainte** valorile lipsă, folosind ultima valoare validă pentru a completa o valoare lipsă:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Poți și **completa înapoi** pentru a propaga înapoi următoarea valoare validă și a completa o valoare lipsă:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Pentru un `DataFrame`, poți specifica un `axis` de-a lungul căruia să completezi valorile lipsă. Folosind din nou `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Observă că, atunci când nu există o valoare anterioară pentru completarea înainte, valoarea lipsă rămâne neschimbată.

Acesta este un exemplu mecanic, nu o recomandare de a copia valori între coloane fără legătură. Completarea unei temperaturi lipsă cu o valoare din coloana cu populația alăturată nu ar avea sens. Folosește completarea înainte numai dacă ordinea și semnificația observațiilor o justifică.

> **Ideea principală:** Există mai multe moduri de a trata valorile lipsă din seturile tale de date. Strategia pe care o folosești (fie că le elimini, le înlocuiești sau chiar modul în care le înlocuiești) ar trebui să depindă de particularitățile datelor respective. Pe măsură ce lucrezi mai mult cu seturi de date și interacționezi cu ele, vei înțelege mai bine cum să tratezi valorile lipsă.

## Eliminarea datelor duplicate

> **Obiectiv de învățare:** La sfârșitul acestei subsecțiuni, ar trebui să poți identifica și elimina valorile duplicate din DataFrame-uri.

Pe lângă datele lipsă, vei întâlni adesea date duplicate în seturi de date din lumea reală. Din fericire, `pandas` oferă o modalitate simplă de a detecta și elimina intrările duplicate.

- **Identificarea duplicatelor: `duplicated`**: Poți identifica cu ușurință valorile duplicate folosind metoda `duplicated` din pandas, care returnează o mască booleană ce indică dacă o intrare dintr-un `DataFrame` este un duplicat al uneia anterioare. Să creăm încă un exemplu `DataFrame` pentru a vedea cum funcționează.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |litere|numere|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Eliminarea duplicatelor: `drop_duplicates`:** returnează pur și simplu o copie a datelor din care toate valorile `duplicated` sunt `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Atât `duplicated` cât și `drop_duplicates` folosesc în mod implicit toate coloanele, dar poți specifica să examineze doar un subset de coloane din `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Ideea principală:** Analizează înregistrările duplicate înainte de a le elimina. Tranzacțiile, măsurătorile sau numele repetate pot fi legitime. Definește cheia înregistrării și verifică efectul asupra totalurilor; documentează rândurile eliminate.


## 🚀 Provocare

Toate materialele discutate sunt disponibile sub forma unui [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). În plus, după fiecare secțiune sunt incluse exerciții; încearcă să le rezolvi!

## [Chestionar de după curs](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Recapitulare și studiu individual

Există multe modalități de a explora și de a aborda pregătirea datelor pentru analiză și modelare, iar curățarea datelor este o etapă importantă, care presupune lucru practic. Încearcă aceste provocări de pe Kaggle pentru a explora tehnici care nu au fost abordate în această lecție.

- [Provocarea de curățare a datelor: analizarea datelor calendaristice](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Provocarea de curățare a datelor: scalarea și normalizarea datelor](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Temă

[Evaluarea datelor dintr-un formular](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->