# Приказивање података о аеродромима

Обезбеђена вам је [база података](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) заснована на [SQLite-у](https://sqlite.org/index.html) која садржи информације о аеродромима. Шема је приказана у наставку. Користићете [екстензију за SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) у [Visual Studio Code-у](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) да бисте приказали информације о аеродромима у различитим градовима.

## Упутства

Да бисте започели рад на задатку, потребно је да обавите неколико корака. Треба да инсталирате неколико алата и преузмете пробну базу података.

### Подесите систем

Можете користити Visual Studio Code и екстензију за SQLite за рад са базом података.

1. Идите на [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) и пратите упутства за инсталацију програма Visual Studio Code
1. Инсталирајте [екстензију за SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) према упутствима на страници проширења у Marketplace-у

### Преузмите и отворите базу података

Затим ћете преузети и отворити базу података.

1. Преузмите [датотеку базе података са GitHub-а](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) и сачувајте је у директоријум
1. Отворите Visual Studio Code
1. Отворите базу података у екстензији за SQLite тако што ћете изабрати **Ctl-Shift-P** (или **Cmd-Shift-P** на Mac рачунару) и укуцати `SQLite: Open database`
1. Изаберите **Изаберите базу података из датотеке** и отворите датотеку **airports.db** коју сте претходно преузели
1. Када отворите базу података (нећете видети промену на екрану), направите нови прозор за упите тако што ћете изабрати **Ctl-Shift-P** (или **Cmd-Shift-P** на Mac рачунару) и укуцати `SQLite: New query`

Када се отвори, нови прозор за упите може да се користи за покретање SQL наредби над базом података. Можете употребити команду **Ctl-Shift-Q** (или **Cmd-Shift-Q** на Mac рачунару) да бисте покренули упите над базом података.

> [!NOTE] 
> За више информација о екстензији за SQLite, можете погледати [документацију](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Шема базе података

Шема базе података представља дизајн и структуру њених табела. База података **airports** има две табеле, `cities`, која садржи списак градова у Уједињеном Краљевству и Ирској, и `airports`, која садржи списак свих аеродрома. Пошто неки градови могу имати више аеродрома, направљене су две табеле за чување тих информација. У овој вежби користићете спајања да бисте приказали информације о различитим градовима.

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
| city_id (FK ка пољу id у табели **Cities**) |

## Задатак

Направите упите који враћају следеће информације:

1. сва имена градова у табели `Cities` табели
1. сви градови у Ирској у табели `Cities` табели
1. сва имена аеродрома, заједно са градом и државом
1. сви аеродроми у Лондону, Уједињено Краљевство

## Критеријуми за оцењивање

| Изванредно | Задовољавајуће | Потребно је побољшати |
| --------- | -------- | ----------------- |
| Четири извршива упита само за читање враћају тражене колоне и тачне редове; објашњени су аеродроми без подударања | Најмање три упита раде, али је потребно разјаснити спајања или тумачење | Мање од три тачна упита или спајање без одговарајућег кључа |

## Референтни упити и провере

У спремишту се већ налази `airports.db`; након клонирања ништа не треба преузимати. Уређивач који подржава SQLite или стандардна библиотека за Python-а `sqlite3` могу да извршавају упите локално. Немојте мењати базу података да бисте прилагодили бројеве.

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

За приложену верзију очекујте **170**, **16**, **180** и **6** редова, редом. Постоји 181 аеродром, али један нема одговарајући град; унутрашње спајање га изоставља. Пронађите га помоћу упита `LEFT JOIN` и `WHERE cities.id IS NULL`. Спајање такође може повећати број редова ако кључеви нису јединствени, зато увек проверите кључеве уместо да претпостављате да су величине табела једнаке.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->