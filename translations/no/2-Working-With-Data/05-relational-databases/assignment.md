# Visning av flyplassdata

Du har fått en [database](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) bygget på [SQLite](https://sqlite.org/index.html) som inneholder informasjon om flyplasser. Skjemaet vises nedenfor. Du skal bruke [SQLite-utvidelsen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) i [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) for å vise informasjon om flyplassene i ulike byer.

## Instruksjoner

For å komme i gang med oppgaven må du utføre et par trinn. Du må installere noen verktøy og laste ned eksempeldatabasen.

### Sett opp systemet ditt

Du kan bruke Visual Studio Code og SQLite-utvidelsen til å samhandle med databasen.

1. Gå til [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) og følg instruksjonene for å installere Visual Studio Code
1. Installer [SQLite-utvidelsen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) slik det er beskrevet på Marketplace-siden

### Last ned og åpne databasen

Deretter laster du ned og åpner databasen.

1. Last ned [databasefilen fra GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) og lagre den i en katalog
1. Åpne Visual Studio Code
1. Åpne databasen i SQLite-utvidelsen ved å velge **Ctl-Shift-P** (eller **Cmd-Shift-P** på en Mac) og skrive `SQLite: Open database`
1. Velg **Velg database fra fil** og åpne **airports.db** filen du lastet ned tidligere
1. Når du har åpnet databasen (vil du ikke se noen endring på skjermen), opprett et nytt spørringsvindu ved å velge **Ctl-Shift-P** (eller **Cmd-Shift-P** på en Mac) og skrive `SQLite: New query`

Når det er åpnet, kan det nye spørringsvinduet brukes til å kjøre SQL-setninger mot databasen. Du kan bruke kommandoen **Ctl-Shift-Q** (eller **Cmd-Shift-Q** på en Mac) for å kjøre spørringer mot databasen.

> [!NOTE] 
> Hvis du vil ha mer informasjon om SQLite-utvidelsen, kan du lese [dokumentasjonen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Databaseskjema

Skjemaet til en database beskriver utformingen og strukturen til tabellene. Databasen **airports** har to tabeller, `cities`, som inneholder en liste over byer i Storbritannia og Irland, og `airports`, som inneholder en liste over alle flyplassene. Fordi noen byer kan ha flere flyplasser, ble det opprettet to tabeller for å lagre informasjonen. I denne øvelsen skal du bruke koblinger til å vise informasjon om ulike byer.

| Byer           |
| ---------------- |
| id (PK, heltall) |
| by (tekst)      |
| land (tekst)   |

| Flyplasser                         |
| -------------------------------- |
| id (PK, heltall)                 |
| navn (tekst)                      |
| kode (tekst)                      |
| city_id (FK til id i **Byer**) |

## Oppgave

Opprett spørringer som returnerer følgende informasjon:

1. alle bynavnene i `Cities` tabellen
1. alle byene i Irland i `Cities` tabellen
1. alle flyplassnavnene med tilhørende by og land
1. alle flyplassene i London i Storbritannia

## Vurderingskriterier

| Svært bra | Tilfredsstillende | Trenger forbedring |
| --------- | -------- | ----------------- |
| Fire kjørbare, skrivebeskyttede spørringer returnerer de etterspurte kolonnene og riktige rader; forklarer flyplasser uten treff | Minst tre spørringer fungerer, men koblingene eller tolkningen trenger avklaring | Færre enn tre riktige spørringer eller en kobling uten en samsvarende nøkkel |

## Referansespørringer og kontroller

Repositoriet inneholder allerede `airports.db`; ingen nedlasting er nødvendig etter kloning. En editor som støtter SQLite, eller standardbiblioteket i Python, `sqlite3` kan brukes til å spørre mot databasen lokalt. Ikke rediger databasen for å få antallet til å stemme.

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

For den medfølgende versjonen kan du forvente **170**, **16**, **180** og **6** rader henholdsvis. Det finnes 181 flyplasser, men én har ingen tilhørende by; en indre kobling utelater den. Finn den med en `LEFT JOIN` og `WHERE cities.id IS NULL`. En kobling kan også øke antallet rader når nøklene ikke er unike, så undersøk alltid nøklene i stedet for å anta at tabellene har like mange rader.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->