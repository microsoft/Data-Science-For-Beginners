# Introducere în știința datelor în cloud

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Știința datelor în cloud: introducere - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |


În această lecție, vei învăța principiile fundamentale ale cloudului, apoi vei vedea de ce ar putea fi util să folosești servicii cloud pentru a-ți rula proiectele de știința datelor și vom analiza câteva exemple de proiecte de știința datelor derulate în cloud. 


## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Ce este cloudul?

Cloudul, sau cloud computing, oferă prin internet o gamă largă de servicii de calcul, găzduite pe o infrastructură și plătite în funcție de utilizare. Printre acestea se numără soluții de stocare, baze de date, rețelistică, software, analiză și servicii inteligente. 

De obicei, distingem între cloudurile publice, private și hibride, după cum urmează: 

* Cloud public: un cloud public este deținut și operat de un furnizor terț de servicii cloud, care pune resursele sale de calcul la dispoziția publicului prin internet. 
* Cloud privat: se referă la resurse de cloud computing utilizate exclusiv de o singură companie sau organizație, cu servicii și infrastructură menținute într-o rețea privată. 
* Cloud hibrid: conectează infrastructura de cloud privat sau locală la serviciile de cloud public, permițând organizațiilor să aleagă unde să fie găzduite diferite sarcini de lucru și date.

Majoritatea serviciilor de cloud computing se încadrează în trei categorii: infrastructură ca serviciu (IaaS), platformă ca serviciu (PaaS) și software ca serviciu (SaaS).

* Infrastructură ca serviciu (IaaS): utilizatorii închiriază o infrastructură IT, cum ar fi servere și mașini virtuale (VM-uri), spațiu de stocare, rețele și sisteme de operare 
* Platformă ca serviciu (PaaS): utilizatorii închiriază un mediu pentru dezvoltarea, testarea, livrarea și gestionarea aplicațiilor software. Nu trebuie să își facă griji cu privire la configurarea sau gestionarea infrastructurii de bază — servere, stocare, rețea și baze de date — necesare pentru dezvoltare. 
* Software ca serviciu (SaaS): utilizatorii au acces la aplicații software prin internet, la cerere și, de regulă, pe bază de abonament. Nu trebuie să își facă griji cu privire la găzduirea și gestionarea aplicației software, a infrastructurii de bază sau a operațiunilor de întreținere, precum actualizările software și aplicarea patch-urilor de securitate. 

Printre cei mai mari furnizori de cloud se numără Amazon Web Services, Google Cloud Platform și Microsoft Azure.

Responsabilitatea este partajată: chiar și atunci când un furnizor gestionează serverele și actualizările software
, tot trebuie să configurezi permisiunile adecvate pentru date, controalele de acces,
configurarea și deciziile privind păstrarea datelor. Plata în funcție de utilizare nu limitează cheltuielile.
Stocarea și un punct final de inferență configurat pot continua să genereze costuri chiar și atunci când nu rulează nicio sarcină
de antrenare.

## De ce să alegi cloudul pentru știința datelor? 

Dezvoltatorii și profesioniștii IT aleg să lucreze cu cloudul din numeroase motive, printre care:

* Inovație: îți poți susține aplicațiile integrând direct în ele servicii inovatoare create de furnizorii de cloud.
* Flexibilitate: plătești doar pentru serviciile de care ai nevoie și poți alege dintr-o gamă largă de servicii. De obicei, plătești în funcție de utilizare și îți adaptezi serviciile pe măsură ce nevoile evoluează. 
* Buget: nu trebuie să faci investiții inițiale pentru a cumpăra hardware și software, a configura și a opera centre de date la sediu; poți plăti doar pentru ceea ce folosești. 
* Scalabilitate: resursele se pot scala în funcție de nevoile proiectului, ceea ce înseamnă că aplicațiile pot folosi mai multă sau mai puțină putere de calcul, capacitate de stocare și lățime de bandă, adaptându-se oricând la factorii externi. 
* Productivitate: te poți concentra asupra activității tale, în loc să petreci timp cu sarcini pe care le poate gestiona altcineva, cum ar fi administrarea centrelor de date. 
* Fiabilitate: cloud computing oferă mai multe modalități de a-ți face copii de rezervă ale datelor în mod continuu și poți configura planuri de recuperare în caz de dezastru pentru a-ți menține activitatea și serviciile funcționale chiar și în perioade de criză.
* Securitate: poți beneficia de politici, tehnologii și controale care consolidează securitatea proiectului tău. 

 Acestea sunt câteva dintre cele mai frecvente motive pentru care oamenii aleg serviciile cloud. Acum că înțelegem mai bine ce este cloudul și care sunt principalele sale beneficii, să analizăm mai îndeaproape activitatea cercetătorilor de date și a dezvoltatorilor care lucrează cu date, precum și modul în care cloudul îi poate ajuta să facă față unor provocări: 

