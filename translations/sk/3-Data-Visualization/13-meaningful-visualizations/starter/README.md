# Projekt vizualizácie údajov Nebezpečné známosti

Na začiatok nainštalujte npm a Node.js **20.19+ alebo 22.12+**. Nainštalujte závislosti (`npm ci`) a potom spustite projekt lokálne (`npm run serve`).

## Nastavenie projektu
```
npm ci
```

### Kompilácia a automatické opätovné načítanie počas vývoja
```
npm run serve
```

### Kompilácia a minifikácia pre produkčné nasadenie
```
npm run build
```

### Kontrola kódu pomocou ESLint
```
npm run lint
```

### Prispôsobenie konfigurácie
Pozrite si [referenčnú príručku ku konfigurácii Vite](https://vite.dev/config/).
Vývojový server počúva iba na localhoste. Produkčné súbory sa zapisujú do `dist`.
Kompatibilná zostava Vue zabezpečuje fungovanie komponentu `vue-d3-network` v lekcii
bez zachovania zastaraného reťazca závislostí Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->