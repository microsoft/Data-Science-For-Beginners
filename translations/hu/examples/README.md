# Kezdőknek szóló adattudományi példák

Üdvözlünk a példákat tartalmazó könyvtárban! Ez az egyszerű, jól kommentált példákból álló gyűjtemény abban segít, hogy belevágj az adattudományba, még akkor is, ha teljesen kezdő vagy.

## 📚 Mit találsz itt?

Minden példa önállóan is használható, és tartalmazza a következőket:

- **Érthető megjegyzések** amelyek minden lépést megmagyaráznak
- **Egyszerű, jól olvasható kód** amely egyszerre egy fogalmat mutat be
- **Valós életből vett példák** hogy megértsd, mikor és miért érdemes ezeket a technikákat használni
- **Várt kimenet** hogy tudd, mire számíts

## 🚀 Első lépések

### Előfeltételek

A példák futtatása előtt győződj meg arról, hogy rendelkezel a következőkkel:

- A [Telepítési útmutatóban](../INSTALLATION.md)leírt környezettel: a reprodukálható oktatási alap a CPython 3.13.5, de a Python 3.12 és a karbantartott 3.13-as javítások is támogatottak. A régebbi, pontos javítóverzió kiválasztása előtt olvasd el az útmutató biztonsági figyelmeztetését.
- A Python-szkriptek futtatásának alapvető ismerete

### A szükséges könyvtárak telepítése

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### A példák futtatása

A szkriptek a mellékelt adatkészleteket a saját fájljaikhoz viszonyítva keresik, ezért a tároló gyökérkönyvtárából és a `examples`könyvtárból is működnek. Például:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

A 05. példa a kérdések bemutatása után szünetet tart. Használd a `--no-pause` felügyelet nélküli futtatáshoz. A 04. és 05. példa négy, illetve két mézes diagramot és madárdiagramot ír ki; `--output-dir`, a képek az aktuális könyvtárba kerülnek. Ne véglegesítsd a létrehozott diagramokat. Fej nélküli gépen állítsd be a `MPLBACKEND=Agg` változót a shellben a futtatás előtt.

Várt ellenőrző eredmények: a 01. példa átlaga **87.60** és Diana legmagasabb pontszáma **95**; ; a 02. példa betölti a **443 sort és 13 oszlopot**; ; a 03. példa szerint **ND** termelése **33 120 000 font** volt 2012-ben. Az 05. példa a bütykös hattyút azonosítja a legnehezebb madárként, a fehérfejű rétisast pedig a legnagyobb szárnyfesztávolságúként a mellékelt adatokban. Ezek korábbi adatkészletekből származó eredmények, nem aktuális népesség- vagy termelési becslések.

Futtasd a `python -m unittest discover -s scripts -p "test_examples.py"` parancsot a tároló gyökérkönyvtárából a szkriptek, a munkakönyvtárak, az átirányított kimenet és a létrehozott PNG-fájlok ellenőrzéséhez.

## 📖 A példák áttekintése

### 1. Helló, világ! – adattudományi stílusban

**Fájl:** `01_hello_world_data_science.py`

Az első adattudományi programod! Tanuld meg, hogyan kell:

- Egyszerű adatkészletet betölteni
- Megjeleníteni az adataid alapvető jellemzőit
- Kiírni az első adattudományi eredményedet

Tökéletes választás azoknak a teljesen kezdőknek, akik szeretnék működés közben látni az első adattudományi programjukat.

---

### 2. Adatok betöltése és feltárása

**Fájl:** `02_loading_data.py`

Ismerd meg az adatokkal való munka alapjait:

- Adatok beolvasása CSV-fájlokból
- Az adatkészlet első néhány sorának megtekintése
- Alapvető statisztikák lekérése az adatokról
- Az adattípusok megértése

Ez gyakran minden adattudományi projekt első lépése!

---

### 3. Egyszerű adatelemzés

**Fájl:** `03_simple_analysis.py`

Végezd el az első adatelemzésedet:

