# Tietovisat

Nämä tietovisat ovat datatieteen opetussuunnitelman luentoja edeltäviä ja niiden jälkeisiä tietovisoja osoitteessa https://aka.ms/datascience-beginners

## Käännetyn tietovisakokonaisuuden lisääminen

Lisää tietovisan käännös luomalla vastaavat tietovisarakenteet `src/assets/translations` kansioissa. Alkuperäiset tietovisat ovat kansiossa `src/assets/translations/en`. Tietovisat on jaettu useisiin ryhmiin. Varmista, että numerointi vastaa oikeaa tietovisajaksoa. Tässä opetussuunnitelmassa on yhteensä 40 tietovisaa, ja numerointi alkaa nollasta.

Muokkaa käännösten tekemisen jälkeen käännöskansion index.js-tiedostoa tuodaksesi kaikki tiedostot käytäntöjen mukaisesti, kuten tiedostossa `en`.

Muokkaa `index.js` -tiedostoa kansiossa `src/assets/translations` tuodaksesi uudet käännetyt tiedostot.

Lisää sitten kielesi tämän sovelluksen pudotusvalikkoon tiedostossa `App.vue`. Käytä lokalisoitua lyhennettä, joka vastaa kielesi kansion nimeä.

Muokkaa lopuksi käännettyjen oppituntien kaikkia tietovisa-linkkejä, jos niitä on, lisäämällä tämä lokalisointi kyselyparametriksi, esimerkiksi näin: `?loc=fr`.



## Projektin määritys

Käytä Node.js-versiota 22.22.2+ (22.x), 24.15.0+ (24.x), tai versiota 26+ ja npm:iä.
Yhteiset toimitustarkistukset suoritettiin Node.js-versiolla 22.24.0.
Suorita nämä komennot hakemistosta `quiz-app`:

```sh
npm ci
```

### Kääntää ja lataa muutokset kehitystyötä varten automaattisesti

```sh
npm run serve
```

Avaa Vitessä tulostettu osoite, yleensä `http://localhost:5173`.

### Kääntää ja minimoi tuotantoa varten

```sh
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

Testit varmistavat kaikki 40 englanninkielisen tietovisan tunnusta ja vastausavainta sekä jokaisen kysymyksen
väärän vastauksen/uudelleenyritys/valmistumistoiminta, virheellisestä tunnuksesta palautuminen, kielivalinta,
Kysymykset etenevät kunkin tietovisan tietojen mukaisesti, eivät kovakoodatun kysymysmäärän perusteella.
Valmistuminen piilottaa vastauspainikkeet.

### Määrityksen mukauttaminen

Sovellus käyttää Vue 3:a, Vue Router 4:ää, vue-i18n 11:tä ja Viteä. Katso
[Viten määritysviite](https://vite.dev/config/). Vue CLI:tä ja Babelia ei
enää tarvita. Tietovisojen tiedot ovat edelleen tiedostossa `src/assets/translations`; ne näytetään
pelkkänä tekstinä, eikä niitä käännetä vue-i18n-viestimalleiksi.

Oletusarvoinen julkinen peruspolku on `/`. Alipolkujulkaisua varten suorita
`npm run build -- --base=/quizzes/` (tai `npm run serve -- --base=/quizzes/`
paikallista kehitystä varten). Reitittimen historia ja resurssien URL-osoitteet käyttävät samaa peruspolkua.
Määritä palvelin tarjoamaan `index.html` historiapoluille, kuten `/quiz/0`;
alipolkujulkaisussa rajaa myös tämä varareitti kyseiseen alipolkuun.
`public/staticwebapp.config.json` määrittää juurijulkaisun Azure Static
Web Apps -historian varareitin; resurssit on rajattu pois, joten puuttuvat tiedostot palauttavat 404-virheen.
Alipolkujulkaisua varten muuta palvelimen varareitti muotoon `/quizzes/index.html`.
Vanhentunutta `routes.json` määritystä ei käytetä.
Julkaise `dist`, älä lähdekansiota. Seuratut `dist` tiedostot luodaan uudelleen
komennolla `npm run build`; tee koonti uudelleen riippuvuuksien tai lähdekoodin muutosten jälkeen.

`?loc=en`, `?loc=es`, ja olemassa oleva osittainen `?loc=fr` käännös säilyy
tuettuna. Tuntemattomien tai toistuvien kieliasetusparametrien yhteydessä käytetään englantia.
Etusivun ja tietokilpailun linkit säilyttävät valitun kieliasetuksen.
Virheelliset tietokilpailutunnisteet näyttävät palautumislinkin tyhjän tietokilpailukortin sijaan.

Tietovaraston juuresta, `npm run test:browser` rakentaa eristetyt tuotantokopiot
kopiot kohteille `/` ja `/quizzes/`, testaa suorat lataukset ja uudelleenlataukset Chromiumissa ja sitten
tarkistaa Docsify-sivupalkin ja paikalliset kuvat. Se poistaa koontikopionsa ja
pysäyttää paikallisen palvelimensa myös virhetilanteessa; se ei koskaan korvaa versionhallintaan lisättyjä `dist` tiedostoja.
Docsify-osuus edellyttää pääsyä kiinnitettyihin CDN-resursseihin osoitteessa `index.html`.

Kiitokset alkuperäisen tietovisasovelluksen tekijöille: https://github.com/arpan45/simple-quiz-vue

## Azureen käyttöönotto

Azure-käyttöönotto on valinnainen; opetussuunnitelma ja paikalliset tietovisat eivät edellytä
maksullista pilviresurssia. Tarkista ensin valittu suunnitelma, käyttöoikeudet ja kustannukset.

Noudata ajantasaista [Azure Static Web Apps -pika-aloitusopasta](https://learn.microsoft.com/azure/static-web-apps/getting-started)
yhdistääksesi hallinnoimasi repositorion. Käytä tässä sovelluksessa seuraavia koontiasetuksia:

| Asetus | Arvo |
| --- | --- |
| Sovelluksen sijainti | `quiz-app` |
| API:n sijainti | Jätä tyhjäksi; tässä tietovisassa ei ole API:a |
| Tulosteen sijainti | `dist` |
| Koontikomento | `npm run build` |

Tarkista käyttöönottoasi varten luotu työnkulku sen sijaan, että kopioisit vanhaa
työnkulkumallia. Säilytä käyttöönoton tunnistetiedot GitHub Actionsin salaisuuksissa, älä koskaan
lähdetiedostoissa tai muistikirjojen tulosteissa. Käytä yllä kuvattua tuettua Node.js-versiota
ja asenna riippuvuudet komennolla `npm ci`.

Koonti kopioi `public/staticwebapp.config.json` kohteeseen `dist`. Katso ajantasainen
[määritysviite](https://learn.microsoft.com/azure/static-web-apps/configuration)
navigoinnin varatoimintoa ja alihakemistoon tehtävää käyttöönottoa varten. Käyttöönoton jälkeen avaa ja
lataa uudelleen suora tietovisa-URL-osoite, kuten `/quiz/0?loc=en`; varmista, että puuttuvien resurssien URL-osoitteet
palauttavat 404-virheen HTML-aloitussivun sijaan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->