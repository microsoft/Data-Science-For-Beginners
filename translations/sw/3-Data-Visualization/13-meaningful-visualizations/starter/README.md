# Mradi wa taswira ya data wa Mahusiano Hatari

Tumia toleo linalotumika la Node.js kutoka kwenye wasifu wa hazina nzima katika [INSTALLATION.md](../../../INSTALLATION.md), ambalo pia linakidhi sharti la injini la programu hii. npm imejumuishwa na Node.js. Tekeleza amri zifuatazo kutoka kwenye `starter` saraka hii.

## Usanidi wa mradi

```shell
npm ci
```

### Hukompaili na kupakia upya kiotomatiki kwa ajili ya uendelezaji

```shell
npm run serve
```

### Hukompaili na kupunguza ukubwa wa faili kwa ajili ya uzalishaji

```shell
npm run build
```

### Hukagua msimbo kwa kutumia ESLint

```shell
npm run lint
```

### Geuza usanidi kukufaa

Angalia [marejeleo ya usanidi wa Vite](https://vite.dev/config/).
Seva ya uendelezaji husikiliza localhost pekee. Faili za uzalishaji huandikwa kwenye `dist`.
Muundo wa uoanifu wa Vue huwezesha kipengele cha `vue-d3-network` cha somo kufanya kazi
bila kuhifadhi msururu wa vitegemezi wa Vue CLI uliopitwa na wakati.

`createLinks()` in `src/components/Nodes.vue` haijakamilishwa kwa makusudi: kianzishi huonyesha nodi 15 za herufi zilizotengwa hadi utakapoitekeleza. Fuata [algoriti ya somo iliyo salama kwa utambulisho](../README.md); suluhisho la marejeleo lina viungo 176. Tazama [maagizo ya kuthibitisha suluhisho](../solution/README.md#validate-the-graph) kwa ukaguzi wa seti ya data na kivinjari unaotumiwa na programu zote mbili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->