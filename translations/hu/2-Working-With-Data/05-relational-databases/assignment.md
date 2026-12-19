# Repülőtéri adatok megjelenítése

A rendelkezésedre áll egy [adatbázis](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) amely [SQLite-ra](https://sqlite.org/index.html) épül, és repülőterekkel kapcsolatos információkat tartalmaz. A séma alább látható. A különböző városok repülőtereire vonatkozó információk megjelenítéséhez használd a [SQLite-bővítményt](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) a [Visual Studio Code-ban](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) .

## Utasítások

A feladat megkezdéséhez néhány lépést kell elvégezned. Telepítened kell néhány eszközt, és le kell töltened a minta-adatbázist.

### A rendszer beállítása

A Visual Studio Code és az SQLite-bővítmény segítségével dolgozhatsz az adatbázissal.

1. Nyisd meg a [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) webhelyet, és kövesd az utasításokat a Visual Studio Code telepítéséhez
1. Telepítsd az [SQLite-bővítményt](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) a Marketplace oldalán található utasítások szerint

### Az adatbázis letöltése és megnyitása

Ezután töltsd le és nyisd meg az adatbázist.

1. Töltsd le az [adatbázisfájlt a GitHubról](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) és mentsd el egy könyvtárba
1. Nyisd meg a Visual Studio Code-ot
1. Nyisd meg az adatbázist az SQLite-bővítményben a következő kiválasztásával: **Ctl-Shift-P** (vagy **Cmd-Shift-P** Macen) majd írd be a következőt: `SQLite: Open database`
1. Válaszd a **Adatbázis kiválasztása fájlból** lehetőséget, majd nyisd meg a korábban letöltött **airports.db** fájlt
1. Az adatbázis megnyitása után (nem fog változást látni a képernyőn), hozz létre egy új lekérdezési ablakot a következő kiválasztásával: **Ctl-Shift-P** (vagy **Cmd-Shift-P** Macen) majd írd be a következőt: `SQLite: New query`

A megnyitott új lekérdezési ablakban SQL-utasításokat futtathatsz az adatbázison. Az adatbázison végzett lekérdezések futtatásához használd a következő parancsot: **Ctl-Shift-Q** (vagy **Cmd-Shift-Q** Macen) .

> [!NOTE] 
> Az SQLite-bővítményről további információt a [dokumentációban](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Az adatbázis sémája

Az adatbázis sémája a táblák kialakítását és szerkezetét írja le. Az **airports** adatbázis két táblát tartalmaz: `cities`, amely az Egyesült Királyság és Írország városainak listáját tartalmazza, valamint `airports`, amely az összes repülőtér listáját tartalmazza. Mivel egyes városoknak több repülőtere is lehet, az adatok tárolásához két táblát hoztak létre. Ebben a feladatban összekapcsolásokkal jeleníthetsz meg különböző városokra vonatkozó információkat.

| Városok           |
| ---------------- |
| id (elsődleges kulcs, egész szám) |
| város (szöveg)      |
| ország (szöveg)   |

| Repülőterek                         |
| -------------------------------- |
| id (elsődleges kulcs, egész szám)                 |
| név (szöveg)                      |
| kód (szöveg)                      |
| city_id (idegen kulcs, hivatkozás az **Cities**) |

## Feladat

Készíts lekérdezéseket a következő adatok visszaadásához:

1. az összes városnév a `Cities` táblából
1. Írország összes városa a `Cities` táblából
1. az összes repülőtér neve, a várossal és az országgal együtt
1. London (Egyesült Királyság) összes repülőtere

## Értékelési szempontok

| Kiváló | Megfelelő | Fejlesztendő |
| --------- | -------- | ----------------- |
| Négy futtatható, csak olvasásra szolgáló lekérdezés adja vissza a kért oszlopokat és a megfelelő sorokat; ismerteti az illeszkedés nélküli repülőtereket | Legalább három lekérdezés működik, de az összekapcsolások vagy az értelmezés további magyarázatra szorul | Háromnál kevesebb helyes lekérdezés, vagy olyan összekapcsolás, amely nem illeszkedő kulcsot használ |

## Példalekérdezések és ellenőrzések

A tároló már tartalmazza a következőt: `airports.db`; klónozás után nincs szükség letöltésre. Egy SQLite-kompatibilis szerkesztővel vagy a Python szabványos könyvtárával helyben is lekérdezheted. Ne módosítsd az adatbázist azért, hogy a sorszámok egyezzenek. `sqlite3` helyben lekérdezheted. Ne módosítsd az adatbázist azért, hogy a sorszámok egyezzenek.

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

A mellékelt verzióban ennyit várj: **170**, **16**, **180** és **6** sort. 181 repülőtér van, de az egyikhez nem tartozik illeszkedő város; a belső összekapcsolás kihagyja. Keresd meg egy `LEFT JOIN` és `WHERE cities.id IS NULL`segítségével. Az összekapcsolás növelheti a sorok számát akkor is, ha a kulcsok nem egyediek, ezért mindig vizsgáld meg a kulcsokat, és ne feltételezd, hogy a táblák mérete azonos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->