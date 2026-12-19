# Esempi di data science per principianti

Benvenuti nella directory degli esempi! Questa raccolta di esempi semplici e corredati da commenti chiari è pensata per aiutarti a iniziare con la data science, anche se sei alle prime armi.

## 📚 Cosa troverai qui

Ogni esempio è autonomo e include:

- **Commenti chiari** che spiegano ogni passaggio
- **Codice semplice e leggibile** che illustra un concetto alla volta
- **Contesto reale** per aiutarti a capire quando e perché usare queste tecniche
- **Risultato previsto** così saprai cosa aspettarti

## 🚀 Per iniziare

### Prerequisiti

Prima di eseguire questi esempi, assicurati di avere:

- L'ambiente descritto nella [Guida all'installazione](../INSTALLATION.md): CPython 3.13.5 è la versione di riferimento riproducibile per l'apprendimento; sono supportati anche Python 3.12 e gli aggiornamenti correttivi mantenuti della versione 3.13. Prima di scegliere la versione correttiva esatta più vecchia, leggi l'avvertenza sulla sicurezza riportata nella guida.
- Una conoscenza di base di come eseguire gli script Python

### Installazione delle librerie necessarie

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Esecuzione degli esempi

Gli script individuano i set di dati inclusi in base alla posizione dei propri file, quindi funzionano sia dalla directory radice del repository sia da `examples`. Per esempio:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

L'esempio 05 si mette in pausa dopo aver presentato le domande. Usa `--no-pause` per un'esecuzione non presidiata. Gli esempi 04 e 05 generano rispettivamente quattro grafici sul miele e due sugli uccelli; senza `--output-dir`, le immagini vengono salvate nella directory corrente. Non eseguire il commit dei grafici generati. Su una macchina senza interfaccia grafica, imposta `MPLBACKEND=Agg` nella shell prima di eseguire.

Punti di controllo previsti: l'esempio 01 riporta una media di **87.60** e il punteggio massimo di Diana, pari a **95**; l'esempio 02 carica **443 righe e 13 colonne**; l'esempio 03 individua **ND** con **33.120.000 libbre** nel 2012. L'esempio 05 individua il cigno reale come uccello più pesante e l'aquila calva come quella con la maggiore apertura alare nei dati inclusi. Si tratta di risultati storici del set di dati, non di stime attuali della popolazione o della produzione.

Esegui `python -m unittest discover -s scripts -p "test_examples.py"` dalla directory radice del repository per verificare gli script, le directory di lavoro, l'output reindirizzato e i file PNG generati.

## 📖 Panoramica degli esempi

### 1. Hello World: lo stile della data science

**File:** `01_hello_world_data_science.py`

Il tuo primo programma di data science! Impara a:

- Caricare un set di dati semplice
- Visualizzare informazioni di base sui dati
- Stampare il tuo primo risultato di data science

Perfetto per chi è alle prime armi e vuole vedere in azione il proprio primo programma di data science.

---

### 2. Caricamento ed esplorazione dei dati

**File:** `02_loading_data.py`

Impara i fondamenti dell'elaborazione dei dati:

- Leggere dati da file CSV
- Visualizzare le prime righe del set di dati
- Ottenere statistiche di base sui dati
- Comprendere i tipi di dati

Spesso è il primo passo di qualsiasi progetto di data science!

---

### 3. Analisi semplice dei dati

**File:** `03_simple_analysis.py`

Esegui la tua prima analisi dei dati:

- Calcolare statistiche di base (media, mediana, moda)
- Trovare i valori massimi e minimi
- Contare le occorrenze dei valori
- Filtrare i dati in base a condizioni

Scopri come rispondere a semplici domande sui tuoi dati.

---

### 4. Fondamenti di visualizzazione dei dati

**File:** `04_basic_visualization.py`

Crea le tue prime visualizzazioni:

- Creare un semplice grafico a barre
- Creare un grafico a linee
- Generare un grafico a torta
- Salvare le visualizzazioni come immagini

Impara a comunicare visivamente i risultati!

---

### 5. Lavorare con dati reali

**File:** `05_real_world_example.py`

Metti insieme tutti gli elementi con un esempio completo:

- Caricare dati reali dal repository
- Esaminare i dati mancanti e spiegare le scelte di pulizia più appropriate
- Eseguire l'analisi
- Creare visualizzazioni significative
- Trarre conclusioni

Questo esempio illustra un flusso di lavoro completo, dall'inizio alla fine.

---

## 🎯 Come usare questi esempi

1. **Inizia dall'inizio**: Gli esempi sono numerati in ordine di difficoltà. Inizia da `01_hello_world_data_science.py` e procedi nell'ordine.

2. **Leggi i commenti**: Ogni file contiene commenti dettagliati che spiegano cosa fa il codice e perché. Leggili attentamente!

3. **Sperimenta**: Prova a modificare il codice. Cosa succede se cambi un valore? Fai qualche danno e poi rimedia: è così che si impara!

4. **Esegui il codice**: Esegui ogni esempio e osserva il risultato. Confrontalo con ciò che ti aspettavi.

5. **Amplialo**: Una volta compreso un esempio, prova ad ampliarlo con le tue idee.

## 💡 Consigli per principianti

- **Non avere fretta**: Dedica del tempo a comprendere ogni esempio prima di passare al successivo
- **Scrivi il codice tu stesso**: Non limitarti a copiare e incollare. Scrivere il codice ti aiuta a imparare e a ricordarlo
- **Cerca i concetti che non conosci**: Se trovi qualcosa che non capisci, cercalo online o nelle lezioni principali
- **Fai domande**: Unisciti al [canale Discord dedicato](https://aka.ms/foundry/discord) se hai bisogno di aiuto
- **Esercitati regolarmente**: Prova a programmare un po' ogni giorno, invece di fare lunghe sessioni una volta alla settimana

## 🔗 Prossimi passi

Dopo aver completato questi esempi, sarai pronto a:

- Seguire le lezioni del programma principale
- Provare gli esercizi presenti in ogni cartella delle lezioni
- Esplorare i notebook Jupyter per approfondire
- Creare i tuoi progetti di data science

## 📚 Risorse aggiuntive

- [Programma principale](../README.md) - Il corso completo di 20 lezioni
- [Per gli insegnanti](../for-teachers.md) - Usare questo programma in classe
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Risorse gratuite per l'apprendimento online
- [Documentazione Python](https://docs.python.org/3/) - Riferimento ufficiale di Python

## 🤝 Contribuire

Hai trovato un bug o hai un'idea per un nuovo esempio? I contributi sono benvenuti! Consulta la nostra [Guida per contribuire](../CONTRIBUTING.md).

---

**Buono studio! 🎉**

Ricorda: ogni esperto è stato un principiante. Procedi un passo alla volta e non aver paura di sbagliare: gli errori fanno parte del percorso di apprendimento!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->