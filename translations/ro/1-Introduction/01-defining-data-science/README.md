# Definirea științei datelor

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definirea științei datelor - _Notiță ilustrată de [@nitya](https://twitter.com/nitya)_               |

---

[![Video despre definirea științei datelor](../../../../translated_images/ro/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Test înainte de curs](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Ce sunt datele?
În viața de zi cu zi, suntem în permanență înconjurați de date. Textul pe care îl citești acum reprezintă date. Lista numerelor de telefon ale prietenilor tăi din smartphone reprezintă date, la fel ca ora afișată pe ceas. Ca oameni, lucrăm în mod natural cu date atunci când ne numărăm banii sau când le scriem prietenilor.

Totuși, datele au devenit mult mai importante odată cu apariția calculatoarelor. Rolul principal al calculatoarelor este să efectueze calcule, dar au nevoie de date asupra cărora să opereze. Prin urmare, trebuie să înțelegem cum stochează și prelucrează calculatoarele datele.

Odată cu apariția internetului, rolul calculatoarelor ca dispozitive de gestionare a datelor a crescut. Dacă te gândești bine, acum folosim calculatoarele tot mai mult pentru prelucrarea datelor și comunicare, mai degrabă decât pentru calcule propriu-zise. Când îi scriem unui prieten un e-mail sau căutăm informații pe internet, în esență creăm, stocăm, transmitem și manipulăm date.
> Îți amintești ultima dată când ai folosit calculatoarele pentru a calcula efectiv ceva? 

## Ce este știința datelor?

În [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **știința datelor** este definită ca *un domeniu științific care folosește metode științifice pentru a extrage cunoștințe și perspective din date structurate și nestructurate și pentru a aplica aceste cunoștințe și perspective utile într-o gamă largă de domenii de aplicare*. 

Această definiție evidențiază următoarele aspecte importante ale științei datelor:

* Scopul principal al științei datelor este să **extragă cunoștințe** din date, cu alte cuvinte să **înțeleagă** datele, să descopere relații ascunse și să construiască un **model**.
* Știința datelor folosește **metode științifice**, precum teoria probabilităților și statistica. De fapt, când termenul *știința datelor* a fost introdus pentru prima dată, unii au susținut că era doar o denumire nouă și sofisticată pentru statistică. În prezent, este evident că domeniul este mult mai vast.    
* Cunoștințele obținute trebuie aplicate pentru a produce **perspective utile**, adică perspective practice pe care le poți aplica în situații reale de afaceri.
* Trebuie să putem lucra atât cu date **structurate** cât și **nestructurate** . Vom reveni asupra diferitelor tipuri de date mai târziu în curs.
* **Domeniul de aplicare** este un concept important, iar specialiștii în știința datelor au adesea nevoie de cel puțin un anumit nivel de expertiză în domeniul problemei, de exemplu: finanțe, medicină, marketing etc.

> Un alt aspect important al științei datelor este că studiază cum pot fi colectate, stocate și prelucrate datele cu ajutorul calculatoarelor. În timp ce statistica ne oferă fundamentele matematice, știința datelor aplică concepte matematice pentru a extrage efectiv perspective din date.

Una dintre modalitățile (atribuită lui [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) de a privi știința datelor este de a o considera o paradigmă științifică distinctă:
* **Empirică**, în care ne bazăm în principal pe observații și pe rezultatele experimentelor
* **Teoretică**, în care apar concepte noi pornind de la cunoștințele științifice existente
* **Computațională**, în care descoperim principii noi pe baza unor experimente computaționale
* **Bazată pe date**, întemeiată pe descoperirea relațiilor și a tiparelor din date  

## Alte domenii conexe

Deoarece datele sunt omniprezente, și știința datelor este un domeniu vast, care are legătură cu multe alte discipline.

<dl>
<dt>Baze de date</dt>
<dd>
Un aspect esențial este <b>cum să stocăm</b> datele, adică cum să le structurăm astfel încât să poată fi prelucrate mai rapid. Există diferite tipuri de baze de date care stochează date structurate și nestructurate, pe care <a href="../../2-Working-With-Data/README.md">le vom analiza în cursul nostru</a>.
</dd>
<dt>Big Data</dt>
<dd>
Adesea trebuie să stocăm și să prelucrăm cantități foarte mari de date cu o structură relativ simplă. Există abordări și instrumente speciale pentru a stoca aceste date distribuit pe un cluster de calculatoare și pentru a le prelucra eficient.
</dd>
<dt>Învățare automată</dt>
<dd>
O modalitate de a înțelege datele este să <b>construim un model</b> capabil să prezică un rezultat dorit. Dezvoltarea modelelor pe baza datelor se numește <b>învățare automată</b>. Poți consulta curriculumul nostru <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> pentru a afla mai multe despre acest subiect.
</dd>
<dt>Inteligență artificială</dt>
<dd>
Inteligența artificială (AI) se bazează, de asemenea, pe date și presupune construirea unor modele de mare complexitate care imită procesele de gândire umane. Învățarea automată este o ramură a AI. Metodele AI ne permit adesea să transformăm date nestructurate (de exemplu, limbajul natural) în perspective structurate.
</dd>
<dt>Vizualizare</dt>
<dd>
Cantitățile uriașe de date sunt de neînțeles pentru un om, dar, odată ce creăm vizualizări utile pe baza lor, le putem înțelege mai bine și putem trage concluzii. Prin urmare, este important să cunoaștem multe moduri de a vizualiza informațiile, subiect pe care îl vom aborda în <a href="../../3-Data-Visualization/README.md">Secțiunea 3</a> a cursului nostru. Printre domeniile conexe se numără și <b>infograficele</b>, precum și <b>interacțiunea om-calculator</b> în general. 
</dd>
</dl>

## Tipuri de date

După cum am menționat deja, datele sunt peste tot. Trebuie doar să le captăm în mod corespunzător!  Este util să distingem între datele **structurate** și cele **nestructurate** . Primele sunt de obicei reprezentate într-o formă bine structurată, adesea ca un tabel sau mai multe tabele, în timp ce celelalte sunt doar o colecție de fișiere. Uneori putem vorbi și despre date **semistructurate** , care au o anumită structură ce poate varia foarte mult.

| Structurate                                                                   | Semistructurate                                                                                | Nestructurate                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista persoanelor cu numerele lor de telefon                                      | Pagini Wikipedia cu linkuri                                                                     | Textul Encyclopediei Britannica        |
| Temperatura din toate încăperile unei clădiri, înregistrată în fiecare minut în ultimii 20 de ani | Colecție de articole științifice în format JSON, cu autori, data publicării și rezumat | Spațiu de fișiere partajat cu documente ale companiei     |
| Date despre vârsta și genul tuturor persoanelor care intră în clădire                  | Pagini de internet                                                                                 | Flux video brut de la o cameră de supraveghere |

## De unde obținem date

Există multe surse posibile de date și ar fi imposibil să le enumerăm pe toate! Totuși, să menționăm câteva dintre sursele obișnuite de date:

* **Structurate**
  - **Internetul obiectelor** (IoT), inclusiv datele provenite de la diferiți senzori, precum cei de temperatură sau presiune, oferă multe date utile. De exemplu, dacă o clădire de birouri este echipată cu senzori IoT, putem controla automat încălzirea și iluminatul pentru a reduce costurile. 
  - **Sondaje** pe care le cerem utilizatorilor să le completeze după o achiziție sau după vizitarea unui site web.
  - **Analiza comportamentului** ne poate ajuta, de exemplu, să înțelegem cât de mult explorează un utilizator un site și care este motivul tipic pentru care îl părăsește.
* **Nestructurate**
  - **Textele** pot fi o sursă bogată de informații, precum un **scor general al sentimentului**, sau cuvinte-cheie și semnificații extrase.
  - **Imaginile** sau **materialele video**. O înregistrare de la o cameră de supraveghere poate fi folosită pentru a estima traficul rutier și a informa oamenii despre posibile ambuteiaje.
  - De pe serverul web, **jurnalele** pot fi folosite pentru a înțelege care pagini ale site-ului nostru sunt vizitate cel mai des și pentru cât timp.
* Semistructurate
  - **Rețele sociale** Grafurile acestora pot fi surse excelente de date despre personalitatea utilizatorilor și eficiența lor potențială în răspândirea informațiilor.
  - Când avem mai multe fotografii de la o petrecere, putem încerca să extragem date despre **dinamica grupului** construind un graf al persoanelor care se fotografiază împreună.

Cunoscând diferitele surse posibile de date, te poți gândi la diverse scenarii în care tehnicile de știință a datelor pot fi aplicate pentru a înțelege mai bine situația și a îmbunătăți procesele de afaceri. 

## Ce poți face cu datele

În știința datelor, ne concentrăm pe următoarele etape ale parcursului datelor:

<dl>
<dt>1) Colectarea datelor</dt>
<dd>
Primul pas este colectarea datelor. Deși în multe cazuri poate fi un proces simplu, precum trimiterea datelor dintr-o aplicație web către o bază de date, uneori trebuie să folosim tehnici speciale. De exemplu, volumul datelor de la senzorii IoT poate fi copleșitor și este recomandat să folosim puncte de colectare cu stocare temporară, precum IoT Hub, pentru a colecta toate datele înainte de prelucrarea ulterioară.
</dd>
<dt>2) Stocarea datelor</dt>
<dd>
Stocarea datelor poate fi dificilă, mai ales când vorbim despre Big Data. Atunci când decidem cum să stocăm datele, este util să anticipăm modul în care am dori să le interogăm în viitor. Există mai multe moduri de a stoca datele:
<ul>
<li>O bază de date relațională stochează o colecție de tabele și folosește un limbaj special numit SQL pentru a le interoga. De obicei, tabelele sunt organizate în grupuri numite scheme. În multe cazuri trebuie să convertim datele din forma originală pentru a se potrivi schemei.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">O bază de date NoSQL</a> precum <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, nu impune scheme datelor și permite stocarea unor date mai complexe, de exemplu documente JSON ierarhice sau grafuri. Totuși, bazele de date NoSQL nu dispun de capacitățile extinse de interogare ale SQL și nu pot impune integritatea referențială, adică regulile privind structurarea datelor în tabele și relațiile dintre tabele.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> este un tip de stocare folosit pentru colecții mari de date în formă brută, nestructurată. Data Lake este adesea folosit pentru Big Data, când toate datele nu încap pe un singur calculator și trebuie stocate și prelucrate de un cluster de servere. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> este formatul de date folosit adesea împreună cu Big Data.</li> 
</ul>
</dd>
<dt>3) Prelucrarea datelor</dt>
<dd>
Aceasta este cea mai interesantă parte a parcursului datelor și presupune convertirea lor din forma originală într-o formă care poate fi folosită pentru vizualizare/antrenarea modelelor. Când lucrăm cu date nestructurate, precum texte sau imagini, poate fi necesar să folosim tehnici AI pentru a extrage <b>caracteristici</b> din date, transformându-le astfel într-o formă structurată.
</dd>
<dt>4) Vizualizare / Interpretarea umană</dt>
<dd>
Adesea, pentru a înțelege datele, trebuie să le vizualizăm. Având la dispoziție numeroase tehnici de vizualizare, putem găsi reprezentarea potrivită pentru a obține o perspectivă utilă. Deseori, un specialist în știința datelor trebuie să se „joace cu datele”, vizualizându-le de mai multe ori și căutând relații. Putem folosi și tehnici statistice pentru a testa o ipoteză sau a demonstra o corelație între diferite date.   
</dd>
<dt>5) Antrenarea unui model predictiv</dt>
<dd>
Deoarece scopul final al științei datelor este să putem lua decizii pe baza datelor, putem folosi tehnici de <a href="http://github.com/microsoft/ml-for-beginners">învățare automată</a> pentru a construi un model predictiv. Îl putem folosi apoi pentru a face predicții pe baza unor seturi noi de date cu structuri similare.
</dd>
</dl>

