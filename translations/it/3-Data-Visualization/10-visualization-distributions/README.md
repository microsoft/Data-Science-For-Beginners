# Visualizzare le distribuzioni

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizzare le distribuzioni - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

Nella lezione precedente, hai esaminato i valori sospetti dell’apertura alare e confrontato le categorie di uccelli in base alla lunghezza. Qui esplorerai la distribuzione delle misurazioni tra le specie elencate. Un valore sospetto merita di essere esaminato; un valore anomalo non è automaticamente un errore.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Esplora il dataset degli uccelli

Un altro modo per approfondire i dati è osservarne la distribuzione, ovvero il modo in cui i dati sono organizzati lungo un asse. Per esempio, potresti voler conoscere la distribuzione generale, in questo dataset, dell’apertura alare massima o della massa corporea massima degli uccelli del Minnesota. 

Scopriamo alcuni fatti sulle distribuzioni dei dati in questo dataset. Nel file _notebook.ipynb_ nella cartella principale di questa lezione, importa Pandas, Matplotlib e i tuoi dati:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Nome                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Anatra fischiatrice ventre nero | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Anatra fischiatrice fulva       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Oca delle nevi                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Oca di Ross                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Oca granaiola della tundra  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


In generale, puoi osservare rapidamente la distribuzione dei dati usando un grafico a dispersione, come abbiamo fatto nella lezione precedente:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![lunghezza massima per ordine](../../../../translated_images/it/scatter-wb.9d98b0ed7f0388af.webp)

Ogni punto rappresenta la lunghezza massima di una specie, in centimetri, raggruppata per ordine biologico. Per vedere quante specie rientrano in ciascun intervallo di una misurazione, usa un istogramma.

## Lavorare con gli istogrammi

Un **istogramma** suddivide i valori numerici in intervalli chiamati **classi**, e poi conta le osservazioni in ciascun intervallo. A differenza di un grafico a barre con categorie nominali, il suo asse orizzontale segue una scala numerica. Qui, `kind='hist'` traccia un istogramma della massa corporea massima; ogni riga conta una specie, non un singolo uccello.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuzione sull’intero dataset](../../../../translated_images/it/dist1-wb.0d0cac82e2974fbb.webp)

La maggior parte delle specie elencate ha una massa corporea massima inferiore a 2.000 g. Prova a usare 30 classi invece di 10 per vedere maggiori dettagli. La scelta delle classi cambia la visualizzazione, non le osservazioni sottostanti:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuzione sull’intero dataset con un parametro per classi più ampie](../../../../translated_images/it/dist2-wb.2c0a7a3499b2fbf5.webp)

La distribuzione completa è **asimmetrica a destra**: la maggior parte delle osservazioni si trova nella parte bassa, con una lunga coda verso le masse maggiori. Per studiare le specie più piccole, seleziona un sottoinsieme, ma descrivi chiaramente il filtro, perché il nuovo grafico non rappresenta più tutte le specie.

Seleziona le specie con una massa corporea massima maggiore di 1 g e minore di 60 g e usa 40 classi:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![istogramma filtrato](../../../../translated_images/it/dist3-wb.64b88db7f9780200.webp)

✅ Per tornare alla distribuzione completa, traccia `birds['MaxBodyMass']` anziché `filteredBirds['MaxBodyMass']`. Selezionare una colonna e filtrare le righe sono operazioni diverse.

Puoi anche provare alcune utili migliorie ai colori e alle etichette dell’istogramma:

Un **istogramma 2D** suddivide due assi numerici in classi rettangolari. Il colore di ciascun rettangolo indica quante osservazioni ricadono in quella coppia di intervalli. Confronta la massa corporea massima in grammi con la lunghezza massima in centimetri:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

La barra dei colori indica il numero di specie, non l’intensità di una correlazione. Esamina dove si concentrano le osservazioni, poi verifica se una relazione apparente persiste usando diverse scelte di classi.

![grafico 2D](../../../../translated_images/it/2D-wb.ae22fdd33936507a.webp)

Gli istogrammi funzionano bene, per impostazione predefinita, con i dati numerici. E se volessi visualizzare distribuzioni basate su dati testuali? 

## Esplora le distribuzioni basate su dati testuali nel dataset 

Questo dataset include anche informazioni utili sulla categoria degli uccelli, sul genere, sulla specie e sulla famiglia, oltre che sul loro stato di conservazione. Approfondiamo queste informazioni sulla conservazione. Qual è la distribuzione degli uccelli in base al loro stato di conservazione?

