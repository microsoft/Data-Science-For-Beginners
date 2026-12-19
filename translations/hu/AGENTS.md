# AGENTS.md

## A projekt áttekintése

A Data Science for Beginners egy átfogó, 10 hetes, 20 leckéből álló tananyag, amelyet a Microsoft Azure Cloud Advocates készített. A tárház tanulási forrásként szolgál, és projektalapú leckéken keresztül tanítja az adattudomány alapvető fogalmait, Jupyter-notebookokkal, interaktív kvízekkel és gyakorlati feladatokkal.

Használd a [study_guide.md](study_guide.md) tanulási útvonalhoz, a
[INSTALLATION.md](INSTALLATION.md) a támogatott környezetekhez, a
[VALIDATION.md](VALIDATION.md) az elfogadási ellenőrzésekhez, a
[CHANGELOG.md](CHANGELOG.md) pedig az angol változat frissítési előzményeihez.

**Főbb technológiák:**

- **Jupyter-notebookok**: Elsődleges tanulási forma, Python 3 használatával
- **Python-könyvtárak**: pandas, numpy, matplotlib adatelemzéshez és -vizualizációhoz
- **Vue.js 3 és Vite**: Kvízalkalmazás (quiz-app mappa)
- **Docsify**: Helyi dokumentációkiszolgálás; a CDN-eszközök eléréséhez továbbra is hálózati kapcsolat szükséges
- **Node.js/npm**: JavaScript-összetevők csomagkezelése
- **Markdown**: Minden lecke tartalma és dokumentációja
- **R és SQL**: Különálló R-példák és helyi relációsadat-feladatok
- **Azure Machine Learning SDK v2**: Klasszikus táblázatos gépi tanulás; külön Python-környezet és az élő szolgáltatás ellenőrzése szükséges

**Architektúra:**

- Többnyelvű oktatási tárház, kiterjedt fordításokkal
- Leckemodulokba rendezve (1-Introduction és 6-Data-Science-In-Wild között)
- Minden leckéhez README, notebookok, feladatok és kvízek tartoznak
- Önálló Vue.js-kvízalkalmazás az óra előtti/és óra utáni felmérésekhez
- A GitHub Codespaces használható a dokumentált beállítás után; a tárház nem tartalmaz Dev Container-konfigurációt

## Hatókör és biztonság

Az angol tananyaggal kapcsolatos munkához a szerzői forrásokat módosítsd, ne a létrehozott
fordításokat. `scripts/english-manifest.json` határozza meg a források leltárát.
Kifejezett kivételként tartalmazza a `quiz-app/src/assets/translations/en` fájlt, az alábbiak alól
a fordítási könyvtárak kizárását.

- Őrizd meg az összes többi fordítási könyvtárat, a honosított notebookokat és a létrehozott
  CO-OP TRANSLATOR blokkokat a gyökérkönyvtár dokumentumaiban.
- Tartsd meg a 20 lecke sorrendjét, a kvízazonosítókat és a szándékosan meghagyott tanulói TODO-kat.
  Ne alakíts át egy feladatot kész megoldássá azért, hogy sikeres legyen egy teszt.
- A klasszikus Azure Machine Learning maradjon a 18–19. leckében. A kapcsolódó Foundry- vagy
  generatív MI-tananyagok opcionális kiegészítések, nem helyettesítő platformok.
- Ne helyezz hitelesítő adatokat, fiókspecifikus beállításokat, teszt által létrehozott adatkészleteket,
  modellletöltéseket vagy futtatott notebookok kimeneteit a véglegesítésekbe.
- Csak kifejezetten engedélyezett Azure-erőforrásokat használj. Élő teszt előtt válaszd ki a fiókot,
  az előfizetést, a régiót és az erőforrás tulajdonosát; ne
  gyengítsd a hitelesítést, a szabályzatokat vagy a megosztott erőforrások beállításait a teszt sikeréért.

## Beállítási parancsok

### A tárház beállítása

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python-környezet beállítása

