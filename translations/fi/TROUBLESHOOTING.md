# Vianmääritysopas

Tämä opas sisältää ratkaisuja yleisiin ongelmiin, joita saatat kohdata työskennellessäsi Data Science for Beginners -opetussuunnitelman parissa.

## Sisällysluettelo

- [Python- ja Jupyter-ongelmat](#python-and-jupyter-issues)
- [Paketti- ja riippuvuusongelmat](#package-and-dependency-issues)
- [Jupyter Notebook -ongelmat](#jupyter-notebook-issues)
- [Tietovisasovelluksen ongelmat](#quiz-application-issues)
- [Git- ja GitHub-ongelmat](#git-and-github-issues)
- [Docsify-dokumentaation ongelmat](#docsify-documentation-issues)
- [Data- ja tiedosto-ongelmat](#data-and-file-issues)
- [Suorituskykyongelmat](#performance-issues)
- [Lisäavun saaminen](#getting-additional-help)

## Python- ja Jupyter-ongelmat

### Pythonia ei löydy tai käytössä on väärä versio

**Ongelma:** `python: command not found` tai väärä Python-versio

**Ratkaisu:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Ratkaisu Windowsissa:**

1. Asenna Python uudelleen osoitteesta [python.org](https://www.python.org/)
2. Valitse asennuksen aikana kohta ”Add Python to PATH”
3. Käynnistä pääte uudelleen/komentokehote

### Virtuaaliympäristön aktivointiongelmat

**Ongelma:** Virtuaaliympäristö ei aktivoidu

**Ratkaisu:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Varmista aktivointi:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter-ytimen ongelmat

**Ongelma:** ”Ydintä ei löydy” tai ”Ydin lakkaa jatkuvasti toimimasta”

**Ratkaisu:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Ongelma:** Jupyterissa on käytössä väärä Python-versio

**Ratkaisu:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Paketti- ja riippuvuusongelmat

### Tuontivirheet

**Ongelma:** `ModuleNotFoundError: No module named 'pandas'` (tai muut paketit)

**Ratkaisu:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Pip-asennuksen epäonnistuminen

**Ongelma:** `pip install` asennus epäonnistuu käyttöoikeusvirheiden vuoksi

**Ratkaisu:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Ongelma:** `pip install` asennus epäonnistuu SSL-varmennevirheiden vuoksi

**Ratkaisu:**

Tarkista järjestelmän kello, välityspalvelimen asetukset ja varmenneketju. Hallitussa verkossa pyydä järjestelmänvalvojalta hyväksytty pakettimääritys ja CA-varmenne. Pidä varmenteen tarkistus käytössä; älä käytä `--trusted-host` ohittaaksesi epäonnistuvan luottamustarkistuksen. Älä kopioi yksityisten pakettivarastojen osoitteita tai tunnistetietoja kurssitiedostoihin.

### Pakettiversioiden ristiriidat

**Ongelma:** Yhteensopimattomat pakettiversiot

**Ratkaisu:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook -ongelmat

### Jupyter ei käynnisty

**Ongelma:** `jupyter lab` komentoa ei löydy

**Ratkaisu:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Muistikirja ei lataudu tai tallennu

**Ongelma:** ”Muistikirjan lataaminen epäonnistui” tai tallennusvirheitä

**Ratkaisu:**

1. Tarkista tiedoston käyttöoikeudet

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Tarkista, onko tiedosto vioittunut

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Sulje ja avaa JupyterLab uudelleen tallennettuasi työstäsi kopion. Jos tiedosto itsessään ei ole kelvollista JSON-muotoa, selaimen välimuistin tyhjentäminen ei korjaa sitä. Vertaa tiedostoa alkuperäiseen repositorioversioon korvaamatta tallentamattomia muutoksiasi.

### Solu ei suoritu

**Ongelma:** Solu jumittuu tilaan ”In [*]” tai sen suorittaminen kestää ikuisuuden

**Ratkaisu:**

1. **Keskeytä ydin**: Napsauta ”Interrupt”-painiketta tai paina `I, I`
2. **Käynnistä ydin uudelleen**: Kernel-valikko → Restart
3. **Tarkista, ettei koodissa ole ääretöntä silmukkaa** koodissasi
4. **Tyhjennä tuloste**: Cell → All Output → Clear

### Kaaviot eivät näy

**Ongelma:** `matplotlib` kaaviot eivät näy muistikirjassa

**Ratkaisu:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Valinnaiset vuorovaikutteiset kaaviot:** asenna yhteensopiva `ipympl` taustaosa ympäristöösi ennen seuraavan, vain muistikirjassa toimivan maagisen komennon käyttöä. Kurssin tavalliset tarkistukset käyttävät staattisia kaavioita eivätkä edellytä sitä.

```python
%matplotlib widget
```

## Tietovisasovelluksen ongelmat

### npm ci epäonnistuu

**Ongelma:** Virheitä komennon `npm ci`

**Ratkaisu:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Säilytä versionhallintaan lisätty lukitustiedosto. Älä poista sitä tai käytä `--legacy-peer-deps` riippuvuusristiriidan piilottamiseen. Jos virhe liittyy todennukseen tai verkkoon, käytä organisaatiosi hyväksyttyä pakettimääritystä. Sisällytä tukipyyntöön tarkka virheilmoitus ja suorituksenaikaiset versiot, mutta poista tunnukset ja yksityisten palvelimien tiedot.

### Tietovisasovellus ei käynnisty

**Ongelma:** `npm run serve` epäonnistuu

**Ratkaisu:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Portti on jo käytössä

**Ongelma:** Tietovisasovelluksen oletusportti 5173 on jo käytössä.

**Ratkaisu:** Käytä Viten tulostamaa osoitetta, sillä se saattaa valita toisen portin, tai valitse käyttämätön portti itse. Älä lopeta asiaan liittymättömän sovelluksen toimintaa vain vapauttaaksesi portin.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Tietovisa ei lataudu tai sivu on tyhjä

**Ongelma:** Tietovisasovellus latautuu, mutta sivu on tyhjä

**Ratkaisu:**

1. Tarkista virheet selaimen konsolista (F12)
2. Tyhjennä selaimen välimuisti ja evästeet
3. Kokeile toista selainta
4. Varmista, että JavaScript on käytössä
5. Tarkista, häiritsevätkö mainosten estäjät toimintaa

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git- ja GitHub-ongelmat

### Gitiä ei tunnisteta

**Ongelma:** `git: command not found`

**Ratkaisu:**

**Windows:**

- Asenna Git osoitteesta [git-scm.com](https://git-scm.com/)
- Käynnistä pääte uudelleen asennuksen jälkeen

**macOS:**

> **Huomautus:** Jos Homebrew ei ole asennettuna, asenna se ensin noudattamalla ohjeita osoitteessa [https://brew.sh/](https://brew.sh/) .

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### Kloonaus epäonnistuu

**Ongelma:** `git clone` epäonnistuu todennusvirheiden vuoksi

**Ratkaisu:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Käyttö estetty (publickey)

**Ongelma:** SSH-avaimella tunnistautuminen epäonnistuu

**Ratkaisu:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Docsify-dokumentaation ongelmat

### Docsify-komentoa ei löydy

**Ongelma:** `docsify: command not found`

**Ratkaisu:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### Dokumentaatio ei lataudu

**Ongelma:** Docsify-palvelin käynnistyy, mutta sisältö ei lataudu

**Ratkaisu:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Kuvat eivät näy

**Ongelma:** Kuvien kohdalla näkyy rikkinäisen linkin kuvake

**Ratkaisu:**

1. Tarkista, että kuvapolut ovat suhteellisia
2. Varmista, että kuvatiedostot ovat repositoriossa
3. Tyhjennä selaimen välimuisti
4. Varmista, että tiedostopäätteet vastaavat toisiaan (kirjainkoolla on merkitystä joissakin järjestelmissä)

## Data- ja tiedosto-ongelmat

### Tiedostoa ei löydy -virheet

**Ongelma:** `FileNotFoundError` dataa ladattaessa

**Ratkaisu:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### CSV-tiedostojen lukuvirheet

**Ongelma:** Virheitä CSV-tiedostojen lukemisessa

**Ratkaisu:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Muistivirheet suurten aineistojen kanssa

**Ongelma:** `MemoryError` suuria tiedostoja ladattaessa

**Ratkaisu:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Suorituskykyongelmat

### Muistikirja toimii hitaasti

**Ongelma:** Muistikirjat toimivat erittäin hitaasti

**Ratkaisu:**

1. **Käynnistä ydin uudelleen ja tyhjennä tulosteet**
   - Kernel → Restart & Clear Output

2. **Sulje käyttämättömät muistikirjat**

3. **Optimoi koodi:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Ota käyttöön suurten aineistojen otos:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Selain kaatuu

**Ongelma:** Selain kaatuu tai lakkaa vastaamasta

**Ratkaisu:**

1. Sulje käyttämättömät välilehdet
2. Tyhjennä selaimen välimuisti
3. Lisää selaimen muistia (Chrome: `chrome://settings/system`)
4. Käytä sen sijaan JupyterLabia:

```bash
pip install jupyterlab
jupyter lab
```

## Lisäavun saaminen

### Ennen avun pyytämistä

1. Tutustu tähän vianmääritysoppaaseen
2. Hae [GitHub-ongelmat](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Tutustu tiedostoon [INSTALLATION.md](INSTALLATION.md) ja [USAGE.md](USAGE.md)
4. Kokeile etsiä virheilmoitusta verkosta

### Avun pyytäminen

Kun luot ongelmaraportin tai pyydät apua, sisällytä seuraavat tiedot:

1. **Käyttöjärjestelmä**: Windows, macOS tai Linux (mikä jakelu)
2. **Python-versio**: Suorita `python --version`
3. **Virheilmoitus**: Kopioi koko virheilmoitus
4. **Virheen toistamiseen tarvittavat vaiheet**: Mitä teit ennen virheen ilmenemistä
5. **Mitä olet kokeillut**: Ratkaisut, joita olet jo yrittänyt

**Esimerkki:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Yhteisön tukikanavat

- **GitHub-ongelmat**: [Ilmoita toistettavasta oppitunnin tai esimerkin virheestä](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Esitä kurssia tai käyttöönottoa koskevia kysymyksiä niille tarkoitetulla kanavalla](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Kysymys- ja vastausfoorumit](https://docs.microsoft.com/answers/)

### Aiheeseen liittyvä dokumentaatio

- [INSTALLATION.md](INSTALLATION.md) - Käyttöönotto-ohjeet
- [USAGE.md](USAGE.md) - Opetussuunnitelman käyttöohjeet
- [CONTRIBUTING.md](CONTRIBUTING.md) - Ohjeet osallistumiseen
- [README.md](README.md) - Projektin yleiskuvaus

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->