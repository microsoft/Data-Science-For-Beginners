# Veszélyes kapcsolatok adatvizualizációs projekt

Használjon támogatott Node.js-kiadást az adattár egészére érvényes profilból, amelyet az [INSTALLATION.md](../../../INSTALLATION.md)fájlban talál; ez a kiadás az alkalmazás Node.js-verziókövetelményének is megfelel. Az npm a Node.js része. Futtassa a következő parancsokat ebből a `starter` könyvtárból.

## Projekt beállítása

```shell
npm ci
```

### Fordítás és hot reload fejlesztéshez

```shell
npm run serve
```

### Fordítás és minifikálás éles környezethez

```shell
npm run build
```

### Kódellenőrzés ESLinttel

```shell
npm run lint
```

### Konfiguráció testreszabása

Lásd a [Vite konfigurációs hivatkozását](https://vite.dev/config/).
A fejlesztői szerver csak a localhoston figyel. Az éles fájlok ide kerülnek: `dist`.
A Vue kompatibilitási buildje működőképesen tartja a lecke `vue-d3-network` komponensét
anélkül, hogy megtartaná az elavult Vue CLI-függőségi láncot.

`createLinks()` a `src/components/Nodes.vue` szándékosan befejezetlen: a kezdőváltozat 15 elszigetelt karaktercsomópontot jelenít meg, amíg meg nem valósítod. Kövesd a [lecke identitásbiztos algoritmusát](../README.md); a referenciamegoldásban 176 hivatkozás van. Lásd a [megoldás-ellenőrzési útmutatót](../solution/README.md#validate-the-graph) az adatkészlet- és böngészőellenőrzésekhez, amelyek mindkét alkalmazásban közösek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->