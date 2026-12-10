# Tietovisat

Nämä tietovisat ovat datatieteen opetussuunnitelman luentoja edeltäviä ja niiden jälkeisiä tietovisoja osoitteessa https://aka.ms/datascience-beginners
## Käännetyn tietovisakokonaisuuden lisääminen

Lisää tietovisan käännös luomalla vastaavat tietovisarakenteet kansioihin `assets/translations`. Alkuperäiset tietovisat ovat kansiossa `assets/translations/en`. Tietovisat on jaettu useisiin ryhmiin. Varmista, että numerointi vastaa oikeaa tietovisaosiota. Tässä opetussuunnitelmassa on yhteensä 40 tietovisaa, ja numerointi alkaa nollasta.

Muokkaa käännösten tekemisen jälkeen käännöskansion index.js-tiedostoa tuodaksesi kaikki tiedostot käytäntöjen mukaisesti, kuten tiedostossa `en`.

Muokkaa tiedostoa `index.js` kansiossa `assets/translations` tuodaksesi uudet käännetyt tiedostot.

Lisää sitten kielesi tämän sovelluksen pudotusvalikkoon tiedostossa `App.vue`. Käytä lokalisoitua lyhennettä, joka vastaa kielesi kansion nimeä.

Muokkaa lopuksi käännettyjen oppituntien kaikkia tietovisa-linkkejä, jos niitä on, lisäämällä tämä lokalisointi kyselyparametriksi, esimerkiksi näin: `?loc=fr`.



## Projektin määritys

Käytä Node.js-versiota 22.13.0+ (22.x), 24+ (24.x) tai 26+ sekä npm:ää.
Suorita nämä komennot kansiosta `quiz-app`:

```sh
npm ci
```

### Kääntää ja lataa muutokset kehitystyötä varten automaattisesti

```
npm run serve
```

### Kääntää ja minimoi tuotantoa varten

```
npm run build
```

### Tarkistaa tiedostot

```sh
npm run lint
```

Suorita automaattiset korjaukset komennolla `npm run lint -- --fix`.

### Suorittaa regressiotestit

```sh
npm test
npm audit
```

Testit kattavat tietovisojen reitityksen, kieliasetuksen valinnan, vastauspalautteen ja suorittamisen.

### Määrityksen mukauttaminen

Sovellus käyttää Vue 3:a, Vue Router 4:ää, vue-i18n 11:tä ja Viteä. Katso
[Viten määritysviite](https://vite.dev/config/). Vue CLI:tä ja Babelia ei
enää tarvita. Tietovisojen tiedot ovat edelleen tiedostossa `src/assets/translations`; ne näytetään
pelkkänä tekstinä, eikä niitä käännetä vue-i18n-viestimalleiksi.

Julkinen oletuspolku on `/`. Alipolkuun käyttöönottoa varten suorita
`npm run build -- --base=/quizzes/` (tai `npm run serve -- --base=/quizzes/`
paikallista kehitystä varten). Reitittimen historia ja resurssien URL-osoitteet käyttävät samaa peruspolkua.
Määritä isäntä tarjoamaan `index.html` historian reiteille, kuten `/quiz/0`;
alipolkuun käyttöönotossa rajaa tämä varareitti myös alipolkuun.
Olemassa oleva `public/routes.json` ja favicon kopioidaan muuttumattomina kohteeseen `dist`.
Ota käyttöön `dist`, älä lähdekansiota. Seuratut `dist`-tiedostot luodaan uudelleen
komennolla `npm run build`; käännä uudelleen riippuvuuksien tai lähdekoodin muutosten jälkeen.

`?loc=en`, `?loc=es` ja olemassa oleva osittainen `?loc=fr`-käännös ovat edelleen
tuettuja. Tuntemattomat tai toistuvat kieliasetuksen parametrit palautuvat englantiin.
Etusivu- ja tietovisa-linkit säilyttävät valitun kieliasetuksen.

Kiitokset alkuperäisen tietovisasovelluksen tekijöille: https://github.com/arpan45/simple-quiz-vue

## Azureen käyttöönotto

Tässä on vaiheittainen opas, jonka avulla pääset alkuun:

1. Haarauta GitHub-säilö
Varmista, että staattisen verkkosovelluksesi koodi on GitHub-säilössäsi. Haarauta tämä säilö.

2. Luo Azure Static Web App
- Luo [Azure-tili](http://azure.microsoft.com)
- Siirry [Azure-portaaliin](https://portal.azure.com) 
- Napsauta ”Luo resurssi” ja etsi ”Static Web App”.
- Napsauta ”Luo”.

3. Määritä Static Web App
- Perustiedot: Tilaus: Valitse Azure-tilauksesi.
- Resurssiryhmä: Luo uusi resurssiryhmä tai käytä olemassa olevaa.
- Nimi: Anna staattiselle verkkosovelluksellesi nimi.
- Alue: Valitse käyttäjiäsi lähinnä oleva alue.

- #### Käyttöönoton tiedot:
- Lähde: Valitse ”GitHub”.
- GitHub-tili: Anna Azurelle oikeus käyttää GitHub-tiliäsi.
- Organisaatio: Valitse GitHub-organisaatiosi.
- Säilö: Valitse staattisen verkkosovelluksesi sisältävä säilö.
- Haara: Valitse haara, josta haluat ottaa sovelluksen käyttöön.

- #### Koontiversion tiedot:
- Koontiasetukset: Valitse sovelluksesi käyttämä kehys (esim. React, Angular, Vue jne.).
- Sovelluksen sijainti: Määritä sovelluskoodisi sisältävä kansio (esim. /, jos se sijaitsee juuressa).
- API:n sijainti: Jos sinulla on API, määritä sen sijainti (valinnainen).
- Tulostussijainti: Määritä kansio, johon koontituloste luodaan (esim. build tai dist).

4. Tarkista ja luo
Tarkista asetuksesi ja napsauta ”Luo”. Azure määrittää tarvittavat resurssit ja luo GitHub Actions -työnkulun säilöösi.

5. GitHub Actions -työnkulku
Azure luo automaattisesti GitHub Actions -työnkulkutiedoston säilöösi (.github/workflows/azure-static-web-apps-<name>.yml). Tämä työnkulku huolehtii koontiversion luomisesta ja käyttöönotosta.

6. Seuraa käyttöönottoa
Siirry GitHub-säilösi ”Actions”-välilehdelle.
Sinun pitäisi nähdä käynnissä oleva työnkulku. Tämä työnkulku luo staattisen verkkosovelluksesi koontiversion ja ottaa sen käyttöön Azuressa.
Kun työnkulku on valmis, sovelluksesi on käytettävissä annetussa Azure-URL-osoitteessa.

### Esimerkki työnkulkutiedostosta

Tässä on esimerkki siitä, miltä GitHub Actions -työnkulkutiedosto voisi näyttää:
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

### Lisäresurssit
- [Azure Static Web Apps -dokumentaatio](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions -dokumentaatio](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->