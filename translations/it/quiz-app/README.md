# Quiz

Questi quiz sono quelli da svolgere prima e dopo le lezioni del programma di studi di data science disponibile su https://aka.ms/datascience-beginners
## Aggiungere un set di quiz tradotto

Aggiungi una traduzione dei quiz creando strutture di quiz corrispondenti nelle cartelle `assets/translations`. I quiz canonici si trovano in `assets/translations/en`. I quiz sono suddivisi in diversi gruppi. Assicurati di allineare la numerazione alla sezione corretta dei quiz. Questo programma comprende 40 quiz in totale, con la numerazione che parte da 0.

Dopo aver modificato le traduzioni, modifica il file index.js nella cartella delle traduzioni per importare tutti i file seguendo le convenzioni in `en`.

Modifica il file `index.js` in `assets/translations` per importare i nuovi file tradotti.

Poi, modifica il menu a discesa in `App.vue` in questa app per aggiungere la tua lingua. Fai corrispondere l'abbreviazione localizzata al nome della cartella della tua lingua.

Infine, modifica tutti i link ai quiz nelle lezioni tradotte, se presenti, per includere questa localizzazione come parametro di query: ad esempio `?loc=fr`.



## Configurazione del progetto

Usa Node.js 22.13.0+ (22.x), 24+ (24.x) o 26+ e npm.
Esegui questi comandi da `quiz-app`:

```sh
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

I test coprono il routing dei quiz, la selezione della lingua, il feedback sulle risposte e il completamento.

### Personalizzazione della configurazione

L'app usa Vue 3, Vue Router 4, vue-i18n 11 e Vite. Consulta la
[documentazione di riferimento sulla configurazione di Vite](https://vite.dev/config/). Vue CLI e Babel non sono
più necessari. I dati dei quiz restano in `src/assets/translations`; vengono visualizzati
come testo semplice e non vengono compilati come modelli di messaggi vue-i18n.

La base pubblica predefinita è `/`. Per una distribuzione in un sottopercorso, esegui
`npm run build -- --base=/quizzes/` (oppure `npm run serve -- --base=/quizzes/`
per lo sviluppo locale). La cronologia del router e gli URL delle risorse usano la stessa base.
Configura l'host per fornire `index.html` per le route della cronologia, come `/quiz/0`;
per una distribuzione in un sottopercorso, limita il fallback anche a tale sottopercorso.
Il file `public/routes.json` esistente e la favicon vengono copiati in `dist` senza modifiche.
Distribuisci `dist`, non la cartella sorgente. I file `dist` versionati vengono rigenerati
con `npm run build`; ricompila dopo le modifiche alle dipendenze o al codice sorgente.

`?loc=en`, `?loc=es` e la traduzione parziale esistente `?loc=fr` restano
supportati. I parametri della lingua sconosciuti o ripetuti comportano il ripristino dell'inglese.
I link alla home e ai quiz mantengono la lingua selezionata.

Riconoscimenti: grazie agli autori della versione originale di questa app per quiz: https://github.com/arpan45/simple-quiz-vue

## Distribuzione su Azure

Ecco una guida passo passo per iniziare:

1. Crea un fork del repository GitHub
Assicurati che il codice della tua app Web statica si trovi nel tuo repository GitHub. Crea un fork di questo repository.

2. Crea un'app Web statica di Azure
- Crea un [account Azure](http://azure.microsoft.com)
- Vai al [portale di Azure](https://portal.azure.com) 
- Fai clic su “Crea una risorsa” e cerca “Static Web App”.
- Fai clic su “Crea”.

3. Configura l'app Web statica
- Informazioni di base: Abbonamento: seleziona il tuo abbonamento Azure.
- Gruppo di risorse: crea un nuovo gruppo di risorse o usane uno esistente.
- Nome: assegna un nome alla tua app Web statica.
- Area: scegli l'area più vicina ai tuoi utenti.

- #### Dettagli della distribuzione:
- Origine: seleziona “GitHub”.
- Account GitHub: autorizza Azure ad accedere al tuo account GitHub.
- Organizzazione: seleziona la tua organizzazione GitHub.
- Repository: scegli il repository che contiene la tua app Web statica.
- Branch: seleziona il branch da cui vuoi effettuare la distribuzione.

- #### Dettagli della compilazione:
- Preimpostazioni di compilazione: scegli il framework usato per creare la tua app (ad es. React, Angular, Vue e così via).
- Percorso dell'app: specifica la cartella che contiene il codice della tua app (ad es. / se si trova nella cartella radice).
- Percorso dell'API: se hai un'API, specificane il percorso (facoltativo).
- Percorso di output: specifica la cartella in cui viene generato l'output della compilazione (ad es. build o dist).

4. Rivedi e crea
Controlla le impostazioni e fai clic su “Crea”. Azure configurerà le risorse necessarie e creerà un flusso di lavoro GitHub Actions nel tuo repository.

5. Flusso di lavoro GitHub Actions
Azure creerà automaticamente un file del flusso di lavoro GitHub Actions nel tuo repository (.github/workflows/azure-static-web-apps-<name>.yml). Questo flusso di lavoro gestirà il processo di compilazione e distribuzione.

6. Monitora la distribuzione
Vai alla scheda “Actions” nel tuo repository GitHub.
Dovresti vedere un flusso di lavoro in esecuzione. Questo flusso di lavoro compilerà e distribuirà la tua app Web statica su Azure.
Una volta completato il flusso di lavoro, la tua app sarà disponibile all'URL Azure fornito.

### Esempio di file del flusso di lavoro

Ecco un esempio di come potrebbe apparire il file del flusso di lavoro GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Risorse aggiuntive
- [Documentazione di Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentazione di GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->