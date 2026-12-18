# Hozzájárulás a Data Science for Beginners projekthez

Köszönjük, hogy érdeklődsz a Data Science for Beginners tananyaghoz való hozzájárulás iránt! Örömmel fogadjuk a közösség hozzájárulásait.

## Tartalomjegyzék

- [Magatartási kódex](#code-of-conduct)
- [Hogyan járulhatok hozzá?](#how-can-i-contribute)
- [Első lépések](#getting-started)
- [Hozzájárulási irányelvek](#contribution-guidelines)
- [A pull request folyamata](#pull-request-process)
- [Stílusirányelvek](#style-guidelines)
- [Közreműködői licencszerződés](#contributor-license-agreement)

## Magatartási kódex

A projekt elfogadta a [Microsoft nyílt forráskódú projektekre vonatkozó magatartási kódexét](https://opensource.microsoft.com/codeofconduct/).
További információért tekintsd meg a [Magatartási kódex GYIK-et](https://opensource.microsoft.com/codeofconduct/faq/)
vagy vedd fel a kapcsolatot a következő címen: [opencode@microsoft.com](mailto:opencode@microsoft.com) ha további kérdésed vagy észrevételed van.

## Hogyan járulhatok hozzá?

### Hibák bejelentése

A tananyaggal vagy a beállítással kapcsolatos kérdéseidet tedd fel a
[erre kijelölt Discord-csatornán](https://aka.ms/foundry/discord).
Ha reprodukálható leckével vagy példával kapcsolatos hibát találtál, nézd meg a meglévő
[hibajegyeket](https://github.com/microsoft/Data-Science-For-Beginners/issues) az ismétlődések elkerülése érdekében.
Ha nem vagy biztos benne, hogy hibáról van-e szó, kérdezz a Discordon, és oszd meg, mivel próbálkoztál.
Hibajelentés készítésekor adj meg minél több részletet:

- **Adj egyértelmű, leíró címet**
- **Írd le pontosan a probléma reprodukálásának lépéseit**
- **Adj meg konkrét példákat** (kódrészleteket, képernyőképeket)
- **Írd le a tapasztalt viselkedést, és hogy mit vártál**
- **Add meg a környezeted adatait** (operációs rendszer, Python-verzió, böngésző)

Ne szerepeltess hitelesítő adatokat vagy személyes adatokat a jelentésekben és a képernyőképeken. A feltételezett
biztonsági réseket bizalmasan jelentsd a következőben leírtak szerint: [SECURITY.md](SECURITY.md).

### Fejlesztési javaslatok

Örömmel fogadjuk a fejlesztési javaslatokat! Javaslat benyújtásakor:

- **Adj egyértelmű, leíró címet**
- **Írd le részletesen a javasolt fejlesztést**
- **Magyarázd el, miért lenne hasznos ez a fejlesztés**
- **Ha releváns, sorolj fel hasonló funkciókat más projektekből**

### Hozzájárulás a dokumentációhoz

Mindig örömmel fogadjuk a dokumentáció fejlesztését:

- **Javítsd ki az elírásokat és a nyelvtani hibákat**
- **Tedd érthetőbbé a magyarázatokat**
- **Pótold a hiányzó dokumentációt**
- **Frissítsd az elavult információkat**
- **Adj hozzá példákat vagy felhasználási eseteket**

### Kódhozzájárulások

Örömmel fogadjuk a kódhoz való hozzájárulásokat, például:

- **Új leckék vagy gyakorlatok**
- **Hibajavítások**
- **A meglévő jegyzetfüzetek fejlesztése**
- **Új adatkészletek vagy példák**
- **A kvízalkalmazás fejlesztései**

## Első lépések

### Előfeltételek

Hozzájárulás előtt győződj meg arról, hogy rendelkezel a következőkkel:

1. GitHub-fiók
2. A rendszeredre telepített Git
3. Python 3.12 vagy 3.13, valamint a gyökérszintű `requirements.txt` környezet a Python-leckék helyi futtatásához
4. Node.js és npm (a kvízalkalmazáshoz való hozzájáruláshoz)
5. A tananyag felépítésének ismerete

Lásd a [INSTALLATION.md](INSTALLATION.md) fájlt a részletes telepítési útmutatóért.

### Fork létrehozása és klónozása

1. **Forkold a tárolót** a GitHubon
2. **Klónozd a forkodat** helyi gépre:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Add hozzá az upstream távoli tárolót**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Ág létrehozása

Hozz létre egy új ágat a munkádhoz:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Ágelnevezési konvenciók:

- `feature/` - Új funkciók vagy leckék
- `fix/` - Hibajavítások
- `docs/` - Dokumentációs módosítások
- `refactor/` - Kód átszervezése

## Hozzájárulási irányelvek

### Lecketartalom

Leckék beküldésekor vagy meglévők módosításakor:

1. **Kövesd a meglévő felépítést**:
   - README.md a lecke tartalmával
   - Jupyter-jegyzetfüzet gyakorlatokkal
   - Feladat (ha van ilyen)
   - Hivatkozás az előzetes és utólagos kvízekre

2. **Térj ki a következőkre**:
   - Egyértelmű tanulási célok
   - Lépésről lépésre haladó magyarázatok
   - Megjegyzésekkel ellátott kódpéldák
   - Gyakorlófeladatok
   - Hivatkozások további forrásokra

3. **Gondoskodj a hozzáférhetőségről**:
   - Használj világos, egyszerű nyelvezetet
   - Adj alternatív szöveget a képekhez
   - Fűzz megjegyzéseket a kódhoz
   - Vedd figyelembe a különböző tanulási stílusokat

### Jupyter-jegyzetfüzetek

1. **Töröld az összes kimenetet** a véglegesítés előtt:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Használj Markdown-cellákat** magyarázatokkal

3. **Használj következetes formázást**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Teszteld a jegyzetfüzetedet** beküldés előtt teljes egészében

### Python-kód

Kövesd a [PEP 8](https://www.python.org/dev/peps/pep-0008/) stílusirányelveit:

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Hozzájárulás a kvízalkalmazáshoz

A kvízalkalmazás módosításakor:

1. **Teszteld helyben**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Futtasd a lintert**:
   ```bash
   npm run lint
   ```

3. **Gondoskodj a sikeres buildről**:
   ```bash
   npm run build
   ```

4. **Kövesd a Vue.js stílusútmutatóját** és a meglévő mintákat

### Fordítások

Fordítások hozzáadásakor vagy frissítésekor:

1. Kövesd a következő mappában található felépítést: `translations/` mappa
2. Használd a nyelvkódot mappanévként (például: `fr` francia nyelv esetén)
3. Tartsd meg az angol verzióval azonos fájlstruktúrát
4. Frissítsd a kvízhivatkozásokat a nyelvi paraméter hozzáadásával: `?loc=fr`
5. Teszteld az összes hivatkozást és a formázást

## A pull request folyamata

### Beküldés előtt

1. **Frissítsd az ágadat** a legújabb módosításokkal:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Teszteld a módosításaidat**:
   - Futtasd az összes módosított jegyzetfüzetet
   - Ha módosítottad a kvízalkalmazást, teszteld azt
   - Ellenőrizd, hogy minden hivatkozás működik-e
   - Ellenőrizd a helyesírási és nyelvtani hibákat

3. **Véglegesítsd a módosításaidat**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Írj egyértelmű véglegesítési üzeneteket:
   - Használj jelen időt („Funkció hozzáadása”, ne „Funkciót adtam hozzá”)
   - Használj felszólító módot („A kurzor áthelyezése ide...”, ne „A kurzor áthelyeződik ide...”)
   - Az első sort korlátozd 72 karakterre
   - Szükség esetén hivatkozz hibajegyekre és pull requestekre

4. **Pushold a módosításokat a forkodba**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Pull request létrehozása

1. Nyisd meg a [tárolót](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kattints a „Pull requests” → „New pull request” lehetőségre
3. Kattints a „compare across forks” lehetőségre
4. Válaszd ki a forkodat és az ágadat
5. Kattints a „Create pull request” lehetőségre

### A PR címének formátuma

Használj egyértelmű, leíró címeket a következő formátumban:

```text
[Component] Brief description
```

Példák:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### A PR leírása

A PR leírásában térj ki a következőkre:

- **Mi**: Milyen módosításokat végeztél?
- **Miért**: Miért van szükség ezekre a módosításokra?
- **Hogyan**: Hogyan valósítottad meg a módosításokat?
- **Tesztelés**: Hogyan tesztelted a módosításokat?
- **Képernyőképek**: Vizuális módosítások esetén mellékelj képernyőképeket
- **Kapcsolódó hibajegyek**: Hivatkozz a kapcsolódó hibajegyekre (például: „Javítja a #123")

### Felülvizsgálati folyamat

1. **Automatikus ellenőrzések** futnak majd a PR-en
2. **A karbantartók felülvizsgálják** a hozzájárulásodat
3. **Dolgozd fel a visszajelzéseket** további véglegesítésekkel
4. A jóváhagyás után egy **karbantartó egyesíti** a PR-edet

### A PR egyesítése után

1. Töröld az ágadat:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Frissítsd a forkodat:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Stílusirányelvek

### Markdown

- Használj következetes címsorszinteket
- Hagyj üres sorokat a szakaszok között
- A kódblokkoknál add meg a nyelvet:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Adj alternatív szöveget a képekhez: `![Alt text](image.png)`
- Tartsd észszerű keretek között a sorok hosszát (körülbelül 80–100 karakterre)

### Python

- Kövesd a PEP 8 stílusútmutatóját
- Használj beszédes változóneveket
- Adj docstringeket a függvényekhez
- Szükség esetén használj típusjelöléseket:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Kövesd a meglévő Vue.js 3 komponensmintákat
- Használd a megadott ESLint-konfigurációt
- Írj moduláris, újrafelhasználható komponenseket
- A bonyolult logikát lásd el megjegyzésekkel

### Fájlok rendszerezése

- Tartsd együtt az összetartozó fájlokat
- Adj leíró fájlneveket
- Kövesd a meglévő könyvtárstruktúrát
- Ne véglegesíts felesleges fájlokat (.DS_Store, .pyc, node_modules, stb.)

## Közreműködői licencszerződés

A projekt örömmel fogadja a hozzájárulásokat és a javaslatokat. A legtöbb hozzájárulás esetén el kell
fogadnod egy közreműködői licencszerződést (CLA) amelyben kijelented, hogy jogosult vagy
és ténylegesen meg is adod nekünk a hozzájárulásod felhasználásához szükséges jogokat. A részletekért látogass el ide:
https://cla.microsoft.com.

Pull request beküldésekor egy CLA-bot automatikusan megállapítja, hogy szükséges-e
CLA-t benyújtanod, és ennek megfelelően megjelöli a PR-t (például címkével vagy megjegyzéssel). Egyszerűen kövesd a bot által megadott
utasításokat. Erre csak egyszer lesz szükséged az összes, CLA-nkat használó tárolóban.

## Kérdésed van?

A tananyaggal vagy a beállítással kapcsolatos segítségért kérdezz a
[erre kijelölt Discord-csatornán](https://aka.ms/foundry/discord).
Tekintsd meg a [SUPPORT.md](SUPPORT.md) fájlt a beállítási útmutatókért és
a reprodukálható hibák bejelentésére, illetve funkciók kérésére vonatkozó utasításokért.

## Köszönjük!

Hozzájárulásaitok mindenki számára jobbá teszik ezt a tananyagot. Köszönjük, hogy időt szántál a közreműködésre.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->