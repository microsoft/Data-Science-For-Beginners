# Válaszok keresése

Ez az előző lecke [feladatának folytatása](../14-Introduction/assignment.md), amelyben röviden megvizsgáltuk az adathalmazt. Most alaposabban megvizsgáljuk az adatokat.

A kérdés, amelyre az ügyfél választ szeretne kapni, ismét: **A New York-i sárga taxik utasai télen vagy nyáron adnak több borravalót a sofőröknek?**

A csapatod az adattudományi életciklus [Elemzés](README.md) szakaszában van, amikor az adathalmazon végzett feltáró adatelemzés a feladatod. Kaptál egy jegyzetfüzetet és egy adathalmazt, amely 200, 2019 januárjában és júliusában végzett taxifuvar adatait tartalmazza.

## Utasítások

Ebben a könyvtárban található egy [jegyzetfüzet](assignment.ipynb) és a következő szervezet adatai: [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Az adatokkal kapcsolatos további információkért tekintsd meg az [adathalmaz szótárát](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) és a [felhasználói útmutatót](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


A lecke néhány technikájával végezz saját feltáró adatelemzést a jegyzetfüzetben (ha szeretnéd, adj hozzá cellákat) és válaszolj a következő kérdésekre:

- Milyen egyéb, az adatokban szereplő tényezők befolyásolhatják a borravaló összegét?
- Mely oszlopokra nem lesz valószínűleg szükség az ügyfél kérdéseinek megválaszolásához?
- Az eddig rendelkezésre bocsátott adatok alapján utal-e bármi szezonális borravalózási szokásokra?


## Értékelési szempontok

| Kritérium | Kiváló | Megfelelő | Fejlesztendő |
| --- | --- | --- | --- |
| Reprodukálható feltáró elemzés | A jegyzetfüzet ebből a könyvtárból fut; ellenőrzi a 200 sort, a dátumokat, a hiányzó értékeket és a mértékegységeket, továbbá dokumentál minden szűrést. | A kód fut, és alapvető összesítéseket tartalmaz. | Az eredmények nem reprodukálhatók, vagy a szűrések nincsenek megindokolva. |
| Összehasonlítások | Összehasonlítja a januárt és a júliust összesítések és feliratozott diagram segítségével; különbséget tesz a borravaló összege és százaléka között, valamint kifejezetten kezeli a nulla viteldíjakat. | Feliratozott összehasonlítást készít egy megfelelő összesítéssel. | Nem összehasonlítható mennyiségeket vet össze, vagy nem egyértelműek a mértékegységek. |
| Torzítás és zavaró tényezők | Megvitatja a fizetési módot (a készpénzes borravalókat nem rögzítik), a viteldíjakat/az utak hosszát és a kis, nem reprezentatív mintát. | Megmagyaráz legalább egy releváns zavaró tényezőt vagy mintavételi korlátot. | Az összefüggést annak bizonyítékaként kezeli, hogy az évszak okozza a borravalózást. |
| Válasz | Bizonyítékokkal és a bizonytalanság jelzésével válaszol mindhárom kérdésre; az „elegendő bizonyíték hiánya” elfogadható. | Bizonyos bizonyítékokkal válaszol a kérdésekre. | Téli/nyári következtetést erőltet megfelelő alátámasztás nélkül. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->