A helyi tanítási profil a Python 3.12-t és a 3.13-at támogatja. A CI a
pontos CPython 3.13.5-alapverziót is ellenőrzi; ez egy régebbi reprodukálhatósági cél, nem pedig
ajánlás a későbbi biztonsági javítások mellőzésére. Ne keverd a helyi és az Azure
ML-függőségi profilokat.

PowerShellben a környezet használható az aktiválási házirend módosítása nélkül:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Más parancsértelmezők esetén kövesd az aktiválási utasításokat a `INSTALLATION.md`.
A lenti parancsok feltételezik, hogy a megfelelő környezet aktív; ellenkező esetben használd annak
teljes értelmezőútvonalát. Kezeld a `requirements.in` fájlt a közvetlen függőségek
specifikációjaként, a `requirements.txt` fájlt pedig a feloldott profilként. A függőségi
módosításokat teszteld, ne korlátozás nélküli `latest` telepítésekkel helyettesítsd a rögzített verziókat.

### A kvízalkalmazás beállítása

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

A projekt `engines` mezőjének megfelelő Node.js-kiadást használj. A Vite
fejlesztői URL-címe rendszerint `http://localhost:5173`; ha a port foglalt, használd a kiszolgáló által kiírt címet
.

### Docsify dokumentációs kiszolgáló

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### A vizualizációs projektek beállítása

A meaningful-visualizations projekthez hasonló vizualizációs projekteknél (a 13. lecke):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

szándékosan a Vue kompatibilitási buildjét használja a meglévő gráf
összetevőhöz. Tartsd az `vue` és a `@vue/compat` verzióit összehangolva, és a függőségek vagy összetevők módosítása után futtasd a gráf működését ellenőrző
teszteket.

## Fejlesztési munkafolyamat

### Munka Jupyter-notebookokkal

1. Indítsd el a Jupytert a tárház gyökérkönyvtárából: `jupyter notebook`
2. Lépj a kívánt lecke mappájába
3. Nyisd meg a `.ipynb` fájlokat a feladatok elvégzéséhez
4. Kövesd a notebookban megadott munkakönyvtárat és a támogató adatok elérési útvonalait
5. A notebookok többsége pandas, numpy és matplotlib csomagot használ – ellenőrizd, hogy telepítve vannak-e

### A leckék felépítése

Minden lecke általában a következőket tartalmazza:

- `README.md` - A lecke fő tartalma, elmélettel és példákkal
- `notebook.ipynb` - Gyakorlati Jupyter-notebook-feladatok
- `assignment.ipynb` vagy `assignment.md` - Gyakorlófeladatok
- `solution/` mappa – Megoldásokat tartalmazó notebookok és kód
- `images/` mappa – Kiegészítő vizuális anyagok

### A kvízalkalmazás fejlesztése

- Vue.js 3-alkalmazás Vite-tal, fejlesztés közben hot-reload funkcióval
- A kvízek helye: `quiz-app/src/assets/translations/`
- Minden nyelvnek saját fordítási mappája van (en, fr, es stb.)
- A kvízek számozása 0-tól 39-ig tart (Összesen 40 kvíz)

### Fordítások hozzáadása

