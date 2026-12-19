# Asennusopas

Tämä opas auttaa sinua määrittämään ympäristösi Data Science for Beginners -opetussuunnitelman käyttöä varten.

## Sisällysluettelo

- [Vaatimukset](#prerequisites)
- [Pikakäynnistysvaihtoehdot](#quick-start-options)
- [Paikallinen asennus](#local-installation)
- [Asennuksen tarkistaminen](#verify-your-installation)

## Vaatimukset

Ennen aloittamista sinulla tulisi olla:

- Perustaidot komentorivin/pääteohjelman
- käytössä (Ilmainen GitHub-tili)
- Vakaa internetyhteys alkuasetuksia varten

## Pikakäynnistysvaihtoehdot

### Vaihtoehto 1: GitHub Codespaces

GitHub Codespaces tarjoaa selaimessasi käytettävän kehityskoneen. Tämä repositorio ei sisällä mukautettua Dev Container -määritystä, joten Codespaces-ympäristön avaaminen **ei asenna** kurssin riippuvuuksia.

1. Siirry [repositoriosivulle](https://github.com/microsoft/Data-Science-For-Beginners)
2. Napsauta **Code** -pudotusvalikkoa
3. Valitse **Codespaces** -välilehti
4. Napsauta **Create codespace on main**
5. Odota ympäristön alustamista ja suorita sitten alla olevien vaiheiden 3–5 ohjeet sen päätteessä.

Tarkista tilisi Codespaces-käyttövara ja pysäytä Codespace, kun olet valmis. Selainpohjainen kehitys on kätevää, mutta käyttövaran ylittävästä laskentatehosta voidaan veloittaa.

### Vaihtoehto 2: Paikallinen kehitys

Jos haluat työskennellä omalla tietokoneellasi, noudata alla olevia yksityiskohtaisia ohjeita.

## Paikallinen asennus

### Vaihe 1: Asenna Git

Git tarvitaan repositorion kloonaamiseen ja muutosten seuraamiseen.

**Windows:**

- Lataa osoitteesta [git-scm.com](https://git-scm.com/download/win)
- Suorita asennusohjelma oletusasetuksilla

**macOS:**

- Asenna Homebrew'n avulla: `brew install git`
- Tai lataa osoitteesta [git-scm.com](https://git-scm.com/download/mac)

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

### Vaihe 2: Kloonaa repositorio

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Vaihe 3: Asenna Python ja Jupyter

Toistettavissa oleva opetuksen vertailuympäristö on **CPython 3.13.5**. Kurssin riippuvuus
profiili tukee myös Python 3.12:ta ja Python 3.13:n nykyisiä ylläpitoversioita;
CI tarkistaa nämä täsmällisen vertailuympäristön rinnalla Linuxissa ja Windowsissa.

**Tietoturvahuomautus:** 3.13.5 on vanhempi korjausjulkaisu, ei uusin tietoturva-
julkaisu. Älä palauta jo käytössä olevaa ylläpidettyä ympäristöä vanhempaan versioon vain
oppituntien seuraamiseksi. Suosi uudessa päivittäisessä käytössä tuettua Python 3.13:n nykyistä korjausversiota; käytä
eristettyä 3.13.5-ympäristöä, kun toistat täsmälleen kyseisen opetuksen vertailuympäristön.
Sivulla [3.13.5-julkaisu](https://www.python.org/downloads/release/python-3135/)
on viralliset asennusohjelmat.

Älä yhdistä kurssin riippuvuuksia vanhaan järjestelmänlaajuiseen Python-ympäristöön.
Azure Machine Learning -oppitunneilla on erillinen ympäristö ja käyttöoikeuksien
tarkistuslista [oppitunnissa 19.](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Lataa tuettu Python 3.13 -asennusohjelma osoitteesta [python.org](https://www.python.org/downloads/)tai käytä yllä linkitettyä täsmällistä vertailuympäristön julkaisua.
2. Valitse asennuksen aikana "Add Python to PATH"
3. Tarkista asennus:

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

Jos versio ei kuulu tuettuun 3.12–/3.13-välille, asenna tuettu tulkki
jakelusi ohjeiden tai hyväksytyn versionhallintatyökalun avulla.
Älä korvaa käyttöjärjestelmän omaa Python-asennusta. macOS- ja/Linux-käyttöjärjestelmissä käytä
tarkistetun tulkin komentoa (esimerkiksi `python3.13`) seuraavan sijaan `python`
luodaksesi alla olevan virtuaaliympäristön.

### Vaihe 4: Määritä Python-ympäristö

Riippuvuudet kannattaa eristää virtuaaliympäristöön.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Komentokehote:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Jos organisaatiosi rajoittaa PowerShellin aktivointia, älä muuta sen käytäntöä: käytä `.\venv\Scripts\python.exe` sen sijaan `python` seuraavissa komennoissa.

### Vaihe 5: Asenna Python-paketit

Asenna mukaan kirjattu riippuvuusprofiili virtuaaliympäristöösi:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` luettelee suorat riippuvuudet; `requirements.txt` tallentaa ratkaistut versiot. Pidä organisaatiosi pakettimääritykset tämän repositorion ulkopuolella. Älä kopioi tunnuksia tai yksityisten pakettirekisterien osoitteita projektitiedostoihin. R-oppitunnit vaativat erillisen R-asennuksen ja niiden [asennusoppaan](3-Data-Visualization/R/README.md)mukaiset paketit; Python-pakettien asentaminen ei asenna R:ää.

### Vaihe 6: Asenna Node.js ja npm (Tietovisasovellusta varten)

Käytä **Node.js 22.24:ää tai tuettua uudempaa LTS-versiota, joka täyttää kunkin sovelluksen `engines` vaatimuksen**, sekä npm:ää. Nodea tarvitaan tietovisaan, visualisoinnin verkkoprojektiin ja PDF-vientiin, ei Pythonin alkeisskripteihin.

**Windows/macOS:**

- Lataa osoitteesta [nodejs.org](https://nodejs.org/) (Suositeltu on LTS-versio)
- Suorita asennusohjelma

**Linux:**
Noudata [Node.js:n virallisia asennusohjeita](https://nodejs.org/en/download)
jakeluasi varten tai käytä hyväksyttyä versionhallintatyökalua. Tarkista, että valittu
versio täyttää projektin `engines` vaatimuksen; jakelun oletus-
paketti voi olla vanhempi. Älä suorita tarkistamatonta latausta etuoikeutetussa komentotulkissa putken kautta.

```bash
# Verify installation
node --version
npm --version
```

### Vaihe 7: Asenna tietovisasovelluksen riippuvuudet

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Vaihe 8: Asenna Docsify (Valinnainen)

Dokumentaation paikallista tarjoamista varten:

```bash
npm install -g docsify-cli
```

Paikallinen isännöinti ei ole sama asia kuin käyttö ilman verkkoyhteyttä: Docsifyn CDN-resurssit, videot, ulkoiset linkit ja pilvipalvelut tarvitsevat edelleen verkkoyhteyden.

## Asennuksen tarkistaminen

### Testaa Python ja Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Jupyter-käyttöliittymän pitäisi avautua selaimeesi. Avaa oppitunnin `.ipynb` tiedosto ja valitse virtuaaliympäristön Python-ydin. Käynnistä ydin uudelleen ennen **Run All -toiminnon käyttöä**. Noudata oppitunnin työhakemistoa koskevia ohjeita: monet muistikirjat lataavat dataa omasta hakemistostaan.

Tarkista johdantoesimerkit repositorion juurihakemistosta:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Katso tiedostosta [VALIDATION.md](VALIDATION.md) englanninkielisten muistikirjojen, R:n, verkkosisällön ja pilven tarkistuksen rajaukset. Paikallisen tarkistuksen onnistuminen ei vahvista maksullisten Azure-toimintojen toimivuutta.

### Testaa tietovisasovellus

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Avaa Viten ilmoittama osoite, yleensä `http://localhost:5173`. Jos portti on varattu, Vite saattaa valita toisen portin.

### Testaa dokumentaatiopalvelin

```bash
# From the root directory of the repository
docsify serve
```

Dokumentaation pitäisi olla saatavilla osoitteessa `http://localhost:3000`.

## VS Coden käyttäminen

Asenna VS Coden Python- ja Jupyter-laajennukset, avaa repositorio ja valitse tulkki `venv`-hakemistosta. Voit käyttää samoja komentoja kuin yllä olevassa paikallisen asennuksen ohjeessa.

Mukana ei ole `.devcontainer` -määritystä. Jos päätät luoda sellaisen, asenna sama riippuvuusprofiili ja tarkista se ennen jakamista luokan kanssa; pelkkä ”Reopen in Container” ei ole täydellinen kurssin asennus.

## Seuraavat vaiheet

- Tutustu [README.md-tiedostoon](README.md) opetussuunnitelman yleiskatsauksen saamiseksi
- Lue [USAGE.md-tiedosto](USAGE.md) tavallisista työnkuluista ja esimerkeistä
- Katso [TROUBLESHOOTING.md-tiedostosta](TROUBLESHOOTING.md) ratkaisuja mahdollisiin ongelmiin
- Tutustu [CONTRIBUTING.md-tiedostoon](CONTRIBUTING.md) jos haluat osallistua

## Avun saaminen

Jos kohtaat ongelmia:

1. Tutustu [TROUBLESHOOTING.md-tiedostoon](TROUBLESHOOTING.md) ja sen ohjeisiin
2. Etsi aiempia [GitHub-ongelmia](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Liity [Discord-yhteisöömme](https://aka.ms/ds4beginners/discord)
4. Luo uusi ongelmaraportti ja kuvaile ongelmasi yksityiskohtaisesti

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->