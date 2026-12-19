# Mga Pagsusulit

Ang mga pagsusulit na ito ang mga pagsusulit bago at pagkatapos ng lecture para sa kurikulum sa data science sa https://aka.ms/datascience-beginners

## Pagdaragdag ng isinaling hanay ng mga pagsusulit

Magdagdag ng salin ng pagsusulit sa pamamagitan ng paggawa ng katugmang mga istruktura ng pagsusulit sa `src/assets/translations` mga folder. Nasa `src/assets/translations/en`ang mga kanonikong pagsusulit. Hinati ang mga pagsusulit sa ilang pangkat. Tiyaking itugma ang pagnunumero sa tamang seksyon ng pagsusulit. May kabuuang 40 pagsusulit sa kurikulum na ito, at nagsisimula sa 0 ang bilang.

Pagkatapos i-edit ang mga salin, i-edit ang index.js file sa folder ng salin upang i-import ang lahat ng file ayon sa mga kumbensyon sa `en`.

I-edit ang `index.js` file sa `src/assets/translations` upang i-import ang mga bagong isinaling file.

Pagkatapos, i-edit ang dropdown sa `App.vue` sa app na ito upang idagdag ang wika mo. Itugma ang pinaikling pangalan ng wika sa pangalan ng folder para sa wikang iyon.

Panghuli, i-edit ang lahat ng link ng pagsusulit sa mga isinaling aralin, kung mayroon, upang maisama ang lokalisasyong ito bilang parameter ng query: `?loc=fr` halimbawa.



## Pagse-set up ng proyekto

Gumamit ng Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), o 26+ at npm.
Isinagawa ang mga shared delivery check gamit ang Node.js 22.24.0.
Patakbuhin ang mga command na ito mula sa `quiz-app`:

```sh
npm ci
```

### Kinokompila at awtomatikong nire-reload para sa development

```sh
npm run serve
```

Buksan ang address na ipinapakita ng Vite, karaniwan `http://localhost:5173`.

### Kinokompila at pinapaliit para sa production

```sh
npm run build
```

### Sinusuri ang mga file

```sh
npm run lint
```

Para awtomatikong ayusin ang mga ito, patakbuhin ang `npm run lint -- --fix`.

### Nagpapatakbo ng mga regression test

```sh
npm test
npm audit
```

Sinusuri ng mga test ang lahat ng 40 English quiz ID at susi ng sagot, pati ang bawat tanong na may
maling sagot,/muling pagsubok, at/gawi sa pagkumpleto, pagbawi mula sa di-wastong ID, pagpili ng wika,
Sumusulong ang mga tanong batay sa datos ng bawat quiz, hindi sa nakapirming bilang ng tanong.
Itinatago ng pagkumpleto ang mga button ng sagot.

### I-customize ang configuration

Gumagamit ang app ng Vue 3, Vue Router 4, vue-i18n 11, at Vite. Tingnan ang
[sanggunian sa configuration ng Vite](https://vite.dev/config/). Hindi na kailangan ang Vue CLI at Babel
. Nananatili ang data ng pagsusulit sa `src/assets/translations`; ipinapakita ito
bilang plain text, at hindi kinokompila bilang mga template ng mensahe ng vue-i18n.

Ang default na pampublikong base ay `/`. Para sa deployment sa subpath, patakbuhin ang
`npm run build -- --base=/quizzes/` (o `npm run serve -- --base=/quizzes/`
para sa lokal na development). Iisang base ang ginagamit ng router history at mga URL ng asset.
I-configure ang host na maghatid ng `index.html` para sa mga history route gaya ng `/quiz/0`;
para sa deployment sa subpath, limitahan din sa subpath ang fallback na iyon.
`public/staticwebapp.config.json` ang nagbibigay ng history fallback ng Azure Static
Web Apps para sa deployment sa root; hindi kasama ang mga asset kaya 404 ang ibinabalik para sa mga nawawalang file.
Para sa deployment sa subpath, palitan ang fallback ng host ng `/quizzes/index.html`.
Hindi na ginagamit ang deprecated na `routes.json` configuration.
I-deploy ang `dist`, hindi ang source folder. Muling binubuo ang mga sinusubaybayang `dist` file
gamit ang `npm run build`; buuing muli pagkatapos ng mga pagbabago sa dependency o source.

`?loc=en`, `?loc=es`, at nananatili ang kasalukuyang bahagyang `?loc=fr` pagsasalin
sinusuportahan. Ang mga hindi kilala o inuulit na parameter ng locale ay gumagamit ng English bilang fallback.
Pinananatili ng mga link ng Home at quiz ang napiling locale.
Nagpapakita ang mga hindi wastong quiz ID ng link para makabawi sa halip na isang blangkong quiz card.

Mula sa root ng repository, `npm run test:browser` gumagawa ng nakahiwalay na production
mga kopya para sa `/` at `/quizzes/`, sinusubukan ang direktang pag-load at pag-reload sa Chromium, at pagkatapos ay
sinusuri ang sidebar ng Docsify at ang mga lokal na larawan. Tinatanggal nito ang mga kopya ng build at
inihihinto ang lokal nitong server kahit magkaroon ng error; hindi nito pinapalitan kailanman ang mga sinusubaybayang `dist` file.
Nangangailangan ang bahagi ng Docsify ng access sa mga naka-pin na CDN asset sa `index.html`.

Mga Pasasalamat: Salamat sa orihinal na bersyon ng app ng pagsusulit na ito: https://github.com/arpan45/simple-quiz-vue

## Pag-deploy sa Azure

Opsyonal ang Azure deployment; hindi kailangan ng kurikulum at mga lokal na pagsusulit ang isang
bayad na resource sa cloud. Suriin muna ang napiling plano, mga pahintulot, at mga gastos.

Sundin ang kasalukuyang [gabay sa mabilisang pagsisimula ng Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
upang ikonekta ang isang repository na kontrolado mo. Gamitin ang mga setting ng build na ito para sa app na ito:

| Setting | Halaga |
| --- | --- |
| Lokasyon ng app | `quiz-app` |
| Lokasyon ng API | Iwanang walang laman; walang API ang quiz app na ito |
| Lokasyon ng output | `dist` |
| Utos sa pagbuo | `npm run build` |

Suriin ang workflow na ginawa para sa iyong deployment sa halip na kopyahin ang isang lumang
template ng workflow. Itago ang mga kredensyal sa deployment sa mga secret ng GitHub Actions, huwag kailanman
sa mga source file o output ng notebook. Gamitin ang sinusuportahang bersyon ng Node.js na inilalarawan
sa itaas at i-install ang mga dependency gamit ang `npm ci`.

Kinokopya ng build `public/staticwebapp.config.json` papunta sa `dist`. Tingnan ang kasalukuyang
[sanggunian sa configuration](https://learn.microsoft.com/azure/static-web-apps/configuration)
para sa fallback ng navigation at mga deployment sa subpath. Pagkatapos ng deployment, buksan at
i-reload ang direktang URL ng quiz gaya ng `/quiz/0?loc=en`; tiyaking ang mga URL ng nawawalang asset
ay nagbabalik ng 404 sa halip na HTML entry point.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->