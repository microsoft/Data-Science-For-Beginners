# Ohtlike suhete andmete visualiseerimise projekt

Alustamiseks installige npm ja Node.js **20.19+ või 22.12+**. Installige sõltuvused (`npm ci`) ja käivitage seejärel projekt kohalikus keskkonnas (`npm run serve`).

## Projekti seadistamine
```
npm ci
```

### Kompileerib ja laadib arenduse ajal muudatused automaatselt uuesti
```
npm run serve
```

### Kompileerib ja minimeerib tootmiskeskkonna jaoks
```
npm run build
```

### Kontrollib koodi ESLintiga
```
npm run lint
```

### Seadistuse kohandamine
Vaadake [Vite'i seadistusviidet](https://vite.dev/config/).
Arendusserver kuulab ainult localhosti. Tootmisfailid kirjutatakse asukohta `dist`.
Vue ühilduvusversioon hoiab õppetunni komponendi `vue-d3-network` töökorras
ilma aegunud Vue CLI sõltuvusahelat alles jätmata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->