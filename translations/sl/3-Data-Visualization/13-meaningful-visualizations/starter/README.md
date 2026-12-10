# Projekt vizualizacije podatkov Dangerous Liaisons

Za začetek namestite npm in Node.js **20.19+ or 22.12+**. Namestite odvisnosti (`npm ci`) in nato projekt zaženite lokalno (`npm run serve`).

## Nastavitev projekta
```
npm ci
```

### Prevaja in sproti znova nalaga spremembe za razvoj
```
npm run serve
```

### Prevaja in pomanjša za produkcijo
```
npm run build
```

### Preveri kodo z ESLint
```
npm run lint
```

### Prilagajanje konfiguracije
Oglejte si [referenco za konfiguracijo Vite](https://vite.dev/config/).
Razvojni strežnik posluša samo na localhost. Produkcijske datoteke se zapišejo v `dist`.
Združljiva različica Vue ohranja delovanje komponente `vue-d3-network` v lekciji
brez ohranjanja zastarele verige odvisnosti Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->