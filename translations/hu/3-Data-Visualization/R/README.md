# Vizualizációk R-rel

Az angol nyelvű R-változatok a 09–12. leckét fedik le ugyanazokkal a csomagban található adatkészletekkel, mint a Python-tananyag. A 13. lecke a [közös JavaScript-hálózati projektet](../13-meaningful-visualizations/README.md)használja, nem külön R-alkalmazást.

Készítsen elő egy jelenleg támogatott R-telepítést a **ggplot2 4.0 vagy újabb verziójával** és **dplyr 1.1 vagy újabb verziójával** indítása előtt. Használja a szervezete által jóváhagyott CRAN-tükör/csomagkezelési folyamatát; az elemzési példák soha nem telepítenek csomagokat és nem töltenek le adatokat. Ezekhez a példákhoz nincs szüksége a tidyverse, lubridate, colorspace, webr vagy waffle csomagra.

## Egy lecke futtatása

Állítsa be az R munkakönyvtárát arra a könyvtárra, amely tartalmazza az adott lecke README-fájlját (például `3-Data-Visualization/R/09-visualization-quantities`). Futtassa annak `r` kódblokkjait sorrendben egy friss R-munkamenetben. Az olyan adatútvonalak, mint `../../../data/birds.csv` ehhez a könyvtárhoz képest relatívak. A meglévő illusztrációs képek korábbi állapotot tükröznek; a kód határozza meg az aktuális címkéket, az aggregálást és a diagramok jelentését.

A szükséges csomagok telepítés nélkül is ellenőrizhetők:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Az angol nyelvű példák ellenőrzése

A tárház gyökérkönyvtárából, ha a Python és `Rscript` elérhető a PATH-ban:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

A futtató csak a négy angol nyelvű lecke README-fájljának R-kódblokkjait nyeri ki, majd mindegyik sorozatot egy **friss** `Rscript --vanilla` folyamatban hajtja végre, a ggplot-objektumokat PDF-be írja, és ellenőrzi az adatkészletek összesítéseit és az aggregálást. Nem hajt végre shell/telepítési kódblokkokat és lokalizált tartalmat. A szkriptek, PDF-ek és naplók a figyelmen kívül hagyott `3-Data-Visualization/artifacts/r`könyvtár alá kerülnek; egyetlen forrás-jegyzetfüzetet vagy illusztrációt sem ír felül.

A hiányzó R-futtatókörnyezet vagy hiányzó csomag **sikertelen ellenőrzési feltételnek**, számít, nem sikeresnek. Futtassa ezt a parancsot R-rel felszerelt gépen a módosítások ellenőrzéséhez; a Python-notebookok vagy a JavaScript-tesztek nem ellenőrzik az R-t. Lásd a tárház [ellenőrzési bejegyzését](../../VALIDATION.md) a helyi futtatókörnyezet elérhetősége és a befejezett R CI-futtatások közötti különbségért.

## Gyakorlás és elvárt eredmények

- [09: Mennyiségek](09-visualization-quantities/README.md): 443 madárfaj-rekord; a kategóriák darabszámainak összege 443. Őrizze meg a forrásban a gyanús szárnyfesztávolság-adatokat.
- [10: Eloszlások](10-visualization-distributions/README.md): 193 faj rekordja az 1–60 g-os részhalmazban; közös osztályközök és valósághű darabszámcímkék.
- [11: Arányok](11-visualization-proportions/README.md): 8 124 gombamegfigyelés; 4 208 ehető és 3 916 mérgező. Az 1 000 csempés waffle-diagram explicit kerekítést használ.
- [12: Kapcsolatok](12-visualization-relationships/README.md): 626 állam/évnyi mézmegfigyelés; az összesített értékek és a kolóniákkal súlyozott hozam különbözik az állami árak súlyozatlan átlagától.
- [13: Értelmes vizualizációk](13-meaningful-vizualizations/README.md): közös gráfgyakorlat és feladat.

A feladatok a tanuló munkái maradnak. Az Excel-tevékenység manuális diagramellenőrzési gyakorlat; ezeknek az ellenőrzéseknek a futtatása nem végzi el a feladatot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->