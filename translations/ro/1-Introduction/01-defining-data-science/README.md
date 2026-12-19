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
Un aspect esențial de luat în considerare este <b>cum să stocăm</b> datele, adică modul în care le structurăm pentru a permite o procesare mai rapidă. Există diferite tipuri de baze de date care stochează date structurate și nestructurate, pe care <a href="../../2-Working-With-Data/README.md">le vom aborda în cadrul cursului nostru</a>.
</dd>
<dt>Big Data</dt>
<dd>
De multe ori trebuie să stocăm și să procesăm cantități foarte mari de date cu o structură relativ simplă. Există abordări și instrumente speciale pentru a stoca aceste date în mod distribuit într-un cluster de calculatoare și pentru a le procesa eficient.
</dd>
<dt>Învățare automată</dt>
<dd>
O modalitate de a înțelege datele este să <b>construim un model</b> care să poată prezice rezultatul dorit. Dezvoltarea modelelor pe baza datelor se numește <b>învățare automată</b>. Puteți consulta și <a href="https://aka.ms/ml-beginners">Învățare automată pentru începători</a> programa noastră pentru a afla mai multe despre acest subiect.
</dd>
<dt>Inteligență artificială</dt>
<dd>
Inteligența artificială (IA) dezvoltă sisteme care îndeplinesc sarcini precum raționamentul, percepția și procesarea limbajului. Unele abordări folosesc modele antrenate, iar altele reguli explicite. Învățarea automată este un domeniu al inteligenței artificiale. Aceste sisteme pot ajuta la extragerea de informații structurate din text sau imagini, însă predicțiile lor nu demonstrează o înțelegere asemănătoare celei umane.
</dd>
<dt>Vizualizare</dt>
<dd>
Cantitățile enorme de date sunt de neînțeles pentru oameni, dar, odată ce creăm vizualizări utile folosind aceste date, le putem înțelege mai bine și putem trage câteva concluzii. Prin urmare, este important să cunoaștem numeroase modalități de a vizualiza informațiile — un subiect pe care îl vom aborda în <a href="../../3-Data-Visualization/README.md">Secțiunea 3</a> a cursului nostru. Domeniile conexe includ și <b>infograficele</b>, precum și <b>interacțiunea om-calculator</b> în general. 
</dd>
</dl>

## Tipuri de date

După cum am menționat deja, datele sunt pretutindeni. Este util să facem distincția între **structurate** și **nestructurate** reprezentări. Datele structurate urmează o schemă definită, adesea sub forma unui tabel sau a unei colecții de tabele. Conținutul nestructurat, precum proza sau o imagine, nu urmează direct o schemă tabelară. **semi-structurate** datele folosesc caracteristici precum câmpuri cu nume sau etichete, fără să aibă neapărat același aspect tabelar fix. Un fișier poate conține oricare dintre aceste reprezentări.

| Structurate                                                                   | Semi-structurate                                                                                | Nestructurate                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Listă de persoane cu numerele lor de telefon                                      | Pagini Wikipedia cu linkuri                                                                     | Textul Enciclopediei Britannica        |
| Temperatura în toate încăperile unei clădiri, în fiecare minut, din ultimii 20 de ani | Colecție de lucrări științifice în format JSON, cu autori, data publicării și rezumat | Spațiu de stocare partajat cu documente corporative     |
| Numărul vizitatorilor care intră într-o clădire, pe oră                              | Pagini de internet                                                                                 | Imagini utilizate cu permisiune             |

## De unde obținem date

Există multe surse posibile de date și ar fi imposibil să le enumerăm pe toate! Totuși, să menționăm câteva dintre sursele obișnuite de date:

* **Structurate**
  - **Internetul obiectelor** (IoT), inclusiv datele provenite de la diferiți senzori, cum ar fi senzorii de temperatură sau de presiune, oferă o mulțime de date utile. De exemplu, dacă o clădire de birouri este echipată cu senzori IoT, putem controla automat încălzirea și iluminatul pentru a minimiza costurile. 
  - **Sondaje** pe care le rugăm pe utilizatori să le completeze după o achiziție sau după ce vizitează un site web.
  - **Analiza comportamentului** poate, de exemplu, să ne ajute să înțelegem cât de mult explorează un utilizator un site și care este motivul obișnuit pentru care părăsește site-ul.