> ✅ Nel dataset si usano diverse sigle per descrivere lo stato di conservazione. Queste sigle provengono dalle [Categorie della Lista Rossa IUCN](https://www.iucnredlist.org/), un’organizzazione che cataloga lo stato delle specie.
> 
> - CR: in pericolo critico
> - EN: in pericolo
> - EX: estinto
> - LC: a rischio minimo
> - NT: prossimo alla minaccia
> - VU: vulnerabile

Raggruppa le aperture alari minime numeriche in base allo stato di conservazione. Usa gli stessi limiti delle classi per ogni gruppo, così i conteggi sono confrontabili. Qui **impiliamo** i conteggi: l’altezza totale indica il numero di specie in quella classe. Una visualizzazione **sovrapposta**, invece disegna barre trasparenti una sopra l’altra senza sommarne le altezze. L’asse y rappresenta un conteggio, non un’apertura alare o una massa.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![apertura alare e stato di conservazione, raggruppamento](../../../../translated_images/it/histogram-conservation-wb.3c40450eb072c14d.webp)

Il campione filtrato contiene 179 specie LC, 10 NT, 3 VU e 1 EN; EX e CR non hanno osservazioni. I conteggi grezzi riflettono quindi soprattutto il gruppo LC, e non dimostrano che l’apertura alare predica lo stato di conservazione. Confronta le proporzioni o applica altri filtri prima di formulare una conclusione. L’illustrazione storica qui sopra precede la versione con classi condivise e barre impilate; il grafico attuale dovrebbe riportare le etichette e i conteggi indicati nel codice.

## Grafici di densità

Una **stima della densità kernel (KDE)** traccia una stima uniforme di una distribuzione numerica. L’asse verticale rappresenta la densità di probabilità, non un conteggio: l’area sotto una curva normalizzata è 1. Non ha a che fare con la densità di popolazione degli uccelli, che richiederebbe il conteggio dei singoli uccelli per unità di area.

Per lavorare con i grafici di densità, familiarizza con una nuova libreria per la visualizzazione dei dati, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Dopo aver caricato Seaborn, prova un semplice grafico di densità:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Grafico di densità](../../../../translated_images/it/density1.8801043bd4af2567.webp)

La curva riassume gli stessi valori di apertura alare minima dell’istogramma, ma la sua altezza non è direttamente confrontabile con una barra di conteggio. Come spiega la [documentazione di Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , l’attenuazione può nascondere la struttura dei dati o estendersi oltre i limiti validi. Le osservazioni insolite sono un motivo per esaminare i dati, non per eliminarle automaticamente.

Ora stima la distribuzione della massa corporea massima. Questa stima la densità a partire dalle osservazioni originali; non attenua le altezze di un istogramma già esistente:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![curva della massa corporea più uniforme](../../../../translated_images/it/density2.8e7647257060ff54.webp)

La **larghezza di banda** controlla l’attenuazione. Un valore più piccolo `bw_adjust` rivela più variazioni locali; un valore maggiore attenua maggiormente. Nessuna delle due impostazioni è automaticamente più accurata:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![curva della massa corporea meno uniforme](../../../../translated_images/it/density3.84ae27da82f31e6b.webp)

✅ Leggi i parametri disponibili per questo tipo di grafico e prova a sperimentare!

Confronta le distribuzioni della massa corporea per ordine biologico. Con `common_norm=False`, la curva di ciascun gruppo ha un’area pari a 1, quindi confronti le forme e non le dimensioni dei gruppi. Affianca al grafico una tabella dei conteggi per indicare quanti dati supportano ciascuna curva:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![massa corporea per ordine](../../../../translated_images/it/density4.e9d6c033f15c500f.webp)

Puoi anche confrontare due variabili. Una stima della densità kernel (KDE) richiede un numero sufficiente di osservazioni variabili. Mantieni tutte le specie come punti, ma stima la densità solo per i gruppi con almeno cinque osservazioni e una covarianza non singolare (variazione in entrambe le direzioni). Questa precauzione didattica non garantisce l’affidabilità statistica.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![densità multiple sovrapposte](../../../../translated_images/it/multi.56548caa9eae8d0f.webp)

Le tre osservazioni Vulnerable e l’unica osservazione Endangered restano visibili come punti, non come contorni di densità inaffidabili. Prima di interpretare il raggruppamento apparente, verifica se un campione più ampio lo confermerebbe.

## 🚀 Sfida

Trova esempi di istogrammi usati in un altro campo. Quale misurazione viene rappresentata, che cosa conta ciascuna classe e in che modo la larghezza delle classi influenza il messaggio? Un grafico più complesso non è automaticamente più utile.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ripasso e studio autonomo

In questa lezione hai usato Matplotlib e hai iniziato a lavorare con Seaborn per creare grafici più sofisticati. Fai qualche ricerca su `kdeplot` in Seaborn, una «curva continua di densità di probabilità in una o più dimensioni». Leggi [la documentazione](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) per capire come funziona.

## Compito

[Metti in pratica le tue competenze](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->