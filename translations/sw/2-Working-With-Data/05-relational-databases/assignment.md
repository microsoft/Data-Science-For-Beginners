# Kuonyesha data za viwanja vya ndege

Umepewa [hifadhidata](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) iliyojengwa kwa kutumia [SQLite](https://sqlite.org/index.html) yenye maelezo kuhusu viwanja vya ndege. Schema imeonyeshwa hapa chini. Utatumia kiendelezi cha [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) katika [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) kuonyesha maelezo kuhusu viwanja vya ndege vya miji tofauti.

## Maelekezo

Ili kuanza kazi hii, utahitaji kufanya hatua kadhaa. Utahitaji kusakinisha zana chache na kupakua hifadhidata ya mfano.

### Sanidi mfumo wako

Unaweza kutumia Visual Studio Code na kiendelezi cha SQLite kuingiliana na hifadhidata.

1. Nenda kwenye [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) na ufuate maelekezo ya kusakinisha Visual Studio Code
1. Sakinisha [Kiendelezi cha SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) kama ilivyoelekezwa kwenye ukurasa wa Marketplace

### Pakua na ufungue hifadhidata

Kisha utapakua na kufungua hifadhidata.

1. Pakua [faili ya hifadhidata kutoka GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) na uihifadhi kwenye saraka
1. Fungua Visual Studio Code
1. Fungua hifadhidata katika kiendelezi cha SQLite kwa kuchagua **Ctl-Shift-P** (au **Cmd-Shift-P** kwenye Mac) na kuandika `SQLite: Open database`
1. Chagua **Chagua hifadhidata kutoka kwenye faili** na ufungue faili ya **airports.db** uliyopakua awali
1. Baada ya kufungua hifadhidata (hutaona mabadiliko kwenye skrini), tengeneza dirisha jipya la swali kwa kuchagua **Ctl-Shift-P** (au **Cmd-Shift-P** kwenye Mac) na kuandika `SQLite: New query`

Baada ya kufunguliwa, dirisha jipya la swali linaweza kutumika kutekeleza taarifa za SQL kwenye hifadhidata. Unaweza kutumia amri **Ctl-Shift-Q** (au **Cmd-Shift-Q** kwenye Mac) ili kutekeleza maswali kwenye hifadhidata.

> [!NOTE] 
> Kwa maelezo zaidi kuhusu kiendelezi cha SQLite, unaweza kusoma [nyaraka](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schema ya hifadhidata

Schema ya hifadhidata ni muundo na mpangilio wa majedwali yake. Hifadhidata ya **airports** ina majedwali mawili, `cities`ambalo lina orodha ya miji nchini Uingereza na Ayalandi, na `airports`ambalo lina orodha ya viwanja vyote vya ndege. Kwa kuwa baadhi ya miji inaweza kuwa na viwanja vingi vya ndege, majedwali mawili yaliundwa ili kuhifadhi maelezo hayo. Katika zoezi hili utatumia miunganiko kuonyesha maelezo kuhusu miji tofauti.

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
| city_id (FK to id in **Cities**) |

## Kazi

Tengeneza maswali yatakayorejesha maelezo yafuatayo:

1. majina yote ya miji katika jedwali la `Cities` cities
1. miji yote nchini Ayalandi katika jedwali la `Cities` cities
1. majina yote ya viwanja vya ndege pamoja na miji na nchi vilipo
1. viwanja vyote vya ndege vilivyoko London, Uingereza

## Vigezo vya tathmini

| Bora zaidi | Inatosha | Inahitaji kuboreshwa |
| --------- | -------- | ----------------- |
| Maswali manne yanayoweza kutekelezwa na yasiyobadilisha data hurejesha safu wima zilizoombwa na mistari sahihi; yanaeleza kuhusu viwanja vya ndege visivyolingana | Angalau maswali matatu yanafanya kazi, lakini miunganiko au tafsiri yake inahitaji ufafanuzi | Chini ya maswali matatu ni sahihi, au muunganiko hauna ufunguo unaolingana |

## Maswali ya marejeo na ukaguzi

Hifadhi hii tayari inajumuisha `airports.db`; hakuna haja ya kupakua baada ya kuiga hifadhi. Kihariri kinachotumia SQLite au maktaba ya kawaida ya Python kinaweza kuiuliza hifadhidata hiyo kwenye kompyuta yako. Usihariri hifadhidata ili kulazimisha idadi ilingane. `sqlite3` ili kuhoji hifadhidata hiyo kwenye kompyuta yako. Usihariri hifadhidata ili kulazimisha idadi ilingane.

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

Kwa toleo lililojumuishwa, tarajia **170**, **16**, **180** na **6** mistari mtawalia. Kuna viwanja 181 vya ndege, lakini kimoja hakina jiji linalolingana; muunganiko wa ndani hukiondoa. Kipate kwa kutumia `LEFT JOIN` na `WHERE cities.id IS NULL`. Muunganiko unaweza pia kuongeza idadi ya mistari ikiwa funguo si za kipekee, kwa hiyo kagua funguo kila mara badala ya kudhani kuwa majedwali yana ukubwa sawa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->