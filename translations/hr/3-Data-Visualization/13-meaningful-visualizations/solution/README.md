# Projekt vizualizacije podataka Dangerous Liaisons

Koristite podržano izdanje Node.js-a iz profila za cijelo spremište u [INSTALLATION.md](../../../INSTALLATION.md), koji ujedno ispunjava zahtjev ove aplikacije za verziju Node.js-a. npm je uključen uz Node.js. Pokrenite sljedeće naredbe iz ovog `solution` direktorija.

## Postavljanje projekta

```shell
npm ci
```

### Kompiliranje i automatsko ponovno učitavanje tijekom razvoja

```shell
npm run serve
```

### Kompiliranje i minimiziranje za produkciju

```shell
npm run build
```

### Provjera koda pomoću ESLinta

```shell
npm run lint
```

### Prilagodba konfiguracije

Pogledajte [referencu za konfiguraciju Vitea](https://vite.dev/config/).
Razvojni poslužitelj sluša samo na localhostu. Produkcijske datoteke zapisuju se u `dist`.
Kompatibilna međuverzija Vuea omogućuje da komponenta `vue-d3-network` iz lekcije nastavi raditi
bez zadržavanja zastarjelog lanca ovisnosti Vue CLI-ja.

### Provjerite graf

Pokrenite `npm test` ovdje za provjere identiteta na oba skupa podataka (176 slova i 15 znakova, uključujući slovo 1) i odbacivanje nepoznatih imena. Početnikov `createLinks()` ostaje vježba. Adapter D3 kopira čvorove i veze u nereaktivno stanje simulacije kako ažuriranja koordinata iz D3-a ne bi opetovano pokretala Vueove nadzornike unosa; njegov povratni poziv tick osvježava prikazani graf, a pri odmontiranju zaustavlja simulaciju.

Za provjere u pregledniku pripremite Playwright Chromium prema odobrenom postupku instalacije preglednika. Možete usmjeriti `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` na postojeću izvršnu datoteku Chromiuma umjesto da je preuzimate. Iz korijena repozitorija izgradite obje aplikacije izvan izlaznih direktorija izvornog koda, a zatim pokrenite:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Test pokreće poslužitelj dostupan samo preko loopback sučelja, blokira vanjske zahtjeve preglednika, provjerava čvorove/veze, animaciju, promjenu veličine i čišćenje, sprema snimke zaslona u `3-Data-Visualization/artifacts`, a zatim zatvara preglednik i poslužitelj. Instalirajte ovisnosti u oba direktorija aplikacija prije izgradnje; Playwright je razvojna ovisnost samo rješenja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->