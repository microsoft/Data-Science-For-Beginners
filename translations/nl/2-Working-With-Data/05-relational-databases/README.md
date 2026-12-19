# Werken met gegevens: relationele databases

|![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Werken met gegevens: relationele databases - _Sketchnote door [@nitya](https://twitter.com/nitya)_ |

Waarschijnlijk heb je in het verleden wel eens een spreadsheet gebruikt om informatie op te slaan. Je had een reeks rijen en kolommen, waarbij de rijen de informatie bevatten (of gegevens), en de kolommen de informatie beschreven (soms metadata genoemd). Een relationele database is gebaseerd op dit kernprincipe van kolommen en rijen in tabellen, zodat je informatie over meerdere tabellen kunt verspreiden. Zo kun je met complexere gegevens werken, duplicatie voorkomen en de gegevens op flexibele manieren verkennen. Laten we de concepten van een relationele database bekijken.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Alles begint met tabellen

Tabellen vormen de kern van een relationele database. Net als een spreadsheet bestaat een tabel uit kolommen en rijen. De rij bevat de gegevens of informatie waarmee we willen werken, zoals de naam van een stad of de hoeveelheid neerslag. De kolommen beschrijven de gegevens die ze opslaan.

Laten we beginnen met het verkennen van tabellen door een tabel te maken waarin we informatie over steden opslaan. We kunnen beginnen met hun naam en land. Je kunt dit als volgt in een tabel opslaan:

| Stad     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | Verenigde Staten |
| Auckland | Nieuw-Zeeland   |

Merk op dat de kolomnamen **Stad** en **Land** de opgeslagen gegevens beschrijven en dat elke rij informatie over één stad bevat.

## De beperkingen van een aanpak met één tabel

De bovenstaande tabel komt je waarschijnlijk bekend voor. Laten we wat aanvullende gegevens toevoegen aan onze groeiende database: de jaarlijkse neerslag (in millimeters). We richten ons op de jaren 2018, 2019 en 2020. Als we deze gegevens voor Tokyo zouden toevoegen, zou dat er ongeveer zo uit kunnen zien:

| Stad  | Land | Jaar | Hoeveelheid |
| ----- | ------- | ---- | ------ |
| Tokyo | Japan   | 2020 | 1690   |
| Tokyo | Japan   | 2019 | 1874   |
| Tokyo | Japan   | 2018 | 1445   |

Wat valt je op aan onze tabel? Misschien merk je dat we de naam en het land van de stad steeds opnieuw invullen. Dat kan behoorlijk wat opslagruimte innemen en het is grotendeels onnodig om meerdere kopieën te bewaren. Tokyo heeft immers maar één naam die voor ons van belang is.

Oké, laten we iets anders proberen. We voegen voor elk jaar nieuwe kolommen toe:

| Stad     | Land       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | Verenigde Staten | 1779 | 1111 | 1683 |
| Auckland | Nieuw-Zeeland   | 1386 | 942  | 1176 |

Hoewel we zo dubbele rijen voorkomen, ontstaan er een paar andere problemen. Telkens wanneer er een nieuw jaar bijkomt, moeten we de structuur van onze tabel aanpassen. Bovendien wordt het lastiger om waarden op te halen en te berekenen wanneer onze gegevens groeien en we de jaren als kolommen opslaan.

Daarom hebben we meerdere tabellen en relaties nodig. Door onze gegevens op te splitsen, kunnen we duplicatie voorkomen en flexibeler met onze gegevens werken.

## De concepten van relaties

Laten we teruggaan naar onze gegevens en bepalen hoe we die willen opsplitsen. We weten dat we de naam en het land van onze steden willen opslaan, dus dat kan waarschijnlijk het beste in één tabel.

| Stad     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | Verenigde Staten |
| Auckland | Nieuw-Zeeland   |

Maar voordat we de volgende tabel maken, moeten we bedenken hoe we naar elke stad verwijzen. We hebben een soort identificatie nodig, een ID of (in technische databasetermen) een primaire sleutel. Een primaire sleutel is een waarde waarmee een specifieke rij in een tabel wordt geïdentificeerd. Hoewel die kan zijn gebaseerd op een waarde zelf (we zouden bijvoorbeeld de naam van de stad kunnen gebruiken), moet het bijna altijd een getal of een andere identificatie zijn. We willen niet dat de ID ooit verandert, omdat dit de relatie zou verbreken. In de meeste gevallen is de primaire sleutel of ID een automatisch gegenereerd getal.

> ✅ Primaire sleutel wordt vaak afgekort als PK

### steden

| city_id | Stad     | Land       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japan         |
| 2       | Atlanta  | Verenigde Staten |
| 3       | Auckland | Nieuw-Zeeland   |

> ✅ In deze tabellen is elke `city_id` een primaire sleutel: deze moet uniek en niet-null zijn. Een pandas DataFrame-index, die later aan bod komt, is niet automatisch een primaire sleutel; pandas staat dubbele indexlabels toe, tenzij je deze controleert of beperkt.

Nu onze tabel met steden klaar is, kunnen we de neerslag opslaan. In plaats van de volledige beschrijving van elke stad te herhalen, kunnen we verwijzen naar de ID. Hier geven we elke neerslagregistratie een `rainfall_id` primaire sleutel. Een primaire sleutel kan ook uit meerdere kolommen bestaan: voor één jaarlijkse meting per stad, `(city_id, year)` kan een unieke combinatie worden gebruikt.

### neerslag

| rainfall_id | city_id | Jaar | Hoeveelheid |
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

Merk de **city_id** kolom op in de zojuist gemaakte tabel met **neerslag** . Deze kolom bevat waarden die verwijzen naar de ID's in de tabel **steden** . In technische termen van relationele gegevens heet dit een **externe sleutel**; : het is een primaire sleutel uit een andere tabel. Je kunt het gewoon zien als een verwijzing of een aanwijzer. **city_id** 1 verwijst naar Tokyo.

> [!NOTE] 
> Externe sleutel wordt vaak afgekort als FK

## Gegevens ophalen

Nu onze gegevens over twee tabellen zijn verdeeld, vraag je je misschien af hoe we ze ophalen. Als we een relationele database gebruiken, zoals MySQL, SQL Server of Oracle, kunnen we een taal gebruiken die Structured Query Language of SQL heet. SQL (soms uitgesproken als sequel) is een standaardtaal voor het ophalen en aanpassen van gegevens in een relationele database.

Om gegevens op te halen, gebruik je de opdracht `SELECT`. In essentie **select** de kolommen die je wilt zien **from** de tabel waarin ze staan. Als je alleen de namen van de steden wilt weergeven, kun je het volgende gebruiken:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` hier vermeld je de kolommen, en `FROM` hier vermeld je de tabellen.

> [!NOTE] 
> De syntaxis van SQL is niet hoofdlettergevoelig, wat betekent dat `select` en `SELECT` hetzelfde betekenen. Afhankelijk van het type database dat je gebruikt, kunnen kolomnamen en tabelnamen echter wel hoofdlettergevoelig zijn. Daarom is het verstandig om bij het programmeren alles altijd als hoofdlettergevoelig te behandelen. Bij het schrijven van SQL-query's is het gebruikelijk om de trefwoorden volledig in hoofdletters te schrijven.

De bovenstaande query geeft alle steden weer. Stel dat we alleen steden in Nieuw-Zeeland willen weergeven. Dan hebben we een filter nodig. Het SQL-trefwoord hiervoor is `WHERE`, oftewel 'waar iets waar is'.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Leerdoelen en vereisten

Met de bovenstaande tabellen selecteer je kolommen, filter je rijen en voeg je records samen op basis van sleutels. Voor deze leesstof heb je geen account of databaseserver nodig. Gebruik voor de opdracht het meegeleverde SQLite-bestand en een lokale SQLite-client; de voorbeeldquery's geven uitleg over de verwachte aantallen en niet-overeenkomende rijen.

## Gegevens samenvoegen

Tot nu toe hebben we gegevens uit één tabel opgehaald. Nu willen we de gegevens uit zowel **steden** als **neerslag**. bij elkaar brengen. Dit doe je door ze *samen te voegen* . Zo maak je als het ware een verbinding tussen de twee tabellen en koppel je de waarden uit een kolom van elke tabel aan elkaar.

In ons voorbeeld vergelijken we de **city_id** kolom in **neerslag** met de **city_id** kolom in **steden**. . Zo wordt de neerslagwaarde gekoppeld aan de bijbehorende stad. Het type samenvoeging dat we uitvoeren, heet een *inner* join. Dat betekent dat rijen die niet overeenkomen met een rij uit de andere tabel, niet worden weergegeven. In ons geval heeft elke stad neerslaggegevens, dus worden alle gegevens weergegeven.

Laten we de neerslag voor 2019 voor al onze steden ophalen.

We doen dit in stappen. De eerste stap is de gegevens samenvoegen door de kolommen voor de verbinding op te geven: **city_id** zoals eerder aangegeven.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

We hebben de twee gewenste kolommen gemarkeerd en aangegeven dat we de tabellen willen samenvoegen op basis van de **city_id**. Nu kunnen we de `WHERE` instructie toevoegen om alleen gegevens voor 2019 te filteren.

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

## Samenvatting

Relationele databases verdelen informatie over meerdere tabellen, die vervolgens weer bij elkaar worden gebracht voor weergave en analyse. Dit biedt veel flexibiliteit om berekeningen uit te voeren en gegevens op andere manieren te bewerken. Je hebt de belangrijkste concepten van een relationele database gezien en geleerd hoe je twee tabellen kunt samenvoegen.

## 🚀 Uitdaging

Er zijn veel relationele databases beschikbaar op internet. Je kunt de gegevens verkennen met de vaardigheden die je hierboven hebt geleerd.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Herhaling en zelfstudie

Er zijn verschillende bronnen beschikbaar op [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) om je verder te verdiepen in SQL en de concepten van relationele databases

- [Concepten van relationele gegevens beschrijven](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Aan de slag met query's in Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL is een versie van SQL)
- [SQL-inhoud op Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Opdracht

[Luchthavengegevens weergeven](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->