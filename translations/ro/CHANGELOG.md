# Jurnalul modificărilor

Acest jurnal consemnează modificările destinate cursanților aduse programei de limba engleză și
verificărilor folosite pentru întreținerea acesteia. Dacă reveniți la curs, începeți cu cea mai recentă
intrare.

Pentru un traseu prin lecții, consultați [ghidul de studiu](study_guide.md).
Pentru comenzi reproductibile și limitele fiecărei verificări, consultați
[VALIDATION.md](VALIDATION.md). O intrare care nu a fost încă publicată nu înseamnă că
modificările au fost deja integrate sau implementate.

## Nepublicat

Întrebările despre curs și configurare sunt acum adresate pe
[canalul Discord dedicat](https://aka.ms/foundry/discord).
Raportările de erori reproductibile și solicitările de funcționalități rămân în GitHub Issues, iar raportările de securitate
rămân private, conform descrierii din `SECURITY.md`.

Aceste corecții ulterioare pentru Studio și notele de validare nu au fost incluse în
actualizarea integrată de mai jos.

### Corecții ulterioare pentru Studio

- **Aspectul PDF-ului**: S-au adăugat margini laterale și s-au păstrat titlurile împreună cu
  conținutul care urmează, pentru a îmbunătăți lizibilitatea cursului exportat.
- **Instrucțiuni de conectare la Studio**: S-au adăugat instrucțiuni pentru conectarea într-un browser cu fereastra maximizată și verificări pentru a confirma
  că Studio folosește contul aprobat, fără a presupune că acesta are aceeași identitate ca
  în CLI.
- **Dovezi de validare a serviciului**: O verificare ulterioară corectată în mediul activ a confirmat cereri valide
  și malformate atât prin SDK, cât și prin HTTPS autentificat, cu
  verificarea curățării limitate la domeniul vizat. Dovezile din interfața Studio rămân separate de aceste
  verificări ale serviciului activ și de testele de regresie pentru gestionarea erorilor offline.
- **Încărcarea datelor în Studio**: S-au corectat instrucțiunile doar pentru CSV, pentru versiunea curentă a
  Tabelului ((mltable)) expertului. Încărcați numai dosarul de antrenare pregătit, care conține
  fișierul CSV și instrucțiunile sale de `MLTable` citire; păstrați datele de testare local.
- **Schema țintei de clasificare**: Acum, funcția de pregătire
  convertește `DEATH_EVENT` într-un număr întreg în instrucțiunile MLTable. Studio
  a respins etichetele zecimale deduse, deși valorile lor erau 0 și 1.
  Corecția păstrează neschimbați octeții CSV și setul de date rezervat pentru testare; activele existente
  necesită o versiune nouă, nu suprascrierea fișierelor asociate. Studio a confirmat
  ținta Integer corectată. Ghidul selectează din nou și activele actualizate
  și reverifică foldurile de validare după modificarea selecției datelor.
- **Limitele joburilor Studio**: S-au documentat durata minimă de expirare de 15 minute a versiunii de încercare din interfață
  și controlul separat pentru stacking. Versiunile de încercare de cinci minute din SDK și
  dezactivarea explicită a ambelor metode de ansamblu reprezintă un profil diferit;
  nici expirările căutării, nici un cluster cu minimul zero nu garantează o limită de cheltuieli.
- **Inspectarea rezultatelor în Studio**: Dovezile bazate doar pe navigare au fost înlocuite cu un
  experiment finalizat și trimis din browser, interpretarea matricei de confuzie,
  inspectarea execuției MLflow și înregistrarea modelului. Instrucțiunile avansate de implementare
  diferențiază acum suportul Entra pentru evaluarea personalizată de disponibilitatea/unei versiuni exacte din mediul selecționat; dacă versiunea nu este listată, este necesară
  alternativa explicită prin SDK, nu un mediu de execuție mai nou care nu a fost revizuit.
  un mediu de execuție mai nou care nu a fost revizuit.
- **Dovezi privind servirea în Studio**: Modelul antrenat în Studio a fost verificat prin SDK
  și HTTPS autentificat, cu cereri valide și malformate. În schimb, panoul
  Test din browser a afișat o eroare de rețea; ghidul consemnează acest
  flux nerezolvat din interfață, fără a pretinde că verificările serviciului demonstrează
  inferarea în browser sau a sugera o autentificare mai slabă.

## 2026-12-11

Actualizarea versiunii în limba engleză a fost integrată în
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Păstrează structura existentă de 20 de lecții și traseul clasic Azure Machine Learning,
actualizând în același timp exemplele, explicațiile și validarea.

Traducerile și secțiunile de traduceri generate nu fac parte din această actualizare.
Exercițiile existente pentru cursanți rămân exerciții: elementele TODO intenționate nu sunt completate
doar pentru a face să treacă verificările automate.

### Adăugat

- **Un ghid de studiu pentru începători**: Un traseu de zece săptămâni, puncte de verificare pentru lecții, exemple Python
  progresive, explicații pentru exerciții și cursuri opționale Microsoft
  suplimentare pentru începători.
- **Acoperire explicită a validării**: Inventarele disting referințele care pot fi rulate,
  configurările exercițiilor, punctele de pornire goale și traseele separate pentru R/în cloud.
  Execuția notebookurilor folosește nuclee noi și scrie rezultatele în afara
  copiei de lucru.
- **Verificări de regresie**: Testele acoperă scripturi introductive, seturi de date SQL locale,
  statistici, pregătirea datelor cu pandas, calcule în R, grafice, chestionare, trasee în browser,
  comportamentul grafurilor, generarea PDF-urilor și contractele offline ale SDK-ului Azure.
- **Porți de verificare a calității pentru Markdown și fluxurile de lucru**: Verificările doar pentru limba engleză acoperă structura documentelor
  și referințele locale. Verificările PR confirmă, de asemenea, contractele fluxurilor de lucru,
  sintaxa acestora și curățarea browserului în caz de eșec.
- **Verificări cu un motor real de calcul pentru foi de calcul**: Copiile temporare ale registrelor de lucru sunt
  recalculate, iar graficele lor sunt randate într-un profil CI Linux; cazurile cu intrări modificate
  detectează rezultatele învechite ale formulelor și seriile de date ale graficelor.
- **Validare NoSQL cu activare opțională**: Un profil separat pentru Cosmos SDK și un runner verifică
  importurile, interogările și cazurile de respingere din lecție. PR-urile rulează doar verificările de izolare
  pentru setul de date de testare/offline; testarea în mediul activ necesită o
  țintă dedicată autorizată și responsabilitate explicită pentru curățare.
- **Profiluri reproductibile**: Verificările Linux și Windows acoperă Python 3.12, 3.13
  și versiunea exactă 3.13.5 folosită în curs, cu o verificare separată de
  compatibilitate cu pandas 3. Versiunea exactă mai veche nu este o recomandare de
  a evita actualizările curente de securitate.

### Modificat

- **Lecțiile clasice Azure ML**: Fluxul de lucru învechit din SDK v1 a fost înlocuit cu
  clienți SDK v2, intrări de date cu versiuni, joburi AutoML cu limite și contracte pentru endpointuri autentificate.
  Permisiunile cloud, cotele, limitele mediului de execuție și
  curățarea au rămas explicite.
- **Îndrumări pentru învățare**: S-au actualizat instrucțiunile de configurare, depanare și pentru profesori,
  inclusiv informațiile despre absența unui Dev Container inclus în depozit,
  comportamentul actual de dezvoltare a chestionarelor și necesarul de rețea al Docsify.
- **Contextul instrumentelor și serviciilor**: Resursele istorice și serviciile
  retrase au fost diferențiate de traseele de învățare acceptate. Materialele conexe despre IA generativă
  sunt o continuare opțională, nu un înlocuitor pentru învățarea automată clasică.
- **Îndrumări pentru responsabilii de întreținere**: Actualizate `AGENTS.md` pentru a descrie mediile reale, limitele privind limba engleză,
  inventarele sursă și responsabilitățile de validare.
  responsabilitățile de validare.

### Corectat

- **Analiză și pregătire**: S-au corectat explicațiile statistice, exemplele SQL,
  agregarea cu pandas, comportamentul imputării/și gestionarea calendarului, precum și traseele care depindeau de directorul de pornire al terminalului.
  Imputarea cu media explică acum corect mediile calculate separat pentru fiecare coloană și coloanele complet goale.
  Imputarea cu media explică acum corect mediile calculate separat pentru fiecare coloană și coloanele complet goale.
- **Interpretarea datelor**: S-au diferențiat numărul de exemplare ale speciilor de densitatea
  populației, categoria Aproape amenințat de categoriile amenințate, asocierea de
  cauzalitate și sentimentul exprimat în text de dovezile despre starea mintală a unei persoane.
- **Vizualizări și chestionare**: S-au corectat conexiunile de referință ale grafului,
  interpretarea graficelor și cheile de răspuns în limba engleză ambigue sau incorecte,
  păstrând identificatorii chestionarelor și starea inițială intenționată.
- **Livrare**: Configurația de rutare depreciată pentru Static Web Apps a fost înlocuită,
  rezultatul chestionarului urmărit în depozit a fost reconstruit, iar verificările linkurilor din PDF/au fost consolidate.
- **Inventarul surselor**: Directoarele generate au fost excluse `artifacts` astfel încât rezultatul validării locale
  să nu fie confundat cu sursa programei.
- **Contracte pentru servire**: S-a adăugat un adaptor de evaluare care ține cont de semnătura modelului,
  răspunsuri structurate pentru cereri nevalide, metadate verificate ale artefactelor modelului
  și limite de așteptare pentru operațiunile Azure. Dovezile din mediul activ rămân separate de
  testele de regresie pentru gestionarea erorilor offline.

### Linia de bază de securitate și consolidare

- **Condiție prealabilă de securitate**: Această lucrare include actualizarea de securitate anterioară
  din [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  inclusiv suprascrierea `css-what` respectivă. Acea actualizare este o condiție prealabilă, nu o nouă
  remediere de securitate introdusă de acest jurnal de modificări.
- **Siguranța dependențelor Markdown**: Dependența de matematică a validatorului a fost limitată la
  KaTeX 0.18.2 cu patch-uri și s-au adăugat verificări de regresie pentru setările de încredere moștenite,
  fără a modifica profilul de compatibilitate existent al interfeței front-end.
- **O singură PR de actualizare**: Au fost selectate îmbunătățiri complementare din
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  și integrate în #877. Duplicatul a fost închis, păstrându-i ramura și
  istoricul.
- **Corecțiile contribuitorilor păstrate**: Ideea utilă din
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  a lui @kmsudhir și
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  a lui @aman7052 este inclusă în actualizarea consolidată, inclusiv explicația despre media calculată pe coloane. Aceste PR-uri au fost închise ca fiind înlocuite după
  revizuire și confirmare, cu ramurile păstrate.
  cu ramurile păstrate.

### Limitele validării

- **Verificările locale și serviciile active sunt lucruri diferite**: O compilare reușită sau un test
  offline al SDK-ului nu confirmă existența permisiunilor Azure, înregistrarea modelului,
  inferarea în mediul implementat sau interfața actuală din Studio.
- **Comportamentul foilor de calcul și al browserului necesită execuție**: Structura unui registru de lucru
  nu dovedește recalcularea, iar o pagină goală afișată cu succes în browser nu
  dovedește că traseele și interacțiunile cursului funcționează.
- **Dovezile corespund unei anumite revizii**: Înregistrați comenzile exacte, versiunile
  software-ului, rezultatele și verificările nerezolvate pentru commitul testat. Folosiți dovezile actuale ale
  PR-ului, fără a considera o execuție anterioară reușită drept dovadă
  pentru modificări ulterioare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->