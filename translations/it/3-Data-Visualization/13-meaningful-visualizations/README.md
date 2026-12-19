# Creare visualizzazioni significative

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizzazioni significative - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

> «Se si torturano i dati abbastanza a lungo, confesseranno qualsiasi cosa» -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Una delle competenze fondamentali di un data scientist è saper creare una visualizzazione significativa dei dati, che aiuti a rispondere alle domande che ci si pone. Prima di visualizzare i dati, è necessario assicurarsi che siano stati ripuliti e preparati, come hai fatto nelle lezioni precedenti. Dopodiché, puoi iniziare a decidere il modo migliore per presentarli.

In questa lezione ripasserai:

1. Come scegliere il tipo di grafico giusto
2. Come evitare grafici fuorvianti
3. Come usare il colore
4. Come rendere i grafici leggibili con lo stile
5. Quando l’animazione o il 3D sono utili e quando nascondono i dati
6. Come creare una visualizzazione creativa

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Scegliere il tipo di grafico giusto

Nelle lezioni precedenti hai sperimentato la creazione di ogni genere di visualizzazione interessante dei dati usando Matplotlib e Seaborn per i grafici. In generale, puoi scegliere il [tipo di grafico più adatto](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) alla domanda che ti stai ponendo usando questa tabella:

| Obiettivo:               | Grafico da usare:                 |
| -------------------------- | ------------------------------- |
| Mostrare le tendenze dei dati nel tempo | A linee                            |
| Confrontare categorie         | A barre con origine zero        |
| Confrontare totali e parti   | A barre, a barre impilate                |
| Mostrare relazioni         | A dispersione; usa i facet per confrontare i gruppi |
| Mostrare distribuzioni         | Istogramma, box plot, violin plot          |
| Mostrare proporzioni           | A barre; a torta, ad anello o a waffle per poche parti di un intero |

> ✅ Converti i testi numerici in numeri prima di creare il grafico e controlla le unità e i valori mancanti. Usa le linee solo quando collegare le osservazioni ha un significato, per esempio in una sequenza temporale; i nomi delle categorie non formano automaticamente una scala continua.

## Evita di fuorviare

Anche se un data scientist sceglie con attenzione il grafico giusto per i dati giusti, esistono molti modi per presentarli in modo da dimostrare un punto, spesso a scapito dei dati stessi. Ci sono molti esempi di grafici e infografiche fuorvianti!

