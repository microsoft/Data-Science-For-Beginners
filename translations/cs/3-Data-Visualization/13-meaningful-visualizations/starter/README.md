# Projekt vizualizace dat Dangerous Liaisons

Použijte podporovanou verzi Node.js z profilu platného pro celý repozitář v [INSTALLATION.md](../../../INSTALLATION.md), která také splňuje požadavek této aplikace na verzi engine. npm je součástí Node.js. Následující příkazy spusťte z tohoto `starter` adresáře.

## Nastavení projektu

```shell
npm ci
```

### Kompilace a automatické obnovování při vývoji

```shell
npm run serve
```

### Kompilace a minimalizace pro produkční prostředí

```shell
npm run build
```

### Kontrola kódu pomocí ESLintu

```shell
npm run lint
```

### Úprava konfigurace

Viz [referenční příručka ke konfiguraci Vite](https://vite.dev/config/).
Vývojový server naslouchá pouze na localhostu. Produkční soubory se zapisují do `dist`.
Kompatibilní sestavení Vue zajišťuje, že komponenta `vue-d3-network` v lekci funguje
bez zachování zastaralého řetězce závislostí Vue CLI.

`createLinks()` in `src/components/Nodes.vue` je záměrně nedokončené: výchozí verze zobrazuje 15 izolovaných znakových uzlů, dokud ji neimplementujete. Řiďte se [algoritmem lekce zachovávajícím identitu](../README.md); referenční řešení obsahuje 176 odkazů. Viz [pokyny k ověření řešení](../solution/README.md#validate-the-graph) pro kontrolu datové sady a prohlížeče, které jsou společné pro obě aplikace.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->