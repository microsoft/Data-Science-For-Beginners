# Ciclul științei datelor: analiză

|![ Schiță vizuală de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Ciclul științei datelor: analiză - _Schiță vizuală de [@nitya](https://twitter.com/nitya)_ |

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Obiective de învățare și condiții preliminare

Folosește mediul Python al cursului și pornește notebookul din acest
director. Pe baza lecțiilor 7 și 14, vei rezuma, eșantiona și
interoga datele; vei identifica inconsecvențe și vei explica de ce tiparele nu
dovedesc, prin ele însele, cauzalitatea sau reprezentativitatea.

Etapa de analiză din ciclul datelor investighează dacă datele disponibile pot ajuta la găsirea unui răspuns la o întrebare. Poate dezvălui că sunt necesare dovezi suplimentare sau diferite. În această etapă se poate evalua și dacă un model abordează problema dorită. Lecția se concentrează pe analiza exploratorie a datelor (AED): tehnici de descoperire a caracteristicilor, relațiilor și limitărilor înainte de modelare.

 Vom folosi un set de date exemplificativ de pe [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) pentru a arăta cum poate fi aplicat acest lucru cu Python și biblioteca Pandas. Setul de date conține numărul unor cuvinte frecvente găsite în e-mailuri, iar sursele acestor e-mailuri sunt anonime. Folosește [notebookul](notebook.ipynb) din acest director pentru a urmări lecția.

## Analiza exploratorie a datelor

În etapa de colectare din ciclul de viață, datele sunt achiziționate, iar problemele și întrebările sunt identificate. Dar cum știm dacă datele pot contribui la rezultatul dorit? 
Amintește-ți că un specialist în știința datelor poate pune următoarele întrebări atunci când colectează datele:

-   Am suficiente date pentru a rezolva această problemă?
-   Datele au o calitate acceptabilă pentru această problemă?
-   Dacă descopăr informații suplimentare prin intermediul acestor date, ar trebui să luăm în considerare schimbarea sau redefinirea obiectivelor?
Analiza exploratorie a datelor este procesul prin care ajungem să cunoaștem datele și poate fi folosită pentru a răspunde la aceste întrebări, precum și pentru a identifica dificultățile întâmpinate în lucrul cu setul de date. Să analizăm câteva dintre tehnicile folosite în acest scop.

## Profilarea datelor, statistici descriptive și Pandas

Cum evaluăm dacă avem suficiente date pentru a rezolva această problemă? Profilarea datelor poate rezuma și colecta informații generale despre setul nostru de date prin tehnici de statistică descriptivă. Profilarea datelor ne ajută să înțelegem ce informații sunt disponibile, iar statisticile descriptive ne ajută să înțelegem câte elemente avem. 

În lecțiile anterioare, am folosit metoda [`describe()` metoda](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) din pandas pentru a rezuma coloanele numerice. Aceasta raportează numărul de valori nenule, valorile minime și maxime, mediile, abaterile standard și cuantilele. Aceste rezumate te ajută să verifici acoperirea și valorile neobișnuite, dar nu dovedesc, prin ele însele, că datele sunt suficiente sau reprezentative.

## Eșantionare și interogare

Explorarea unui set mare de date în întregime poate dura mult. Un eșantion este o selecție mai restrânsă, care ne ajută să inspectăm datele. Un eșantion mai mare și bine conceput poate reduce incertitudinea aleatorie, dar dimensiunea sa, de una singură, nu poate corecta eroarea de selecție. Pentru a generaliza la o populație, trebuie să înțelegem cum au fost selectate observațiile. Notebookul folosește `random_state=42` astfel încât inspectarea celor zece rânduri să poată fi repetată; acest lucru nu face ca sursa e-mailurilor să fie reprezentativă.
Pandas include funcția [`sample()` în biblioteca sa](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) căreia îi poți transmite un argument care specifică numărul de eșantioane aleatorii pe care dorești să le obții și să le folosești. 

Interogarea generală a datelor te poate ajuta să răspunzi la întrebări generale și să verifici ipoteze. Spre deosebire de eșantionare, interogările îți permit să controlezi și să te concentrezi asupra anumitor părți ale datelor despre care ai întrebări. 
Metoda [`query()` metodă](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtrează **rânduri** folosind o condiție. În notebook, `email_df.query("the < to")` selectează e-mailurile care conțin mai multe apariții ale lui „to” decât ale lui „the”. Selectarea coloanelor este o operație separată, de exemplu `email_df[["the", "to"]]`.

## Explorarea cu ajutorul vizualizărilor

Nu trebuie să aștepți până când datele sunt curățate și analizate în detaliu pentru a începe să creezi vizualizări. De fapt, o reprezentare vizuală în timpul explorării poate ajuta la identificarea tiparelor, relațiilor și problemelor din date. În plus, vizualizările oferă un mijloc de comunicare cu persoanele care nu se ocupă de gestionarea datelor și pot fi o ocazie de a împărtăși și clarifica întrebări suplimentare care nu au fost abordate în etapa de colectare. Consultă [secțiunea despre vizualizări](../../3-Data-Visualization/README.md) pentru a afla mai multe despre câteva metode populare de explorare vizuală.

## Explorarea pentru identificarea inconsecvențelor

Toate subiectele din această lecție pot ajuta la identificarea valorilor lipsă sau inconsecvente, dar pandas oferă funcții pentru verificarea unora dintre acestea. [isna() sau isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) pot verifica dacă există valori lipsă. Un aspect important al explorării acestor valori din datele tale este să afli de ce au ajuns să fie astfel. Acest lucru te poate ajuta să decizi ce [măsuri să iei pentru a le remedia](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Temă

[Explorarea pentru găsirea răspunsurilor](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->