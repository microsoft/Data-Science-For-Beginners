# Introducere în etica datelor

|![ Sketchnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etica științei datelor - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

---

Suntem cu toții cetățeni ai datelor, trăind într-o lume bazată pe date.

Piețele de date permit organizațiilor să facă schimb de seturi de date. În calitate de **Dezvoltatori de aplicații**, putem integra informații bazate pe date și automatizări bazate pe algoritmi în experiențele utilizatorilor, însă disponibilitatea nu implică permisiunea, calitatea sau adecvarea. Trebuie să luăm în considerare și daunele potențiale atunci când algoritmii sunt utilizați la scară largă.

Pentru **Oamenii de știință ai datelor**, colecțiile mari de date personale și comportamentale fac posibilă crearea unor profiluri detaliate. Aceste profiluri pot influența deciziile fără ca oamenii să înțeleagă cum. Acest lucru ridică întrebări despre confidențialitate, autonomie, consimțământ informat și dacă este cu adevărat necesară colectarea datelor. Principiile de aici nu depind de o anumită prognoză privind volumul global de date.

Etica datelor reprezintă _măsuri de protecție necesare_ pentru știința și ingineria datelor, ajutându-ne să reducem la minimum daunele potențiale și consecințele neintenționate. Ilustrația Gartner din 2020 de mai jos este un exemplu istoric al interesului industriei pentru aceste aspecte, nu o prognoză actuală.

![Ciclul Gartner al hype-ului pentru AI - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

În această lecție, vom explora fascinantul domeniu al eticii datelor — de la concepte fundamentale și provocări, până la studii de caz și concepte aplicate de AI, precum guvernanța — care contribuie la instaurarea unei culturi a eticii în echipele și organizațiile care lucrează cu date și AI.




## Obiective de învățare și cerințe preliminare

Pornind de la procesul științei datelor din lecția 01, identificați persoanele afectate, distingeți preocupările etice de concluziile juridice și propuneți măsuri de protecție practice. Nu sunt necesare programarea sau un cont. Exemplele istorice ilustrează principii; ele nu reprezintă consultanță juridică actuală.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definiții de bază

Să începem prin a înțelege terminologia de bază.

Cuvântul „etică” provine din [cuvântul grecesc „ethikos”](https://en.wikipedia.org/wiki/Ethics) (și rădăcina sa „ethos”) cu sensul de _caracter sau natură morală_. 

**Etica** se referă la valorile comune și principiile morale care ne guvernează comportamentul în societate. Etica nu se bazează pe legi, ci pe
norme larg acceptate despre ceea ce este „corect versus greșit”. Totuși, considerațiile etice pot influența inițiativele de guvernanță corporativă și reglementările guvernamentale care creează stimulente mai puternice pentru conformitate.

**Etica datelor** este o [ramură nouă a eticii](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) care „studiază și evaluează problemele morale legate de _date, algoritmi și practicile aferente_". Aici, **"datele"** vizează acțiunile legate de generare, înregistrare, curatoriere, procesare, diseminare, partajare și utilizare, **"algoritmii"** vizează AI, agenții, învățarea automată și roboții, iar **"practicile"** vizează subiecte precum inovarea responsabilă, programarea, hackingul și codurile de etică.

**Etica aplicată** este [aplicarea practică a considerațiilor morale](https://en.wikipedia.org/wiki/Applied_ethics). Este procesul de investigare a problemelor etice din _acțiuni, produse și procese din lumea reală_, și apoi de luare a măsurilor corective pentru a le menține în acord cu valorile noastre etice.

**Cultura eticii** se referă la [_operaționalizarea_ eticii aplicate](https://hbr.org/2019/05/how-to-design-an-ethical-organization) pentru a ne asigura că principiile și practicile noastre etice sunt adoptate în mod consecvent și la scară largă în întreaga organizație. Culturile etice de succes definesc principii etice valabile la nivelul întregii organizații, oferă stimulente semnificative pentru conformitate și consolidează normele etice încurajând și promovând comportamentele dorite la toate nivelurile organizației.


## Concepte de etică

În această secțiune, vom discuta concepte precum **valorile comune** (principii) și **provocări etice** (probleme) în etica datelor și vom explora **studii de caz** care vă ajută să înțelegeți aceste concepte în contexte din lumea reală.

### 1. Principii etice

Orice strategie de etică a datelor începe prin definirea unor _principii etice_ — „valorile comune” care descriu comportamentele acceptabile și ghidează acțiunile conforme în proiectele noastre de date și AI. Acestea pot fi definite la nivel individual sau de echipă. Totuși, majoritatea organizațiilor mari le formulează într-o _declarație de misiune privind AI etică_ sau într-un cadru definit la nivel corporativ și aplicat consecvent în toate echipele.

**Exemplu:** Declarația de misiune a Microsoft privind [AI responsabilă](https://www.microsoft.com/en-us/ai/responsible-ai) spune: _"Ne angajăm să promovăm AI bazată pe principii etice care pun oamenii pe primul loc"_ — identificând 6 principii etice în cadrul de mai jos:

![AI responsabilă la Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Să explorăm pe scurt aceste principii. _Transparența_ și _responsabilitatea_ sunt valori fundamentale pe care se bazează celelalte principii — așadar, să începem cu ele:

* [**Responsabilitatea**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) îi face pe practicieni _răspunzători_ pentru operațiunile lor legate de date și AI și pentru respectarea acestor principii etice.
* [**Transparența**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) asigură că acțiunile legate de date și AI sunt _ușor de înțeles_ (interpretabile) pentru utilizatori, explicând ce se află în spatele deciziilor și de ce sunt luate.
* [**Echitatea**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) — urmărește să se asigure că AI tratează _toți oamenii_ în mod echitabil, abordând prejudecățile sociotehnice sistemice sau implicite din date și sisteme.
* [**Fiabilitatea și siguranța**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — asigură că AI se comportă _în mod consecvent_ în acord cu valorile definite, reducând la minimum daunele potențiale sau consecințele neintenționate.
* [**Confidențialitatea și securitatea**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — se referă la înțelegerea provenienței datelor și la oferirea către utilizatori a _protecției datelor cu caracter personal și a măsurilor aferente_ .
* [**Incluziunea**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — se referă la proiectarea intenționată a soluțiilor AI și la adaptarea lor pentru a răspunde unei _game largi de nevoi și capacități umane_ .

> 🚨 Gândiți-vă cum ar putea arăta declarația voastră de misiune privind etica datelor. Explorați cadrele de AI etică ale altor organizații — iată câteva exemple de la [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), și [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Ce valori comune au? Cum se raportează aceste principii la produsul AI sau la industria în care activează?

### 2. Provocări etice

După ce definim principiile etice, următorul pas este să evaluăm acțiunile noastre legate de date și AI pentru a vedea dacă sunt în acord cu valorile comune. Gândiți-vă la acțiunile voastre în două categorii: _colectarea datelor_ și _proiectarea algoritmilor_. 

În cazul colectării datelor, acțiunile vor implica probabil **date cu caracter personal** sau informații de identificare personală (PII) despre persoane identificabile în viață. Acestea includ [diverse elemente de date fără caracter personal](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) care _împreună_ identifică o persoană. Provocările etice pot ține de _confidențialitatea datelor_, _proprietatea asupra datelor_, și subiecte conexe, precum _consimțământul informat_ și _drepturile de proprietate intelectuală_ ale utilizatorilor.

În cazul proiectării algoritmilor, acțiunile vor implica colectarea și curatorierea unor **seturi de date**, și apoi utilizarea lor pentru a antrena și implementa **modele de date** care prezic rezultate sau automatizează decizii în contexte din lumea reală. Provocările etice pot apărea din cauza _prejudecăților din seturile de date_, _problemelor legate de calitatea datelor_ , _inechității_ și _reprezentării eronate_ în algoritmi — inclusiv unele probleme de natură sistemică.

În ambele cazuri, provocările etice evidențiază domeniile în care acțiunile noastre pot intra în conflict cu valorile comune. Pentru a detecta, atenua, reduce la minimum sau elimina aceste preocupări, trebuie să ne punem întrebări morale cu răspuns „da/sau nu” despre acțiunile noastre și apoi să luăm măsuri corective după cum este necesar. Să analizăm câteva provocări etice și întrebările morale pe care le ridică:


#### 2.1 Proprietatea asupra datelor

Colectarea datelor implică adesea date cu caracter personal care pot identifica persoanele vizate. [Proprietatea asupra datelor](https://permission.io/blog/data-ownership) se referă la _controlul_ și [_drepturile utilizatorilor_](https://permission.io/blog/data-ownership) legate de crearea, prelucrarea și diseminarea datelor. 

Întrebările morale pe care trebuie să ni le punem sunt: 

 * Cine deține datele? (utilizatorul sau organizația)
 * Ce drepturi au persoanele vizate? (de ex.: acces, ștergere, portabilitate)
 * Ce drepturi au organizațiile? (de ex.: rectificarea recenziilor rău intenționate ale utilizatorilor)

#### 2.2 Consimțământ informat

[Consimțământul informat](https://legaldictionary.net/informed-consent/) definește actul prin care utilizatorii acceptă o acțiune (cum ar fi colectarea datelor) în deplină _cunoștință de cauză_ cu privire la faptele relevante, inclusiv scopul, riscurile potențiale și alternativele. 

Întrebările de explorat aici sunt:

 * A dat utilizatorul (persoana vizată) permisiunea pentru colectarea și utilizarea datelor?
 * A înțeles utilizatorul scopul pentru care au fost colectate datele?
 * A înțeles utilizatorul riscurile potențiale ale participării sale?

#### 2.3 Proprietate intelectuală

[Proprietatea intelectuală](https://en.wikipedia.org/wiki/Intellectual_property) se referă la creații intangibile rezultate din inițiativa umană, care pot _avea valoare economică_ pentru persoane fizice sau companii. 

Întrebările de explorat aici sunt:

 * Datele colectate aveau valoare economică pentru un utilizator sau o companie?
 * Are **utilizatorul** drepturi de proprietate intelectuală asupra acestor date?
 * Are **organizația** drepturi de proprietate intelectuală asupra acestor date?
 * Dacă aceste drepturi există, cum le protejăm?

#### 2.4 Confidențialitatea datelor

[Confidențialitatea datelor](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) sau confidențialitatea informațiilor se referă la păstrarea vieții private a utilizatorilor și la protejarea identității acestora în ceea ce privește informațiile de identificare personală. 

Întrebările de explorat aici sunt:

 * Sunt datele (cu caracter personal) ale utilizatorilor protejate împotriva atacurilor informatice și a scurgerilor?
 * Sunt datele utilizatorilor accesibile doar utilizatorilor și în contexte autorizate?
 * Este păstrat anonimatul utilizatorilor atunci când datele sunt partajate sau diseminate?
 * Ar putea cineva să fie reidentificat prin corelarea acestui set de date cu alte informații?


#### 2.5 Dreptul de a fi uitat

Dreptul de a fi uitat [Dreptul de a fi uitat](https://en.wikipedia.org/wiki/Right_to_be_forgotten) sau [dreptul la ștergere](https://www.gdpreu.org/right-to-be-forgotten/) oferă utilizatorilor protecție suplimentară a datelor cu caracter personal. Mai exact, le oferă dreptul de a solicita ștergerea sau eliminarea datelor personale din căutările pe internet și din alte locuri, _în anumite circumstanțe_ — oferindu-le posibilitatea unui nou început online, fără ca acțiunile din trecut să le fie reproșate.

Întrebările de explorat aici sunt:

 * Permite sistemul persoanelor vizate să solicite ștergerea datelor?
 * Ar trebui ca retragerea consimțământului utilizatorului să declanșeze ștergerea automată a datelor?
 * Au fost colectate date fără consimțământ sau prin mijloace ilegale?
 * Respectăm reglementările guvernamentale privind confidențialitatea datelor?


#### 2.6 Prejudecăți în seturile de date

Prejudecățile din seturile de date sau [prejudecățile de colectare](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) se referă la selectarea unui _subeșantion nereprezentativ_ de date pentru dezvoltarea algoritmilor, ceea ce poate crea rezultate inechitabile pentru diverse grupuri. Tipurile de prejudecăți includ prejudecățile de selecție sau eșantionare, prejudecățile voluntarilor și prejudecățile instrumentelor. 

Întrebările de explorat aici sunt:

 * Am recrutat un grup reprezentativ de persoane vizate?
 * Am testat setul de date colectat sau curatoriat pentru a detecta diverse prejudecăți?
 * Putem atenua sau elimina prejudecățile identificate?

#### 2.7 Calitatea datelor

[Calitatea datelor](https://lakefs.io/data-quality-testing/) analizează validitatea setului de date curatoriat utilizat la dezvoltarea algoritmilor noștri, verificând dacă caracteristicile și înregistrările îndeplinesc cerințele privind nivelul de precizie și consecvență necesar scopului nostru de AI.

Întrebările de explorat aici sunt:

 * Am capturat _caracteristici_ valide pentru cazul nostru de utilizare?
 * Au fost capturate datele _în mod consecvent_ din surse de date diverse?
 * Este setul de date _complet_ pentru condiții sau scenarii diverse?
 * Sunt informațiile capturate _cu acuratețe_ pentru a reflecta realitatea?

#### 2.8 Echitatea algoritmilor

[Echitatea algoritmilor](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) verifică dacă proiectarea algoritmului discriminează sistematic anumite subgrupuri de persoane vizate, ducând la [daune potențiale](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) în ceea ce privește _alocarea_ (atunci când resursele sunt refuzate sau retrase de la acel grup) și _calitatea serviciilor_ (atunci când AI este mai puțin precisă pentru unele subgrupuri decât pentru altele). 

Întrebările de explorat aici sunt:

 * Am evaluat acuratețea modelului pentru diverse subgrupuri și condiții?
 * Am analizat sistemul pentru a identifica daune potențiale (de ex., stereotipizarea)?
 * Putem revizui datele sau reantrena modelele pentru a atenua daunele identificate?

Explorați resurse precum [listele de verificare pentru echitatea AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) pentru a afla mai multe.

#### 2.9 Reprezentare eronată

[Reprezentarea eronată a datelor](https://www.sciencedirect.com/topics/computer-science/misrepresentation) înseamnă să ne întrebăm dacă transmitem în mod înșelător informații obținute din date raportate cu onestitate, pentru a susține o anumită narațiune. 

Întrebările de explorat aici sunt:

 * Raportăm date incomplete sau inexacte?
 * Vizualizăm datele într-un mod care conduce la concluzii înșelătoare?
 * Folosim tehnici statistice selective pentru a manipula rezultatele?
 * Există explicații alternative care ar putea duce la o concluzie diferită?

#### 2.10 Libertatea de alegere

Iluzia libertății de alegere [Iluzia libertății de alegere](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) apare atunci când „arhitecturile alegerii” unui sistem folosesc algoritmi decizionali pentru a îndruma oamenii către rezultatul preferat, dând în același timp impresia că le oferă opțiuni și control. Aceste [tipare înșelătoare](https://www.darkpatterns.org/) pot cauza daune sociale și economice utilizatorilor. Deoarece deciziile utilizatorilor influențează profilurile comportamentale, aceste acțiuni pot determina alegeri viitoare care amplifică sau extind impactul acestor daune.

Întrebările de explorat aici sunt:

 * A înțeles utilizatorul implicațiile alegerii respective?
 * Știa utilizatorul despre (alegerile alternative) și avantajele și dezavantajele fiecăreia?
 * Poate utilizatorul să revină ulterior asupra unei alegeri automatizate sau influențate?

### 3. Studii de caz

Pentru a plasa aceste provocări etice în contexte reale, este util să analizăm studii de caz care evidențiază potențialele prejudicii și consecințe pentru indivizi și societate atunci când astfel de încălcări ale eticii sunt trecute cu vederea. 

Iată câteva exemple:

| Provocare etică | Studiu de caz  | 
|--- |--- |
| **Consimțământ informat** | 1972 - [Studiul sifilisului de la Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Bărbaților afro-americani care au participat la studiu li s-au promis servicii medicale gratuite _însă au fost înșelați_ de cercetătorii care nu i-au informat despre diagnosticul lor sau despre disponibilitatea tratamentului. Mulți participanți au murit, iar partenerii sau copiii lor au fost afectați; studiul a durat 40 de ani. | 
| **Confidențialitatea datelor** |  2007 - Premiul pentru date [Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) le-a oferit cercetătorilor _10 milioane de evaluări anonimizate ale filmelor, de la 50.000 de clienți_ pentru a contribui la îmbunătățirea algoritmilor de recomandare. Cu toate acestea, cercetătorii au putut corela datele anonimizate cu date care identificau persoane din _seturi de date externe_ (de exemplu, comentarii de pe IMDb) - „dezanonimizând” efectiv unii abonați Netflix.|
| **Eroare de eșantionare**  | 2013 - Orașul Boston [a dezvoltat Street Bump](https://www.boston.gov/transportation/street-bump), o aplicație care le permitea cetățenilor să raporteze gropile, oferind orașului date mai bune despre drumuri pentru a identifica și remedia problemele. Totuși, [persoanele cu venituri mai mici aveau mai puțin acces la mașini și telefoane](https://hbr.org/2013/04/the-hidden-biases-in-big-data), ceea ce făcea ca problemele lor rutiere să nu fie vizibile în această aplicație. Dezvoltatorii au colaborat cu cadre universitare pentru a aborda problemele legate de _accesul echitabil și decalajul digital_ în vederea asigurării echității. |
| **Echitatea algoritmică** | 2018 - Studiul [Gender Shades](http://gendershades.org/overview.html) a măsurat diferențele dintre ratele de eroare pentru grupurile evaluate în funcție de nuanța pielii și de genul binar, în cazul clasificatoarelor comerciale. Reclamațiile separate din 2019 privind Apple Card au ridicat preocupări legate de echitate; [investigația din 2021 a autorității de reglementare din New York](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) a **nu** găsit dovezi de discriminare ilegală, dar a identificat deficiențe în materie de transparență și servicii pentru clienți. Faceți distincția între o acuzație, o disparitate măsurată și o constatare juridică. |
| **Reprezentarea eronată a datelor** | 2020 - [Departamentul de Sănătate Publică din Georgia a publicat grafice despre COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) care păreau să inducă cetățenii în eroare cu privire la tendințele cazurilor confirmate, prin ordonarea necronologică a axei x. Acest exemplu ilustrează reprezentarea eronată prin trucuri de vizualizare. |
| **Iluzia libertății de alegere** | 2020 - Aplicația de învățare [ABCmouse a plătit $10 milioane de dolari pentru a soluționa o plângere a FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) privind părinții care erau constrânși să plătească abonamente pe care nu le puteau anula. Acest exemplu ilustrează tiparele manipulative în arhitecturile alegerii, prin care utilizatorii erau îndrumați spre alegeri potențial dăunătoare. |
| **Confidențialitatea datelor și drepturile utilizatorilor** | 2021 - Relatările despre [datele Facebook expuse pentru peste 530 de milioane de utilizatori](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) au ridicat întrebări privind notificarea și transparența. Acest lucru nu a fost cauza acordului separat cu FTC privind confidențialitatea, în valoare de [2019 $5 miliarde de dolari](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Faceți distincția între evenimente documentate, constatări juridice și evaluarea dumneavoastră etică. |

Doriți să explorați mai multe studii de caz? Consultați aceste resurse:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - dileme etice din diverse industrii. 
* [Cursul de etică în știința datelor](https://www.coursera.org/learn/data-science-ethics#syllabus) - studii de caz esențiale analizate.
* [Unde lucrurile au mers prost](https://deon.drivendata.org/examples/) - lista de verificare Deon, cu exemple

> 🚨 Gândiți-vă la studiile de caz pe care le-ați văzut - ați întâmpinat sau ați fost afectați de o provocare etică similară în viața voastră? Vă puteți gândi la cel puțin un alt studiu de caz care ilustrează una dintre provocările etice discutate în această secțiune?

## Etica aplicată

Am discutat despre concepte, provocări și studii de caz de etică în contexte reale. Dar cum putem începe să _aplicăm_ principii și practici etice în proiectele noastre? Și cum putem _operaționaliza_ aceste practici pentru o guvernanță mai bună? Să explorăm câteva soluții din lumea reală: 

### 1. Coduri profesionale

Codurile profesionale oferă organizațiilor o modalitate de a „stimula” membrii să susțină principiile etice și declarația de misiune ale acestora. Codurile sunt _îndrumări morale_ pentru conduita profesională, care îi ajută pe angajați sau membri să ia decizii aliniate la principiile organizației. Eficiența lor depinde de respectarea voluntară de către membri; totuși, multe organizații oferă recompense și sancțiuni suplimentare pentru a-i motiva să le respecte.

Exemple:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Codul de etică
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Codul de conduită (creat în 2013)
 * [Codul de etică și conduită profesională al ACM](https://www.acm.org/code-of-ethics) (din 1993)

> 🚨 Faceți parte dintr-o organizație profesională de inginerie sau știința datelor? Consultați site-ul acesteia pentru a vedea dacă definește un cod de etică profesională. Ce spune acesta despre principiile etice ale organizației? Cum îi „stimulează” pe membri să respecte codul?

### 2. Liste de verificare etică

În timp ce codurile profesionale definesc _comportamentul etic_ așteptat de la practicieni, ele [au limitări binecunoscute](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) în ceea ce privește aplicarea, mai ales în proiectele de amploare. În schimb, mulți experți în știința datelor [recomandă utilizarea listelor de verificare](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), care pot **conecta principiile cu practicile** în moduri mai deterministe și mai ușor de pus în aplicare. 

Listele de verificare transformă întrebările în sarcini de tip „da/nu”, care pot fi operaționalizate și urmărite ca parte a fluxurilor de lucru standard pentru lansarea produselor. 

Exemple:

 * [Deon](https://deon.drivendata.org/) - o listă de verificare a eticii datelor, de uz general, elaborată pe baza [recomandărilor din industrie](https://deon.drivendata.org/#checklist-citations) și însoțită de un instrument pentru linia de comandă, ușor de integrat.
 * [Lista de verificare pentru auditul confidențialității](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - oferă îndrumări generale privind practicile de gestionare a informațiilor, din perspectiva expunerii juridice și sociale.
 * [Lista de verificare a echității în IA](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - creată de practicieni din domeniul IA pentru a sprijini adoptarea și integrarea verificărilor de echitate în ciclurile de dezvoltare a IA.
 * [22 de întrebări despre etică în date și IA](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - un cadru mai deschis, structurat pentru explorarea inițială a problemelor etice din proiectare, implementare și contexte organizaționale.

### 3. Reglementări etice

Etica înseamnă definirea valorilor comune și alegerea conduitei corecte _în mod voluntar_. **Conformitatea** înseamnă _respectarea legii_ acolo unde și în măsura în care aceasta este definită. **Guvernanța** acoperă, în sens larg, toate modalitățile prin care organizațiile își desfășoară activitatea pentru a aplica principiile etice și a respecta legile în vigoare.

Astăzi, guvernanța ia două forme în cadrul organizațiilor. În primul rând, este vorba despre definirea principiilor de **IA etică** și stabilirea practicilor pentru a operaționaliza adoptarea acestora în toate proiectele organizației legate de IA. În al doilea rând, este vorba despre respectarea tuturor **reglementărilor privind protecția datelor** din regiunile în care organizația își desfășoară activitatea.

Exemple de reglementări privind protecția datelor și confidențialitatea:

 * `1974`, [Legea privind confidențialitatea din SUA](https://www.justice.gov/opcl/privacy-act-1974) - reglementează _guvernul federal._ în ceea ce privește colectarea, utilizarea și divulgarea informațiilor cu caracter personal.
 * `1996`, [Legea SUA privind portabilitatea și responsabilitatea asigurărilor de sănătate (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - protejează datele medicale cu caracter personal.
 * `1998`, [Legea SUA privind protecția confidențialității copiilor în mediul online (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - protejează confidențialitatea datelor copiilor sub 13 ani.
 * `2018`, [Regulamentul general privind protecția datelor (GDPR)](https://gdpr-info.eu/) - garantează drepturile utilizatorilor, protecția datelor și confidențialitatea.
 * `2018`, [Legea privind confidențialitatea consumatorilor din California (CCPA)](https://www.oag.ca.gov/privacy/ccpa) le oferă consumatorilor mai multe _drepturi_ asupra (datelor lor) cu caracter personal.
 * `2021`, Legea Chinei privind [protecția informațiilor cu caracter personal](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) a fost adoptată și a intrat în vigoare la 1 noiembrie 2021. Aceasta este o etapă istorică, nu un rezumat al tuturor obligațiilor actuale. Consultați legea și îndrumările autorității de reglementare aplicabile jurisdicției și datei relevante.

> 🚨 Uniunea Europeană a definit GDPR (Regulamentul general privind protecția datelor) rămâne astăzi una dintre cele mai influente reglementări privind confidențialitatea datelor. Știați că acesta definește și [8 drepturi ale utilizatorilor](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) pentru a proteja confidențialitatea digitală și datele cu caracter personal ale cetățenilor? Aflați care sunt acestea și de ce contează.


### 4. Cultura etică

Rețineți că există în continuare un decalaj intangibil între _conformitate_ (a face suficient pentru a respecta „litera legii”) și abordarea [problemelor sistemice](https://www.coursera.org/learn/data-science-ethics/home/week/4) (precum osificarea, asimetria informațională și inechitatea distributivă) care pot accelera transformarea IA într-o armă. 

Cea din urmă abordare necesită [abordări colaborative pentru definirea unor culturi etice](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) care să creeze conexiuni emoționale și valori comune consecvente _în întreaga organizație_ și în industrie. Acest lucru presupune o cultură a [eticii datelor mai bine formalizată](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) în organizații, permițându-i _oricui_ să [tragă de șnurul Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (pentru a semnala din timp preocupările etice) și transformând _evaluările etice_ (de exemplu, în recrutare,) într-un criteriu esențial pentru formarea echipelor de proiecte de IA.

---

## [Test după prelegere](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Recapitulare și studiu individual 

Cursurile și cărțile ajută la înțelegerea conceptelor și provocărilor etice fundamentale, în timp ce studiile de caz și instrumentele sprijină aplicarea practicilor etice în contexte reale. Iată câteva resurse cu care puteți începe.

* [Învățare automată pentru începători](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - lecție despre echitate, de la Microsoft.
* [Principiile IA responsabile](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - parcurs de învățare gratuit de la Microsoft Learn.
* [Etică și știința datelor](https://resources.oreilly.com/examples/0636920203964) - carte electronică O'Reilly (M. Loukides, H. Mason și alții)
* [Etica științei datelor](https://www.coursera.org/learn/data-science-ethics#syllabus) - curs online oferit de Universitatea din Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - studii de caz de la Universitatea din Texas.

## Temă

[Scrieți un studiu de caz despre etica datelor](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->