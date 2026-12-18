# Adattudomány a felhőben

![felhőkép](../../../translated_images/hu/cloud-picture.f5526de3c6c6387b.webp)

> Fénykép: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) innen [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Ha az adatok vagy a tanítási feladatok kinövik a laptopot, a felhő erőforrásai segíthetnek.
Ez a három lecke bemutatja a felhőt, majd a klasszikus táblázatos
osztályozást vizsgálja az Azure Machine Learning Studio és a támogatott Python SDK
v2 (`azure-ai-ml`). A történeti szívelégtelenség-adatkészlet rögzíti **a halálozást a
szívelégtelenségben szenvedő betegek követése során**, nem pedig a szívrohamokat vagy a
szívelégtelenség kialakulását. Ez oktatási példa, nem klinikai döntéstámogató eszköz.

Mindkét megközelítés ugyanazt az adat/sémaszerződést és opcionális felügyelt HTTPS-telepítést használja.
A helyi előkészítéshez és az SDK-objektumok ellenőrzéséhez nincs szükség Azure-fiókra. Az éles tanításhoz
és üzembe helyezéshez kifejezett munkaterület, jogosultságok, kvóta és költségkeret-jóváhagyás szükséges; ezeket
az offline ellenőrzések során **nem** validálták.

![project-schema](../../../translated_images/hu/project-schema.420e56d495624541.webp)

## Témakörök

1. [Miért használjunk felhőt az adattudományhoz?](17-Introduction/README.md)
2. [Adattudomány a felhőben: a „Low code/No code” módszer ](18-Low-Code/README.md)
3. [Adattudomány a felhőben: az „Azure ML SDK” módszer ](19-Azure/README.md)

## További opcionális tanulási lehetőségek

A Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
című programja a generatív MI-alkalmazások fejlesztését mutatja be. Ez egy különálló, opcionális tanulási
útvonal – nem előfeltétele és nem helyettesítője a modul klasszikus táblázatos gépi tanulással foglalkozó részének,
amely az Azure Machine Learning Studio és az SDK v2 használatával dolgozik.

## Köszönetnyilvánítás

Ezeket a leckéket ☁️-vel és 💕-vel írta [Maud Levy](https://twitter.com/maudstweets) és [Tiffany Souterre](https://twitter.com/TiffanySouterre)

A felhőpéldák a következőt használják: [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
A 19. lecke pontosan megadja a mindkét felhőlecke által használt forrásfájlt és ellenőrzőösszeget. Az adatkészletnek van egy
Larxel által megosztott Kaggle-tükörpéldánya [Kaggle-tükörpéldány, amelyet Larxel osztott meg](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
ne helyettesítsd észrevétlenül a tükörpéldány bájtjait az ellenőrzött forrás bájtjaival.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->