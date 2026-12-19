# Kis diabéteszvizsgálat

Ebben a feladatban egy cukorbetegekből álló kis adathalmazzal dolgozunk, amelyet [innen](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Utasítások

* Nyisd meg a [feladatjegyzetfüzetet](assignment.ipynb) Jupyter Notebook-környezetben
* Végezd el a jegyzetfüzetben felsorolt összes feladatot, nevezetesen:
   * [ ] Számítsd ki az összes változó átlagát és varianciáját
   * [ ] Készíts dobozdiagramokat a BMI, BP és Y változókhoz a rögzített SEX-kategóriák szerint; ebből a kódból ne következtess a nemi identitásra
   * [ ] Milyen az Age, Sex, BMI és Y változók eloszlása?
   * [ ] Vizsgáld meg a különböző változók és a betegség előrehaladása közötti korrelációt (Y)
   * [ ] Kétoldali Welch-próbával hasonlítsd össze az Y átlagát a két rögzített SEX-kategória között; add meg a próbastatisztikát, a p-értéket és a korlátokat

Futtasd ezt a lecke könyvtárából, a gyökérkönyvtár Python-környezetét használva. A mellékelt adathalmaz **442 sort és 11 oszlopot tartalmaz**. Az Y a betegség egy év utáni előrehaladásának mennyiségi mérőszáma. A SEX numerikus kódolása ellenére kategorikus változó, ezért a számtani átlaga nem értelmezhető értelmes fizikai mennyiségként. Az S5 a szérum trigliceridszintjének logaritmusa, az S6 pedig a vércukorszint.

## A kimeneti változóra vonatkozó eredmény

A [megoldást tartalmazó jegyzetfüzet](solution/assignment.ipynb) a következő `solution` könyvtárából fut. A BMI és az S5 jellemzők mutatják a legnagyobb pozitív korrelációt az Y-nal. A Welch-próba eredménye megközelítőleg `p = 0.3674`: az előre megválasztott 0,05-ös küszöbérték mellett ez nem elegendő bizonyíték arra, hogy az átlagos Y különbözik; ez nem bizonyítja az átlagok egyenlőségét, és nem szolgáltat bizonyítékot az ok-okozati összefüggésre. A hisztogramok önmagukban nem bizonyítják egy adott eloszláscsalád érvényességét. Ez a történeti megfigyeléses gyakorlat nem minősül klinikai tanácsadásnak.
   
## Értékelési szempontok

Kiváló | Megfelelő | Fejlesztendő
--- | --- | -- |
Minden előírt feladat elkészült, grafikus ábrázolással és magyarázattal együtt | A feladatok többsége elkészült, de hiányoznak a grafikonok magyarázatai vagy a belőlük levont következtetések, illetve/a kapott értékek | Csak az alapfeladatok, például az átlag kiszámítása,/a variancia kiszámítása és az alapvető ábrák elkészítése készült el; az adatokból nem vontak le következtetéseket

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->