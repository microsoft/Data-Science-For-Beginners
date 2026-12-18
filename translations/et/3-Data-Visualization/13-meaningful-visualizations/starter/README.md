# Ohtlike sidemete andmete visualiseerimise projekt

Kasuta failis [INSTALLATION.md](../../../INSTALLATION.md)kirjeldatud kogu hoidla ühises profiilis toetatud Node.js-i versiooni, mis vastab ka selle rakenduse käituskeskkonna nõudele. npm kuulub Node.js-i juurde. Käivita järgmised käsud sellest `starter` kataloogist.

## Projekti seadistamine

```shell
npm ci
```

### Kompileerib ja laadib arenduse ajal muudatused kuumalt uuesti

```shell
npm run serve
```

### Kompileerib ja minimeerib tootmiseks

```shell
npm run build
```

### Kontrollib koodi ESLintiga

```shell
npm run lint
```

### Kohanda konfiguratsiooni

Vaata [Vite'i konfiguratsiooni viidet](https://vite.dev/config/).
Arendusserver kuulab ainult localhosti. Tootmisfailid kirjutatakse asukohta `dist`.
Vue ühilduvusversioon hoiab õppetunni `vue-d3-network` komponendi töökorras
ilma vananenud Vue CLI sõltuvusahelat säilitamata.

`createLinks()` in `src/components/Nodes.vue` on teadlikult lõpetamata: stardilahendus kuvab 15 eraldiseisvat märgisõlme, kuni selle rakendad. Järgi [õppetunni identiteeti säilitavat algoritmi](../README.md); viitelahenduses on 176 linki. Vaata [lahenduse valideerimise juhiseid](../solution/README.md#validate-the-graph) andmestiku ja brauseri kontrollimiseks, mida mõlemad rakendused jagavad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->