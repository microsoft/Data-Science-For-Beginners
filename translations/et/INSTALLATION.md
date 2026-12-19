# Paigaldusjuhend

See juhend aitab sul seadistada keskkonna, et saaksid töötada algajatele mõeldud andmeteaduse õppekavaga.

## Sisukord

- [Eeltingimused](#prerequisites)
- [Kiirkäivituse valikud](#quick-start-options)
- [Kohalik paigaldus](#local-installation)
- [Paigalduse kontrollimine](#verify-your-installation)

## Eeltingimused

Enne alustamist peaks sul olema:

- Põhiteadmised käsurea/terminali kasutamisest
- GitHubi konto (tasuta)
- Stabiilne internetiühendus esmaseks seadistamiseks

## Kiirkäivituse valikud

### 1. valik: GitHub Codespaces

GitHub Codespaces pakub brauseris kasutatavat arendusmasinat. See hoidla ei sisalda kohandatud Dev Containere'i konfiguratsiooni, seega Codespace'i avamine **ei** paigalda kursuse sõltuvusi.

1. Mine [hoidlasse](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klõpsa **Code** rippmenüül
3. Vali vahekaart **Codespaces** vahekaart
4. Klõpsa nupul **Create codespace on main**
5. Oota, kuni keskkond käivitub, ja järgi seejärel selle terminalis allpool toodud samme 3–5.

Kontrolli oma konto Codespacese kasutuslimiiti ja peata Codespace, kui oled lõpetanud. Brauseris arendamine on mugav, kuid limiiti ületav arvutusressursside kasutamine võib olla tasuline.

### 2. valik: kohalik arendus

Kui soovid töötada oma arvutis, järgi allpool toodud üksikasjalikke juhiseid.

## Kohalik paigaldus

### 1. samm: Giti paigaldamine

Git on vajalik hoidla kloonimiseks ja muudatuste jälgimiseks.

**Windows:**

- Laadi alla aadressilt [git-scm.com](https://git-scm.com/download/win)
- Käivita paigaldaja vaikesätetega

**macOS:**

- Paigalda Homebrew abil: `brew install git`
- Või laadi alla aadressilt [git-scm.com](https://git-scm.com/download/mac)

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

### 2. samm: hoidla kloonimine

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3. samm: Pythoni ja Jupyteri paigaldamine

Korratava õppetöö baaskeskkond on **CPython 3.13.5**. Kursuse sõltuvuste
profiil toetab ka Python 3.12 ja praeguseid Python 3.13 hooldusväljalaskeid;
CI kontrollib neid koos täpse baaskeskkonnaga Linuxis ja Windowsis.

**Turvamärkus:** 3.13.5 on vanem paigaväljalase, mitte uusim turbe
väljalase. Ära vii olemasolevat hooldatavat keskkonda õppetükkide järgimiseks vanemale versioonile.
Uue igapäevase töö jaoks eelista praegust toetatud Python 3.13 paigaväljalaset; täpse õppetöö baaskeskkonna taastamiseks kasuta eraldatud
3.13.5 keskkonda.
Ametliku paigaldaja leiad [3.13.5 väljalaske lehelt](https://www.python.org/downloads/release/python-3135/)
.

Ära ühenda kursuse sõltuvusi vana globaalse Pythoni keskkonnaga.
Azure Machine Learningu õppetükkidel on eraldi keskkond ja õiguste
kontrollnimekiri õppetükis [19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Laadi toetatud Python 3.13 paigaldaja alla aadressilt [python.org](https://www.python.org/downloads/)või kasuta ülal lingitud täpset baaskeskkonna väljalaset.
2. Märgi paigaldamise ajal ruut „Add Python to PATH“
3. Kontrolli paigaldust:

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

Kui versioon jääb väljapoole toetatud vahemikku 3.12–/3.13, paigalda toetatud interpretaator
oma distributsiooni juhiste või heakskiidetud versioonihalduri abil.
Ära asenda operatsioonisüsteemi enda Pythonit. macOS-is ja/Linuxis kasuta
kontrollitud interpretaatori käsku (näiteks `python3.13`) asemel, et `python`
luua allpool virtuaalkeskkond.

### 4. samm: Pythoni keskkonna seadistamine

Sõltuvuste eraldamiseks on soovitatav kasutada virtuaalkeskkonda.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Käsuviip:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Kui sinu organisatsioon piirab PowerShelli aktiveerimist, ära muuda selle poliitikat: kasuta `.\venv\Scripts\python.exe` selle asemel `python` järgnevates käskudes.

### 5. samm: Pythoni pakettide paigaldamine

Paigalda kontrollitud sõltuvusprofiil oma virtuaalkeskkonda:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` loetleb otsesed sõltuvused; `requirements.txt` sisaldab fikseeritud versioone. Hoia oma organisatsiooni paketikonfiguratsioon sellest hoidlast väljaspool. Ära kopeeri projektifailidesse tokeneid ega privaatsete registrite aadresse. R-i õppetükid vajavad eraldi R-i paigaldust ja nende [seadistusjuhendis](3-Data-Visualization/R/README.md)loetletud pakette; Pythoni pakettide paigaldamine ei paigalda R-i.

### 6. samm: Node.js-i ja npm-i paigaldamine (Viktoriinirakenduse jaoks)

Kasuta **Node.js 22.24 või toetatud uuemat LTS-versiooni, mis vastab iga rakenduse `engines` nõuetele**, koos npm-iga. Node'i on vaja viktoriini, visualiseerimise veebiprojekti ja PDF-i eksportimise jaoks, mitte sissejuhatavate Pythoni skriptide jaoks.

**Windows/macOS:**

- Laadi alla aadressilt [nodejs.org](https://nodejs.org/) (Soovitatav on LTS-versioon)
- Käivita paigaldaja

**Linux:**
Järgi [ametlikke Node.js-i paigaldusjuhiseid](https://nodejs.org/en/download)
oma distributsiooni jaoks või kasuta heakskiidetud versioonihaldurit. Kontrolli, et valitud
versioon vastaks projekti `engines` nõuetele; distributsiooni vaike
pakett võib olla vanem. Ära suuna ülevaatamata allalaaditud sisu administraatoriõigustega shelli.

```bash
# Verify installation
node --version
npm --version
```

### 7. samm: viktoriinirakenduse sõltuvuste paigaldamine

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8. samm: Docsify paigaldamine (Valikuline)

Dokumentatsiooni kohalikuks serveerimiseks:

```bash
npm install -g docsify-cli
```

Kohalik hostimine ei ole sama mis võrguühenduseta kasutamine: Docsify CDN-i varad, videod, välislingid ja pilveteenused vajavad endiselt võrguühendust.

## Paigalduse kontrollimine

### Pythoni ja Jupyteri testimine

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Brauseris peaks avanema Jupyteri liides. Ava õppetüki `.ipynb` fail ja vali virtuaalkeskkonna Pythoni kernel. Enne **kõigi lahtrite käivitamist**. järgi õppetüki juhiseid töökataloogi kohta: paljud märkmikud laadivad andmeid oma kataloogi suhtes määratud asukohast.

Kontrolli hoidla juurkataloogis sissejuhatavaid näiteid:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Vaata faili [VALIDATION.md](VALIDATION.md) ingliskeelse märkmiku, R-i, veebi ja pilve valideerimispiirangute kohta. Edukas kohalik kontroll ei valideeri tasulisi Azure'i toiminguid.

### Viktoriinirakenduse testimine

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Ava Vite'i kuvatud aadress, tavaliselt `http://localhost:5173`. Kui see port on hõivatud, võib Vite valida mõne muu pordi.

### Dokumentatsiooniserveri testimine

```bash
# From the root directory of the repository
docsify serve
```

Dokumentatsioon peaks olema saadaval aadressil `http://localhost:3000`.

## VS Code'i kasutamine

Paigalda VS Code'i Pythoni ja Jupyteri laiendused, ava hoidla ja vali interpretaator, mis asub kaustas `venv`. Võid kasutada samu käske nagu eespool kirjeldatud kohaliku paigalduse korral.

Selles hoidlas pole kaasas `.devcontainer` konfiguratsiooni. Kui otsustad selle luua, paigalda sama sõltuvusprofiil ja kontrolli seda enne klassiga jagamist; „Reopen in Container“ üksi ei taga kursuse täielikku seadistust.

## Järgmised sammud

- Tutvu [README.md](README.md) õppekava ülevaatega
- Loe faili [USAGE.md](USAGE.md) levinud töövoogude ja näidete kohta
- Vaata faili [TROUBLESHOOTING.md](TROUBLESHOOTING.md) kui tekib probleeme
- Tutvu failiga [CONTRIBUTING.md](CONTRIBUTING.md) kui soovid kaasa aidata

## Abi saamine

Kui tekib probleeme:

1. Vaata [TROUBLESHOOTING.md](TROUBLESHOOTING.md) juhendit
2. Otsi olemasolevaid [GitHubi probleeme](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Liitu meiega [Discordi kogukonnas](https://aka.ms/ds4beginners/discord)
4. Loo uus probleemikirjeldus ja lisa oma probleemi kohta üksikasjalik teave

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->