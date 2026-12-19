# Esplora un dataset del Planetary Computer

## Istruzioni

Usa il [Catalog](https://planetarycomputer.microsoft.com/catalog) e
[Explorer](https://planetarycomputer.microsoft.com/explore) per esaminare un piccolo
esempio riproducibile di sostenibilità. Per questa attività di base non sono necessari un abbonamento Azure, un account
o un Hub gestito.

1. Leggi la [guida di Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   e la descrizione, la licenza, i fornitori, le unità e la risoluzione di una raccolta.
2. Seleziona [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   o un'altra raccolta documentata. Per un esempio circoscritto, usa l'area di Seattle
   compresa tra (longitudine -122.4 e -122.2; latitudine 47.5 e 47.7) e luglio 2023.
3. Visualizza una singola scena prima di ampliare la query. Registra la raccolta/ID elemento,
   riquadro di delimitazione, date e bande selezionate/scala cromatica e data di accesso. Non
   scaricare un'intera raccolta.
4. Includi uno screenshot e una descrizione testuale delle stesse evidenze visibili.
   Distingui le tue osservazioni dalle ipotesi che richiedono più dati.

### Alternativa basata sui metadati pubblici

Il seguente esempio Python, basato sulla libreria standard, legge al massimo una pagina con un solo
elemento. Richiede una connessione a Internet, ma non l'accesso a un account né risorse di calcolo a pagamento. Non scarica
raster satellitari né dimostra che Explorer li abbia visualizzati.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Questa query ha restituito `LC08_L2SP_046027_20230731_02_T1` durante la revisione dell'11 dicembre 2026
L'ordinamento o i contenuti del Catalog possono cambiare; registra l'elemento effettivamente
ricevuto invece di imporre quell'ID. L'impronta di una scena può estendersi oltre il
riquadro di delimitazione richiesto. I metadati descrivono un'osservazione, non una
conclusione ambientale.

Apri il link di anteprima HTTPS restituito per visualizzare quella singola scena senza scaricare
le bande raster a piena risoluzione. Il PNG da 1,24 MB dell'esempio è stato recuperato e
ispezionato visivamente durante la revisione: mostra acqua, aree edificate, vegetazione,
montagne e nubi luminose sparse/neve. Queste osservazioni non dimostrano
un cambiamento nell'uso del suolo né una tendenza climatica. Registra le bande selezionate: rossa/verde/blu, e
le impostazioni cromatiche riportate nel link; la verifica interattiva in Explorer resta un
controllo separato.

### Alternativa offline

Se il servizio, il browser o la rete non sono disponibili, usa questa immagine storica
di Explorer. Indicala come **immagine storica, non come risultato di una nuova query**.
Descrivi solo ciò che è visibile; indica come sconosciuti la raccolta/la data/e i dettagli delle bande, e spiega che cosa dovresti verificare. Puoi rispondere alle stesse cinque
domande, ma non devi affermare di aver effettuato una nuova misurazione ambientale o una
verifica dell'interfaccia attuale.
.

![Interfaccia storica di Planetary Computer Explorer usata per l'analisi offline](../../../../translated_images/it/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Il tuo compito

Rispondi a tutte e cinque le domande:

1. Quali caratteristiche, unità e copertura spaziale/e temporale ha il dataset?
2. Quali osservazioni supporta la visualizzazione e che cosa rimane un'ipotesi?
3. In che modo queste osservazioni potrebbero orientare una questione di sostenibilità?
4. Quali limitazioni derivano dalla risoluzione, dalle nuvole, dal campionamento, dall'intervallo di date o dalla visualizzazione?
5. Quale visualizzazione alternativa sarebbe utile e di quali dati aggiuntivi avrebbe bisogno?

## Estensione facoltativa

Usa il notebook di esempio documentato della raccolta sul **tuo computer locale** per
esplorare un piccolo sottoinsieme e creare la visualizzazione alternativa. Leggi prima i requisiti relativi a
dipendenze, dimensioni dei download e licenza. Gli URL firmati delle risorse
possono scadere; usa il flusso di lavoro documentato per la firma di Planetary Computer anziché
pubblicare token. L'elaborazione nel cloud non è necessaria né autorizzata da
questo compito.

## Rubrica di valutazione

| Eccellente | Adeguato | Da migliorare |
| --- | --- | --- |
| Risponde a tutte e cinque le domande; registra in modo riproducibile la query/e le scelte di visualizzazione, oppure indica chiaramente l'alternativa offline; cita la licenza/e il fornitore; distingue osservazioni, incertezze e ipotesi sulla sostenibilità; fornisce un'alternativa testuale. | Risponde a tutte e cinque le domande con una fonte e alcune limitazioni, ma la riproducibilità o l'interpretazione richiedono maggiori dettagli. | Omette domande o attribuzioni, presenta l'immagine storica come evidenza recente oppure trae conclusioni non supportate dalla visualizzazione. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->