- Alapvető statisztikák kiszámítása (átlag, medián, módusz)
- A legnagyobb és legkisebb értékek megkeresése
- Az értékek előfordulásainak megszámlálása
- Adatok szűrése feltételek alapján

Nézd meg, hogyan válaszolhatsz egyszerű kérdésekre az adataiddal kapcsolatban.

---

### 4. Az adatvizualizáció alapjai

**Fájl:** `04_basic_visualization.py`

Készítsd el az első adatvizualizációidat:

- Egyszerű oszlopdiagram készítése
- Vonaldiagram készítése
- Kördiagram létrehozása
- A vizualizációk képként való mentése

Tanuld meg vizuálisan bemutatni az eredményeidet!

---

### 5. Munka valódi adatokkal

**Fájl:** `05_real_world_example.py`

Állítsd össze a teljes folyamatot egy átfogó példával:

- Valódi adatok betöltése a tárolóból
- A hiányzó adatok vizsgálata és a megfelelő tisztítási módszerek megindoklása
- Elemzés végzése
- Érthető adatvizualizációk készítése
- Következtetések levonása

Ez a példa a teljes munkafolyamatot bemutatja az elejétől a végéig.

---

## 🎯 Hogyan használd ezeket a példákat?

1. **Kezdd az elejéről**: A példák nehézségi sorrendben vannak számozva. Kezdd a `01_hello_world_data_science.py` példával, és haladj tovább.

2. **Olvasd el a megjegyzéseket**: Minden fájl részletes megjegyzéseket tartalmaz, amelyek elmagyarázzák, mit csinál a kód és miért. Olvasd el őket figyelmesen!

3. **Kísérletezz**: Próbáld módosítani a kódot. Mi történik, ha megváltoztatsz egy értéket? Ronts el dolgokat, majd javítsd meg őket – így tanulsz!

4. **Futtasd a kódot**: Futtasd le az egyes példákat, és figyeld meg a kimenetet. Hasonlítsd össze azzal, amire számítottál.

5. **Építs rá**: Ha már érted a példát, próbáld továbbfejleszteni a saját ötleteiddel.

## 💡 Tippek kezdőknek

- **Ne siess**: Szánj időt az egyes példák megértésére, mielőtt továbblépnél
- **Gépeld be te magad a kódot**: Ne csak másold és illeszd be. A gépelés segít a tanulásban és a megjegyzésben
- **Nézz utána az ismeretlen fogalmaknak**: Ha olyasmivel találkozol, amit nem értesz, keress rá az interneten vagy a fő tananyagban
- **Tegyél fel kérdéseket**: Csatlakozz a [erre kijelölt Discord-csatornához](https://aka.ms/foundry/discord) ha segítségre van szükséged
- **Gyakorolj rendszeresen**: Próbálj minden nap egy kicsit programozni, ahelyett hogy hetente egyszer hosszú ideig gyakorolnál

## 🔗 Következő lépések

A példák elvégzése után készen állsz a következőkre:

- A fő tananyag leckéinek feldolgozása
- Az egyes leckemappák feladatainak kipróbálása
- A Jupyter-jegyzetfüzetek felfedezése az alaposabb tanuláshoz
- Saját adattudományi projektek készítése

## 📚 További források

- [Fő tananyag](../README.md) – A teljes, 20 leckéből álló kurzus
- [Oktatóknak](../for-teachers.md) – A tananyag használata az osztályteremben
- [Microsoft Learn](https://docs.microsoft.com/learn/) – Ingyenes online tanulási források
- [Python dokumentáció](https://docs.python.org/3/) – Hivatalos Python-referencia

## 🤝 Közreműködés

Hibát találtál, vagy van ötleted egy új példára? Örömmel fogadjuk a közreműködésedet! Kérjük, olvasd el a [Közreműködési útmutatót](../CONTRIBUTING.md).

---

**Sikeres tanulást! 🎉**

Ne feledd: minden szakértő volt egyszer kezdő. Haladj lépésről lépésre, és ne félj hibázni – a tanulási folyamat részei!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->