Desigur, în funcție de datele concrete, unele etape pot lipsi (de exemplu, când avem deja datele în baza de date sau când nu trebuie să antrenăm un model), iar alte etape pot fi repetate de mai multe ori (precum prelucrarea datelor).

## Digitalizarea și transformarea digitală

În ultimul deceniu, multe companii au început să înțeleagă importanța datelor în luarea deciziilor de afaceri. Pentru a aplica principiile științei datelor în conducerea unei afaceri, trebuie mai întâi să colectăm date, adică să transpunem procesele de afaceri în formă digitală. Acest lucru este cunoscut drept **digitalizare**.  Aplicarea tehnicilor de știință a datelor asupra acestor date pentru a orienta deciziile poate duce la creșteri semnificative ale productivității (sau chiar la o schimbare a direcției afacerii), proces numit **transformare digitală**.

Să luăm un exemplu. Să presupunem că avem un curs de știința datelor (ca acesta) pe care îl oferim online cursanților și vrem să folosim știința datelor pentru a-l îmbunătăți. Cum putem face asta?

Putem începe prin a întreba „Ce poate fi digitalizat?”. Cea mai simplă modalitate ar fi să măsurăm timpul necesar fiecărui cursant pentru a parcurge fiecare modul și să evaluăm cunoștințele dobândite printr-un test cu variante multiple la sfârșitul fiecărui modul. Calculând timpul mediu de parcurgere pentru toți cursanții, putem afla care module le creează cele mai mari dificultăți și putem lucra la simplificarea lor.