- A fordítások helye a tárház gyökérkönyvtárában lévő `translations/` mappa
- Minden nyelv teljes leckestruktúrája az angol változatét tükrözi
- A tárházban található Co-op Translator-konfiguráció helye:
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`; ez nem aktív munkafolyamat.
  A tartalom újragenerálása előtt egyeztess a karbantartókkal a fordítási folyamatról.
- A fordítás módosítása külön feladat: olvasd el az adott nyelv `AGENTS.md`
  fájlját, és őrizd meg a létrehozott struktúrát. Ne vond be az angol nyelvű
  frissítésbe.

## Tesztelési útmutató

### A kvízalkalmazás tesztelése

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Notebookok tesztelése

- Futtasd a `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` parancsot a tárház gyökérkönyvtárából; a kimeneti könyvtárnak a tárházon kívül kell lennie
- Az angol nyelvű eszközleltár maradjon a `scripts/python-assets.json` jelenlegi
- szándékosan meghagyott tanulói TODO-k és szűken meghatározott oktatási kivételek megőrzése
- Ellenőrizd, hogy az adatfájlok elérhetők-e, és a kimenetek megfelelően jönnek-e létre
- Ellenőrizd, hogy a vizualizációk megfelelően jelennek-e meg
- Futtasd a `python -m unittest discover -s scripts -p "test_*.py"` parancsot a bevezető példákhoz és a futtató védelmi ellenőrzéseihez
- Az R-, táblázatkezelő-, böngésző- és élő Azure-útvonalakat külön ellenőrizd; lásd: `VALIDATION.md`
- A helyi notebookfuttató a különálló profilokhoz tartozó eszközöket blokkoltként jelzi,
  nem pedig végrehajtja a fizetős szolgáltatások hívásait. A szokásos helyi hatókörű siker nem jelent
  teljes kurzusra kiterjedő sikeres tesztelést. Csak akkor használd a `--require-all` parancsot, ha az összes szükséges profil
  rendelkezésre áll.

### Táblázatkezelők és adatbázisok tesztelése

Futtasd a helyi adatbázis- és táblázatkezelő-segédeszközök regressziós tesztjeit a tárház
gyökérkönyvtárából:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

A második parancshoz LibreOffice Calc és Poppler szükséges. Újraszámolja az
eldobható munkafüzet-másolatokat, és megjeleníti a diagramokat; a hiányzó motorok blokkolt állapotot jelentenek,
nem sikeres tesztet. Az angol munkafolyamat egyetlen Linux-profilban futtatja ezt az ellenőrzést, és
megőrzi az ellenőrzés bizonyítékait. Az Excel felületének végigpróbálása külön ellenőrzés.

A Cosmos-ellenőrzés külön engedélyezhető, és elkülönül a helyi Python-profiltól. A segédeszköze
nem hoz létre Azure-fiókot. Először ellenőrizd a kiválasztott identitást és a
dedikált tesztcélpontot, használj minimális jogosultságot, és rendelj hozzá kifejezett
takarítási felelőst. Ne futtass fizetős felhőteszteket vagy portálos bejelentkezési folyamatokat
a szokásos lekéréses kéréseket kezelő feladatokból.

Az offline SDK-feladat telepíti és ellenőrzi az ML- és Cosmos-profilt is, majd
hitelesítés nélkül futtatja a szerződés- és elkülönítési teszteket. Az élő ML-kiszolgálás
a lecke pontozóadapterét használja egy felülvizsgált, verziózott távoli környezetben;
a helyi SDK-profil nem az a kiszolgálási futtatókörnyezet. A takarítás előtt rögzítsd
a tényleges, érvényes és hibás HTTP-válaszokat, ne csak a kliensoldali kivételeket.

### A dokumentáció tesztelése

A tárház gyökérkönyvtárából:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Ezek az ellenőrzések az angol leltárt használják, megőrzik a létrehozott fordítási blokkokat,
és ellenőrzik a helyi célpontokat és horgonyokat. A Markdown-ellenőrzések a gyökérkönyvtár
`AGENTS.md`fájlját is vizsgálják. Nem bizonyítják, hogy minden külső URL vagy üzemeltetett szolgáltatás
elérhető. Jelentősebb elrendezési vagy tartalmi módosítások után vizsgáld meg a tanulóknak szánt
dokumentum megjelenített változatát.

Használd a `npm run test:browser` valós webhelyhez tartozó/kvízfolyamot, ne csupán egy üres
böngészőoldalt. A 13. leckéhez külön böngészős gráftesztek tartoznak. Ha szükséges, használd a
vagy a `PUPPETEER_EXECUTABLE_PATH` parancsot
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` egy telepített, támogatott böngésző kiválasztásához.
A homokozó maradjon engedélyezve, és csak a teszt által elindított folyamatokat állítsd le.

### Lekéréses kérések automatizálása

