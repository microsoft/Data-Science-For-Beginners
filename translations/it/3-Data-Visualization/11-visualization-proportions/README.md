# Visualizzare le proporzioni

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizzare le proporzioni - _Schizzo di [@nitya](https://twitter.com/nitya)_ |

In questa lezione visualizzerai **le proporzioni**: i conteggi delle categorie divisi per il numero totale di osservazioni. Il dataset di funghi Agaricus/Lepiota contiene 8.124 campioni ipotetici con 23 colonne. Il numero di righe non corrisponde al numero di specie distinte né è una stima della loro abbondanza in natura.

Questi campioni servono per imparare ad analizzare i dati, non per decidere se un fungo vero è sicuro da mangiare. Confronterai tre modi di visualizzare le parti di un insieme:

- Grafici a torta 🥧
- Grafici ad anello 🍩
- Grafici a waffle 🧇

> 💡 Usa gli esempi con Matplotlib e PyWaffle di questa lezione per esplorare il dataset dei funghi. Il repository [Charticulator di Microsoft](https://github.com/microsoft/charticulator) è archiviato; i relativi tutorial storici non costituiscono un percorso di apprendimento obbligatorio né aggiornato.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Impara a conoscere i tuoi funghi 🍄

I funghi sono molto interessanti. Importiamo un dataset per studiarli:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Viene stampata una tabella con alcuni dati utili per l'analisi:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Le colonne descrivono le categorie usando il testo. Per tracciare le proporzioni, conta le righe di ogni categoria: non è necessario assegnare numeri arbitrari ai nomi delle categorie. Nel profilo didattico pandas 2.3 del corso, queste colonne di testo usano il `object` dtype (tipo di dati):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Il risultato è:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Nelle versioni più recenti di pandas può essere dedotto invece un dtype stringa dedicato, quindi l'elenco qui sopra potrebbe essere diverso. La conversione facoltativa seguente cambia le colonne di testo rilevate nel `category` dtype; i passaggi per il conteggio funzionano sia con colonne di testo sia con colonne categoriche.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` è un nuovo riepilogo raggruppato per classe commestibile/e velenosa; le righe originali in `mushrooms` restano disponibili. `count()` conta le voci non mancanti in ogni colonna. In questo caso, i conteggi coincidono perché nelle colonne utilizzate per questi grafici non ci sono valori mancanti.


| Classe | Numero di campioni | Percentuale su 8.124 campioni |
| --- | ---: | ---: |
| Commestibile | 4,208 | 51.8% |
| Velenoso | 3,916 | 48.2% |

Questa tabella compatta riassume i conteggi usati qui sotto. La colonna di origine `population` contiene etichette di categoria come «Scattered»; `edibleclass['population']` contiene il **conteggio delle voci non mancanti**, e non rappresenta una popolazione di funghi misurata.

Se usi l'ordine presentato in questa tabella per creare le etichette delle categorie, puoi realizzare un grafico a torta:

## Torta!

Un **grafico a torta** suddivide un cerchio in spicchi proporzionali ai conteggi. Usa categorie mutuamente esclusive che, nel loro insieme, costituiscano l'intero indicato. Tieni accanto al grafico una tabella dei conteggi, così i lettori non dovranno stimare i valori in base all'ampiezza degli spicchi.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, un grafico a torta che mostra le proporzioni di questi dati per le due classi di funghi. È molto importante che l'ordine delle etichette sia corretto, soprattutto in questo caso; verifica quindi l'ordine con cui viene creato l'array delle etichette!

![grafico a torta](../../../../translated_images/it/pie1-wb.e201f2fcc3354131.webp)

## Grafici ad anello!

Un grafico a torta un po' più interessante dal punto di vista visivo è il grafico ad anello, che presenta un foro al centro. Esaminiamo i dati con questo metodo.

Dai un'occhiata ai vari habitat in cui crescono i funghi:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Qui raggruppi i dati per habitat. Gli habitat elencati sono 7, quindi usali come etichette per il grafico ad anello:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![grafico ad anello](../../../../translated_images/it/donut-wb.be3c12a22712302b.webp)

Questo codice aggiunge un cerchio bianco al centro del grafico a torta. Modifica `0.40` per regolare il raggio del foro, non le proporzioni sottostanti. Per sette categorie, spesso è più facile confrontare un grafico a barre orizzontali con etichette che gli spicchi.

I grafici ad anello possono essere modificati in vari modi per cambiare le etichette. In particolare, le etichette possono essere messe in risalto per migliorarne la leggibilità. Scopri di più nella [documentazione](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Ora che sai come raggruppare i dati e visualizzarli con un grafico a torta o ad anello, puoi esplorare altri tipi di grafici. Prova un grafico a waffle, un modo diverso per esaminare le quantità.

## Grafici a waffle!

Un grafico «waffle» visualizza le proporzioni come una griglia di quadrati. Usa [PyWaffle](https://pywaffle.readthedocs.io/) dall'ambiente condiviso [del corso](../../INSTALLATION.md); preparalo prima di aprire il notebook, invece di installare pacchetti nelle celle di analisi.

Seleziona una sezione dei dati da raggruppare:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Crea un grafico a waffle definendo le etichette e poi raggruppando i dati:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Ognuna delle 1.000 tessere rappresenta circa lo 0,1% delle osservazioni. Arrotondare per difetto le quote esatte e assegnare le tessere rimanenti ai resti frazionari maggiori mantiene il totale esattamente a 1.000; ogni categoria differisce dalla propria quota esatta di meno di una tessera. Etichette e colori seguono lo stesso indice di categoria, quindi non possono divergere senza che te ne accorga. Questi campioni ipotetici servono per l'analisi, non sono mai indicazioni sulla commestibilità dei funghi.

![grafico a waffle](../../../../translated_images/it/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle supporta anche icone dalle risorse Font Awesome incluse; le icone disponibili dipendono dalla versione installata. Se provi a usarle, mantieni costanti le dimensioni e indica conteggi o percentuali nel testo, senza affidarti solo al colore.

Hai provato tre modi per visualizzare le parti di un insieme. Prima di sceglierne uno, verifica che le categorie non si sovrappongano e che i loro conteggi corrispondano al totale indicato. Rendi disponibili i conteggi esatti e usa un grafico a barre quando i confronti precisi sono più importanti della visualizzazione delle parti rispetto all'intero.

## 🚀 Sfida

Usa Matplotlib per confrontare gli stessi conteggi di categoria con un grafico a torta e un grafico a barre. Mantieni coerenti le etichette e i colori delle categorie e spiega quale grafico rende più facile confrontare le differenze piccole.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ripasso e studio autonomo

A volte non è chiaro quando usare un grafico a torta, ad anello o a waffle. Ecco alcuni articoli da leggere sull'argomento:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Fai una ricerca per trovare altre informazioni su questa scelta difficile.

## Compito

[Provalo in Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->