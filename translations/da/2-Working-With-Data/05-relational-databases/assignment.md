# Visning af lufthavnsdata

Du har fået en [database](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) bygget på [SQLite](https://sqlite.org/index.html) som indeholder oplysninger om lufthavne. Skemaet vises nedenfor. Du skal bruge [SQLite-udvidelsen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) i [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) til at vise oplysninger om lufthavne i forskellige byer.

## Instruktioner

For at komme i gang med opgaven skal du udføre et par trin. Du skal installere nogle værktøjer og downloade eksempeldatabasen.

### Konfigurer dit system

Du kan bruge Visual Studio Code og SQLite-udvidelsen til at arbejde med databasen.

1. Gå til [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) og følg vejledningen for at installere Visual Studio Code
1. Installer [SQLite-udvidelsen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) som beskrevet på Marketplace-siden

### Download og åbn databasen

Derefter skal du downloade og åbne databasen.

1. Download [databasefilen fra GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) og gem den i en mappe
1. Åbn Visual Studio Code
1. Åbn databasen i SQLite-udvidelsen ved at vælge **Ctl-Shift-P** (eller **Cmd-Shift-P** på en Mac) og skrive `SQLite: Open database`
1. Vælg **Vælg database fra fil** og åbn den **airports.db** fil, du tidligere har downloadet
1. Når du har åbnet databasen (vil du ikke se nogen ændring på skærmen), opret et nyt forespørgselsvindue ved at vælge **Ctl-Shift-P** (eller **Cmd-Shift-P** på en Mac) og skrive `SQLite: New query`

Når det er åbent, kan det nye forespørgselsvindue bruges til at køre SQL-sætninger mod databasen. Du kan bruge kommandoen **Ctl-Shift-Q** (eller **Cmd-Shift-Q** på en Mac) til at køre forespørgsler mod databasen.

> [!NOTE] 
> For mere information om SQLite-udvidelsen kan du læse [dokumentationen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Databaseskema

Et databaseskema er dens tabeldesign og struktur. Databasen **airports** har to tabeller, `cities`som indeholder en liste over byer i Storbritannien og Irland, og `airports`som indeholder en liste over alle lufthavne. Da nogle byer kan have flere lufthavne, blev der oprettet to tabeller til at gemme oplysningerne. I denne øvelse bruger du joins til at vise oplysninger om forskellige byer.

| Byer           |
| ---------------- |
| id (primær nøgle, heltal) |
| by (tekst)      |
| land (tekst)   |

| Lufthavne                         |
| -------------------------------- |
| id (primær nøgle, heltal)                 |
| navn (tekst)                      |
| kode (tekst)                      |
| city_id (fremmednøgle til id i **Cities**) |

## Opgave

Opret forespørgsler, der returnerer følgende oplysninger:

1. alle bynavne i `Cities` tabellen
1. alle byer i Irland i `Cities` tabellen
1. alle lufthavnsnavne med deres by og land
1. alle lufthavne i London, Storbritannien

## Bedømmelseskriterier

| Fremragende | Tilstrækkelig | Kræver forbedring |
| --------- | -------- | ----------------- |
| Fire eksekverbare, skrivebeskyttede forespørgsler returnerer de ønskede kolonner og korrekte rækker; forklarer lufthavne uden match | Mindst tre forespørgsler fungerer, men joins eller fortolkning kræver afklaring | Færre end tre korrekte forespørgsler eller et join uden en matchende nøgle |

## Referenceforespørgsler og kontroller

Repositoriet indeholder allerede `airports.db`; ingen download er nødvendig efter kloning. En editor med SQLite-understøttelse eller Pythons standardbibliotek `sqlite3` kan forespørge på den lokalt. Rediger ikke databasen for at få antallene til at passe.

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

For den medfølgende version kan du forvente **170**, **16**, **180** og **6** rækker henholdsvis. Der er 181 lufthavne, men én har ingen matchende by; et inner join udelader den. Find den med en `LEFT JOIN` og `WHERE cities.id IS NULL`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->