# Ohtlike sidemete andmete visualiseerimise projekt

Alustamiseks installi npm ja Node.js **20.19+ or 22.12+**. Installi sõltuvused (`npm ci`) ja käivita seejärel projekt kohapeal (`npm run serve`).

## Projekti seadistamine
```
npm ci
```

### Kompileerib ja laadib arenduse ajal muudatused kuumalt uuesti
```
npm run serve
```

### Kompileerib ja minimeerib tootmiseks
```
npm run build
```

### Kontrollib koodi ESLintiga
```
npm run lint
```

### Kohanda konfiguratsiooni
Vaata [Vite'i konfiguratsiooni viidet](https://vite.dev/config/).
Arendusserver kuulab ainult localhosti. Tootmisfailid kirjutatakse asukohta `dist`.
Vue ühilduvusversioon hoiab õppetunni `vue-d3-network` komponendi töökorras
ilma vananenud Vue CLI sõltuvusahelat säilitamata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->