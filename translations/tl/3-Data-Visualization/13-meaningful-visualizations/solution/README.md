# Proyek visualization ng data ng Dangerous Liaisons

Gumamit ng sinusuportahang release ng Node.js mula sa profile na sumasaklaw sa buong repository sa [INSTALLATION.md](../../../INSTALLATION.md), na tumutugon din sa kinakailangan ng engine ng app na ito. Kasama sa Node.js ang npm. Patakbuhin ang mga sumusunod na command mula sa `solution` direktoryong ito.

## Pag-setup ng proyekto

```shell
npm ci
```

### Nagko-compile at nagre-reload nang mabilis para sa development

```shell
npm run serve
```

### Nagko-compile at nagpapaliit para sa production

```shell
npm run build
```

### Sinusuri ang code gamit ang ESLint

```shell
npm run lint
```

### I-customize ang configuration

Tingnan ang [sanggunian sa configuration ng Vite](https://vite.dev/config/).
Nakikinig lamang ang development server sa localhost. Isinusulat ang mga production file sa `dist`.
Pinananatiling gumagana ng compatibility build ng Vue ang component na `vue-d3-network` ng aralin
nang hindi isinasama ang lipas na dependency chain ng Vue CLI.

### Patunayan ang graph

Patakbuhin `npm test` dito para sa mga pagsusuri ng pagkakakilanlan sa parehong dataset (176 na titik at 15 karakter, kabilang ang titik 1) at pagtanggi sa mga hindi kilalang pangalan. Ang `createLinks()` ng panimulang proyekto ay nananatiling isang pagsasanay. Kinokopya ng D3 adapter ang mga node at link papunta sa hindi reaktibong estado ng simulation upang hindi paulit-ulit na ma-trigger ng mga update sa coordinate ng D3 ang mga input watcher ng Vue; nire-refresh ng tick callback ang na-render na graph, at itinitigil ng unmount ang simulation.

Para sa mga pagsusuri sa browser, ihanda ang Playwright Chromium gamit ang inaprubahan mong proseso ng pag-install ng browser. Maaari mong ituro ang `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` sa isang umiiral na Chromium executable sa halip na mag-download nito. Mula sa root ng repository, buuin ang parehong app sa labas ng mga direktoryo ng output ng source, pagkatapos ay patakbuhin:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Sinisimulan ng test ang isang server na loopback-only, hinaharangan ang mga panlabas na kahilingan ng browser, at sinusuri ang mga node/, link, animation, pagbabago ng laki at teardown, at nagse-save ng mga screenshot sa `3-Data-Visualization/artifacts`, at isinasara ang browser at server. I-install ang mga dependency sa parehong direktoryo ng app bago mag-build; development dependency lang ng solution ang Playwright.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->