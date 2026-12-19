# Üdítőital-nyereségek

## Utasítások

A [Coca Cola Co. táblázata](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) néhány számítás hiányzik belőle. Először nyisson meg egy külön másolatot Excelben vagy LibreOffice Calcban. Az alapvető kivonás és `AVERAGE` mindkettőben használható, bár a formázás eltérhet. Hagyja letiltva a makrókat; ehhez a feladathoz nincs szükség rájuk.

A feladata:

1. Számítsa ki a 2015-ös, 2016-os, 2017-es és 2018-as pénzügyi év bruttó nyereségét
    - Bruttó nyereség = nettó működési bevétel - az eladott áruk költsége
1. Számítsa ki az összes bruttó nyereség átlagát. Próbálja meg ezt egy függvénnyel elvégezni.
    - Átlag = a bruttó nyereségek összege osztva a pénzügyi évek számával (10)
    - Dokumentáció az [AVERAGE függvényről](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Az adatforrásért köszönet Yiyi Wangnak](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Értékelési szempontok

Kiváló | Megfelelő | Fejlesztendő
--- | --- | -- |
Mind a négy hiányzó nyereség képlettel készült, a tízéves átlag tíz számértékű nyereségre hivatkozik, és az egyik eredményt külön is ellenőrizték | A nyereségek és az átlag helyesek, de hiányoznak a képletek vagy a külön ellenőrzés | Hiányzó évek, hibás kivonás vagy nem megfelelő tartomány átlagolása |

## Hivatkozási módszer

Minden pénzügyi év oszlopában írja be a következőt: `=<revenue cell>-<cost cell>` a Bruttó nyereség sorba, majd töltse ki vele a négy hiányzó évet. Az összesítéshez használja a következőt: `=AVERAGE(<ten gross-profit cells>)` ügyeljen arra, hogy a tartomány tíz számot tartalmazzon, ne címkéket vagy üres cellákat. Jelöljön ki egy kitöltött cellát annak ellenőrzéséhez, hogy a hivatkozások mutatnak **ugyanarra az évre**. `SUM` A tíz nyereség összege osztva 10-zel egyezzen meg a következővel: `AVERAGE`.

A mellékelt munkafüzetben írja be a következőt: `=I4-I5` ide: `I6` és töltse ki eddig: `L6`. A várt nyereségek (millió USD) a következők: **26,812**, **25,398**, **22,155**, és **20,086**. A `C8`, `=AVERAGE(C6:L6)` eredménye **25 061,2 millió USD**. Ellenőrizze `=SUM(C6:L6)/10` külön is. Ezek az értékek a 2009–2018-as pénzügyi évekre vonatkoznak, nem a vállalat jelenlegi pénzügyi helyzetét mutatják.

Mentsen el egy külön, kitöltött munkafüzetet, és küldje be a négy nyereségértéket, a tízéves átlagot, a képlethivatkozásokat, valamint egy képernyőképet vagy hozzáférhető szöveges exportot. A ZIP-tároló sikeres megnyitása önmagában nem igazolja, hogy a képletek újraszámolódtak.

Az ellenőrzések karbantartók általi megismételhetőségéhez futtassa a következőt: `python 2-Working-With-Data/tests/validate_spreadsheets.py` a tároló gyökeréből, LibreOffice Calc és Poppler használatával, (`pdftotext` és `pdftoppm`) telepítésével. A program ideiglenes másolatokon futtatja és újraszámolja a képleteket, egy bevételi adat módosításával ellenőrzi a függő eredmények frissülését, és külön vizsgálja a 16. lecke diagramjának példáját. A jelentések és a renderelt fájlok ide kerülnek: `2-Working-With-Data/tests/artifacts/spreadsheets-*`Ez a grafikus felület nélküli Calc-ellenőrzés nem garantálja az Excel felhasználói felületével való kompatibilitást, és nem tölti ki a tanuló eredeti munkafüzetét.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->