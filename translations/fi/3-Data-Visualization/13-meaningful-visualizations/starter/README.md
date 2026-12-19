# Vaaralliset suhteet -tiedon visualisointiprojekti

Käytä tuettua Node.js-versiota, joka on määritetty repositorionlaajuisessa profiilissa tiedostossa [INSTALLATION.md](../../../INSTALLATION.md), ja joka täyttää myös tämän sovelluksen moottorivaatimuksen. npm sisältyy Node.js:ään. Suorita seuraavat komennot tästä `starter` hakemistosta.

## Projektin määritys

```shell
npm ci
```

### Kääntää ja lataa muutokset kuumasti kehitystä varten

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

Katso [Viten määritysopas](https://vite.dev/config/).
Kehityspalvelin kuuntelee vain localhostissa. Tuotantotiedostot kirjoitetaan kohteeseen `dist`.
Vuen yhteensopivuuskoontiversio pitää oppitunnin `vue-d3-network`-komponentin toiminnassa
ilman vanhentunutta Vue CLI -riippuvuusketjua.

`createLinks()` tiedostossa `src/components/Nodes.vue` on tarkoituksella keskeneräinen: aloituspohja näyttää 15 erillistä merkkisolmua, kunnes toteutat sen. Noudata [oppitunnin identiteetin säilyttävää algoritmia](../README.md); viiteratkaisussa on 176 linkkiä. Katso [ratkaisun validointiohjeet](../solution/README.md#validate-the-graph) molemmille sovelluksille yhteisiä aineisto- ja selainpohjaisia tarkistuksia varten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->