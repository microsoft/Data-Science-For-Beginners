# Kvizovi

Ovi su kvizovi kvizovi prije i nakon predavanja za nastavni plan i program iz znanosti o podacima na https://aka.ms/datascience-beginners
## Dodavanje prevedenog skupa kvizova

Dodajte prijevod kviza stvaranjem odgovarajućih struktura kvizova u mapama `assets/translations`. Kanonski kvizovi nalaze se u `assets/translations/en`. Kvizovi su podijeljeni u nekoliko skupina. Pazite da numeracija odgovara odgovarajućem odjeljku kviza. U ovom nastavnom planu i programu ukupno je 40 kvizova, a brojanje počinje od 0.

Nakon uređivanja prijevoda uredite datoteku index.js u mapi prijevoda kako biste uvezli sve datoteke prema konvencijama u `en`.

Uredite datoteku `index.js` u `assets/translations` kako biste uvezli nove prevedene datoteke.

Zatim uredite padajući izbornik u `App.vue` u ovoj aplikaciji kako biste dodali svoj jezik. Lokaliziranu kraticu uskladite s nazivom mape za svoj jezik.

Naposljetku uredite sve poveznice na kvizove u prevedenim lekcijama, ako postoje, tako da kao parametar upita uključuju ovu lokalizaciju, primjerice: `?loc=fr`.



## Postavljanje projekta

Koristite Node.js 22.13.0+ (22.x), 24+ (24.x) ili 26+ i npm.
Pokrenite ove naredbe iz `quiz-app`:

```sh
npm ci
```

### Kompiliranje i vruće ponovno učitavanje za razvoj

```
npm run serve
```

### Kompiliranje i minimiziranje za produkciju

```
npm run build
```

### Provjera datoteka

```sh
npm run lint
```

Za automatske popravke pokrenite `npm run lint -- --fix`.

### Pokretanje regresijskih testova

```sh
npm test
npm audit
```

Testovi obuhvaćaju usmjeravanje kvizova, odabir lokalizacije, povratne informacije o odgovorima i dovršetak.

### Prilagodba konfiguracije

Aplikacija koristi Vue 3, Vue Router 4, vue-i18n 11 i Vite. Pogledajte
[referencu za konfiguraciju Vitea](https://vite.dev/config/). Vue CLI i Babel više
nisu potrebni. Podaci kvizova i dalje se nalaze u `src/assets/translations`; prikazuju se
kao običan tekst, a ne kompiliraju se kao predlošci poruka vue-i18n.

Zadana javna osnovna putanja je `/`. Za implementaciju na podputanji pokrenite
`npm run build -- --base=/quizzes/` (ili `npm run serve -- --base=/quizzes/`
za lokalni razvoj). Povijest usmjerivača i URL-ovi resursa koriste tu istu osnovnu putanju.
Konfigurirajte poslužitelj tako da poslužuje `index.html` za rute povijesti kao što je `/quiz/0`;
za implementaciju na podputanji ograničite i tu rezervnu rutu na podputanju.
Postojeće `public/routes.json` i favicon kopiraju se u `dist` bez izmjena.
Implementirajte `dist`, a ne izvornu mapu. Verzije datoteka `dist` koje se prate ponovno se generiraju
pomoću `npm run build`; ponovite izgradnju nakon promjena ovisnosti ili izvornog koda.

Podržani su `?loc=en`, `?loc=es` i postojeći djelomični prijevod `?loc=fr`.
Nepoznati ili ponovljeni parametri lokalizacije vraćaju se na engleski.
Poveznice na početnu stranicu i kvizove zadržavaju odabranu lokalizaciju.

Zahvale: Hvala autorima izvorne verzije ove aplikacije za kvizove: https://github.com/arpan45/simple-quiz-vue

## Implementacija na Azureu

Evo vodiča korak po korak koji će vam pomoći da započnete:

1. Forkajte GitHubov repozitorij
Provjerite nalazi li se kod vaše statične web-aplikacije u vašem GitHubovu repozitoriju. Forkajte ovaj repozitorij.

2. Stvorite statičnu web-aplikaciju na Azureu
- Stvorite [Azure račun](http://azure.microsoft.com)
- Idite na [portal Azure](https://portal.azure.com) 
- Kliknite „Create a resource” i potražite „Static Web App”.
- Kliknite „Create”.

3. Konfigurirajte statičnu web-aplikaciju
- Osnovno: Pretplata: Odaberite svoju pretplatu na Azure.
- Grupa resursa: Stvorite novu grupu resursa ili upotrijebite postojeću.
- Naziv: Unesite naziv svoje statične web-aplikacije.
- Regija: Odaberite regiju najbližu svojim korisnicima.

- #### Pojedinosti o implementaciji:
- Izvor: Odaberite „GitHub”.
- GitHub račun: Ovlastite Azure da pristupi vašem GitHub računu.
- Organizacija: Odaberite svoju GitHubovu organizaciju.
- Repozitorij: Odaberite repozitorij koji sadrži vašu statičnu web-aplikaciju.
- Grana: Odaberite granu iz koje želite implementirati.

- #### Pojedinosti o izgradnji:
- Unaprijed postavljene postavke izgradnje: Odaberite okvir s kojim je izrađena vaša aplikacija (npr. React, Angular, Vue itd.).
- Lokacija aplikacije: Navedite mapu koja sadrži kod vaše aplikacije (npr. / ako se nalazi u korijenskoj mapi).
- Lokacija API-ja: Ako imate API, navedite njegovu lokaciju (neobavezno).
- Lokacija izlaza: Navedite mapu u kojoj se generira izlaz izgradnje (npr. build ili dist).

4. Pregledajte i stvorite
Pregledajte postavke i kliknite „Create”. Azure će postaviti potrebne resurse i stvoriti tijek rada GitHub Actions u vašem repozitoriju.

5. Tijek rada GitHub Actions
Azure će automatski stvoriti datoteku tijeka rada GitHub Actions u vašem repozitoriju (.github/workflows/azure-static-web-apps-<name>.yml). Taj će tijek rada upravljati postupkom izgradnje i implementacije.

6. Pratite implementaciju
Otvorite karticu „Actions” u svojem GitHubovu repozitoriju.
Trebali biste vidjeti pokrenuti tijek rada. Taj će tijek rada izgraditi i implementirati vašu statičnu web-aplikaciju na Azureu.
Kad se tijek rada dovrši, vaša će aplikacija biti dostupna na navedenom URL-u Azurea.

### Primjer datoteke tijeka rada

Evo primjera kako bi mogla izgledati datoteka tijeka rada GitHub Actions:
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

### Dodatni resursi
- [Dokumentacija za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentacija za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->