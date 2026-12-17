# Visualizzare le relazioni: tutte le About Honey 🍯

|![ Sketchnnota di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizzare le relazioni - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

Proseguendo con gli esempi incentrati sulla natura, esplora le relazioni tra produzione di miele, numero di colonie, resa e prezzo usando un dataset derivato dal [Dipartimento dell’Agricoltura degli Stati Uniti](https://www.nass.usda.gov/About_NASS/index.php). Le righe descrivono stati e anni, non varietà di miele.

Questo dataset storico contiene 626 osservazioni relative a 44 stati degli Stati Uniti dal 1998 al 2012, con una riga per ogni stato di rilevazione/e anno. La copertura varia a seconda dell’anno. I prezzi sono espressi in USD nominali per libbra (non corretti per l’inflazione); la produzione è misurata in libbre e la resa in libbre per colonia. Queste osservazioni possono mostrare associazioni, ma non permettono di stabilire cosa abbia causato i cambiamenti nella salute delle api né di descrivere le condizioni attuali.

Puoi chiederti come variano produzione e prezzo all’interno di uno stato oppure confrontare la resa per colonia tra stati. Il periodo coincide in parte con le segnalazioni della [sindrome dello spopolamento degli alveari](https://npic.orst.edu/envir/ccd.html), ma questo dataset non contiene misure dirette di tale sindrome, delle malattie o della salute delle singole api.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/22)

In questa lezione puoi usare Seaborn, che hai già utilizzato, come una valida libreria per visualizzare le relazioni tra variabili. È particolarmente interessante l’uso della `relplot` funzione che consente di visualizzare rapidamente con grafici a dispersione e grafici a linee le «[relazioni statistiche](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)», aiutando chi analizza i dati a capire meglio come le variabili sono correlate tra loro.

## Grafici a dispersione

Usa un grafico a dispersione per mostrare come è cambiato nel tempo, anno per anno e per stato, il prezzo del miele. Seaborn, usando `relplot`, raggruppa comodamente i dati per stato e visualizza punti dati sia per dati categorici sia per dati numerici. 

Cominciamo importando i dati e Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Si nota che i dati sul miele contengono diverse colonne interessanti, tra cui l’anno e il prezzo per libbra. Esploriamo questi dati, raggruppati per stato degli Stati Uniti:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Crea un grafico a dispersione di base per mostrare la relazione tra il prezzo per libbra del miele e lo stato di origine negli Stati Uniti. Rendi l’ `y` asse abbastanza alto da mostrare tutti gli stati:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![grafico a dispersione 1](../../../../translated_images/it/scatter1.5e1aa5fd6706c5d1.webp)

Ora mostra gli stessi dati usando una tavolozza nei toni del miele per illustrare come cambia il prezzo nel corso degli anni. Puoi farlo aggiungendo un parametro «hue» per mostrare il cambiamento anno per anno:

> ✅ Per valori ordinati come gli anni, scegli una tavolozza sequenziale con una progressione chiara da chiaro a scuro. Consulta [la guida di Seaborn alle tavolozze di colori](https://seaborn.pydata.org/tutorial/color_palettes.html). Mantieni una legenda e un’alternativa tabellare: il solo colore non è accessibile a tutti i lettori.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![grafico a dispersione 2](../../../../translated_images/it/scatter2.c0041a58621ca702.webp)

Controlla i valori effettivi di uno stato invece di affidarti solo ai colori. Il prezzo nominale dell’Arizona è più alto alla fine del periodo rispetto all’inizio, ma non aumenta ogni anno:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Un altro modo per codificare l’anno è usare la dimensione dei punti anziché il colore. I punti più grandi rappresentano gli anni più recenti, non prezzi più alti; la posizione orizzontale continua a indicare il prezzo. Una legenda delle dimensioni aiuta i lettori a distinguere le due codifiche:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Puoi vedere che i punti diventano gradualmente più grandi.

![grafico a dispersione 3](../../../../translated_images/it/scatter3.3c160a3d1dcb36b3.webp)

I cambiamenti nella produzione potrebbero aiutare a spiegare l’andamento dei prezzi? È una domanda da approfondire, non una conclusione. Questi dati da soli non permettono di distinguere tra offerta, domanda, inflazione, variazioni nella raccolta dei dati o effetti ambientali. Per cominciare, confronta i riepiloghi annuali.

## Grafici a linee

Domanda: il prezzo del miele per libbra è chiaramente aumentato anno dopo anno? Il modo più semplice per scoprirlo è creare un unico grafico a linee:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Il prezzo medio per stato generalmente aumenta nell’intero periodo, ma non ogni anno. Per esempio, passa da circa $1.37/lb nel 2002 a $1.49/lb nel 2003, poi scende a $1.28/lb nel 2004. Anche il numero di stati di rilevazione passa da 44 a 41 nel 2004.

![grafico a linee 1](../../../../translated_images/it/line1.f36eb465229a3b1f.webp)

✅ Prima di tracciare i dati, eseguiamo un’aggregazione esplicita: `mean_price` è la media semplice dei prezzi degli stati di rilevazione, non un prezzo nazionale ponderato per la produzione. `totalprod` e `numcol` sono i totali degli stati di rilevazione. `yieldpercol` è la produzione totale divisa per il numero totale di colonie (una resa ponderata per colonia). `estimator=None, errorbar=None` evita una seconda aggregazione o una banda di confidenza bootstrap. Un intervallo intorno alla media degli stati non esprimerebbe l’incertezza su un totale nazionale. Consulta [il tutorial di Seaborn sulle relazioni](https://seaborn.pydata.org/tutorial/relational.html).

La produzione di miele degli stati di rilevazione è aumentata o diminuita dal 2002 al 2003? Confronta i totali annuali:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![grafico a linee 2](../../../../translated_images/it/line2.a5b3493dc01058af.webp)

La produzione aumenta da 171.265.000 lb nel 2002 a 181.372.000 lb nel 2003, con 44 stati di rilevazione in entrambi gli anni. In quel periodo sono aumentate sia la produzione sia la media dei prezzi statali; la semplice spiegazione «meno produzione significa prezzo più alto» non descrive questo confronto.

Questo confronto non permette di individuare la causa della variazione di prezzo. Esamina poi le osservazioni a livello statale per vedere quali andamenti sono nascosti dai totali annuali.

## Griglie di grafici

Una **griglia a facet** ripete lo stesso grafico in pannelli distinti per gruppi di osservazioni. Qui ogni pannello mostra un anno, con le stesse variabili e scale sugli assi, facilitando i confronti. Quindici pannelli annuali sono già tanti: evita di suddividere per stato e anno insieme, a meno che i lettori riescano comunque a seguire il risultato.

Crea una griglia a facet continuando a usare `relplot` come consigliato dalla [documentazione di Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Ogni punto rappresenta un’osservazione di stato/e anno. Non collegare stati diversi con una linea: non hanno un ordine naturale lungo questo asse. Confronta la resa e il numero di colonie in ciascun anno, con tre facet per riga:

![griglia a facet](../../../../translated_images/it/facet.6a34851dcd540050.webp)

Cerca stati con un numero di colonie o rese insolitamente elevati e verifica nella tabella i punti che ti interessano. Pannelli dall’aspetto simile non dimostrano che le condizioni siano rimaste invariate.

## Grafici a doppio asse

Un **grafico a linee con doppio asse** condivide un asse orizzontale, ma assegna a ciascuna serie una scala verticale distinta. Il metodo [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) di Matplotlib consente di confrontare il numero totale di colonie con la resa per colonia, che hanno unità diverse. Leggi ciascuna linea usando il proprio asse etichettato:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![grafici sovrapposti](../../../../translated_images/it/dual-line.a4c28ce659603fab.webp)

I due assi hanno scale scelte indipendentemente: le intersezioni non implicano valori uguali né causalità. Prova a usare grafici separati e allineati verticalmente, un’alternativa meno ambigua. Le immagini storiche qui sopra illustrano versioni precedenti; gli esempi eseguibili mostrano ora i totali espliciti degli stati di rilevazione, la resa ponderata e i grafici a dispersione sfaccettati. Interpreta solo il periodo 1998–2012 e controlla `annual['states']` le variazioni nella copertura.

Forza, api, forza!

🐝❤️

## 🚀 Sfida

In questa lezione hai imparato qualcosa in più su altri usi dei grafici a dispersione e delle griglie di grafici, incluse le griglie a facet. Mettiti alla prova creando una griglia a facet con un dataset diverso, magari uno che hai usato prima di queste lezioni. Osserva quanto tempo occorre per crearla e fai attenzione a quante griglie devi disegnare usando queste tecniche.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ripasso e studio individuale

I grafici a linee possono essere semplici o piuttosto complessi. Approfondisci la [documentazione di Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) sui diversi modi per crearli. Prova ad arricchire i grafici a linee realizzati in questa lezione con altri metodi elencati nella documentazione.

## Compito

[Immergiti nell’alveare](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->