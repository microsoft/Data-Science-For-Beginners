# Sprievodca inštaláciou

Táto príručka vám pomôže nastaviť prostredie na prácu s učebnými materiálmi Data Science for Beginners.

## Obsah

- [Predpoklady](#prerequisites)
- [Možnosti rýchleho začiatku](#quick-start-options)
- [Lokálna inštalácia](#local-installation)
- [Overenie inštalácie](#verify-your-installation)

## Predpoklady

Pred začiatkom by ste mali mať:

- Základnú znalosť príkazového riadka/terminálu
- Účet GitHub (bezplatný)
- Stabilné internetové pripojenie na úvodné nastavenie

## Možnosti rýchleho začiatku

### Možnosť 1: GitHub Codespaces

GitHub Codespaces poskytuje vývojové prostredie v prehliadači. Toto úložisko neobsahuje vlastnú konfiguráciu Dev Container, takže otvorenie Codespace samo osebe **nenainštaluje** závislosti kurzu.

1. Prejdite do [úložiska](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknite na rozbaľovaciu ponuku **Code** rozbaľovaciu ponuku
3. Vyberte kartu **Codespaces** kartu
4. Kliknite na **Create codespace on main**
5. Počkajte, kým sa prostredie inicializuje, a potom v jeho termináli postupujte podľa krokov 3 – 5 nižšie.

Skontrolujte limit Codespaces svojho účtu a po skončení Codespace zastavte. Vývoj v prehliadači je pohodlný, no výpočtové zdroje nad rámec vášho limitu môžu byť spoplatnené.

### Možnosť 2: Lokálny vývoj

Ak chcete pracovať na vlastnom počítači, postupujte podľa podrobných pokynov nižšie.

## Lokálna inštalácia

### Krok 1: Nainštalujte Git

Git je potrebný na klonovanie úložiska a sledovanie zmien.

**Windows:**

- Stiahnite si ho zo stránky [git-scm.com](https://git-scm.com/download/win)
- Spustite inštalátor s predvolenými nastaveniami

**macOS:**

- Nainštalujte pomocou Homebrew: `brew install git`
- Alebo si ho stiahnite zo stránky [git-scm.com](https://git-scm.com/download/mac)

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

### Krok 2: Naklonujte úložisko

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Krok 3: Nainštalujte Python a Jupyter

Základná verzia prostredia na reprodukovateľnú výučbu je **CPython 3.13.5**. Profil závislostí kurzu
podporuje aj Python 3.12 a aktuálne údržbové vydania Pythonu 3.13;
CI ich kontroluje spolu s presnou základnou verziou v systémoch Linux a Windows.

**Bezpečnostná poznámka:** 3.13.5 je staršie opravné vydanie, nie najnovšie bezpečnostné
vydanie. Nevracajte existujúce udržiavané prostredie na staršiu verziu len preto, aby ste postupovali podľa
lekcií. Pri novej bežnej práci uprednostnite aktuálne podporované opravné vydanie 3.13; na reprodukciu presne tejto základnej verzie pre výučbu použite
izolované prostredie 3.13.5.
Na stránke vydania [3.13.5](https://www.python.org/downloads/release/python-3135/)
nájdete oficiálne inštalátory.

Nekombinujte závislosti kurzu so starým globálnym prostredím Pythonu.
Lekcie Azure Machine Learning majú samostatné prostredie a kontrolný zoznam oprávnení
v [lekcii 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Stiahnite si podporovaný inštalátor Pythonu 3.13 zo stránky [python.org](https://www.python.org/downloads/)alebo použite presnú základnú verziu vydania uvedenú v odkaze vyššie.
2. Počas inštalácie začiarknite políčko „Add Python to PATH“
3. Overte inštaláciu:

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

Ak je mimo podporovaného rozsahu 3.12/– 3.13, nainštalujte podporovaný interpret
podľa pokynov svojej distribúcie alebo pomocou schváleného správcu verzií.
Nenahrádzajte vlastný Python operačného systému. V systémoch macOS/a Linux použite príkaz overeného
interpreta (napríklad `python3.13`) namiesto `python`
na vytvorenie nižšie uvedeného virtuálneho prostredia.

### Krok 4: Nastavte prostredie Pythonu

Odporúčame používať virtuálne prostredie, aby boli závislosti izolované.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Príkazový riadok:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Ak vaša organizácia obmedzuje aktiváciu prostredia v PowerShelli, nemeňte jeho politiku; v nasledujúcich príkazoch použite `.\venv\Scripts\python.exe` namiesto `python` .

### Krok 5: Nainštalujte balíky Pythonu

Nainštalujte profil závislostí uložený v úložisku do virtuálneho prostredia:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` uvádza priame závislosti; `requirements.txt` zaznamenáva vyriešené verzie. Konfiguráciu balíkov vašej organizácie uchovávajte mimo tohto úložiska. Nekopírujte tokeny ani adresy súkromných registrov do súborov projektu. Lekcie R vyžadujú samostatnú inštaláciu R a balíky uvedené v ich [sprievodcovi nastavením](3-Data-Visualization/R/README.md); inštaláciou balíkov Pythonu sa R nenainštaluje.

### Krok 6: Nainštalujte Node.js a npm (pre aplikáciu Quiz App)

Použite **Node.js 22.24 alebo novšiu podporovanú verziu LTS, ktorá spĺňa požiadavky každej aplikácie `engines` požiadavky**, spolu s npm. Node je potrebný pre kvíz, webový projekt vizualizácie a export do PDF, nie pre úvodné skripty Pythonu.

**Windows/macOS:**

- Stiahnite si ho zo stránky [nodejs.org](https://nodejs.org/) (Odporúča sa verzia LTS)
- Spustite inštalátor

**Linux:**
Postupujte podľa [oficiálnych pokynov na inštaláciu Node.js](https://nodejs.org/en/download)
pre svoju distribúciu alebo použite schváleného správcu verzií. Skontrolujte, či vybratá
verzia spĺňa požiadavky projektu `engines` ; predvolený balík distribúcie
môže byť starší. Nesmerujte neoverené stiahnuté súbory priamo do privilegovaného shellu.

```bash
# Verify installation
node --version
npm --version
```

### Krok 7: Nainštalujte závislosti aplikácie Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Krok 8: Nainštalujte Docsify (Voliteľné)

Ak chcete zobrazovať dokumentáciu lokálne:

```bash
npm install -g docsify-cli
```

Lokálne hostovanie nie je to isté ako fungovanie offline: prostriedky CDN služby Docsify, videá, externé odkazy a cloudové služby stále vyžadujú prístup k sieti.

## Overenie inštalácie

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

V prehliadači by sa malo otvoriť rozhranie Jupyter. Otvorte súbor lekcie `.ipynb` a vyberte jadro Pythonu z virtuálneho prostredia. Pred spustením **Run All**. postupujte podľa pokynov lekcie týkajúcich sa pracovného priečinka: mnohé zápisníky načítavajú údaje vzhľadom na svoj vlastný priečinok.

V koreňovom priečinku úložiska overte úvodné príklady:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Pozrite si [VALIDATION.md](VALIDATION.md) kde nájdete informácie o rozsahu overovania anglického zápisníka, R, webu a cloudu. Úspešná lokálna kontrola neoveruje spoplatnené operácie Azure.

### Otestujte kvízovú aplikáciu

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Otvorte adresu vypísanú nástrojom Vite, zvyčajne `http://localhost:5173`. Ak je tento port obsadený, Vite môže vybrať iný.

### Otestujte server dokumentácie

```bash
# From the root directory of the repository
docsify serve
```

Dokumentácia by mala byť dostupná na adrese `http://localhost:3000`.

## Používanie VS Code

Nainštalujte rozšírenia Python a Jupyter pre VS Code, otvorte úložisko a vyberte interpret z prostredia `venv`. Môžete použiť rovnaké príkazy ako pri vyššie uvedenej lokálnej inštalácii.

V úložisku nie je uložená konfigurácia `.devcontainer` . Ak sa rozhodnete nejakú vytvoriť, nainštalujte rovnaký profil závislostí a pred zdieľaním so študentmi ho overte; samotná možnosť „Reopen in Container“ nie je úplným nastavením kurzu.

## Ďalšie kroky

- Preskúmajte súbor [README.md](README.md) kde nájdete prehľad učebných materiálov
- Prečítajte si [USAGE.md](USAGE.md) kde nájdete bežné pracovné postupy a príklady
- Ak narazíte na problémy, pozrite si [TROUBLESHOOTING.md](TROUBLESHOOTING.md) v ktorom nájdete riešenia
- Pozrite si [CONTRIBUTING.md](CONTRIBUTING.md) ak chcete prispieť

## Ako získať pomoc

Ak narazíte na problémy:

1. Pozrite si príručku [TROUBLESHOOTING.md](TROUBLESHOOTING.md) na riešenie problémov
2. Vyhľadajte existujúce [hlásenia na GitHube](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Pridajte sa k našej komunite na [Discorde](https://aka.ms/ds4beginners/discord)
4. Vytvorte nové hlásenie s podrobnými informáciami o svojom probléme

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->