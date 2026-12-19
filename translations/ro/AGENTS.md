# AGENTS.md

## Prezentare generală a proiectului

Data Science for Beginners este un curriculum cuprinzător de 10 săptămâni și 20 de lecții, creat de Microsoft Azure Cloud Advocates. Depozitul este o resursă educațională care predă conceptele fundamentale ale științei datelor prin lecții bazate pe proiecte, inclusiv notebookuri Jupyter, chestionare interactive și teme practice.

Folosiți [study_guide.md](study_guide.md) pentru parcursul cursantului,
[INSTALLATION.md](INSTALLATION.md) pentru mediile acceptate,
[VALIDATION.md](VALIDATION.md) pentru verificările de acceptare și
[CHANGELOG.md](CHANGELOG.md) pentru istoricul actualizărilor în limba engleză.

**Tehnologii principale:**

- **Notebookuri Jupyter**: Principalul mediu de învățare, care folosește Python 3
- **Biblioteci Python**: pandas, numpy, matplotlib pentru analiza și vizualizarea datelor
- **Vue.js 3 și Vite**: Aplicație de chestionare (folderul quiz-app)
- **Docsify**: Găzduirea locală a documentației; resursele CDN necesită în continuare acces la rețea
- **Node.js/npm**: Gestionarea pachetelor pentru componentele JavaScript
- **Markdown**: Întregul conținut al lecțiilor și documentația
- **R și SQL**: Exemple R separate și exerciții locale cu date relaționale
- **Azure Machine Learning SDK v2**: Învățare automată clasică pe date tabelare; sunt necesare un mediu Python separat și validarea serviciului live

**Arhitectură:**

- Depozit educațional multilingv cu numeroase traduceri
- Structurat în module de lecții (de la 1-Introduction la 6-Data-Science-In-Wild)
- Fiecare lecție include README, notebookuri, teme și chestionare
- Aplicație Vue.js independentă de chestionare pentru evaluări înainte/după lecție
- GitHub Codespaces poate fi folosit după configurarea documentată; nu există o configurație Dev Container inclusă în depozit

## Domeniu și siguranță

Pentru lucrul la curriculumul în limba engleză, modificați sursele redactate, nu
traducerile generate. `scripts/english-manifest.json` definește inventarul surselor.
Acesta include `quiz-app/src/assets/translations/en` ca excepție explicită de la
excluderea directoarelor de traduceri.

- Păstrați toate celelalte directoare de traduceri, notebookurile localizate și blocurile generate
  CO-OP TRANSLATOR din documentele rădăcină.
- Păstrați ordinea celor 20 de lecții, identificatorii chestionarelor și elementele TODO intenționate pentru cursanți.
  Nu transformați un exercițiu într-o soluție completă pentru a obține un test trecut.
- Păstrați Azure Machine Learning clasic în lecțiile 18-19. Curriculumurile conexe Foundry sau
  de AI generativă sunt extensii opționale, nu platforme înlocuitoare.
- Nu includeți în commituri credențiale, configurații specifice contului, seturi de date generate de teste,
  modele descărcate sau rezultate ale notebookurilor executate.
- Folosiți numai resurse Azure autorizate în mod explicit. Alegeți contul,
  abonamentul, regiunea și responsabilii resurselor înaintea unui test live; nu
  slăbiți autentificarea, politicile sau setările resurselor partajate pentru a trece testul.

## Comenzi de configurare

### Configurarea depozitului

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Configurarea mediului Python

Profilul local de instruire acceptă Python 3.12 și 3.13. CI verifică și
versiunea de referință exactă CPython 3.13.5; aceasta este o țintă mai veche pentru reproductibilitate, nu o
recomandare de a evita actualizările ulterioare de securitate. Nu amestecați profilurile de dependențe locale și Azure
ML.

În PowerShell, un mediu poate fi folosit fără modificarea politicii de activare:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Pentru alte shelluri, urmați instrucțiunile de activare din `INSTALLATION.md`.
Comenzile de mai jos presupun că mediul dorit este activ; în caz contrar, folosiți
calea completă către interpretorul său. Considerați `requirements.in` drept specificația
dependențelor directe și `requirements.txt` drept profilul cu dependențe rezolvate. Testați modificările
dependențelor în loc să înlocuiți versiunile fixate cu instalări `latest` fără limite de versiune.