* **Nestructurate**
  - **Textele** pot fi o sursă bogată de informații, cum ar fi un scor general al **sentimentului**, sau extragerea cuvintelor-cheie și a semnificației semantice.
  - **Imagini** sau **videoclipuri**. Un videoclip de la o cameră de supraveghere poate fi folosit pentru a estima traficul de pe șosea și pentru a informa oamenii despre posibilele ambuteiaje.
* **Semistructurate**
  - Server web **jurnale**, precum înregistrările JSON, pot ajuta la numărarea solicitărilor către diferite pagini. Numai marcajul temporal al unei solicitări nu ne spune cât timp a citit cineva o pagină.
  - **Înregistrările de pe rețelele sociale** pot descrie conexiuni și interacțiuni. Ele nu stabilesc personalitatea sau intențiile unei persoane. Colectați și analizați date personale numai în scopuri adecvate și cu permisiunea necesară.

Cunoscând diferitele surse posibile de date, te poți gândi la diverse scenarii în care tehnicile de știință a datelor pot fi aplicate pentru a înțelege mai bine situația și a îmbunătăți procesele de afaceri. 

## Ce poți face cu datele

În știința datelor, ne concentrăm pe următoarele etape ale parcursului datelor:

<dl>
<dt>1) Achiziția datelor</dt>
<dd>
Primul pas este colectarea datelor. În multe cazuri, procesul poate fi simplu, de exemplu atunci când datele ajung într-o bază de date dintr-o aplicație web, însă uneori trebuie să folosim tehnici speciale. De exemplu, datele provenite de la senzorii IoT pot fi copleșitoare, așa că este o practică bună să folosim puncte de recepție cu tamponare, precum IoT Hub, pentru a colecta toate datele înainte de procesarea ulterioară.
</dd>
<dt>2) Stocarea datelor</dt>
<dd>
Stocarea datelor poate fi o provocare, mai ales când vorbim despre volume mari de date. Atunci când decidem cum să stocăm datele, este util să anticipăm modul în care am dori să le interogăm în viitor. Există mai multe modalități de stocare a datelor:
<ul>
<li>O bază de date relațională stochează o colecție de tabele și folosește un limbaj special, numit SQL, pentru interogarea acestora. De obicei, tabelele sunt organizate în grupuri diferite, numite scheme. În multe cazuri, trebuie să convertim datele din forma lor inițială pentru a se potrivi schemei.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> sistemele pot stoca documente, perechi cheie-valoare, grafuri sau alte modele. De exemplu, Azure Cosmos DB for NoSQL stochează documente JSON și acceptă interogări asemănătoare celor SQL. Validarea schemei, îmbinările și constrângerile relaționale diferă de la un produs la altul; o schemă flexibilă nu elimină necesitatea validării datelor.</li>
<li>Un <a href="https://en.wikipedia.org/wiki/Data_lake">lac de date</a> poate găzdui date structurate, semistructurate și nestructurate, în forma lor inițială sau prelucrată. Colecțiile mari pot necesita procesare distribuită. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, de exemplu, este un format orientat pe coloane pentru date tabulare structurate, stocate adesea într-un lac de date.</li>
</ul>
</dd>
<dt>3) Procesarea datelor</dt>
<dd>
Aceasta este cea mai captivantă parte a parcursului datelor, care presupune transformarea datelor din forma lor inițială într-o formă care poate fi folosită pentru vizualizare/antrenarea modelului. Când lucrăm cu date nestructurate, precum textul sau imaginile, poate fi necesar să folosim tehnici de inteligență artificială pentru a extrage <b>caracteristici</b> din date, transformându-le astfel într-o formă structurată.
</dd>
<dt>4) Vizualizare / Perspective umane</dt>
<dd>
Adesea, pentru a înțelege datele, trebuie să le vizualizăm. Diferitele vizualizări pot scoate la iveală tipare, lacune sau valori surprinzătoare. Tehnicile statistice ajută la evaluarea ipotezelor și la cuantificarea asocierilor, însă o corelație observată nu demonstrează existența unei relații cauzale.
</dd>
<dt>5) Antrenarea unui model predictiv</dt>
<dd>
Deoarece scopul final al științei datelor este să putem lua decizii pe baza datelor, putem dori să folosim tehnicile de <a href="http://github.com/microsoft/ml-for-beginners">învățare automată</a> pentru a construi un model predictiv. Apoi îl putem folosi pentru a face predicții pe baza unor seturi noi de date cu structuri similare.
</dd>
</dl>

