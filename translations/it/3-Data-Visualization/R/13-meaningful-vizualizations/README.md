# Creare visualizzazioni significative

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/it/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizzazioni significative - _Schizzo di [@nitya](https://twitter.com/nitya)_ |

> «Se torturi i dati abbastanza a lungo, confesseranno qualsiasi cosa» — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Una delle competenze fondamentali di un data scientist è saper creare una visualizzazione significativa dei dati che aiuti a rispondere alle domande che potresti porti. Prima di visualizzare i dati, devi assicurarti che siano stati puliti e preparati, come hai fatto nelle lezioni precedenti. Dopodiché, puoi iniziare a decidere il modo migliore per presentare i dati.

In questa lezione ripasserai:

1. Come scegliere il tipo di grafico giusto
2. Come evitare grafici fuorvianti
3. Come lavorare con i colori
4. Come formattare i grafici per renderli leggibili
5. Quando animazioni o grafici 3D sono utili e quando nascondono i dati
6. Come creare una visualizzazione creativa

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Scegliere il tipo di grafico giusto

Nelle lezioni precedenti hai usato ggplot2 e R di base per creare grafici. Scegli il [tipo di grafico giusto](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) per la domanda che ti stai ponendo, usando questa tabella:

| Devi:               | Dovresti usare:                 |
| -------------------------- | ------------------------------- |
| Mostrare l'andamento dei dati nel tempo | Grafico a linee                            |
| Confrontare categorie         | Grafico a barre con base zero        |
| Confrontare totali e parti   | Grafico a barre, a barre impilate                |
| Mostrare relazioni         | Grafico a dispersione; usa facet per confrontare i gruppi |
| Mostrare distribuzioni         | Istogramma, box plot, violin plot          |
| Mostrare proporzioni           | Grafico a barre; grafico a torta, a ciambella o a waffle per poche parti di un unico totale |

> ✅ Converti il testo numerico in numeri prima di tracciare i grafici e controlla le unità e i valori mancanti. Usa le linee solo quando collegare le osservazioni ha un significato, per esempio in una sequenza temporale; i nomi delle categorie non costituiscono automaticamente una scala continua.

## Evitare di fuorviare

Anche se un data scientist sceglie con attenzione il grafico giusto per i dati giusti, ci sono molti modi di presentare i dati per dimostrare un punto, spesso a scapito dei dati stessi. Esistono molti esempi di grafici e infografiche fuorvianti!

[![Come i grafici mentono, di Alberto Cairo](../../../../../translated_images/it/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Fai clic sull'immagine qui sopra per guardare un intervento a una conferenza sui grafici fuorvianti

Questo grafico inverte l'asse X per mostrare il contrario della realtà, in base alla data:

![grafico fuorviante 1](../../../../../translated_images/it/bad-chart-1.596bc93425a8ac30.webp)

[Questo grafico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) è ancora più fuorviante, perché l'occhio viene attirato verso destra e portato a concludere che, nel tempo, i casi di COVID siano diminuiti nelle varie contee. In realtà, se osservi attentamente le date, noterai che sono state riordinate per creare quella tendenza ingannevole al ribasso.

![grafico fuorviante 2](../../../../../translated_images/it/bad-chart-2.62edf4d2f30f4e51.webp)

Questo esempio usa il colore e un asse verticale invertito: i conteggi più alti dei decessi appaiono più in basso nella pagina. Ciò può far sembrare un aumento come una diminuzione. La presenza di una legge nel grafico non dimostra, di per sé, che la legge abbia causato un cambiamento:

![grafico fuorviante 3](../../../../../translated_images/it/bad-chart-3.e201e2e915a230bc.webp)

Questo strano grafico mostra come si possano manipolare le proporzioni, con risultati esilaranti:

![grafico fuorviante 4](../../../../../translated_images/it/bad-chart-4.8872b2b881ffa96c.webp)

Una **correlazione spuria** è un'associazione statistica apparente che non dimostra l'esistenza di una relazione causale significativa. [Correlazioni spurie](https://tylervigen.com/spurious-correlations) lo illustra con serie temporali non correlate, come i tassi di divorzio e il consumo di margarina. Anche un gruppo Reddit raccoglie [grafici fuorvianti o confusi](https://www.reddit.com/r/dataisugly/top/?t=all).

È importante capire quanto facilmente l'occhio possa essere ingannato da grafici fuorvianti. Anche se il data scientist ha buone intenzioni, la scelta di un tipo di grafico inappropriato, come un grafico a torta con troppe categorie, può risultare fuorviante.

## Colore

Nel grafico sulla «violenza armata in Florida» qui sopra hai visto come il colore possa aggiungere un ulteriore livello di significato ai grafici, soprattutto a quelli non creati con librerie come ggplot2 e RColorBrewer, che includono diverse librerie e palette di colori verificate. Se crei un grafico a mano, dedica un po' di tempo a studiare la [teoria del colore](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Non affidarti soltanto al colore. Aggiungi etichette dirette, forme dei marcatori o stili di linea distinguibili, un contrasto adeguato e un riepilogo testuale o una tabella di dati. Le descrizioni a comparsa dovrebbero integrare, non sostituire, le informazioni disponibili senza passare il mouse.

Il significato dei colori varia a seconda delle culture e dei contesti: il rosso non indica sempre un pericolo e il verde non significa sempre successo. Spiega la codifica con delle etichette invece di aspettarti che i lettori la intuiscano.

Scegli una palette in base al tipo di variabile che hai:

| Variabile | Palette | Esempio |
| --- | --- | --- |
| Categorie non ordinate | Colori distinti, senza un ordine implicito | Specie di uccelli |
| Valori numerici ordinati | Sequenziale: gradazione chiara dal chiaro allo scuro | Produzione da bassa ad alta |
| Valori intorno a un punto medio significativo | Divergente: due direzioni che si allontanano da un centro neutro | Variazione sotto o sopra lo zero |

## Formattare i grafici per renderli leggibili

I grafici non sono significativi se non sono leggibili. Scegli dimensioni che mantengano leggibili le etichette. Se una variabile categoriale ha molte etichette lunghe, come i nomi degli stati, usa barre orizzontali oppure suddividi il grafico in pannelli più piccoli.

Etichetta gli assi, aggiungi una legenda se necessario e offri descrizioni a comparsa per facilitare la comprensione dei dati.

Se le etichette sono lunghe, prova ad andare a capo prima di ruotarle. Il pacchetto facoltativo [plot3D package](https://cran.r-project.org/web/packages/plot3D/index.html) può rappresentare dati tridimensionali, ma la prospettiva può nascondere punti e distorcere i confronti. Preferisci una vista bidimensionale o pannelli piccoli, a meno che la terza dimensione non sia necessaria per rispondere alla tua domanda. Per questa lezione non è necessario installare plot3D.

![grafici 3D](../../../../../translated_images/it/3d.db1734c151eee87d.webp)

## Visualizzazione di grafici animati e 3D

L'animazione può aiutare i lettori a seguire una transizione, ma può anche distrarre o rendere più difficile ricordare i confronti. Quando progetti un grafico animato, offri controlli per metterlo in pausa, rispetta le preferenze di riduzione del movimento e fornisci un riepilogo statico.

Un esempio storico è il progetto del Guardian *Bussed Out*, che combina mappe e grafici interattivi con un articolo a scorrimento per indagare sui programmi che trasferiscono persone senza dimora in tutti gli Stati Uniti. Consideralo un esempio di narrazione, non una guida aggiornata alla configurazione di una libreria.

![trasferimento in autobus](../../../../../translated_images/it/busing.8157cf1bc89a3f65.webp)

> «Bussed Out: How America Moves its Homeless» del [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizzazioni di Nadieh Bremer e Shirley Wu

Questa lezione non è sufficiente per insegnare in modo approfondito queste potenti librerie di visualizzazione, ma puoi provare D3 in un'app Vue.js usando una libreria per mostrare una visualizzazione animata di «Le relazioni pericolose» come rete sociale.

> *Le relazioni pericolose* (1782), di Choderlos de Laclos, è un **romanzo epistolare**: una storia raccontata attraverso lettere. Tra i personaggi figurano il visconte di Valmont e la marchesa di Merteuil. Mappare mittenti e destinatari permette di esplorare chi comunica con chi, senza considerare il grafo una rappresentazione completa della storia.

Completerai un'app web usando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 e la build di compatibilità di Vue. Un **nodo** rappresenta un personaggio; un **collegamento**, o arco, rappresenta una lettera. Una simulazione di forze sposta i nodi per creare una disposizione leggibile. Trascinare i nodi ne modifica la posizione, non i dati della corrispondenza sottostanti. Le distanze dipendono dalla disposizione grafica, non misurano amicizia o importanza.

Il vecchio componente per i grafi è mantenuto per questo esercizio, ma non viene presentato come un'implementazione nativa di Vue 3. Usa le dipendenze incluse nel progetto invece di sostituirle con versioni tratte da un tutorial esterno. La vista animata non offre un'alternativa accessibile completa: se la adatti per altri utenti, includi una tabella mittente-destinatario e un riepilogo testuale.

![relazioni](../../../../../translated_images/it/liaisons.90ce7360bcf84765.webp)

## Progetto: crea un grafico per visualizzare una rete con D3.js

> Questo percorso in R condivide il [progetto iniziale](../../13-meaningful-visualizations/starter/README.md) e la [soluzione](../../13-meaningful-visualizations/solution/README.md) con il percorso in Python; non sono disponibili app web locali separate.

1. Segui le istruzioni nel README del progetto iniziale condiviso, linkato qui sopra. Prima di installare le dipendenze del progetto, assicurati di avere npm e una versione supportata di Node.js.

2. Apri `3-Data-Visualization/13-meaningful-visualizations/starter/src`. La sua `assets` cartella contiene le lettere, numerate e annotate con i campi «to» e «from».

3. Completa `createLinks()` in `components/Nodes.vue` usando la tabella di consultazione qui sotto. I nomi devono corrispondere esattamente; entrambi i dataset usano in modo coerente `Cécile Volanges` (compresa la lettera 1, il cui nome era originariamente scritto `Cécile de Volanges`).

Crea una tabella di corrispondenza tra nomi dei personaggi e ID dei nodi, poi aggiungi una voce nell'array `links` per ogni lettera. Rifiuta i nomi non riconosciuti invece di collegare silenziosamente una lettera al personaggio sbagliato:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Verifica l'appartenenza con `Map.has`: l'ID del nodo `0` è valido, ma un nome sconosciuto deve generare un errore invece di riutilizzare gli estremi della lettera precedente. Ricreare l'array lo sostituisce invece di duplicare gli archi. Consulta la [lezione condivisa](../../13-meaningful-visualizations/README.md) per il comando di regressione del grafo e il risultato atteso: 176 collegamenti tra 15 nodi.

Esegui `npm run serve` dalla directory condivisa del progetto iniziale ed esamina il grafo. Confronta diversi collegamenti con i record delle lettere prima di interpretare la rete.

## 🚀 Sfida

Esplora Internet alla ricerca di visualizzazioni fuorvianti. In che modo l'autore inganna l'utente, e lo fa intenzionalmente? Prova a correggere le visualizzazioni per mostrare come dovrebbero apparire.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ripasso e studio individuale

Ecco alcuni articoli da leggere sulla visualizzazione fuorviante dei dati:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Esplora queste visualizzazioni di beni e reperti storici:

https://handbook.pubpub.org/

Leggi questo articolo su come l'animazione può migliorare le tue visualizzazioni:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Compito

[Crea una visualizzazione personalizzata](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->