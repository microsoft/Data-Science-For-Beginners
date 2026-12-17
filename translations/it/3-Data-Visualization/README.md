# Visualizzazioni

![un’ape su un fiore di lavanda](../../../translated_images/it/bee.0aa1d91132b12e3a.webp)
> Foto di <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> su <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Visualizzare i dati è una delle attività più importanti per un data scientist. Un’immagine vale più di mille parole e una visualizzazione può aiutarti a individuare ogni sorta di aspetti interessanti nei tuoi dati, come picchi, valori anomali, raggruppamenti, tendenze e altro ancora, aiutandoti a comprendere la storia che i tuoi dati cercano di raccontare.

In queste cinque lezioni esplorerai dati provenienti dalla natura e creerai visualizzazioni interessanti e belle usando diverse tecniche.

Prepara l’ [ambiente Python condiviso](../INSTALLATION.md) prima di aprire i notebook (pandas, NumPy, Matplotlib, Seaborn e PyWaffle). Esegui ogni notebook con la propria directory come directory di lavoro: gli esempi nei README delle lezioni usano `../../data`, mentre i notebook di riferimento in `solution` usano `../../../data`. I notebook iniziali con solo i titoli lasciano intenzionalmente a te l’analisi. Per i pacchetti R, le directory di lavoro e i controlli di esecuzione, segui la [guida alla configurazione di R](R/README.md).

Esegui i controlli mirati di Python dalla directory principale del repository con `python -m unittest discover -s 3-Data-Visualization/tests -v`. Eseguono i quattro notebook di riferimento, il notebook sulle correlazioni e i blocchi di codice Python delle lezioni in inglese, salvano i grafici generati in `artifacts`, e verificano i risultati numerici. Per esercitarti ulteriormente con le previsioni classiche, il progetto di Microsoft [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) sviluppa queste competenze di esplorazione dei dati.

| Numero dell’argomento | Argomento | Lezione collegata | Autore |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualizzare le quantità | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualizzare la distribuzione | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualizzare le proporzioni | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualizzare le relazioni | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Creare visualizzazioni significative | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Riconoscimenti

Queste lezioni sulle visualizzazioni sono state scritte con 🌸 da [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) e [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 I dati sulla produzione di miele negli Stati Uniti provengono dal progetto di Jessica Li su [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). I [dati](https://usda.library.cornell.edu/concern/publications/rn301137d) derivano dal [Dipartimento dell’Agricoltura degli Stati Uniti](https://www.nass.usda.gov/About_NASS/index.php).

🍄 I dati sui funghi Agaricus/Lepiota provengono da [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), rivisti da Hatteras Dunton. Descrivono campioni ipotetici corrispondenti a 23 specie di funghi con lamelle, basati su *The Audubon Society Field Guide to North American Mushrooms* (1981). Il dataset originale è stato donato all’UCI Machine Learning Repository nel 1987. È un esercizio di analisi, non una guida per identificare i funghi commestibili.

🦆 I dati sugli uccelli del Minnesota provengono da [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) e sono stati estratti da [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) da Hannah Collins.

Tutti questi dataset sono distribuiti con licenza [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->