# Projekt vizualizacije podataka Dangerous Liaisons

Za početak instalirajte npm i Node.js **20.19+ or 22.12+**. Instalirajte ovisnosti (`npm ci`), a zatim pokrenite projekt lokalno (`npm run serve`).

## Postavljanje projekta
```
npm ci
```

### Kompiliranje i automatsko ponovno učitavanje tijekom razvoja
```
npm run serve
```

### Kompiliranje i minimiziranje za produkciju
```
npm run build
```

### Provjera koda pomoću ESLinta
```
npm run lint
```

### Prilagodba konfiguracije
Pogledajte [referencu za konfiguraciju Vitea](https://vite.dev/config/).
Razvojni poslužitelj sluša samo na localhostu. Produkcijske datoteke zapisuju se u `dist`.
Kompatibilna međuverzija Vuea omogućuje da komponenta `vue-d3-network` iz lekcije nastavi raditi
bez zadržavanja zastarjelog lanca ovisnosti Vue CLI-ja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->