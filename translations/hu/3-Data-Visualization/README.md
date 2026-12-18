# Adatvizualizációk

![méh egy levendulavirágon](../../../translated_images/hu/bee.0aa1d91132b12e3a.webp)
> A fotó készítője: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> forrása: <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Az adatok vizualizációja az adattudósok egyik legfontosabb feladata. Egy kép többet mond ezer szónál, az adatvizualizáció pedig segíthet azonosítani az adatok számos érdekes jellemzőjét, például a kiugró értékeket, a szélsőségeket, a csoportosulásokat és a tendenciákat. Mindez segíthet megérteni, milyen történetet mesélnek az adataid.

Ebben az öt leckében a természetből származó adatokat vizsgálhatod meg, és különféle technikákkal érdekes, látványos vizualizációkat készíthetsz.

Készítsd elő a [megosztott Python-környezetet](../INSTALLATION.md) a jegyzetfüzetek megnyitása előtt (a pandas, NumPy, Matplotlib, Seaborn és PyWaffle csomagokkal). Minden jegyzetfüzetet a saját könyvtárával munkakönyvtárként futtass: a leckék README-fájljainak példái ezt használják: `../../data`, míg a referencia-jegyzetfüzetek a következőt használják: `solution` használd a következőt: `../../../data`. A csak címsorokat tartalmazó kezdő jegyzetfüzetekben szándékosan rád bízzuk az elemzést. Az R-csomagokkal, a munkakönyvtárakkal és a futtatás ellenőrzésével kapcsolatban kövesd az [R beállítási útmutatót](R/README.md).

A célzott Python-ellenőrzéseket a tároló gyökérkönyvtárából futtasd a következővel: `python -m unittest discover -s 3-Data-Visualization/tests -v`. Ezek lefuttatják a négy referencia-jegyzetfüzetet, a korrelációs jegyzetfüzetet és az angol nyelvű Python-leckék kódblokkjait, a megjelenített ábrákat a figyelmen kívül hagyott `artifacts`könyvtárba mentik, és ellenőrzik a numerikus eredményeket. A klasszikus előrejelzési módszerek további gyakorlásához a Microsoft [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) az itt elsajátított adatelemzési készségekre épít.

| Témakör száma | Témakör | Hivatkozott lecke | Szerző |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Mennyiségek vizualizálása | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Eloszlás vizualizálása | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Arányok vizualizálása | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Kapcsolatok vizualizálása | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Értelmes vizualizációk készítése | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Köszönetnyilvánítás

Ezeket az adatvizualizációs leckéket 🌸 írta: [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) és [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Az amerikai méztermelés adatai Jessica Li projektjéből származnak, amely a következő oldalon található: [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Az [adatok](https://usda.library.cornell.edu/concern/publications/rn301137d) az [Egyesült Államok Mezőgazdasági Minisztériumától](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Az Agaricus/és Lepiota gombák adatai innen származnak: [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), Hatteras Dunton átdolgozásában. Az adatok 23 kopoltyús gombafajhoz tartozó hipotetikus mintákat írnak le, a következő mű alapján: *The Audubon Society Field Guide to North American Mushrooms* (1981). Az eredeti adatkészletet 1987-ben adományozták az UCI Machine Learning Repositorynak. Ez elemzési feladat, nem útmutató az ehető gombák azonosításához.

🦆 A minnesotai madarak adatai innen származnak: [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) a következő oldalról gyűjtötte össze: [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) Hannah Collins.

Mindezek az adatkészletek a következő licenc alatt érhetők el: [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->