`.github/workflows/english-curriculum-validation.yml` az elsődleges
futtatókörnyezetek közötti elfogadási munkafolyamat. `.github/workflows/curriculum-build-validation.yml`
A `.github/workflows/codeql.yml` kiegészítő build- és/biztonsági ellenőrzéseket biztosít.
A költséges ellenőrzések megkettőzése helyett lehetőség szerint bővítsd a meglévő feladatokat.

- A szokásos lekéréses kérések ellenőrzései legyenek reprodukálhatók, jogosultság nélküli hozzáféréssel fussanak, és ne igényeljenek
  Azure-hitelesítő adatokat vagy fizetős erőforrás-létrehozást.
- A harmadik féltől származó műveletek verzióját a tárház meglévő gyakorlatát követve rögzítsd.
  Ne futtass lekéréses kérésből származó kódot kiemelt jogosultságú `pull_request_target`
  tokennel.
- Tölts fel hasznos hibakeresési adatokat hitelesítő adatok és privát beállítási
  részletek nélkül. A kihagyott vagy blokkolt futtatókörnyezet nem számít sikeresnek.
- A viselkedés javításakor adj hozzá közvetlenül kapcsolódó regressziós teszteket. Jelentsd
  a ténylegesen tesztelt verziót, környezetet és parancseredményt.

### Kódminőségi ellenőrzések

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Kódstílus-irányelvek

### Python (Jupyter-notebookok)

- A Python-kódnál kövesd a PEP 8 stílusirányelveit
- Használj egyértelmű változóneveket, amelyekből kiderül, milyen adatokat elemzel
- A kódcellák előtt magyarázó Markdown-cellák szerepeljenek
- A kódcellák egyetlen fogalomra vagy műveletre összpontosítsanak
- Adatkezeléshez használd a pandas, vizualizációhoz a matplotlib csomagot
- Gyakori importálási minta:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Kövesd a meglévő Vue.js 3-összetevők mintáit és bevált gyakorlatait
- ESLint-konfiguráció itt: `quiz-app/eslint.config.js`
- Használj Vue egyfájlos összetevőket (.vue fájlok)
- Tartsd fenn az összetevőalapú architektúrát
- Futtasd a `npm run lint` parancsot a módosítások véglegesítése előtt

### Markdown-dokumentáció

