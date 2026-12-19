# Telepítési útmutató

Ez az útmutató segít beállítani a környezetet, hogy dolgozhass az Adattudomány kezdőknek tananyaggal.

## Tartalomjegyzék

- [Előfeltételek](#prerequisites)
- [Gyors kezdési lehetőségek](#quick-start-options)
- [Helyi telepítés](#local-installation)
- [A telepítés ellenőrzése](#verify-your-installation)

## Előfeltételek

A kezdés előtt rendelkezz a következőkkel:

- Alapszintű jártasság a parancssor használatában/terminál
- GitHub-fiók (ingyenes)
- Stabil internetkapcsolat a kezdeti beállításhoz

## Gyors kezdési lehetőségek

### 1. lehetőség: GitHub Codespaces

A GitHub Codespaces böngészőben használható fejlesztői gépet biztosít. Ez a repository nem biztosít egyéni Dev Container-konfigurációt, ezért egy Codespace megnyitása **nem** telepíti a kurzus függőségeit.

1. Navigálj a [repositoryhoz](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kattints a **Code** legördülő menüre
3. Válaszd ki a **Codespaces** lapot
4. Kattints a **Create codespace on main lehetőségre**
5. Várd meg, amíg a környezet inicializálódik, majd kövesd az alábbi 3–5. lépést a termináljában.

Ellenőrizd a fiókod Codespaces-használati keretét, és ha végeztél, állítsd le a Codespace-t. A böngészőalapú fejlesztés kényelmes, de a kereten felüli számítási kapacitás használata díjköteles lehet.

### 2. lehetőség: helyi fejlesztés

Ha a saját számítógépeden szeretnél dolgozni, kövesd az alábbi részletes utasításokat.

## Helyi telepítés

### 1. lépés: A Git telepítése

A Git szükséges a repository klónozásához és a módosításaid követéséhez.

**Windows:**

- Töltsd le innen: [git-scm.com](https://git-scm.com/download/win)
- Futtasd a telepítőt az alapértelmezett beállításokkal

**macOS:**

- Telepítsd a Homebrew segítségével: `brew install git`
- Vagy töltsd le innen: [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### 2. lépés: A repository klónozása

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3. lépés: A Python és a Jupyter telepítése

A reprodukálható oktatási alapverzió a következő: **CPython 3.13.5**. A kurzus függőségi
profilja a Python 3.12-t és a Python 3.13 aktuális karbantartási kiadásait is támogatja;
a CI ezeket a pontos alapverzió mellett Linuxon és Windowson is ellenőrzi.

**Biztonsági megjegyzés:** A 3.13.5 egy régebbi hibajavító kiadás, nem a legújabb biztonsági
kiadás. Ne válts vissza egy már karbantartott környezet régebbi verziójára csak azért, hogy kövesd a
leckéket. Új, mindennapi munkához inkább a jelenleg támogatott 3.13-as verzió egy friss hibajavító kiadását használd; a pontos oktatási alapverzió reprodukálásához használj
elkülönített 3.13.5-ös környezetet.
A [3.13.5-ös kiadás oldala](https://www.python.org/downloads/release/python-3135/)
tartalmazza a hivatalos telepítőket.

Ne keverd össze a kurzus függőségeit egy régi, globális Python-környezettel.
Az Azure Machine Learning leckékhez külön környezet és jogosultság-
ellenőrzőlista tartozik a [19. leckében](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Tölts le egy támogatott Python 3.13-telepítőt innen: [python.org](https://www.python.org/downloads/), vagy használd a fent hivatkozott pontos alapverziót.
2. A telepítés során jelöld be az „Add Python to PATH” lehetőséget.
3. A telepítés ellenőrzése:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Ha a verzió kívül esik a támogatott 3.12-es/–3.13-as tartományon, telepíts egy támogatott értelmezőt
a disztribúciód útmutatóját vagy egy jóváhagyott verziókezelőt követve.
Ne cseréld le az operációs rendszer saját Python-verzióját. macOS vagy/Linux esetén az
ellenőrzött értelmező parancsát használd (például `python3.13`) helyett `python`
az alábbi virtuális környezet létrehozásához.

### 4. lépés: A Python-környezet beállítása

Javasoljuk, hogy virtuális környezetet használj a függőségek elkülönítésére.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Parancssor:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Ha a szervezeted korlátozza a PowerShell aktiválását, ne módosítsd a házirendet: használd a `.\venv\Scripts\python.exe` helyett `python` a következő parancsokban.

### 5. lépés: A Python-csomagok telepítése

Telepítsd az ellenőrzött függőségi profilt a virtuális környezetedbe:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` felsorolja a közvetlen függőségeket; `requirements.txt` rögzíti a feloldott verziókat. A szervezeted csomagkonfigurációját tartsd ezen a repositoryn kívül. Ne másolj tokeneket vagy privát csomagtárolók címét a projektfájlokba. Az R-leckékhez külön R-telepítés és az abban felsorolt csomagok szükségesek: [telepítési útmutató](3-Data-Visualization/R/README.md); a Python-csomagok telepítése nem telepíti az R-t.

### 6. lépés: A Node.js és az npm telepítése (a Quiz Apphoz)

Használj **Node.js 22.24-et vagy egy támogatott, újabb LTS-verziót, amely megfelel az egyes alkalmazások `engines` követelményeinek**, az npm-mel együtt. A Node-ra a kvízhez, a vizualizációs webes projekthez és a PDF-exportáláshoz van szükség, a bevezető Python-szkriptekhez nincs.

**Windows/macOS:**

- Töltsd le innen: [nodejs.org](https://nodejs.org/) (Az LTS-verzió ajánlott)
- Futtasd a telepítőt

**Linux:**
Kövesd a [hivatalos Node.js-telepítési útmutatót](https://nodejs.org/en/download)
a disztribúciódhoz, vagy használj jóváhagyott verziókezelőt. Ellenőrizd, hogy a kiválasztott
verzió megfelel-e a projekt `engines` követelményének; a disztribúció alapértelmezett
csomagja régebbi lehet. Ne továbbíts felülvizsgálat nélküli letöltést emelt jogosultságú parancsértelmezőnek.

```bash
# Verify installation
node --version
npm --version
```

### 7. lépés: A Quiz App függőségeinek telepítése

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8. lépés: A Docsify telepítése (Nem kötelező)

A dokumentáció helyi kiszolgálásához:

```bash
npm install -g docsify-cli
```

A helyi tárhely nem ugyanaz, mint az offline működés: a Docsify CDN-erőforrásaihoz, a videókhoz, a külső hivatkozásokhoz és a felhőszolgáltatásokhoz továbbra is internetkapcsolat szükséges.

## A telepítés ellenőrzése

### A Python és a Jupyter tesztelése

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

A böngészőben meg kell jelennie a Jupyter felületének. Nyisd meg egy lecke `.ipynb` fájlját, és válaszd ki a virtuális környezet Python-kernelét. Az „Összes futtatása” előtt indítsd újra a kernelt. **Az összes futtatása**. Kövesd a lecke munkakönyvtárra vonatkozó útmutatását: sok jegyzetfüzet a saját könyvtárához viszonyított útvonalon tölti be az adatokat.

A bevezető példák ellenőrzéséhez futtasd a repository gyökérkönyvtárából:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Lásd a [VALIDATION.md](VALIDATION.md) fájlt az angol nyelvű jegyzetfüzetek, az R, a webes és a felhőalapú ellenőrzések határairól. A sikeres helyi ellenőrzés nem igazolja a díjköteles Azure-műveletek működését.

### A kvízalkalmazás tesztelése

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Nyisd meg a Vite által megadott címet, amely általában `http://localhost:5173`. Ha az a port foglalt, a Vite másikat választhat.

### A dokumentációs kiszolgáló tesztelése

```bash
# From the root directory of the repository
docsify serve
```

A dokumentációnak itt kell elérhetőnek lennie: `http://localhost:3000`.

## A VS Code használata

Telepítsd a VS Code Python- és Jupyter-bővítményét, nyisd meg a repositoryt, és válaszd ki a következőn belüli értelmezőt: `venv`. Ugyanazokat a parancsokat használhatod, mint a fenti helyi telepítésnél.

Nincs a repositoryban ellenőrzött `.devcontainer` konfiguráció. Ha úgy döntesz, hogy létrehozol egyet, telepítsd ugyanazt a függőségi profilt, és megosztás előtt ellenőrizd; a „Reopen in Container” önmagában nem jelent teljes kurzusbeállítást.

## Következő lépések

- Ismerkedj meg a tananyag áttekintésével a [README.md](README.md) fájlban
- Olvasd el a [USAGE.md](USAGE.md) fájlt a gyakori munkafolyamatokért és példákért
- Nézd meg a [TROUBLESHOOTING.md](TROUBLESHOOTING.md) fájlt, ha problémába ütközöl
- Tekintsd át a [CONTRIBUTING.md](CONTRIBUTING.md) fájlt, ha közreműködnél

## Segítségkérés

Ha problémába ütközöl:

1. Nézd meg a [TROUBLESHOOTING.md](TROUBLESHOOTING.md) útmutatót
2. Keress a meglévő [GitHub-issue-k között](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Csatlakozz a [Discord-közösségünkhöz](https://aka.ms/ds4beginners/discord)
4. Hozz létre új issue-t a problémád részletes leírásával

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->