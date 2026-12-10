# Progetto di visualizzazione dei dati di Relazioni pericolose

Per iniziare, installa npm e Node.js **20.19+ or 22.12+**. Installa le dipendenze (`npm ci`) e poi esegui il progetto in locale (`npm run serve`).

## Configurazione del progetto
```
npm ci
```

### Compilazione e ricaricamento automatico per lo sviluppo
```
npm run serve
```

### Compilazione e minificazione per la produzione
```
npm run build
```

### Controllo del codice con ESLint
```
npm run lint
```

### Personalizzazione della configurazione
Consulta la [documentazione di riferimento della configurazione di Vite](https://vite.dev/config/).
Il server di sviluppo è in ascolto solo su localhost. I file di produzione vengono scritti in `dist`.
La build di compatibilità di Vue mantiene funzionante il componente `vue-d3-network` della lezione
senza mantenere la catena di dipendenze obsoleta di Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->