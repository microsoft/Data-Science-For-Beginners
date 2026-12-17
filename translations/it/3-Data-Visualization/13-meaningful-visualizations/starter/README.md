# Progetto di visualizzazione dei dati di Relazioni pericolose

Usa una versione supportata di Node.js indicata nel profilo dell'intero repository in [INSTALLATION.md](../../../INSTALLATION.md), che soddisfa anche il requisito del motore di questa app. npm è incluso in Node.js. Esegui i seguenti comandi da questa `starter` directory.

## Configurazione del progetto

```shell
npm ci
```

### Compilazione e ricaricamento automatico per lo sviluppo

```shell
npm run serve
```

### Compilazione e minificazione per la produzione

```shell
npm run build
```

### Controllo del codice con ESLint

```shell
npm run lint
```

### Personalizzazione della configurazione

Consulta il [riferimento alla configurazione di Vite](https://vite.dev/config/).
Il server di sviluppo è in ascolto solo su localhost. I file di produzione vengono scritti in `dist`.
La build di compatibilità di Vue mantiene funzionante il componente `vue-d3-network` della lezione
senza mantenere la catena di dipendenze obsoleta di Vue CLI.

`createLinks()` in `src/components/Nodes.vue` è intenzionalmente incompleto: il codice iniziale visualizza 15 nodi di caratteri isolati finché non lo implementi. Segui l' [algoritmo della lezione che preserva l'identità](../README.md); la soluzione di riferimento contiene 176 link. Consulta le [istruzioni per la convalida della soluzione](../solution/README.md#validate-the-graph) per i controlli del dataset e del browser condivisi da entrambe le app.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->