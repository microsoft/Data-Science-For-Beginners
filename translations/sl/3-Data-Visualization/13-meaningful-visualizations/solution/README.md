# Projekt vizualizacije podatkov Dangerous Liaisons

Za začetek namestite npm in Node.js **20.19+ or 22.12+**. Namestite odvisnosti (`npm ci`) in nato zaženite projekt lokalno (`npm run serve`).

## Nastavitev projekta
```
npm ci
```

### Prevajanje in samodejno ponovno nalaganje med razvojem
```
npm run serve
```

### Prevajanje in minimizacija za produkcijo
```
npm run build
```

### Preverjanje kode z ESLint
```
npm run lint
```

### Prilagajanje konfiguracije
Oglejte si [referenco konfiguracije Vite](https://vite.dev/config/).
Razvojni strežnik posluša samo na localhost. Produkcijske datoteke so zapisane v `dist`.
Združljivostna gradnja Vue ohranja delovanje komponente `vue-d3-network` v učni lekciji
brez ohranjanja zastarele verige odvisnosti Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->