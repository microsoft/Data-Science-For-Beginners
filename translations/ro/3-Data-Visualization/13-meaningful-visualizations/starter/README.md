# Proiect de vizualizare a datelor Dangerous Liaisons

Folosește o versiune Node.js acceptată din profilul valabil în întregul depozit din [INSTALLATION.md](../../../INSTALLATION.md), care îndeplinește și cerința privind engine-ul acestei aplicații. npm este inclus cu Node.js. Rulează următoarele comenzi din acest `starter` director.

## Configurarea proiectului

```shell
npm ci
```

### Compilează și reîncarcă automat în timpul dezvoltării

```shell
npm run serve
```

### Compilează și minimizează pentru producție

```shell
npm run build
```

### Verifică codul cu ESLint

```shell
npm run lint
```

### Personalizarea configurației

Consultați [referința configurației Vite](https://vite.dev/config/).
Serverul de dezvoltare ascultă doar pe localhost. Fișierele de producție sunt scrise în `dist`.
Versiunea de compatibilitate Vue menține componenta lecției `vue-d3-network` funcțională
fără a păstra lanțul de dependențe învechit al Vue CLI.

`createLinks()` in `src/components/Nodes.vue` este lăsat intenționat neterminat: proiectul de pornire afișează 15 noduri de caractere izolate până când îl implementezi. Urmează [algoritmul lecției care păstrează identitatea](../README.md); soluția de referință are 176 de linkuri. Consultă [instrucțiunile de validare a soluției](../solution/README.md#validate-the-graph) pentru verificările setului de date și ale browserului, comune ambelor aplicații.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->