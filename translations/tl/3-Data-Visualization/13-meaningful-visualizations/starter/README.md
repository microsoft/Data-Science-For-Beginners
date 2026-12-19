# Proyek visualisasi data ng Dangerous Liaisons

Gumamit ng sinusuportahang release ng Node.js mula sa profile para sa buong repositoryo sa [INSTALLATION.md](../../../INSTALLATION.md), na tumutugon din sa kinakailangan ng engine ng app na ito. Kasama sa Node.js ang npm. Patakbuhin ang mga sumusunod na command mula sa `starter` direktoryong ito.

## Pag-setup ng proyekto

```shell
npm ci
```

### Nagko-compile at nagre-reload nang mabilis para sa development

```shell
npm run serve
```

### Nagko-compile at nagmi-minify para sa production

```shell
npm run build
```

### Sinusuri ang code gamit ang ESLint

```shell
npm run lint
```

### I-customize ang configuration

Tingnan ang [sanggunian sa configuration ng Vite](https://vite.dev/config/).
Nakikinig ang development server sa localhost lamang. Isinusulat ang mga production file sa `dist`.
Pinananatiling gumagana ng compatibility build ng Vue ang component na `vue-d3-network` ng aralin
nang hindi pinananatili ang lipas na dependency chain ng Vue CLI.

`createLinks()` sa `src/components/Nodes.vue` ay sadyang hindi pa tapos: nagpapakita ang starter ng 15 magkakahiwalay na node ng character hanggang sa ipatupad mo ito. Sundin ang [algorithm ng lesson na ligtas sa pagkakakilanlan](../README.md); may 176 na link ang reference solution. Tingnan ang mga [tagubilin sa pagpapatunay ng solusyon](../solution/README.md#validate-the-graph) para sa mga pagsusuri sa dataset at browser na pinagsasaluhan ng dalawang app.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->