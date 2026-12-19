# Adathalmazok osztályozása

## Utasítások

A feladatban szereplő útmutatásokat követve azonosítsd és osztályozd az adatokat az alábbi adattípusok mindegyikével:

**Struktúratípusok**: Strukturált, félig strukturált vagy strukturálatlan

**Értéktípusok**: Minőségi vagy mennyiségi 

**Forrástípusok**: Elsődleges vagy másodlagos

Jelöld meg, kinek a nézőpontját veszed alapul, és mely mezőket osztályozod. Minden választást indokolj egy mondatban; vegyes mezők és védhető alternatívák is elfogadhatók. Önmagában a fájlkiterjesztés nem határozza meg a választ.

1. Egy vállalatot felvásároltak, és most már van anyavállalata. Az adatelemzők az anyavállalattól kaptak egy ügyfelek telefonszámait tartalmazó táblázatot. 

Struktúratípus:

Értéktípus: 

Forrástípus: 

---

2. Egy okosóra adatokat gyűjt viselője pulzusáról, a nyers adatok pedig JSON formátumban vannak.

Struktúratípus:

Értéktípus: 

Forrástípus: 

---

3. A dolgozói hangulatról szóló munkahelyi felmérés, amelyet CSV-fájlban tárolnak. 

Struktúratípus:

Értéktípus: 

Forrástípus: 

---

4. Az asztrofizikusok egy űrszonda által összeállított galaxis-adatbázishoz férnek hozzá. Az adatok galaxisokként tartalmazzák a bolygók számát.

Struktúratípus:

Értéktípus: 

Forrástípus: 

---

5. Egy személyes pénzügyi alkalmazás API-kat használ, hogy csatlakozzon a felhasználó pénzügyi számláihoz, és kiszámítsa a nettó vagyonát. Az összes tranzakciót sorokból és oszlopokból álló, táblázathoz hasonló formátumban tekintheti meg.

Struktúratípus:

Értéktípus: 

Forrástípus: 

## Értékelési szempontok

Kiváló | Megfelelő | Fejlesztendő
--- | --- | -- |
Mind az öt esetet osztályozza, megmagyarázza a mezőtípusokat és az elemző nézőpontját, valamint indokolja a kétértelműségeket | Legalább három esetben védhető osztályozást és indoklást ad | Alá nem támasztott kategóriákat ad meg, vagy háromnál kevesebb esetet tárgyal |

## Példák az indoklásra

1. **Ügyfelek telefonszámai**: strukturált táblázat; minőségi azonosítók; az adatokat fogadó elemzők számára másodlagos. A telefonszámokon végzett aritmetikai műveleteknek nincs értelme.
2. **Óra által mért értékek**: félig strukturált JSON (vagy strukturált, ha rögzített sémát alkalmaznak); mennyiségi pulzusadatok és időbélyegek; elsődleges annak viselője számára, aki e vizsgálathoz gyűjti az adatokat, és másodlagos az azokat újra felhasználó kutató számára.
3. **Hangulatfelmérés**: strukturált CSV; a minősítési skálák kategóriái ordinálisak, a szabad szöveges válaszok pedig minőségiek. A pontszámok elemzését indokolni kell, nem szabad automatikusan feltételezni, hogy a kategóriák közötti távolságok egyenlők. Elsődleges a felmérést végző csapat számára; újrafelhasználás esetén másodlagos.
4. **Galaxis-adatbázis**: strukturált táblázat; mennyiségi darabszámok és minőségi galaxisazonosítók; elsődleges az adatokat gyűjtő küldetés vizsgálata számára, más elemzők számára pedig másodlagos. Külön adatminőségi kérdés, hogy a mérések valóban alátámasztják-e a megadott bolygószámokat.
5. **Pénzügyi alkalmazás**: strukturált tranzakciós táblázat, amely mennyiségi összegeket, minőségi számlaazonosítókat és időbeli dátumokat tartalmaz. Az alkalmazás elemzése szempontjából általában másodlagos, mivel a tranzakciókat a bank gyűjtötte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->