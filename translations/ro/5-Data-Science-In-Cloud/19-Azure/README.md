# Știința datelor în cloud: Azure Machine Learning SDK v2

## Introducere

În lecția 18 ai folosit Azure Machine Learning Studio pentru a descrie un experiment
de antrenare. Aici descrii aceeași sarcină clasică de clasificare a datelor tabelare în
Python. Platforma este tot **Azure Machine Learning**, nu un alt serviciu
AI.

Începe local: poți valida datele și construi obiecte SDK fără să te autentifici
sau să cheltuiești bani. Antrenarea și implementarea opțională sunt etape distincte,
autorizate explicit. **Verificările offline nu demonstrează că un job sau un endpoint din cloud
funcționează.**

[Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Obiective de învățare

Vei corela etapele de captare, analiză și întreținere ale ciclului de viață cu
resurse Azure ML versionate. O versiune este un instantaneu cu nume care permite
identificarea datelor de intrare ce au produs un rezultat.

La final, vei putea pregăti o împărțire care previne scurgerea datelor, descrie un job AutoML
cu limite prestabilite, urmări proveniența datelor/jobului/mediului/modelului și explica modul de testare și
eliminare a unui endpoint gestionat opțional, cu autentificare.

## Concepte de bază

Variabila țintă `DEATH_EVENT` înseamnă **decesul în perioada de urmărire a pacienților cu insuficiență
cardiacă**. Nu înseamnă un infarct sau debutul insuficienței cardiace. Acest
mic set de date istorice este destinat educației, nu diagnosticării, triajului sau tratamentului.
Duratele variabile de urmărire și populația selectată limitează generalizarea.

Excludem `time` (durata urmăririi) din predictori deoarece nu este cunoscută la
momentul de referință propus pentru predicție. Eliminarea sa nu transformă acest exercițiu
într-un model clinic validat. Consultă [lecția 18](../18-Low-Code/README.md) pentru
semnificația caracteristicilor, atribuirea sursei și setările Studio corespunzătoare.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Pregătește mediul local

Folosește mediul Python al cursului pentru notebookuri. Instalează
[profilul cloud](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) suplimentar într-un mediu izolat, nu în
mediul care rulează o aplicație de producție. Python 3.10–3.13 îndeplinește aceste
cerințe ale pachetelor client; mediul de antrenare AutoML gestionat de la distanță
este un mediu diferit.

Versiunile publice stabile verificate la **11 decembrie 2026** sunt
`azure-ai-ml==1.35.2` și `azure-identity==1.27.1`. „SDK v2” este generația API-ului;
versiunea `1.x` a pachetului **nu** îl transformă în SDK v1. Metoda retrasă
`azureml.core`/`azureml-sdk` nu este folosită. Nu copia exemplele sale `AutoMLConfig`,
`AciWebservice` sau `Model.deploy` în acest notebook.

Din `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Aceste teste construiesc și serializează entități SDK reale, cu accesul la rețea blocat.
De asemenea, resping intrările de evaluare incorect formatate. Nu autentifică, nu trimit
joburi și nu validează permisiunile serviciului.

### Obține și pregătește datele

Descarcă [arhiva ZIP UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
și extrage `heart_failure_clinical_records_dataset.csv` în `artifacts/source`.
Alternativ, obține aceiași octeți din [copia cursului de pe Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Nu încărca date personale ale pacienților. Octeții sursă au fost verificați cu această sumă SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Scriptul [de pregătire](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) verifică această sumă de control, cele 13
coloane sursă, valorile numerice finite, cele 299 de rânduri și numărul valorilor țintă (203 zerouri, 96 de valori unu).
O descărcare diferită trebuie investigată, nu acceptată tacit ca versiunea 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Acesta scrie 239 de rânduri de antrenare și 60 de rânduri de test rezervate, un fișier `MLTable` lângă fiecare CSV,
`request.json` și `data-manifest.json`. Un MLTable descrie cum se citește un tabel.
Fiecare fișier convertește explicit `DEATH_EVENT` într-un întreg: textul CSV nu
declară tipurile coloanelor, iar Studio respinge țintele zecimale deduse pentru
clasificare. Această instrucțiune de citire nu rescrie valorile CSV.
SDK-ul încarcă dosarul numai când înregistrezi explicit datele.

Împărțirea folosește valoarea inițială 42 în fiecare clasă țintă, cu 19 cazuri pozitive de test.
Nu folosi acel set de test pentru selecția modelului. Fișierele CSV pregătite conțin 11
predictori de referință și ținta; niciunul nu include `time`.

### Deschide notebookurile

Rulează [notebookul ghidat](notebook.ipynb) din directorul acestei lecții. Acesta începe
cu date sintetice folosite exclusiv pentru a testa formatul cererii, nu pentru a simula dovezi
clinice. Rulează [notebookul de referință](solution/notebook.ipynb) din `solution`;
acesta localizează explicit funcția auxiliară din directorul părinte și artefactele.

Toate comutatoarele cloud din referință au implicit valoarea `False`. Lasă-le dezactivate până când
condiția următoare este îndeplinită. Nu folosi „Run all” după activarea operațiunilor cloud.

## 2. Autorizează o rulare mică de antrenare

Folosește un spațiu de lucru Azure ML existent, aprobat explicit. Stabilește abonamentul,
grupul de resurse, regiunea, permisiunile aprobate de administrator, cota CPU și
bugetul înainte de autentificare. Notebookul nu creează niciodată un spațiu de lucru și nu
atribuie roluri. Cere administratorului doar permisiunile necesare pentru datele/joburile,
resursele de calcul și (dacă este necesar) operațiunile endpointului din spațiul de lucru, nu acces Owner la nivelul întregului abonament.

După autorizare, autentifică-te folosind Azure CLI pe calculatorul tău și selectează
abonamentul aprobat. Referința folosește `AzureCliCredential` astfel încât
să utilizeze acea autentificare deliberată, în loc să încerce alte acreditări. Setează
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` și
`AZUREML_TRAINING_SKU` în shellul local. Acești identificatori reprezintă configurații,
nu secrete; nu pune niciodată tokenuri sau acreditări într-un notebook.

SKU-ul este o alegere deliberată, făcută după verificarea disponibilității regionale, a memoriei,
prețului și cotei. O dimensiune CPU precum `Standard_DS3_v2` este un exemplu, nu o
garanție a capacității sau a unui preț fix.

| Setare | Valoare implicită în curs | Motiv |
| --- | --- | --- |
| Noduri de antrenare | Minimum 0, maximum 1 | Reduce resursele de calcul pentru antrenare când sunt inactive. |
| Reducere la inactivitate | 120 de secunde | Evită menținerea permanentă a unui nod minim. |
| Concurența încercărilor | 1 | Limitează antrenările simultane. |
| Timp maxim AutoML / timp maxim per încercare | 20 / 5 minute | Limitează căutarea; un model util nu este garantat. |
| Încercări / partiții de validare | 3 / 3 | Căutare restrânsă cu validare încrucișată doar pe datele de antrenare. |
| Ansamblu / joburi de explicabilitate | Dezactivate inițial | Evită operațiuni suplimentare în afara timpului maxim principal. |
| Instanță de calcul pentru notebook | Nu este necesară | Orchestrează local în loc să închiriezi o altă mașină virtuală. |
| Implementare online | Dezactivată | Inferența cu resurse alocate poate genera costuri chiar și în repaus. |

Limitele de timp nu plafonează costurile: așteptarea în coadă/alocarea resurselor, stocarea și curățarea pot
prelungi durata totală. Referința anulează în plus un job de antrenare neterminat
după o perioadă de monitorizare locală de 30 de minute. Monitorizează Cost Management și
jobul în Studio; deconectarea notebookului **nu** anulează operațiunile de la distanță.

## 3. Construiește, inspectează și urmărește jobul

Funcția auxiliară construiește un job fără a-l trimite la Azure. Începe cu un obiect mic:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referința înregistrează dosarul pregătit ca MLTable versionat explicit,
apoi transmite acestei funcții ID-ul resursei returnate. Folosește clasificare,
`AUC_weighted` și validare încrucișată cu trei partiții. AUC măsoară ordonarea pe mai multe
praguri; nu este o probabilitate individuală calibrată sau o aprobare clinică.
Inspectează și sensibilitatea pentru fiecare clasă, matricea de confuzie și limitările populației.

După ce un job părinte ajunge în starea **Completed** folosește secțiunea Studio **Models + child jobs** pentru a inspecta
încercarea selectată. Notează numele exact al jobului copil și o metrică principală finită
între 0 și 1. Nu selecta pe baza rezultatelor testului rezervat. Referința
îți cere în mod deliberat să examinezi acel job copil, în loc să introduci un al doilea
mediu local de execuție AutoML/MLflow.

În **Outputs + logs**, verifică dacă dosarul `outputs/mlflow-model` conține
`MLmodel`, semnătura modelului și `conda.yaml`aferent. Notebookul înregistrează
acel dosar, nu un pickle presupus, folosind un nume și o versiune explicite pentru model.
Apoi descarcă modelul înregistrat prin API-ul resursei de model și verifică
semnătura caracteristicilor, locația fișierului de dependențe și hashurile fișierelor fără
a deserializa modelul. Astfel evită și `jobs.download()`, care apelează intern
recuperarea nesuportată a jobului copil pentru unele rulări AutoML.
Verifică dacă jobul selectat este un copil finalizat, listat sub acest părinte.
Unii copii AutoML pot fi listați prin SDK, dar nu pot fi recuperați cu
`jobs.get(child_name)`. Referința folosește listarea, nu acea metodă de recuperare
nesuportată. Dacă listarea omite mediul, copiază referința versionată
rezolvată a resursei **Environment** a jobului selectat din Studio în `REVIEWED_ENVIRONMENT_ID`.
Nu înlocui cu o versiune presupusă sau o etichetă `latest` presupusă.

Referința caută acea versiune exactă a mediului în registrul său sau în
spațiul de lucru curent; un ID bine format, dar inexistent, nu este suficient.
Înregistrează ID-ul mediului rezolvat și proveniența sa alături de ID-urile datelor,
jobului părinte, jobului copil și modelului în `lineage.json`. Păstrează definiția
mediului, codul de antrenare generat și fișierele de dependențe ale modelului împreună cu
dovezile rulării. Nu se pretinde că referința la mediu verificată manual a fost
dedusă automat din SDK.

Referința refuză să suprascrie un fișier existent `lineage.json`. Înainte de a începe
o altă rulare, finalizează și verifică procesul de curățare, apoi păstrează acea înregistrare sub
ID-ul rulării în directorul de dovezi. Nu elimina niciodată o înregistrare nefinalizată doar pentru a ocoli
această verificare; astfel găsești resursele după o sesiune de notebook eșuată.

AutoML își alege mediul de antrenare gestionat; fixarea locală a versiunii SDK nu
fixează acel mediu de execuție la distanță. Nu îl înlocui cu o imagine „latest” inventată.
Pentru reproductibilitatea strictă a reantrenării, examinează codul de antrenare exportat și
mediul rezolvat înainte de a construi un job de tip comandă separat.

## 4. Inferență HTTPS gestionată opțională și curățare

Referința asociază un model MLflow înregistrat `python_function` cu un
[adaptor explicit de evaluare](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) și cu mediul de antrenare
rezolvat. Pentru acest exemplu AutoML, folosește mediul corespunzător
întreținut de Microsoft și verifică dacă acceptă modelul exportat și serverul
de inferență. Nu inventa o etichetă de imagine și nu instala pachete într-o
compilare de container neverificată.

Aceasta este metoda documentată de evaluare personalizată, nu generarea automată a unui mediu
fără cod. Adaptorul încarcă o singură dată modelul verificat, citește numele caracteristicilor
din semnătura modelului, validează cererile și returnează etichete numerice de clasă.
Nu instalează pachete. Furnizarea doar a unui mediu de antrenare nu
demonstrează că un container de inferență generat automat va porni.

Verifică [rezervarea cotei pentru endpointul gestionat](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
nu doar numărul de nuclee al unei mașini virtuale. Pentru SKU-urile supuse rezervei de instanțe de 20%,
o instanță necesită o cotă pentru două după rotunjire în sus. Un DS3_v2 cu patru nuclee DS3_v2
a necesitat astfel opt nuclee disponibile din aceeași familie în timpul validării, nu șase. Alege
un SKU aprobat care satisface atât cerințele de memorie ale mediului de execuție, cât și cota efectivă;
nu ocoli această verificare și nu presupune că o instanță mai mică va funcționa întotdeauna.

Funcția auxiliară verifică din nou hashurile artefactelor descărcate înainte de implementare. Verifică
semnătura modelului înainte de a trimite JSON-ul `input_data` pregătit. Învelișul
al scriptului de evaluare generat `Inputs` reprezintă un contract **diferit** de acesta.

Cu o cotă de servire/și un buget aprobate separat, setează `AZUREML_SERVING_SKU` și
activează implementarea. Endpointul gestionat folosește autentificarea Microsoft Entra
(`aad_token`), o instanță și HTTPS. Identitatea apelantă are nevoie și de
permisiunea corespunzătoare de evaluare a endpointului. Nu dezactiva verificarea TLS și nu
afișa tokenuri bearer. Notebookul verifică un URI HTTPS de evaluare, apelează
implementarea specifică și verifică un rezultat 0/1 pentru fiecare intrare. Nu promite niciodată
anumite etichete. Cererile cu coloane lipsă trebuie să eșueze la validare; Azure poate
returna direct HTTP 400/422 sau HTTP 424 cu un antet de eroare a modelului care indică
400/422. Eșecurile de autentificare nu reprezintă teste reușite ale intrărilor incorect formatate.
Când implementarea eșuează, funcția auxiliară încearcă să salveze local jurnalele de diagnosticare
înainte de curățare. Păstrează-le confidențiale. Un eșec la pornirea containerului necesită diagnosticarea
mediului de execuție, nu o autentificare mai slabă sau presupunerea că vina aparține cotei.

Folosește o singură dată etichetele rezervate pentru a raporta acuratețea și sensibilitatea pentru fiecare clasă,
inclusiv rezultatul de referință al clasei majoritare și dimensiunea redusă a testului. Ajustarea repetată
la acest set de test l-ar transforma într-un alt set de validare. Explicațiile opționale ale modelului
necesită operațiuni suplimentare și explică modelul antrenat, nu cauzalitatea.

Rulează procesul de curățare confirmat explicit din referință chiar și după eșecuri. Acesta
șterge doar endpointul și clusterul de antrenare cu numele unice și etichetele de proprietate
ale acestei rulări. Ștergerea endpointului elimină implementările sale. Confirmă ștergerea
și verifică în Studio joburile în execuție, nodurile și orice instanțe de calcul create
separat. Resursele de model/date, bloburile încărcate, imaginile din registru și jurnalele pot
rămâne și genera costuri. Arhivarea unei resurse nu înseamnă ștergerea octeților
stocați. Șterge un întreg grup de resurse numai printr-un proces separat aprobat,
dedicat curățării resurselor, nu prin acest notebook.

Funcția Azure ML de [ștergere temporară a spațiului de lucru](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
poate păstra metadatele și rezerva numele unui spațiu de lucru șters timp de 14 zile. Eliminarea
unui grup de resurse nu implică reutilizarea imediată a numelui. Pentru un spațiu de lucru temporar
autorizat separat, analizează ștergerea permanentă **înainte** de a elimina
grupul său de resurse; nu elimina definitiv niciodată un spațiu de lucru existent/partajat pentru a ocoli un conflict
de nume.

## Punerea tuturor cap la cap

Acum aveți două tipuri distincte de dovezi: schema locală/verificările API și,
numai după execuția autorizată, rezultatele serviciului live. Înregistrați-le separat.
Păstrați împreună hashul sursei, hashurile divizărilor derivate, ID-urile exacte ale activului/mediului/și ale joburilor,
metrica, semnătura modelului, forma răspunsului și confirmarea curățării.

La 11 decembrie 2026, verificările izolate pentru Azure ML clasic au finalizat înregistrarea datelor,
toate cele trei încercări AutoML cu limite, înregistrarea modelului și verificarea celor cinci
fișiere de model descărcate. Adaptorul explicit de scorare a fost implementat într-o DS2_v2
instanță cu mediul rezolvat, curatoriat de Microsoft, și a returnat 60 de
predicții numerice printr-un endpoint HTTPS autentificat.

Acuratețea pe setul de test a fost **70%**, față de valoarea de referință de **68.3%** pentru clasa majoritară.
Recall-ul pentru clasa decesului a fost **36.8%**; recall-ul pentru clasa fără deces a fost
**85.4%**. AUC-ul validării încrucișate la antrenare, de **0.7738** reprezintă o metrică diferită
calculată pe alte rânduri. Aceste rezultate obținute pe un lot mic nu constituie o validare clinică.

Prima verificare cu o solicitare malformată a scos la iveală o eroare de analizare a erorilor din SDK, deoarece
adaptorul a returnat un șir de eroare în locul unui obiect cu un cod și un
mesaj. După această corectare, o verificare live ulterioară, cu limite, a confirmat atât
invocarea prin SDK, cât și HTTPS direct autentificat. Ambele au returnat aceleași 60 de predicții
pentru date de intrare valide. Solicitările cu o coloană lipsă și cu un număr întreg prea mare au returnat fiecare
HTTP 424, cu starea modelului 400 și o eroare structurată `InvalidRequest` eroare. În acest caz,
codul 424 indică faptul că modelul a respins datele de intrare; acestea sunt verificări de respingere așteptată,
nu predicții reușite sau eșecuri de autentificare.

Verificarea ulterioară a reutilizat modelul verificat și mediul exact precompilat, fără
reantrenare, iar hashul codului sursă de scorare corespundea adaptorului publicat. Endpointul
și spațiul de lucru dedicat au fost eliminate, iar absența grupului de resurse
a fost verificată independent. Eșecurile anterioare la pornirea containerului și din cauza cotei de servire
rămân eșecuri istorice reale, nu teste negative așteptate.

Ulterior, o prezentare separată, completă, în browser a creat activul de antrenare
cu versiuni, a finalizat un job limitat trimis din Studio și i-a inspectat metricele,
matricea de confuzie, cele cinci fișiere MLflow și metadatele de execuție. Modelul câștigător
VotingEnsemble a fost înregistrat prin Studio. AUC-ul validării sale încrucișate a fost
**0.7644**; nu confundați această execuție cu modelul RandomForest antrenat prin SDK și evaluat mai sus.
Consultați [prezentarea lecției 18](../18-Low-Code/README.md#putting-it-together)
pentru configurarea interfeței și interpretare.

Expertul pentru endpointuri avansate a afișat autentificarea Entra și scorarea personalizată,
dar selectorul de medii curatoriate nu afișa versiunea rezolvată a modelului.
Pagina de registru cu versiuni a rămas accesibilă. O soluție de rezervă aprobată, bazată pe SDK,
a implementat acel mediu exact și adaptorul nemodificat împreună cu modelul
înregistrat în Studio. Invocarea prin SDK și HTTPS autentificat au returnat din nou
60 de predicții identice, iar ambele cazuri cu date de intrare malformate au returnat HTTP 424, cu
starea modelului 400 și `InvalidRequest`.

Pentru acest model antrenat în Studio, acuratețea pe setul de test a fost **71.67%** față de
aceeași **68.33%** valoare de referință. Recall-ul pentru clasa decesului a fost **26.32%** iar recall-ul pentru clasa fără deces
a fost **92.68%**. Acuratețea mai mare nu a însemnat o recunoaștere mai bună a
clasei decesului. Aceste rezultate aparțin execuției separate cu VotingEnsemble,
nu modelului RandomForest antrenat anterior prin SDK. Nu s-a calculat AUC-ul pe setul de test folosind
etichetele de clasă colectate.

Fila **Test** nativă din Studio a apărut după finalizarea implementării. Solicitarea sa
cu un singur rând, declanșată de utilizator, a afișat **Nu s-a putut testa modelul: eroare de rețea**,
deși aceeași solicitare a reușit prin HTTPS autentificat. Prin urmare, inferența în browser
nu este verificată; succesul serviciului nu anulează eșecul interfeței.
Nu schimbați în mod tacit mediile de execuție, nu dezactivați autentificarea și nu slăbiți
protecțiile browserului. Păstrați dovezile de curățare cu domeniu de aplicare restrâns pentru fiecare execuție; facturarea finală în cloud
nu este încă verificată.

## Timp de exersare

Finalizați [tema](assignment.md). Fără acces la Azure, trimiteți verificările locale
și o specificație de job revizuită, marcând explicit pașii live ca blocați.
Acestea sunt dovezi utile, nu o afirmație că modelul a fost implementat.

Comparați explicația voastră despre clasificare și evaluare cu lecțiile Microsoft
[despre clasificare din ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Acest material suplimentar despre învățarea automată clasică nu înlocuiește platforma Azure ML.

Dacă mai târziu doriți să creați aplicații de IA generativă, cursul Microsoft
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
este o cale de învățare opțională și separată. Modelele și fluxurile sale de lucru pentru aplicații
nu înlocuiesc experimentul clasic Azure ML SDK v2 din această lecție.

## Prezentarea soluției

Caietul [de referință](solution/notebook.ipynb) separă pregătirea, antrenarea,
selecția,/înregistrarea, implementarea și curățarea. Citiți celula explicativă
înainte de a activa fiecare etapă. Funcția ajutătoare este partajată cu caietul ghidat, astfel încât
schema datelor și setările sigure ale jobului nu pot evolua independent în direcții diferite.

Rezultatele locale așteptate sunt 239/de antrenare și 60 de/rânduri de test, fără coloane-țintă/suplimentare în solicitări, precum și teste offline trecute. Modelele câștigătoare, metricele și etichetele predicțiilor live
depind de execuție; eșecurile și cota indisponibilă trebuie raportate.
Cunoașterea ta

## Recapitularea capitolului

1. De ce excluderea `time` reduce scurgerea de informații la momentul predicției fără a demonstra validitatea clinică?
2. Ce costuri pot persista după ce un cluster de antrenare cu valoarea minimă zero devine inactiv?

## Recapitularea capitolului

Ați conectat un contract de date la un flux de lucru AutoML limitat și cu versiuni și ați aflat
unde se opresc dovezile locale. În continuare, lecția 20 explorează cum să analizați critic dovezile
din aplicații reale.

[Testul de după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Surse și revizuirea versiunilor

Revizuit la 11 decembrie 2026:

- [Istoricul versiunilor Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) și [Istoricul versiunilor Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): versiunile stabile actuale ale clientului sunt fixate mai sus; intrările încă nelansate nu sunt ținte de instalare.
- [Versiunile PyYAML](https://github.com/yaml/pyyaml/releases): analizatorul fixat citește metadatele exportate ale modelului folosind `safe_load`; profilul nu este un fișier complet de blocare a dependențelor tranzitive.
- [Configurarea AutoML cu SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, clasificare și limite.
- [Exemplu oficial de AutoML tabelar](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): joburi copil și artefacte generate; setul său de date diferă de al nostru.
- [Ghid MLflow pentru endpointuri gestionate](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): modele înregistrate, scorare fără cod și scorare personalizată explicită, precum și `input_data`.
- [Autentificarea endpointurilor](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) și [permisiunile spațiului de lucru](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Notificare privind asistența pentru SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): asistența s-a încheiat la 30 iunie 2026; aceasta nu înseamnă că toate joburile v1 existente au încetat să ruleze.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->