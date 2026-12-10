# Chestionare

Aceste chestionare sunt chestionarele de dinaintea și de după prelegere pentru programa de știința datelor de la https://aka.ms/datascience-beginners
## Adăugarea unui set de chestionare tradus

Adăugați o traducere a chestionarelor creând structuri de chestionare corespunzătoare în dosarele `assets/translations`. Chestionarele canonice se află în `assets/translations/en`. Chestionarele sunt împărțite în mai multe grupuri. Asigurați-vă că numerotarea corespunde secțiunii potrivite a chestionarului. În această programă sunt în total 40 de chestionare, iar numerotarea începe de la 0.

După ce editați traducerile, editați fișierul index.js din dosarul traducerii pentru a importa toate fișierele, respectând convențiile din `en`.

Editați fișierul `index.js` din `assets/translations` pentru a importa fișierele traduse noi.

Apoi, editați meniul derulant din `App.vue` în această aplicație pentru a adăuga limba dvs. Potriviți abrevierea localizată cu numele dosarului pentru limba dvs.

În cele din urmă, editați toate linkurile către chestionare din lecțiile traduse, dacă există, pentru a include această localizare ca parametru de interogare: de exemplu, `?loc=fr`.



## Configurarea proiectului

Folosiți Node.js 22.13.0+ (22.x), 24+ (24.x) sau 26+ și npm.
Rulați aceste comenzi din `quiz-app`:

```sh
npm ci
```

### Compilare și reîncărcare la cald pentru dezvoltare

```
npm run serve
```

### Compilare și minimizare pentru producție

```
npm run build
```

### Verificarea fișierelor cu linterul

```sh
npm run lint
```

Pentru remedieri automate, rulați `npm run lint -- --fix`.

### Rularea testelor de regresie

```sh
npm test
npm audit
```

Testele acoperă rutarea chestionarelor, selectarea localizării, feedbackul la răspunsuri și finalizarea.

### Personalizarea configurației

Aplicația folosește Vue 3, Vue Router 4, vue-i18n 11 și Vite. Consultați
[referința de configurare Vite](https://vite.dev/config/). Vue CLI și Babel nu mai sunt
necesare. Datele chestionarelor rămân în `src/assets/translations`; sunt afișate
ca text simplu, nu sunt compilate ca șabloane de mesaje vue-i18n.

Baza publică implicită este `/`. Pentru o implementare într-o subcale, rulați
`npm run build -- --base=/quizzes/` (sau `npm run serve -- --base=/quizzes/`
pentru dezvoltare locală). Istoricul routerului și URL-urile resurselor folosesc aceeași bază.
Configurați gazda să servească `index.html` pentru rutele istorice precum `/quiz/0`;
pentru o implementare într-o subcale, limitați și acest fallback la subcale.
Fișierul `public/routes.json` existent și faviconul sunt copiate nemodificate în `dist`.
Implementați `dist`, nu dosarul sursă. Fișierele `dist` urmărite în sistemul de versiuni sunt regenerate
cu `npm run build`; reconstruiți după modificări ale dependențelor sau ale sursei.

`?loc=en`, `?loc=es` și traducerea parțială `?loc=fr` existentă rămân
acceptate. Parametrii de localizare necunoscuți sau repetați revin la engleză.
Linkurile către pagina principală și chestionare păstrează localizarea selectată.

Credite: Mulțumiri autorilor versiunii originale a acestei aplicații de chestionare: https://github.com/arpan45/simple-quiz-vue

## Implementarea pe Azure

Iată un ghid pas cu pas care vă va ajuta să începeți:

1. Creați un fork al unui depozit GitHub
Asigurați-vă că codul aplicației web statice se află în depozitul dvs. GitHub. Creați un fork al acestui depozit.

2. Creați o aplicație web statică Azure
- Creați un [cont Azure](http://azure.microsoft.com)
- Accesați [portalul Azure](https://portal.azure.com) 
- Faceți clic pe „Create a resource” și căutați „Static Web App”.
- Faceți clic pe „Create”.

3. Configurați aplicația web statică
- Elemente de bază: Abonament: Selectați abonamentul Azure.
- Grup de resurse: Creați un grup de resurse nou sau folosiți unul existent.
- Nume: Introduceți un nume pentru aplicația web statică.
- Regiune: Alegeți regiunea cea mai apropiată de utilizatorii dvs.

- #### Detalii de implementare:
- Sursă: Selectați „GitHub”.
- Cont GitHub: Autorizați Azure să vă acceseze contul GitHub.
- Organizație: Selectați organizația dvs. GitHub.
- Depozit: Alegeți depozitul care conține aplicația dvs. web statică.
- Ramură: Selectați ramura din care doriți să faceți implementarea.

- #### Detalii de compilare:
- Presetări de compilare: Alegeți frameworkul folosit pentru aplicație (de exemplu, React, Angular, Vue etc.).
- Locația aplicației: Specificați dosarul care conține codul aplicației (de exemplu, / dacă se află în rădăcină).
- Locația API-ului: Dacă aveți un API, specificați locația acestuia (opțional).
- Locația rezultatelor: Specificați dosarul în care sunt generate rezultatele compilării (de exemplu, build sau dist).

4. Verificați și creați
Verificați setările și faceți clic pe „Create”. Azure va configura resursele necesare și va crea un flux de lucru GitHub Actions în depozitul dvs.

5. Fluxul de lucru GitHub Actions
Azure va crea automat un fișier de flux de lucru GitHub Actions în depozitul dvs. (.github/workflows/azure-static-web-apps-<name>.yml). Acest flux de lucru va gestiona procesul de compilare și implementare.

6. Monitorizați implementarea
Accesați fila „Actions” din depozitul dvs. GitHub.
Ar trebui să vedeți un flux de lucru în execuție. Acesta va compila și implementa aplicația dvs. web statică pe Azure.
După finalizarea fluxului de lucru, aplicația dvs. va fi disponibilă la URL-ul Azure furnizat.

### Exemplu de fișier de flux de lucru

Iată un exemplu de cum ar putea arăta fișierul fluxului de lucru GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Resurse suplimentare
- [Documentația Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentația GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->