### Configurarea aplicației de chestionare

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Folosiți o versiune Node.js care respectă câmpul `engines` al proiectului. Adresa URL
de dezvoltare Vite este de obicei `http://localhost:5173`; folosiți adresa afișată
de server dacă portul este ocupat.

### Server de documentație Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Configurarea proiectelor de vizualizare

Pentru proiecte de vizualizare precum meaningful-visualizations (lecția 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

Lecția 13 folosește în mod intenționat versiunea de compatibilitate Vue pentru componenta sa
de grafice existentă. Păstrați versiunile `vue` și `@vue/compat` aliniate și rulați testele de comportament
ale graficelor după modificarea dependențelor sau a componentei.

## Fluxul de dezvoltare

### Lucrul cu notebookuri Jupyter

1. Porniți Jupyter în rădăcina depozitului: `jupyter notebook`
2. Navigați la folderul lecției dorite
3. Deschideți fișierele `.ipynb` pentru a parcurge exercițiile
4. Respectați directorul de lucru declarat în notebook și căile către datele auxiliare
5. Majoritatea notebookurilor folosesc pandas, numpy și matplotlib - asigurați-vă că sunt instalate

### Structura lecției

Fiecare lecție conține de obicei:

- `README.md` - Conținutul principal al lecției, cu teorie și exemple
- `notebook.ipynb` - Exerciții practice în notebookuri Jupyter
- `assignment.ipynb` sau `assignment.md` - Teme practice
- `solution/` folder - Notebookuri și cod cu soluții
- `images/` folder - Materiale vizuale auxiliare

### Dezvoltarea aplicației de chestionare

- Aplicație Vue.js 3 cu reîncărcare automată Vite în timpul dezvoltării
- Chestionare stocate în `quiz-app/src/assets/translations/`
- Fiecare limbă are propriul folder de traduceri (en, fr, es etc.)
- Numerotarea chestionarelor începe de la 0 și ajunge la 39 (40 de chestionare în total)

### Adăugarea traducerilor

- Traducerile se află în folderul `translations/` din rădăcina depozitului
- Fiecare limbă reproduce structura completă a lecțiilor în limba engleză
- Configurația Co-op Translator inclusă în depozit se află în
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, nu într-un flux de lucru activ.
  Confirmați procesul de traducere al responsabililor înainte de a regenera conținutul.
- Modificările traducerilor sunt o sarcină separată: citiți pentru limba respectivă fișierul `AGENTS.md`
  și păstrați structura generată. Nu le includeți într-o
  actualizare exclusiv în limba engleză.

## Instrucțiuni de testare

### Testarea aplicației de chestionare

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Testarea notebookurilor

- Rulați `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` din rădăcina depozitului; directorul de ieșire trebuie să fie în afara copiei de lucru
- Mențineți actualizat inventarul resurselor în limba engleză din `scripts/python-assets.json` în permanență
- Păstrați elementele TODO intenționate pentru cursanți și excepțiile didactice declarate precis
- Verificați dacă fișierele de date sunt accesibile și rezultatele sunt generate corect
- Verificați dacă vizualizările sunt redate corect
- Rulați `python -m unittest discover -s scripts -p "test_*.py"` pentru exemple introductive și măsurile de protecție ale instrumentului de execuție
- Validați separat fluxurile R, foi de calcul, browser și Azure live; consultați `VALIDATION.md`
- Instrumentul local de execuție a notebookurilor raportează resursele din profiluri separate ca blocate, în loc
  să execute servicii cu plată. Succesul său obișnuit în domeniul local nu înseamnă
  trecerea întregului curs. Folosiți `--require-all` numai când toate profilurile necesare sunt
  disponibile.

### Testarea foilor de calcul și a bazelor de date

Rulați testele locale de regresie pentru instrumentele auxiliare de baze de date și foi de calcul din
rădăcina depozitului:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

A doua comandă necesită LibreOffice Calc și Poppler. Aceasta recalculează
copii temporare ale registrelor de calcul și redă graficele; motoarele lipsă sunt raportate ca blocate,
nu ca trecute. Fluxul de lucru în limba engleză execută această verificare într-un profil Linux și
păstrează dovezile rezultate. Parcurgerea interfeței Excel este o verificare separată.

Validarea Cosmos este opțională și separată de profilul Python local. Instrumentul său
auxiliar nu creează un cont Azure. Verificați mai întâi identitatea selectată și
ținta dedicată testului, folosiți accesul minim necesar și atribuiți explicit
responsabilitatea pentru curățare. Nu executați teste cloud cu plată sau fluxuri de autentificare în portal din
joburile obișnuite pentru pull requesturi.

Jobul SDK offline instalează și verifică atât profilul ML, cât și profilul Cosmos, apoi
rulează testele lor de contract și izolare fără autentificare. Servirea ML live
folosește adaptorul de evaluare al lecției într-un mediu la distanță revizuit și versionat;
profilul SDK local nu este acel mediu de execuție pentru servire. Înregistrați răspunsurile HTTP reale, valide și
malformate, înainte de curățare, nu doar excepțiile de pe partea clientului.

### Testarea documentației

Din rădăcina depozitului:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Aceste verificări folosesc inventarul în limba engleză, păstrează blocurile de traduceri generate
și verifică țintele și ancorele locale. Verificările Markdown acoperă și fișierul din rădăcină
`AGENTS.md`. Ele nu dovedesc că fiecare URL extern sau serviciu găzduit este
disponibil. Inspectați documentul redat pentru cursanți după modificări substanțiale
ale aspectului sau conținutului.

Folosiți `npm run test:browser` pentru fluxul real al site-ului/chestionarului, nu doar pentru o pagină goală
în browser. Lecția 13 are teste separate pentru grafice în browser. După caz,
folosiți `PUPPETEER_EXECUTABLE_PATH` sau
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` pentru a selecta un browser instalat și acceptat.
Păstrați sandboxul activat și opriți numai procesele create de test.

### Automatizarea pull requesturilor

`.github/workflows/english-curriculum-validation.yml` este principalul
flux de acceptare pentru mai multe medii de execuție. `.github/workflows/curriculum-build-validation.yml`
și `.github/workflows/codeql.yml` oferă verificări complementare de build/securitate.
Extindeți joburile existente acolo unde este practic, în loc să duplicați verificări costisitoare.

- Păstrați verificările obișnuite ale pull requesturilor reproductibile, fără privilegii și fără
  credențiale Azure sau creare de resurse cu plată.
- Fixați versiunile acțiunilor terților conform practicii existente în depozit.
  Nu executați codul unui pull request cu un token `pull_request_target`
  privilegiat.
- Încărcați informații utile de diagnosticare a erorilor fără credențiale sau detalii
  private de configurare. Un mediu de execuție omis sau blocat nu este unul validat cu succes.
- Adăugați teste de regresie direct relevante când corectați comportamentul. Raportați
  revizia, mediul și rezultatul comenzii efectiv testate.

### Verificări ale calității codului

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Recomandări privind stilul codului

### Python (Notebookuri Jupyter)

- Respectați recomandările de stil PEP 8 pentru codul Python
- Folosiți nume clare de variabile care explică datele analizate
- Includeți celule Markdown cu explicații înaintea celulelor de cod
- Mențineți fiecare celulă de cod concentrată pe un singur concept sau o singură operație
- Folosiți pandas pentru manipularea datelor și matplotlib pentru vizualizare
- Model obișnuit de import:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Respectați modelele de componente Vue.js 3 existente și bunele practici
- Configurația ESLint în `quiz-app/eslint.config.js`
- Folosiți componente Vue într-un singur fișier (fișiere .vue)
- Păstrați arhitectura bazată pe componente
- Rulați `npm run lint` înainte de a face commitul modificărilor

### Documentație Markdown

- Folosiți o ierarhie clară a titlurilor (# ## ### etc.)
- Includeți blocuri de cod cu specificarea limbajului
- Adăugați text alternativ pentru imagini
- Adăugați linkuri către lecțiile și resursele conexe
- Păstrați lungimea rândurilor rezonabilă pentru lizibilitate
- Definiți termenii tehnici noi, explicați de ce este important un exemplu și conectați-l
  la conceptul precedent. Preferați un limbaj clar și încurajator în locul promisiunilor
  de acuratețe sau rezultate garantate.
- În ghidurile noi de învățare, introduceți secțiunile înaintea listelor sau a codului. Dezvoltați
  exemplele de cod pornind de la o bază simplă, adăugând apoi o idee și apoi o operație
  reutilizabilă; explicați rezultatul și greșelile probabile.
- Păstrați ancorele utile ale titlurilor. Etichetați clar pseudocodul și materialele
  istorice și păstrați rândurile tabelelor aliniate cu definițiile coloanelor.
- Actualizați `study_guide.md` și `CHANGELOG.md` când o modificare afectează parcursul
  cursantului sau experiența de învățare acceptată.

### Organizarea fișierelor

- Conținutul lecțiilor în foldere numerotate (01-defining-data-science etc.)
- Soluțiile în subfoldere dedicate `solution/` anume
- Traducerile reproduc structura în limba engleză în folderul `translations/` corespunzător
- Păstrați fișierele de date în `data/` sau în foldere specifice lecțiilor

## Build și implementare

### Implementarea aplicației de chestionare

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Implementarea în Azure Static Web Apps

Aplicația quiz-app poate fi implementată în Azure Static Web Apps:

1. Creați o resursă Azure Static Web App
2. Conectați-o la depozitul GitHub
3. Configurați setările de build:
   - Locația aplicației: `quiz-app`
   - Locația rezultatelor: `dist`
4. Configurați separat fluxul de găzduire și verificați un link direct către aplicația implementată

Fluxurile de validare nu configurează ele însele găzduirea în producție.
Folosiți `public/staticwebapp.config.json`; varianta învechită `routes.json` nu este
configurația acceptată. Fișierul existent urmărit `quiz-app/dist` este o
excepție deliberată de la regula privind rezultatele generate: reconstruiți-l din modificările finale ale sursei,
nu copiați niciodată un pachet cu hash dintr-o altă ramură.

### Site-ul documentației

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Acest depozit nu include o configurație de container de dezvoltare
- Urmați `INSTALLATION.md` în mediul Codespaces disponibil
- Deschideți depozitul într-un Codespace prin interfața GitHub
- Instalați explicit dependențele Python și JavaScript cu versiuni fixate

## Recomandări pentru pull requesturi

### Înainte de trimitere

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Formatul titlului PR

- Folosiți titluri clare și descriptive
- Format: `[Component] Brief description`
- Exemple:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Verificări necesare

- Asigurați-vă că tot codul rulează fără erori
- Verificați că notebookurile de referință și celulele declarate de configurare a exercițiilor se execută;
  păstrați exercițiile intenționate și excepțiile didactice declarate precis
- Confirmați că aplicațiile Vue.js se compilează cu succes
- Verificați dacă linkurile din documentație funcționează
- Testați aplicația de chestionare dacă a fost modificată
- Verificați că traducerile/generate și nelegate de modificare rămân neschimbate
- Verificați separat testele relevante pentru R, baze de date, foi de calcul, browser și cloud;
  documentați verificările indisponibile în loc să susțineți că o execuție locală reușită
  dovedește că întregul curs funcționează

### Recomandări pentru contribuții

- Respectați stilul și modelele de cod existente
- Adăugați comentarii explicative pentru logica complexă
- Actualizați documentația relevantă
- Testați modificările în diferite module de lecții, dacă este cazul
- Consultați fișierul CONTRIBUTING.md

## Note suplimentare

### Biblioteci utilizate frecvent

- **pandas**: Manipularea și analiza datelor
- **numpy**: Calcul numeric
- **matplotlib**: Vizualizarea și reprezentarea grafică a datelor
- **seaborn**: Vizualizarea statistică a datelor (unele lecții)
- **scikit-learn**: Învățare automată (lecții avansate)

### Lucrul cu fișierele de date

- Fișiere de date aflate în `data/` dosar sau în directoarele specifice lecțiilor
- Majoritatea notebookurilor se așteaptă să găsească fișierele de date la căi relative
- Fișierele CSV sunt formatul principal pentru date
- Unele lecții folosesc JSON pentru exemple de date nerelaționale

### Suport multilingv

- Peste 40 de traduceri în diferite limbi, cu îndrumări despre Co-op Translator în depozit
- Fișierul YAML pentru Co-op Translator este un șablon/de referință în
  `.github/PULL_REQUEST_TEMPLATE/`; nu rulează din acel director
- Traducerile din `translations/` dosarul cu codurile de limbă
- Traducerile testelor din `quiz-app/src/assets/translations/`

### Opțiuni pentru mediul de dezvoltare

1. **Dezvoltare locală**: Instalați local Python, Jupyter și Node.js
2. **GitHub Codespaces**: Dezvoltare găzduită în browser, cu configurarea explicită a cursului
3. **Containere personalizate**: Medii gestionate de colaboratori; nu este furnizată nicio configurație Dev Container
4. **Alte platforme de găzduire a notebookurilor**: Medii opționale care necesită propriile verificări ale dependențelor și execuției

### Recomandări privind conținutul lecțiilor

- Fiecare lecție este autonomă, dar se bazează pe conceptele anterioare
- Testele de dinaintea lecțiilor verifică cunoștințele anterioare
- Testele de după lecții consolidează învățarea
- Temele oferă exerciții practice
- Notele ilustrate oferă rezumate vizuale

### Depanarea problemelor frecvente

**Probleme cu kernelul Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Eșecuri la instalarea npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Erori de import în notebookuri:**

- Verificați dacă toate bibliotecile necesare sunt instalate
- Folosiți Python 3.12 sau 3.13 pentru profilul local al cursului; Azure ML are un profil separat de dependențe
- Asigurați-vă că mediul virtual este activat

**Docsify nu se încarcă:**

- Verificați dacă serviți conținutul din rădăcina depozitului
- Verificați dacă `index.html` există
- Asigurați-vă că aveți accesul corespunzător la rețea (portul 3000)

### Considerații privind performanța

- Încărcarea seturilor mari de date în notebookuri poate dura
- Redarea vizualizărilor poate fi lentă pentru grafice complexe
- Serverul de dezvoltare Vue.js permite reîncărcarea la cald pentru iterații rapide
- Versiunile de producție sunt optimizate și minificate

### Note privind securitatea

- Nu includeți în commit date sensibile sau acreditări
- Preferați metoda documentată de autentificare Azure fără chei. Nu includeți
  identități de cont, acreditări, surse private de pachete sau șiruri de
  conexiune în exemple, capturi de ecran, rezultate ale notebookurilor sau rapoarte publice.
- Lecțiile legate de Azure pot necesita acreditări pentru un cont Azure
- Mențineți dependențele actualizate pentru a beneficia de remedierile de securitate

## Contribuția la traduceri

- Urmați procesul de traducere al responsabililor cu mentenanța; nu activați și nu modificați
  automatizarea traducerilor în cadrul unei actualizări exclusiv în limba engleză
- Sunt binevenite corecturile manuale pentru îmbunătățirea preciziei traducerilor
- Respectați structura existentă a dosarelor de traduceri
- Actualizați linkurile testelor pentru a include parametrul de limbă: `?loc=fr`
- Testați redarea corectă a lecțiilor traduse

## Resurse conexe

- Programa principală: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Centrul studenților: https://learn.microsoft.com/training/student-hub/
- Canal Discord dedicat: https://aka.ms/foundry/discord
- Alte programe Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Mentenanța proiectului

- Actualizări regulate pentru a menține conținutul actualizat
- Contribuțiile comunității sunt binevenite
- Problemele sunt urmărite pe GitHub
- PR-urile sunt analizate de responsabilii cu mentenanța programei
- Revizuiri și actualizări lunare ale conținutului

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->