* Stocarea unor cantități mari de date: în loc să cumperi, să gestionezi și să protejezi servere mari, îți poți stoca datele direct în cloud, cu soluții precum Azure Cosmos DB, Azure SQL Database și Azure Data Lake Storage.
* Integrarea datelor: integrarea datelor este o parte esențială a științei datelor, care permite trecerea de la colectarea datelor la luarea de măsuri. Cu serviciile de integrare a datelor oferite în cloud, poți colecta, transforma și integra date din diverse surse într-un singur depozit de date, folosind Data Factory. 
* Prelucrarea datelor: prelucrarea unor cantități mari de date necesită multă putere de calcul, iar nu toată lumea are acces la mașini suficient de puternice. De aceea, mulți aleg să folosească direct puterea mare de calcul a cloudului pentru a-și rula și implementa soluțiile. 
* Utilizarea serviciilor de analiză a datelor: serviciile cloud precum Azure Synapse Analytics, Azure Stream Analytics și Azure Databricks te ajută să transformi datele în informații utile pentru luarea deciziilor. 
* Utilizarea serviciilor de învățare automată și de inteligență a datelor: în loc să începi de la zero, poți folosi algoritmii de învățare automată oferiți de furnizorul de cloud, cu servicii precum AzureML. Poți folosi și servicii cognitive, precum conversia vorbirii în text, conversia textului în vorbire, viziunea computerizată și altele.

## Obiective de învățare și cerințe preliminare

Folosiți ciclul de viață al datelor pentru a explica când sunt utile resursele de calcul/și de stocare la distanță,
comparați responsabilitățile și costurile serviciilor cloud și identificați când este suficientă analiza
locală. Aceasta este o lecție de lectură și/cercetare: nu sunt necesare conturi, implementări
sau resurse plătite. Următoarele două lecții se concentrează pe Azure Machine
Learning și pe învățarea automată clasică cu date tabelare.

## Exemple de știință a datelor în cloud 

Să facem lucrurile mai concrete, analizând câteva scenarii. 
 
### Analiza sentimentelor din rețelele sociale în timp real

Aceasta este o ilustrație a unei arhitecturi istorice, nu un exercițiu care poate fi rulat. La data
revizuirii acestui curs (11 decembrie 2026), datele live de pe X/Twitter necesită acces API verificat separat,
precum și decizii privind termenii, confidențialitatea,/consimțământul și prețurile. Resursele de streaming Azure
pot genera, de asemenea, costuri. Nu le configura pentru tema de cercetare din această lecție;
folosește un eșantion static cu licența corespunzătoare pentru a discuta arhitectura.

Vom începe cu un scenariu studiat adesea de cei care încep să învețe despre învățarea automată: analiza sentimentelor de pe rețelele sociale în timp real. 

Să presupunem că administrezi un site de știri și vrei să folosești date live pentru a înțelege ce conținut i-ar putea interesa pe cititorii tăi. Pentru a afla acest lucru, poți crea un program care analizează în timp real sentimentele exprimate în postările de pe Twitter, pe subiecte relevante pentru cititorii tăi. 

Principalii indicatori pe care îi vei analiza sunt volumul de tweeturi despre anumite subiecte, (hashtaguri) și sentimentul, determinat cu ajutorul unor instrumente analitice care analizează sentimentul exprimat în legătură cu subiectele respective. 

Pașii necesari pentru a crea acest proiect sunt următorii: 

* Creează un hub de evenimente pentru datele de intrare transmise în flux, care va colecta date de pe Twitter 
* Configurează și pornește o aplicație client Twitter, care va apela API-urile Twitter Streaming 
* Creează o sarcină Stream Analytics 
* Specifică datele de intrare și interogarea sarcinii 
* Creează o destinație de ieșire și specifică datele de ieșire ale sarcinii 
* Pornește sarcina 

Pentru a vedea întregul proces, consultă [documentația](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analiza articolelor științifice

Să analizăm un alt exemplu de proiect creat de [Dmitry Soshnikov](http://soshnikov.com), unul dintre autorii acestui curriculum. 

Dmitry a creat un instrument care analizează articole despre COVID. Analizând acest proiect, vei vedea cum poți crea un instrument care extrage cunoștințe din articole științifice, obține informații utile și îi ajută pe cercetători să parcurgă eficient colecții mari de articole.

Să analizăm diferiții pași folosiți: 

* Extragerea și preprocesarea informațiilor cu [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Utilizarea [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) pentru a procesa datele în paralel
* Stocarea și interogarea informațiilor cu [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Creează un tablou de bord interactiv pentru explorarea și vizualizarea datelor folosind Power BI

Pentru a vedea întregul proces, accesează [blogul lui Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
După cum poți vedea, putem folosi serviciile cloud în multe feluri pentru a realiza activități de știința datelor. 

## Notă de subsol

Surse:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Test după lecție

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Temă

[Cercetare de piață](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->