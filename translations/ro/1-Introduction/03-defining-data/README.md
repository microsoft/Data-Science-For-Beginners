# Definirea Datelor

|![ Sketchnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definirea Datelor - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

Datele constau în fapte, observații și măsurători utilizate pentru a explora întrebări și a sprijini luarea unor decizii informate. Un **punct de date** este o singură observație sau valoare dintr-un **set de date**, o colecție de date conexe. Seturile de date au formate și structuri diferite în funcție de sursa și scopul lor. De exemplu, veniturile lunare ar putea fi într-o foaie de calcul, în timp ce un ceas inteligent ar putea înregistra măsurători ale ritmului cardiac în JavaScript Object Notation (**JSON**), un format text pentru valori denumite și obiecte imbricate. Un set de date poate conține mai multe tipuri de date.

Această lecție se concentrează pe identificarea și clasificarea datelor după caracteristicile și sursele lor.

## Obiective de învățare și condiții preliminare

După lecțiile introductive, vei clasifica reprezentările, vei face distincția între cantități și coduri de categorie și vei explica diferența dintre datele primare și cele secundare din perspectiva unui investigator. Nu este necesară programarea. Exersează să justifici o clasificare, în loc să memorezi extensii.

## [Chestionar Pre-Lecție](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Cum Sunt Descrise Datele

### Date brute

Datele brute sunt date păstrate în forma în care au fost colectate, înainte de transformările folosite pentru o analiză. Ele pot avea deja o structură: exportul CSV original al unui senzor este tot o formă de date brute. Verificați formatul sursei, unitățile și valorile lipsă înainte de a le modifica și păstrați o copie originală. Termenii structurat, semistructurat și nestructurat descriu organizarea datelor, nu dacă acestea au fost analizate.

### Date cantitative

Datele cantitative sunt observații numerice într-un set de date și pot fi de obicei analizate, măsurate și folosite matematic. Câteva exemple de date cantitative sunt: populația unei țări, înălțimea unei persoane sau veniturile unei companii pe trimestru. Cu o analiză suplimentară, datele cantitative ar putea fi folosite pentru a descoperi tendințele sezoniere ale Indicele de Calitate a Aerului (AQI) sau pentru a estima probabilitatea traficului în orele de vârf într-o zi obișnuită de lucru.

### Date calitative

Datele calitative descriu categorii sau caracteristici, nu cantități. Categoriile pot fi înregistrate obiectiv (modelul unei mașini) sau subiective (opinia unei persoane). Un număr de telefon este un identificator, nu o cantitate: calcularea mediei numerelor de telefon nu are nicio semnificație utilă. Stocați identificatorii ca șiruri de caractere pentru a păstra zerourile inițiale și prefixele internaționale. Marcajele temporale sunt date temporale: diferențele dintre marcajele temporale pot măsura durate. Comentariile în text liber sunt conținut calitativ, dar nu neapărat un set fix de categorii.

### Date structurate

Datele structurate respectă o schemă definită, de obicei cu rânduri și coloane. Fiecare coloană are o semnificație denumită și un tip așteptat. Regulile de validare ajută la asigurarea unor valori utile: un câmp pentru numărul de telefon ar putea impune un prefix internațional și un număr corespunzător de cifre, iar valoarea ar putea fi stocată ca text pentru a păstra `+` și zerourile de la început. O regulă ar trebui să se potrivească scopului și persoanelor reprezentate, în loc să presupună că formatul este același în toate țările.

Un beneficiu al datelor structurate este că pot fi organizate astfel încât să poată fi relaționate cu alte date structurate. Totuși, deoarece datele sunt concepute să fie organizate într-un mod specific, efectuarea de modificări asupra structurii sale generale poate necesita mult efort. De exemplu, adăugarea unei coloane cu email-urile clienților în tabelul de clienți, care să nu poată fi goală, înseamnă că va trebui să găsiți cum să adăugați aceste valori pentru rândurile existente din setul de date.

Exemple de date structurate: o foaie de calcul organizată consecvent în format tabelar, un tabel relațional sau tranzacții bancare exportate cu o schemă fixă. Un număr de telefon este o valoare a unui câmp, nu structura unui set de date; un extras bancar scanat este o imagine, nu un tabel, până când conținutul său este extras.

### Date nestrucrate

Conținutul nestructurat nu se încadrează direct într-un tabel fix de câmpuri. Exemple sunt textul dintr-un comentariu al clientului, o înregistrare audio sau o fotografie. Aceste fișiere au totuși formate tehnice și reguli de codificare; „nestructurat” nu înseamnă „fără nicio structură.”

Pentru a analiza acest conținut ca pe un tabel, puteți extrage mai întâi caracteristici precum numărul de cuvinte sau dimensiunile imaginilor. Păstrați conținutul original și documentați modul în care au fost obținute aceste caracteristici. O înregistrare de la un senzor cu câmpuri denumite pentru temperatură și presiune este, de obicei, structurată sau semi-structurată, chiar dacă unele valori lipsesc sau sunt nevalide.

Exemple de date nestrucrate: fișiere text, mesaje text, fișiere video

### Semi-structurate

Datele semi-structurate au caracteristici care le fac o combinație între date structurate și nestrucrate. De obicei, nu respectă formatul de rânduri și coloane, dar sunt organizate într-un mod considerat structurat și pot urma un format fix sau un set de reguli. Structura variază între surse, de la o ierarhie bine definită până la ceva mai flexibil care permite integrarea ușoară a unor informații noi. Metadatele sunt indicatori care ajută la decizia modului în care datele sunt organizate și stocate și au diverse denumiri, în funcție de tipul de date. Câteva denumiri comune pentru metadate sunt etichete, elemente, entități și atribute. De exemplu, un mesaj tipic de email va avea un subiect, corp și un set de destinatari și poate fi organizat după cine l-a trimis sau când a fost trimis.

Exemple de date semistructurate: HTML și JavaScript Object Notation imbricat (JSON). Un fișier CSV cu coloane consecvente conține, de regulă, date tabulare structurate; un document JSON poate respecta, de asemenea, o schemă strictă. Clasificați reprezentarea și câmpurile efective, nu doar extensia numelui de fișier. Un set de date poate conține împreună valori cantitative, identificatori categoriali și comentarii nestructurate.

## Surse de date

O sursă de date este locul în care datele au fost generate sau obținute. **Date primare** sunt colectate direct pentru studiul curent al cercetătorului; **date secundare** au fost colectate anterior sau de altcineva și sunt reutilizate. Distincția depinde de cine pune întrebarea și de motivul pentru care au fost colectate datele, nu de faptul că au fost primite printr-un API sau printr-un fișier. Observațiile din pădurea tropicală pot fi date primare pentru echipa de cercetare de teren și date secundare pentru o altă echipă care le reutilizează.

Bazele de date sunt o sursă comună și se bazează pe un sistem de administrare a bazelor de date pentru a găzdui și menține datele, unde utilizatorii folosesc comenzi numite interogări pentru a explora datele. Fișierele ca surse de date pot fi fișiere audio, imagine și video, precum și tabele de calcul precum Excel. Sursele de internet sunt o locație comună pentru găzduirea datelor, unde pot fi găsite atât baze de date, cât și fișiere. Interfețele de programare a aplicațiilor, cunoscute și ca API-uri, permit programatorilor să creeze modalități de a partaja date cu utilizatori externi prin internet, în timp ce procesul de web scraping extrage date de pe o pagină web. [Lecțiile din Lucrul cu datele](../../../../../../../../../2-Working-With-Data) se concentrează pe cum să se utilizeze diverse surse de date.

## Concluzie

În această lecție am învățat:

- Ce sunt datele
- Cum sunt descrise datele
- Cum sunt clasificate și categorisite datele
- Unde pot fi găsite datele

## 🚀 Provocare

Folosește instrumentul de [căutare a seturilor de date Kaggle](https://www.kaggle.com/datasets) pentru a găsi 3–5 seturi de date. Verifică licența și cerințele de acces pentru fiecare set de date, apoi clasifică conținutul efectiv al acestora:

- Care câmpuri sunt cantitative, calitative sau temporale? Un set de date le poate include pe toate trei.
- Datele sunt structurate, nestructurate sau semi-structurate?

## [Chestionar Post-lecție](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Recapitulare și Studiu individual

- Această unitate Microsoft Learn, intitulată [Identificarea formatelor de date](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) are o descriere detaliată a datelor structurate, semi-structurate și nestrucrate.

## Temă

[Clasificarea seturilor de date](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->