# Kvízek

Ezek az adattudományi tananyag előadások előtti és utáni kvízei, itt: https://aka.ms/datascience-beginners

## Lefordított kvízkészlet hozzáadása

Kvízfordítás hozzáadásához hozzon létre megfelelő kvízstruktúrákat a `src/assets/translations` mappákban. Az eredeti kvízek itt találhatók: `src/assets/translations/en`. A kvízek több csoportra vannak bontva. Ügyeljen arra, hogy a számozás a megfelelő kvízszakaszhoz igazodjon. Ebben a tananyagban összesen 40 kvíz található, a számozás 0-tól kezdődik.

A fordítások szerkesztése után módosítsa a fordítási mappában lévő index.js fájlt, és importálja az összes fájlt az itt követett szabályok szerint: `en`.

Szerkeszd a `index.js` fájlt ebben: `src/assets/translations` az újonnan lefordított fájlok importálásához.

Ezután szerkessze az alkalmazásban található legördülő menüt itt: `App.vue` és adja hozzá a nyelvet. A nyelv rövidítése egyezzen meg a hozzá tartozó mappa nevével.

Végül a lefordított leckékben található összes kvízhivatkozást módosítsa úgy, hogy a lokalizációt lekérdezési paraméterként tartalmazza: `?loc=fr` például.



## A projekt beállítása

Használj Node.js 22.22.2+ verziót (22.x), 24.15.0+ (24.x), vagy 26+ verziót és npm-et.
A közös átadási ellenőrzéseket Node.js 22.24.0-val futtattuk.
Ezeket a parancsokat innen futtasd `quiz-app`:

```sh
npm ci
```

### Fordítás és automatikus újratöltés fejlesztéshez

```sh
npm run serve
```

Nyissa meg a Vite által kiírt címet, általában `http://localhost:5173`.

### Fordítás és tömörítés éles környezethez

```sh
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

A tesztek ellenőrzik mind a 40 angol kvízazonosítót és válaszkulcsot, valamint minden kérdés
helytelen válasz utáni/újrapróbálkozási/és befejezési viselkedését, az érvénytelen azonosítók kezelését, a nyelvválasztást,
az útvonalak újrafelhasználását és a telepítési alapútvonalakat. A kérdések az egyes kvízek
adatai szerint következnek, nem rögzített kérdésszám alapján. A befejezéskor a válaszgombok eltűnnek.

### A konfiguráció testreszabása

Az alkalmazás Vue 3, Vue Router 4, vue-i18n 11 és Vite használatával készült. Lásd a
[Vite konfigurációs útmutatóját](https://vite.dev/config/). A Vue CLI és a Babel
már nem szükséges. A kvízadatok továbbra is itt találhatók: `src/assets/translations`; ezeket az alkalmazás
egyszerű szövegként jeleníti meg, nem pedig vue-i18n üzenetsablonként fordítja le.

Az alapértelmezett nyilvános alapútvonal `/`. Alköknyvtárba történő telepítéshez futtasd
`npm run build -- --base=/quizzes/` (vagy `npm run serve -- --base=/quizzes/`
helyi fejlesztéshez). Az útválasztó előzménykezelése és az eszközök URL-jei ugyanezt az alapútvonalat használják.
Állítsd be a gazdagépet úgy, hogy kiszolgálja `index.html` az olyan előzményútvonalakat, mint `/quiz/0`;
alkönyvtárba történő telepítés esetén ezt a tartalék útvonalat is korlátozd az alkönyvtárra.
`public/staticwebapp.config.json` biztosítja a gyökértelepítéshez tartozó Azure Static
Web Apps előzményútvonal-tartalékát; az eszközök kizártak, ezért a hiányzó fájlok 404-es hibát adnak.
Alkönyvtárba történő telepítés esetén módosítsd a gazdagép tartalék útvonalát erre `/quizzes/index.html`.
Az elavult `routes.json` konfigurációt nem használja a rendszer.
Telepítsd a `dist`, ne a forrásmappát. A verziókövetett `dist` fájlok újragenerálódnak
a `npm run build`futtatásával; a függőségek vagy a forráskód módosítása után építsd újra.

`?loc=en`, `?loc=es`, és a meglévő részleges `?loc=fr` fordítások továbbra is
támogatottak. Az ismeretlen vagy ismétlődő nyelvi paraméterek esetén az angol nyelv az alapértelmezett.
A kezdőlapra és a kvízre mutató hivatkozások megőrzik a kiválasztott nyelvi beállítást.
Érvénytelen kvízazonosítók esetén üres kvízkártya helyett helyreállítási hivatkozás jelenik meg.

A tároló gyökeréből, `npm run test:browser` elkülönített éles környezetű másolatokat készít
a következőkhöz: `/` és `/quizzes/`, ellenőrzi a közvetlen betöltést és újratöltést a Chromiumban, majd
ellenőrzi a Docsify oldalsávját és a helyi képeket. Eltávolítja a buildmásolatait, és
hiba esetén is leállítja a helyi szerverét; soha nem cseréli le a verziókövetett `dist` fájlokat.
A Docsify-részhez hozzáférés szükséges a rögzített CDN-eszközökhöz, amelyek a `index.html`.

Köszönet a kvízalkalmazás eredeti verziójáért: https://github.com/arpan45/simple-quiz-vue

## Telepítés az Azure-ba

Az Azure üzembe helyezése nem kötelező; a tananyaghoz és a helyi kvízekhez nincs szükség egy
fizetős felhő-erőforrásra. Először ellenőrizd a kiválasztott csomagot, a jogosultságokat és a költségeket.

Kövesd az aktuális [Azure Static Web Apps rövid útmutatóját](https://learn.microsoft.com/azure/static-web-apps/getting-started)
egy általad felügyelt adattár csatlakoztatásához. Az alkalmazáshoz az alábbi buildbeállításokat használd:

| Beállítás | Érték |
| --- | --- |
| Alkalmazás helye | `quiz-app` |
| API helye | Hagyja üresen; ennek a kvízalkalmazásnak nincs API-ja |
| Kimenet helye | `dist` |
| Build parancs | `npm run build` |

Tekintsd át a telepítéshez generált munkafolyamatot ahelyett, hogy egy régi
munkafolyamat-sablont másolnál. A telepítéshez használt hitelesítő adatokat a GitHub Actions titkai között tárold, soha ne
a forrásfájlokban vagy a notebookok kimeneteiben. Használd a fent leírt, támogatott Node.js-verziót,
és telepítsd a függőségeket ezzel: `npm ci`.

A build átmásolja `public/staticwebapp.config.json` ide `dist`. Tekintse meg az aktuális
[konfigurációs referenciát](https://learn.microsoft.com/azure/static-web-apps/configuration)
a navigációs tartalékmegoldáshoz és az alkönyvtáras telepítésekhez. A telepítés után nyisson meg és
töltsön újra egy közvetlen kvíz-URL-t, például `/quiz/0?loc=en`; ellenőrizze, hogy a hiányzó erőforrások URL-jei
404-et adjanak vissza, ne pedig a HTML belépési pontot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->