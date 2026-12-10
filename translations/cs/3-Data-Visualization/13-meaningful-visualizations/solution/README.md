# Projekt vizualizace dat Nebezpečné známosti

Začněte instalací npm a Node.js **20.19+ or 22.12+**. Nainstalujte závislosti (`npm ci`) a potom spusťte projekt lokálně (`npm run serve`).

## Nastavení projektu
```
npm ci
```

### Kompiluje a automaticky znovu načítá při vývoji
```
npm run serve
```

### Kompiluje a minimalizuje pro produkční prostředí
```
npm run build
```

### Kontroluje kód pomocí ESLint
```
npm run lint
```

### Přizpůsobení konfigurace
Viz [referenční příručka ke konfiguraci Vite](https://vite.dev/config/).
Vývojový server naslouchá pouze na localhostu. Produkční soubory se zapisují do `dist`.
Kompatibilní sestavení Vue zajišťuje funkčnost komponenty `vue-d3-network` v lekci
bez nutnosti zachovat zastaralý řetězec závislostí Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->