# Guida allo studio: acquisire sicurezza con i dati

Benvenuto! Non è necessario comprendere l'intero campo della data science prima di
iniziare. Parti da una domanda che ti sta a cuore, affronta un piccolo esempio
e usa ciò che impari per porre una domanda migliore.

Questa guida ti aiuta a orientarti nel [programma di 20 lezioni](README.md#lessons).
È un complemento alle lezioni, non sostituisce le relative spiegazioni,
i set di dati, i quiz o gli esercizi. Prendi appunti personali man mano che procedi.

## Introduzione

La data science usa le osservazioni per esaminare delle domande. Per esempio, un elenco
delle temperature giornaliere può aiutarti a descrivere una settimana, ma non può spiegare ogni
motivo per cui il tempo è cambiato. Imparare a distinguere ciò che i dati mostrano da ciò che
non possono stabilire è importante quanto imparare a scrivere codice.

Passerai dalle domande e dall'uso responsabile dei dati alla preparazione, ai grafici
e alla comunicazione. Le lezioni successive introducono i servizi cloud e il machine
learning, in cui un programma apprende schemi da esempi. Inizia dalle
attività in locale; non ti serve un account Azure per cominciare.

## Obiettivi di apprendimento

L'obiettivo è spiegare le tue scelte, non limitarsi a riprodurre un risultato. Un risultato
utile include la domanda, i dati utilizzati, i passaggi seguiti e i limiti
della conclusione.

Usa i seguenti obiettivi per valutare i tuoi progressi. Se uno ti sembra ancora poco familiare,
torna alla lezione corrispondente e prova un esempio più semplice prima di continuare.

- **Porre una domanda utile**: Individua cosa vuoi scoprire e se le
  osservazioni disponibili possono aiutarti a rispondere.
- **Lavorare con i dati in modo responsabile**: Verifica le autorizzazioni, la privacy e i possibili bias,
  ovvero distorsioni sistematiche nei dati o nel modo in cui li interpreti.
- **Preparare ed esplorare le osservazioni**: Individua i valori mancanti, confronta i gruppi e
  scegli calcoli adatti alla domanda.
- **Spiegare chiaramente un risultato**: Scegli un grafico adatto, descrivine le unità
  ed evita di sostenere che una relazione dimostri un rapporto di causa ed effetto.
- **Rendere il lavoro riproducibile**: Registra informazioni sufficienti perché un'altra persona
  possa ripetere i tuoi passaggi con gli stessi dati e software.

## Prerequisiti essenziali

Inizia dalla [guida all'installazione](INSTALLATION.md), poi esegui uno degli
[esempi introduttivi](examples/README.md). Questi piccoli programmi ti permettono di
verificare la configurazione prima di aprire un notebook più lungo.

Un notebook combina spiegazioni e celle di codice eseguibili. Il suo *kernel* è
il processo che esegue il codice e conserva i valori tra una cella e l'altra. Riavviare
il kernel ed eseguire le celle in ordine aiuta a individuare i passaggi che dipendono accidentalmente
da un esperimento precedente.

- **Nozioni di base di Python**: Esercitati a memorizzare valori, usare un elenco di elementi e chiamare
  una funzione, cioè un'operazione con un nome che può accettare input e restituire un
  risultato. La lezione 07 si basa su queste idee, anziché insegnare tutto Python.
- **Un ambiente separato**: Usa l'ambiente Python documentato per il corso,
  una raccolta di pacchetti mantenuta separata dagli altri progetti. Segui le
  versioni supportate e le indicazioni di sicurezza riportate nella guida all'installazione, invece di
  installare versioni qualsiasi tra quelle disponibili.
- **Uno spazio per il tuo lavoro**: Tieni gli appunti e le copie degli esercizi separati dalle
  soluzioni di riferimento. Quando condividi un fork, non includere credenziali, dati privati o
  risultati generati.

## Pianifica il tuo percorso

Il corso suggerisce dieci settimane, con due lezioni a settimana. Consideralo un
aiuto per la pianificazione, non una scadenza: la statistica o un nuovo strumento di programmazione potrebbero
richiedere una sessione di studio aggiuntiva.

La tabella propone un piccolo risultato da raggiungere in ogni fase. Completa anche le
attività previste dalla lezione; questi brevi punti di verifica non sostituiscono il relativo
esercizio o le indicazioni sulla valutazione.

| Settimana | Lezioni | Un utile punto di verifica |
| --- | --- | --- |
| 1 | [01: Definizione della data science](1-Introduction/01-defining-data-science/README.md) e [02: Etica](1-Introduction/02-ethics/README.md) | Scrivi una domanda e individua chi potrebbe essere interessato dall'uso dei dati. |
| 2 | [03: Definizione dei dati](1-Introduction/03-defining-data/README.md) e [04: Statistica e probabilità](1-Introduction/04-stats-and-probability/README.md) | Descrivi i tipi di valori presenti in un set di dati e spiega una statistica riepilogativa senza fare affermazioni causali. |
| 3 | [05: Dati relazionali](2-Working-With-Data/05-relational-databases/README.md) e [06: Dati non relazionali](2-Working-With-Data/06-non-relational/README.md) | Spiega in quali casi tabelle correlate o record strutturati come documenti sono adatti a una domanda. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) e [08: Preparazione](2-Working-With-Data/08-data-preparation/README.md) | Carica una tabella, esamina i valori mancanti e spiega una scelta di pulizia dei dati. |
| 5 | [09: Quantità](3-Data-Visualization/09-visualization-quantities/README.md) e [10: Distribuzioni](3-Data-Visualization/10-visualization-distributions/README.md) | Confronta i gruppi e mostra la distribuzione delle misurazioni. |
| 6 | [11: Proporzioni](3-Data-Visualization/11-visualization-proportions/README.md) e [12: Relazioni](3-Data-Visualization/12-visualization-relationships/README.md) | Etichetta un confronto parte-tutto e spiega perché la correlazione non dimostra la causalità. |
| 7 | [13: Visualizzazioni significative](3-Data-Visualization/13-meaningful-visualizations/README.md) e [14: Ciclo di vita della data science](4-Data-Science-Lifecycle/14-Introduction/README.md) | Scegli un grafico adatto al pubblico e annota la provenienza dei dati. |
| 8 | [15: Analisi](4-Data-Science-Lifecycle/15-analyzing/README.md) e [16: Comunicazione](4-Data-Science-Lifecycle/16-communication/README.md) | Presenta un risultato con le relative prove e i suoi limiti. |
| 9 | [17: Concetti del cloud](5-Data-Science-In-Cloud/17-Introduction/README.md) e [18: Machine learning low-code](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Spiega quando le risorse cloud sono utili e individua autorizzazioni, costi e necessità di pulizia. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) e [20: Esempi del mondo reale](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Distingui l'addestramento (dall'apprendimento di schemi) dall'inferenza (che usa un modello addestrato per fare previsioni), e valuta un'affermazione sul mondo reale. |

Per un linguaggio di programmazione alternativo per i grafici, il
[percorso di visualizzazione con R](3-Data-Visualization/R/README.md) comprende le lezioni 09-12.
Segui le relative istruzioni di configurazione; un ambiente Python funzionante non installa R.

## Imposta una routine per le lezioni

Ora hai un percorso da seguire nel corso. Una routine ripetibile rende più facile
capire se una difficoltà dipende da una nuova idea, dai dati o dalla configurazione.

Prova a seguire la stessa sequenza per ogni lezione. I quiz sono un'occasione per individuare
cosa richiede un ripasso, non un motivo per affrettarsi o confrontare i propri ritmi con quelli
di qualcun altro.

1. **Prova il quiz preliminare alla lezione** e annota i termini che non conosci.
2. **Leggi la lezione in piccole sezioni**, spiegando ogni nuova idea con parole tue
   prima di copiare il codice.
3. **Esegui l'esempio nell'ambiente e nella directory di lavoro indicati**.
   La directory di lavoro è la cartella usata per risolvere i percorsi relativi dei file.
4. **Modifica un input e prevedi il risultato**. Confronta la tua previsione con
   ciò che accade davvero, poi prova l'esercizio prima di aprire la soluzione.
5. **Fai il quiz al termine della lezione e annota una breve riflessione**: su cosa ha funzionato,
   cosa ti ha sorpreso e cosa vuoi riprendere.

A volte una cella di esercizio incompleta è intenzionale. Usa le
istruzioni della lezione e la [guida alla convalida](VALIDATION.md) per distinguere un elemento TODO
per chi apprende da un esempio di riferimento che dovrebbe essere eseguibile senza modifiche.

## Esercitati con un piccolo calcolo

Prima di lavorare con un set di dati più ampio, prova un calcolo che puoi verificare a mano.
Le tre masse degli uccelli riportate sotto sono **valori di esercitazione inventati, espressi in grammi,**, non
osservazioni dal set di dati sugli uccelli del corso né un campione di una popolazione reale.

Esegui ogni esempio in una cella Python distinta. Ogni blocco contiene gli input
necessari, quindi puoi anche eseguirlo da solo. Per prima cosa conteremo le osservazioni,
poi calcoleremo la media e infine renderemo riutilizzabile il calcolo.

### Passaggio 1: contare le osservazioni

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Le parentesi quadre creano un *elenco*, una raccolta ordinata di valori.
`len` conta gli elementi e `print` mostra il risultato: `3`. Consideralo come
un controllo del numero di misurazioni su una scheda di registrazione prima di riepilogarle.

### Passaggio 2: calcolare la media

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

La *media* è la somma delle misurazioni divisa per il loro numero.
Qui, `20 + 35 + 45` è `100`, e `100 / 3` è circa `33.3` grammi.
Puoi anche immaginare di ripartire equamente la massa totale tra le tre osservazioni.

Il programma stampa `Mean mass: 33.3 g`. La `f` prima delle virgolette
fa sì che un valore racchiuso tra parentesi graffe compaia nel testo; `:.1f` visualizza una cifra decimale
Le cifre visualizzate arrotondate non modificano il calcolo memorizzato.

### Passaggio 3: riutilizzare il calcolo

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definisce una funzione e `masses` nomina l'elenco fornito quando la funzione viene
chiamata. `return` restituisce al chiamante la media calcolata. Il risultato è
ancora `Mean mass: 33.3 g`, ma ora puoi riutilizzare la stessa operazione con un altro
elenco di misurazioni numeriche in grammi.

`if not masses` verifica se l'elenco è vuoto. In tal caso,
`raise ValueError(...)` si interrompe con un messaggio chiaro, invece di dividere per zero.
Un elenco vuoto non significa che la media sia zero; significa che non è possibile calcolare alcuna media
dalle osservazioni fornite.

## Mettere insieme tutti gli elementi

Il piccolo esempio segue lo stesso schema di un'analisi più ampia: porre una
domanda, esaminare le osservazioni, eseguire un calcolo adeguato e spiegare
il significato del risultato. Un grafico o un modello addestrato aggiunge strumenti a questo processo;
non elimina la necessità di usare il proprio giudizio.

Usa questo ciclo per collegare le sezioni del corso. Le autorizzazioni, la privacy e i possibili
bias sono importanti durante tutto il processo, e un risultato inaspettato potrebbe riportarti alla
domanda iniziale.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Il diagramma usa Mermaid, un formato di diagramma basato su testo supportato da GitHub.
Se il tuo visualizzatore mostra il codice sorgente invece del disegno, leggi i passaggi in questo ordine:
domanda, dati, preparazione, analisi, comunicazione, poi un'altra domanda.

## Esercitazione guidata

Hai contato le osservazioni e calcolato una media. Ora modifica gli input
per vedere quali parti del risultato dipendono dai dati e quali dal loro
ordine.

Fai una previsione prima di ogni modifica, poi esegui di nuovo il terzo esempio.
Conserva nei tuoi appunti i valori originali, così potrai confrontare i risultati invece
di cercare di ricordarli.

1. Aggiungi `100` all'elenco di esercitazione. Prevedi se la media aumenterà o diminuirà.
2. Ripristina i valori originali e riordinali come `[45, 20, 35]`. Prevedi
   se il riordino modifica la media.
3. Prova `mean_mass([])` dopo aver definito la funzione. Leggi il messaggio di errore
   e spiega perché restituire zero sarebbe fuorviante.
4. Scrivi due frasi: una che descriva la media calcolata e un'altra
   che spieghi perché queste osservazioni inventate non possono descrivere tutti gli uccelli.

Per un passo successivo con dati reali del corso, prova gli
[esempi di caricamento e analisi](examples/README.md). Verifica la fonte dei dati,
le descrizioni delle colonne e le unità prima di interpretare un valore.

## Spiegazione guidata della soluzione

Dopo aver provato l'esercitazione, confronta il tuo ragionamento con queste spiegazioni.
Un risultato inaspettato è un indizio utile: controlla i valori di input e l'
operazione prima di presumere che serva un metodo più complesso.

La stessa funzione gestisce le prime due modifiche perché accetta un elenco come
input. La terza modifica mette volutamente alla prova il controllo degli input vuoti; l'
errore è previsto, non indica che l'installazione non funziona.

- **Aggiunta di un'osservazione più grande**: Il totale diventa `200` e il numero
  diventa `4`, quindi la media è `50.0 g`. Un valore più grande può spostare notevolmente la media,
  ecco perché è utile esaminare anche la distribuzione.
- **Modifica dell'ordine**: Il totale e il numero rimangono `100` e `3`, quindi la media
  visualizzata rimane `33.3 g`.
- **Rimozione di tutte le osservazioni**: La funzione genera `ValueError` con
  `Provide at least one mass in grams.` Raccogli o fornisci osservazioni valide
  prima di calcolare una media.
- **Spiegare il limite**: Potresti scrivere: «La media di questi tre
  valori di esercitazione è circa 33,3 g. Sono stati inventati per questo esercizio, quindi non
  stabiliscono la massa media di alcuna popolazione di uccelli».

## Verifica delle conoscenze

Fermati e spiega queste idee senza guardare il codice. Saperle esporre
con parole semplici è un buon modo per verificare che il calcolo abbia
senso per te.

Se una risposta non è chiara, torna al piccolo esempio invece di aggiungere altri
strumenti. Puoi confrontare il tuo ragionamento con le risposte suggerite qui sotto.

1. Perché un elenco vuoto non dovrebbe produrre una media pari a zero?
2. Se due misurazioni tendono ad aumentare insieme, ciò dimostra che una causa il cambiamento
   dell'altra?

<details>
<summary>Confronta il tuo ragionamento</summary>

Un elenco vuoto non contiene osservazioni. Zero è un possibile risultato misurato,
non sostituisce le prove mancanti.

No. Una relazione può riflettere altre influenze, il modo in cui le osservazioni sono state
selezionate o il caso. Stabilire la causalità richiede ulteriori prove e
un disegno di studio appropriato.

</details>

## Festeggia i tuoi progressi e scegli il prossimo passo

Hai un percorso di studio, una routine di lezione ripetibile e un piccolo calcolo
che sai spiegare e adattare. Mantieni queste abitudini anche quando i set di dati diventano più grandi:
esamina i dati in ingresso, verifica l’operazione e dichiara i limiti del risultato.

Prosegui con la prossima lezione del programma prima di aggiungere un’altra piattaforma.
Le attività nel cloud richiedono autorizzazioni e operazioni di pulizia specifiche, e un controllo
locale o automatizzato riuscito non dimostra che tutti i servizi ospitati siano
disponibili per il tuo account.

- **Approfondisci il machine learning classico**: Continua con
  [Machine Learning per principianti](https://github.com/microsoft/ML-For-Beginners)
  quando vuoi esercitarti ulteriormente nella scelta e nella valutazione dei modelli.
- **Esplora concetti più ampi di IA**: Usa
  [IA per principianti](https://github.com/microsoft/AI-For-Beginners) per studiare
  approcci che vanno oltre questo corso di data science.
- **Esplora separatamente l’IA generativa**: Usa
  [IA generativa per principianti](https://github.com/microsoft/generative-ai-for-beginners)
  per i sistemi che generano contenuti. Questa estensione facoltativa non sostituisce
  il percorso classico del corso su Azure Machine Learning.

Se un passaggio non funziona, consulta la [risoluzione dei problemi](TROUBLESHOOTING.md) e
[l’assistenza](SUPPORT.md), oppure chiedi nel
[canale Discord dedicato](https://aka.ms/foundry/discord).
Quando chiedi aiuto, indica la lezione, il comando,
le versioni del software e il messaggio di errore, ma rimuovi credenziali e dati personali.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->