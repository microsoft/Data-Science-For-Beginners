# Planetary Computer-adatkészlet felfedezése

## Útmutató

Használd a nyilvános [Katalógust](https://planetarycomputer.microsoft.com/catalog) és a
[Explorert](https://planetarycomputer.microsoft.com/explore) egy
kicsi, reprodukálható fenntarthatósági példa vizsgálatához. Ehhez az alaptevékenységhez nincs szükség Azure-előfizetésre, fiókra,
alkalmazásra vagy felügyelt Hubra.

1. Olvasd el az [Explorer útmutatóját](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   és egy gyűjtemény leírását, licencét, szolgáltatóit, mértékegységeit és felbontását.
2. Válaszd a [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   gyűjteményt vagy egy másik dokumentált gyűjteményt. Egy jól körülhatárolt példához használd Seattle
   környékét (a -122,4 és -122,2 közötti hosszúsági; valamint a 47,5 és 47,7 közötti szélességi értékekkel) és 2023 júliusát.
3. Jeleníts meg egyetlen jelenetet a lekérdezés kibővítése előtt. Jegyezd fel a gyűjtemény/elemazonosítóját,
   a befoglaló téglalapot, a dátumokat, a kiválasztott sávokat,/a színskálát és a hozzáférés dátumát. Ne
   tölts le egy teljes gyűjteményt.
4. Mellékelj egy képernyőképet és ugyanazon látható bizonyíték szöveges leírását.
   Különítsd el a megfigyeléseidet azoktól a hipotézisektől, amelyek ellenőrzéséhez további adatokra van szükség.

### Nyilvános metaadatok használata alternatívaként

Az alábbi, csak standard könyvtárakat használó Python-példa legfeljebb egyetlen
elemet tartalmazó oldalt olvas be. Internetkapcsolat szükséges hozzá, de bejelentkezésre vagy fizetős számítási kapacitásra nincs szükség. Nem tölt le
műholdas rasztereket, és nem bizonyítja, hogy az Explorer megjelenítette őket.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

A lekérdezés ezt adta vissza: `LC08_L2SP_046027_20230731_02_T1` a 2026. december 11-i
ellenőrzés során. A katalógus sorrendje vagy tartalma változhat; rögzítsd a ténylegesen
kapott elemet ahelyett, hogy ezt az azonosítót kényszerítenéd ki. Egy jelenet lábnyoma túlnyúlhat a
kért befoglaló téglalácon. A metaadatok egy megfigyelést írnak le, nem pedig
környezeti következtetést.

Nyisd meg a visszaadott HTTPS-előnézeti hivatkozást, hogy megtekintsd az adott jelenetet a
teljes felbontású rasztersávok letöltése nélkül. Az 1,24 MB-os PNG-fájlt a felülvizsgálat során töltöttük le és
szemrevételeztük: víz, beépített területek, növényzet,
hegyek és elszórt, fényes felhők/és hó látható rajta. Ezek a megfigyelések nem bizonyítanak
földhasználati változást vagy éghajlati trendet. Jegyezd fel a kiválasztott vörös,/zöld,/kék sávokat és a
színbeállításokat a visszaadott hivatkozásban; az Explorer interaktív működésének ellenőrzése külön feladat.
marad.

### Offline alternatíva

Ha a szolgáltatás, a böngésző vagy a hálózat nem érhető el, használd ezt a mellékelt, korábbi
Explorer-illusztrációt. Jelöld meg úgy, hogy **korábbi illusztráció, nem pedig új lekérdezés eredménye**.
Csak a látható dolgokat írd le; a gyűjteményre és a/dátumra,/valamint a sáv részleteire vonatkozó információkat jelöld ismeretlenként,
és magyarázd el, mit kellene ellenőrizned. Ugyanarra az öt
kérdésre válaszolhatsz, de nem állíthatod, hogy új környezeti mérést végeztél, vagy hogy ellenőrizted a jelenlegi felhasználói felületet.
ne állítsd.

![A Planetary Computer Explorer korábbi felülete, az offline elemzéshez](../../../../translated_images/hu/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Feladat

Válaszolj mind az öt kérdésre:

1. Milyen jellemzői, mértékegységei, térbeli és/időbeli lefedettsége van az adatkészletnek?
2. Milyen megfigyeléseket támaszt alá a vizualizáció, és mi marad hipotézis?
3. Hogyan segíthetik ezek a megfigyelések egy fenntarthatósági kérdés vizsgálatát?
4. Milyen korlátokat jelent a felbontás, a felhőborítottság, a mintavételezés, a dátumtartomány vagy a megjelenítés?
5. Milyen alternatív vizualizáció segítene, és milyen további adatokra lenne szükség hozzá?

## Opcionális kiegészítő feladat

Használd a gyűjtemény dokumentált mintajegyzetfüzetét a **saját gépeden** egy
kis részhalmaz felfedezéséhez és az alternatív vizualizáció elkészítéséhez. Először olvasd el a
függőségekre, a letöltés méretére és a licencre vonatkozó követelményeket. Az aláírt eszköz-URL-ek
lejárhatnak; tokenek közzététele helyett használd a dokumentált Planetary Computer-aláírási munkafolyamatot.
Felhőalapú feldolgozásra nincs szükség, és ez a
feladat nem engedélyezi.

## Értékelési szempontok

| Kiváló | Megfelelő | Fejlesztendő |
| --- | --- | --- |
| Mind az öt kérdésre válaszol; rögzíti a reprodukálható lekérdezést/és a megjelenítési beállításokat, vagy egyértelműen jelöli az offline alternatívát; feltünteti a licencet/és a szolgáltatót; elkülöníti a megfigyeléseket, a bizonytalanságokat és a fenntarthatósági hipotéziseket; szöveges alternatívát is ad. | Mind az öt kérdésre válaszol, megad egy forrást és néhány korlátozást, de a reprodukálhatóságról vagy az értelmezésről több részletre lenne szükség. | Kérdéseket vagy forrásmegjelölést hagy ki, a korábbi képet új bizonyítékként mutatja be, vagy a vizualizáció által nem alátámasztott következtetéseket von le. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->