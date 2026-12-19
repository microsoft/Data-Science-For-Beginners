# Progetto di visualizzazione dei dati di Relazioni pericolose

Usa una versione supportata di Node.js indicata nel profilo a livello di repository in [INSTALLATION.md](../../../INSTALLATION.md), che soddisfa anche il requisito engines di questa app. npm è incluso con Node.js. Esegui i seguenti comandi da questa `solution` directory.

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

Consulta la [documentazione di riferimento della configurazione di Vite](https://vite.dev/config/).
Il server di sviluppo è in ascolto solo su localhost. I file di produzione vengono scritti in `dist`.
La build di compatibilità di Vue mantiene funzionante il componente `vue-d3-network` della lezione
senza mantenere la catena di dipendenze obsoleta di Vue CLI.

### Convalida il grafo

Esegui `npm test` qui per i controlli di identità su entrambi i dataset (176 lettere e 15 caratteri, inclusa la lettera 1) e il rifiuto dei nomi sconosciuti. Quello dello starter `createLinks()` rimane un esercizio. L’adattatore D3 copia nodi e collegamenti nello stato non reattivo della simulazione, così gli aggiornamenti delle coordinate di D3 non attivano ripetutamente gli osservatori di input di Vue; il callback tick aggiorna il grafo renderizzato e, allo smontaggio, arresta la simulazione.

Per i controlli nel browser, prepara Playwright Chromium usando la procedura approvata per installare il browser. Puoi impostare `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` su un eseguibile Chromium esistente invece di scaricarne uno. Dalla radice del repository, compila entrambe le app al di fuori delle directory di output del codice sorgente, quindi esegui:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Il test avvia un server accessibile solo tramite loopback, blocca le richieste esterne del browser e verifica nodi/collegamenti, animazioni, ridimensionamento e smontaggio, salva screenshot in `3-Data-Visualization/artifacts`, e chiude il browser e il server. Installa le dipendenze in entrambe le directory dell'app prima di compilare; Playwright è una dipendenza di sviluppo solo della soluzione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->