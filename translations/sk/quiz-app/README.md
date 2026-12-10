# Kvízy

Tieto kvízy sú určené pred prednáškami a po nich v rámci učebného programu dátovej vedy na https://aka.ms/datascience-beginners
## Pridanie sady preložených kvízov

Preklad kvízov pridáte vytvorením zodpovedajúcich štruktúr kvízov v `assets/translations` priečinkoch. Východiskové kvízy sa nachádzajú v `assets/translations/en`. Kvízy sú rozdelené do niekoľkých skupín. Dbajte na to, aby číslovanie zodpovedalo príslušnej časti kvízov. V tomto učebnom programe je celkovo 40 kvízov a číslovanie začína od 0.

Po úprave prekladov upravte súbor index.js v priečinku prekladu tak, aby importoval všetky súbory podľa konvencií v `en`.

Upravte súbor `index.js` v `assets/translations` tak, aby importoval nové preložené súbory.

Potom upravte rozbaľovaciu ponuku v `App.vue` v tejto aplikácii a pridajte svoj jazyk. Skratku lokalizácie zosúlaďte s názvom priečinka pre daný jazyk.

Nakoniec upravte všetky odkazy na kvízy v preložených lekciách, ak existujú, tak, aby obsahovali túto lokalizáciu ako parameter dopytu: `?loc=fr` napríklad.



## Nastavenie projektu

Použite Node.js 22.13.0+ (22.x), 24+ (24.x)alebo 26+ a npm.
Tieto príkazy spustite z `quiz-app`:

```sh
npm ci
```

### Kompiluje a priebežne obnovuje aplikáciu počas vývoja

```
npm run serve
```

### Kompiluje a minifikuje aplikáciu na produkčné nasadenie

```
npm run build
```

### Kontroluje súbory pomocou lintera

```sh
npm run lint
```

Ak chcete chyby opraviť automaticky, spustite `npm run lint -- --fix`.

### Spúšťa regresné testy

```sh
npm test
npm audit
```

Testy pokrývajú smerovanie kvízov, výber jazyka, spätnú väzbu k odpovediam a dokončenie kvízu.

### Prispôsobenie konfigurácie

Aplikácia používa Vue 3, Vue Router 4, vue-i18n 11 a Vite. Pozrite si
[referenčnú dokumentáciu konfigurácie Vite](https://vite.dev/config/). Vue CLI a Babel
už nie sú potrebné. Údaje kvízov zostávajú v `src/assets/translations`; vykresľujú sa
ako obyčajný text, nie ako kompilované šablóny správ vue-i18n.

Predvolená verejná základná cesta je `/`. Pri nasadení do podcesty spustite
`npm run build -- --base=/quizzes/` (alebo `npm run serve -- --base=/quizzes/`
na lokálny vývoj). História smerovača a URL adries zdrojov používajú tú istú základnú cestu.
Nakonfigurujte server tak, aby poskytoval `index.html` pre trasy histórie, napríklad `/quiz/0`;
pri nasadení do podcesty obmedzte aj tento záložný mechanizmus na danú podcestu.
Existujúci súbor `public/routes.json` a favicon sa skopírujú do `dist` bez zmien.
Nasaďte `dist`, nie zdrojový priečinok. Sledované súbory `dist` sa znovu generujú
pomocou `npm run build`; po zmene závislostí alebo zdrojového kódu zostavu znovu vytvorte.

`?loc=en`, `?loc=es`a existujúci čiastočný `?loc=fr` preklad zostávajú
podporované. Pri neznámych alebo opakovaných parametroch jazyka sa použije angličtina.
Odkazy na domovskú stránku a kvízy zachovávajú vybraný jazyk.

Poďakovanie: Ďakujeme za pôvodnú verziu tejto kvízovej aplikácie: https://github.com/arpan45/simple-quiz-vue

## Nasadenie do Azure

Tu je podrobný návod, ktorý vám pomôže začať:

1. Vytvorte fork repozitára GitHub
Uistite sa, že kód vašej statickej webovej aplikácie je vo vašom repozitári GitHub. Vytvorte fork tohto repozitára.

2. Vytvorte Azure Static Web App
- Vytvorte si [účet Azure](http://azure.microsoft.com)
- Prejdite na [portál Azure](https://portal.azure.com) 
- Kliknite na „Create a resource“ a vyhľadajte „Static Web App“.
- Kliknite na „Create“.

3. Nakonfigurujte Static Web App
- Basics: Subscription: Vyberte svoje predplatné Azure.
- Resource Group: Vytvorte novú skupinu zdrojov alebo použite existujúcu.
- Name: Zadajte názov svojej statickej webovej aplikácie.
- Region: Vyberte oblasť najbližšiu vašim používateľom.

- #### Podrobnosti nasadenia:
- Source: Vyberte „GitHub“.
- GitHub Account: Povoľte Azure prístup k svojmu účtu GitHub.
- Organization: Vyberte svoju organizáciu GitHub.
- Repository: Vyberte repozitár obsahujúci vašu statickú webovú aplikáciu.
- Branch: Vyberte vetvu, z ktorej chcete aplikáciu nasadiť.

- #### Podrobnosti zostavenia:
- Build Presets: Vyberte framework, pomocou ktorého je vaša aplikácia vytvorená (napr. React, Angular, Vue atď.).
- App Location: Zadajte priečinok obsahujúci kód vašej aplikácie (napr. / ak sa nachádza v koreňovom priečinku).
- API Location: Ak máte API, zadajte jeho umiestnenie (voliteľné).
- Output Location: Zadajte priečinok, do ktorého sa generuje výstup zostavenia (napr. build alebo dist).

4. Skontrolujte nastavenia a vytvorte aplikáciu
Skontrolujte nastavenia a kliknite na „Create“. Azure nastaví potrebné zdroje a vytvorí pracovný postup GitHub Actions vo vašom repozitári.

5. Pracovný postup GitHub Actions
Azure automaticky vytvorí súbor pracovného postupu GitHub Actions vo vašom repozitári (.github/workflows/azure-static-web-apps-<name>.yml). Tento pracovný postup zabezpečí zostavenie a nasadenie.

6. Sledujte nasadenie
Prejdite na kartu „Actions“ vo svojom repozitári GitHub.
Mali by ste vidieť spustený pracovný postup. Ten zostaví a nasadí vašu statickú webovú aplikáciu do Azure.
Po dokončení pracovného postupu bude vaša aplikácia dostupná na pridelenej URL adrese Azure.

### Príklad súboru pracovného postupu

Tu je príklad toho, ako môže vyzerať súbor pracovného postupu GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Ďalšie zdroje
- [Dokumentácia Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentácia GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->