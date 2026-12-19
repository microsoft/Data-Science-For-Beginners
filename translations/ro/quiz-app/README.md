# Chestionare

Aceste chestionare sunt chestionarele de dinaintea și de după prelegere pentru programa de știința datelor de la https://aka.ms/datascience-beginners

## Adăugarea unui set de chestionare tradus

Adăugați o traducere a unui test creând structuri de test corespunzătoare în `src/assets/translations` dosare. Testele canonice se află în `src/assets/translations/en`. Testele sunt împărțite în mai multe grupuri. Asigurați-vă că numerotarea corespunde secțiunii corecte a testului. În acest curriculum sunt în total 40 de teste, numerotarea începând de la 0.

După ce editați traducerile, editați fișierul index.js din dosarul traducerii pentru a importa toate fișierele, respectând convențiile din `en`.

Editați `index.js` fișierul în `src/assets/translations` pentru a importa noile fișiere traduse.

Apoi, editați meniul derulant din `App.vue` în această aplicație pentru a adăuga limba dvs. Potriviți abrevierea localizată cu numele dosarului pentru limba dvs.

În cele din urmă, editați toate linkurile către chestionare din lecțiile traduse, dacă există, pentru a include această localizare ca parametru de interogare: de exemplu, `?loc=fr`.



## Configurarea proiectului

Utilizați Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), sau 26+ și npm.
Verificările de livrare partajate au fost rulate cu Node.js 22.24.0.
Rulați aceste comenzi din `quiz-app`:

```sh
npm ci
```

### Compilare și reîncărcare la cald pentru dezvoltare

```sh
npm run serve
```

Deschide adresa afișată de Vite, de obicei `http://localhost:5173`.

### Compilare și minimizare pentru producție

```sh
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

Testele validează toate cele 40 de ID-uri ale chestionarelor în engleză și cheile de răspuns, precum și comportamentul fiecărei întrebări la
răspuns greșit/reîncercare/finalizare, recuperarea ID-urilor invalide, selectarea limbii,
Întrebările avansează în funcție de
datele fiecărui chestionar, nu de un număr de întrebări prestabilit. La finalizare, butoanele pentru răspunsuri sunt ascunse.

### Personalizarea configurației

Aplicația folosește Vue 3, Vue Router 4, vue-i18n 11 și Vite. Consultați
[referința de configurare Vite](https://vite.dev/config/). Vue CLI și Babel nu mai sunt
necesare. Datele chestionarelor rămân în `src/assets/translations`; sunt afișate
ca text simplu, nu sunt compilate ca șabloane de mesaje vue-i18n.

Baza publică implicită este `/`.
`npm run build -- --base=/quizzes/` (sau `npm run serve -- --base=/quizzes/`
pentru dezvoltarea locală). Istoricul routerului și URL-urile resurselor folosesc aceeași bază.
Configurează gazda să servească `index.html` pentru rutele de istoric, precum `/quiz/0`;
în cazul unei implementări într-o subcale, limitează și acel fallback la subcale.
`public/staticwebapp.config.json` oferă fallback-ul de istoric pentru implementarea la rădăcină în Azure Static
Web Apps; resursele sunt excluse, astfel încât fișierele lipsă returnează 404.
Pentru o implementare într-o subcale, schimbă fallback-ul gazdei în `/quizzes/index.html`.
Depreciata `routes.json` configurație nu este utilizată.
Implementează `dist`, nu folderul sursă. Fișierele urmărite `dist` sunt regenerate
cu `npm run build`; reconstruiește după modificările dependențelor sau ale sursei.

`?loc=en`, `?loc=es`, iar traducerea parțială existentă `?loc=fr` rămâne
acceptată. Parametrii de limbă necunoscuți sau repetați revin la engleză.
Linkurile către pagina principală și chestionar păstrează limba selectată.
ID-urile de chestionar invalide afișează un link de recuperare în locul unui card de chestionar gol.

Din rădăcina depozitului, `npm run test:browser` construiește copii izolate de producție
copii pentru `/` și `/quizzes/`, testează încărcările directe și reîncărcările în Chromium, apoi
verifică bara laterală Docsify și imaginile locale. Elimină copiile de compilare și
oprește serverul local chiar și în caz de eșec; nu înlocuiește niciodată fișierele urmărite `dist` fișiere.
Partea Docsify necesită acces la resursele CDN cu versiuni fixate în `index.html`.

Credite: Mulțumiri autorilor versiunii originale a acestei aplicații de chestionare: https://github.com/arpan45/simple-quiz-vue

## Implementarea pe Azure

programa și testele locale nu necesită o
resursă cloud plătită. Verificați mai întâi planul selectat, permisiunile și costurile.

Urmați [ghidul actual de pornire rapidă pentru Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
pentru a conecta un depozit pe care îl controlați. Folosiți aceste setări de compilare pentru această aplicație:

| Setare | Valoare |
| --- | --- |
| Locația aplicației | `quiz-app` |
| Locația API-ului | Lăsați necompletat; această aplicație de chestionare nu are API |
| Locația de ieșire | `dist` |
| Comanda de compilare | `npm run build` |

Examinați fluxul de lucru generat pentru implementarea dvs., în loc să copiați un vechi
șablon de flux de lucru. Păstrați acreditările de implementare în secretele GitHub Actions și nu le includeți niciodată
în fișierele sursă sau în rezultatele notebookurilor. Folosiți versiunea Node.js acceptată, descrisă
mai sus, și instalați dependențele cu `npm ci`.

Procesul de compilare copiază `public/staticwebapp.config.json` în `dist`. Consultați versiunea actuală a
[referinței de configurare](https://learn.microsoft.com/azure/static-web-apps/configuration)
pentru fallback-ul de navigare și implementările pe subcăi. După implementare, deschideți și
reîncărcați o adresă URL directă a unui chestionar, precum `/quiz/0?loc=en`; confirmați că adresele URL ale resurselor lipsă
returnează 404, nu pagina HTML de intrare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->