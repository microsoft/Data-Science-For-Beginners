# „Pavojingų ryšių“ duomenų vizualizavimo projektas

Naudokite palaikomą Node.js versiją, nurodytą visos saugyklos profilyje faile [INSTALLATION.md](../../../INSTALLATION.md), kuri taip pat atitinka šios programos variklio reikalavimą. npm įtrauktas į Node.js. Vykdykite šias komandas šiame `starter` kataloge.

## Projekto sąranka

```shell
npm ci
```

### Kompiliuoja ir automatiškai įkelia pakeitimus kūrimo metu

```shell
npm run serve
```

### Kompiliuoja ir sumažina failų dydį produkcinei aplinkai

```shell
npm run build
```

### Tikrina kodą naudodama ESLint

```shell
npm run lint
```

### Konfigūracijos tinkinimas

Žr. [Vite konfigūracijos nuorodą](https://vite.dev/config/).
Kūrimo serveris klausosi tik localhost. Produkciniai failai įrašomi į `dist`.
Vue suderinamumo versija leidžia veikti pamokos `vue-d3-network` komponentui
neįtraukiant pasenusios Vue CLI priklausomybių grandinės.

`createLinks()` in `src/components/Nodes.vue` sąmoningai neužbaigtas: pradinis variantas rodo 15 atskirų simbolių mazgų, kol jį įgyvendinsite. Vadovaukitės [pamokos tapatybę išsaugančiu algoritmu](../README.md); etaloniniame sprendime yra 176 nuorodos. Žr. [sprendimo patikros instrukcijas](../solution/README.md#validate-the-graph) kuriose aprašomos abiem programoms bendros duomenų rinkinio ir naršyklės patikros.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->