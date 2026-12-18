# Kvízy

Tyto kvízy jsou kvízy přednášejícími a po přednášce pro osnovy datové vědy na https://aka.ms/datascience-beginners

## Přidání přeložené sady kvízů

Přidejte překlad kvízu vytvořením odpovídajících struktur kvízů ve `src/assets/translations` složkách. Kanonické kvízy jsou v `src/assets/translations/en`. Kvízy jsou rozděleny do několika skupin. Dbejte na to, aby číslování odpovídalo správné části kvízu. V tomto kurikulu je celkem 40 kvízů a číslování začíná od 0.

Po úpravě překladů upravte soubor index.js ve složce s překlady a naimportujte všechny soubory podle konvencí uvedených v `en`.

Upravte `index.js` soubor v `src/assets/translations` pro import nových přeložených souborů.

Poté upravte rozbalovací nabídku v `App.vue` této aplikaci a přidejte svůj jazyk. Zkratku lokalizace slaďte s názvem složky svého jazyka.

Nakonec upravte všechny odkazy na kvízy v přeložených lekcích, pokud nějaké jsou, aby jako parametr dotazu obsahovaly tuto lokalizaci: `?loc=fr` například.



## Nastavení projektu

Použijte Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), nebo 26+ a npm.
Sdílené kontroly doručení byly spuštěny v Node.js 22.24.0.
Tyto příkazy spusťte z `quiz-app`:

```sh
npm ci
```

### Zkompiluje aplikaci a spustí ji s automatickým načítáním změn pro vývoj

```sh
npm run serve
```

Otevřete adresu vypsanou nástrojem Vite, obvykle `http://localhost:5173`.

### Zkompiluje aplikaci a minifikuje ji pro produkční prostředí

```sh
npm run build
```

### Kontroluje soubory pomocí linteru

```sh
npm run lint
```

Pro automatické opravy spusťte `npm run lint -- --fix`.

### Spustí regresní testy

```sh
npm test
npm audit
```

Testy ověřují všech 40 ID anglického kvízu a klíčů odpovědí, stejně jako chování každé otázky při
nesprávné odpovědi/opakování/dokončení, obnovu po neplatném ID, výběr jazyka,
opětovné použití tras a základní cesty nasazení. Otázky postupují podle dat každého kvízu,
nikoli podle pevně zakódovaného počtu otázek. Po dokončení se tlačítka odpovědí skryjí.

### Úprava konfigurace

Aplikace používá Vue 3, Vue Router 4, vue-i18n 11 a Vite. Podívejte se na
[referenční příručku ke konfiguraci Vite](https://vite.dev/config/). Vue CLI a Babel už
nejsou potřeba. Data kvízů zůstávají v `src/assets/translations`; vykreslují se
jako prostý text, nikoli jako šablony zpráv kompilované pomocí vue-i18n.

Výchozí veřejná základní cesta je `/`. Při nasazení do podcesty spusťte
`npm run build -- --base=/quizzes/` (nebo `npm run serve -- --base=/quizzes/`
pro místní vývoj). Historie routeru a adresy prostředků používají stejnou základní cestu.
Nakonfigurujte hostitele tak, aby obsluhoval `index.html` pro historické trasy, jako je `/quiz/0`;
při nasazení do podcesty omezte záložní obsluhu také na tuto podcestu.
`public/staticwebapp.config.json` zajišťuje záložní stránku historie pro kořenové nasazení v Azure Static
Web Apps; prostředky jsou vyloučeny, takže chybějící soubory vracejí 404.
Při nasazení do podcesty změňte záložní obsluhu hostitele na `/quizzes/index.html`.
Zastaralá `routes.json` konfigurace se nepoužívá.
Nasaďte `dist`, nikoli zdrojovou složku. Sledované `dist` soubory se znovu generují
pomocí `npm run build`; po změnách závislostí nebo zdrojového kódu proveďte nové sestavení.

`?loc=en`, `?loc=es`, a stávající částečný `?loc=fr` překlad zůstává
podporován. Neznámé nebo opakované parametry národního prostředí se převedou na angličtinu.
Odkazy na domovskou stránku a kvíz zachovávají vybranou lokalizaci.
Neplatná ID kvízů zobrazují odkaz pro návrat namísto prázdné karty kvízu.

V kořeni repozitáře, `npm run test:browser` vytváří izolované produkční
kopie pro `/` a `/quizzes/`, testuje přímé načtení a opětovné načtení v Chromiu a poté
kontroluje postranní panel Docsify a místní obrázky. Odstraňuje své sestavené kopie a
zastaví svůj místní server i v případě selhání; nikdy nenahrazuje sledované `dist` soubory.
Část Docsify vyžaduje přístup k připnutým prostředkům CDN v `index.html`.

Poděkování: Děkujeme autorovi původní verze této aplikace pro kvízy: https://github.com/arpan45/simple-quiz-vue

## Nasazení do Azure

Nasazení v Azure je volitelné; učební osnovy a místní kvízy nevyžadují
placený cloudový prostředek. Nejprve zkontrolujte zvolený plán, oprávnění a náklady.

Postupujte podle aktuálního [rychlého startu Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
pro připojení repozitáře, který máte pod kontrolou. Pro tuto aplikaci použijte tato nastavení sestavení:

| Nastavení | Hodnota |
| --- | --- |
| Umístění aplikace | `quiz-app` |
| Umístění API | Nechte prázdné; tato kvízová aplikace nemá API |
| Umístění výstupu | `dist` |
| Příkaz pro sestavení | `npm run build` |

Zkontrolujte pracovní postup vytvořený pro vaše nasazení, místo abyste kopírovali starou
šablonu pracovního postupu. Přihlašovací údaje pro nasazení uchovávejte v tajných údajích GitHub Actions, nikdy
ve zdrojových souborech ani výstupech notebooků. Používejte podporovanou verzi Node.js popsanou
výše a nainstalujte závislosti pomocí `npm ci`.

Proces sestavení zkopíruje `public/staticwebapp.config.json` do `dist`. Viz aktuální
[referenci konfigurace](https://learn.microsoft.com/azure/static-web-apps/configuration)
pro náhradní řešení navigace a nasazení do podcest. Po nasazení otevřete a
znovu načtěte přímou adresu kvízu, například `/quiz/0?loc=en`; ověřte, že chybějící adresy prostředků
vracejí stav 404, nikoli vstupní HTML stránku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->