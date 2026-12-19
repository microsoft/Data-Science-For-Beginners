# Ohtlike suhete andmete visualiseerimise projekt

Kasuta hoidlaüleses profiilis määratud toetatud Node.js-i versiooni dokumendis [INSTALLATION.md](../../../INSTALLATION.md), mis vastab ka selle rakenduse mootorinõudele. npm kuulub Node.js-i juurde. Käivita järgmised käsud sellest `solution` kataloogist.

## Projekti seadistamine

```shell
npm ci
```

### Kompileerib ja laadib arenduse ajal muudatused automaatselt uuesti

```shell
npm run serve
```

### Kompileerib ja minimeerib tootmiskeskkonna jaoks

```shell
npm run build
```

### Kontrollib koodi ESLintiga

```shell
npm run lint
```

### Seadistuse kohandamine

Vaadake [Vite'i seadistusviidet](https://vite.dev/config/).
Arendusserver kuulab ainult localhosti. Tootmisfailid kirjutatakse asukohta `dist`.
Vue ühilduvusversioon hoiab õppetunni komponendi `vue-d3-network` töökorras
ilma aegunud Vue CLI sõltuvusahelat alles jätmata.

### Valideeri graaf

Käivita `npm test` siin mõlema andmestiku identiteedikontrollideks (176 tähte ja 15 märki, sealhulgas täht 1) ning tundmatute nimede tagasilükkamiseks. Algse `createLinks()` jääb harjutuseks. D3-adapter kopeerib sõlmed ja lingid mittereaktiivsesse simulatsiooni olekusse, et D3 koordinaatide uuendused ei käivitaks korduvalt Vue sisendi jälgijaid; selle tick-tagasihelistus värskendab renderdatud graafi ja komponendi eemaldamine peatab simulatsiooni.

Brauserikontrollide jaoks valmistage Playwright Chromium ette oma heakskiidetud brauseri installimisprotsessi abil. Võite suunata `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` olemasoleva Chromiumi käivitatava faili juurde, selle allalaadimise asemel. Koostage hoidla juurkaustas mõlemad rakendused väljaspool lähtekoodi väljundkaustu ja seejärel käivitage:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Test käivitab ainult loopback-aadressil kuulatava serveri, blokeerib välised brauseripäringud ning kontrollib sõlmi/linke, animatsiooni, suuruse muutmist ja sulgemist, salvestab ekraanipildid kausta `3-Data-Visualization/artifacts`, ning sulgeb brauseri ja serveri. Installi sõltuvused enne järgu loomist mõlemas rakenduse kataloogis; Playwright on ainult lahenduse arendussõltuvus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->