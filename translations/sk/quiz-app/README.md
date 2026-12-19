# Kvízy

Tieto kvízy sú určené pred prednáškami a po nich v rámci učebného programu dátovej vedy na https://aka.ms/datascience-beginners

## Pridanie sady preložených kvízov

Pridajte preklad kvízu vytvorením zodpovedajúcich štruktúr kvízu v `src/assets/translations` priečinkoch. Pôvodné kvízy sa nachádzajú v `src/assets/translations/en`. Kvízy sú rozdelené do niekoľkých skupín. Číslovanie priraďte k správnej časti kvízu. Tento učebný plán obsahuje celkovo 40 kvízov, pričom číslovanie začína od 0.

Po úprave prekladov upravte súbor index.js v priečinku prekladu tak, aby importoval všetky súbory podľa konvencií v `en`.

Upravte `index.js` súbor v `src/assets/translations` na importovanie nových preložených súborov.

Potom upravte rozbaľovaciu ponuku v `App.vue` v tejto aplikácii a pridajte svoj jazyk. Skratku lokalizácie zosúlaďte s názvom priečinka pre daný jazyk.

Nakoniec upravte všetky odkazy na kvízy v preložených lekciách, ak existujú, tak, aby obsahovali túto lokalizáciu ako parameter dopytu: `?loc=fr` napríklad.



## Nastavenie projektu

Použite Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), alebo 26+ a npm.
Kontroly zdieľaného doručovania boli spustené s Node.js 22.24.0.
Tieto príkazy spustite z `quiz-app`:

```sh
npm ci
```

### Kompiluje a priebežne obnovuje aplikáciu počas vývoja

```sh
npm run serve
```

Otvorte adresu vypísanú nástrojom Vite, zvyčajne `http://localhost:5173`.

### Kompiluje a minifikuje aplikáciu na produkčné nasadenie

```sh
npm run build
```

### Kontroluje súbory pomocou lintera

```sh
npm run lint
```

Ak chcete chyby opraviť automaticky, spustite `npm run lint -- --fix`.

### Spúšťa regresné testy

```sh
npm test
npm audit
```

Testy overujú všetkých 40 ID anglických kvízov a kľúčov odpovedí, ako aj správanie každej otázky pri
nesprávnej odpovedi,/opakovanom pokuse a/dokončení, obnovu po neplatnom ID, výber jazyka,
Otázky sa posúvajú podľa údajov každého kvízu, nie podľa pevne zakódovaného počtu otázok.
Po dokončení sa tlačidlá odpovedí skryjú.

### Prispôsobenie konfigurácie

Aplikácia používa Vue 3, Vue Router 4, vue-i18n 11 a Vite. Pozrite si
[referenčnú dokumentáciu konfigurácie Vite](https://vite.dev/config/). Vue CLI a Babel
už nie sú potrebné. Údaje kvízov zostávajú v `src/assets/translations`; vykresľujú sa
ako obyčajný text, nie ako kompilované šablóny správ vue-i18n.

Predvolená verejná základná cesta je `/`. Pri nasadení do podcesty spustite
`npm run build -- --base=/quizzes/` (alebo `npm run serve -- --base=/quizzes/`
na lokálny vývoj). História smerovača a adresy URL zdrojov používajú tú istú základnú cestu.
Nakonfigurujte hostiteľa tak, aby poskytoval `index.html` pre historické trasy, napríklad `/quiz/0`;
pri nasadení do podcesty obmedzte toto záložné smerovanie aj na danú podcestu.
`public/staticwebapp.config.json` zabezpečuje pre koreňové nasadenie záložné smerovanie histórie služby Azure Static
Web Apps; zdroje sú vylúčené, takže chýbajúce súbory vracajú stav 404.
Pri nasadení do podcesty zmeňte záložné smerovanie hostiteľa na `/quizzes/index.html`.
Zastaraná `routes.json` konfigurácia sa nepoužíva.
Nasaďte `dist`, nie zdrojový priečinok. Sledované `dist` súbory sa generujú znova
pomocou `npm run build`; po zmenách závislostí alebo zdrojového kódu ich znova zostavte.

`?loc=en`, `?loc=es`, a existujúci čiastočný `?loc=fr` preklad zostáva
podporovaný. Neznáme alebo opakované parametre jazyka sa predvolene nastavia na angličtinu.
Odkazy na domovskú stránku a kvíz zachovávajú vybrané miestne nastavenie.
Neplatné ID kvízu zobrazujú odkaz na návrat namiesto prázdnej karty kvízu.

Z koreňového adresára repozitára, `npm run test:browser` vytvára izolované produkčné
kópie pre `/` a `/quizzes/`, testuje priame načítania a opätovné načítania v Chromium a potom
kontroluje bočný panel Docsify a lokálne obrázky. Odstraňuje svoje zostavené kópie a
zastaví svoj lokálny server aj pri zlyhaní; nikdy nenahrádza sledované `dist` súbory.
Časť Docsify vyžaduje prístup k pripnutým zdrojom CDN v `index.html`.

Poďakovanie: Ďakujeme za pôvodnú verziu tejto kvízovej aplikácie: https://github.com/arpan45/simple-quiz-vue

## Nasadenie do Azure

Nasadenie v Azure je voliteľné; učebný plán a lokálne kvízy nevyžadujú
platený cloudový zdroj. Najprv si prezrite vybratý plán, povolenia a náklady.

Postupujte podľa aktuálneho [rýchleho sprievodcu Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
na pripojenie repozitára, ktorý spravujete. Pre túto aplikáciu použite tieto nastavenia zostavenia:

| Nastavenie | Hodnota |
| --- | --- |
| Umiestnenie aplikácie | `quiz-app` |
| Umiestnenie API | Nechajte prázdne; táto kvízová aplikácia nemá API |
| Umiestnenie výstupu | `dist` |
| Príkaz zostavenia | `npm run build` |

Skontrolujte pracovný postup vygenerovaný pre vaše nasadenie namiesto kopírovania starej
šablóny pracovného postupu. Uchovávajte prihlasovacie údaje pre nasadenie v tajných údajoch GitHub Actions, nikdy nie
v zdrojových súboroch ani vo výstupoch notebookov. Používajte podporovanú verziu Node.js opísanú
vyššie a nainštalujte závislosti pomocou `npm ci`.

Proces zostavenia skopíruje `public/staticwebapp.config.json` do `dist`. Pozrite si aktuálnu
[referenciu konfigurácie](https://learn.microsoft.com/azure/static-web-apps/configuration)
pre záložné riešenie navigácie a nasadenia do podcesty. Po nasadení otvorte a
znova načítajte priamu URL adresu kvízu, napríklad `/quiz/0?loc=en`; overte, že chýbajúce adresy URL prostriedkov
vracajú stav 404 namiesto vstupného bodu HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->