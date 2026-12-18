# Projekt vizualizace dat Nebezpečné známosti

Použijte podporovanou verzi Node.js z profilu platného pro celý repozitář v [INSTALLATION.md](../../../INSTALLATION.md), která také splňuje požadavek této aplikace na verzi enginu. npm je součástí Node.js. Následující příkazy spusťte z tohoto `solution` adresáře.

## Nastavení projektu

```shell
npm ci
```

### Kompiluje a automaticky znovu načítá při vývoji

```shell
npm run serve
```

### Kompiluje a minimalizuje pro produkční prostředí

```shell
npm run build
```

### Kontroluje kód pomocí ESLint

```shell
npm run lint
```

### Přizpůsobení konfigurace

Viz [referenční příručka ke konfiguraci Vite](https://vite.dev/config/).
Vývojový server naslouchá pouze na localhostu. Produkční soubory se zapisují do `dist`.
Kompatibilní sestavení Vue zajišťuje funkčnost komponenty `vue-d3-network` v lekci
bez nutnosti zachovat zastaralý řetězec závislostí Vue CLI.

### Ověřte graf

Spusťte `npm test` zde pro ověření identity v obou datových sadách (176 písmen a 15 znaků včetně písmene 1) a odmítání neznámých názvů. Část výchozího řešení `createLinks()` zůstává cvičením. Adaptér D3 kopíruje uzly a spojení do nereaktivního stavu simulace, takže aktualizace souřadnic D3 opakovaně nespouštějí sledovače vstupů Vue; jeho callback tick obnovuje vykreslený graf a při odmountování zastaví simulaci.

Pro kontroly v prohlížeči připravte Chromium pro Playwright pomocí schváleného postupu instalace prohlížeče. Můžete nasměrovat `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` na existující spustitelný soubor Chromium místo jeho stažení. V kořeni repozitáře sestavte obě aplikace mimo výstupní adresáře zdrojového kódu a potom spusťte:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Test spustí server dostupný pouze přes loopback, blokuje externí požadavky prohlížeče a kontroluje uzly/odkazy, animaci, změnu velikosti a ukončení, ukládá snímky obrazovky do `3-Data-Visualization/artifacts`, a zavře prohlížeč i server. Před sestavením nainstalujte závislosti v obou adresářích aplikace; Playwright je vývojovou závislostí pouze řešení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->