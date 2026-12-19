# Tervezz meg és értékelj egy low-code osztályozási kísérletet

## Útmutató

Használd a leckéhez tartozó adatkészletet, vagy javasolj egy licencelt, nem bizalmas táblázatos adatkészletet.
Ismertesd a célváltozót, az előrejelzés időpontját, a forrást/a licencet, az oszloptípusokat és az adatszivárgás
kockázatait. Készíts külön tanító- és végső tesztadatokat, és indokold meg az értékelési
metrikát és az egyszerű alapmodellt.

Konfigurálj (vagy hozzáférés hiányában dokumentálj) egy korlátozott Azure ML Studio AutoML-feladatot:
verziózott adatokkal, nulla alsó/és egy felső korlátú tanítási csomóponttal, egy párhuzamos próbával és
kifejezett idő-/és próbakeretekkel. Az éles végrehajtáshoz jóváhagyott munkaterület, szerepkörök,
kvóta és költségkeret szükséges. Csak akkor rögzítsd a tényleges adat-,/modell-/környezet-/feladatazonosítókat és metrikákat,
ha lefuttattad; ellenkező esetben jelöld ezeket a lépéseket **blokkoltként**.

A felügyelt HTTPS-telepítés nem kötelező, és külön költségkeretet igényel. Ha elvégzed,
ellenőrizd a hitelesített kérés/és válasz formáját, valamint a hibás bemenetek kezelését, értékeld
a végső elkülönített adathalmazt újrahangolás nélkül, és ellenőrizd a hatókörre korlátozott takarítást. Magyarázd el, miért
nem klinikai eszköz a modell. Ne állítsd, hogy egy adott algoritmus vagy címke
garantált.

## Értékelési szempontok

| Kritérium | Kiváló | Megfelelő | Fejlesztendő |
| --- | --- | --- | --- |
| Adatszerződés | Megadja a licencet,/a forrást, ellenőrzi a sémát és a verziókat, ismerteti az előrejelzés időpontját és a kizárt adatszivárgást. | Meghatározza a célváltozót, és ellenőrzi az oszlopok többségét. | Hiányzik az adat eredete, vagy jövőbeli/célváltozó-szivárgást tartalmaz. |
| Kísérlet | Reprodukálható, korlátozott beállítások, indokolt validációs/és visszatartott adathalmaz, valamint alapmodell; rögzíti az éles futtatás bizonyítékait vagy az egyértelmű akadályokat. | Ismerteti az alapvető beállításokat, de néhány korlátot vagy bizonyítékot kihagy. | Ellenőrizetlen alapértelmezett beállításokat használ, vagy kitalált sikeres végrehajtásról számol be. |
| Értelmezés | Ismerteti a metrikát, az osztályok kiegyensúlyozatlanságát, a bizonytalanságot és az ok-okozati összefüggést nem bizonyító magyarázatokat. | Eredményeket közöl egy korlátozással együtt. | A ranglista győztesét a valós biztonság bizonyítékának tekinti. |
| Üzemeltetés | Az opcionális kiszolgálás engedélyezett; a hatókörre korlátozott takarítást és a fennmaradó költségeket dokumentálja, vagy őszintén megtervezi, de nem hajtja végre. | Tartalmazza a takarítást, de néhány erőforrást figyelmen kívül hagy. | Nem számol el a futó erőforrásokkal, vagy széles körű törlést javasol. |

## Opcionális további tanulás

Olvasd el a Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
című anyagát, és hasonlítsd össze a tartalomgenerálást egy táblázatos osztályozási célváltozó előrejelzésével.
Ez a különálló téma itt nem része az értékelésnek, és nem igényel további telepítést;
a feladatban maradj a klasszikus Azure ML Studio témájánál.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->