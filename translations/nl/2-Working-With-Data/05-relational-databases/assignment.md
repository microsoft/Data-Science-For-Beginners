# Luchthavengegevens weergeven

Je hebt een [database](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) die is gebouwd met [SQLite](https://sqlite.org/index.html) die informatie over luchthavens bevat. Het schema staat hieronder. Je gebruikt de [SQLite-extensie](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) in [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) om informatie weer te geven over de luchthavens van verschillende steden.

## Instructies

Om met de opdracht aan de slag te gaan, moet je eerst een paar stappen uitvoeren. Je moet wat hulpmiddelen installeren en de voorbeelddatabase downloaden.

### Je systeem instellen

Je kunt Visual Studio Code en de SQLite-extensie gebruiken om met de database te werken.

1. Ga naar [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) en volg de instructies om Visual Studio Code te installeren
1. Installeer de [SQLite-extensie](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) zoals aangegeven op de Marketplace-pagina

### De database downloaden en openen

Vervolgens download je de database en open je deze.

1. Download het [databasebestand van GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) en sla het op in een map
1. Open Visual Studio Code
1. Open de database in de SQLite-extensie door **Ctl-Shift-P** (of **Cmd-Shift-P** op een Mac) te typen `SQLite: Open database`
1. Selecteer **Database uit bestand kiezen** en open het eerder gedownloade bestand **airports.db** bestand
1. Nadat je de database hebt geopend (zie je geen verandering op het scherm), maak je een nieuw queryvenster door **Ctl-Shift-P** (of **Cmd-Shift-P** op een Mac) te typen `SQLite: New query`

Zodra het nieuwe queryvenster is geopend, kun je dit gebruiken om SQL-instructies op de database uit te voeren. Je kunt de opdracht **Ctl-Shift-Q** (of **Cmd-Shift-Q** op een Mac) gebruiken om query's op de database uit te voeren.

> [!NOTE] 
> Raadpleeg voor meer informatie over de SQLite-extensie de [documentatie](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Databaseschema

Het schema van een database beschrijft het ontwerp en de structuur van de tabellen. De **airports** database bevat twee tabellen, `cities`, die een lijst bevatten van steden in het Verenigd Koninkrijk en Ierland, en `airports`, die een lijst bevatten van alle luchthavens. Omdat sommige steden meerdere luchthavens kunnen hebben, zijn er twee tabellen gemaakt om de informatie op te slaan. In deze oefening gebruik je joins om informatie over verschillende steden weer te geven.

| Steden           |
| ---------------- |
| id (PK, integer) |
| city (tekst)      |
| country (tekst)   |

| Luchthavens                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (tekst)                      |
| code (tekst)                      |
| city_id (FK naar id in **Cities**) |

## Opdracht

Maak query's die de volgende informatie opleveren:

1. alle stadsnamen in de tabel `Cities` tabel
1. alle steden in Ierland in de tabel `Cities` tabel
1. alle luchthavennamen met de bijbehorende stad en het land
1. alle luchthavens in Londen, Verenigd Koninkrijk

## Beoordelingsrubriek

| Uitstekend | Voldoende | Moet beter |
| --------- | -------- | ----------------- |
| Vier uitvoerbare, alleen-lezen query's leveren de gevraagde kolommen en de juiste rijen op; licht luchthavens zonder overeenkomst toe | Ten minste drie query's werken, maar joins of de interpretatie moeten worden verduidelijkt | Minder dan drie query's zijn correct, of er is een join zonder overeenkomende sleutel |

## Referentiequery's en controles

De repository bevat al `airports.db`; downloaden is niet nodig nadat je de repository hebt gekloond. Je kunt de database lokaal opvragen met een editor die SQLite ondersteunt of met de standaardbibliotheek van Python `sqlite3` . Bewerk de database niet om de aantallen te laten overeenkomen.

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

Voor de meegeleverde versie worden **170**, **16**, **180** en **6** rijen verwacht. Er zijn 181 luchthavens, maar één ervan heeft geen overeenkomende stad; een inner join sluit deze uit. Zoek deze op met een `LEFT JOIN` en `WHERE cities.id IS NULL`. Een join kan ook het aantal rijen verhogen wanneer sleutels niet uniek zijn. Controleer daarom altijd de sleutels in plaats van aan te nemen dat de tabellen even groot zijn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->