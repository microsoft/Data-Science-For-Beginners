# Változásnapló

Ez a változásnapló az angol tananyag tanulókat érintő változásait rögzíti, valamint
a karbantartásához használt ellenőrzéseket. Ha visszatérsz a kurzushoz, kezdd a
legújabb bejegyzéssel.

Az órákon végigvezető útvonalhoz használd a [tanulási útmutatót](study_guide.md).
Az újrafuttatható parancsokért és az egyes ellenőrzések korlátainak megismeréséhez használd a
[VALIDATION.md fájlt](VALIDATION.md). Egy még ki nem adott változásról szóló bejegyzés nem jelenti azt, hogy a
változtatásokat már összevonták vagy üzembe helyezték.

## Még ki nem adott változások

A kurzussal és a beállítással kapcsolatos kérdések mostantól a
[külön Discord-csatornára](https://aka.ms/foundry/discord).
kerülnek. A reprodukálható hibák és funkciókérések továbbra is a GitHub Issues felületére, a biztonsági
jelentések pedig továbbra is privát csatornára kerülnek a `SECURITY.md`.

lent összevont frissítés nem tartalmazta ezeket a Studio utólagos javításait és érvényesítési megjegyzéseit.
a lent összevont frissítésből.

### Studio utólagos módosításai

- **PDF-elrendezés**: Oldalsó margókat adtunk hozzá, és a címsorokat az utánuk következő
  tartalommal együtt tartottuk az exportált kurzus olvashatóságának javítása érdekében.
- **Útmutató a Studio-ba való bejelentkezéshez**: Útmutatást és ellenőrzéseket adtunk hozzá a teljes böngészős bejelentkezéshez,
  hogy a Studio a jóváhagyott fiókot használja, és ne feltételezzük, hogy osztozik a CLI
  azonosítóján.
- **A kiszolgálási ellenőrzések bizonyítékai**: Egy javított, éles környezetben végzett utóellenőrzés igazolta az érvényes
  és hibás kérések kezelését az SDK-n és a hitelesített HTTPS-en keresztül is, valamint
  azt, hogy a célzott takarítás ellenőrzött. A Studio felhasználói felületéről származó bizonyítékok különállnak ezektől az éles
  kiszolgálási ellenőrzésektől és az offline hibakezelési regresszióktól.
- **Adatok feltöltése a Studio-ba**: Javítottuk az aktuális
  Table (mltable) varázslóra vonatkozó, kizárólag CSV-fájlokra vonatkozó utasításokat. Csak az előkészített, tanítási adatokat tartalmazó mappát töltsd fel, amely a
  CSV-fájlt és annak `MLTable` olvasási útmutatóját tartalmazza; az ellenőrző adatokat tartsd helyben.
- **Osztályozási célváltozó sémája**: Az előkészítő segéd most már kifejezetten
  egész számmá alakítja `DEATH_EVENT` az értékeket az MLTable-utasításokban. A Studio
  elutasította a következtetett tizedes címkéket, noha értékük 0 és 1 volt.
  A javítás megőrzi a CSV bájtjait és a visszatartott adatok felosztását; a meglévő eszközökhöz új verzióra van szükség a mögöttes fájlok felülírása helyett. A Studio megerősítette
  a javított Integer célváltozót. Az útmutató az adatkijelölés módosítása után újból kiválasztja a frissített eszközöket,
  és újra ellenőrzi az érvényesítési hajtásokat is.
  az adatkijelölés módosítását követően.
- **Studio-feladatkorlátok**: Dokumentáltuk a felület 15 perces minimális próbaidőkorlátját
  és külön halmozási beállítását. Az SDK ötperces próbái, valamint
  mindkét együttes módszer kifejezett letiltása eltérő profilt jelentenek;
  sem a keresési időkorlátok, sem a minimális fürtméret nullára állítása nem garantál költési korlátot.
- **A Studio eredményeinek vizsgálata**: A kizárólag navigációt bemutató bizonyítékot egy
  böngészőből beküldött, befejezett kísérletre, a konfúziós mátrix értelmezésére,
  az MLflow futásidejű vizsgálatára és a modell regisztrálására cseréltük. A speciális üzembe helyezési
  utasítások most különbséget tesznek az Entra/egyéni pontozásának támogatása és
  egy pontosan megfelelő, válogatott környezetverzió elérhetősége között; a listában nem szereplő verzióhoz
  az SDK kifejezett tartalékmegoldását kell használni, nem pedig egy felül nem vizsgált újabb futtatókörnyezetet.
- **A Studio kiszolgálásának bizonyítékai**: Az SDK és a hitelesített HTTPS segítségével ellenőriztük a Studio-ban tanított modellt
  érvényes és hibás kérésekkel. A böngésző Teszt panelje ehelyett
  hálózati hibát jelzett; az útmutató rögzíti ezt a megoldatlan felhasználói felületi folyamatot anélkül, hogy azt állítaná, a szolgáltatás ellenőrzései bizonyítják a böngészős
  következtetést, vagy gyengébb hitelesítést javasolna.
  következtetést, illetve gyengébb hitelesítést javasolna.

## 2026-12-11

Az angol nyelvű frissítést összevontuk ebben:
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Megtartja a meglévő, 20 leckéből álló szerkezetet és a klasszikus Azure Machine Learning
tanulási útvonalat, miközben frissíti a példákat, magyarázatokat és ellenőrzéseket.

A fordítások és a létrehozott fordítási szakaszok nem részei ennek a frissítésnek.
A meglévő tanulói feladatok továbbra is feladatok maradnak: a szándékos TODO-kat nem töltöttük ki
csak azért, hogy az automatizált ellenőrzések sikeresek legyenek.

### Hozzáadva

- **Kezdőknek szóló tanulási útmutató**: Tízhetes útvonal, leckénkénti ellenőrzőpontok, fokozatosan nehezedő
  Python-példák, gyakorlati magyarázatok és opcionális további Microsoft-
  kezdőkurzusok.
- **Kifejezett érvényesítési lefedettség**: A leltárak megkülönböztetik a futtatható
  referenciákat, a feladatok beállításait, az üres kezdőfájlokat és a különálló R-/felhőútvonalakat.
  A jegyzetfüzetek futtatása friss kerneleket használ, az eredményeket pedig a
  checkout könyvtáron kívülre írja.
- **Regressziós ellenőrzések**: A tesztek lefedik a bevezető szkripteket, a helyi SQL-adatokat,
  a statisztikát, a pandas-adatok előkészítését, az R-számításokat, diagramokat, kvízeket, böngészős útvonalakat,
  gráfviselkedést, a PDF-ek kiszolgálását és az Azure SDK offline szerződéseit.
- **Markdown- és munkafolyamat-minőségi kapuk**: A kizárólag angol nyelvű ellenőrzések lefedik a dokumentum
  szerkezetét és a helyi hivatkozásokat. A PR-ellenőrzések a munkafolyamat-szerződéseket,
  a munkafolyamat szintaxisát és a böngésző hibák esetén végzett takarítását is ellenőrzik.
- **Valódi táblázatkezelő-motorral végzett ellenőrzések**: Az eldobható munkafüzetmásolatokat
  újraszámítjuk, diagramjaikat pedig Linux CI-profilban jelenítjük meg; a módosított bemeneti
  esetek észlelik az elavult képleteredményeket és diagramadatsorokat.
- **Igény szerint futtatható NoSQL-érvényesítés**: Egy külön Cosmos SDK-profil és futtató ellenőrzi
  a lecke importjait, lekérdezéseit és elutasítási eseteit. A PR-ek csak az offline
  tesztadatok elszigetelését/ellenőrzik; az éles teszteléshez engedélyezett, külön
  célkörnyezetre és kifejezetten kijelölt takarítási felelősségre van szükség.
- **Reprodukálható profilok**: A Linux- és Windows-ellenőrzések a Python 3.12-es, 3.13-as
  és pontosan 3.13.5-ös oktatási alapverzióját fedik le, külön pandas 3
  kompatibilitási ellenőrzéssel. A régebbi, pontos alapverzió használata nem jelenti azt az ajánlást, hogy
  kerüld az aktuális biztonsági javításokat.

### Módosítva

- **Klasszikus Azure ML-leckék**: Az elavult SDK v1-es munkafolyamatot
  SDK v2-es kliensekre, verziózott adatbemenetekre, korlátozott AutoML-feladatokra és hitelesített
  végpontszerződésekre cseréltük. A felhőbeli engedélyeket, kvótákat, futásidőkorlátokat és
  takarítást kifejezetten dokumentáltuk.
- **Tanulási útmutatás**: Frissítettük a beállítási, hibaelhárítási és oktatói
  utasításokat, többek között jeleztük, hogy nincs verziókezelőbe felvett Dev Container,
  ismertettük a kvíz aktuális fejlesztési viselkedését és a Docsify hálózati igényeit.
- **Eszközök és szolgáltatások háttere**: Megkülönböztettük a történeti forrásokat és
  a megszűnt szolgáltatásokat a támogatott tanulási útvonalaktól. A kapcsolódó generatív MI-
  anyag opcionális folytatás, nem a klasszikus ML helyettesítője.
- **Karbantartói útmutatás**: Frissítettük a `AGENTS.md` dokumentumot, hogy bemutassa a tényleges
  környezeteket, a kizárólag angol nyelvű részeket, a források leltárait és az érvényesítés
  felelősségi köreit.

### Javítva

- **Elemzés és előkészítés**: Javítottuk a statisztikai magyarázatokat, az SQL-
  példákat, a pandas-összesítést,/a hiányzó értékek kezelését, a naptárkezelést és azokat az útvonalakat, amelyek a terminál aktuális könyvtárától függtek. Az átlaggal történő pótlás
  most helyesen magyarázza az oszloponkénti átlagokat és a teljesen hiányzó oszlopokat.
  most helyesen ismerteti az oszloponkénti átlagokat és a teljesen hiányzó oszlopokat.
- **Az adatok értelmezése**: Megkülönböztettük a fajok számát a populáció
  sűrűségétől, a mérsékelten fenyegetett státuszt a fenyegetett kategóriáktól, az összefüggést az
  okozati viszonytól, valamint a szöveg hangulatát a személy mentális állapotára vonatkozó bizonyítéktól.
- **Adatvizualizáció és kvízek**: Javítottuk a hivatkozási gráf kapcsolatait,
  a diagramok értelmezését, valamint a kétértelmű vagy hibás angol válaszkulcsokat, miközben
  megőriztük a kvízazonosítókat és a szándékosan üres kezdőállapotot.
- **Kiadás**: Az elavult Static Web Apps útválasztási konfigurációt lecseréltük,
  újraépítettük a verziókezelésben követett kvízkimenetet, és megerősítettük a PDF-/hivatkozások ellenőrzését.
- **Forrásleltár**: Kizártuk a létrehozott `artifacts` könyvtárakat, hogy a helyi
  érvényesítési kimenet ne tűnjön tananyagforrásnak.
- **Kiszolgálási szerződések**: Modellaláírás-tudatos pontozóadaptert adtunk hozzá,
  strukturált válaszokat a hibás kérésekre, ellenőriztük a modellartefaktumok metaadatait,
  és korlátoztuk az Azure-műveletek várakozási idejét. Az éles környezetből származó bizonyítékok továbbra is különállnak
  az offline hibakezelési regresszióktól.

### Biztonsági alapkövetelmény és összevonás

- **Biztonsági előfeltétel**: Ez a munka tartalmazza a korábbi biztonsági frissítést is,
  a [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  felülbírálással együtt. Ez a frissítés előfeltétel, nem pedig új `css-what` frissítési beállítással együtt. Ez a frissítés előfeltétel, nem pedig új
  biztonsági javítás, amelyet ez a változásnapló vezetett be.
- **A Markdown-függőségek biztonsága**: Az ellenőrző matematikai függőségét a
  javított KaTeX 0.18.2-es verziójára korlátoztuk, és regressziós ellenőrzéseket adtunk hozzá az örökölt trust
  beállításokhoz, a meglévő frontend-kompatibilitási profil módosítása nélkül.
- **Egyetlen frissítési PR**: A következőből kiválasztott, egymást kiegészítő fejlesztéseket
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  beépítettük a #877-es PR-be. A duplikátumot lezártuk, az ágát és
  előzményeit megőrizve.
- **A közreműködői javítások megőrzése**: A következő érdemi szándékát
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  @kmsudhir által, valamint
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  @aman7052 által készített munka is lefedi az összevont frissítés, beleértve az
  oszloponkénti átlag magyarázatát. Ezeket a PR-eket felülvizsgálat és megerősítés után
  elavultként lezártuk, az ágaikat pedig megőriztük.

### Az érvényesítés korlátai

- **A helyi ellenőrzések és az éles szolgáltatások különböznek**: A sikeres build vagy
  offline SDK-teszt nem igazolja az Azure-engedélyeket, a modell regisztrálását,
  az üzembe helyezett következtetést vagy a Studio aktuális felületét.
- **A táblázatkezelő és a böngésző viselkedését futtatással kell ellenőrizni**: A munkafüzet szerkezete
  nem bizonyítja az újraszámítást, és egy sikeresen betöltődő üres böngészőoldal sem
  bizonyítja, hogy a kurzus útvonalai és interakciói működnek.
- **A bizonyíték egy adott verzióhoz tartozik**: Rögzítsd a pontos parancsokat, szoftver-
  verziókat, eredményeket és a tesztelt commit még megoldatlan ellenőrzéseit. A
  PR aktuális bizonyítékaira támaszkodj, ne tekints egy régebbi sikeres futást a későbbi módosítások bizonyítékának.
  a későbbi módosítások bizonyítékaként.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->