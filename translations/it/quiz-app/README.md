# Quiz

Questi quiz sono quelli da svolgere prima e dopo le lezioni del programma di studi di data science disponibile su https://aka.ms/datascience-beginners

## Aggiungere un set di quiz tradotto

Aggiungi una traduzione del quiz creando strutture di quiz corrispondenti nelle `src/assets/translations` cartelle. I quiz canonici si trovano in `src/assets/translations/en`. I quiz sono suddivisi in diversi gruppi. Assicurati di allineare la numerazione alla sezione corretta del quiz. In questo programma ci sono 40 quiz in totale, numerati a partire da 0.

Dopo aver modificato le traduzioni, modifica il file index.js nella cartella delle traduzioni per importare tutti i file seguendo le convenzioni in `en`.

Modifica il `index.js` file in `src/assets/translations` per importare i nuovi file tradotti.

Poi, modifica il menu a discesa in `App.vue` in questa app per aggiungere la tua lingua. Fai corrispondere l'abbreviazione localizzata al nome della cartella della tua lingua.

Infine, modifica tutti i link ai quiz nelle lezioni tradotte, se presenti, per includere questa localizzazione come parametro di query: ad esempio `?loc=fr`.



## Configurazione del progetto

Usa Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), o 26+ e npm.
I controlli di distribuzione condivisi sono stati eseguiti con Node.js 22.24.0.
Esegui questi comandi da `quiz-app`:

```sh
npm ci
```

### Compilazione e ricaricamento automatico per lo sviluppo

```sh
npm run serve
```

Apri l’indirizzo indicato da Vite, di solito `http://localhost:5173`.

### Compilazione e minificazione per la produzione

```sh
npm run build
```

### Controllo dei file

```sh
npm run lint
```

Per applicare automaticamente le correzioni, esegui `npm run lint -- --fix`.

### Esecuzione dei test di regressione

```sh
npm test
npm audit
```

I test convalidano tutti e 40 gli ID dei quiz in inglese e le relative chiavi di risposta, oltre al comportamento di ogni domanda per
le risposte errate,/i tentativi/e il completamento, il recupero dagli ID non validi, la selezione della lingua,
il riutilizzo delle route e le basi di deployment. Le domande avanzano in base ai
dati di ciascun quiz, non a un conteggio fisso delle domande. Al completamento, i pulsanti delle risposte vengono nascosti.

### Personalizzazione della configurazione

L'app usa Vue 3, Vue Router 4, vue-i18n 11 e Vite. Consulta la
[documentazione di riferimento sulla configurazione di Vite](https://vite.dev/config/). Vue CLI e Babel non sono
più necessari. I dati dei quiz restano in `src/assets/translations`; vengono visualizzati
come testo semplice e non vengono compilati come modelli di messaggi vue-i18n.

La base pubblica predefinita è `/`. Per una distribuzione in un sottopercorso, esegui
`npm run build -- --base=/quizzes/` (oppure `npm run serve -- --base=/quizzes/`
per lo sviluppo locale). La cronologia del router e gli URL delle risorse utilizzano la stessa base.
Configura l'host per servire `index.html` per le route della cronologia come `/quiz/0`;
per una distribuzione in un sottopercorso, limita anche quel fallback al sottopercorso.
`public/staticwebapp.config.json` fornisce il fallback della cronologia di Azure Static
Web Apps per la distribuzione alla radice; gli asset sono esclusi, così i file mancanti restituiscono 404.
Per una distribuzione in un sottopercorso, modifica il fallback dell'host in `/quizzes/index.html`.
La configurazione obsoleta `routes.json` non viene utilizzata.
Distribuisci `dist`, non la cartella sorgente. I file tracciati `dist` vengono rigenerati
con `npm run build`; ricostruisci dopo modifiche alle dipendenze o al codice sorgente.

`?loc=en`, `?loc=es`, e quella parziale esistente `?loc=fr` traduzione rimane supportata
supportati. I parametri di lingua sconosciuti o ripetuti ripiegano sull’inglese.
I link alla home e ai quiz mantengono la lingua selezionata.
Gli ID dei quiz non validi mostrano un link per il recupero anziché una scheda del quiz vuota.

Dalla radice del repository, `npm run test:browser` crea copie di produzione isolate
copie per `/` e `/quizzes/`, verifica i caricamenti diretti e i ricaricamenti in Chromium, quindi
controlla la barra laterale di Docsify e le immagini locali. Rimuove le copie di compilazione e
arresta il server locale anche in caso di errore; non sostituisce mai i `dist` file.
La parte di Docsify richiede l'accesso alle risorse CDN fissate in `index.html`.

Riconoscimenti: grazie agli autori della versione originale di questa app per quiz: https://github.com/arpan45/simple-quiz-vue

## Distribuzione su Azure

La distribuzione in Azure è facoltativa; il programma e i quiz locali non richiedono una
risorsa cloud a pagamento. Esamina prima il piano selezionato, le autorizzazioni e i costi.

Segui l'attuale [guida rapida di Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
per connettere un repository che controlli. Usa queste impostazioni di compilazione per questa app:

| Impostazione | Valore |
| --- | --- |
| Posizione dell'app | `quiz-app` |
| Posizione dell'API | Lascia vuoto; questa app quiz non ha un'API |
| Posizione dell'output | `dist` |
| Comando di compilazione | `npm run build` |

Esamina il workflow generato per la tua distribuzione anziché copiare un vecchio
modello di workflow. Conserva le credenziali di distribuzione nei segreti di GitHub Actions, mai
nei file sorgente o negli output dei notebook. Usa la versione di Node.js supportata descritta
sopra e installa le dipendenze con `npm ci`.

La build copia `public/staticwebapp.config.json` in `dist`. Consulta l'attuale
[riferimento di configurazione](https://learn.microsoft.com/azure/static-web-apps/configuration)
per il fallback di navigazione e le distribuzioni su sottopercorsi. Dopo la distribuzione, apri e
ricarica un URL diretto di un quiz, ad esempio `/quiz/0?loc=en`; verifica che gli URL delle risorse mancanti
restituiscano 404 anziché la pagina HTML di ingresso.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->