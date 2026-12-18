# Projekt vizualizácie údajov Nebezpečné známosti

Použite podporovanú verziu Node.js z profilu platného pre celý repozitár v [INSTALLATION.md](../../../INSTALLATION.md), ktorá zároveň spĺňa požiadavku tejto aplikácie na verziu runtime. npm je súčasťou Node.js. Nasledujúce príkazy spustite z tohto `solution` adresára.

## Nastavenie projektu

```shell
npm ci
```

### Kompiluje a automaticky znovu načítava zmeny počas vývoja

```shell
npm run serve
```

### Kompiluje a minifikuje pre produkčné prostredie

```shell
npm run build
```

### Kontroluje kód pomocou ESLint

```shell
npm run lint
```

### Prispôsobenie konfigurácie

Pozrite si [referenčnú príručku konfigurácie Vite](https://vite.dev/config/).
Vývojový server počúva iba na localhoste. Produkčné súbory sa zapisujú do `dist`.
Kompatibilitná zostava Vue zabezpečuje, že komponent `vue-d3-network` lekcie funguje
bez zachovania zastaraného reťazca závislostí Vue CLI.

### Overenie grafu

Spustite `npm test` tu na kontrolu identity oboch súborov údajov (176 písmen a 15 znakov vrátane písmena 1) a odmietanie neznámych názvov. Úvodný `createLinks()` zostáva cvičením. Adaptér D3 kopíruje uzly a prepojenia do nereaktívneho stavu simulácie, takže aktualizácie súradníc v D3 opakovane nespúšťajú sledovače vstupov Vue; jeho spätné volanie tick obnovuje vykreslený graf a pri odpojení komponentu sa simulácia zastaví.

Pri kontrolách v prehliadači pripravte Chromium pre Playwright pomocou schváleného postupu inštalácie prehliadača. Môžete nasmerovať `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` na existujúci spustiteľný súbor Chromium namiesto jeho stiahnutia. V koreňovom adresári repozitára zostavte obe aplikácie mimo výstupných adresárov zdrojového kódu a potom spustite:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Test spustí server dostupný iba cez loopback, blokuje externé požiadavky prehliadača a kontroluje uzly/prepojenia, animácie, zmenu veľkosti a ukončenie, ukladá snímky obrazovky do `3-Data-Visualization/artifacts`, a zatvára prehliadač a server. Pred zostavením nainštalujte závislosti v oboch adresároch aplikácií; Playwright je vývojovou závislosťou iba riešenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->