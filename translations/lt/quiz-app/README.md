# Viktorinos

Šios viktorinos yra duomenų mokslo mokymo programos paskaitų pradžios ir pabaigos viktorinos, pateikiamos adresu https://aka.ms/datascience-beginners

## Išversto viktorinų rinkinio pridėjimas

Pridėkite viktorinos vertimą, sukurdami atitinkamas viktorinų struktūras `src/assets/translations` aplankuose. Kanoninės viktorinos yra `src/assets/translations/en`. Viktorinos suskirstytos į kelias grupes. Įsitikinkite, kad numeracija atitinka tinkamą viktorinos skyrių. Šioje mokymo programoje iš viso yra 40 viktorinų, skaičiuojant nuo 0.

Baigę versti, vertimo aplanke redaguokite failą index.js, kad importuotumėte visus failus pagal konvencijas, aprašytas `en`.

Redaguokite `index.js` failą aplanke `src/assets/translations` kad importuotumėte naujus išverstus failus.

Tada redaguokite šios programos išskleidžiamąjį sąrašą faile `App.vue` ir įtraukite savo kalbą. Lokalizuota santrumpa turi sutapti su jūsų kalbos aplanko pavadinimu.

Galiausiai, jei išverstose pamokose yra viktorinų nuorodų, redaguokite jas visas ir pridėkite šią lokalizaciją kaip užklausos parametrą: `?loc=fr` pavyzdžiui.



## Projekto paruošimas

Naudokite Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), arba 26+ ir npm.
Bendrieji pristatymo patikrinimai buvo vykdomi naudojant Node.js 22.24.0.
Vykdykite šias komandas iš `quiz-app`:

```sh
npm ci
```

### Sukompiliuoja ir automatiškai iš naujo įkelia programą kūrimo režimu

```sh
npm run serve
```

Atidarykite Vite pateiktą adresą, paprastai `http://localhost:5173`.

### Sukompiliuoja ir sumažina failų dydį gamybinei aplinkai

```sh
npm run build
```

### Patikrina failų stilių

```sh
npm run lint
```

Norėdami automatiškai ištaisyti klaidas, vykdykite `npm run lint -- --fix`.

### Paleidžia regresinius testus

```sh
npm test
npm audit
```

Testai patvirtina visus 40 anglų kalbos viktorinos ID ir atsakymų raktus, kiekvieno klausimo
neteisingo atsakymo/pakartotinio bandymo/užbaigimo elgseną, netinkamo ID atkūrimą, lokalės pasirinkimą,
Klausimai pateikiami pagal kiekvienos viktorinos
duomenis, o ne pagal iš anksto nustatytą klausimų skaičių. Užbaigus viktoriną, atsakymų mygtukai paslepiami.

### Konfigūracijos tinkinimas

Programoje naudojami Vue 3, Vue Router 4, vue-i18n 11 ir Vite. Žr.
[Vite konfigūracijos nuorodą](https://vite.dev/config/). Vue CLI ir Babel
nebereikalingi. Viktorinos duomenys ir toliau saugomi `src/assets/translations`; jie pateikiami
kaip paprastas tekstas, o ne kompiliuojami kaip vue-i18n pranešimų šablonai.

Numatytasis viešasis bazinis kelias yra `/`. Diegiant poantraštiniame kelyje, vykdykite
`npm run build -- --base=/quizzes/` (arba `npm run serve -- --base=/quizzes/`
vietiniam kūrimui). Maršrutizatoriaus istorija ir išteklių URL naudoja tą patį bazinį kelią.
Sukonfigūruokite prieglobą, kad ji pateiktų `index.html` istorijos maršrutams, pavyzdžiui, `/quiz/0`;
Diegiant poantraštiniame kelyje, šį atsarginį maršrutą taip pat apribokite tuo poantraštiniu keliu.
`public/staticwebapp.config.json` pateikia šakninio diegimo „Azure Static
Web Apps“ istorijos atsarginį maršrutą; ištekliai neįtraukiami, todėl trūkstami failai grąžina 404.
Diegiant poantraštiniame kelyje, pakeiskite prieglobos atsarginį maršrutą į `/quizzes/index.html`.
Pasenusi `routes.json` konfigūracija nenaudojama.
Įdiekite `dist`, o ne šaltinio aplanką. Sekami `dist` failai generuojami iš naujo
naudojant `npm run build`; po priklausomybių arba šaltinio pakeitimų sukurkite iš naujo.

`?loc=en`, `?loc=es`, o esamas dalinis `?loc=fr` vertimas lieka
palaikomas. Nežinomi arba pasikartojantys lokalės parametrai grąžinami į anglų kalbą.
Pradžios puslapio ir viktorinos nuorodos išsaugo pasirinktą lokalę.
Netinkami viktorinos ID rodo atkūrimo nuorodą, o ne tuščią viktorinos kortelę.

Iš saugyklos šakninio katalogo, `npm run test:browser` sukuria izoliuotas produkcinių
kopijas, skirtas `/` ir `/quizzes/`, patikrina tiesioginį įkėlimą ir pakartotinį įkėlimą naršyklėje Chromium, tada
patikrina Docsify šoninę juostą ir vietinius vaizdus. Pašalina savo kūrimo kopijas ir
sustabdo savo vietinį serverį net ir įvykus klaidai; jis niekada nepakeičia sekamų `dist` failų.
Docsify daliai reikia prieigos prie užfiksuotų CDN išteklių, esančių `index.html`.

Padėka: dėkojame originalios šios viktorinų programos versijos kūrėjams: https://github.com/arpan45/simple-quiz-vue

## Diegimas „Azure“ platformoje

Azure diegimas yra neprivalomas; mokymo programai ir vietinėms viktorinoms nereikia
mokamo debesijos ištekliaus. Pirmiausia peržiūrėkite pasirinktą planą, leidimus ir išlaidas.

Vadovaukitės dabartiniu [Azure Static Web Apps greitosios pradžios vadovu](https://learn.microsoft.com/azure/static-web-apps/getting-started)
kad prijungtumėte jūsų valdomą saugyklą. Šiai programai naudokite šiuos komponavimo parametrus:

| Nustatymas | Reikšmė |
| --- | --- |
| Programėlės vieta | `quiz-app` |
| API vieta | Palikite tuščią; ši viktorinos programėlė neturi API |
| Išvesties vieta | `dist` |
| Kūrimo komanda | `npm run build` |

Peržiūrėkite savo diegimui sugeneruotą darbo eigą, o ne kopijuokite seną
darbo eigos šabloną. Diegimo kredencialus laikykite „GitHub Actions“ paslaptyse, niekada
šaltinio failuose ar bloknotų išvestyse. Naudokite palaikomą Node.js versiją, aprašytą
aukščiau, ir įdiekite priklausomybes naudodami `npm ci`.

Kūrimo procesas nukopijuoja `public/staticwebapp.config.json` į `dist`. Žr. dabartinį
[konfigūracijos vadovą](https://learn.microsoft.com/azure/static-web-apps/configuration)
apie navigacijos atsarginį veikimą ir diegimą po kelio prefiksu. Įdiegę atidarykite ir
iš naujo įkelkite tiesioginį viktorinos URL, pvz. `/quiz/0?loc=en`; patikrinkite, ar nerastų išteklių URL
grąžina 404, o ne HTML pradinį puslapį.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->