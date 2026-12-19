# Az angol nyelvű kurzus ellenőrzése

A kurzus futtatható referencia-példákat, szándékosan hiányos hallgatói
feladatokat, valamint böngészőt, táblázatkezelőt, R-t vagy Azure-fiókot igénylő tevékenységeket tartalmaz.
Ezek eltérő ellenőrzéseket igényelnek. Egy sikeres Python-import vagy JavaScript-build nem
bizonyítja, hogy minden lecke működik.

Először kövesd az [INSTALLATION.md](INSTALLATION.md) útmutatót. Használj elkülönített Python-környezetet
és a verziókezelt függőségi profilt. A helyi profil különálló az
[Azure Machine Learning SDK-profiljától](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
A felhős tananyag továbbra is klasszikus táblázatos gépi tanulást fed le az Azure ML Studio
és az SDK v2 használatával, nem pedig egy másik MI-platformra való átállást.

## Kizárólag angol nyelvű tartalom

`scripts/english-manifest.json` azonosítja az angol nyelvű leckéket és a tartalomszolgáltatás
forrásait. `scripts/python-assets.json` a jegyzetfüzeteket szerep és futtatási
követelmények szerint sorolja be. Az elkészített angol kvízkatalógust vedd fel a
`quiz-app/src/assets/translations/en`alá; zárj ki minden nem angol katalógust,
gyökérkönyvtárbeli/beágyazott fordítási fát, valamint a `translated_images`.
generált `artifacts` könyvtárakat, hogy a helyi ellenőrzés kimenete ne számítson bele a tananyag forrásába.
ne számítson bele a tananyag forrásába.

Ne töltsd ki a hallgatói TODO-kat pusztán azért, hogy sikeres legyen a futtatás. Ne javítsd ki az előkészítő feladatban található
szándékosan hibás HTML-űrlapot úgy, mintha az lenne a
referencia-megoldás. Ne módosíts generált fordítási szakaszokat a gyökérkönyvtár fájljaiban.
Angol nyelvű elem hozzáadásakor frissítsd a leltárt és az elfogadási ellenőrzéseket.

## Helyi Python-példák

A tároló gyökérkönyvtárából:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

A példatesztek a szkripteket a tároló gyökérkönyvtárából, a saját könyvtárukból
és egy attól független könyvtárból indítják; érdemi eredményeket és hat tényleges PNG
fájlt ellenőriznek. A tesztek lefedik az átirányított Windows-kimenetet és a madaras munkafolyamat
interaktív/és nem interaktív módjait is. A generált fájlok ideiglenes könyvtárba kerülnek.

A rögzített profilt Windows rendszeren oldották fel/Python 3.13 alatt; a csak Windows rendszeren szükséges függőségek
ennek megfelelően vannak megjelölve. A CI friss Linux- és Windows-környezetbe telepíti a profilt
a pontos, oktatási célú CPython 3.13.5 alapverzióhoz és a jelenlegi 3.12-es/és 3.13-as karbantartási
kiadásokhoz. A régebbi alapverzió nem biztonsági frissítési ajánlás; lásd:
[INSTALLATION.md](INSTALLATION.md). Rögzítsd az egyes feladatok tényleges interpreterverzióját és
eredményét, ahelyett, hogy egy eltérő helyi futtatásból következtetnél a kompatibilitásra.
`requirements.in` dokumentálja a közvetlen függőségi verziótartományokat; a karbantartók tudatosan oldják fel
és teszteljék a módosításokat, ahelyett hogy egyetlen csomag javítása érdekében feloldanák az egész környezet verziókorlátozásait
egy csomag miatt. Ez az oktatási profil a pandas 2.3 verzióját rögzíti. Egy különálló Linuxos/CPython 3.13.5
kompatibilitási feladat csak a pandas verzióját frissíti a jelenlegi 3.x kiadásra, és ugyanazokat az ellenőrzéseket futtatja
az oktatási lockfile módosítása nélkül. Ennek a feladatnak a tényleges
pandas-verzióját és eredményét külön jelentsd.

## Friss kernellel futtatott jegyzetfüzetek

Először ellenőrizd a struktúrát, és jelentsd minden elem szerepét:

```console
python scripts/validate_notebooks.py
```

Futtasd le az ellenőrzött helyi Python-referencia-jegyzetfüzeteket:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Használd a `--only <path-fragment>` lehetőséget célzott újrafuttatáshoz. A futtató az aktuális interpreter
kernelét használja, nem egy tetszőleges, felhasználó által telepített Jupyter-kernelt. A támogató
eszközöket ideiglenes könyvtárba másolja, a jegyzetfüzetekben megadott helyről futtat,
korlátozza a cellák futási idejét, és a végrehajtott jegyzetfüzeteket, valamint a `notebook-results.json`
könyvtáron kívülre írja. Soha nem írja bele a végrehajtás kimeneteit a lecke forrásfájljaiba.

A váratlan hibák sikertelenné teszik a futtatást. Az adat-előkészítési lecke szándékos
oktatási kivételét cella és kivételtípus szerint azonosítja; ez nem jelenti azt, hogy minden hiba megengedett.
A telepítési/shell-cellákat elutasítja a helyi végrehajtási
útvonal. Az elemzés futtatása előtt telepítsd a függőségeket.

Jelentsd **sikeres**, **sikertelen**, **blokkolt**, **szándékos feladat**, vagy
**strukturális ellenőrzésen megfelelt** állapotot pontosan. A strukturális ellenőrzésen való megfelelés nem bizonyítja a végrehajtást.
A felhős és R-jegyzetfüzetek bejegyzései blokkoltak maradnak a Python-futtatóban, amíg
külön ellenőrzési kapuikon nem esnek át. `--require-all` hibával tér vissza, ha valamelyik referencia-bejegyzés
továbbra is blokkolt; a szokásos helyi parancs szándékosan csak a deklarált helyi hatókört ellenőrzi.
deklarált helyi hatókört ellenőrzi.

## Diagramok, R, adatbázisok és feladatok

Egy diagramkészítő jegyzetfüzet futtatása után a kilépési állapot mellett vizsgáld meg a diagramokat is:
az egységeknek, címkéknek, összesítéseknek, jelmagyarázatoknak, ritkán előforduló csoportokra vonatkozó figyelmeztetéseknek és következtetéseknek
összhangban kell lenniük az adatokkal. Egy nem üres kép önmagában nem bizonyítja, hogy a diagram helyes.

Kövesd az [angol nyelvű R-útmutatót](3-Data-Visualization/R/README.md) valódi R-
környezetben. A Python-eredmények és a korábban készült képek nem igazolják az R-kód helyességét. Futtasd
a telepítést nem igénylő példákat a `Rscript --vanilla`segítségével, majd vizsgáld meg a létrehozott ábrákat.

Az SQL-példákat friss helyi tesztadatokkal és a mellékelt repülőtéri
adatbázissal ellenőrizd, beleértve az elvárt összekapcsolási elemszámokat is. A táblázatkezelős feladatokhoz valódi
táblázatkezelő alkalmazás vagy kompatibilis számítási motor szükséges; a ZIP-fájl épsége
nem bizonyítja a képletek vagy diagramok helyességét. Egy képletekkel foglalkozó lecke megtekintéséhez ne engedélyezd
a munkafüzet makróit. A nyílt végű elemzéseknél kövesd az egyes feladatok értékelési
szempontjait, és ne követelj meg minden tanulótól azonos következtetéseket.

### Táblázatok újraszámítása és megjelenítése

Az ismételhető táblázatkezelési ellenőrzéshez telepített LibreOffice Calc és
Poppler-eszközök (`pdftotext` szükségesek, `pdftoppm`)valamint eldobható másolatok a 6. lecke pénzügyi munkafüzetéből és a
16. lecke kommunikációs munkafüzetéből:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

A futtató eltávolítja a képletek gyorsítótárazott eredményeit, újraszámítást kér a Calctól, és ellenőrzi
a bruttó nyereség és az átlag számítását. Külön másolatokban módosítja a bemeneti
értékeket, hogy ellenőrizze a képletek és diagramadatsorok frissülését. A kommunikációs
diagramokat PDF- és PNG-formátumba is rendereli, majd ellenőrzi a várt diagramcímkéket.
A jelentések és az eldobható munkafüzetek a
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`alá kerülnek; a forrás-munkafüzetek
hashértékeinek változatlannak kell maradniuk.

Ha egy motor hiányzik, a program 2-es kilépési kódot ad vissza, és az ellenőrzés **blokkolt**, állapotú lesz, nem pedig sikeres. A háttérben futó
Calc sikeres ellenőrzése kompatibilis számítást és megjelenítést igazol, nem a Microsoft
Excel felhasználói felületének viselkedését. Az Excel használatáról külön készíts feljegyzést a képletek beviteléről,
a diagramadatok módosításáról, valamint a kapott értékek és címkék megfigyeléséről.

### Cosmos DB for NoSQL

Az opcionális Cosmos-profil különálló a helyi Python-környezettől:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Ezek az egységtesztek szolgáltatáshoz való csatlakozás nélkül ellenőrzik a tesztadatokat, a végpontokra vonatkozó korlátozásokat,
a takarításért való felelősséget és a hibakezelést. Nem bizonyítják, hogy egy
emulátor vagy Azure-fiók működik.

Meglévő helyi emulátor használatához állítsd be `COSMOS_KEY` privát módon, és szükség esetén bízz meg a tanúsítványában a
segítségével. Ne kapcsold ki a TLS `COSMOS_CA_BUNDLE` ellenőrzését. Az alapértelmezett végpont a következő:
Az Azure-on végzett élő teszteléshez ezenfelül kifejezetten engedélyezett, dedikált `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

fiók, egy
`dsbeg-validate-*` adatbázis és `dsbeg-validation-*` valamint olyan `Persons` tárolók szükségesek, amelyek particionálókulcsa
`Tweets` . Ezeket felügyeleti API-kon keresztül hozd létre, `/id`használj minimális jogosultságú adatsík-engedélyeket, és állítsd be a
értékét `COSMOS_ENDPOINT`
privát módon az adott fiók HTTPS-végpontjára. Az alábbi helyőrzőket cseréld le
az ellenőrzött tesztelési előfizetésre és adatbázisra:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

A futtató hat embert, negyven év alatti négy embert, tíz tweetet és hat
kis- és nagybetűket megkülönböztető Microsoft-egyezést ellenőriz. Duplikált elem esetén HTTP 409
hibát, hibás lekérdezés esetén pedig HTTP 400 hibát vár el, továbbá ellenőrzi, hogy a tesztadatfájlok
nem változtak-e. A jelentések nem tartalmaznak hitelesítő adatokat vagy a szolgáltatótól érkező nyers hibaüzenetet.

A felhős segédprogram nem hozza létre és nem törli az előkészített fiók/adatbázisát:
a jogosult erőforráscsoport-tulajdonosnak kell eltávolítania ezeket a teszterőforrásokat, és ellenőriznie a
takarítást, hiba esetén is. A helyi emulátoros útvonal csak a saját
ideiglenes adatbázisát távolítja el. A hiányzó függőségek vagy engedélyező jelzők esetén az ellenőrzés **blokkolt**, állapotú, nem pedig
sikeres. Az élő NoSQL SDK-val szerzett bizonyíték nem bizonyíték az emulátor felhasználói felületére.

## Angol kvízek, webhely és PDF

Telepítsd a gyökérkönyvtár és a kvízek függőségeit a hozzájuk tartozó lockfile-okból:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Használd a gyökérkönyvtárban felsorolt angol nyelvű ellenőrző parancsokat `package.json` a
katalógus, a helyi hivatkozások és a böngészős ellenőrzések vizsgálatához. Futtasd le a 13. lecke lintelési/és buildelési, valamint gráf
viselkedését vizsgáló ellenőrzéseit a kezdő- és a/megoldási könyvtárakban. Szándékos, ha a kezdőváltozatban nincsenek élek
a feladat megoldása előtt; az viszont nem, ha egy referencia-megoldás rossz karakterhez rendel
egy élt.

Markdown-módosítások esetén futtasd a következőt:

```console
npm run test:markdown
npm run validate:markdown
```

A minőségellenőrzés az angol nyelvű leltárt használja, és tartalmazza a gyökérkönyvtár
`AGENTS.md`fájlját is. Ellenőrzi a címsorok szerkezetét, a címkézett és lezárt kódblokkokat,
a táblázatok oszlopszámát, az olvasható blokkokhoz szükséges térközöket, az üres hivatkozásokat és a helyi
célpontokat, valamint a/horgonyokat. A generált fordítási blokkok kimaradnak anélkül, hogy eltolnák
a jelentett forrássorbeli sorszámokat. Az magyarázatok értelmének, az akadálymentes diagramleírásoknak vagy a tudományos
állításoknak az emberi felülvizsgálata továbbra is szükséges; a lintelő nem tudja megállapítani
a ténybeli pontosságot.

A bevezető Python-tesztcsomag önállóan végrehajtja a három ellenőrzött példát
a `study_guide.md` környezetben, és ellenőrzi a számításaikat, valamint az üres bemenetekre adott
viselkedésüket. Nem hajt végre tetszőleges, Markdownból kimásolt shell-parancsokat.

A böngészős elfogadási teszt az első és az utolsó angol kvízt, az érvénytelen azonosítókat,
a pontozást,/a teljesítést, a közvetlen újratöltést és a dokumentált telepítési alapútvonalat ellenőrzi. A webhely
ellenőrzései a navigációt és néhány jellemző helyi képet is vizsgálnak. Őrizd meg a nem angol tartalom
viselkedését a generált tartalom módosítása nélkül.

A PDF elfogadási ellenőrzésének ki kell terjednie mind a 20 fejezetre, reprezentatív szövegekre és
képekre, valamint a hivatkozások célpontjaira, nem csupán egy `%PDF-` aláírásra. A terjesztett
PDF hivatkozásai nem fedhetik fel a fejlesztő helyi tárolóútvonalát. A generált PDF-ek és elkülönített
tesztbuild-ek nem forrásmódosítások; ne véglegesítsd őket. A már követett
`quiz-app/dist` szándékos kivétel: a végleges forrásból generáld újra
a `npm --prefix quiz-app run build`segítségével; soha ne másolj át csomagot egy másik ágból.

## Az Azure Machine Learning éles ellenőrzési kapuja

Futtasd le a [19. lecke offline tesztjeit](5-Data-Science-In-Cloud/19-Azure/README.md)
mielőtt felhőfeladatot kérsz. Hálózati hozzáférés nélkül hoznak létre valódi SDK-entitásokat,
és ellenőrzik a forrássémát, a determinisztikus felosztást, valamint a pontozási adatcsomagot.
Ezek **nem** bizonyítják az Azure-jogosultságokat, a tanítást, a modellregisztrációt vagy a következtetést.

Élő elfogadási teszteléshez kifejezetten válaszd ki az előfizetést, a munkaterületet,/az
erőforráscsoportot és a régiót, majd ellenőrizd a jogosultságokat, a kvótát, a termékváltozat elérhetőségét és a költségkeretet.
Használj egyedi, címkézett tesztfuttatást; a tanítási csomópontok minimuma legyen nulla, a maximuma egy; korlátozd
az AutoML-próbák és a futásidő számát; igény szerint használj rövid élettartamú, hitelesített HTTPS-következtetést.
Soha ne használj újra más végpontját, és ne gyengítsd a szervezeti szabályzatokat azért, hogy egy
teszt sikeres legyen.

Rögzítsd a forrás és a származtatott elemek hashértékeit, az adatok, a/modell/és a környezet verzióit, a szülő/és gyermekfeladatok
azonosítóit, a véges értékelési mérőszámokat, a pontozási válasz alakját és a hibás
bemenetek várt viselkedését. A predikciók nem garantált címkék vagy klinikai tanácsok. A
jelenlegi Studio-folyamatot külön teszteld az SDK-vezérléstől.

A lecke pontozóadaptere ellenőrzött, verziózott távoli környezetben fut,
nem pedig a helyi SDK-környezetben. Ellenőrizd a valós előrejelzéseket és a hibás
kéréseket is a ténylegesen telepített adapterrel. Az elvárt elutasítás HTTP 400/422,
vagy HTTP 424, a modellhibát jelző fejlécben pedig a 400/422 érték szerepel. A hitelesítési
hiba, az SDK elemzési kivétele vagy a bontás után kapott HTTP 404 nem bizonyítja, hogy
a bemeneti szerződés működik. A takarítás előtt rögzítsd a választ, és jegyezd fel a
pontozás forrásának pontos hashértékét, hogy egy későbbi helyi javítást ne lehessen élő sikeres tesztként feltüntetni.

Szakítsd meg a befejezetlen feladatokat, csak az engedélyezett teszterőforrásokat távolítsd el,
és ellenőrizd a takarítást. A tárhely, a lemezképek és a naplók a számítás leállítása után is
költséget okozhatnak. Teljes erőforráscsoportot csak akkor törölj, ha azt kifejezetten ehhez a
futtatáshoz különítették el, és jóváhagyták a törlését. A költségcélt nem érvényesíti az Azure
számlázási korlátként.

## Pull requestek automatizálása

Az angol tananyagot ellenőrző munkafolyamat angol leckék, támogató
adatok, példák, tartalomszolgáltató kód és saját ellenőrzéseinek módosításakor fut. A csak fordítást érintő útvonalak
kimaradnak, az elkészült angol kvízkatalógus viszont kifejezetten szerepel.

A munkafolyamat ellenőrzi a Markdown-fájlokat és a helyi hivatkozásokat, a kvízeket, a böngészős viselkedést, a gráf
interakcióit, a PDF-szolgáltatást, a Python-példákat és a friss kernellel futtatott jegyzetfüzeteket. Külön
feladatok tesztelik az R-t és az Azure SDK offline szerződéseit. Az SDK-feladat telepíti és
ellenőrzi a különálló ML- és Cosmos-profilokat, továbbá hitelesítés nélkül futtatja a Cosmos-tesztadatokkal és
az elkülönítéssel kapcsolatos teszteket. Egyetlen zárolt Linuxos/Python 3.13-as
feladat telepíti a valódi táblázatkezelő motort, és megőrzi az újraszámítási és
megjelenítési bizonyítékokat, a sikertelen futtatások jelentéseit is beleértve.

A munkafolyamat-szerződést tesztelő ellenőrzések és a hashértékekkel rögzített actionlint magát az automatizálást
vizsgálják. Az Actions megváltoztathatatlan verziókat használ, a checkout nem őriz meg hitelesítő adatokat,
a PR-jogosultságok pedig csak olvashatók. A szokásos PR-futtatások nem kapnak Azure-
hitelesítő adatokat, és nem hoznak létre fizetős felhőerőforrásokat. Az élő Azure-ellenőrzések és a hitelesített
portálon végigvitt bemutatók továbbra is külön engedélyezett elfogadási kapuk.

## A teljesítés bizonyítékai

Rögzítsd az interpreter,/a Node,/az R,/a böngésző és/az SDK verzióit, a pontos parancsokat, az eredményeket, az érdemi
ellenőrzéseket és a fennmaradó akadályokat a pull requestben vagy az ellenőrzési jelentésben.
Ne véglegesíts hitelesítő adatokat, privát csomag-URL-eket, előfizetés-specifikus beállításokat,
végrehajtott jegyzetfüzetekből származó zajt vagy generált adatkészleteket,/modelleket.

Mind a 20 leckéhez felülvizsgált gyakorlati eredmény és egyértelmű ellenőrzési
állapot szükséges. Az elérhetetlen R-, táblázatkezelő-, Studio- vagy élő felhős ellenőrzések látható
akadályok maradnak a kurzus egészére vonatkozó „teljesen működőképes” állítás előtt, még akkor is, ha a helyi CI sikeres.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->