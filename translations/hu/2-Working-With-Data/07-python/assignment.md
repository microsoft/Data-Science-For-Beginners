# Adatfeldolgozás Pythonban – feladat

Ebben a feladatban a kihívásainkban elkezdett kód továbbfejlesztésére kérünk. A feladat két részből áll:

## A COVID-19 terjedésének modellezése

 - [ ] Ábrázold 5–6 ország jelentett esetszámainak négynapos növekedési arányát azonos időszakokra; jelöld, hogy ez csak közelítő mutató, nem validált Rₜ-becslés
 - [ ] Nézd meg, hogyan korrelál a halálesetek és a gyógyulások száma a fertőzött esetek számával.
 - [ ] Hasonlítsd össze az eltolt esetszám-/és halálozási görbéket, és tárgyald a jelentési késedelmeket és az anomáliákat. Magyarázd el, miért nem határozható meg az összesített görbékből egy adott személy betegségének időtartama.
 - [ ] Számítsd ki a jelentett halálozások és a jelentett esetek leíró jellegű/arányát, kifejezetten kezelve a nulla értékeket és a/hiányzó adatokat. Magyarázd el, hogy ez miért nem fertőzési halálozási arány, és hogyan befolyásolja az eredményt az esetek hiányos felderítése és a követés.

## COVID-19-tanulmányok elemzése

- [ ] Készíts együtt-előfordulási mátrixot a különböző gyógyszerekről, és nézd meg, mely gyógyszerek fordulnak elő gyakran együtt (azaz egy absztraktban említik őket). Módosíthatod a gyógyszerek és diagnózisok együtt-előfordulási mátrixának létrehozására szolgáló kódot.
- [ ] Jelenítsd meg ezt a mátrixot hőtérképen.
- [ ] Kiegészítő feladatként jelenítsd meg a gyógyszerek együtt-előfordulását [akkorddiagramon](https://en.wikipedia.org/wiki/Chord_diagram). [Ez a könyvtár](https://pypi.org/project/chord/) segíthet akkorddiagramot rajzolni.
- [ ] További kiegészítő feladatként nyerd ki a különböző gyógyszerek adagolását, (például **400 mg** ilyen kifejezésben: *naponta 400 mg klorokint szedjen*) reguláris kifejezések használatával, majd készíts olyan adatkeretet, amely megmutatja a különböző gyógyszerek különféle adagolásait. **Megjegyzés**: vegyél figyelembe olyan számértékeket, amelyek szövegbeli közelségben vannak a gyógyszer nevéhez.

## Értékelési szempontok

Kiváló | Megfelelő | Fejlesztendő
--- | --- | -- |
Elvégzi a négy idősoros feladatot és a gyógyszerek együtt-előfordulási/hőtérképét, megadja az adatok forrását és korlátait, valamint ellenőrzi az érdemi invariánsokat | Legalább négy alapfeladatot elvégez, olvasható ábrákat készít, és ismertet néhány korlátot | Négynél kevesebb alapfeladatot végez el, vagy az orvosi/ok-okozati következtetéseket az adatok nem támasztják alá |

A kiegészítő feladatok opcionálisak, és teljes pontszámhoz nem szükségesek. Dolgozz az alapértelmezett szintetikus absztraktokkal vagy egy egyértelműen megnevezett, valós CORD-19-kiadással; a szintetikus eredményeket soha ne tüntesd fel orvosbiológiai megállapításként.

## Ellenőrzési szempontok

Gyógyszerek/együtt-előfordulásához hozz létre bináris jelenléti mátrixot `present = df[medications].gt(0).to_numpy(dtype=int)` és számítsd ki `present.T @ present`. Az eredmény 11 × 11 méretű, szimmetrikus és nemnegatív, az átlója pedig az egyes gyógyszereket említő absztraktok számával egyezik meg. Egy absztraktban az ismételt említéseket csak egyszer számítsd.

A COVID-adatoknál minden ország/dátum szerinti összesített értékének meg kell egyeznie a hozzá tartozó tartományi sorok összegével. Hagyd hiányzóként azokat a növekedési arányokat, amelyek időablakában a nevező nulla vagy a jelentési korrekció negatív. Add meg a tényleges pillanatfelvétel dátumait, és különböztesd meg a múltbeli jelentett esetszámokat a jelenlegi helyzettől. A bizonytalanság alapos ismertetése fontosabb, mint egy vizuálisan sima görbe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->