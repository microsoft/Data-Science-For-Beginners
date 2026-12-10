# Veszélyes viszonyok adatvizualizációs projekt

A kezdéshez telepítsd az npm-et és a Node.js **20.19+ vagy 22.12+** verzióját. Telepítsd a függőségeket (`npm ci`), majd futtasd helyben a projektet (`npm run serve`).

## Projekt beállítása
```
npm ci
```

### Fordítás és hot reload a fejlesztéshez
```
npm run serve
```

### Fordítás és tömörítés az éles környezethez
```
npm run build
```

### Kód ellenőrzése ESLinttel
```
npm run lint
```

### Konfiguráció testreszabása
Lásd a [Vite konfigurációs útmutatóját](https://vite.dev/config/).
A fejlesztői szerver csak a localhost címen figyel. Az éles fájlok ide kerülnek: `dist`.
A Vue kompatibilitási buildje működőképesen tartja a lecke `vue-d3-network` komponensét
anélkül, hogy megtartaná az elavult Vue CLI függőségi láncot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->