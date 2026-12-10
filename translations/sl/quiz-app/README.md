# Kvizi

Ti kvizi so kvizi pred predavanjem in po njem za učni načrt podatkovne znanosti na https://aka.ms/datascience-beginners
## Dodajanje prevedenega nabora kvizov

Prevod kvizov dodajte tako, da ustvarite enako strukturo kvizov v mapah `assets/translations` . Kanonični kvizi so v `assets/translations/en`. Kvizi so razdeljeni v več skupin. Številčenje uskladite z ustreznim razdelkom kvizov. V tem učnem načrtu je skupaj 40 kvizov, pri čemer se štetje začne z 0.

Po urejanju prevodov uredite datoteko index.js v mapi s prevodi in uvozite vse datoteke po vzoru iz `en`.

Uredite datoteko `index.js` v `assets/translations` in uvozite nove prevedene datoteke.

Nato uredite spustni seznam v `App.vue` v tej aplikaciji in dodajte svoj jezik. Lokalizirano kratico uskladite z imenom mape za svoj jezik.

Nazadnje uredite vse povezave do kvizov v prevedenih lekcijah, če obstajajo, tako da kot parameter poizvedbe vključijo to lokalizacijo: `?loc=fr` na primer.



## Nastavitev projekta

Uporabite Node.js 22.13.0+ (22.x), 24+ (24.x), ali različico 26+ in npm.
Te ukaze zaženite iz `quiz-app`:

```sh
npm ci
```

### Prevede in ponovno naloži ob spremembah za razvoj

```
npm run serve
```

### Prevede in pomanjša za produkcijo

```
npm run build
```

### Preveri datoteke

```sh
npm run lint
```

Za samodejne popravke zaženite `npm run lint -- --fix`.

### Zažene regresijske teste

```sh
npm test
npm audit
```

Testi pokrivajo usmerjanje kvizov, izbiro jezika, povratne informacije o odgovorih in dokončanje.

### Prilagoditev konfiguracije

Aplikacija uporablja Vue 3, Vue Router 4, vue-i18n 11 in Vite. Oglejte si
[referenco za konfiguracijo Vite](https://vite.dev/config/). Vue CLI in Babel
nista več potrebna. Podatki kvizov so še vedno shranjeni v `src/assets/translations`; prikazani so
kot navadno besedilo in ne kot prevedene predloge sporočil vue-i18n.

Privzeta javna osnovna pot je `/`. Za uvajanje v podpot zaženite
`npm run build -- --base=/quizzes/` (ali `npm run serve -- --base=/quizzes/`
za lokalni razvoj). Zgodovina usmerjevalnika in URL-ji sredstev uporabljajo isto osnovno pot.
Gostitelja konfigurirajte tako, da za poti zgodovine, kot je `index.html` streže `/quiz/0`;
; pri uvajanju v podpot omejite to nadomestno pot tudi na podpot.
Obstoječa datoteka `public/routes.json` in ikona favicon se nespremenjeni kopirata v `dist` .
Uvedite `dist`, ne izvorne mape. Sledene datoteke `dist` se znova ustvarijo
z `npm run build`; po spremembah odvisnosti ali izvorne kode jih znova zgradite.

`?loc=en`, `?loc=es`, podprt pa je tudi obstoječi delni `?loc=fr` prevod.
Neznani ali ponovljeni parametri jezika preklopijo na angleščino.
Povezave na začetno stran in kvize ohranijo izbrani jezik.

Zahvala: hvala avtorjem izvirne različice te aplikacije za kvize: https://github.com/arpan45/simple-quiz-vue

## Uvajanje v Azure

Tukaj je vodnik po korakih za začetek:

1. Ustvarite razcep GitHubovega repozitorija
Poskrbite, da bo koda vaše statične spletne aplikacije v vašem GitHubovem repozitoriju. Ustvarite razcep tega repozitorija.

2. Ustvarite statično spletno aplikacijo Azure
- Ustvarite [račun Azure](http://azure.microsoft.com)
- Pojdite na [portal Azure](https://portal.azure.com) 
- Kliknite »Create a resource« in poiščite »Static Web App«.
- Kliknite »Create«.

3. Konfigurirajte statično spletno aplikacijo
- Osnove: Naročnina: izberite svojo naročnino Azure.
- Skupina virov: ustvarite novo skupino virov ali uporabite obstoječo.
- Ime: vnesite ime za svojo statično spletno aplikacijo.
- Regija: izberite regijo, ki je najbližje vašim uporabnikom.

- #### Podrobnosti o uvajanju:
- Vir: izberite »GitHub«.
- Račun GitHub: pooblastite Azure za dostop do svojega računa GitHub.
- Organizacija: izberite svojo organizacijo GitHub.
- Repozitorij: izberite repozitorij, ki vsebuje vašo statično spletno aplikacijo.
- Veja: izberite vejo, iz katere želite uvajati.

- #### Podrobnosti gradnje:
- Prednastavitve gradnje: izberite ogrodje, s katerim je izdelana vaša aplikacija (npr. React, Angular, Vue itd.).
- Lokacija aplikacije: določite mapo, ki vsebuje kodo aplikacije (npr. / če je v korenski mapi).
- Lokacija API-ja: če imate API, določite njegovo lokacijo (neobvezno).
- Lokacija izhoda: določite mapo, v katero se ustvari izhod gradnje (npr. build ali dist).

4. Pregled in ustvarjanje
Preglejte nastavitve in kliknite »Create«. Azure bo nastavil potrebne vire in v vašem repozitoriju ustvaril potek dela GitHub Actions.

5. Potek dela GitHub Actions
Azure bo v vašem repozitoriju samodejno ustvaril datoteko poteka dela GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Ta potek dela bo poskrbel za gradnjo in uvajanje.

6. Spremljanje uvajanja
V svojem GitHubovem repozitoriju odprite zavihek »Actions«.
Prikazati bi se moral potek dela, ki se izvaja. Ta potek dela bo zgradil vašo statično spletno aplikacijo in jo uvedel v Azure.
Ko se potek dela konča, bo vaša aplikacija na voljo na navedenem naslovu URL Azure.

### Primer datoteke poteka dela

Tukaj je primer, kako bi lahko bila videti datoteka poteka dela GitHub Actions:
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

### Dodatni viri
- [Dokumentacija za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentacija za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->