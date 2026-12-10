# Projekt vizualizace dat Dangerous Liaisons

Začněte instalací npm a Node.js **20.19+ nebo 22.12+**. Nainstalujte závislosti (`npm ci`) a potom spusťte projekt lokálně (`npm run serve`).

## Nastavení projektu
```
npm ci
```

### Kompilace a automatické obnovování při vývoji
```
npm run serve
```

### Kompilace a minimalizace pro produkční prostředí
```
npm run build
```

### Kontrola kódu pomocí ESLintu
```
npm run lint
```

### Úprava konfigurace
Viz [referenční příručka ke konfiguraci Vite](https://vite.dev/config/).
Vývojový server naslouchá pouze na localhostu. Produkční soubory se zapisují do `dist`.
Kompatibilní sestavení Vue zajišťuje, že komponenta `vue-d3-network` v lekci funguje
bez zachování zastaralého řetězce závislostí Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->