- Használj egyértelmű címsor-hierarchiát (# ## ### stb.)
- A kódblokkoknál add meg a nyelvet
- Adj alternatív szöveget a képekhez
- Hivatkozz kapcsolódó leckékre és forrásokra
- Az olvashatóság érdekében tartsd ésszerű keretek között a sorhosszakat
- Határozd meg az új szakkifejezéseket, magyarázd el, miért fontos egy példa, és kapcsold azt
  az előző fogalomhoz. Az garantált pontosságot vagy eredményeket ígérő megfogalmazások helyett válassz
  érthető, bátorító nyelvezetet.
- Az új tanulási útmutatókban a felsorolások vagy kódblokkok előtt vezesd be a szakaszokat. A kódpéldákat
  egyszerű alapokból kiindulva bővítsd egy új gondolattal, majd mutass be egy újra felhasználható
  műveletet; magyarázd el a kimenetet és a valószínű hibákat.
- Őrizd meg a hasznos címsorhorgonyokat. A pszeudokódot és a történeti anyagokat
  jelöld egyértelműen, a táblázatsorokat pedig igazítsd az oszlopdefiníciókhoz.
- Frissítsd a `study_guide.md` és a `CHANGELOG.md` fájlt, ha a módosítás érinti a tanulási
  útvonalat vagy a támogatott tanulási élményt.

### Fájlok rendszerezése

- A leckék tartalma számozott mappákban található (például 01-defining-data-science stb.)
- A megoldások külön `solution/` almappákban találhatók
- A fordítások az angol struktúrát tükrözik a `translations/` mappában
- Az adatfájlokat a `data/` vagy a leckéhez tartozó mappákban tartsd

## Buildelés és telepítés

### A kvízalkalmazás telepítése

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Telepítés Azure Static Web Apps szolgáltatásba

A quiz-app telepíthető az Azure Static Web Apps szolgáltatásba:

1. Hozz létre egy Azure Static Web App-erőforrást
2. Kapcsold össze a GitHub-tárházzal
3. Állítsd be a build beállításait:
   - Az alkalmazás helye: `quiz-app`
   - A kimenet helye: `dist`
4. A tárhely-munkafolyamatot külön állítsd be, és ellenőrizd a telepített mélyhivatkozást

Az ellenőrzési munkafolyamatok önmagukban nem állítják be az éles tárhelyet.
Használd a `public/staticwebapp.config.json`fájlt; az elavult `routes.json` fájl nem a
támogatott konfiguráció. A meglévő, nyomon követett `quiz-app/dist` fájl tudatos
kivétel a létrehozott kimenetekre vonatkozó szabály alól: a végleges forrásmódosításokból építsd újra,
és soha ne másolj át egy másik ágból származó, hash-t tartalmazó csomagot.

### Dokumentációs webhely

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- A tárház nem tartalmaz fejlesztői konténerkonfigurációt
- Kövesd a `INSTALLATION.md` leírását az elérhető Codespaces-környezetben
- Nyisd meg a tárházat Codespace-környezetben a GitHub felületén keresztül
- Telepítsd kifejezetten a rögzített Python- és JavaScript-függőségeket

## Lekéréses kérésekre vonatkozó irányelvek

### Beküldés előtt

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### A lekéréses kérés címének formátuma

- Használj egyértelmű, leíró címeket
- Formátum: `[Component] Brief description`
- Példák:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Kötelező ellenőrzések

- Győződj meg róla, hogy minden kód hibamentesen fut
- Ellenőrizd, hogy a referencia-notebookok és a deklarált feladatbeállító cellák végrehajthatók-e;
  őrizd meg a szándékos feladatokat és a szűken meghatározott oktatási kivételeket
- Győződj meg róla, hogy a Vue.js-alkalmazások sikeresen lefordulnak
- Ellenőrizd, hogy működnek-e a dokumentációs hivatkozások
- Módosítás esetén teszteld a kvízalkalmazást
- Ellenőrizd, hogy a nem érintett/létrehozott fordítások változatlanok maradtak-e
- A kapcsolódó R-, adatbázis-, táblázatkezelő-, böngésző- és felhőellenőrzéseket külön végezd el;
  a nem elérhető ellenőrzéseket dokumentáld, ne állítsd azt, hogy egy sikeres helyi futtatás
  bizonyítja a teljes kurzus működését

### Közreműködési irányelvek

- Kövesd a meglévő kódstílust és mintákat
- Az összetett logikához fűzz magyarázó megjegyzéseket
- Frissítsd a kapcsolódó dokumentációt
- Ha indokolt, teszteld a módosításokat különböző leckemodulokban
- Olvasd át a CONTRIBUTING.md fájlt

## További megjegyzések

### Gyakran használt könyvtárak

- **pandas**: Adatkezelés és -elemzés
- **numpy**: Numerikus számítások
- **matplotlib**: Adatvizualizáció és ábrázolás
- **seaborn**: Statisztikai adatvizualizáció (néhány leckében)
- **scikit-learn**: Gépi tanulás (haladó leckékben)

### Adatfájlok kezelése

- Az adatfájlok a(z) `data/` mappában vagy leckespecifikus könyvtárakban találhatók
- A legtöbb jegyzetfüzet relatív elérési utakon várja az adatfájlokat
- Az elsődleges adatformátum a CSV
- Néhány lecke JSON-t használ a nem relációs adatok bemutatására

### Többnyelvű támogatás

- Több mint 40 nyelvű fordítás, a tárolóban található Co-op Translator útmutatójával
- A Co-op Translator YAML-fájlja sablonként szolgál/hivatkozásként a(z)
  `.github/PULL_REQUEST_TEMPLATE/`; nem ebből a könyvtárból fut
- A fordítások a(z) `translations/` mappában találhatók, nyelvi kódokkal
- A kvízek fordításai a(z) `quiz-app/src/assets/translations/`

### Fejlesztői környezetek lehetőségei

1. **Helyi fejlesztés**: A Python, a Jupyter és a Node.js helyi telepítése
2. **GitHub Codespaces**: Böngészőben futó fejlesztés a kurzus kifejezetten ehhez készült beállításaival
3. **Egyéni konténerek**: Közreműködők által kezelt környezetek; nincs hozzájuk mellékelt Dev Container-konfiguráció
4. **Egyéb jegyzetfüzet-futtató platformok**: Választható környezetek, amelyekhez külön függőségi és futtatási ellenőrzések szükségesek

### A leckék tartalmára vonatkozó irányelvek

- Minden lecke önálló, de az előző fogalmakra épít
- A leckék előtti kvízek felmérik az előzetes tudást
- A leckék utáni kvízek megerősítik a tanultakat
- A feladatok gyakorlati tapasztalatot nyújtanak
- A sketchnote-ok vizuális összefoglalókat nyújtanak

### Gyakori problémák elhárítása

**Jupyter-kernelproblémák:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Sikertelen npm-telepítések:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importálási hibák a jegyzetfüzetekben:**

- Ellenőrizd, hogy minden szükséges könyvtár telepítve van-e
- A helyi kurzusprofilhoz Python 3.12-t vagy 3.13-at használj; az Azure ML külön függőségi profillal rendelkezik
- Ellenőrizd, hogy aktiválva van-e a virtuális környezet

**A Docsify nem töltődik be:**

- Ellenőrizd, hogy a tároló gyökérkönyvtárából fut-e a kiszolgáló
- Ellenőrizd, hogy a(z) `index.html` létezik
- Ellenőrizd a megfelelő hálózati hozzáférést (3000-es porton)

### Teljesítménnyel kapcsolatos megfontolások

- A nagy adathalmazok betöltése időt vehet igénybe a jegyzetfüzetekben
- Az összetett ábrák megjelenítése lassú lehet
- A Vue.js fejlesztői kiszolgálója gyors iterációt lehetővé tevő automatikus újratöltést biztosít
- Az éles buildek optimalizáltak és minifikáltak

### Biztonsági megjegyzések

- Ne tölts fel érzékeny adatokat vagy hitelesítő adatokat a tárolóba
- Részesítsd előnyben a dokumentált, kulcs nélküli Azure-hitelesítési eljárást. Ne helyezz el
  fiókazonosítókat, hitelesítő adatokat, privát csomagforrásokat vagy kapcsolati
  karakterláncokat példákban, képernyőképeken, jegyzetfüzet-kimenetekben vagy nyilvános jelentésekben.
- Az Azure-hoz kapcsolódó leckékhez szükség lehet Azure-fiók hitelesítő adataira
- A biztonsági javítások érdekében tartsd naprakészen a függőségeket

## Közreműködés a fordításokban

- Kövesd a karbantartók fordítási folyamatát; angol nyelvű frissítés részeként ne aktiváld és ne módosítsd
  a fordításautomatizálást
- A fordítások pontosságát javító kézi korrekciókat szívesen fogadunk
- Kövesd a meglévő fordítási mappastruktúrát
- Frissítsd a kvízek hivatkozásait úgy, hogy tartalmazzák a nyelvi paramétert: `?loc=fr`
- Ellenőrizd, hogy a lefordított leckék megfelelően jelennek-e meg

## Kapcsolódó források

- Fő tanterv: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Diákportál: https://learn.microsoft.com/training/student-hub/
- Külön Discord-csatorna: https://aka.ms/foundry/discord
- Egyéb Microsoft-tantervek: ML for Beginners, AI for Beginners, Web Dev for Beginners

## A projekt karbantartása

- Rendszeres frissítések a tartalom naprakészen tartásához
- A közösségi közreműködéseket szívesen fogadjuk
- A hibajegyeket a GitHubon követjük
- A PR-eket a tanterv karbantartói ellenőrzik
- Havi tartalomellenőrzések és frissítések

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->