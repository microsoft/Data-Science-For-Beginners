# Kvízek

Ezek az adattudományi tananyag előadások előtti és utáni kvízei, itt: https://aka.ms/datascience-beginners
## Lefordított kvízkészlet hozzáadása

Kvízfordítás hozzáadásához hozza létre a megfelelő kvízstruktúrákat a `assets/translations` mappákban. Az eredeti kvízek itt találhatók: `assets/translations/en`. A kvízek több csoportra vannak osztva. Ügyeljen arra, hogy a számozás megfeleljen a megfelelő kvízszakasznak. A tananyag összesen 40 kvízt tartalmaz, a számozás 0-tól kezdődik.

A fordítások szerkesztése után módosítsa a fordítási mappában lévő index.js fájlt, és importálja az összes fájlt az itt követett szabályok szerint: `en`.

Szerkessze a `index.js` fájlt itt: `assets/translations` az újonnan lefordított fájlok importálásához.

Ezután szerkessze az alkalmazásban található legördülő menüt itt: `App.vue` és adja hozzá a nyelvet. A nyelv rövidítése egyezzen meg a hozzá tartozó mappa nevével.

Végül a lefordított leckékben található összes kvízhivatkozást módosítsa úgy, hogy a lokalizációt lekérdezési paraméterként tartalmazza: `?loc=fr` például.



## A projekt beállítása

Használjon Node.js 22.13.0+ (22.x), 24+ (24.x), vagy 26+ verziót és npm-et.
Futtassa ezeket a parancsokat innen: `quiz-app`:

```sh
npm ci
```

### Fordítás és automatikus újratöltés fejlesztéshez

```
npm run serve
```

### Fordítás és tömörítés éles környezethez

```
npm run build
```

### Fájlok statikus ellenőrzése

```sh
npm run lint
```

Az automatikus javításokhoz futtassa ezt: `npm run lint -- --fix`.

### Regressziós tesztek futtatása

```sh
npm test
npm audit
```

A tesztek a kvízek útvonalkezelését, a nyelv kiválasztását, a válaszokra adott visszajelzést és a kvízek befejezését ellenőrzik.

### A konfiguráció testreszabása

Az alkalmazás Vue 3, Vue Router 4, vue-i18n 11 és Vite használatával készült. Lásd a
[Vite konfigurációs útmutatóját](https://vite.dev/config/). A Vue CLI és a Babel
már nem szükséges. A kvízadatok továbbra is itt találhatók: `src/assets/translations`; ezeket az alkalmazás
egyszerű szövegként jeleníti meg, nem pedig vue-i18n üzenetsablonként fordítja le.

Az alapértelmezett nyilvános alapútvonal: `/`. Alútvonalra történő telepítéshez futtassa ezt:
`npm run build -- --base=/quizzes/` (vagy `npm run serve -- --base=/quizzes/`
helyi fejlesztéshez). Az útválasztó előzményei és az erőforrások URL-címei ugyanezt az alapútvonalat használják.
Állítsa be a kiszolgálót úgy, hogy ezt szolgálja ki: `index.html` az előzményalapú útvonalakhoz, például: `/quiz/0`;
alútvonalra történő telepítéskor ezt a tartalék megoldást is korlátozza az alútvonalra.
A meglévő `public/routes.json` és a favicon változtatás nélkül ide másolódik: `dist` .
Ezt telepítse: `dist`, ne a forrásmappát. A verziókövetett `dist` fájlok újragenerálásához
használja ezt: `npm run build`; a függőségek vagy a forrás módosítása után készítsen új buildet.

`?loc=en`, `?loc=es`, valamint a meglévő, részleges `?loc=fr` fordítás továbbra is
támogatott. Ismeretlen vagy ismétlődő nyelvi paraméterek esetén az alkalmazás az angolra vált.
A kezdőlapra és a kvízekre mutató hivatkozások megőrzik a kiválasztott nyelvet.

Köszönet a kvízalkalmazás eredeti verziójáért: https://github.com/arpan45/simple-quiz-vue

## Telepítés az Azure-ba

Az alábbi lépésenkénti útmutató segít az indulásban:

1. GitHub-adattár elágaztatása
Győződjön meg arról, hogy a statikus webalkalmazás kódja a GitHub-adattárában található. Készítsen egy forkot erről az adattárról.

2. Azure Static Web App létrehozása
- Hozzon létre egy [Azure-fiókot](http://azure.microsoft.com)
- Nyissa meg az [Azure portált](https://portal.azure.com) 
- Kattintson a „Create a resource” gombra, és keressen rá a „Static Web App” kifejezésre.
- Kattintson a „Create” gombra.

3. A Static Web App konfigurálása
- Basics: Subscription: Válassza ki az Azure-előfizetését.
- Resource Group: Hozzon létre új erőforráscsoportot, vagy használjon egy meglévőt.
- Name: Adja meg a statikus webalkalmazás nevét.
- Region: Válassza ki a felhasználóihoz legközelebbi régiót.

- #### Deployment Details:
- Source: Válassza a „GitHub” lehetőséget.
- GitHub Account: Engedélyezze, hogy az Azure hozzáférjen a GitHub-fiókjához.
- Organization: Válassza ki a GitHub-szervezetét.
- Repository: Válassza ki a statikus webalkalmazást tartalmazó adattárat.
- Branch: Válassza ki azt az ágat, amelyből telepíteni szeretne.

- #### Build Details:
- Build Presets: Válassza ki az alkalmazásához használt keretrendszert (például React, Angular, Vue stb.).
- App Location: Adja meg az alkalmazás kódját tartalmazó mappát (például / ha a gyökérkönyvtárban található).
- API Location: Ha rendelkezik API-val, adja meg annak helyét (opcionális).
- Output Location: Adja meg azt a mappát, amelyben a build kimenete létrejön (például build vagy dist).

4. Ellenőrzés és létrehozás
Ellenőrizze a beállításokat, majd kattintson a „Create” gombra. Az Azure létrehozza a szükséges erőforrásokat és egy GitHub Actions-munkafolyamatot az adattárában.

5. GitHub Actions-munkafolyamat
Az Azure automatikusan létrehoz egy GitHub Actions-munkafolyamatfájlt az adattárában (.github/workflows/azure-static-web-apps-<name>.yml). Ez a munkafolyamat kezeli a buildelési és telepítési folyamatot.

6. A telepítés nyomon követése
Nyissa meg GitHub-adattárában az „Actions” lapot.
Egy futó munkafolyamatot kell látnia. Ez elkészíti és telepíti a statikus webalkalmazást az Azure-ba.
A munkafolyamat befejezése után az alkalmazás elérhető lesz a megadott Azure URL-címen.

### Példa munkafolyamatfájlra

Íme egy példa arra, hogyan nézhet ki a GitHub Actions-munkafolyamatfájl:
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

### További források
- [Az Azure Static Web Apps dokumentációja](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [A GitHub Actions dokumentációja](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->