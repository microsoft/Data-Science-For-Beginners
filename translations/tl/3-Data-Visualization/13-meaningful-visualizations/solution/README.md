# Proyek visualization ng data ng Dangerous Liaisons

Para makapagsimula, i-install ang npm at Node.js **20.19+ o 22.12+**. I-install ang mga dependency (`npm ci`) at pagkatapos ay patakbuhin ang proyekto nang lokal (`npm run serve`).

## Pag-setup ng proyekto
```
npm ci
```

### Nagko-compile at nagre-reload nang mabilis para sa development
```
npm run serve
```

### Nagko-compile at nagpapaliit para sa production
```
npm run build
```

### Sinusuri ang code gamit ang ESLint
```
npm run lint
```

### I-customize ang configuration
Tingnan ang [sanggunian sa configuration ng Vite](https://vite.dev/config/).
Nakikinig lamang ang development server sa localhost. Isinusulat ang mga production file sa `dist`.
Pinananatiling gumagana ng compatibility build ng Vue ang component na `vue-d3-network` ng aralin
nang hindi isinasama ang lipas na dependency chain ng Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->