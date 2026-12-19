# Compito di elaborazione dei dati in Python

In questo compito ti chiederemo di approfondire il codice che abbiamo iniziato a sviluppare nelle nostre sfide. Il compito consiste in due parti:

## Modellazione della diffusione del COVID-19

 - [ ] Traccia il rapporto di crescita dei casi segnalati nell’arco di quattro giorni per 5-6 paesi, usando date corrispondenti; indicarlo come proxy, non come stima validata di Rₜ
 - [ ] Verifica la correlazione tra il numero di decessi e guarigioni e il numero di casi di infezione.
 - [ ] Confronta le curve dei casi/e dei decessi traslate nel tempo e discuti i ritardi e le anomalie nelle segnalazioni. Spiega perché le curve aggregate non consentono di determinare la durata della malattia di un individuo.
 - [ ] Calcola un rapporto descrittivo tra decessi segnalati e/casi segnalati, gestendo esplicitamente gli zeri e i/valori mancanti. Spiega perché non è un tasso di letalità per infezione e in che modo l’individuazione incompleta dei casi e il follow-up incidono sul rapporto.

## Analisi degli articoli sul COVID-19

- [ ] Crea una matrice di co-occorrenza dei diversi farmaci e individua quelli che compaiono spesso insieme (cioè menzionati nello stesso abstract). Puoi modificare il codice per creare una matrice di co-occorrenza dei farmaci e delle diagnosi.
- [ ] Visualizza questa matrice con una heatmap.
- [ ] Come obiettivo aggiuntivo, visualizza la co-occorrenza dei farmaci usando un [diagramma a corde](https://en.wikipedia.org/wiki/Chord_diagram). [Questa libreria](https://pypi.org/project/chord/) può aiutarti a creare un diagramma a corde.
- [ ] Come ulteriore obiettivo aggiuntivo, estrai i dosaggi dei diversi farmaci (come **400 mg** in *assumere 400 mg di clorochina al giorno*) usando espressioni regolari e crea un dataframe che mostri i diversi dosaggi per ciascun farmaco. **Nota**: considera i valori numerici che si trovano in prossimità testuale del nome del farmaco.

## Rubrica di valutazione

Eccellente | Adeguato | Da migliorare
--- | --- | -- |
Completa i quattro compiti sulle serie temporali e sulla co-occorrenza dei farmaci/con heatmap, riporta la provenienza dei dati e i limiti e verifica invarianti significative | Completa almeno quattro compiti fondamentali con grafici leggibili e qualche considerazione sui limiti | Meno di quattro compiti fondamentali o conclusioni/causali mediche non supportate da questi dati |

Gli obiettivi aggiuntivi sono facoltativi e non sono necessari per ottenere il punteggio massimo. Lavora con gli abstract sintetici predefiniti o con una versione reale di CORD-19 identificata esplicitamente; non presentare mai risultati sintetici come evidenze biomediche.

## Verifiche di riferimento

Per l’analisi dei farmaci/e della loro co-occorrenza, crea una matrice binaria di presenza `present = df[medications].gt(0).to_numpy(dtype=int)` e calcola `present.T @ present`. Il risultato è una matrice 11 × 11, simmetrica e non negativa, la cui diagonale corrisponde al numero di abstract che menzionano ciascun farmaco. Le menzioni ripetute in uno stesso abstract si contano una sola volta.

Per il COVID-19, ciascun aggregato paese/per data deve corrispondere alla somma delle righe delle relative province. Lascia mancanti le finestre del rapporto di crescita quando i denominatori sono zero o le correzioni delle segnalazioni sono negative. Indica le date effettive degli snapshot e distingui i conteggi storici segnalati dalle condizioni attuali. Una buona spiegazione dell’incertezza è più importante di una curva visivamente uniforme.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->