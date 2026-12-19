# Adatkészlet értékelése

Egy ügyfél azzal fordult a csapatodhoz, hogy segítsen feltárni a New York-i taxis utasok szezonális költési szokásait.

A következőre szeretnének választ kapni: **Télen vagy nyáron adnak-e több borravalót a New York-i sárga taxik utasai a sofőröknek?**

A csapatod az [Adatgyűjtés](README.md#capturing) szakaszában jár az adattudományi életciklusnak, és te felelsz az adatkészlet kezeléséért. Kaptál egy jegyzetfüzetet és [adatokat](../../../../data/taxi.csv) a feltárásukhoz.

Ebben a könyvtárban található egy [jegyzetfüzet](notebook.ipynb) , amely Python segítségével tölti be a sárga taxik fuvaradatait a [New York-i Taxis- és Limuzinbizottságtól](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
A taxiadatfájlt szövegszerkesztőben vagy táblázatkezelőben, például az Excelben is megnyithatod.

## Utasítások

- Mérd fel, hogy az adatkészlet adatai segíthetnek-e választ adni a kérdésre.
- Fedezd fel a [NYC Open Data katalógust](https://data.cityofnewyork.us/browse). Keress egy további adatkészletet, amely potenciálisan segíthet választ adni az ügyfél kérdésére.
- Írj három kérdést, amelyet feltennél az ügyfélnek a probléma pontosítása érdekében.

További információért tekintsd meg az [adatleírást](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) és a [felhasználói útmutatót](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Értékelési szempontok

| Szempont | Kiemelkedő | Megfelelő | Fejlesztendő |
| --- | --- | --- | --- |
| Az adatok alkalmassága | Ellenőrzi a dátumokat, mértékegységeket, hiányzó értékeket és a 200 soros mintát; megkülönbözteti ezt a mintát New York összes fuvarjától. Elmagyarázza, hogy a rögzített borravalók nem tartalmazzák a készpénzes borravalókat. | Ellenőrzi a dátumokat és a releváns oszlopokat; legalább egy korlátozást megnevez. | Ellenőrzés nélkül feltételezi, hogy a minta az összes fuvarra reprezentatív. |
| További bizonyíték | Megnevez egy további adatkészletet, és elmagyarázza az összekapcsolási kulcsait, lefedettségét, valamint azt, hogyan segítene választ adni a kérdésre. | Megnevez egy releváns adatkészletet és annak célját. | Nem ad meg forrást, vagy nem kapcsolja azt a kérdéshez. |
| Érintetti kérdések | Három különálló kérdést tesz fel, amelyek tisztázzák, mit jelent a „több” (összeg vagy százalék), az érintett sokaság/, az időszak és a meghozandó döntés szempontjából. | Három releváns kérdést tesz fel, amelyek részben átfedik egymást. | Háromnál kevesebb releváns kérdést tesz fel. |
| Következtetés | Megindokolja, hogy szükség van-e további bizonyítékra, anélkül, hogy szezonális oksági hatást állítana. | Következtetést von le, és megemlít egy korlátozást. | Alá nem támasztott állítást tesz arról, melyik évszakban nagyobb a borravaló. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->