# Maswali ya jaribio

Maswali haya ya jaribio ni yale ya kabla na baada ya mihadhara kwa mtaala wa sayansi ya data katika https://aka.ms/datascience-beginners

## Kuongeza seti ya maswali ya jaribio yaliyotafsiriwa

Ongeza tafsiri ya jaribio kwa kuunda miundo ya jaribio inayolingana katika `src/assets/translations` folda. Majaribio asili yako katika `src/assets/translations/en`. Majaribio yamegawanywa katika makundi kadhaa. Hakikisha nambari zinalingana na sehemu sahihi ya jaribio. Kuna majaribio 40 kwa jumla katika mtaala huu, na hesabu inaanza 0.

Baada ya kuhariri tafsiri, hariri faili ya index.js katika folda ya tafsiri ili kuingiza faili zote kwa kufuata kanuni katika `en`.

Hariri faili `index.js` katika `src/assets/translations` ili kuleta faili mpya zilizotafsiriwa.

Kisha, hariri menyu kunjuzi katika `App.vue` ya programu hii ili kuongeza lugha yako. Linganisha kifupisho kilichojanibishwa na jina la folda ya lugha yako.

Mwishowe, hariri viungo vyote vya maswali ya jaribio katika masomo yaliyotafsiriwa, ikiwa vipo, ili kujumuisha ujanibishaji huu kama kigezo cha swali: `?loc=fr` kwa mfano.



## Usanidi wa mradi

Tumia Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), au 26+ na npm.
Ukaguzi wa pamoja wa uwasilishaji ulitekelezwa kwa kutumia Node.js 22.24.0.
Tekeleza amri hizi kutoka `quiz-app`:

```sh
npm ci
```

### Hukompile na kupakia upya moja kwa moja kwa ajili ya uundaji

```sh
npm run serve
```

Fungua anwani iliyoonyeshwa na Vite, kwa kawaida `http://localhost:5173`.

### Hukompile na kupunguza ukubwa kwa ajili ya uzalishaji

```sh
npm run build
```

### Hukagua faili

```sh
npm run lint
```

Ili kufanya marekebisho kiotomatiki, endesha `npm run lint -- --fix`.

### Huendesha majaribio ya urejeshaji

```sh
npm test
npm audit
```

Majaribio huthibitisha ID zote 40 za maswali ya Kiingereza na funguo za majibu, pamoja na tabia ya kila swali kuhusu
jibu lisilo sahihi/kujaribu tena/tabia ya kukamilika, urejeshaji baada ya ID batili, uteuzi wa lugha,
Maswali husonga mbele kulingana na data ya kila jaribio,
si idadi ya maswali iliyowekwa mapema kwenye msimbo. Kukamilika huficha vitufe vya majibu.

### Geuza usanidi upendavyo

Programu hutumia Vue 3, Vue Router 4, vue-i18n 11, na Vite. Angalia
[marejeleo ya usanidi wa Vite](https://vite.dev/config/). Vue CLI na Babel
hazihitajiki tena. Data ya maswali ya jaribio bado iko katika `src/assets/translations`; huwasilishwa
kama maandishi ya kawaida, haikompiliwi kama violezo vya ujumbe vya vue-i18n.

Msingi chaguomsingi wa umma ni `/`.
`npm run build -- --base=/quizzes/` (au `npm run serve -- --base=/quizzes/`
kwa ajili ya uundaji wa ndani). Historia ya Router na URL za vipengee hutumia msingi huo huo.
Sanidi seva pangishi itoe `index.html` kwa njia za historia kama vile `/quiz/0`;
kwa uwekaji chini ya njia ndogo, weka wigo wa urejeshaji huo kwa njia ndogo pia.
`public/staticwebapp.config.json` hutoa usanidi wa uwekaji wa mzizi wa Azure Static
urejeshaji wa historia ya Web Apps; vipengee havijumuishwi ili faili zisizopatikana zirudishe 404.
Kwa uwekaji chini ya njia ndogo, badilisha urejeshaji wa seva pangishi uwe `/quizzes/index.html`.
Iliyopitwa na wakati `routes.json` usanidi hautumiki.
Weka `dist`, si folda ya chanzo. Faili zinazofuatiliwa `dist` huzalishwa upya
kwa kutumia `npm run build`; jenga upya baada ya mabadiliko ya vitegemezi au chanzo.

`?loc=en`, `?loc=es`, na tafsiri ya sehemu iliyopo `?loc=fr` hubaki
zinaungwa mkono. Vigezo vya lugha visivyojulikana au vinavyojirudia hurejelea Kiingereza.
Viungo vya Mwanzo na vya jaribio huhifadhi lugha iliyochaguliwa.
Vitambulisho batili vya jaribio huonyesha kiungo cha kurejea badala ya kadi tupu ya jaribio.

Kutoka kwenye mzizi wa hazina, `npm run test:browser` huunda matoleo ya uzalishaji yaliyotengwa
nakala za `/` na `/quizzes/`, hujaribu upakiaji wa moja kwa moja na upakiaji upya katika Chromium, kisha
hukagua upau wa pembeni wa Docsify na picha za ndani. Huondoa nakala zake za ujenzi na
husimamisha seva yake ya ndani hata hitilafu ikitokea; haibadilishi kamwe zilizo chini ya udhibiti wa matoleo `dist` faili.
Sehemu ya Docsify inahitaji ufikiaji wa vipengee vya CDN vilivyowekwa toleo maalum katika `index.html`.

Shukrani: Asante kwa toleo asilia la programu hii ya maswali ya jaribio: https://github.com/arpan45/simple-quiz-vue

## Kuweka kwenye Azure

Uwekaji wa Azure ni wa hiari; mtaala na majaribio ya ndani hayahitaji
rasilimali ya wingu inayolipiwa. Kagua mpango uliochaguliwa, ruhusa na gharama kwanza.

Fuata toleo la sasa la [mwongozo wa haraka wa Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
ili kuunganisha hazina unayoidhibiti. Tumia mipangilio hii ya ujenzi kwa programu hii:

| Mpangilio | Thamani |
| --- | --- |
| Eneo la programu | `quiz-app` |
| Eneo la API | Acha wazi; programu hii ya chemsha bongo haina API |
| Eneo la matokeo | `dist` |
| Amri ya kujenga | `npm run build` |

Kagua mtiririko wa kazi uliotengenezwa kwa ajili ya uwekaji wako badala ya kunakili kiolezo cha zamani cha
mtiririko wa kazi. Hifadhi vitambulisho vya kuingia vya uwekaji katika siri za GitHub Actions, kamwe
katika faili za chanzo au matokeo ya daftari. Tumia toleo la Node.js linalotumika lililoelezwa
hapo juu na usakinishe vitegemezi ukitumia `npm ci`.

Mchakato wa ujenzi hunakili `public/staticwebapp.config.json` kwenye `dist`. Angalia
[marejeleo ya sasa ya usanidi](https://learn.microsoft.com/azure/static-web-apps/configuration)
kwa ajili ya urejeshaji wa urambazaji na uwekaji kwenye njia ndogo. Baada ya kupeleka, fungua na
pakia upya URL ya moja kwa moja ya jaribio kama vile `/quiz/0?loc=en`; thibitisha kuwa URL za rasilimali ambazo hazipo
hurejesha 404 badala ya ukurasa wa kuingilia wa HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->