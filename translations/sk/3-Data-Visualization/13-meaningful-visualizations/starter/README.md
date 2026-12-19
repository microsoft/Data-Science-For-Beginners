# Projekt vizualizácie údajov Nebezpečné známosti

Použite podporovanú verziu Node.js z profilu platného pre celý repozitár v [INSTALLATION.md](../../../INSTALLATION.md), ktorá zároveň spĺňa požiadavku tejto aplikácie na runtime. npm je súčasťou Node.js. Nasledujúce príkazy spustite z tohto `starter` adresára.

## Nastavenie projektu

```shell
npm ci
```

### Kompilácia a automatické opätovné načítanie počas vývoja

```shell
npm run serve
```

### Kompilácia a minifikácia pre produkčné nasadenie

```shell
npm run build
```

### Kontrola kódu pomocou ESLint

```shell
npm run lint
```

### Prispôsobenie konfigurácie

Pozrite si [referenčnú príručku ku konfigurácii Vite](https://vite.dev/config/).
Vývojový server počúva iba na localhoste. Produkčné súbory sa zapisujú do `dist`.
Kompatibilná zostava Vue zabezpečuje fungovanie komponentu `vue-d3-network` v lekcii
bez zachovania zastaraného reťazca závislostí Vue CLI.

`createLinks()` v `src/components/Nodes.vue` je zámerne nedokončený: štartovacia verzia zobrazuje 15 samostatných uzlov znakov, kým ho neimplementujete. Riaďte sa [algoritmom lekcie bezpečným z hľadiska identity](../README.md); referenčné riešenie obsahuje 176 odkazov. Pozrite si [pokyny na overenie riešenia](../solution/README.md#validate-the-graph) pre kontroly množiny údajov a prehliadača, ktoré sú spoločné pre obe aplikácie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->