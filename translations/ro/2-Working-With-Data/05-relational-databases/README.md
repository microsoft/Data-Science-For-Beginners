# Lucrul cu datele: baze de date relaționale

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Lucrul cu datele: baze de date relaționale - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |

Probabil ai folosit în trecut o foaie de calcul pentru a stoca informații. Aveai un set de rânduri și coloane, rândurile conținând informațiile (sau datele), iar coloanele descriind informațiile (uneori numite metadate). O bază de date relațională se bazează pe acest principiu fundamental al coloanelor și rândurilor organizate în tabele, permițându-ți să distribui informațiile în mai multe tabele. Astfel, poți lucra cu date mai complexe, poți evita duplicarea și ai flexibilitate în modul în care explorezi datele. Să explorăm conceptele unei baze de date relaționale.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Totul începe cu tabelele

În centrul unei baze de date relaționale se află tabelele. La fel ca în cazul unei foi de calcul, un tabel este o colecție de coloane și rânduri. Rândul conține datele sau informațiile cu care dorim să lucrăm, cum ar fi numele unui oraș sau cantitatea de precipitații. Coloanele descriu datele pe care le stochează.

Să începem explorarea creând un tabel pentru stocarea informațiilor despre orașe. Am putea începe cu numele și țara lor. Le-am putea stoca într-un tabel astfel:

| Oraș     | Țară       |
| -------- | ------------- |
| Tokyo    | Japonia         |
| Atlanta  | Statele Unite |
| Auckland | Noua Zeelandă   |

Observă că numele coloanelor **Oraș** și **Țară** descriu datele stocate, iar fiecare rând conține informații despre un singur oraș.

## Dezavantajele abordării cu un singur tabel

Probabil tabelul de mai sus ți se pare destul de familiar. Să adăugăm câteva date la baza noastră de date în formare: precipitațiile anuale (în milimetri). Ne vom concentra asupra anilor 2018, 2019 și 2020. Dacă le-am adăuga pentru Tokyo, tabelul ar putea arăta cam așa:

| Oraș  | Țară | An | Cantitate |
| ----- | ------- | ---- | ------ |
| Tokyo | Japonia   | 2020 | 1690   |
| Tokyo | Japonia   | 2019 | 1874   |
| Tokyo | Japonia   | 2018 | 1445   |

Ce observi la tabelul nostru? Poate ai observat că repetăm numele și țara orașului iar și iar. Asta ar putea ocupa destul de mult spațiu de stocare și, în mare parte, nu este necesar să păstrăm mai multe copii. La urma urmei, Tokyo are un singur nume care ne interesează.

Bine, să încercăm altceva. Să adăugăm coloane noi pentru fiecare an:

| Oraș     | Țară       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japonia         | 1445 | 1874 | 1690 |
| Atlanta  | Statele Unite | 1779 | 1111 | 1683 |
| Auckland | Noua Zeelandă   | 1386 | 942  | 1176 |

Deși astfel evităm duplicarea rândurilor, apar alte câteva probleme. Ar trebui să modificăm structura tabelului de fiecare dată când apare un an nou. În plus, pe măsură ce datele noastre se înmulțesc, faptul că anii sunt coloane va face mai dificilă extragerea și calcularea valorilor.

De aceea avem nevoie de mai multe tabele și de relații între ele. Împărțind datele, putem evita duplicarea și avem mai multă flexibilitate în modul în care lucrăm cu ele.

## Conceptele relațiilor

Să revenim la datele noastre și să stabilim cum vrem să le împărțim. Știm că vrem să stocăm numele și țara orașelor, așa că cel mai bine ar fi să le punem într-un singur tabel.

| Oraș     | Țară       |
| -------- | ------------- |
| Tokyo    | Japonia         |
| Atlanta  | Statele Unite |
| Auckland | Noua Zeelandă   |

Dar înainte să creăm următorul tabel, trebuie să aflăm cum să facem referire la fiecare oraș. Avem nevoie de un fel de identificator, ID sau (în terminologia tehnică a bazelor de date) o cheie primară. O cheie primară este o valoare folosită pentru a identifica un anumit rând dintr-un tabel. Deși aceasta ar putea fi bazată pe o valoare în sine (am putea folosi, de exemplu, numele orașului), aproape întotdeauna ar trebui să fie un număr sau un alt identificator. Nu vrem ca ID-ul să se schimbe vreodată, deoarece relația s-ar întrerupe. În majoritatea cazurilor, cheia primară sau ID-ul este un număr generat automat.

> ✅ Cheia primară este adesea abreviată PK

### orașe

| city_id | Oraș     | Țară       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japonia         |
| 2       | Atlanta  | Statele Unite |
| 3       | Auckland | Noua Zeelandă   |

> ✅ În aceste tabele, fiecare `city_id` este o cheie primară: trebuie să fie unică și să nu fie nulă. Un index al unui DataFrame pandas, prezentat mai târziu, nu este automat o cheie primară; pandas permite etichete de index duplicate dacă nu le verifici sau restricționezi.

