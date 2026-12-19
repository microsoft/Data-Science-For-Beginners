# Visualizzazione dei dati sugli aeroporti

Ti è stato fornito un [database](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) basato su [SQLite](https://sqlite.org/index.html) che contiene informazioni sugli aeroporti. Lo schema è mostrato qui sotto. Utilizzerai l'estensione [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) in [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) per visualizzare le informazioni sugli aeroporti di diverse città.

## Istruzioni

Per iniziare l'esercizio, dovrai eseguire un paio di passaggi. Dovrai installare alcuni strumenti e scaricare il database di esempio.

### Configura il sistema

Puoi usare Visual Studio Code e l'estensione SQLite per interagire con il database.

1. Vai su [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) e segui le istruzioni per installare Visual Studio Code
1. Installa l'estensione [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) come indicato nella pagina dell'estensione sul Marketplace

### Scarica e apri il database

Poi scaricherai e aprirai il database.

1. Scarica il [file del database da GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) e salvalo in una directory
1. Apri Visual Studio Code
1. Apri il database nell'estensione SQLite selezionando **Ctl-Shift-P** (oppure **Cmd-Shift-P** su Mac) e digitando `SQLite: Open database`
1. Seleziona **Scegli database da file** e apri il file **airports.db** che hai scaricato in precedenza
1. Dopo aver aperto il database (non vedrai alcun aggiornamento sullo schermo), crea una nuova finestra di query selezionando **Ctl-Shift-P** (oppure **Cmd-Shift-P** su Mac) e digitando `SQLite: New query`

Una volta aperta, la nuova finestra di query può essere usata per eseguire istruzioni SQL sul database. Puoi usare il comando **Ctl-Shift-Q** (oppure **Cmd-Shift-Q** su Mac) per eseguire query sul database.

> [!NOTE] 
> Per ulteriori informazioni sull'estensione SQLite, puoi consultare la [documentazione](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schema del database

Lo schema di un database ne definisce la progettazione e la struttura. Il database **airports** ha due tabelle, `cities`che contiene un elenco di città nel Regno Unito e in Irlanda, e `airports`che contiene l'elenco di tutti gli aeroporti. Poiché alcune città possono avere più aeroporti, sono state create due tabelle per archiviare le informazioni. In questo esercizio userai i join per visualizzare informazioni su diverse città.

| Cities           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK verso id in **Cities**) |

## Compito

Crea query per restituire le seguenti informazioni:

1. tutti i nomi delle città nella `Cities` tabella
1. tutte le città in Irlanda nella `Cities` tabella
1. tutti i nomi degli aeroporti con la città e il paese
1. tutti gli aeroporti di Londra, Regno Unito

## Valutazione

| Eccellente | Adeguato | Da migliorare |
| --------- | -------- | ----------------- |
| Quattro query eseguibili in sola lettura restituiscono le colonne richieste e le righe corrette; spiegano gli aeroporti senza corrispondenza | Almeno tre query funzionano, ma i join o l'interpretazione necessitano di chiarimenti | Meno di tre query corrette o un join senza una chiave corrispondente |

## Query di riferimento e verifiche

Il repository include già `airports.db`; non occorre scaricare nulla dopo il clone. Un editor compatibile con SQLite o la libreria standard di Python `sqlite3` può eseguire query localmente. Non modificare il database per far corrispondere i conteggi.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Per la versione inclusa, aspettati **170**, **16**, **180** e **6** righe rispettivamente. Ci sono 181 aeroporti, ma uno non ha una città corrispondente; un inner join lo esclude. Trovalo con un `LEFT JOIN` e `WHERE cities.id IS NULL`. Un join può anche aumentare il numero di righe quando le chiavi non sono univoche, quindi controlla sempre le chiavi anziché presupporre che le dimensioni delle tabelle siano uguali.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->