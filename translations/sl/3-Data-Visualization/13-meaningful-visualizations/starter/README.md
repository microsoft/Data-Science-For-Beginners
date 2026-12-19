# Projekt vizualizacije podatkov Dangerous Liaisons

Uporabite podprto izdajo Node.js iz profila za celotno skladišče v [INSTALLATION.md](../../../INSTALLATION.md), ki izpolnjuje tudi zahtevo te aplikacije glede okolja izvajanja. npm je vključen v Node.js. Naslednje ukaze zaženite iz tega `starter` imenika.

## Nastavitev projekta

```shell
npm ci
```

### Prevaja in sproti znova nalaga spremembe za razvoj

```shell
npm run serve
```

### Prevaja in pomanjša za produkcijo

```shell
npm run build
```

### Preveri kodo z ESLint

```shell
npm run lint
```

### Prilagajanje konfiguracije

Oglejte si [referenco za konfiguracijo Vite](https://vite.dev/config/).
Razvojni strežnik posluša samo na localhost. Produkcijske datoteke se zapišejo v `dist`.
Združljiva različica Vue ohranja delovanje komponente `vue-d3-network` v lekciji
brez ohranjanja zastarele verige odvisnosti Vue CLI.

`createLinks()` in `src/components/Nodes.vue` je namerno nedokončan: začetni projekt prikazuje 15 ločenih vozlišč posameznih znakov, dokler ga ne implementirate. Upoštevajte [algoritem lekcije za varno obravnavo identitet](../README.md); referenčna rešitev ima 176 povezav. Oglejte si [navodila za preverjanje rešitve](../solution/README.md#validate-the-graph) za preverjanje nabora podatkov in preverjanja v brskalniku, ki so skupna obema aplikacijama.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->