[![Come mentono i grafici, di Alberto Cairo](../../../../translated_images/it/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Fai clic sull’immagine qui sopra per guardare un intervento a una conferenza sui grafici fuorvianti

Questo grafico inverte l’asse X per mostrare il contrario della verità, in base alla data:

![grafico errato 1](../../../../translated_images/it/bad-chart-1.93130f495b748bed.webp)

[Questo grafico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) è ancora più fuorviante, perché lo sguardo viene portato verso destra e induce a concludere che, nel tempo, i casi di COVID siano diminuiti nelle varie contee. In realtà, osservando attentamente le date, si nota che sono state riordinate per creare quella tendenza discendente ingannevole.

![grafico errato 2](../../../../translated_images/it/bad-chart-2.c20e36dd4e6f617c.webp)

Questo esempio usa il colore e inverte l’asse verticale: i conteggi più alti dei decessi appaiono più in basso nella pagina. Ciò può far sembrare un aumento una diminuzione. La presenza di una legge nel grafico non dimostra di per sé che la legge abbia causato un cambiamento:

![grafico errato 3](../../../../translated_images/it/bad-chart-3.6865d0afac4108d7.webp)

Questo strano grafico mostra come si possano manipolare le proporzioni, con risultati esilaranti:

![grafico errato 4](../../../../translated_images/it/bad-chart-4.68cfdf4011b45447.webp)

Una **correlazione spurie** è un’associazione statistica apparente che non dimostra l’esistenza di un rapporto causale significativo. [Correlazioni spurie](https://tylervigen.com/spurious-correlations) lo illustra con serie temporali non correlate, come i tassi di divorzio e il consumo di margarina. Anche un gruppo Reddit raccoglie [grafici fuorvianti o confusi](https://www.reddit.com/r/dataisugly/top/?t=all).

È importante capire quanto facilmente i grafici fuorvianti possano ingannare lo sguardo. Anche se il data scientist ha buone intenzioni, la scelta di un tipo di grafico sbagliato, come un grafico a torta con troppe categorie, può risultare fuorviante.

## Colore

Nel grafico sulla «violenza armata in Florida» qui sopra hai visto come il colore possa aggiungere un ulteriore livello di significato ai grafici, soprattutto a quelli non creati con librerie come Matplotlib e Seaborn, che includono diverse librerie e palette di colori verificate. Se crei un grafico a mano, dedica un po’ di tempo a studiare la [teoria del colore](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Non affidarti solo al colore. Aggiungi etichette dirette, forme dei marcatori o stili di linea distinguibili, un contrasto adeguato e un riepilogo testuale o una tabella di dati. Le descrizioni al passaggio del mouse dovrebbero integrare le informazioni, non sostituirle.

Il significato dei colori varia a seconda delle culture e dei contesti: il rosso non indica sempre pericolo e il verde non significa sempre successo. Spiega la corrispondenza con delle etichette, invece di aspettarti che i lettori la deducano.

Scegli una palette adatta al tipo di variabile:

| Variabile | Palette | Esempio |
| --- | --- | --- |
| Categorie non ordinate | Colori distinti senza un ordine implicito | Specie di uccelli |
| Valori numerici ordinati | Sequenziale: progressione chiara dal chiaro allo scuro | Produzione da bassa ad alta |
| Valori intorno a un punto medio significativo | Divergente: due direzioni che si allontanano da un centro neutro | Variazione sotto o sopra lo zero |

## Dare ai grafici uno stile che ne faciliti la lettura

I grafici non sono significativi se non sono leggibili. Scegli una dimensione che mantenga le etichette leggibili. Se una variabile categoriale ha molte etichette lunghe, come i nomi degli stati, usa barre orizzontali o suddividi il grafico in pannelli più piccoli.

Etichetta gli assi, aggiungi una legenda se necessario e fornisci descrizioni al passaggio del mouse per rendere i dati più comprensibili.

Se le etichette sono lunghe, prova ad andare a capo prima di ruotarle. [Il toolkit 3D di Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) può rappresentare dati tridimensionali, ma la prospettiva può nascondere punti e distorcere i confronti. Preferisci una vista bidimensionale o pannelli piccoli, a meno che la terza dimensione non sia utile per rispondere alla tua domanda.

![grafici 3D](../../../../translated_images/it/3d.0cec12bcc60f0ce7.webp)

## Animazioni e grafici 3D

Le animazioni possono aiutare i lettori a seguire una transizione, ma possono anche distrarre o rendere più difficile ricordare i confronti. Quando progetti un grafico animato, offri comandi di pausa, rispetta le preferenze per la riduzione del movimento e fornisci un riepilogo statico.

Un esempio storico è *Bussed Out*, del Guardian, che combina mappe e grafici interattivi con un articolo a scorrimento per esaminare i programmi che trasferiscono persone senza fissa dimora negli Stati Uniti. Consideralo un esempio di narrazione, non una guida aggiornata alla configurazione di una libreria.

![trasferimento in autobus](../../../../translated_images/it/busing.7b9e3b41cd4b981c.webp)

> «Bussed Out: come l’America trasferisce le persone senza fissa dimora», di [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizzazioni di Nadieh Bremer e Shirley Wu

Questa lezione non è sufficiente per approfondire e insegnare queste potenti librerie di visualizzazione, ma puoi provare D3 in un’app Vue.js usando una libreria per visualizzare il libro «Le relazioni pericolose» come rete sociale animata.

> *Le relazioni pericolose* (1782), di Choderlos de Laclos, è un **romanzo epistolare**: una storia raccontata attraverso lettere. Tra i personaggi ci sono il visconte di Valmont e la marchesa di Merteuil. Rappresentare mittenti e destinatari permette di esplorare chi comunica con chi, senza considerare il grafo una ricostruzione completa della storia.

Completerai un’app web usando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 e la build di compatibilità di Vue. Un **nodo** rappresenta un personaggio; un **collegamento**, o arco rappresenta una lettera. Una simulazione di forze sposta i nodi per produrre una disposizione leggibile. Trascinare i nodi ne cambia la posizione, non i dati di corrispondenza sottostanti. Le distanze sono scelte di disposizione, non misure di amicizia o importanza.

Il vecchio componente per i grafi viene mantenuto per questo esercizio, non presentato come implementazione nativa di Vue 3. Usa le dipendenze incluse nel progetto anziché sostituirle con versioni tratte da un tutorial esterno. La vista animata non offre un’alternativa accessibile completa: quando la adatti per altri utenti, includi una tabella mittente-destinatario e un riepilogo testuale.

![relazioni](../../../../translated_images/it/liaisons.7b440b28f6d07ea4.webp)

## Progetto: crea un grafico per mostrare una rete usando D3.js

> La cartella di questa lezione include una `solution` cartella in cui puoi trovare il progetto completato, come riferimento.

1. Segui le istruzioni nel file README.md nella directory principale della cartella iniziale. Prima di installare le dipendenze del progetto, assicurati di avere NPM e Node.js attivi sul computer.

2. Apri la `starter/src` cartella. Troverai una `assets` cartella in cui puoi trovare un file .json con tutte le lettere del romanzo, numerate e corredate di annotazioni «to» e «from».

3. Completa il codice in `components/Nodes.vue` per attivare la visualizzazione. Cerca il metodo chiamato `createLinks()` e aggiungi il seguente codice.

Crea una mappa di ricerca dal nome di ciascun personaggio al suo ID nodo, quindi crea un collegamento per ogni lettera. I nomi devono corrispondere esattamente: il set di dati usa sempre `Cécile Volanges`, anche nella lettera 1 (la cui grafia della fonte era `Cécile de Volanges`). Controlla entrambi gli estremi prima di creare un arco; se un nome è sconosciuto, non sostituirlo mai con il nodo zero e non riutilizzare gli estremi della lettera precedente.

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

`Map.has` distingue un nome sconosciuto da un ID valido `0`. Sostituire `this.links` impedisce inoltre la creazione di archi duplicati quando ricostruisci il grafo. La soluzione di riferimento estrae questo algoritmo in `src/graph.mjs` per poterlo testare senza un browser. Dalla directory di questa lezione, esegui `node --test tests/graph.test.mjs`: entrambi i set di dati devono produrre 176 collegamenti identificati correttamente tra 15 personaggi. Le lettere ripetute tra gli stessi personaggi restano archi separati.

Per approfondire facoltativamente gli array JavaScript e gli eventi del browser, consulta il corso di Microsoft [Sviluppo web per principianti](https://github.com/microsoft/Web-Dev-For-Beginners). È un’integrazione all’esercizio di visualizzazione, non un sostituto.

Esegui `npm run serve` dalla directory iniziale ed esamina il grafo. Confronta diversi collegamenti con i record delle lettere prima di interpretare la rete.

## 🚀 Sfida

Esplora Internet alla ricerca di visualizzazioni fuorvianti. In che modo l’autore inganna l’utente? È intenzionale? Prova a correggere le visualizzazioni per mostrare come dovrebbero apparire.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ripasso e studio individuale

Ecco alcuni articoli da leggere sulla visualizzazione fuorviante dei dati:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Esplora queste visualizzazioni di beni e reperti storici:

https://handbook.pubpub.org/

Leggi questo articolo su come l’animazione può migliorare le tue visualizzazioni:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Compito

[Crea una visualizzazione personalizzata](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->