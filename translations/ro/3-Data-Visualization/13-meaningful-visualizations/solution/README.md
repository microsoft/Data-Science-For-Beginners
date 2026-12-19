# Proiect de vizualizare a datelor „Legături periculoase”

Folosiți o versiune Node.js acceptată, conform profilului la nivelul întregului depozit din [INSTALLATION.md](../../../INSTALLATION.md), care îndeplinește și cerința aplicației privind versiunea motorului de execuție. npm este inclus în Node.js. Rulați următoarele comenzi din acest `solution` director.

## Configurarea proiectului

```shell
npm ci
```

### Compilare și reîncărcare la cald pentru dezvoltare

```shell
npm run serve
```

### Compilare și minificare pentru producție

```shell
npm run build
```

### Verificarea codului cu ESLint

```shell
npm run lint
```

### Personalizarea configurației

Consultați [referința de configurare Vite](https://vite.dev/config/).
Serverul de dezvoltare ascultă doar pe localhost. Fișierele pentru producție sunt scrise în `dist`.
Buildul de compatibilitate Vue menține funcțională componenta `vue-d3-network` din lecție
fără a păstra lanțul de dependențe învechit Vue CLI.

### Validați graful

Rulați `npm test` aici pentru verificări de identitate pe ambele seturi de date (176 de litere și 15 caractere, inclusiv litera 1) și respingerea numelor necunoscute. În varianta de pornire, `createLinks()` rămâne un exercițiu. Adaptorul D3 copiază nodurile și legăturile în starea nereactivă a simulării, astfel încât actualizările coordonatelor de către D3 să nu declanșeze în mod repetat observatoarele de intrare ale Vue; callbackul tick actualizează graful redat, iar la demontare simularea este oprită.

Pentru verificările în browser, pregătiți Playwright Chromium folosind procesul de instalare aprobat al browserului. Puteți configura `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` să indice către un executabil Chromium existent, în loc să descărcați unul. Din rădăcina depozitului, compilați ambele aplicații în afara directoarelor de ieșire ale sursei, apoi rulați:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Testul pornește un server disponibil doar prin loopback, blochează solicitările externe ale browserului și verifică nodurile/legăturile, animația, redimensionarea și curățarea, salvează capturi de ecran în `3-Data-Visualization/artifacts`, apoi închide browserul și serverul. Instalați dependențele în ambele directoare ale aplicației înainte de compilare; Playwright este o dependență de dezvoltare doar pentru soluție.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->