> Ai putea susține că această abordare nu este ideală, deoarece modulele pot avea lungimi diferite. Probabil că ar fi mai corect să împărțim timpul la lungimea modulului (exprimată în număr de caractere)și să comparăm în schimb acele valori.

Când începem să analizăm rezultatele testelor cu variante multiple, putem încerca să determinăm ce concepte le este greu elevilor să înțeleagă și să folosim aceste informații pentru a îmbunătăți conținutul. Pentru a face acest lucru, trebuie să concepem testele astfel încât fiecare întrebare să corespundă unui anumit concept sau unei anumite unități de cunoștințe.

Dacă vrem să complicăm și mai mult lucrurile, putem reprezenta grafic timpul petrecut pentru fiecare modul în funcție de categoria de vârstă a elevilor. Am putea descoperi că, pentru anumite categorii de vârstă, este nevoie de un timp nejustificat de lung pentru a parcurge modulul sau că elevii abandonează înainte de a-l finaliza. Acest lucru ne poate ajuta să oferim recomandări de vârstă pentru modul și să reducem nemulțumirea oamenilor cauzată de așteptări greșite.

## 🚀 Provocare

În această provocare, vom încerca să găsim concepte relevante pentru domeniul Științei Datelor analizând texte. Vom descărca și prelucra textul unui articol Wikipedia despre Știința Datelor, apoi vom crea un nor de cuvinte precum acesta:

![Nor de cuvinte pentru Știința Datelor](../../../../translated_images/ro/ds_wordcloud.664a7c07dca57de0.webp)

Vizitați [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') pentru a parcurge codul. De asemenea, puteți rula codul și vedea cum efectuează toate transformările datelor în timp real. 

> Dacă nu știți cum să rulați codul într-un Jupyter Notebook, consultați [acest articol](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Test de după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Teme

* **Sarcina 1**: Modificați codul de mai sus pentru a afla concepte asociate domeniilor **Big Data** și **Machine Learning**
* **Sarcina 2**: [Gândiți-vă la scenarii de Știința Datelor](assignment.md)

## Mențiuni

Această lecție a fost redactată cu ♥️ de [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->