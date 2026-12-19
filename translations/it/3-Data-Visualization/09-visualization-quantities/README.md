# Visualizzare le quantità

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizzare le quantità - _Schizzo di [@nitya](https://twitter.com/nitya)_ |

In questa lezione userai Python per confrontare le misurazioni e contare le categorie in un set di dati di specie di uccelli del Minnesota. Ognuna delle 443 righe descrive una specie, non un singolo uccello né un censimento della popolazione. Esaminerai anche le misurazioni sospette, anziché dare per scontato che un set di dati preparato sia privo di errori.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Osservare l’apertura alare con Matplotlib

Un’ottima libreria per creare grafici e diagrammi di vario tipo, semplici o sofisticati, è [Matplotlib](https://matplotlib.org/stable/index.html). In generale, il processo di rappresentazione grafica dei dati con queste librerie prevede l’individuazione delle parti del dataframe che si desidera analizzare, l’esecuzione delle trasformazioni necessarie su tali dati, l’assegnazione dei valori agli assi x e y, la scelta del tipo di grafico da mostrare e infine la visualizzazione del grafico. Matplotlib offre un’ampia varietà di visualizzazioni, ma in questa lezione ci concentreremo su quelle più adatte a rappresentare le quantità: grafici a linee, grafici a dispersione e grafici a barre.

> ✅ Scegli il grafico più adatto alla struttura dei tuoi dati e alla storia che vuoi raccontare. 
>
> - Per analizzare le tendenze nel tempo: grafico a linee
> - Per confrontare i valori delle categorie: grafico a barre o a colonne
> - Per mostrare come le parti si rapportano al tutto: grafico a torta
> - Per mostrare la distribuzione di un valore numerico: istogramma o box plot
> - Per mostrare le relazioni tra due misurazioni: grafico a dispersione

Se hai un set di dati e vuoi scoprire quanto è presente un determinato elemento, uno dei primi compiti da svolgere è esaminarne i valori. 

✅ Sono disponibili ottimi «promemoria» per Matplotlib [qui](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Crea un grafico a linee dei valori dell’apertura alare degli uccelli

Apri il `notebook.ipynb` file nella cartella radice di questa lezione e aggiungi una cella.

> Nota: i dati sono archiviati nella cartella radice di questo repository, nella `/data` cartella.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Questi dati combinano testo e numeri:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Rappresentiamo graficamente i valori massimi dell’apertura alare. Questa prima linea collega le righe nell’ordine del set di dati, non in ordine temporale: i segmenti di collegamento servono a illustrare il grafico e non dimostrano una tendenza. Le lunghezze e le aperture alari sono espresse in centimetri (cm), mentre la massa corporea è espressa in grammi (g), e i valori sospetti vengono esaminati di seguito.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Apertura alare massima](../../../../translated_images/it/max-wingspan-02.e79fd847b2640b89.webp)

Cosa noti subito? Sembra esserci almeno un valore anomalo: è un’apertura alare davvero notevole! Un’apertura alare di 2300 centimetri equivale a 23 metri: ci sono pterodattili che si aggirano per il Minnesota? Esaminiamo la questione.

Potresti ordinare le misurazioni in Excel per individuare questi valori insoliti. Qui, continua a esaminarli direttamente nel grafico; non correggerli senza aver verificato la fonte e le unità di misura.

Aggiungi etichette all’asse x per indicare di quali uccelli si tratta:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![apertura alare con etichette](../../../../translated_images/it/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Anche impostando la rotazione delle etichette a 45 gradi, ce ne sono troppe per poterle leggere. Proviamo un’altra strategia: etichettiamo solo i valori anomali e posizioniamo le etichette all’interno del grafico. Puoi usare un grafico a dispersione per fare più spazio alle etichette:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Che cosa succede qui? Hai usato `tick_params` per nascondere le etichette in basso e poi hai creato un ciclo sul set di dati degli uccelli. Tracciando il grafico con piccoli punti blu rotondi usando `bo`, hai verificato se qualche uccello avesse un’apertura alare massima superiore a 500 e, in tal caso, hai visualizzato l’etichetta accanto al punto. Hai spostato leggermente le etichette lungo l’asse y (`y * (1 - 0.05)`) e hai usato il nome dell’uccello come etichetta.

Che cosa hai scoperto?

![valori anomali](../../../../translated_images/it/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtra i dati

L’aquila calva e il falco della prateria hanno aperture alari registrate insolitamente grandi. Un **valore anomalo** è un valore molto distante dalla maggior parte degli altri; potrebbe indicare un’incongruenza nelle unità, un errore di registrazione o un’osservazione reale. Il solo grafico non permette di stabilire quale sia il caso. Per fare un confronto, crea un grafico escludendo temporaneamente queste due specie:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Questo grafico esclude temporaneamente due aperture alari sospette; non modifica `birds`. Verifica le unità di misura consultando la fonte prima di correggere le misurazioni. Mantieni tutti gli uccelli per i conteggi e le lunghezze, che non dipendono da queste aperture alari.

![grafico a dispersione delle aperture alari](../../../../translated_images/it/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Ora che è più facile confrontare le aperture alari rimanenti, torna al set di dati completo per affrontare altre domande.

I grafici a linee e a dispersione possono rappresentare i valori dei dati e le loro distribuzioni, ma vogliamo concentrarci sui valori insiti in questo set di dati. Potresti creare visualizzazioni per rispondere alle seguenti domande sulle quantità:

> - Quante specie elencate appartengono a ciascuna categoria di uccelli?
> - Quante specie elencate hanno ciascuno degli stati di conservazione registrati?
> - Quante specie elencate appartengono a ciascun genere o ordine (gruppi di classificazione biologica)?

## Esplora i grafici a barre

I grafici a barre sono utili quando devi mostrare raggruppamenti di dati. Esploriamo le categorie di uccelli presenti in questo set di dati per scoprire quale è la più comune in termini di numero.

Nel file del notebook, crea un grafico a barre di base.

✅ Usa tutti i record delle 443 specie per contare le categorie. Un’apertura alare sospetta non invalida la categoria di una specie.

Scegli una quantità espressa in un’unica unità di misura chiara. Conta le specie per categoria invece di sovrapporre lunghezze e masse, che non possono essere sommate in modo significativo:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Molti nomi di categorie affollano l’asse orizzontale. Disponi le barre in orizzontale per rendere le etichette più leggibili, senza modificare i conteggi.

✅ Nota che usi Pandas per gestire i dati e poi affidi la creazione del grafico a Matplotlib.

Poiché le categorie sono numerose, posiziona le relative etichette sull’asse verticale e usa barre orizzontali:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![categoria e lunghezza](../../../../translated_images/it/category-counts-02.0b9a0a4de42275ae.webp)

Ducks/Geese/La categoria Waterfowl contiene il maggior numero di specie elencate: 45. Questo non significa che comprenda il maggior numero di singoli uccelli in Minnesota; il set di dati non misura l’abbondanza. Includi i conteggi per categoria in una tabella accanto al grafico, in modo che i lettori possano consultare i valori esatti senza doverli ricavare dall’immagine.

✅ Prova a effettuare altri conteggi su questo set di dati. C’è qualcosa che ti sorprende?

## Confronto dei dati

Puoi provare diversi confronti tra dati raggruppati creando nuovi assi. Prova a confrontare MaxLength di un uccello in base alla sua categoria:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![confronto dei dati](../../../../translated_images/it/category-length-02.7304bf519375c980.webp)

Confronta i valori con ciò che ti aspetti da questi uccelli, ma controlla la tabella prima di accettare il risultato. Un grafico dall’aspetto plausibile non dimostra che le misurazioni sottostanti siano corrette.

Puoi creare visualizzazioni a barre più interessanti sovrapponendo i dati. Sovrapponiamo la lunghezza minima e massima per una determinata categoria di uccelli:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Per ogni categoria c’è una barra che rappresenta il valore massimo più lungo e un’altra che rappresenta il valore minimo più corto. Questi valori estremi possono riferirsi a specie diverse, quindi la differenza non rappresenta l’intervallo di crescita di un singolo uccello. Le immagini storiche mostrano versioni precedenti; usa l’aggregazione esplicita e la legenda presenti nel codice attuale.

![valori sovrapposti](../../../../translated_images/it/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Sfida

Questo set di dati sugli uccelli offre moltissime informazioni sui diversi tipi di uccelli presenti in un particolare ecosistema. Cerca in Internet altri set di dati dedicati agli uccelli. Esercitati a creare grafici e diagrammi con questi dati per scoprire fatti che non conoscevi.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ripasso e studio individuale

Questa prima lezione ti ha fornito alcune informazioni su come usare Matplotlib per visualizzare le quantità. Approfondisci altri modi per lavorare con i set di dati a fini di visualizzazione. [Plotly](https://github.com/plotly/plotly.py) è una libreria che non tratteremo in queste lezioni; dai un’occhiata a ciò che offre.

## Compito

[Linee, dispersioni e barre](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->