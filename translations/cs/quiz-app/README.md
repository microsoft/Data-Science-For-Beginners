# Kvízy

Tyto kvízy jsou kvízy přednášejícími a po přednášce pro osnovy datové vědy na https://aka.ms/datascience-beginners
## Přidání přeložené sady kvízů

Přidejte překlad kvízů vytvořením odpovídajících struktur kvízů ve složkách `assets/translations` . Kanonické kvízy jsou v `assets/translations/en`. Kvízy jsou rozdělené do několika skupin. Dbejte na to, aby číslování odpovídalo správné části kvízu. V těchto osnovách je celkem 40 kvízů a číslování začíná od 0.

Po úpravě překladů upravte soubor index.js ve složce s překlady a naimportujte všechny soubory podle konvencí uvedených v `en`.

Upravte soubor `index.js` ve složce `assets/translations` a naimportujte nové přeložené soubory.

Poté upravte rozbalovací nabídku v `App.vue` této aplikaci a přidejte svůj jazyk. Zkratku lokalizace slaďte s názvem složky svého jazyka.

Nakonec upravte všechny odkazy na kvízy v přeložených lekcích, pokud nějaké jsou, aby jako parametr dotazu obsahovaly tuto lokalizaci: `?loc=fr` například.



## Nastavení projektu

Použijte Node.js 22.13.0+ (22.x), 24+ (24.x), případně 26+ a npm.
Tyto příkazy spusťte z `quiz-app`:

```sh
npm ci
```

### Zkompiluje aplikaci a spustí ji s automatickým načítáním změn pro vývoj

```
npm run serve
```

### Zkompiluje aplikaci a minifikuje ji pro produkční prostředí

```
npm run build
```

### Kontroluje soubory pomocí linteru

```sh
npm run lint
```

Pro automatické opravy spusťte `npm run lint -- --fix`.

### Spustí regresní testy

```sh
npm test
npm audit
```

Testy pokrývají směrování kvízů, výběr lokalizace, zpětnou vazbu k odpovědím a dokončení.

### Úprava konfigurace

Aplikace používá Vue 3, Vue Router 4, vue-i18n 11 a Vite. Podívejte se na
[referenční příručku ke konfiguraci Vite](https://vite.dev/config/). Vue CLI a Babel už
nejsou potřeba. Data kvízů zůstávají v `src/assets/translations`; vykreslují se
jako prostý text, nikoli jako šablony zpráv kompilované pomocí vue-i18n.

Výchozí veřejná základní cesta je `/`. Chcete-li aplikaci nasadit do podcesty, spusťte
`npm run build -- --base=/quizzes/` (nebo `npm run serve -- --base=/quizzes/`
pro místní vývoj). Historie routeru a adresy URL prostředků používají stejnou základní cestu.
Nakonfigurujte hostitele tak, aby pro historii tras, jako je `index.html` , poskytoval `/quiz/0`;
Při nasazení do podcesty omezte tento fallback také na danou podcestu.
Stávající `public/routes.json` a favicon se beze změn kopírují do `dist` .
Nasaďte `dist`, nikoli zdrojovou složku. Sledované soubory `dist` se znovu generují
pomocí `npm run build`; po změnách závislostí nebo zdrojového kódu proveďte nový build.

`?loc=en`, `?loc=es`, a stávající částečný překlad `?loc=fr` zůstávají podporovány.
Neznámé nebo opakované parametry lokalizace přejdou zpět na angličtinu.
Odkazy na domovskou stránku a kvízy zachovávají vybranou lokalizaci.

Poděkování: Děkujeme autorovi původní verze této aplikace pro kvízy: https://github.com/arpan45/simple-quiz-vue

## Nasazení do Azure

Tady je podrobný návod, který vám pomůže začít:

1. Vytvořte fork repozitáře na GitHubu
Zajistěte, aby se kód vaší statické webové aplikace nacházel ve vašem repozitáři na GitHubu. Vytvořte fork tohoto repozitáře.

2. Vytvořte statickou webovou aplikaci Azure
- Vytvořte si [účet Azure](http://azure.microsoft.com)
- Přejděte na [portál Azure](https://portal.azure.com) 
- Klikněte na „Vytvořit prostředek“ a vyhledejte „Static Web App“.
- Klikněte na „Vytvořit“.

3. Nakonfigurujte statickou webovou aplikaci
- Základy: Předplatné: Vyberte své předplatné Azure.
- Skupina prostředků: Vytvořte novou skupinu prostředků nebo použijte existující.
- Název: Zadejte název své statické webové aplikace.
- Oblast: Vyberte oblast, která je nejblíže vašim uživatelům.

- #### Podrobnosti o nasazení:
- Zdroj: Vyberte „GitHub“.
- Účet GitHub: Povolte Azure přístup ke svému účtu GitHub.
- Organizace: Vyberte svou organizaci na GitHubu.
- Repozitář: Vyberte repozitář obsahující vaši statickou webovou aplikaci.
- Větev: Vyberte větev, ze které chcete nasazovat.

- #### Podrobnosti o sestavení:
- Předvolby sestavení: Vyberte framework, ve kterém je vaše aplikace vytvořena (např. React, Angular, Vue atd.).
- Umístění aplikace: Zadejte složku obsahující kód aplikace (např. / pokud se nachází v kořenové složce).
- Umístění API: Pokud máte API, zadejte jeho umístění (volitelné).
- Umístění výstupu: Zadejte složku, do které se generuje výstup sestavení (např. build nebo dist).

4. Zkontrolujte a vytvořte
Zkontrolujte nastavení a klikněte na „Vytvořit“. Azure nastaví potřebné prostředky a vytvoří ve vašem repozitáři pracovní postup GitHub Actions.

5. Pracovní postup GitHub Actions
Azure ve vašem repozitáři automaticky vytvoří soubor pracovního postupu GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Tento pracovní postup zajistí sestavení a nasazení.

6. Sledování nasazení
Přejděte na kartu „Actions“ ve svém repozitáři na GitHubu.
Měli byste vidět spuštěný pracovní postup. Ten sestaví a nasadí vaši statickou webovou aplikaci do Azure.
Po dokončení pracovního postupu bude vaše aplikace dostupná na uvedené adrese URL Azure.

### Příklad souboru pracovního postupu

Takhle může vypadat soubor pracovního postupu GitHub Actions:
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

### Další zdroje
- [Dokumentace ke službě Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentace ke GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->