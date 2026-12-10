# Proiect de vizualizare a datelor „Legături periculoase”

Pentru a începe, instalați npm și Node.js **20.19+ sau 22.12+**. Instalați dependențele (`npm ci`), apoi rulați proiectul local (`npm run serve`).

## Configurarea proiectului
```
npm ci
```

### Compilare și reîncărcare la cald pentru dezvoltare
```
npm run serve
```

### Compilare și minificare pentru producție
```
npm run build
```

### Verificarea codului cu ESLint
```
npm run lint
```

### Personalizarea configurației
Consultați [referința de configurare Vite](https://vite.dev/config/).
Serverul de dezvoltare ascultă doar pe localhost. Fișierele pentru producție sunt scrise în `dist`.
Buildul de compatibilitate Vue menține funcțională componenta `vue-d3-network` din lecție
fără a păstra lanțul de dependențe învechit Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->