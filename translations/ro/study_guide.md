# Ghid de studiu: dobândiți încredere lucrând cu date

Bun venit! Nu este nevoie să înțelegeți întregul domeniu al științei datelor înainte să
începeți. Porniți de la o întrebare care vă interesează, parcurgeți un exemplu simplu
și folosiți ce învățați pentru a formula o întrebare mai bună.

Acest ghid vă ajută să parcurgeți [programul de studiu cu 20 de lecții](README.md#lessons).
Este un material complementar lecțiilor, nu un înlocuitor pentru explicațiile, seturile
de date, chestionarele sau temele acestora. Notați-vă propriile idei pe parcurs.

## Introducere

Știința datelor folosește observații pentru a investiga întrebări. De exemplu, o listă
cu temperaturile zilnice vă poate ajuta să descrieți o săptămână, dar nu poate explica toate
motivele pentru care s-a schimbat vremea. Este la fel de important să învățați să deosebiți ce arată datele de ceea ce
nu pot demonstra, precum să învățați să scrieți cod.

Veți trece de la întrebări și utilizarea responsabilă a datelor la pregătirea, diagramele
și comunicarea rezultatelor. Lecțiile următoare prezintă serviciile cloud și învățarea automată,
în care un program învață tipare din exemple. Începeți cu activitățile locale;
nu aveți nevoie de un cont Azure pentru a începe.

## Obiective de învățare

Scopul este să vă explicați alegerile, nu doar să reproduceți un rezultat. Un rezultat util
include întrebarea, datele folosite, pașii urmați și limitele
concluziei.

Folosiți obiectivele de mai jos pentru a vă verifica progresul. Dacă unul vi se pare încă neclar,
reveniți la lecția aferentă și încercați un exemplu mai simplu înainte de a continua.

- **Formulați o întrebare utilă**: Stabiliți ce doriți să aflați și dacă observațiile
  disponibile vă pot ajuta să găsiți răspunsul.
- **Lucrați responsabil cu datele**: Verificați permisiunile, confidențialitatea și posibilele prejudecăți,
  adică o distorsionare sistematică a datelor sau a modului în care le interpretați.
- **Pregătiți și explorați observațiile**: Identificați valorile lipsă, comparați grupuri și
  alegeți calcule potrivite întrebării.
- **Explicați clar un rezultat**: Alegeți o diagramă adecvată, descrieți unitățile
  și evitați să afirmați că o relație dovedește o cauză și un efect.
- **Faceți-vă munca reproductibilă**: Notați suficiente informații pentru ca o altă persoană
  să vă poată repeta pașii folosind aceleași date și același software.

## Noțiuni de bază esențiale

Începeți cu [ghidul de instalare](INSTALLATION.md), apoi rulați unul dintre
[exemplele introductive](examples/README.md). Aceste programe simple vă oferă
ocazia să vă verificați configurarea înainte de a deschide un notebook mai amplu.

Un notebook combină explicații cu celule de cod executabile. Nucleul său *kernel* este
procesul care rulează codul și păstrează valorile între celule. Repornirea
nucleului și rularea celulelor în ordine ajută la identificarea pașilor care depind din greșeală
de un experiment anterior.

- **Noțiuni de bază despre Python**: Exersați stocarea valorilor, folosirea unei liste de elemente și apelarea unei
  funcții, adică o operație denumită care poate primi intrări și returna un
  rezultat. Lecția 07 se bazează pe aceste idei, nu predă toate noțiunile despre Python.
- **Un mediu separat**: Folosiți mediul Python documentat pentru curs,
  o colecție de pachete păstrată separat de celelalte proiecte. Urmați versiunile
  acceptate și nota de securitate din ghidul de instalare, în loc să
  instalați orice versiuni se întâmplă să fie disponibile.
- **Un loc pentru munca dumneavoastră**: Păstrați notițele și copiile exercițiilor separat de
  soluțiile de referință. Nu includeți acreditări, înregistrări private sau rezultate generate
  atunci când distribuiți o bifurcație a proiectului.

## Planificați-vă parcursul

Cursul recomandă zece săptămâni, cu două lecții pe săptămână. Considerați acest lucru un
ajutor pentru planificare, nu un termen-limită: statistica sau un instrument nou de programare poate
necesita o sesiune de studiu suplimentară.

Tabelul vă oferă un mic rezultat de urmărit în fiecare etapă. Parcurgeți și
activitățile proprii lecției; aceste scurte puncte de verificare nu înlocuiesc
tema sau îndrumările de evaluare ale acesteia.

| Săptămâna | Lecții | Un punct util de verificare |
| --- | --- | --- |
| 1 | [01: Definirea științei datelor](1-Introduction/01-defining-data-science/README.md) și [02: Etică](1-Introduction/02-ethics/README.md) | Formulați o întrebare și identificați cine ar putea fi afectat de utilizarea datelor. |
| 2 | [03: Definirea datelor](1-Introduction/03-defining-data/README.md) și [04: Statistică și probabilitate](1-Introduction/04-stats-and-probability/README.md) | Descrieți tipurile de valori dintr-un set de date și explicați un rezumat fără a formula o afirmație cauzală. |
| 3 | [05: Date relaționale](2-Working-With-Data/05-relational-databases/README.md) și [06: Date non-relaționale](2-Working-With-Data/06-non-relational/README.md) | Explicați când tabelele relaționate sau înregistrările de tip document sunt potrivite pentru o întrebare. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) și [08: Pregătire](2-Working-With-Data/08-data-preparation/README.md) | Încărcați un tabel, inspectați valorile lipsă și explicați o decizie de curățare. |
| 5 | [09: Cantități](3-Data-Visualization/09-visualization-quantities/README.md) și [10: Distribuții](3-Data-Visualization/10-visualization-distributions/README.md) | Comparați grupuri și arătați cum sunt răspândite măsurătorile. |
| 6 | [11: Proporții](3-Data-Visualization/11-visualization-proportions/README.md) și [12: Relații](3-Data-Visualization/12-visualization-relationships/README.md) | Etichetați o comparație între parte și întreg și explicați de ce corelația nu dovedește cauzalitatea. |
| 7 | [13: Vizualizări semnificative](3-Data-Visualization/13-meaningful-visualizations/README.md) și [14: Ciclul de viață al științei datelor](4-Data-Science-Lifecycle/14-Introduction/README.md) | Alegeți o diagramă pentru un anumit public și notați de unde provin datele. |
| 8 | [15: Analiză](4-Data-Science-Lifecycle/15-analyzing/README.md) și [16: Comunicare](4-Data-Science-Lifecycle/16-communication/README.md) | Prezentați o constatare împreună cu dovezile care o susțin și limitele acesteia. |
| 9 | [17: Concepte cloud](5-Data-Science-In-Cloud/17-Introduction/README.md) și [18: Învățare automată cu puțin cod](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Explicați când ajută resursele cloud și identificați permisiunile, costurile și necesitățile de curățare aferente. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) și [20: Exemple din lumea reală](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Deosebiți antrenarea (pentru învățarea tiparelor) de inferență, (adică folosirea unui model antrenat pentru a face predicții), și evaluați o afirmație despre lumea reală. |

Pentru un limbaj alternativ de reprezentare grafică,
[traseul de vizualizare în R](3-Data-Visualization/R/README.md) acoperă lecțiile 09-12.
Urmați propriile instrucțiuni de configurare; un mediu Python funcțional nu instalează R.

## Construiți-vă o rutină de studiu

Acum aveți un parcurs prin curs. O rutină repetabilă vă ajută să vă dați seama mai ușor
dacă o dificultate ține de o idee nouă, de date sau de configurarea mediului.

Încercați aceeași succesiune pentru fiecare lecție. Chestionarele vă oferă ocazia să observați
ce mai trebuie revizuit, nu sunt un motiv să vă grăbiți sau să vă comparați ritmul cu
al altcuiva.

1. **Încercați chestionarul de dinaintea lecției** și notați termenii necunoscuți.
2. **Citiți lecția în secțiuni mici,**, explicând fiecare idee nouă în propriile
   cuvinte înainte de a copia codul.
3. **Rulați exemplul în mediul și directorul de lucru documentate.**.
   Directorul de lucru este dosarul folosit pentru rezolvarea căilor relative ale fișierelor.
4. **Schimbați o intrare și anticipați rezultatul.**. Comparați-vă predicția cu
   ce se întâmplă de fapt, apoi încercați tema înainte de a deschide soluția acesteia.
5. **Completați chestionarul de după lecție și notați o scurtă reflecție despre**: ce a funcționat,
   ce v-a surprins și ce doriți să revedeți.

Uneori, o celulă de exercițiu neterminată este intenționată. Folosiți
instrucțiunile lecției și [ghidul de validare](VALIDATION.md) pentru a deosebi un element TODO destinat cursantului
de un exemplu de referință care ar trebui să ruleze fără modificări.

## Exersați un calcul simplu

Înainte de a lucra cu un set de date mai mare, încercați un calcul pe care îl puteți verifica manual.
Cele trei mase de păsări de mai jos sunt **valori fictive de exercițiu, exprimate în grame,**, nu
observații din setul de date despre păsări al cursului și nici un eșantion dintr-o populație reală.

Rulați fiecare exemplu într-o celulă Python separată. Fiecare bloc include intrările de care
are nevoie, astfel încât îl puteți rula și independent. Mai întâi vom număra observațiile,
apoi le vom calcula media și, în cele din urmă, vom face calculul reutilizabil.

### Pasul 1: numărarea observațiilor

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Parantezele drepte creează o *listă,*, o colecție ordonată de valori.
`len` numără elementele acesteia, iar `print` afișează rezultatul: `3`. Gândiți-vă la acest lucru ca la
verificarea numărului de măsurători de pe o fișă de înregistrare înainte de a le rezuma.

### Pasul 2: calcularea mediei

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Media *aritmetică* este suma măsurătorilor împărțită la numărul lor.
Aici, `20 + 35 + 45` este `100`, iar `100 / 3` este aproximativ `33.3` de grame.
Vă puteți imagina și că masa totală este împărțită în mod egal între cele trei observații.

Programul afișează `Mean mass: 33.3 g`. `f` dinaintea ghilimelelor
permite afișarea în text a unei valori dintre acolade; `:.1f` afișează o zecimală.
Rotunjirea la afișare nu modifică valoarea calculată stocată.

### Pasul 3: reutilizarea calculului

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definește o funcție, iar `masses` denumește lista furnizată atunci când aceasta este
apelată. `return` returnează media calculată apelantului. Rezultatul este
tot `Mean mass: 33.3 g`, dar acum puteți reutiliza aceeași operație cu o altă
listă de măsurători numerice exprimate în grame.

`if not masses` verifică dacă lista este goală. În acest caz,
`raise ValueError(...)` oprește execuția cu un mesaj clar, în loc să împartă la zero.
O listă goală nu înseamnă că media este zero; înseamnă că nu se poate calcula nicio medie
din observațiile furnizate.

## Punând toate lucrurile cap la cap

Exemplul simplu urmează același tipar ca o analiză mai amplă: formulați o
întrebare, examinați observațiile, efectuați un calcul potrivit și explicați
ce înseamnă rezultatul. O diagramă sau un model antrenat adaugă instrumente la acest proces;
nu elimină necesitatea de a judeca situația.

Folosiți acest ciclu pentru a lega secțiunile cursului. Permisiunile, confidențialitatea și posibilele
prejudecăți contează pe tot parcursul lui, iar un rezultat neașteptat vă poate trimite înapoi la
întrebarea inițială.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagrama folosește Mermaid, un format de diagramă bazat pe text, acceptat de GitHub.
Dacă aplicația în care o vizualizați afișează sursa în locul diagramei, parcurgeți pașii astfel:
întrebare, date, pregătire, analiză, comunicare, apoi o altă întrebare.

## Exerciții practice îndrumate

Ați numărat observațiile și ați calculat o medie. Acum modificați intrările
pentru a vedea care părți ale rezultatului depind de date și care depind de ordinea acestora.
în care sunt prezentate.

Anticipați rezultatul înainte de fiecare modificare, apoi rulați din nou al treilea exemplu.
Păstrați valorile inițiale în notițe, ca să puteți compara rezultatele în loc
să încercați să vi le amintiți.

1. Adăugați `100` la lista de exercițiu. Anticipați dacă media va crește sau va scădea.
2. Restabiliți valorile inițiale și rearanjați-le astfel: `[45, 20, 35]`. Anticipați
   dacă reordonarea modifică media.
3. Încercați `mean_mass([])` după definirea funcției. Citiți mesajul de eroare
   și explicați de ce returnarea valorii zero ar induce în eroare.
4. Scrieți două propoziții: una care descrie media calculată și alta
   care explică de ce aceste observații fictive nu pot descrie toate păsările.

Pentru a continua cu date reale din curs, încercați
[exemplele de încărcare și analiză a datelor](examples/README.md). Verificați sursa datelor,
descrierile coloanelor și unitățile înainte de a interpreta o valoare.

## Parcurgerea soluției

După ce ați încercat exercițiul, comparați-vă raționamentul cu aceste explicații.
Un rezultat neașteptat este o dovadă utilă: verificați valorile de intrare și
operația înainte de a presupune că aveți nevoie de o metodă mai complicată.

Aceeași funcție gestionează primele două modificări, deoarece primește o listă ca
intrare. A treia modificare testează în mod intenționat verificarea intrării goale;
eroarea este așteptată și nu înseamnă că instalarea este defectă.

- **Adăugarea unei observații mai mari**: Suma devine `200` iar numărul
  devine `4`, deci media este `50.0 g`. O valoare mai mare poate deplasa semnificativ media,
  motiv pentru care este util să inspectați și distribuția.
- **Schimbarea ordinii**: Suma și numărul rămân `100` și `3`, așadar media afișată
  rămâne `33.3 g`.
- **Eliminarea tuturor observațiilor**: Funcția generează o eroare de tip `ValueError` cu mesajul
  `Provide at least one mass in grams.` Colectați sau furnizați observații valide
  înainte de a calcula o medie.
- **Explicarea limitei**: Ați putea scrie: „Media acestor trei
  valori de exercițiu este de aproximativ 33,3 g. Au fost inventate pentru acest exercițiu, deci nu
  stabilesc masa medie a vreunei populații de păsări.”

## Verificarea cunoștințelor

Opriți-vă și explicați aceste idei fără să vă uitați la cod. Capacitatea de a oferi
o explicație în limbaj simplu este o modalitate utilă de a verifica dacă acest calcul are
sens pentru dumneavoastră.

Dacă un răspuns nu este clar, reveniți la exemplul simplu în loc să adăugați mai multe
instrumente. Vă puteți compara raționamentul cu răspunsurile sugerate de mai jos.

1. De ce nu ar trebui ca o listă goală să producă o medie egală cu zero?
2. Dacă două măsurători tind să crească împreună, dovedește asta că una o determină pe
   cealaltă să se modifice?

<details>
<summary>Comparați-vă raționamentul</summary>

O listă goală nu conține observații. Zero este o valoare măsurată posibilă,
nu înlocuiește dovezile lipsă.

Nu. O relație poate reflecta alte influențe, modul în care au fost
selectate observațiile sau întâmplarea. Pentru a stabili cauzalitatea sunt necesare dovezi suplimentare și
un design de studiu adecvat.

</details>

## Sărbătorește-ți progresul și alege următorul pas

Ai un traseu de studiu, o rutină de lecții repetabilă și un mic calcul
pe care îl poți explica și adapta. Păstrează aceste obiceiuri când seturile de date devin mai mari:
inspectează datele de intrare, verifică operația și precizează limitele rezultatului.

Continuă cu următoarea lecție din programă înainte de a adăuga o altă platformă.
Activitățile în cloud necesită propriile permisiuni și operațiuni de curățare, iar o verificare
locală sau automatizată reușită nu demonstrează că fiecare serviciu găzduit este
disponibil pentru contul tău.

- **Aprofundează învățarea automată clasică**: Continuă cu
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  când vrei să exersezi mai mult alegerea și evaluarea modelelor.
- **Explorează concepte mai ample de IA**: Folosește
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) pentru a studia
  abordări dincolo de acest curs de știința datelor.
- **Explorează separat IA generativă**: Folosește
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  pentru sisteme care generează conținut. Această extensie opțională nu înlocuiește
  traseul cursului despre Azure Machine Learning clasic.

Dacă un pas nu funcționează, consultă [depanarea](TROUBLESHOOTING.md) și
[asistența](SUPPORT.md), sau întreabă pe
[canalul dedicat de Discord](https://aka.ms/foundry/discord).
Când ceri ajutor, include lecția, comanda,
versiunile software-ului și mesajul de eroare, dar elimină acreditările și datele personale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->