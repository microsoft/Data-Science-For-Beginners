# Dangerous Liaisons -datan visualisointiprojekti

Aloita asentamalla npm ja Node.js **20.19+ tai 22.12+**. Asenna riippuvuudet (`npm ci`) ja käynnistä sitten projekti paikallisesti (`npm run serve`).

## Projektin määritys
```
npm ci
```

### Kääntää ja lataa kehitysympäristössä muutokset automaattisesti uudelleen
```
npm run serve
```

### Kääntää ja minimoi tuotantokäyttöä varten
```
npm run build
```

### Tarkistaa koodin ESLintillä
```
npm run lint
```

### Mukauta määrityksiä
Katso [Viten määritysviite](https://vite.dev/config/).
Kehityspalvelin kuuntelee vain localhost-osoitteessa. Tuotantotiedostot kirjoitetaan kohteeseen `dist`.
Vuen yhteensopivuuskoonti pitää oppitunnin `vue-d3-network`-komponentin toiminnassa
säilyttämättä vanhentunutta Vue CLI -riippuvuusketjua.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->