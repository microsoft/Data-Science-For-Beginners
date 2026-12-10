# Projekt vizualizacije podataka Opasne veze

Za početak instalirajte npm i Node.js **20.19+ or 22.12+**. Instalirajte ovisnosti (`npm ci`), a zatim pokrenite projekt lokalno (`npm run serve`).

## Postavljanje projekta
```
npm ci
```

### Kompilira i ponovno učitava tijekom razvoja
```
npm run serve
```

### Kompilira i minimizira za produkciju
```
npm run build
```

### Provjerava kod pomoću ESLinta
```
npm run lint
```

### Prilagodba konfiguracije
Pogledajte [referencu za konfiguraciju Vitea](https://vite.dev/config/).
Poslužitelj za razvoj sluša samo na localhostu. Produkcijske datoteke zapisuju se u `dist`.
Kompatibilna međuverzija Vuea omogućuje rad komponente `vue-d3-network` iz lekcije
bez zadržavanja zastarjelog lanca ovisnosti Vue CLI-ja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->