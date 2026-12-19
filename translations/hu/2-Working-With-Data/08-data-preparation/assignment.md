# Űrlapból származó adatok kiértékelése

Egy ügyfél egy [kis űrlapot](../../../../2-Working-With-Data/08-data-preparation/index.html) tesztel, hogy alapvető adatokat gyűjtsön az ügyfélköréről. Elhozta Önnek az eredményeit, hogy ellenőrizze az összegyűjtött adatokat. Megnyithatja a `index.html` oldalt a böngészőben, hogy megnézze az űrlapot.

Ön rendelkezésére bocsátottak egy [CSV-rekordokból álló adatkészletet](../../../../data/form.csv) amely az űrlap bejegyzéseit, valamint néhány alapvető vizualizációt tartalmaz. Az ügyfél jelezte, hogy néhány vizualizáció hibásnak tűnik, de nem tudja, hogyan javítsa ki őket. Megtekintheti a [feladatfüzetben](assignment.ipynb).

## Útmutató

Használja a leckében ismertetett technikákat, hogy javaslatokat tegyen az űrlapra vonatkozóan, és az pontos, következetes adatokat rögzítsen. 

## Értékelési szempontok

Kiváló | Megfelelő | Fejlesztendő
--- | --- | -- |
Azonosítja az inkonzisztens államneveket/hónapokat és az űrlap-ellenőrzési problémákat, hozzáférhető javításokat javasol, megőrzi a nyers értékeket, és ismerteti a hiányzó/kétértelmű bejegyzéseket | Legalább két problémát talál, és életszerű javításokat javasol, de nem támasztja alá azokat bizonyítékokkal, vagy nem kezeli a kétértelműségeket | Minden eltérő írásmódot új kategóriának tekint, vagy észrevétlenül törli a/találgatáson alapuló értékeket |

## Referencia-megközelítés

A HTML egy **szándékosan hibás minta**, nem éles használatra szánt űrlap. Futtassa a feladatfüzetet ebből a könyvtárból, a gyökér Python-környezet használatával; 10 sort és 3 oszlopot tölt be innen: `data/form.csv`.

Vizsgálja meg az egyedi `state` és `birth_month` értékeket a tisztítás előtt. A jóváhagyott rövidítéseket és a teljes államneveket képezze le egyetlen kanonikus értékre, normalizálja a szóközöket/és a kis- és nagybetűket, majd ellenőrizze a hónapokat egy ismert lista alapján. Őrizze meg a nyers oszlopokat, jelölje meg a fel nem oldott értékeket, és hasonlítsa össze a tisztítás előtti/és utáni darabszámokat; a kategóriák összesített darabszámának a hiányzó bejegyzésekkel együtt továbbra is ki kell adnia mind a tíz sort. Ne találja ki senki államát vagy születési hónapját.

Javasoljon egyértelmű mezőcímkéket, világos formátumokat, megfelelő választómezőket, billentyűzetes használatot és hasznos hibaüzeneteket. A böngészőben végzett ellenőrzés javítja a visszajelzést, de valódi alkalmazás esetén a szerveren is meg kell ismételni. Csak a megadott célhoz szükséges információkat gyűjtse. Adja le a leképezést, a módosított diagramokat és három, indoklással ellátott űrlapjavaslatot; valódi ügyféladatokat ne adjon le.

## A fő notebook feladatának megoldási útmutatója

A különálló, utolsó TODO esetében a `notebook.ipynb`fájlban a 13. sornak meg kell őriznie `customer_id=13` és `purchase_amount=150.00`, a nevet erre kell normalizálni: `Diana Prince`, rendelje hozzá `U.S.A.` ehhez: `USA`, és a 250-es életkort a pontosításig jelölje hiányzóként. Fűzze hozzá ezzel: `pd.concat` és jelölje ellenőrzésre mindkét, normalizált név alapján egyező sort; ne dobja el az új vásárlást, és ne feltételezze, hogy a két rekord ugyanahhoz a személyhez tartozik. A teljes válasz minden átalakítást megindokol, és mind a 13 azonosítót megőrzi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->