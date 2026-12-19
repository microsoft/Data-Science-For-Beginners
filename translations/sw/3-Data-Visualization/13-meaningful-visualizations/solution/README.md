# Mradi wa taswira ya data wa Dangerous Liaisons

Tumia toleo la Node.js linalotumika kutoka kwenye wasifu wa hazina nzima katika [INSTALLATION.md](../../../INSTALLATION.md), ambalo pia linakidhi hitaji la injini la programu hii. npm imejumuishwa na Node.js. Tekeleza amri zifuatazo kutoka kwenye `solution` saraka hii.

## Usanidi wa mradi

```shell
npm ci
```

### Hukompaili na kupakia upya kiotomatiki kwa ajili ya uendelezaji

```shell
npm run serve
```

### Hukompaili na kupunguza ukubwa kwa ajili ya uzalishaji

```shell
npm run build
```

### Hukagua msimbo kwa kutumia ESLint

```shell
npm run lint
```

### Geuza usanidi upendavyo

Tazama [rejeleo la usanidi wa Vite](https://vite.dev/config/).
Seva ya uendelezaji husikiliza localhost pekee. Faili za uzalishaji huandikwa kwenye `dist`.
Muundo wa uoanifu wa Vue huifanya komponenti ya somo ya `vue-d3-network` iendelee kufanya kazi
bila kuhifadhi mnyororo wa vitegemezi wa zamani wa Vue CLI.

### Thibitisha grafu

Endesha `npm test` hapa kwa ukaguzi wa utambulisho kwenye seti zote mbili za data (herufi 176 na vibambo 15, ikijumuisha herufi 1) na kukataa majina yasiyojulikana. Cha kianzio `createLinks()` bado ni zoezi. Adapta ya D3 hunakili nodi na viungo kwenye hali ya uigaji isiyo tendaji ili masasisho ya kuratibu ya D3 yasichochee mara kwa mara vifuatiliaji vya ingizo vya Vue; callback yake ya tick husasisha grafu inayoonyeshwa na unmount husimamisha uigaji.

Kwa ukaguzi wa kivinjari, tayarisha Playwright Chromium kwa kutumia utaratibu wako ulioidhinishwa wa kusakinisha kivinjari. Unaweza kuelekeza `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` kwenye faili iliyopo ya kutekelezeka ya Chromium badala ya kuipakua. Kutoka kwenye mzizi wa hazina, jenga programu zote mbili nje ya saraka za matokeo ya msimbo chanzo, kisha endesha:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Jaribio huanzisha seva ya loopback pekee, huzuia maombi ya kivinjari ya nje, hukagua nodi/viungo, uhuishaji, kubadilisha ukubwa na usafishaji, huhifadhi picha za skrini kwenye `3-Data-Visualization/artifacts`, na hufunga kivinjari na seva. Sakinisha vitegemezi katika saraka zote mbili za programu kabla ya kuunda; Playwright ni kitegemezi cha usanidi wa suluhisho pekee.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->