Desigur, în funcție de datele concrete, unele etape pot lipsi (de exemplu, când avem deja datele în baza de date sau când nu trebuie să antrenăm un model), iar alte etape pot fi repetate de mai multe ori (precum prelucrarea datelor).

## Digitalizarea și transformarea digitală

În ultimul deceniu, multe companii au început să înțeleagă importanța datelor în luarea deciziilor de afaceri. Pentru a aplica principiile științei datelor în conducerea unei afaceri, trebuie mai întâi să colectăm date, adică să transpunem procesele de afaceri în formă digitală. Acest lucru este cunoscut drept **digitalizare**.  Aplicarea tehnicilor de știință a datelor asupra acestor date pentru a orienta deciziile poate duce la creșteri semnificative ale productivității (sau chiar la o schimbare a direcției afacerii), proces numit **transformare digitală**.

Să luăm un exemplu. Să presupunem că avem un curs de știința datelor (ca acesta) pe care îl oferim online cursanților și vrem să folosim știința datelor pentru a-l îmbunătăți. Cum putem face asta?

Putem începe prin a întreba „Ce poate fi digitalizat?”. Cea mai simplă modalitate ar fi să măsurăm timpul necesar fiecărui cursant pentru a parcurge fiecare modul și să evaluăm cunoștințele dobândite printr-un test cu variante multiple la sfârșitul fiecărui modul. Calculând timpul mediu de parcurgere pentru toți cursanții, putem afla care module le creează cele mai mari dificultăți și putem lucra la simplificarea lor.

> Ai putea susține că această abordare nu este ideală, deoarece modulele pot avea lungimi diferite. Probabil că ar fi mai corect să împărțim timpul la lungimea modulului (exprimată în număr de caractere)și să comparăm în schimb acele valori.

Când începem să analizăm rezultatele testelor cu variante multiple, putem încerca să determinăm ce concepte le este greu elevilor să înțeleagă și să folosim aceste informații pentru a îmbunătăți conținutul. Pentru a face acest lucru, trebuie să concepem testele astfel încât fiecare întrebare să corespundă unui anumit concept sau unei anumite unități de cunoștințe.

Am putea compara și tiparele de finalizare în funcție de condițiile de învățare, cum ar fi tipul dispozitivului sau accesul la un spațiu liniștit pentru studiu, atunci când aceste informații pot fi colectate în mod corespunzător. Timpul necesar pentru finalizare nu măsoară capacitatea: experiența anterioară, accesibilitatea, întreruperile și conectivitatea pot influența toate acest rezultat. Combinați aceste măsurători cu feedbackul oferit voluntar de cursanți înainte de a modifica cursul, în loc să excludeți cursanții pe baza vârstei sau a unei alte categorii demografice.

## Obiective de învățare și condiții preliminare

Veți descrie procesul de știință a datelor, veți distinge o observație de o concluzie justificată și veți urmări un exemplu de text de la colectare la vizualizare. Nu sunt necesare cunoștințe anterioare de statistică; cunoștințele de bază de Python sunt utile pentru notebookul opțional. Folosiți principalul [ghid de instalare](../../INSTALLATION.md).

Înainte de a colecta date, identificați un scop, permisiunile și perioada de păstrare. O analiză utilă se poate încheia cu o vizualizare clară sau cu o decizie; antrenarea unui model predictiv nu este întotdeauna necesară.

## 🚀 Provocare

### Configurare și rezultat așteptat

Urmați ghidul de [instalare din rădăcină](../../INSTALLATION.md) și instalați dependențele acestuia înainte de a selecta nucleul notebookului. Rulați fiecare notebook din propriul director. Accesul live la Wikipedia este necesar în mod implicit; notebookul explică cum să furnizați un articol HTML salvat cu `WIKIPEDIA_HTML` când nu aveți conexiune la internet. Un articol indisponibil reprezintă un pas de achiziție blocat, nu o analiză reușită cu rezultate goale.

Notebookul produce text de articol nenul, scoruri ale cuvintelor-cheie, o diagramă cu bare și un nor de cuvinte în `outputs` (sau `COURSE_OUTPUT_DIR`). Nu suprascrie niciodată ilustrația urmărită. Notebookul de [referință](solution/notebook.ipynb) analizează învățarea automată; clasamentele depind de articolul preluat. Comparați cel puțin trei expresii și explicați de ce scorul unui cuvânt-cheie nu este o concluzie științifică.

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