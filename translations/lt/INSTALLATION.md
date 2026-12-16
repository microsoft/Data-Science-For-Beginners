# Diegimo vadovas

Šis vadovas padės paruošti aplinką darbui su pradedantiesiems skirta duomenų mokslo mokymo programa.

## Turinys

- [Būtinosios sąlygos](#prerequisites)
- [Greitosios pradžios parinktys](#quick-start-options)
- [Diegimas vietoje](#local-installation)
- [Diegimo patikrinimas](#verify-your-installation)

## Būtinosios sąlygos

Prieš pradėdami turėtumėte turėti:

- Pagrindinius darbo komandinėje eilutėje/terminale įgūdžius
- GitHub paskyrą (nemokamą)
- Stabilų interneto ryšį pradiniam paruošimui

## Greitosios pradžios parinktys

### 1 parinktis: GitHub Codespaces

GitHub Codespaces suteikia naršyklėje veikiančią kūrimo aplinką. Šioje saugykloje nėra pateikta tinkinta „Dev Container“ konfigūracija, todėl atidarius Codespace ši saugykla **ne** įdiegia kurso priklausomybių.

1. Atidarykite [saugyklą](https://github.com/microsoft/Data-Science-For-Beginners)
2. Spustelėkite išskleidžiamąjį meniu **Code** („Kodas“)
3. Pasirinkite **Codespaces** skirtuką
4. Spustelėkite **Create codespace on main**
5. Palaukite, kol aplinka bus paruošta, tada jos terminale atlikite toliau nurodytus 3–5 veiksmus.

Patikrinkite savo paskyros Codespaces naudojimo limitą ir baigę darbą sustabdykite Codespace. Kurti naršyklėje patogu, tačiau už limitą viršijantį skaičiavimo išteklių naudojimą gali tekti mokėti.

### 2 parinktis: darbas vietoje

Jei dirbate savo kompiuteryje, vadovaukitės toliau pateiktomis išsamiomis instrukcijomis.

## Diegimas vietoje

### 1 veiksmas: įdiekite Git

Git reikalinga saugyklai klonuoti ir atliktiems pakeitimams sekti.

**Windows:**

- Atsisiųskite iš [git-scm.com](https://git-scm.com/download/win)
- Paleiskite diegimo programą su numatytaisiais parametrais

**macOS:**

- Įdiekite naudodami Homebrew: `brew install git`
- Arba atsisiųskite iš [git-scm.com](https://git-scm.com/download/mac)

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

### 2 veiksmas: klonuokite saugyklą

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3 veiksmas: įdiekite Python ir Jupyter

Atkuriama mokymo aplinka naudoja **CPython 3.13.5**. Kurso priklausomybių
profilis taip pat palaiko Python 3.12 ir naujausias Python 3.13 priežiūros laidas;
CI jas tikrina Linux ir Windows sistemose kartu su tikslia bazine versija.

**Saugumo pastaba:** 3.13.5 yra senesnė pataisų laida, o ne naujausia saugumo
laida. Nesumažinkite jau naudojamos prižiūrimos aplinkos versijos vien tam, kad galėtumėte sekti
pamokas. Naujoms kasdienėms užduotims rinkitės naujausią palaikomą 3.13 pataisų laidą; naudokite
atskirą 3.13.5 aplinką, kai reikia atkurti būtent šią mokymo bazinę aplinką.
Oficialias diegimo programas rasite [3.13.5 laidos puslapyje](https://www.python.org/downloads/release/python-3135/)
.

Nesujunkite kurso priklausomybių su sena visuotine Python aplinka.
Azure Machine Learning pamokoms reikalinga atskira aplinka ir leidimų
patikros sąrašas, pateiktas [19 pamokoje](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Atsisiųskite palaikomą Python 3.13 diegimo programą iš [python.org](https://www.python.org/downloads/)arba naudokite anksčiau nurodytą tikslią bazinę laidą.
2. Diegdami pažymėkite „Add Python to PATH“
3. Patikrinkite, ar įdiegta:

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

Jei versija nepatenka į palaikomą 3.12–/3.13 intervalą, įdiekite palaikomą interpretatorių
vadovaudamiesi savo distribucijos instrukcijomis arba naudodami patvirtintą versijų tvarkytuvę.
Nepakeiskite operacinės sistemos Python versijos. macOS ir/Linux sistemose naudokite
patikrinto interpretatoriaus komandą (pavyzdžiui `python3.13`) o ne `python`
toliau nurodytoms virtualiajai aplinkai sukurti skirtoms komandoms.

### 4 veiksmas: paruoškite Python aplinką

Rekomenduojama naudoti virtualiąją aplinką, kad priklausomybės būtų atskirtos.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Komandų eilutė:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Jei jūsų organizacija riboja PowerShell aktyvinimą, nekeiskite jos politikos: tolesnėse komandose naudokite `.\venv\Scripts\python.exe` vietoj `python` .

### 5 veiksmas: įdiekite Python paketus

Įdiekite į virtualiąją aplinką saugykloje aprašytą priklausomybių profilį:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` pateikia tiesiogines priklausomybes; `requirements.txt` įrašo nustatytas versijas. Organizacijos paketų konfigūraciją laikykite ne šioje saugykloje. Nekopijuokite prieigos raktų ar privačių registrų adresų į projekto failus. R pamokoms reikia atskiro R diegimo ir paketų, nurodytų jų [paruošimo vadove](3-Data-Visualization/R/README.md); įdiegus Python paketus R neįdiegiamas.

### 6 veiksmas: įdiekite Node.js ir npm (Viktorinos programai)

Naudokite **Node.js 22.24 arba naujesnę palaikomą LTS laidą, atitinkančią kiekvienos programos `engines` reikalavimą**, ir npm. Node reikalingas viktorinos programai, vizualizacijų žiniatinklio projektui ir PDF eksportui, bet ne įvadiniams Python scenarijams.

**Windows/macOS:**

- Atsisiųskite iš [nodejs.org](https://nodejs.org/) (Rekomenduojama LTS versija)
- Paleiskite diegimo programą

**Linux:**
Vadovaukitės [oficialiomis Node.js diegimo instrukcijomis](https://nodejs.org/en/download)
savo distribucijai arba naudokite patvirtintą versijų tvarkytuvę. Patikrinkite, ar pasirinkta
versija atitinka projekto `engines` reikalavimą; distribucijos numatytasis
paketas gali būti senesnis. Neperduokite nepatikrinto atsisiuntimo privilegijuotai komandinei aplinkai.

```bash
# Verify installation
node --version
npm --version
```

### 7 veiksmas: įdiekite viktorinos programos priklausomybes

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8 veiksmas: įdiekite Docsify (Pasirinktinai)

Jei norite dokumentaciją pateikti vietoje:

```bash
npm install -g docsify-cli
```

Dokumentacijos talpinimas vietoje nereiškia, kad ji veiks neprisijungus prie interneto: Docsify CDN ištekliams, vaizdo įrašams, išorinėms nuorodoms ir debesijos paslaugoms vis tiek reikalingas tinklo ryšys.

## Diegimo patikrinimas

### Patikrinkite Python ir Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Naršyklėje turėtų atsidaryti Jupyter sąsaja. Atidarykite pamokos `.ipynb` failą ir pasirinkite virtualiosios aplinkos Python branduolį. Prieš pasirinkdami **Run All**. vadovaukitės pamokos darbinio katalogo instrukcijomis: daugelyje bloknotų duomenys įkeliami pagal jų katalogo vietą.

Saugyklos šakniniame kataloge patikrinkite įvadinius pavyzdžius:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Žr. [VALIDATION.md](VALIDATION.md) — jame aprašytos angliško bloknoto, R, žiniatinklio ir debesijos patikros ribos. Sėkmingas vietinis patikrinimas nereiškia, kad patikrintos mokamos Azure operacijos.

### Patikrinkite viktorinos programą

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Atidarykite Vite nurodytą adresą, paprastai `http://localhost:5173`. Jei šis prievadas užimtas, Vite gali pasirinkti kitą.

### Patikrinkite dokumentacijos serverį

```bash
# From the root directory of the repository
docsify serve
```

Dokumentacija turėtų būti pasiekiama adresu `http://localhost:3000`.

## VS Code naudojimas

Įdiekite VS Code Python ir Jupyter plėtinius, atidarykite saugyklą ir pasirinkite interpretatorių, esantį `venv`. Galite naudoti tas pačias komandas kaip ir anksčiau aprašyto diegimo vietoje metu.

Šioje saugykloje nėra pateikta `.devcontainer` konfigūracija. Jei nuspręsite ją sukurti, įdiekite tą patį priklausomybių profilį ir patikrinkite jį prieš bendrindami su klase; vien „Reopen in Container“ nėra pakankamas kurso paruošimas.

## Tolesni veiksmai

- Susipažinkite su [README.md](README.md) ir sužinokite apie mokymo programą
- Perskaitykite [USAGE.md](USAGE.md) apie įprastus darbo procesus ir pavyzdžius
- Jei kyla problemų, peržiūrėkite [TROUBLESHOOTING.md](TROUBLESHOOTING.md) vadovą
- Jei norite prisidėti, peržiūrėkite [CONTRIBUTING.md](CONTRIBUTING.md) vadovą

## Kur kreiptis pagalbos

Jei kyla problemų:

1. Peržiūrėkite [TROUBLESHOOTING.md](TROUBLESHOOTING.md) vadovą
2. Ieškokite esamų [GitHub problemų](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Prisijunkite prie mūsų [Discord bendruomenės](https://aka.ms/ds4beginners/discord)
4. Sukurkite naują problemą ir išsamiai aprašykite, su kokia problema susidūrėte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->