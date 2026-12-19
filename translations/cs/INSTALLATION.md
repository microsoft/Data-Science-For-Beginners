# Průvodce instalací

Tento průvodce vám pomůže nastavit prostředí pro práci s učebním plánem Data Science for Beginners.

## Obsah

- [Předpoklady](#prerequisites)
- [Možnosti rychlého spuštění](#quick-start-options)
- [Místní instalace](#local-installation)
- [Ověření instalace](#verify-your-installation)

## Předpoklady

Než začnete, měli byste mít:

- Základní znalost příkazového řádku/terminálu
- Účet GitHub (zdarma)
- Stabilní připojení k internetu pro úvodní nastavení

## Možnosti rychlého spuštění

### Možnost 1: GitHub Codespaces

GitHub Codespaces poskytuje vývojový počítač ve vašem prohlížeči. Toto úložiště neobsahuje vlastní konfiguraci Dev Containeru, takže otevření Codespace **nenainstaluje** závislosti kurzu.

1. Přejděte do [úložiště](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klikněte na rozevírací nabídku **Code** Klikněte na kartu
3. Vyberte kartu **Codespaces** Vyberte kartu
4. Klikněte na **Create codespace on main**
5. Počkejte, než se prostředí inicializuje, a potom v jeho terminálu postupujte podle kroků 3–5 níže.

Zkontrolujte limit Codespaces svého účtu a po dokončení Codespace zastavte. Vývoj v prohlížeči je pohodlný, ale výpočetní prostředky nad rámec vašeho limitu mohou být zpoplatněny.

### Možnost 2: Místní vývoj

Pokud chcete pracovat na vlastním počítači, postupujte podle podrobných pokynů níže.

## Místní instalace

### Krok 1: Nainstalujte Git

Git je potřeba ke klonování úložiště a sledování změn.

**Windows:**

- Stáhněte si instalační program z [git-scm.com](https://git-scm.com/download/win)
- Spusťte instalační program s výchozím nastavením

**macOS:**

- Nainstalujte pomocí Homebrew: `brew install git`
- Nebo stáhněte z [git-scm.com](https://git-scm.com/download/mac)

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

### Krok 2: Naklonujte úložiště

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Krok 3: Nainstalujte Python a Jupyter

Reprodukovatelným výukovým základem je **CPython 3.13.5**. Profil závislostí kurzu
podporuje také Python 3.12 a aktuální opravná vydání Pythonu 3.13;
CI je kontroluje společně s přesně stanoveným základem v Linuxu a Windows.

**Bezpečnostní upozornění:** 3.13.5 je starší opravné vydání, nikoli nejnovější bezpečnostní
vydání. Nesnižujte verzi stávajícího udržovaného prostředí jen proto, abyste mohli postupovat podle
lekcí. Pro novou běžnou práci upřednostněte aktuální podporovanou opravnou verzi 3.13; při reprodukci přesně tohoto výukového základu použijte
izolované prostředí 3.13.5.
Stránka vydání [verze 3.13.5](https://www.python.org/downloads/release/python-3135/)
obsahuje oficiální instalační programy.

Nekombinujte závislosti kurzu se starým globálním prostředím Pythonu.
Lekce Azure Machine Learning mají samostatné prostředí a seznam
požadovaných oprávnění v [lekci 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Stáhněte si podporovaný instalační program Pythonu 3.13 z [python.org](https://www.python.org/downloads/), nebo použijte výše odkazované přesné základní vydání.
2. Během instalace zaškrtněte možnost „Add Python to PATH“
3. Ověřte instalaci:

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

Pokud je mimo podporovaný rozsah 3.12/až 3.13, nainstalujte podporovaný interpret
podle pokynů pro vaši distribuci nebo pomocí schváleného správce verzí.
Nenahrazujte vlastní Python operačního systému. V systémech macOS/a Linux použijte příkaz
ověřeného interpretu (například `python3.13`) místo `python`
při vytváření níže uvedeného virtuálního prostředí.

### Krok 4: Nastavte prostředí Pythonu

Doporučujeme používat virtuální prostředí, abyste měli závislosti oddělené.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Příkazový řádek:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Pokud vaše organizace omezuje aktivaci v PowerShellu, neměňte jeho zásady: v následujících příkazech použijte `.\venv\Scripts\python.exe` místo `python` .

### Krok 5: Nainstalujte balíčky Pythonu

Nainstalujte kontrolovaný profil závislostí do virtuálního prostředí:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` uvádí přímé závislosti; `requirements.txt` zaznamenává vyřešené verze. Konfiguraci balíčků vaší organizace ponechte mimo toto úložiště. Nekopírujte tokeny ani adresy soukromých registrů do souborů projektu. Lekce R vyžadují samostatnou instalaci R a balíčky uvedené v jejich [průvodci nastavením](3-Data-Visualization/R/README.md); instalací balíčků Pythonu se R nenainstaluje.

### Krok 6: Nainstalujte Node.js a npm (pro aplikaci Quiz App)

Použijte **Node.js 22.24 nebo novější podporovanou verzi LTS, která splňuje požadavky jednotlivých aplikací `engines` verzi**, společně s npm. Node je potřeba pro kvíz, webový projekt vizualizace a export do PDF, nikoli pro úvodní skripty Pythonu.

**Windows/macOS:**

- Stáhněte z [nodejs.org](https://nodejs.org/) (doporučuje se verze LTS)
- Spusťte instalační program

**Linux:**
Postupujte podle [oficiálních pokynů k instalaci Node.js](https://nodejs.org/en/download)
pro vaši distribuci nebo použijte schváleného správce verzí. Ověřte, že vybraná
verze splňuje `engines` požadavky projektu; výchozí balíček distribuce
může být starší. Nepředávejte neověřený stažený soubor přímo privilegovanému shellu.

```bash
# Verify installation
node --version
npm --version
```

### Krok 7: Nainstalujte závislosti aplikace Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Krok 8: Nainstalujte Docsify (Volitelné)

Chcete-li dokumentaci zobrazit lokálně:

```bash
npm install -g docsify-cli
```

Místní hostování není totéž co provoz offline: prostředky CDN Docsify, videa, externí odkazy a cloudové služby stále vyžadují přístup k síti.

## Ověření instalace

### Otestujte Python a Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

V prohlížeči by se mělo otevřít rozhraní Jupyter. Otevřete soubor `.ipynb` lekce a vyberte jádro Pythonu z virtuálního prostředí. Před spuštěním **Run All**. postupujte podle pokynů lekce týkajících se pracovního adresáře: mnoho notebooků načítá data relativně ke svému vlastnímu adresáři.

V kořenovém adresáři úložiště ověřte úvodní příklady:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Informace o [VALIDATION.md](VALIDATION.md) pro anglický notebook a rozsah ověřování R, webových a cloudových částí. Úspěšná místní kontrola neověřuje placené operace Azure.

### Otestujte kvízovou aplikaci

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Otevřete adresu vypsanou nástrojem Vite, obvykle `http://localhost:5173`. Pokud je tento port obsazený, Vite může vybrat jiný port.

### Otestujte dokumentační server

```bash
# From the root directory of the repository
docsify serve
```

Dokumentace by měla být dostupná na adrese `http://localhost:3000`.

## Použití VS Code

Nainstalujte rozšíření Python a Jupyter pro VS Code, otevřete úložiště a vyberte interpret uvnitř `venv`. Můžete použít stejné příkazy jako při výše uvedené místní instalaci.

V úložišti není zahrnuta konfigurace `.devcontainer` . Pokud se rozhodnete ji vytvořit, nainstalujte stejný profil závislostí a před sdílením se třídou jej ověřte; samotná volba „Reopen in Container“ není úplným nastavením kurzu.

## Další kroky

- Projděte si soubor [README.md](README.md) s přehledem učebního plánu
- Přečtěte si [USAGE.md](USAGE.md) s běžnými pracovními postupy a příklady
- Podívejte se do [TROUBLESHOOTING.md](TROUBLESHOOTING.md) pokud narazíte na problémy
- Projděte si [CONTRIBUTING.md](CONTRIBUTING.md) pokud chcete přispět

## Potřebujete pomoc?

Pokud narazíte na problémy:

1. Podívejte se do průvodce [TROUBLESHOOTING.md](TROUBLESHOOTING.md) s řešením potíží
2. Vyhledejte existující [problémy na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Připojte se k naší komunitě [na Discordu](https://aka.ms/ds4beginners/discord)
4. Vytvořte nový problém s podrobnými informacemi o potížích, na které jste narazili

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->