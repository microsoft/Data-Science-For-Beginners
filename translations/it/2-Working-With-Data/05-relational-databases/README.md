# Lavorare con i dati: dati relazionalitabases

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Lavorare con i dati: database relazionali - _Appunto illustrato di [@nitya](https://twitter.com/nitya)_ |

È probabile che in passato tu abbia usato un foglio di calcolo per archiviare informazioni. Avevi un insieme di righe e colonne: le righe contenevano le informazioni (o i dati), mentre le colonne descrivevano le informazioni (talvolta chiamate metadati). Un database relazionale si basa su questo principio fondamentale di colonne e righe nelle tabelle e consente di distribuire le informazioni su più tabelle. Questo permette di lavorare con dati più complessi, evitare duplicazioni e avere flessibilità nel modo in cui si esplorano i dati. Esploriamo i concetti di un database relazionale.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Tutto inizia dalle tabelle

Un database relazionale si basa fondamentalmente sulle tabelle. Come in un foglio di calcolo, una tabella è una raccolta di colonne e righe. La riga contiene i dati o le informazioni con cui vogliamo lavorare, come il nome di una città o la quantità di precipitazioni. Le colonne descrivono i dati che contengono.

Iniziamo la nostra esplorazione creando una tabella per archiviare informazioni sulle città. Potremmo partire dal loro nome e dal loro paese. Potresti archiviare questi dati in una tabella come segue:

| Città     | Paese       |
| -------- | ------------- |
| Tokyo    | Giappone         |
| Atlanta  | Stati Uniti |
| Auckland | Nuova Zelanda   |

Nota che i nomi delle colonne **Città** e **Paese** descrivono i dati archiviati e che ogni riga contiene informazioni su una città.

## I limiti dell'approccio con una sola tabella

È probabile che la tabella qui sopra ti risulti abbastanza familiare. Aggiungiamo altri dati al nostro database in crescita: le precipitazioni annuali (in millimetri). Ci concentreremo sugli anni 2018, 2019 e 2020. Se volessimo aggiungerle per Tokyo, la tabella potrebbe apparire così:

| Città  | Paese | Anno | Quantità |
| ----- | ------- | ---- | ------ |
| Tokyo | Giappone   | 2020 | 1690   |
| Tokyo | Giappone   | 2019 | 1874   |
| Tokyo | Giappone   | 2018 | 1445   |

Cosa noti nella nostra tabella? Potresti notare che ripetiamo continuamente il nome e il paese della città. Questo può occupare parecchio spazio di archiviazione ed è in gran parte inutile avere più copie degli stessi dati. Dopotutto, Tokyo ha un solo nome che ci interessa.

Bene, proviamo qualcos'altro. Aggiungiamo una nuova colonna per ogni anno:

| Città     | Paese       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Giappone         | 1445 | 1874 | 1690 |
| Atlanta  | Stati Uniti | 1779 | 1111 | 1683 |
| Auckland | Nuova Zelanda   | 1386 | 942  | 1176 |

Questo evita di duplicare le righe, ma introduce un paio di altre difficoltà. Dovremmo modificare la struttura della tabella ogni volta che c'è un nuovo anno. Inoltre, man mano che i dati crescono, avere gli anni come colonne renderà più complicato recuperare e calcolare i valori.

Ecco perché abbiamo bisogno di più tabelle e di relazioni. Separando i dati possiamo evitare duplicazioni e avere più flessibilità nel modo in cui li utilizziamo.

## I concetti di relazione

Torniamo ai nostri dati e decidiamo come vogliamo suddividerli. Sappiamo di voler archiviare il nome e il paese delle nostre città, quindi probabilmente è meglio inserirli in un'unica tabella.

| Città     | Paese       |
| -------- | ------------- |
| Tokyo    | Giappone         |
| Atlanta  | Stati Uniti |
| Auckland | Nuova Zelanda   |

Prima di creare la tabella successiva, però, dobbiamo capire come fare riferimento a ogni città. Ci serve una sorta di identificatore, un ID o (in termini tecnici di database) una chiave primaria. Una chiave primaria è un valore usato per identificare una specifica riga di una tabella. Anche se potrebbe basarsi su un valore stesso (per esempio, potremmo usare il nome della città), dovrebbe quasi sempre essere un numero o un altro identificatore. Non vogliamo che l'ID cambi mai, perché questo comprometterebbe la relazione. Nella maggior parte dei casi, la chiave primaria o l'ID sarà un numero generato automaticamente.

> ✅ La chiave primaria è spesso abbreviata in PK

### città

| city_id | Città     | Paese       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Giappone         |
| 2       | Atlanta  | Stati Uniti |
| 3       | Auckland | Nuova Zelanda   |

> ✅ In queste tabelle, ogni `city_id` è una chiave primaria: deve essere univoca e non nulla. L'indice di un DataFrame pandas, introdotto più avanti, non è automaticamente una chiave primaria; pandas consente etichette di indice duplicate, a meno che non vengano controllate o limitate.

Dopo aver creato la tabella delle città, archiviamo le precipitazioni. Invece di ripetere la descrizione completa di ogni città, possiamo fare riferimento al suo ID. Qui assegniamo a ogni registrazione delle precipitazioni una `rainfall_id` chiave primaria. Una chiave primaria può anche essere composta da più colonne: per una misurazione annuale per città, `(city_id, year)` può essere una combinazione univoca.

### precipitazioni

| rainfall_id | city_id | Anno | Quantità |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Nota la **city_id** colonna nella tabella **precipitazioni** appena creata. Questa colonna contiene valori che fanno riferimento agli ID della tabella **città** . Nei termini tecnici dei dati relazionali, si chiama **chiave esterna**; è una chiave primaria proveniente da un'altra tabella. Puoi semplicemente pensarla come un riferimento o un puntatore. **city_id** 1 fa riferimento a Tokyo.

> [!NOTE] 
> La chiave esterna è spesso abbreviata in FK

## Recupero dei dati

Ora che i dati sono suddivisi in due tabelle, potresti chiederti come recuperarli. Se usiamo un database relazionale come MySQL, SQL Server o Oracle, possiamo usare un linguaggio chiamato Structured Query Language, o SQL. SQL (talvolta pronunciato «sequel») è un linguaggio standard usato per recuperare e modificare i dati in un database relazionale.

Per recuperare i dati si usa il comando `SELECT`. Fondamentalmente, **select** le colonne che vuoi visualizzare **from** la tabella che le contiene. Se volessi visualizzare solo i nomi delle città, potresti usare quanto segue:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` è il punto in cui elenchi le colonne, mentre `FROM` è il punto in cui elenchi le tabelle.

> [!NOTE] 
> La sintassi SQL non distingue tra maiuscole e minuscole: ciò significa che `select` e `SELECT` significano la stessa cosa. Tuttavia, a seconda del tipo di database che usi, le colonne e le tabelle potrebbero distinguere tra maiuscole e minuscole. Perciò è buona norma trattare sempre ogni elemento del codice come se distinguesse tra maiuscole e minuscole. Quando si scrivono query SQL, è consuetudine usare le lettere maiuscole per tutte le parole chiave.

La query qui sopra visualizzerà tutte le città. Immaginiamo di voler visualizzare solo le città della Nuova Zelanda. Ci serve un filtro. La parola chiave SQL per questo è `WHERE`, ovvero «dove qualcosa è vero».

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Obiettivi di apprendimento e prerequisiti

Usando le tabelle introdotte sopra, selezionerai colonne, filtrerai righe e unirai record tramite chiavi. La lettura non richiede un account né un server di database. Per l'esercitazione, usa il file SQLite incluso e un client SQLite locale; le query di riferimento spiegano i conteggi previsti e le righe senza corrispondenza.

## Unire i dati

Finora abbiamo recuperato dati da una sola tabella. Ora vogliamo riunire i dati provenienti da **città** e **precipitazioni**. Questo si ottiene *unendole* tra loro. In pratica creerai una connessione tra le due tabelle e abbinerai i valori di una colonna di ciascuna tabella.

Nel nostro esempio, abbineremo la colonna **city_id** nella tabella **precipitazioni** alla colonna **city_id** nella tabella **città**. In questo modo, il valore delle precipitazioni verrà associato alla città corrispondente. Il tipo di unione che eseguiremo si chiama *interna* , ovvero le righe che non corrispondono a nessuna riga dell'altra tabella non verranno visualizzate. Nel nostro caso tutte le città hanno dati sulle precipitazioni, quindi verranno visualizzati tutti i risultati.

Recuperiamo i dati sulle precipitazioni del 2019 per tutte le nostre città.

Lo faremo a passaggi. Il primo consiste nell'unire i dati indicando le colonne che creano la connessione: **city_id** come evidenziato in precedenza.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Abbiamo evidenziato le due colonne che ci interessano e il fatto che vogliamo unire le tabelle tramite **city_id**. Ora possiamo aggiungere l'istruzione `WHERE` per filtrare e includere solo l'anno 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Riepilogo

I database relazionali si basano sulla suddivisione delle informazioni in più tabelle, che vengono poi riunite per la visualizzazione e l'analisi. Questo offre un elevato grado di flessibilità per eseguire calcoli e manipolare i dati in altri modi. Hai appreso i concetti fondamentali di un database relazionale e come eseguire un'unione tra due tabelle.

## 🚀 Sfida

Su Internet sono disponibili numerosi database relazionali. Puoi esplorare i dati usando le competenze che hai acquisito finora.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Ripasso e studio autonomo

Sono disponibili diverse risorse su [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) per continuare a esplorare SQL e i concetti dei database relazionali

- [Descrivere i concetti dei dati relazionali](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Iniziare a eseguire query con Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL è una versione di SQL)
- [Contenuti SQL su Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Compito

[Visualizzazione dei dati aeroportuali](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->