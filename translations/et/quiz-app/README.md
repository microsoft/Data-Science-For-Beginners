# Viktoriinid

Need viktoriinid on andmeteaduse õppekava loengueelsed ja -järgsed viktoriinid, mis on mõeldud https://aka.ms/datascience-beginners

## Tõlgitud viktoriinikomplekti lisamine

Lisa viktoriini tõlge, luues vastavad viktoriinistruktuurid `src/assets/translations` kaustades. Algupärased viktoriinid asuvad `src/assets/translations/en`-s. Viktoriinid on jaotatud mitmesse rühma. Veendu, et nummerdus vastaks õigele viktoriini jaotisele. Selles õppekavas on kokku 40 viktoriini ja loendamine algab nullist.

Pärast tõlgete muutmist muuda tõlkekaustas faili index.js, et importida kõik failid, järgides `en`.

Muuda `index.js` faili kaustas `src/assets/translations` et importida uued tõlgitud failid.

Seejärel muuda selles rakenduses rippmenüüd `App.vue` , et lisada oma keel. Vii lokaliseeritud lühend vastavusse oma keele kausta nimega.

Lõpuks lisa tõlgitud õppetundides kõigile viktoriinilinkidele, kui neid leidub, päringuparameetrina selle lokaliseerimiskood: `?loc=fr` näiteks.



## Projekti seadistamine

Kasutage Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), või 26+ ja npm.
Ühised tarnekontrollid käivitati Node.js 22.24.0-ga.
Käivitage need käsud asukohast `quiz-app`:

```sh
npm ci
```

### Kompileerib ja laeb arenduseks kuumalt uuesti

```sh
npm run serve
```

Ava Vite’i kuvatud aadress, tavaliselt `http://localhost:5173`.

### Kompileerib ja minimeerib tootmiskeskkonna jaoks

```sh
npm run build
```

### Kontrollib failide lintimist

```sh
npm run lint
```

Automaatsete paranduste tegemiseks käivita `npm run lint -- --fix`.

### Käivitab regressioonitestid

```sh
npm test
npm audit
```

Testid kontrollivad kõiki 40 ingliskeelse viktoriini ID-d ja vastusevõtmeid ning iga küsimuse
vale vastuse/uuesti proovimise/ja lõpetamise käitumist, vigase ID taastamist, keele valimist,
Küsimused liiguvad edasi iga viktoriini andmete järgi, mitte kõvakodeeritud küsimuste arvu põhjal.
Lõpetamisel peidetakse vastuse nupud.

### Kohanda konfiguratsiooni

Rakendus kasutab Vue 3, Vue Router 4, vue-i18n 11 ja Vite'i. Vaata
[Vite'i konfiguratsiooni juhendit](https://vite.dev/config/). Vue CLI-d ja Babelit
pole enam vaja. Viktoriiniandmed asuvad endiselt failis `src/assets/translations`; see kuvatakse
lihttekstina, mitte ei kompileerita vue-i18n-i sõnumimallidena.

Vaikimisi avalik baasaadress on `/`.
`npm run build -- --base=/quizzes/` (või `npm run serve -- --base=/quizzes/`
kohalikuks arenduseks). Ruuteri ajalooteed ja varade URL-id kasutavad sama baasaadressi.
Seadistage host nii, et see teenindaks `index.html` ajalooruutidele, näiteks `/quiz/0`;
alamteele juurutamisel piirake see varuvariant samuti alamteega.
`public/staticwebapp.config.json` tagab juurjuurutuse Azure Static
Web Appsi ajaloo varuvariandi; varad jäetakse välja, nii et puuduvate failide korral tagastatakse 404.
Alamteele juurutamisel muutke hosti varuvariant väärtuseks `/quizzes/index.html`.
Aegunud `routes.json` seadistust ei kasutata.
Juurutage `dist`, mitte lähtekataloog. Jälgitavad `dist` failid luuakse uuesti
abil `npm run build`; ehitage uuesti pärast sõltuvuste või lähtekoodi muutmist.

`?loc=en`, `?loc=es`, ning olemasolev osaline `?loc=fr` tõlge jääb
toetatuks. Tundmatute või korduvate lokaadiparameetrite korral kasutatakse vaikimisi inglise keelt.
Avalehe- ja viktoriinilingid säilitavad valitud lokaadi.
Vigaste viktoriini ID-de korral kuvatakse tühja viktoriinikaardi asemel taastelink.

Hoidla juurkataloogist, `npm run test:browser` loob eraldatud tootmise
koopiad järgmiste jaoks `/` ja `/quizzes/`, testib Chromiumis otse laadimist ja uuesti laadimist ning
kontrollib Docsify külgriba ja kohalikke pilte. See eemaldab oma järgu koopiad ja
peatab kohaliku serveri isegi tõrke korral; see ei asenda kunagi jälgitavaid `dist` faile.
Docsify osa jaoks on vaja juurdepääsu fikseeritud CDN-i varadele asukohas `index.html`.

Tänusõnad: täname selle viktoriinirakenduse algversiooni autoreid: https://github.com/arpan45/simple-quiz-vue

## Azure'i juurutamine

Azure'i juurutamine on valikuline; õppekava ja kohalikud viktoriinid ei nõua
tasulist pilveressurssi. Vaadake valitud plaan, õigused ja kulud kõigepealt üle.

Järgi ajakohast [Azure Static Web Appsi kiirjuhendit](https://learn.microsoft.com/azure/static-web-apps/getting-started)
et ühendada enda hallatav hoidla. Kasuta selle rakenduse jaoks järgmisi koostesätteid:

| Seadistus | Väärtus |
| --- | --- |
| Rakenduse asukoht | `quiz-app` |
| API asukoht | Jäta tühjaks; sellel viktoriinirakendusel pole API-t |
| Väljundi asukoht | `dist` |
| Koostamiskäsk | `npm run build` |

Vaadake üle juurutamise jaoks loodud töövoog, selle asemel et kopeerida vana
töövoomalli. Hoidke juurutamise mandaadid GitHub Actionsi saladustes, mitte
lähtefailides ega märkmiku väljundites. Kasutage eespool kirjeldatud toetatud Node.js-i versiooni
ja installige sõltuvused käsuga `npm ci`.

Koostamisprotsess kopeerib `public/staticwebapp.config.json` kausta `dist`. Vaadake kehtivat
[konfiguratsioonijuhendit](https://learn.microsoft.com/azure/static-web-apps/configuration)
navigeerimise varulahenduse ja alamteedele juurutamise kohta. Pärast juurutamist avage ja
laadige uuesti otsene viktoriini URL, näiteks `/quiz/0?loc=en`; veenduge, et puuduvate ressursside URL-id
tagastavad 404, mitte HTML-i sisenemispunkti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->