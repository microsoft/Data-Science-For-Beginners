# Reprodukálható Azure ML SDK v2-kísérlet

## Utasítások

Használd a lecke szívelégtelenségre vonatkozó adatait, vagy javasolj egy másik, licencelt táblázatos
osztályozási adatkészletet, amelynek egyértelmű célváltozója és előrejelzési időpontja van. Ne használj
betegadatokat. Készíts adatleírást, és tüntesd fel a forrás/licencét/, valamint az ellenőrzőösszeget;
tanító/és teszt adatokra bontást, továbbá indokold meg a szivárgás kizárását.

Futtasd a helyi séma/és a hasznos adatokat ellenőrző teszteket, majd hozz létre egy SDK v2 AutoML-feladatot, amelyben megadod az
adatverziókat, az értékelési metrikát és a korlátozott számítási/időkeretet.
Magyarázd el, hogyan hasonlítanád össze az eredményeket egy egyszerű alapmodellel. A végső tesztkészletet
ne használd a modellválasztáshoz.

Csak jóváhagyott munkaterülettel, jogosultságokkal, kvótával és költségkerettel futtasd a tanítást, és
regisztráld a kiválasztott modellt. Jegyezd fel a forrás/felosztásának hashértékeit, az adatverziót, a szülőfeladat
és az alfeladat azonosítóit, a feloldott környezetverziót, a metrikát és a modellverziót.
Az opcionális, felügyelt HTTPS-telepítéshez külön költségkeret-jóváhagyás, érvényes
kérés-/és válaszellenőrzések, valamint a hatókörre korlátozott törlés bizonyítéka szükséges. Ismertesd a modell korlátait;
ne állítsd, hogy klinikai előrejelző rendszerről vagy garantált címkékről van szó.

Hozzáférés hiányában add be a helyi bizonyítékokat, és jelöld meg az egyes éles lépéseket **blokkoltként**.
Az őszinte, offline beadandó megfelelhet a tanulási értékelési szempontoknak; ez nem jelent felhőbeli
elfogadást. Hasonlítsd össze a munkádat a [referenciával](solution/notebook.ipynb).

## Értékelési szempontok

| Szempont | Kiemelkedő | Megfelelő | Fejlesztendő |
| --- | --- | --- | --- |
| Adatok/értékelési terv | Megadja a licencet és az ellenőrzőösszeget; indokolja a jellemzőket, az előrejelzési időpontot, az adatok felosztását, a metrikát és az alapmodellt. | Meghatározza a célváltozót és az adatok felosztását, és ismertet néhány korlátozást. | A célváltozó/jövőbeli információkkal szivárog át, vagy hiányzik az adatok eredetének leírása. |
| SDK/reprodukálhatóság | SDK v2-t és kifejezett verziókat használ, a helyi séma/és API-ellenőrzések sikeresen lefutnak; rögzíti az éles környezetbeli származási adatokat, vagy egyértelműen jelzi a blokkolt lépéseket. | Érvényes feladatot hoz létre, és rögzíti a bemenetek többségét. | Elavult API-kat használ, vagy azt állítja, hogy a le nem futtatott lépések sikeresek voltak. |
| Értelmezés | Magyarázza a bizonytalanságot, az osztályok egyensúlytalanságát és a tesztadatok használatát, garantált eredmények állítása nélkül. | Korlátozásokkal együtt ismerteti az eredményeket. | A rangsorolási metrikákat a klinikai érvényesség vagy az ok-okozati összefüggés bizonyítékaként kezeli. |
| Költség/műveletek | Nulla költségű tanítást, korlátozott keresést, opcionális kiszolgálást és hatókörre korlátozott törlési bizonylatot használ (vagy kifejezetten jelzi, hogy a törlési tervet nem hajtotta végre). | Ismerteti a számítási erőforrásokat és a törlést, de nem veszi figyelembe a fennmaradó költségeket. | Nem számol el a fizetős erőforrásokkal, vagy széles körű törlést javasol. |

## További tanulási lehetőség (opcionális)

A Microsoft [Generatív MI kezdőknek](https://github.com/microsoft/generative-ai-for-beginners)
külön útmutatót kínál alkalmazások készítéséhez. Nem értékelt olvasási feladatként
hasonlítsd össze az értékelési kérdéseit ennek az osztályozási feladatnak a metrikáival és
a félretett tesztkészlettel. Ne helyettesítsd vele az Azure ML SDK v2 munkafolyamatát, és ne telepíts
további erőforrásokat ehhez az összehasonlításhoz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->