# Projekt vizualizacije podatkov Dangerous Liaisons

Uporabite podprto različico Node.js iz profila za celotno skladišče v [INSTALLATION.md](../../../INSTALLATION.md), ki ustreza tudi zahtevam te aplikacije glede izvajalnega okolja. npm je priložen Node.js. Naslednje ukaze zaženite iz te `solution` mape.

## Nastavitev projekta

```shell
npm ci
```

### Prevajanje in samodejno ponovno nalaganje med razvojem

```shell
npm run serve
```

### Prevajanje in minimizacija za produkcijo

```shell
npm run build
```

### Preverjanje kode z ESLint

```shell
npm run lint
```

### Prilagajanje konfiguracije

Oglejte si [referenco konfiguracije Vite](https://vite.dev/config/).
Razvojni strežnik posluša samo na localhost. Produkcijske datoteke so zapisane v `dist`.
Združljivostna gradnja Vue ohranja delovanje komponente `vue-d3-network` v učni lekciji
brez ohranjanja zastarele verige odvisnosti Vue CLI.

### Preverite graf

Zaženite `npm test` tukaj za preverjanje identitete v obeh naborih podatkov (176 črk in 15 znakov, vključno s črko 1) ter zavračanje neznanih imen. Izhodiščna različica `createLinks()` ostaja vaja. Adapter D3 kopira vozlišča in povezave v nereaktivno stanje simulacije, tako da D3-jeve posodobitve koordinat ne sprožajo večkrat Vuejevih opazovalnikov vhodnih podatkov; njegov povratni klic ob vsakem koraku osveži izrisani graf, ob odmontiranju pa se simulacija ustavi.

Za preverjanja v brskalniku pripravite Playwright Chromium z odobrenim postopkom namestitve brskalnika. Lahko nastavite `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` na obstoječo izvedljivo datoteko Chromium namesto da jo prenesete. V korenu repozitorija zgradite obe aplikaciji zunaj izhodnih izvornih imenikov in nato zaženite:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Preizkus zažene strežnik, dostopen samo prek povratne zanke, blokira zunanje zahteve brskalnika ter preveri vozlišča/povezave, animacijo, spreminjanje velikosti in čiščenje, posnetke zaslona shrani v `3-Data-Visualization/artifacts`, nato pa zapre brskalnik in strežnik. Pred gradnjo namestite odvisnosti v oba imenika aplikacij; Playwright je razvojna odvisnost samo rešitve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->