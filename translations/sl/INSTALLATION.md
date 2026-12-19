# Vodnik za namestitev

Ta vodnik vam bo pomagal nastaviti okolje za delo z učnim načrtom Podatkovna znanost za začetnike.

## Kazalo vsebine

- [Predpogoji](#prerequisites)
- [Možnosti hitrega začetka](#quick-start-options)
- [Lokalna namestitev](#local-installation)
- [Preverjanje namestitve](#verify-your-installation)

## Predpogoji

Pred začetkom potrebujete:

- osnovno poznavanje ukazne vrstice/terminala
- račun GitHub (brezplačen)
- stabilno internetno povezavo za začetno nastavitev

## Možnosti hitrega začetka

### 1. možnost: GitHub Codespaces

GitHub Codespaces zagotavlja razvojni računalnik v brskalniku. To skladišče ne vključuje prilagojene konfiguracije Dev Container, zato odpiranje Codespacea **ne** namesti odvisnosti učnega gradiva.

1. Odprite [skladišče](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknite spustni meni **Code** (Koda)
3. Izberite zavihek **Codespaces** (Codespaces)
4. Kliknite **Create codespace on main**
5. Počakajte, da se okolje inicializira, nato pa v njegovem terminalu izvedite korake 3–5 spodaj.

Preverite omejitev uporabe Codespaces v svojem računu in po koncu ustavite Codespace. Razvoj v brskalniku je priročen, vendar lahko uporaba računalniških virov, ki presega vašo omejitev, povzroči stroške.

### 2. možnost: lokalni razvoj

Če želite delati na svojem računalniku, sledite spodnjim podrobnim navodilom.

## Lokalna namestitev

### 1. korak: namestite Git

Git potrebujete za kloniranje skladišča in sledenje spremembam.

**Windows:**

- Prenesite ga s spletnega mesta [git-scm.com](https://git-scm.com/download/win)
- Zaženite namestitveni program s privzetimi nastavitvami

**macOS:**

- Namestite s programom Homebrew: `brew install git`
- Ali pa ga prenesite s spletnega mesta [git-scm.com](https://git-scm.com/download/mac)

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

### 2. korak: klonirajte skladišče

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3. korak: namestite Python in Jupyter

Ponovljiva osnovna različica za poučevanje je **CPython 3.13.5**. Profil odvisnosti učnega gradiva
podpira tudi Python 3.12 in aktualne vzdrževalne izdaje Pythona 3.13;
CI jih preverja skupaj z natančno osnovno različico v sistemih Linux in Windows.

**Varnostno opozorilo:** Izdaja 3.13.5 je starejša popravljena izdaja, ne pa najnovejša varnostna
izdaja. Ne znižujte različice obstoječega vzdrževanega okolja samo zato, da bi sledili
učnim lekcijam. Za novo vsakodnevno delo raje uporabite trenutno podprto popravljeno izdajo 3.13; če želite poustvariti točno to osnovno različico za poučevanje, uporabite
izolirano okolje 3.13.5.
Na strani izdaje [3.13.5](https://www.python.org/downloads/release/python-3135/)
so na voljo uradni namestitveni programi.

Odvisnosti učnega gradiva ne kombinirajte s starim globalnim okoljem Python.
Lekcije za Azure Machine Learning imajo ločeno okolje in seznam dovoljenj
v [lekciji 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Prenesite podprt namestitveni program za Python 3.13 s spletnega mesta [python.org](https://www.python.org/downloads/), ali pa uporabite zgoraj povezano natančno osnovno izdajo.
2. Med namestitvijo označite možnost »Add Python to PATH«
3. Preverite namestitev:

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

Če je različica zunaj podprtega razpona 3.12–/3.13, namestite podprt tolmač
po navodilih za svojo distribucijo ali z odobrenim upravljalnikom različic.
Ne zamenjajte lastnega Pythona operacijskega sistema. V sistemih macOS/in Linux uporabite ukaz za
preverjeni tolmač (na primer `python3.13`) namesto `python`
ukaza za ustvarjanje spodnjega navideznega okolja.

### 4. korak: nastavite okolje Python

Priporočamo uporabo navideznega okolja, da bodo odvisnosti ločene.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Ukazni poziv:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Če vaša organizacija omejuje aktivacijo v PowerShellu, pravilnika ne spreminjajte; v nadaljnjih ukazih uporabite `.\venv\Scripts\python.exe` namesto `python` njega.

### 5. korak: namestite pakete Python

Namestite preverjeni profil odvisnosti v svoje navidezno okolje:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` vsebuje neposredne odvisnosti; `requirements.txt` beleži razrešene različice. Konfiguracijo paketov svoje organizacije hranite zunaj tega skladišča. Žetonov ali naslovov zasebnih registrov ne kopirajte v projektne datoteke. Za lekcije R potrebujete ločeno namestitev R in pakete, navedene v njihovem [vodniku za nastavitev](3-Data-Visualization/R/README.md); namestitev paketov Python ne namesti R.

### 6. korak: namestite Node.js in npm (za aplikacijo kvizov)

Uporabite **Node.js 22.24 ali novejšo podprto izdajo LTS, ki izpolnjuje zahteve posamezne aplikacije `engines` različice**, skupaj z npm. Node je potreben za kviz, spletni projekt za vizualizacijo in izvoz v PDF, ne pa za uvodne skripte Python.

**Windows/macOS:**

- Prenesite s spletnega mesta [nodejs.org](https://nodejs.org/) (Priporočena je različica LTS)
- Zaženite namestitveni program

**Linux:**
Upoštevajte [uradna navodila za namestitev Node.js](https://nodejs.org/en/download)
za svojo distribucijo ali uporabite odobren upravljalnik različic. Preverite, ali izbrana
različica izpolnjuje zahtevo `engines` projekta; privzeti paket distribucije je lahko
starejši. Ne pošiljajte nepreverjenih prenosov v lupino s skrbniškimi pravicami.

```bash
# Verify installation
node --version
npm --version
```

### 7. korak: namestite odvisnosti aplikacije kvizov

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8. korak: namestite Docsify (Izbirno)

Če želite dokumentacijo prikazovati lokalno:

```bash
npm install -g docsify-cli
```

Lokalno gostovanje ni enako delovanju brez povezave: vsebine CDN-ja Docsify, videoposnetki, zunanje povezave in storitve v oblaku še vedno potrebujejo dostop do omrežja.

## Preverjanje namestitve

### Preizkusite Python in Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

V brskalniku bi se moral odpreti vmesnik Jupyter. Odprite datoteko lekcije `.ipynb` in izberite jedro Python iz navideznega okolja. Pred zagonom **Run All**. upoštevajte navodila lekcije za delovni imenik: številni zvezki nalagajo podatke glede na svoj imenik.

V korenski mapi skladišča preverite uvodne primere:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Glejte dokument [VALIDATION.md](VALIDATION.md) za opis omejitev preverjanja angleškega zvezka, R-ja, spleta in oblaka. Uspešno lokalno preverjanje ne potrjuje plačljivih operacij Azure.

### Preizkusite aplikacijo kvizov

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Odprite naslov, ki ga izpiše Vite, običajno `http://localhost:5173`. Če so ta vrata zasedena, lahko Vite izbere druga vrata.

### Preizkusite strežnik dokumentacije

```bash
# From the root directory of the repository
docsify serve
```

Dokumentacija bi morala biti na voljo na naslovu `http://localhost:3000`.

## Uporaba VS Code

Namestite razširitvi Python in Jupyter za VS Code, odprite skladišče in izberite tolmač znotraj `venv`. Uporabite lahko iste ukaze kot pri zgornji lokalni namestitvi.

Datoteka `.devcontainer` za konfiguracijo ni vključena v skladišče. Če jo želite ustvariti, namestite isti profil odvisnosti in ga preverite, preden ga delite z razredom; možnost »Reopen in Container« sama po sebi ne zagotavlja popolne nastavitve za učni program.

## Naslednji koraki

- Oglejte si [README.md](README.md) za pregled učnega načrta
- Preberite [USAGE.md](USAGE.md) za pogoste poteke dela in primere
- Oglejte si [TROUBLESHOOTING.md](TROUBLESHOOTING.md) če naletite na težave
- Preberite [CONTRIBUTING.md](CONTRIBUTING.md) če želite prispevati

## Pomoč

Če naletite na težave:

1. Oglejte si vodnik [TROUBLESHOOTING.md](TROUBLESHOOTING.md) za odpravljanje težav
2. Poiščite obstoječe [težave na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Pridružite se naši skupnosti na [Discordu](https://aka.ms/ds4beginners/discord)
4. Ustvarite novo težavo in podrobno opišite svojo težavo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->