# Introducere în ciclul de viață al științei datelor

|![ Notiță vizuală de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introducere în ciclul de viață al științei datelor - _Notiță vizuală de [@nitya](https://twitter.com/nitya)_ |

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Obiective de învățare și cerințe preliminare

Bazându-vă pe lecțiile 1–8: distingeți deciziile privind colectarea, prelucrarea și întreținerea datelor;
formulați întrebări măsurabile pentru părțile interesate; și evaluați dacă un set de date le poate
susține. Tema folosește fișierul CSV cu date despre taxiuri inclus în pachet și noțiunile de bază despre pandas din lecția 7
(sau un vizualizator de foi de calcul). Nu aveți nevoie de un cont cloud.

Până acum, probabil v-ați dat seama că știința datelor este un proces. Acest proces poate fi împărțit în 5 etape:

- Colectare
- Prelucrare
- Analiză
- Comunicare
- Întreținere


Această lecție se concentrează pe 3 părți ale ciclului de viață: colectare, prelucrare și întreținere.

![Diagramă a ciclului de viață al științei datelor](../../../../translated_images/ro/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotografie de [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Colectare

Înainte de a începe tema, folosiți mediul Python al cursului și deschideți
`notebook.ipynb` cu acest director al lecției ca director de lucru. Nu este necesar un cont Azure
: exemplul cu date despre taxiuri este deja inclus în depozit.

Prima etapă a ciclului de viață este foarte importantă, deoarece etapele următoare depind de ea. Practic, combină două etape într-una singură: obținerea datelor și definirea scopului și a problemelor care trebuie abordate. 
Definirea obiectivelor proiectului necesită o înțelegere mai aprofundată a problemei sau a întrebării. Mai întâi, trebuie să identificăm și să implicăm persoanele ale căror probleme trebuie rezolvate. Acestea pot fi părți interesate dintr-o companie sau sponsorii proiectului, care pot ajuta la identificarea celor care vor beneficia de proiect, precum și a ceea ce au nevoie și de ce. Un obiectiv bine definit ar trebui să fie măsurabil și cuantificabil, astfel încât să se poată defini un rezultat acceptabil. 

Întrebări pe care le-ar putea pune un specialist în știința datelor:

-	A mai fost abordată această problemă? Ce s-a descoperit?
-	Sunt scopul și obiectivul înțelese de toți cei implicați?
-	Există ambiguități și cum pot fi reduse?
-	Care sunt constrângerile?
-	Cum ar putea arăta rezultatul final?
-	De câte resurse ((timp, oameni, resurse de calcul)) dispunem?

Urmează identificarea, colectarea și, în cele din urmă, explorarea datelor necesare pentru atingerea obiectivelor definite. În această etapă de achiziție, specialiștii în știința datelor trebuie să evalueze și cantitatea și calitatea datelor. Acest lucru presupune explorarea unor date pentru a confirma că cele colectate vor permite obținerea rezultatului dorit.  

Întrebări pe care un specialist în știința datelor le-ar putea pune despre date:

-	Ce date sunt deja disponibile?
-	Cine deține aceste date?
-	Ce probleme de confidențialitate există? 
-	Am suficiente date pentru a rezolva această problemă?
-	Sunt datele de o calitate acceptabilă pentru această problemă?
-	Dacă descopăr informații suplimentare în aceste date, ar trebui să luăm în considerare schimbarea sau redefinirea obiectivelor?

## Prelucrare

Etapa de prelucrare a ciclului de viață se concentrează pe descoperirea tiparelor din date și pe modelare. Unele tehnici utilizate în această etapă necesită metode statistice pentru a scoate la iveală tiparele. De obicei, aceasta ar fi o sarcină anevoioasă pentru o persoană atunci când setul de date este mare, așa că se apelează la calculatoare pentru a prelua cea mai mare parte a muncii și a accelera procesul. Tot în această etapă se intersectează știința datelor și învățarea automată. După cum ați învățat în prima lecție, învățarea automată este procesul de construire a modelelor pentru a înțelege datele. Modelele reprezintă relațiile dintre variabilele din date și ajută la prezicerea rezultatelor.

Tehnicile uzuale folosite în această etapă sunt prezentate în programa ML for Beginners. Urmați linkurile pentru a afla mai multe despre ele:

- [Clasificare](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): organizarea datelor în categorii pentru o utilizare mai eficientă.
- [Grupare](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): organizarea datelor în grupuri similare.
- [Regresie](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): determinarea relațiilor dintre variabile pentru a prezice sau estima valori.

## Întreținere

În diagrama ciclului de viață, poate ați observat că întreținerea este plasată între colectare și prelucrare. Întreținerea este un proces continuu de gestionare, stocare și securizare a datelor pe tot parcursul unui proiect și trebuie luată în considerare pe întreaga durată a acestuia. 

### Stocarea datelor

Deciziile privind modul și locul de stocare a datelor pot influența costul stocării, precum și viteza cu care pot fi accesate datele. Este puțin probabil ca un specialist în știința datelor să ia singur astfel de decizii, dar poate ajunge să aleagă cum să lucreze cu datele în funcție de modul în care sunt stocate.

Iată câteva aspecte ale sistemelor moderne de stocare a datelor care pot influența aceste alegeri: 

**La sediu vs. în afara sediului vs. cloud public sau privat**

**La sediu** înseamnă găzduirea și gestionarea datelor pe o infrastructură aflată la sediul organizației dumneavoastră; **în afara sediului** înseamnă găzduirea acestora în altă parte. Furnizorii de cloud public partajează infrastructura de bază între clienți, separându-le logic resursele. Trebuie în continuare să alegeți regiunile potrivite, controalele de acces, setările de păstrare și măsurile de protecție a datelor; utilizarea cloudului nu elimină aceste responsabilități. Un cloud privat este destinat unei singure organizații și poate fi găzduit la sediu sau în afara acestuia. Veți explora aceste opțiuni în [lecțiile despre cloud](../../5-Data-Science-In-Cloud/README.md).

**Date reci vs. date fierbinți**

Când vă antrenați modelele, este posibil să aveți nevoie de mai multe date de antrenament. Dacă sunteți mulțumiți de modelul dumneavoastră, vor continua să sosească date pe care modelul să le folosească pentru a-și îndeplini scopul. În orice caz, costul stocării și accesării datelor va crește pe măsură ce acumulați mai multe. Separarea datelor utilizate rar, cunoscute drept date reci, de datele accesate frecvent, cunoscute drept date fierbinți, poate reduce costurile de stocare prin servicii hardware sau software. Dacă trebuie accesate datele reci, recuperarea lor poate dura puțin mai mult decât în cazul datelor fierbinți.

### Gestionarea datelor

Pe măsură ce lucrați cu date, este posibil să descoperiți că unele dintre ele trebuie curățate folosind tehnici prezentate în lecția dedicată [pregătirii datelor](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) pentru a construi modele precise. Când sosesc date noi, vor fi necesare unele dintre aceleași operațiuni pentru a menține o calitate constantă. Unele proiecte presupun utilizarea unui instrument automatizat pentru curățare, agregare și comprimare înainte ca datele să fie mutate în locația finală. Azure Data Factory este un exemplu de astfel de instrument.

### Securizarea datelor

Unul dintre principalele obiective ale securizării datelor este să ne asigurăm că persoanele care lucrează cu ele au control asupra datelor colectate și asupra contextului în care sunt utilizate. Securizarea datelor presupune limitarea accesului doar la persoanele care au nevoie de acesta, respectarea legislației și reglementărilor locale, precum și menținerea unor standarde etice, așa cum se discută în [lecția despre etică](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Iată câteva măsuri pe care o echipă le poate lua pentru a proteja datele:

- Confirmați că toate datele sunt criptate
- Informați clienții despre modul în care sunt utilizate datele lor
- Revocați accesul la date al persoanelor care au părăsit proiectul 
- Permiteți doar anumitor membri ai proiectului să modifice datele


## 🚀 Provocare

Există multe versiuni ale ciclului de viață al științei datelor, în care fiecare etapă poate avea denumiri și număr de etape diferite, dar care includ aceleași procese menționate în această lecție.

Explorați [ciclul de viață Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) și [procesul standard interindustrial pentru extragerea datelor](https://www.datascience-pm.com/crisp-dm-2/). Numiți 3 asemănări și diferențe între cele două.

|Team Data Science Process (TDSP)|Procesul standard interindustrial pentru extragerea datelor (CRISP-DM)|
|--|--|
|![Ciclul de viață al științei datelor Team Data Science](../../../../translated_images/ro/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Imaginea Data Science Process Alliance](../../../../translated_images/ro/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Imagine de [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Imagine de [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Recapitulare și studiu individual

Aplicarea ciclului de viață al științei datelor implică mai multe roluri și sarcini, unele dintre acestea concentrându-se pe anumite părți ale fiecărei etape. Team Data Science Process oferă câteva resurse care explică tipurile de roluri și sarcini pe care le poate avea o persoană într-un proiect.

* [Roluri și sarcini în Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Executarea sarcinilor de știință a datelor: explorare, modelare și implementare](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Temă

[Evaluarea unui set de date](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->