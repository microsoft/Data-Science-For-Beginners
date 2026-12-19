# Gabay sa Pag-install

Tutulungan ka ng gabay na ito na i-set up ang iyong kapaligiran para makapagtrabaho sa kurikulum ng Data Science for Beginners.

## Talaan ng mga Nilalaman

- [Mga Kinakailangan](#prerequisites)
- [Mga Opsyon para sa Mabilisang Pagsisimula](#quick-start-options)
- [Lokal na Pag-install](#local-installation)
- [I-verify ang Iyong Pag-install](#verify-your-installation)

## Mga Kinakailangan

Bago ka magsimula, dapat mayroon ka ng:

- Pangunahing kaalaman sa command line/terminal
- Isang GitHub account (libre)
- Matatag na koneksyon sa internet para sa paunang pag-setup

## Mga Opsyon para sa Mabilisang Pagsisimula

### Opsyon 1: GitHub Codespaces

Nagbibigay ang GitHub Codespaces ng development machine sa browser mo. Walang custom na configuration ng Dev Container ang repositoryong ito, kaya ang pagbukas ng Codespace ay **hindi** nag-i-install ng mga dependency ng kurso.

1. Pumunta sa [repositoryo](https://github.com/microsoft/Data-Science-For-Beginners)
2. I-click ang dropdown na **Code** menu
3. Piliin ang tab na **Codespaces** tab
4. I-click ang **Create codespace on main**
5. Hintaying masimulan ang kapaligiran, pagkatapos ay sundin ang mga hakbang 3–5 sa ibaba gamit ang terminal nito.

Tingnan ang limitasyon ng Codespaces sa iyong account at ihinto ang Codespace kapag tapos ka na. Maginhawa ang development sa browser, pero maaaring may singil ang paggamit ng compute na lampas sa iyong limitasyon.

### Opsyon 2: Lokal na Pag-develop

Kung sa sarili mong computer ka magtatrabaho, sundin ang mga detalyadong tagubilin sa ibaba.

## Lokal na Pag-install

### Hakbang 1: I-install ang Git

Kailangan ang Git para i-clone ang repositoryo at subaybayan ang mga pagbabagong gagawin mo.

**Windows:**

- I-download mula sa [git-scm.com](https://git-scm.com/download/win)
- Patakbuhin ang installer gamit ang mga default na setting

**macOS:**

- I-install gamit ang Homebrew: `brew install git`
- O i-download mula sa [git-scm.com](https://git-scm.com/download/mac)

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

### Hakbang 2: I-clone ang Repositoryo

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Hakbang 3: I-install ang Python at Jupyter

Ang reproducible na batayang kapaligiran sa pagtuturo ay **CPython 3.13.5**. Sinusuportahan din ng profile ng mga dependency ng kurso
ang Python 3.12 at ang mga kasalukuyang maintenance release ng Python 3.13;
sinusuri ng CI ang mga ito kasama ng eksaktong batayang bersyon sa Linux at Windows.

**Paalala sa seguridad:** Mas lumang patch release ang 3.13.5, hindi ang pinakabagong security
release. Huwag mag-downgrade ng kasalukuyang pinananatiling kapaligiran para lang sundin ang mga
aralin. Para sa bagong pang-araw-araw na gawain, mas piliin ang kasalukuyang sinusuportahang 3.13 patch; gumamit ng
nakahiwalay na 3.13.5 environment kapag eksaktong batayang kapaligiran sa pagtuturo ang nais mong gayahin.
Nasa [pahina ng release ng 3.13.5](https://www.python.org/downloads/release/python-3135/)
ang mga opisyal na installer nito.

Huwag isama ang mga dependency ng kurso sa lumang Python environment na ginagamit ng buong sistema.
May hiwalay na environment at checklist ng pahintulot ang mga aralin tungkol sa Azure Machine Learning
sa [aralin 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Mag-download ng sinusuportahang Python 3.13 installer mula sa [python.org](https://www.python.org/downloads/), o gamitin ang eksaktong batayang release na naka-link sa itaas.
2. Habang nag-i-install, piliin ang “Add Python to PATH”
3. I-verify ang pag-install:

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

Kung wala ito sa sinusuportahang saklaw na 3.12/hanggang 3.13, mag-install ng sinusuportahang interpreter
gamit ang mga tagubilin ng iyong distribution o isang aprubadong version manager.
Huwag palitan ang Python na kasama ng operating system. Sa macOS/at Linux, gamitin ang command ng
na-verify na interpreter (halimbawa `python3.13`) sa halip na `python`
para gawin ang virtual environment sa ibaba.

### Hakbang 4: I-set Up ang Python Environment

Inirerekomendang gumamit ng virtual environment para mahiwalay ang mga dependency.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Kung nililimitahan ng organisasyon mo ang pag-activate ng PowerShell, huwag baguhin ang patakaran nito: gamitin ang `.\venv\Scripts\python.exe` sa halip na `python` sa mga susunod na command.

### Hakbang 5: I-install ang mga Python Package

I-install ang naka-check-in na profile ng mga dependency sa iyong virtual environment:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` naglilista ng mga direktang dependency; `requirements.txt` nagtatala ng mga nalutas na bersyon. Panatilihin sa labas ng repositoryong ito ang configuration ng package ng iyong organisasyon. Huwag kopyahin ang mga token o pribadong address ng registry sa mga file ng proyekto. Nangangailangan ang mga aralin sa R ng hiwalay na pag-install ng R at ng mga package na nakalista sa kanilang [gabay sa pag-setup](3-Data-Visualization/R/README.md); hindi nag-i-install ng R ang pag-install ng mga Python package.

### Hakbang 6: I-install ang Node.js at npm (Para sa Quiz App)

Gumamit ng **Node.js 22.24 o mas bagong sinusuportahang LTS na nakatutugon sa kinakailangan ng bawat app na `engines` bersyon**, kasama ng npm. Kailangan ang Node para sa quiz, web project ng visualization, at pag-export sa PDF, pero hindi para sa mga panimulang Python script.

**Windows/macOS:**

- I-download mula sa [nodejs.org](https://nodejs.org/) (Inirerekomenda ang bersyong LTS)
- Patakbuhin ang installer

**Linux:**
Sundin ang [opisyal na tagubilin sa pag-install ng Node.js](https://nodejs.org/en/download)
para sa iyong distribution o isang aprubadong version manager. Tiyaking natutugunan ng piniling
bersyon ang `engines` kinakailangan ng proyekto; maaaring mas luma ang default na
package ng isang distribution. Huwag mag-pipe ng hindi nasuring download papunta sa shell na may pribilehiyo.

```bash
# Verify installation
node --version
npm --version
```

### Hakbang 7: I-install ang mga Dependency ng Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Hakbang 8: I-install ang Docsify (Opsyonal)

Para maihatid ang dokumentasyon nang lokal:

```bash
npm install -g docsify-cli
```

Hindi katulad ng pagpapatakbo nang walang internet ang lokal na hosting: kailangan pa rin ng koneksyon sa network para sa mga CDN asset ng Docsify, video, panlabas na link, at cloud service.

## I-verify ang Iyong Pag-install

### Subukan ang Python at Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Dapat bumukas sa browser mo ang interface ng Jupyter. Buksan ang `.ipynb` file ng isang aralin at piliin ang Python kernel ng virtual environment. I-restart ang kernel bago **patakbuhin ang lahat**. Sundin ang mga tagubilin ng aralin tungkol sa working directory: maraming notebook ang naglo-load ng data batay sa sarili nilang direktoryo.

Mula sa root ng repositoryo, i-verify ang mga panimulang halimbawa:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Tingnan ang [VALIDATION.md](VALIDATION.md) para sa mga hangganan ng pag-validate ng English notebook, R, web, at cloud. Hindi pinatutunayan ng matagumpay na lokal na pagsusuri ang mga operasyong may bayad sa Azure.

### Subukan ang Quiz Application

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Buksan ang address na ipinakita ng Vite, karaniwan ay `http://localhost:5173`. Kung ginagamit na ang port na iyon, maaaring pumili ang Vite ng ibang port.

### Subukan ang Documentation Server

```bash
# From the root directory of the repository
docsify serve
```

Dapat makita ang dokumentasyon sa `http://localhost:3000`.

## Paggamit ng VS Code

I-install ang mga extension ng Python at Jupyter para sa VS Code, buksan ang repositoryo, at piliin ang interpreter sa loob ng `venv`. Magagamit mo ang parehong mga command na ginamit sa lokal na pag-install sa itaas.

Walang naka-check-in na `.devcontainer` configuration. Kung magpapasya kang gumawa nito, i-install ang parehong profile ng mga dependency at i-verify ito bago ibahagi sa klase; hindi kumpletong pag-setup ng kurso ang “Reopen in Container” lamang.

## Mga Susunod na Hakbang

- Tingnan ang [README.md](README.md) para sa pangkalahatang-ideya ng kurikulum
- Basahin ang [USAGE.md](USAGE.md) para sa mga karaniwang workflow at halimbawa
- Tingnan ang [TROUBLESHOOTING.md](TROUBLESHOOTING.md) kung makaranas ka ng mga problema
- Basahin ang [CONTRIBUTING.md](CONTRIBUTING.md) kung nais mong mag-ambag

## Paghingi ng Tulong

Kung makaranas ka ng mga problema:

1. Tingnan ang gabay na [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ito
2. Maghanap sa mga kasalukuyang [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Sumali sa aming [komunidad sa Discord](https://aka.ms/ds4beginners/discord)
4. Gumawa ng bagong issue na may detalyadong impormasyon tungkol sa problema mo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->