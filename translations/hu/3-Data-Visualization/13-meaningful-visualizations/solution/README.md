# Veszélyes viszonyok adatvizualizációs projekt

Az [INSTALLATION.md](../../../INSTALLATION.md)fájlban található, a tárház egészére érvényes profilban megadott támogatott Node.js-kiadást használd, amely megfelel az alkalmazás motorverzió-követelményének is. Az npm a Node.js része. Futtasd a következő parancsokat ebből a `solution` könyvtárból.

## Projekt beállítása

```shell
npm ci
```

### Fordítás és hot reload a fejlesztéshez

```shell
npm run serve
```

### Fordítás és tömörítés az éles környezethez

```shell
npm run build
```

### Kód ellenőrzése ESLinttel

```shell
npm run lint
```

### Konfiguráció testreszabása

Lásd a [Vite konfigurációs útmutatóját](https://vite.dev/config/).
A fejlesztői szerver csak a localhost címen figyel. Az éles fájlok ide kerülnek: `dist`.
A Vue kompatibilitási buildje működőképesen tartja a lecke `vue-d3-network` komponensét
anélkül, hogy megtartaná az elavult Vue CLI függőségi láncot.

### A gráf ellenőrzése

Futtasd `npm test` itt mindkét adathalmazon végzett azonosság-ellenőrzésekhez (176 betű és 15 karakter, beleértve az 1-es betűt is) és az ismeretlen nevek elutasításához. A kezdő `createLinks()` megvalósítása továbbra is feladat. A D3-adapter a csomópontokat és az éleket nem reaktív szimulációs állapotba másolja, így a D3 koordinátafrissítései nem váltják ki ismételten a Vue bemeneti figyelőit; a tick visszahívása frissíti a megjelenített gráfot, az unmount pedig leállítja a szimulációt.

Böngésző-ellenőrzésekhez készítsd elő a Playwright Chromiumot a jóváhagyott böngészőtelepítési folyamatod szerint. Megadhatsz `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` egy meglévő Chromium-végrehajtható fájlt is a letöltés helyett. Az adattár gyökeréből készítsd el mindkét alkalmazást a forráskimeneti könyvtárakon kívül, majd futtasd:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

A teszt elindít egy kizárólag loopback kapcsolatokra korlátozott kiszolgálót, blokkolja a külső böngészőkérelmeket, ellenőrzi a csomópontokat/és a hivatkozásokat, az animációt, az átméretezést és a takarítást, a képernyőképeket pedig ide menti: `3-Data-Visualization/artifacts`, majd bezárja a böngészőt és a kiszolgálót. A buildelés előtt telepítsd a függőségeket mindkét alkalmazáskönyvtárban; a Playwright kizárólag a megoldás fejlesztési függősége.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->