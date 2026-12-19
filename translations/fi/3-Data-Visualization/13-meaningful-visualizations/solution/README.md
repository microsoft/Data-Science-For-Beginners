# Dangerous Liaisons -datan visualisointiprojekti

Käytä koko repositoriota koskevassa profiilissa tuettua Node.js-versiota tiedostossa [INSTALLATION.md](../../../INSTALLATION.md), joka täyttää myös tämän sovelluksen engine-vaatimuksen. npm sisältyy Node.js:ään. Suorita seuraavat komennot tästä `solution` hakemistosta.

## Projektin määritys

```shell
npm ci
```

### Kääntää ja lataa kehitysympäristössä muutokset automaattisesti uudelleen

```shell
npm run serve
```

### Kääntää ja minimoi tuotantokäyttöä varten

```shell
npm run build
```

### Tarkistaa koodin ESLintillä

```shell
npm run lint
```

### Mukauta määrityksiä

Katso [Viten määritysviite](https://vite.dev/config/).
Kehityspalvelin kuuntelee vain localhost-osoitteessa. Tuotantotiedostot kirjoitetaan kohteeseen `dist`.
Vuen yhteensopivuuskoonti pitää oppitunnin `vue-d3-network`-komponentin toiminnassa
säilyttämättä vanhentunutta Vue CLI -riippuvuusketjua.

### Validoi kaavio

Suorita `npm test` tässä molempien tietojoukkojen identiteettitarkistuksia varten (176 kirjainta ja 15 merkkiä, mukaan lukien kirjain 1) ja tuntemattomien nimien hylkäämistä. Aloitusversion `createLinks()` jää harjoitustehtäväksi. D3-sovitin kopioi solmut ja linkit reaktiivisuuden ulkopuoliseen simulointitilaan, jotta D3:n koordinaattipäivitykset eivät laukaise toistuvasti Vuen syötevahtijoita. Tick-takaisinkutsu päivittää renderöidyn graafin, ja komponentin purkaminen pysäyttää simulaation.

Selaintarkistuksia varten valmistele Playwright Chromium hyväksytyn selaimen asennusprosessisi mukaisesti. Voit määrittää `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` osoittamaan olemassa olevaan Chromium-suoritustiedostoon sen lataamisen sijaan. Käännä molemmat sovellukset tietovaraston juuresta lähdekoodin tuloshakemistojen ulkopuolella ja suorita sitten:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Testi käynnistää vain loopback-osoitteeseen sidotun palvelimen, estää selaimen ulkoiset pyynnöt ja tarkistaa solmut/linkit, animaation, koon muuttamisen ja alasajon sekä tallentaa kuvakaappaukset hakemistoon `3-Data-Visualization/artifacts`, ja sulkee selaimen ja palvelimen. Asenna riippuvuudet molempiin sovellushakemistoihin ennen rakentamista; Playwright on vain ratkaisun kehitysriippuvuus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->