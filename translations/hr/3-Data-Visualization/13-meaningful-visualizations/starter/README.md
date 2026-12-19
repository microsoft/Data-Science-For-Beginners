# Projekt vizualizacije podataka Opasne veze

Koristite podržano izdanje Node.js-a iz profila za cijelo spremište u [INSTALLATION.md](../../../INSTALLATION.md), koje također zadovoljava zahtjev ove aplikacije za verziju Node.js-a. npm je uključen uz Node.js. Pokrenite sljedeće naredbe iz ovog `starter` direktorija.

## Postavljanje projekta

```shell
npm ci
```

### Kompilira i ponovno učitava tijekom razvoja

```shell
npm run serve
```

### Kompilira i minimizira za produkciju

```shell
npm run build
```

### Provjerava kod pomoću ESLinta

```shell
npm run lint
```

### Prilagodba konfiguracije

Pogledajte [referencu za konfiguraciju Vitea](https://vite.dev/config/).
Poslužitelj za razvoj sluša samo na localhostu. Produkcijske datoteke zapisuju se u `dist`.
Kompatibilna međuverzija Vuea omogućuje rad komponente `vue-d3-network` iz lekcije
bez zadržavanja zastarjelog lanca ovisnosti Vue CLI-ja.

`createLinks()` u `src/components/Nodes.vue` namjerno je nedovršen: početni predložak prikazuje 15 izoliranih čvorova znakova dok ga ne implementirate. Slijedite [algoritam koji čuva identitet](../README.md); referentno rješenje ima 176 poveznica. Pogledajte [upute za provjeru rješenja](../solution/README.md#validate-the-graph) za provjere skupa podataka i preglednika koje dijele obje aplikacije.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->