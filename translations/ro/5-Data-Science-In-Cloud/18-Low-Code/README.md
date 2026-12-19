# Data Science în cloud: metoda low-code/fără cod

## Introducere

Ați exersat colectarea, analizarea și comunicarea datelor. Acum folosiți aceleași
decizii în **Azure Machine Learning Studio** pentru a configura un experiment AutoML clasic
cu date tabelare. AutoML încearcă algoritmi și setări; dvs. decideți în continuare
dacă datele, ținta și evaluarea sunt adecvate.

Pregătirea locală se poate face fără un cont Azure. Antrenarea și
implementarea opțională folosesc resurse cu plată și necesită autorizare explicită.
Crearea datelor, antrenarea limitată, inspectarea rezultatelor și înregistrarea modelului au
fost verificate într-un browser complet. Servirea opțională a trecut verificările SDK și HTTPS,
dar panoul Test din browser a raportat o eroare de rețea. Implementarea și
înregistrarea validării de mai jos explică această limitare. Etichetele din interfață pot varia; folosiți ghidurile
oficiale asociate și consemnați diferențele în loc să ghiciți în timpul unei
operațiuni cu plată.

[Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Obiective de învățare

Veți descrie o problemă de clasificare, veți inspecta un activ de date versionat,
veți configura o căutare AutoML de mici dimensiuni și veți interpreta rezultatele validării. Aceste
competențe se transferă la fluxul de lucru cu Python SDK v2 din lecția 19, pe aceeași platformă.

Veți învăța, de asemenea, să separați antrenarea de inferența opțională și să păstrați o
înregistrare a curățării. O acțiune reușită în interfață nu dovedește că un model este
sigur sau util pentru populația vizată.

## Noțiuni fundamentale

Un **experiment** grupează sarcini de antrenare asociate. O **sarcină** este o anumită execuție,
iar **sarcinile copil** sunt încercările care testează modele diferite. Un **activ
de date** identifică un set de date și o versiune, astfel încât să puteți urmări ulterior datele de intrare.

Exemplul nostru folosește setul de date istorice Heart Failure Clinical Records.
`DEATH_EVENT` este decesul în timpul perioadei de urmărire în rândul pacienților care aveau deja insuficiență cardiacă
—nu un atac de cord și nici debutul insuficienței cardiace. Acesta este doar un exercițiu de
învățare, nu un serviciu de predicție medicală. Perioadele de urmărire variază, cohorta este mică, iar
un exercițiu de clasificare binară nu înlocuiește analiza supraviețuirii
sau validarea clinică.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Înțelegeți și pregătiți datele

Începeți prin a decide ce date ar fi disponibile în momentul efectuării unei predicții. Pentru acest
exercițiu folosim măsurători inițiale și excludem durata perioadei de urmărire `time`.
Includerea unei măsurători care devine cunoscută abia ulterior reprezintă **scurgere de informații
la momentul predicției**: poate îmbunătăți aparent rezultatele validării fără să ajute la o predicție reală.

Fișierul CSV original are aceste 13 coloane. Păstrați coloanele numerice binare ca 0/1;
și nu le convertiți arbitrar în șiruri de caractere sau valori JSON booleene între
antrenare și inferență.

| Coloană | Semnificație / unități |
| --- | --- |
| `age` | Vârsta în ani |
| `anaemia` | Scăderea numărului de globule roșii sau a hemoglobinei, codificată cu 0/1 |
| `creatinine_phosphokinase` | Nivelul enzimei CPK, mcg/L în descrierea sursei |
| `diabetes` | Indicator de diabet, 0/1 |
| `ejection_fraction` | Procentul de sânge pompat de inimă la fiecare contracție |
| `high_blood_pressure` | Indicator de hipertensiune, 0/1 |
| `platelets` | Trombocite, mii de trombocite/mL în descrierea sursei |
| `serum_creatinine` | Creatinină serică, mg/dL |
| `serum_sodium` | Sodiu seric, mEq/L |
| `sex` | Codificarea binară a sexului din sursă; nu deduceți o definiție cuprinzătoare a genului |
| `smoking` | Indicator de fumat, 0/1 |
| `time` | Perioada de urmărire în zile; excludeți-o dintre predictorii inițiali |
| `DEATH_EVENT` | Deces în timpul perioadei de urmărire, 0/1; țintă, niciodată o caracteristică de intrare |

Folosiți setul de date [UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([descărcați fișierul ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Oglinda [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
este o sursă alternativă numai dacă fișierul CSV corespunde sumei de control de mai jos.
Păstrați atribuirea [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
și citați sursa: Chicco și Jurman (2020), *Învățarea automată poate prezice
supraviețuirea pacienților cu insuficiență cardiacă doar pe baza creatininei serice și a fracției
de ejecție*. Cohorta clinică originală este descrisă în documentația asociată a
setului de date. Titlul lucrării nu reprezintă o aprobare clinică.

Sursa verificată conține **299 de rânduri, 203 valori zero pentru țintă și 96 de valori unu**. Suma de control
SHA-256 a fișierului CSV este:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Urmați [instrucțiunile de pregătire locală din lecția 19](../19-Azure/README.md#acquire-and-prepare-the-data)
pentru a obține împărțirea exactă în 239 de rânduri pentru antrenare și/60 de rânduri pentru testare. Rularea acelui utilitar local de mici dimensiuni
este o pregătire opțională pentru această lecție low-code, nu antrenare cu Azure SDK.
Un instructor poate furniza cursanților care
preferă o abordare exclusiv prin interfață folderele pregătite și manifestul. Nu înlocuiți în mod tacit setul de date cu unul neverificat.
set de date.

Încărcați doar dosarul `artifacts/train` Acesta conține `records.csv`, cu 11
predictori inițiali și `DEATH_EVENT`, precum și un fișier `MLTable` . `MLTable` este un mic
fișier text cu instrucțiuni de citire: specifică numele fișierului CSV, delimitatorul,
codificarea, antetele și tipul întreg al `DEATH_EVENT`. Textul CSV nu conține
tipurile coloanelor. Fără o conversie explicită la număr întreg, Studio poate deduce etichete zecimale
și le poate respinge pentru clasificare, chiar dacă fiecare valoare este 0 sau 1.
Fluxul de lucru **Table (mltable)** din Studio necesită acest fișier alături de date;
încărcarea doar a fișierului CSV nu este suficientă.

Verificați dacă acest dosar conține numai aceste două fișiere și dacă `time` a fost
eliminat din fișierul CSV. Păstrați `artifacts/test/records.csv` și `request.json` fișierul local
pentru evaluarea finală. Există 19 cazuri pozitive în setul de testare. Nu încărcați întregul dosar
artifacts, deoarece ar amesteca rândurile de antrenare și testare.

## 2. Configurați un experiment mic în Studio

Înainte de a intra în Studio, stabiliți un spațiu de lucru existent, un abonament și un grup de/resurse
existent, o regiune, permisiuni aprobate de administrator, cotă CPU, buget financiar
și persoana responsabilă de curățare. Nu creați un spațiu de lucru și nu solicitați un rol general de proprietar
doar pentru a ocoli o eroare de permisiuni. O ofertă de abonament sau un credit nu
garantează că acest experiment este gratuit.

Conectați-vă la [Azure Machine Learning Studio](https://ml.azure.com) numai după
aprobare. Tutorialul oficial [no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
documentează ecranele de creare a sarcinii, dar folosește un set de date **diferit**. Unele exemple de implementare de pe
acea pagină descriu încă servirea ACI cu autentificarea/dezactivată
; **nu folosiți aici acele setări**. Implementarea noastră opțională urmează
în schimb ghidul actual pentru endpointuri MLflow gestionate.

Folosiți un browser complet pentru conectarea interactivă și finalizați acolo orice solicitare Windows Hello,
cheie de securitate sau autentificare multifactor. Verificați **Profile** și **Switch
Directory** pentru ca browserul să folosească contul, directorul și abonamentul aprobate.
Autentificarea Azure CLI este separată: o sesiune CLI funcțională nu confirmă
contul folosit de Studio.

1. Selectați spațiul de lucru aprobat. Accesați **Authoring → Automated ML → New
   Automated ML job**. Expertul verificat își grupează setările în **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** și **Review**. Dacă vi se solicită o metodă, alegeți antrenarea automatizată.
2. În **Basic settings**, denumiți un experiment, de exemplu `heart-failure-education`
   și atribuiți sarcinii un nume unic pe care să-l consemnați.
3. La **Task type & data**, alegeți **Classification**. Pentru un activ nou,
   alegeți **Create** și denumiți-l `heart-failure-baseline-studio`. Dacă acel nume
   există deja, lăsați deschis expertul sarcinii și deschideți lista **Data**
   din spațiul de lucru într-o altă filă a browserului. Selectați activul existent și alegeți
   **New version** în loc să creați un nume duplicat. În ambele fluxuri, păstrați
   **Table (mltable)** ca tip, apoi alegeți **From local files**.
4. Selectați depozitul de date aprobat, apoi **Upload folder** și alegeți numai
   `artifacts/train`. Fișierul său `MLTable` trebuie să facă referire la `./records.csv` cu delimitator virgulă,
   codificare UTF-8, antete pe primul rând și conversie la număr întreg pentru
   `DEATH_EVENT`; utilitarul de pregătire scrie aceste setări. Confirmați că ambele
   fișiere s-au încărcat, cu opțiunea
   **Overwrite if already exists** dezactivată. Acest flux folosește `MLTable`
   instrucțiunile de citire, nu un ecran separat pentru formatul CSV.
5. Verificați și creați activul. Un activ nou începe cu versiunea `1`; o corectare
   creează o versiune nouă. Înregistrați tipul, ID-ul și versiunea. Reveniți la expertul
   sarcinii, **Refresh** lista de date și selectați explicit din nou activul:
   doar reîmprospătarea poate păstra selecția anterioară. Nu suprascrieți fișierele
   care stau la baza unei versiuni anterioare. Numele distinct evită confuzia cu MLTable din lecția 19.
   `heart-failure-baseline-train:1` Verificați dacă fișierul sursă are 239 de rânduri
   și 12 coloane numerice, ambele clase ale țintei și niciun `time`, apoi inspectați
   coloanele citite de Studio înainte de antrenare.
6. Selectați `DEATH_EVENT` drept țintă și verificați dacă Studio indică un tip întreg,
   nu **Decimal**. Alegeți **AUCWeighted** ca metrică principală
   (Ortografia în SDK: `AUC_weighted`). Selectați **k-fold cross validation** și setați
   **Number of cross validations** la **3**. Schimbarea selecției de date poate
   reseta acest câmp, așa că verificați-l din nou înainte de trimitere. Lăsați **Test data** setat la
   **None**; și nu folosiți fișierul de testare păstrat separat pentru selectarea modelului.
7. Deschideți **View additional configuration settings**. Dezactivați **Explain best
   model** și **Enable ensemble stacking**. Dezactivați **Use all supported
   models**, apoi selectați **LogisticRegression** și **RandomForest** la
   **Allowed models**. Lăsați opțiunea opțională **Positive class label** necompletată pentru
   selectarea automată. Este o setare a modelului, nu un câmp de conectare: închideți
   sugestiile managerului de parole și eliminați orice date de cont completate automat.
   Salvați aceste setări. Înregistrați o listă de blocare echivalentă dacă interfața
   vă oferă această opțiune în locul lor.
8. Extindeți **Limits**. Setați **Max trials** la **3**, **Max concurrent trials**
   la **1**, **Max nodes** la **1**, **Experiment timeout (minute)** la **20**
   și **Iteration timeout (minute)** la **15**. Interfața Studio verificată
   respinge timpii de expirare a iterației sub 15 minute; nu copiați în acest câmp
   limita de cinci minute din exemplul SDK. Verificați dacă există mesaje de validare în linie
   înainte de a continua.
9. Selectați un cluster de calcul CPU **aprobat**, cu un număr minim de **0**, și maxim de **1** noduri,
   și setați **120 de secunde** înainte de reducerea capacității la zero după inactivitate. Nu folosiți o instanță de calcul
   care rulează permanent sau valori implicite pentru serverless neverificate. Alegeți SKU-ul efectiv
   numai după ce verificați memoria, prețul, capacitatea regională și cota.
10. Verificați toate setările înainte de **Submit training job**. Dacă interfața actuală nu poate
    exprima limitele, opriți-vă înainte de trimitere și folosiți configurația SDK v2 explicită
    din lecția 19, în loc să acceptați valori implicite nerestricționate.

Interfața Studio verificată oferă un comutator pentru stacking, dar nu și unul separat pentru votare.
Ambele metode combină modele antrenate; dezactivarea exclusivă a stackingului nu
dovedește că votarea este dezactivată. O sarcină cu ansamblu de votare poate adăuga lucru după
încercările de căutare. Profilul SDK din lecția 19 dezactivează explicit ambele metode și
folosește timpi de expirare a încercărilor de cinci minute. Alegeți profilul care se încadrează în
bugetul aprobat, în loc să considerați identice cele două configurații.

Monitorizați sarcina și costurile. La limita de 30 de minute de timp total, anulați în Studio o
execuție neîncheiată, verificați anularea, apoi faceți curățenie. Timpii de expirare ai căutării nu reprezintă o
limită strictă de cheltuieli: alocarea resurselor, explicațiile și alte operațiuni pot adăuga timp
și costuri. Este posibil ca un buget mic să se epuizeze în mod legitim fără un model reușit.

## 3. Inspectați rezultatul, nu doar clasamentul

După ce sarcina părinte ajunge la starea **Completed**, deschideți **Models + child jobs** și inspectați
încercarea selectată, în secțiunea **Metrics**. Înregistrați ID-urile sarcinii părinte și ale celei copil, datele de antrenare,
versiunea mediului rezolvat, metrica și metoda de validare.
Examinați matricea de confuzie și recall-ul pentru fiecare clasă, precum și AUC.

„Cel mai bun” înseamnă cel mai bun dintre încercările efectuate conform acestei metrici, nu cel mai bun posibil,
nepărtinitor sau valid clinic. Explicațiile caracteristicilor descriu
comportamentul modelului ajustat, nu relații cauzale. Generarea explicațiilor este opțională
și are un buget separat.

În secțiunea copilului selectat **Outputs + logs**, găsiți dosarul modelului MLflow
care conține `MLmodel`, semnătura acestuia, `conda.yaml`, `python_env.yaml`,
`requirements.txt` și modelul salvat. Citiți metadatele mediului de execuție, precum și
numele caracteristicilor; mediul de execuție pentru antrenare este separat de mediul Python
local.

În bara de instrumente a sarcinii copil, deschideți **More commands → Register model**. Selectați rezultatul denumit
care conține acel dosar, confirmați tipul **MLflow** și introduceți un nume și o versiune pentru model.
Verificați înainte de **Register**. Urmați linkul de succes și verificați
tipul și versiunea modelului, precum și linkul **Created by job** față de sarcina copil selectată.
Dacă lipsesc artefactele, investigați sarcina în loc să selectați un
un pickle aleatoriu. Compară cu
[ghidul oficial de înregistrare](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Implementare HTTPS opțională și curățare

Poți finaliza lecția de instruire fără să lași un serviciu web pornit.
Implementarea este opțională și are cote/de permisiuni/și de buget separate.
Instanțele online gestionate pot genera costuri chiar și atunci când nu primesc solicitări.

Pentru a încerca inferența, folosește **Endpoints → Real-time endpoints → Create** și selectează
modelul MLflow înregistrat. Alege **More options** în loc să
trimiți imediat panoul de implementare rapidă: implicit, era bifată opțiunea pentru trei instanțe.
În **Endpoint**, alege un nume unic, **Managed** compute și **Microsoft Entra
bazată pe token (Azure AD)** autentificare (`aad_token`). Verifică dacă identitatea cu care te-ai conectat
are permisiunea de scoring. Revizuiește setările de implementare și de calcul,
inclusiv setarea exactă pentru o singură instanță de servire aprobată, înainte de a trimite ceva.

Implementarea fără cod MLflow poate genera un mediu de scoring pe baza modelului.
Revizuiește-i dependențele și sursele de pachete aprobate de organizația ta înainte de
a permite o compilare. În schimb, lecția 19 furnizează un mediu rezolvat, selecționat de Microsoft,
cu un adaptor de scoring explicit și verifică artefactele modelului
descărcate.

Pasul **Code + environment** din expertul avansat are un comutator **Customize environment
and scoring script** . Pentru această cale explicită, selectează
[adaptorul de scoring din lecția 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) și versiunea exactă, selecționată, a
mediului înregistrată pentru model. Nu o înlocui cu cea mai nouă versiune din selector. În interfața verificată,
era listată, însă `ai-ml-automl:65` filtrarea după versiunea rezolvată a modelului
nu a returnat niciun rezultat. Pagina de registry cu versiuni și referința SDK `41` au rămas disponibile. Dacă versiunea necesară sau setările de autentificare nu sunt disponibile în expert, oprește-te înainte de
Deploy
și folosește, cu aprobare, configurația SDK explicită din lecția 19; nu
**dezactiva autentificarea și nu compila un mediu înlocuitor care nu a fost revizuit.** Notează dacă implementarea a fost creată prin Studio sau prin SDK. Apoi verifică
mediul efectiv de servire și semnătura modelului în raport cu solicitarea cu 11 caracteristici. Așteaptă până când implementarea ajunge la starea

Succeeded
interfața verificată
nu afișa **Test**; cât timp implementarea era încă în curs de creare. Deschide
Test **selectează explicit implementarea dorită și inserează exemplul pregătit** Acest exemplu mai scurt arată aceeași structură cu un singur rând: **Rândul de mai sus este sintetic și demonstrează doar forma. Nu include niciodată ținta**,
sau durata urmăririi ulterioare în solicitare. Acest `request.json`.
format

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

corespunde servirii fără cod MLflow și adaptorului din lecția 19; alte scripturi personalizate pot necesita un format diferit. Verifică dacă
URI-ul endpointului începe cu `input_data` HTTPS
menține verificarea TLS activată și nu
insera niciodată acreditări într-un notebook salvat.
Selectează **Test**, și inspectează răspunsul efectiv. Dacă panoul raportează
Network Error

nu considera mesajul respectiv o predicție și nu modifica **autentificarea, TLS-ul sau protecțiile browserului pentru a-l face să dispară. Înregistrează separat** eroarea browserului, față de orice verificări HTTPS autorizate prin SDK. În timpul
**validării, o solicitare cu un singur rând din setul de test rezervat a reușit prin HTTPS autentificat, însă aceeași solicitare în Studio a afișat**, Failed to test model: Network Error
Așteaptă-te la o etichetă de clasă pentru fiecare rând, nu la o
secvență garantată. Un zero/înseamnă că modelul ajustat a selectat clasa „niciun deces înregistrat în perioada de urmărire”;
nu certifică faptul că o persoană este în siguranță sau că nu va avea un atac de cord. Folosește
etichetele reale din setul de test păstrat separat o singură dată pentru a raporta acuratețea, recall-ul și un
**reper bazat pe clasa majoritară. Documentează incertitudinea în loc să ajustezi modelul pe setul final de test.**.

După testare — sau după o implementare eșuată — șterge `[true, false]` doar endpointul și implementările
acestui exercițiu. Anulează lucrările neterminate, șterge clusterul dedicat de instruire și oprește
șterge orice instanță de calcul creată separat. Verifică dacă acele
nume lipsesc și dacă nu rulează niciun nod. Înregistrează o confirmare a curățării. Datele încărcate,
activele modelului, stocarea, imaginile din registry și jurnalele pot continua să genereze costuri;

arhivarea activelor nu înseamnă ștergerea octeților acestora. Ștergerea întregului grup de resurse **necesită o confirmare separată că toate resursele aparțin acestui exercițiu.**
Păstrarea prin ștergere logică din Azure ML poate rezerva numele unui spațiu de lucru eliminat; folosește un
nume nou pentru un exercițiu temporar nou, în loc să recuperezi sau să elimini definitiv un/spațiu de lucru a cărui proprietate nu ai verificat-o.
Integrarea tuturor elementelor
Studio și SDK v2 exprimă aceleași decizii de învățare automată, chiar dacă experții lor pentru
activele de date diferă. Păstrează împreună hash-ul datelor originale, manifestul partiției pregătite și identificatorii exacți ai
activelor
versiunile, lucrarea și
mediul
identificatorii modelului, evaluarea și curățarea.

## La 11 decembrie 2026, parcurgerea completă în browser a încărcat datele de instruire pregătite,

a creat o versiune corectată a activului cu ținta de tip întreg și a trimis o singură lucrare Studio cu limite configurate. S-a încheiat în aproximativ 12 minute. Clasamentul conținea două
încercări RandomForest și un VotingEnsemble câștigător, cu validare încrucișată
și AUC ponderată/de 0.7644. Valorile metrice ale modelului câștigător, fișierele MLflow și metadatele de execuție/au fost inspectate înainte de înregistrarea acestuia prin Studio./Matricea brută de confuzie a agregat cele trei pliuri de validare. Rândurile reprezintă etichetele reale,

iar coloanele, etichetele prezise:
Clasa reală
Prezisa 0
Prezisa 1
Pentru clasa 1, **0.7644**. recall-ul
este proporția exemplelor pozitive reale identificate:

, adică
Acesta este un avertisment util să nu judeci

| modelul doar după AUC. Aceste numărători descriu rândurile de validare încrucișată din datele de instruire, | nu setul de test de 60 de rânduri păstrat separat. Rapoartele calculate din numărătorile agregate pot și | să difere de mediile Studio ale metricilor pe pliuri. |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Expertul pentru endpoint a fost inspectat separat: autentificarea Entra și un script de scoring personalizat **erau disponibile, dar versiunea exactă a mediului de execuție selecționat nu era listată.** Soluția de rezervă aprobată prin SDK a implementat modelul înregistrat în Studio cu adaptorul cursului
`38 / (39 + 38)`și mediul de execuție exact. Atât invocarea prin SDK, cât și HTTPS autentificat au returnat **49.35%**. aceleași 60 de predicții pentru datele păstrate separat. Solicitările cu coloane lipsă și numere întregi prea mari
au fost respinse cu HTTP 424 și starea modelului 400; nu au fost numărate drept predicții.
Pe acest set de test neatins, acuratețea a fost de
71.67%, comparativ cu

un reper bazat pe clasa majoritară de
68.33%. Recall-ul clasei deces a fost
26.32% (
5 din 19 cazuri
);
recall-ul clasei fără deces a fost

92.68% ( **71.67%**, 38 din 41 **68.33%**
). Acestea sunt rânduri și **26.32%** (metrici diferite față de rezultatele validării încrucișate de mai sus. Au fost);
colectate doar etichetele claselor, așadar nu s-a calculat AUC pentru setul de test păstrat separat. **92.68%** (Fila nativă Test a fost inspectată după implementare. O solicitare declanșată de utilizator)a afișat
Failed to test model: Network Error
așadar inferența în browser rămâne

neverificată, în pofida verificărilor reușite ale serviciului. Aceasta nu este o afirmație că implementarea a fost realizată doar prin interfața UI sau că interfața a funcționat cap-coadă. Consultă lecția 19 pentru rezultatele modelului distinct antrenat prin SDK. Cotele, permisiunile, compatibilitatea mediului,
implementarea, costurile și curățarea trebuie în continuare verificate de tine; o **verificare anterioară nu constituie o garanție sau o validare clinică.**, Timp de exersare
Finalizează
tema
. Dacă accesul la cloud nu este disponibil, trimite
un contract de date și un plan de configurare adnotat, marcând explicit pașii live ca blocați; nu inventa capturi de ecran sau metrici.
Pentru mai multe informații de bază despre învățarea automată clasică, consultă programa Microsoft

## ML for Beginners pentru clasificare

. Aceasta completează conceptele de evaluare fără să modifice platforma acestei lecții. [Pentru un subiect opțional separat, explorează resursa Microsoft](assignment.md)Generative AI for Beginners
. Lecțiile sale despre aplicații de inteligență artificială generativă nu înlocuiesc experimentul clasic Azure ML Studio din această lecție
și nu adaugă cerințe temei.

Parcurgerea soluției
[Compară-ți configurația cu tabelul și setările limitate ale lucrării din](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
lecția 19

. Referința sa include verificări locale ale solicitărilor
[și un flux de lucru Azure opțional, cu protecții. Un algoritm câștigător sau o](https://github.com/microsoft/generative-ai-for-beginners).
predicție diferită nu reprezintă, în sine, o eroare.
Verifică în schimb dacă ținta și

## caracteristicile sunt corecte, dacă setul de test a fost păstrat separat,

dacă metricile sunt finite, dacă proveniența este înregistrată și dacă s-a verificat curățarea. Lipsa cotei
[sau o rulare de instruire nereușită trebuie documentate cu sinceritate.](../19-Azure/README.md)Verificarea cunoștințelor
De ce ar trebui exclusă o măsurătoare ulterioară dintr-o predicție de bază?
De ce nu demonstrează un AUC mare la validare utilitatea clinică?

Recapitularea capitolului/Ai conectat deciziile privind setul de date la fluxul de lucru AutoML din Studio și ai învățat să
deosebești un experiment educațional de mici dimensiuni de un sistem operațional. În
lecția următoare vei exprima aceleași decizii folosind SDK v2 acceptat.

## Chestionar de după lecție

1. Recapitulare și studiu individual
2. Surse consultate la 11 decembrie 2026:

## Configurarea AutoML

Endpointuri MLflow gestionate și formatul de intrare
Autentificarea endpointurilor online
Setul de date UCI și atribuirea

[Capturile de ecran mai vechi din depozit sunt ilustrații istorice, nu dovezi](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## ale comportamentului actual al interfeței. Nu se sugerează că Azure Container Instances a fost retras;

cursul alege acum endpointuri gestionate cu autentificare.

- [}}](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [}](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [}](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [}](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

}
}
}

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->