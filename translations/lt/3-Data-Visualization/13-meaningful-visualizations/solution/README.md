# „Pavojingi ryšiai“ duomenų vizualizavimo projektas

Naudokite palaikomą Node.js versiją, parinktą pagal visos saugyklos profilį faile [INSTALLATION.md](../../../INSTALLATION.md), kuri taip pat atitinka šios programos variklio reikalavimą. npm pateikiamas kartu su Node.js. Vykdykite toliau nurodytas komandas šiame `solution` kataloge.

## Projekto sąranka

```shell
npm ci
```

### Kompiliuoja ir automatiškai perkrauna kūrimo aplinkoje

```shell
npm run serve
```

### Kompiliuoja ir sumažina gamybinei aplinkai

```shell
npm run build
```

### Tikrina kodą naudodamas ESLint

```shell
npm run lint
```

### Konfigūracijos tinkinimas

Žr. [Vite konfigūracijos nuorodą](https://vite.dev/config/).
Kūrimo serveris klausosi tik localhost. Gamybiniai failai įrašomi į `dist`.
„Vue“ suderinamumo versija užtikrina, kad pamokos komponentas `vue-d3-network` veiktų
neišsaugant pasenusios „Vue CLI“ priklausomybių grandinės.

### Patvirtinti grafą

Vykdykite `npm test` čia, kad patikrintumėte abiejų duomenų rinkinių tapatybes (176 raidės ir 15 simbolių, įskaitant raidę 1) ir atmestumėte nežinomus pavadinimus. Pradinio projekto `createLinks()` lieka užduotimi. D3 adapteris nukopijuoja mazgus ir briaunas į nereaktyvią simuliacijos būseną, todėl D3 koordinačių atnaujinimai pakartotinai nesuaktyvina „Vue“ įvesties stebėtojų; jo tick atgalinis iškvietimas atnaujina atvaizduojamą grafą, o komponento išmontavimas sustabdo simuliaciją.

Atlikdami naršyklės patikras, paruoškite Playwright Chromium naudodami patvirtintą naršyklės diegimo procesą. Galite nukreipti `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` į esamą Chromium vykdomąjį failą, užuot jį atsisiuntę. Iš saugyklos šakninio katalogo sukurkite abi programas už šaltinio išvesties katalogų ribų, tada paleiskite:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Testas paleidžia serverį, pasiekiamą tik per loopback sąsają, blokuoja išorines naršyklės užklausas, tikrina mazgus/nuorodas, animaciją, dydžio keitimą ir valymą, išsaugo ekrano kopijas į `3-Data-Visualization/artifacts`, ir uždaro naršyklę bei serverį. Prieš kuriant įdiekite priklausomybes abiejuose programos kataloguose; Playwright yra tik šio sprendimo kūrimo priklausomybė.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->