După ce am creat tabelul orașelor, să stocăm precipitațiile. În loc să repetăm descrierea completă a fiecărui oraș, putem face referire la ID-ul său. Aici îi atribuim fiecărei înregistrări de precipitații o `rainfall_id` cheie primară. O cheie primară poate fi formată și din mai multe coloane: pentru o măsurătoare anuală per oraș, `(city_id, year)` ar putea fi o combinație unică.

### precipitații

| rainfall_id | city_id | An | Cantitate |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Observă **city_id** coloana din tabelul nou creat **precipitații** Acestă coloană conține valori care fac referire la ID-urile din tabelul **orașe** . În terminologia tehnică a bazelor de date relaționale, aceasta se numește **cheie externă**; este o cheie primară dintr-un alt tabel. O poți considera pur și simplu o referință sau un indicator. **city_id** 1 face referire la Tokyo.

> [!NOTE] 
> Cheia externă este adesea abreviată FK

## Extragerea datelor

După ce am separat datele în două tabele, poate te întrebi cum le extragem. Dacă folosim o bază de date relațională, precum MySQL, SQL Server sau Oracle, putem folosi un limbaj numit Structured Query Language sau SQL. SQL (pronunțat uneori „sequel”) este un limbaj standard folosit pentru a extrage și modifica datele dintr-o bază de date relațională.

Pentru a extrage date, folosești comanda `SELECT`. În esență, **select** coloanele pe care vrei să le vezi **from** tabelul în care se află. Dacă ai vrea să afișezi doar numele orașelor, ai putea folosi următoarea comandă:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` este locul în care enumeri coloanele, iar `FROM` este locul în care enumeri tabelele.

> [!NOTE] 
> Sintaxa SQL nu face distincție între majuscule și minuscule, ceea ce înseamnă că `select` și `SELECT` înseamnă același lucru. Totuși, în funcție de tipul bazei de date pe care o folosești, numele coloanelor și tabelelor pot face distincție între majuscule și minuscule. Prin urmare, este recomandat să tratezi întotdeauna totul în programare ca făcând distincție între majuscule și minuscule. Când scrii interogări SQL, convenția obișnuită este să scrii cuvintele-cheie numai cu majuscule.

Interogarea de mai sus va afișa toate orașele. Să presupunem că vrem să afișăm doar orașele din Noua Zeelandă. Avem nevoie de un fel de filtru. Cuvântul-cheie SQL pentru acesta este `WHERE`, adică „unde ceva este adevărat”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Obiective de învățare și cerințe preliminare

Folosind tabelele prezentate mai sus, vei selecta coloane, vei filtra rânduri și vei uni înregistrări pe baza cheilor. Pentru lectură nu ai nevoie de cont sau de un server de baze de date. Pentru temă, folosește fișierul SQLite inclus și un client SQLite local; interogările de referință explică numărul de rezultate așteptate și rândurile fără corespondent.

## Unirea datelor

Până acum am extras date dintr-un singur tabel. Acum vrem să aducem împreună datele din ambele tabele, **orașe** și **precipitații**. Acest lucru se realizează prin *unirea* lor. Practic, vei crea o îmbinare între cele două tabele și vei potrivi valorile din câte o coloană din fiecare tabel.

În exemplul nostru, vom potrivi coloana **city_id** din tabelul **precipitații** cu coloana **city_id** din tabelul **orașe**. Astfel, valoarea precipitațiilor va fi asociată cu orașul corespunzător. Tipul de unire pe care îl vom folosi se numește unire *internă* , ceea ce înseamnă că rândurile care nu se potrivesc cu niciun rând din celălalt tabel nu vor fi afișate. În cazul nostru, fiecare oraș are date despre precipitații, așa că vor fi afișate toate rândurile.

Să extragem precipitațiile din 2019 pentru toate orașele noastre.

Vom face acest lucru în etape. Primul pas este să unim datele indicând coloanele care formează legătura: **city_id** ca mai sus.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Am evidențiat cele două coloane dorite și faptul că vrem să unim tabelele pe baza coloanei **city_id**. Acum putem adăuga instrucțiunea `WHERE` pentru a filtra și păstra doar anul 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Rezumat

Bazele de date relaționale se bazează pe împărțirea informațiilor în mai multe tabele, care sunt apoi reunite pentru afișare și analiză. Astfel, există o mare flexibilitate pentru efectuarea calculelor și manipularea datelor în alte moduri. Ai văzut conceptele fundamentale ale unei baze de date relaționale și cum se unesc două tabele.

## 🚀 Provocare

Există numeroase baze de date relaționale disponibile pe internet. Poți explora datele folosind competențele pe care le-ai dobândit mai sus.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Recapitulare și studiu individual

Sunt disponibile mai multe resurse pe [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) pentru a-ți continua explorarea conceptelor SQL și ale bazelor de date relaționale

- [Descrierea conceptelor datelor relaționale](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Începe să scrii interogări cu Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL este o versiune de SQL)
- [Conținut SQL pe Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Temă

[Afișarea datelor despre aeroporturi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->