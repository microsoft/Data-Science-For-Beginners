# Validarea cursului în limba engleză

Cursul include exemple de referință executabile, exerciții pentru cursanți lăsate intenționat
incomplete și activități care necesită un browser, o foaie de calcul, R sau un cont Azure.
Acestea necesită verificări diferite. O importare Python reușită sau o compilare JavaScript
reușită nu dovedește că fiecare lecție funcționează.

Urmați mai întâi [INSTALLATION.md](INSTALLATION.md) . Folosiți un mediu Python izolat
și profilul de dependențe inclus în depozit. Profilul local este separat de profilul
[SDK-ului Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Traseul cloud rămâne învățarea automată clasică pe date tabelare în Azure ML Studio
și SDK v2, nu o migrare la o altă platformă AI.

## Domeniu limitat la limba engleză

`scripts/english-manifest.json` identifică lecțiile și materialele de livrare în limba engleză
ale `scripts/python-assets.json` clasifică notebookurile în funcție de rol și de cerințele
de execuție. Includeți catalogul de chestionare în limba engleză redactat aici sub
`quiz-app/src/assets/translations/en`; excludeți toate cataloagele în alte limbi,
directorul rădăcină,/arborii de traduceri imbricați și `translated_images`.
Directoarele `artifacts` generate sunt excluse, astfel încât rezultatele validării locale să nu fie
numărate ca sursă a curriculumului.

Nu completați elementele TODO ale cursanților doar pentru a obține o execuție reușită. Nu reparați
formularul HTML lăsat intenționat cu defecte din tema de pregătire ca și cum ar fi
soluția de referință. Nu modificați secțiunile de traducere generate din fișierele rădăcină.
Când adăugați un material în engleză, actualizați inventarul și verificările de acceptare.

## Exemple Python locale

Din rădăcina depozitului:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Testele exemplelor lansează scripturile din rădăcina depozitului, din propriul director
și dintr-un director fără legătură; verifică rezultate semnificative și șase fișiere PNG
reale. Acoperă și redirecționarea ieșirii în Windows, precum și modurile
interactiv și/neinteractiv ale fluxului de lucru pentru păsări. Fișierele generate rămân într-un director temporar.

Profilul fixat a fost rezolvat pe Windows/Python 3.13; dependențele exclusiv pentru Windows
sunt marcate corespunzător. CI îl instalează în medii Linux și Windows noi
pentru baza didactică exactă CPython 3.13.5 și versiunile curente 3.12/și 3.13
de întreținere. Baza mai veche nu este o recomandare pentru actualizările de securitate; consultați
[INSTALLATION.md](INSTALLATION.md). Înregistrați versiunea reală a interpretorului și
rezultatul fiecărei sarcini, în loc să deduceți compatibilitatea dintr-o altă execuție locală.
`requirements.in` documentează intervalele directe ale dependențelor; responsabilii de mentenanță ar trebui să rezolve
și să testeze modificările cu atenție, în loc să elimine fixarea versiunilor întregului mediu pentru a remedia
un singur pachet. Acest profil didactic fixează pandas la versiunea 2.3. O sarcină Linux separată de compatibilitate pentru/CPython 3.13.5
actualizează numai pandas la versiunea curentă 3.x și execută aceleași verificări, fără a modifica
fișierul de blocare didactic. Raportați separat versiunea efectivă pandas și rezultatul
acelei sarcini.

## Notebookuri cu nuclee noi

Mai întâi validați structura și raportați rolul fiecărui material:

```console
python scripts/validate_notebooks.py
```

Executați notebookurile locale de referință Python verificate:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Folosiți `--only <path-fragment>` pentru o rerulare concentrată. Programul de rulare folosește nucleul
acestui interpretor, nu un nucleu Jupyter arbitrar instalat de utilizator. Copiază materialele auxiliare
într-un director temporar, rulează din locația declarată pentru fiecare notebook,
limitează durata celulelor și scrie notebookurile executate, precum și `notebook-results.json`
în afara copiei de lucru. Nu scrie niciodată rezultatele execuției în sursele lecțiilor.

Erorile neașteptate duc la eșecul execuției. Excepția didactică intenționată din lecția despre
pregătirea datelor este identificată după celulă și tipul excepției; aceasta nu permite
acceptarea tuturor erorilor. Celulele shell de/instalare sunt respinse în calea de execuție locală. Instalați dependențele înainte de a rula analiza.
analiza.

Raportați **reușit**, **eșuat**, **blocat**, **exercițiu intenționat**, sau
**validare structurală reușită** cu exactitate. O validare structurală reușită nu constituie dovadă de execuție.
Intrările pentru notebookurile cloud și R rămân blocate în programul de rulare Python până la efectuarea
verificărilor separate. `--require-all` returnează un rezultat de eșec dacă o intrare de referință
este încă blocată; comanda locală uzuală testează în mod intenționat doar domeniul
local declarat.

## Grafice, R, baze de date și teme

După rularea unui notebook de reprezentare grafică, inspectați graficele, precum și starea de ieșire:
unitățile, etichetele, agregarea, legendele, avertismentele privind grupurile rare și concluziile trebuie
să corespundă datelor. O imagine nevidă nu dovedește, prin ea însăși, că un grafic este corect.

Urmați [ghidul R în limba engleză](3-Data-Visualization/R/README.md) într-un mediu R
real. Rezultatele Python și imaginile istorice nu validează codul R. Rulați
exemplele fără instalare folosind `Rscript --vanilla`, apoi inspectați graficele generate.

Validați exemplele SQL pe baza unor seturi locale noi de date și a bazei de date aeroportuare furnizate,
inclusiv numărul așteptat de înregistrări după îmbinare. Exercițiile cu foi de calcul necesită o aplicație
reală pentru foi de calcul sau un motor de calcul compatibil; integritatea arhivei ZIP nu
dovedește că formulele sau graficele sunt corecte. Nu activați macrocomenzile registrului de lucru doar
pentru a inspecta o lecție despre formule. Pentru analizele cu răspunsuri deschise, urmați baremul fiecărei
teme, în loc să impuneți concluzii identice cursanților.

### Recalcularea și redarea foilor de calcul

Verificarea reproductibilă a foilor de calcul necesită LibreOffice Calc și instrumentele
Poppler (`pdftotext` instalate `pdftoppm`). Folosește copii de lucru temporare ale
registrului financiar din lecția 6 și ale registrului despre comunicare din lecția 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Programul elimină rezultatele memorate în cache pentru formule, solicită recalcularea în Calc și verifică
calculele profitului brut și ale mediei. Modifică valorile de intrare în copii separate
pentru a verifica actualizarea formulelor și a seriilor de date ale graficelor. De asemenea, redă graficele
despre comunicare în PDF și PNG și verifică etichetele așteptate ale graficelor.
Rapoartele și registrele de lucru temporare sunt plasate în
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; hashurile registrelor de lucru sursă
trebuie să rămână neschimbate.

Dacă lipsește un motor, se returnează codul de ieșire 2, iar starea este **blocat**, , nu reușit. O
validare Calc în mod fără interfață confirmă calculul și redarea compatibile, nu comportamentul interfeței
Microsoft Excel. Înregistrați separat o parcurgere în Excel pentru introducerea formulelor,
modificarea datelor graficului și observarea valorilor și etichetelor rezultate.

### Cosmos DB pentru NoSQL

Profilul Cosmos opțional este separat de mediul Python local:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Aceste teste unitare verifică datele de test, restricțiile pentru endpointuri, responsabilitatea pentru curățare și
gestionarea erorilor fără a se conecta la un serviciu. Ele nu dovedesc că un
emulator sau un cont Azure funcționează.

Pentru un emulator local existent, setați `COSMOS_KEY` în mod privat și acordați încredere certificatului său prin
dacă este necesar. Nu dezactivați verificarea `COSMOS_CA_BUNDLE` TLS. Endpointul implicit este
. `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Testarea Azure live necesită, în plus, un cont dedicat autorizat explicit, o
`dsbeg-validate-*` bază de date `dsbeg-validation-*` și `Persons` containere cu cheia de partiție
`Tweets` și `/id`. Provisonați-le prin API-urile
de gestionare, folosiți permisiuni minime, cu domeniu restrâns, pentru planul de date și setați `COSMOS_ENDPOINT`
în mod privat către endpointul HTTPS al acelui cont. Înlocuiți substituenții de mai jos
cu abonamentul de testare și baza de date verificate:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Programul verifică șase persoane, patru persoane sub 40 de ani, zece tweeturi și șase
potriviri Microsoft care țin cont de diferența dintre majuscule și minuscule. Solicită HTTP 409 pentru un element duplicat
și HTTP 400 pentru o interogare incorectă și verifică dacă fișierele cu date de test
nu s-au modificat. Rapoartele exclud acreditările și textul brut al erorilor furnizorului.

Ajutorul cloud nu provisionează și nu șterge contul și baza de date de test/pregătite:
responsabilul autorizat al grupului de resurse trebuie să elimine acele resurse de test și să verifice
curățarea, chiar și în caz de eșec. Calea pentru emulatorul local elimină numai propria
bază de date temporară. Dependențele lipsă sau indicatorii de înscriere voluntară sunt **blocate**, , nu
reușite. Dovezile pentru SDK-ul NoSQL live nu constituie dovezi pentru interfața emulatorului.

## Chestionare, site și PDF în limba engleză

Instalați dependențele rădăcinii și ale chestionarelor din fișierele lor de blocare respective:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Folosiți comenzile de validare în limba engleză enumerate în rădăcină `package.json` pentru verificările catalogului, ale linkurilor locale și ale browserului. Rulați verificările de lint
și compilare ale lecției 13/și verificările comportamentale ale grafului
în directoarele de pornire și de soluție. Un proiect de pornire fără muchii/înainte de finalizarea exercițiului este intenționat; nu este intenționată o soluție de referință care atribuie
o muchie caracterului greșit.
Pentru modificările Markdown, rulați:

Verificarea calității folosește inventarul în limba engleză și include și fișierul rădăcină

```console
npm run test:markdown
npm run validate:markdown
```

. Verifică structura titlurilor, blocurile de cod etichetate și închise,
`AGENTS.md`coloanele tabelelor, spațierea necesară pentru blocuri lizibile, linkurile goale și țintele
locale,
ancorele. Blocurile de traducere generate sunt excluse fără a deplasa/numerele de linie raportate pentru sursă. Este în continuare necesară verificarea umană a
sensului explicațiilor, a unei descrieri accesibile a graficului sau a unei
afirmații științifice; un instrument de lint nu poate stabili exactitatea faptică.
Suita de teste introductive Python execută și cele trei exemple verificate

în mod
independent și le verifică calculele și `study_guide.md` comportamentul pentru intrări goale. Nu execută comenzi shell arbitrare copiate din Markdown.
Acceptarea în browser include primul și ultimul chestionar în engleză, ID-uri invalide,

punctajul
și finalizarea, reîncărcarea directă și baza de implementare documentată. Verificările site-ului/includ navigarea și imagini locale reprezentative. Păstrați comportamentul în alte limbi
fără a modifica conținutul generat pentru acestea.
Acceptarea PDF-ului trebuie să verifice toate cele 20 de capitole, texte și imagini

reprezentative, precum și destinațiile linkurilor, nu doar o
semnătură. Linkurile dintr-un PDF distribuit `%PDF-` nu trebuie să dezvăluie calea locală către copia de lucru a dezvoltatorului. PDF-urile generate și versiunile de test izolate
nu sunt modificări ale sursei; nu le comiteți. Fișierul urmărit existent
este o excepție intenționată: regenerați-l din sursa finală
`quiz-app/dist` cu
, nu copiați niciodată un pachet din altă ramură. `npm --prefix quiz-app run build`Verificare live Azure Machine Learning

## Rulați

testele offline ale lecției 19 [înainte de a solicita o sarcină cloud. Acestea construiesc entități SDK reale fără acces la rețea](5-Data-Science-In-Cloud/19-Azure/README.md)
și validează schema sursei, împărțirea deterministă și datele de evaluare.
Acestea
nu **dovedesc permisiunile Azure, antrenarea, înregistrarea modelului sau inferența.** Pentru acceptarea live, alegeți explicit abonamentul, spațiul de lucru,

grupul/de resurse și regiunea, apoi verificați permisiunile, cota, disponibilitatea SKU-ului și bugetul.
Folosiți o rulare de test unică, etichetată; zero noduri de antrenare minime, unul maxim;
încercări AutoML și durată de execuție limitate; inferență HTTPS autentificată, opțională și de scurtă durată.
Nu reutilizați niciodată endpointul altcuiva și nu slăbiți politicile organizației pentru a face un
test să treacă.
Înregistrați hashurile sursei și ale elementelor derivate, datele,

modelul,/versiunile mediului, ID-urile sarcinilor părinte/și ale sarcinilor/copil, indicatorii de evaluare finiți, structura răspunsului de evaluare și comportamentul așteptat pentru
intrările incorecte. Predicțiile nu sunt etichete garantate și nici sfaturi clinice. Testați
separat fluxul actual din Studio față de orchestrarea SDK.
Adaptorul de evaluare al lecției rulează într-un mediu la distanță verificat și versionat,

nu în mediul SDK local. Verificați atât predicțiile valide, cât și o solicitare incorectă
către adaptorul efectiv implementat. Răspunsul de respingere așteptat este HTTP 400
sau HTTP 424, cu antetul de eroare al modelului indicând 400/422,
sau 422. O eroare de autentificare, o excepție de analizare sintactică a SDK-ului ori HTTP 404 după/eliminare nu constituie dovada că contractul de intrare funcționează. Capturați răspunsul înainte de curățare și înregistrați
hashul exact al sursei de evaluare, pentru ca o remediere locală ulterioară să nu fie confundată cu o validare live reușită.
Anulați sarcinile neterminate, eliminați numai resursele de test autorizate
și verificați curățarea. Stocarea, imaginile și jurnalele pot continua să genereze costuri după oprirea

resurselor de calcul. Ștergeți un întreg grup de resurse numai dacă a fost dedicat explicit acestei
rulări și dacă ștergerea sa a fost aprobată. O țintă de cheltuieli nu reprezintă un plafon de facturare Azure
.
Automatizarea cererilor de integrare
Fluxul de lucru pentru curriculumul în limba engleză rulează pentru modificările lecțiilor în engleză, ale datelor

## auxiliare, exemplelor, codului de livrare și propriilor verificări. Căile doar pentru traduceri sunt

excluse, iar catalogul de chestionare în engleză redactat aici este inclus explicit.
Fluxul de lucru verifică Markdown și linkurile locale, chestionarele, comportamentul browserului, interacțiunile
grafului, livrarea PDF, exemplele Python și notebookurile cu nuclee noi. Sarcini separate

testează R și contractele SDK Azure offline. Sarcina SDK instalează și
verifică profilurile ML și Cosmos separate și rulează testele cu datele de test Cosmos și
cele de izolare fără autentificare. O singură sarcină Linux cu versiunile blocate pentru
Python 3.13
instalează motorul real pentru foi de calcul și păstrează dovezile recalculării și/redării, inclusiv rapoartele execuțiilor eșuate.
Testele contractuale ale fluxului de lucru și actionlint cu sume de control fixate verifică automatizarea
în sine. Acțiunile folosesc revizii imuabile, checkout nu persistă acreditări,

iar permisiunile cererilor de integrare sunt doar pentru citire. Rulările obișnuite ale cererilor de integrare nu primesc acreditări Azure
și nu creează resurse cloud cu plată. Azure live și parcurgerile autentificate
ale portalului rămân verificări de acceptare autorizate separat.
Dovezi de finalizare
Înregistrați versiunile interpretorului,

## Node,

R,/browserului,/SDK-ului, comenzile exacte, rezultatele,/verificările relevante și impedimentele rămase în cererea de integrare sau în raportul de validare./Nu comiteți acreditări, URL-uri private de pachete, configurări specifice abonamentului,
rezultate inutile ale notebookurilor executate sau seturi de date generate,
modele generate.
Toate cele 20 de lecții trebuie să aibă un rezultat al exercițiului verificat și o stare de validare explicită./Verificările indisponibile pentru R, foi de calcul, Studio sau cloud live rămân impedimente vizibile

pentru orice afirmație că întregul curs „funcționează complet”, chiar și atunci când CI local trece.
Înregistrați versiunile interpretorului, Node, R, browserului și SDK-ului, comenzile exacte, rezultatele și verificările relevante.
Impedimentele rămase pentru verificările indisponibile trebuie menționate explicit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->