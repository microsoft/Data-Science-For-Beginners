# Viktorinos

Šios viktorinos yra duomenų mokslo mokymo programos paskaitų pradžios ir pabaigos viktorinos, pateikiamos adresu https://aka.ms/datascience-beginners
## Išversto viktorinų rinkinio pridėjimas

Pridėkite viktorinos vertimą, sukurdami atitinkamas viktorinų struktūras `assets/translations` aplankuose. Pagrindinės viktorinos yra `assets/translations/en`aplanke. Viktorinos suskirstytos į kelias grupes. Numeracija turi atitikti tinkamą viktorinų skyrių. Iš viso šią mokymo programą sudaro 40 viktorinų, numeruojamų nuo 0.

Baigę versti, vertimo aplanke redaguokite failą index.js, kad importuotumėte visus failus pagal konvencijas, aprašytas `en`.

Redaguokite `index.js` failą aplanke `assets/translations` ir importuokite naujus išverstus failus.

Tada redaguokite šios programos išskleidžiamąjį sąrašą faile `App.vue` ir įtraukite savo kalbą. Lokalizuota santrumpa turi sutapti su jūsų kalbos aplanko pavadinimu.

Galiausiai, jei išverstose pamokose yra viktorinų nuorodų, redaguokite jas visas ir pridėkite šią lokalizaciją kaip užklausos parametrą: `?loc=fr` pavyzdžiui.



## Projekto paruošimas

Naudokite Node.js 22.13.0+ (22.x), 24+ (24.x), arba 26+ ir npm.
Vykdykite šias komandas iš `quiz-app`:

```sh
npm ci
```

### Sukompiliuoja ir automatiškai iš naujo įkelia programą kūrimo režimu

```
npm run serve
```

### Sukompiliuoja ir sumažina failų dydį gamybinei aplinkai

```
npm run build
```

### Patikrina failų stilių

```sh
npm run lint
```

Norėdami automatiškai ištaisyti klaidas, vykdykite `npm run lint -- --fix`.

### Paleidžia regresinius testus

```sh
npm test
npm audit
```

Testai apima viktorinų nukreipimą, lokalės pasirinkimą, atsakymų grįžtamąjį ryšį ir užbaigimą.

### Konfigūracijos tinkinimas

Programoje naudojami Vue 3, Vue Router 4, vue-i18n 11 ir Vite. Žr.
[Vite konfigūracijos nuorodą](https://vite.dev/config/). Vue CLI ir Babel
nebereikalingi. Viktorinos duomenys ir toliau saugomi `src/assets/translations`; jie pateikiami
kaip paprastas tekstas, o ne kompiliuojami kaip vue-i18n pranešimų šablonai.

Numatytoji viešoji bazė yra `/`. Jei diegiate pošakyje, vykdykite
`npm run build -- --base=/quizzes/` (arba `npm run serve -- --base=/quizzes/`
vietinei kūrimo aplinkai). Maršrutizatoriaus istorija ir išteklių URL naudoja tą pačią bazę.
Sukonfigūruokite serverį, kad jis pateiktų `index.html` istorijos maršrutams, pavyzdžiui, `/quiz/0`;
Jei diegiate pošakyje, šią atsarginę parinktį taip pat taikykite tik pošakiui.
Esami `public/routes.json` ir favicon failai nukopijuojami į `dist` nepakeisti.
Diekite `dist`, o ne šaltinio aplanką. Sekami `dist` failai sugeneruojami iš naujo
naudojant `npm run build`; po priklausomybių ar šaltinio pakeitimų sukurkite naują versiją.

`?loc=en`, `?loc=es`, o esamas dalinis `?loc=fr` vertimas ir toliau palaikomas.
Nežinomi arba pasikartojantys lokalės parametrai grąžina anglų kalbą.
Pradžios puslapio ir viktorinų nuorodose išsaugoma pasirinkta lokalė.

Padėka: dėkojame originalios šios viktorinų programos versijos kūrėjams: https://github.com/arpan45/simple-quiz-vue

## Diegimas „Azure“ platformoje

Štai nuoseklus vadovas, padėsiantis pradėti:

1. Sukurkite „GitHub“ saugyklos šaką
Įsitikinkite, kad statinės žiniatinklio programos kodas yra jūsų „GitHub“ saugykloje. Sukurkite šios saugyklos šaką.

2. Sukurkite „Azure Static Web App“
- Sukurkite [„Azure“ paskyrą](http://azure.microsoft.com)
- Eikite į [„Azure“ portalą](https://portal.azure.com) 
- Spustelėkite „Create a resource“ ir ieškokite „Static Web App“.
- Spustelėkite „Create“.

3. Sukonfigūruokite statinę žiniatinklio programą
- Pagrindai: prenumerata: pasirinkite savo „Azure“ prenumeratą.
- Išteklių grupė: sukurkite naują išteklių grupę arba pasirinkite esamą.
- Pavadinimas: įveskite statinės žiniatinklio programos pavadinimą.
- Regionas: pasirinkite arčiausiai naudotojų esantį regioną.

- #### Diegimo informacija:
- Šaltinis: pasirinkite „GitHub“.
- „GitHub“ paskyra: suteikite „Azure“ prieigą prie savo „GitHub“ paskyros.
- Organizacija: pasirinkite savo „GitHub“ organizaciją.
- Saugykla: pasirinkite saugyklą, kurioje yra jūsų statinė žiniatinklio programa.
- Šaka: pasirinkite šaką, iš kurios norite diegti.

- #### Kūrimo informacija:
- Kūrimo išankstiniai nustatymai: pasirinkite, su kokia sistema sukurta jūsų programa (pvz., „React“, „Angular“, „Vue“ ir kt.).
- Programos vieta: nurodykite aplanką, kuriame yra programos kodas (pvz., / jei jis yra šakniniame aplanke).
- API vieta: jei turite API, nurodykite jos vietą (neprivaloma).
- Išvesties vieta: nurodykite aplanką, kuriame sukuriami kompiliavimo rezultatai (pvz., build arba dist).

4. Peržiūrėkite ir sukurkite
Peržiūrėkite nustatymus ir spustelėkite „Create“. „Azure“ paruoš reikiamus išteklius ir jūsų saugykloje sukurs „GitHub Actions“ darbo eigą.

5. „GitHub Actions“ darbo eiga
„Azure“ automatiškai sukurs „GitHub Actions“ darbo eigos failą jūsų saugykloje (.github/workflows/azure-static-web-apps-<name>.yml). Ši darbo eiga atliks programos kūrimo ir diegimo procesą.

6. Stebėkite diegimą
Eikite į savo „GitHub“ saugyklos skirtuką „Actions“.
Turėtumėte matyti vykdomą darbo eigą. Ji sukurs jūsų statinę žiniatinklio programą ir įdiegs ją „Azure“ platformoje.
Kai darbo eiga bus baigta, jūsų programa veiks nurodytu „Azure“ URL adresu.

### Darbo eigos failo pavyzdys

Štai pavyzdys, kaip galėtų atrodyti „GitHub Actions“ darbo eigos failas:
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

### Papildomi ištekliai
- [„Azure Static Web Apps“ dokumentacija](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [„GitHub Actions“ dokumentacija](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->