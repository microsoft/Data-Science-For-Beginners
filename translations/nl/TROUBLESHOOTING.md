# Handleiding voor probleemoplossing

Deze handleiding biedt oplossingen voor veelvoorkomende problemen die je kunt tegenkomen tijdens het werken met het lesprogramma Data Science for Beginners.

## Inhoudsopgave

- [Problemen met Python en Jupyter](#python-and-jupyter-issues)
- [Problemen met pakketten en afhankelijkheden](#package-and-dependency-issues)
- [Problemen met Jupyter-notebooks](#jupyter-notebook-issues)
- [Problemen met de quizapp](#quiz-application-issues)
- [Problemen met Git en GitHub](#git-and-github-issues)
- [Problemen met de Docsify-documentatie](#docsify-documentation-issues)
- [Problemen met gegevens en bestanden](#data-and-file-issues)
- [Prestatieproblemen](#performance-issues)
- [Extra hulp krijgen](#getting-additional-help)

## Problemen met Python en Jupyter

### Python niet gevonden of verkeerde versie

**Probleem:** `python: command not found` of verkeerde Python-versie

**Oplossing:**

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

**Oplossing voor Windows:**

1. Installeer Python opnieuw vanaf [python.org](https://www.python.org/)
2. Vink tijdens de installatie "Add Python to PATH" aan
3. Start je terminal opnieuw/opdrachtprompt

### Problemen met het activeren van de virtuele omgeving

**Probleem:** De virtuele omgeving kan niet worden geactiveerd

**Oplossing:**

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

**Controleer of de omgeving is geactiveerd:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemen met de Jupyter-kernel

**Probleem:** "Kernel niet gevonden" of "Kernel blijft vastlopen"

**Oplossing:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Probleem:** Verkeerde Python-versie in Jupyter

**Oplossing:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemen met pakketten en afhankelijkheden

### Importfouten

**Probleem:** `ModuleNotFoundError: No module named 'pandas'` (of andere pakketten)

**Oplossing:**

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

### Mislukte pip-installaties

**Probleem:** `pip install` mislukt vanwege machtigingsfouten

**Oplossing:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Probleem:** `pip install` mislukt vanwege SSL-certificaatfouten

**Oplossing:**

Controleer de systeemklok, proxy-instellingen en certificaatketen. Vraag op een beheerd netwerk je beheerder om de goedgekeurde pakketconfiguratie en het CA-certificaat. Laat certificaatverificatie ingeschakeld; gebruik geen `--trusted-host` om een mislukte vertrouwenscontrole te omzeilen. Kopieer geen adressen van privéfeeds of inloggegevens naar cursusbestanden.

### Conflicten tussen pakketversies

**Probleem:** Niet-compatibele pakketversies

**Oplossing:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemen met Jupyter-notebooks

### Jupyter start niet

**Probleem:** `jupyter lab` opdracht niet gevonden

**Oplossing:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook wordt niet geladen of opgeslagen

**Probleem:** "Notebook kan niet worden geladen" of fouten bij het opslaan

**Oplossing:**

1. Controleer de bestandsmachtigingen

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Controleer of het bestand beschadigd is

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Sla een kopie van je werk op en sluit JupyterLab af en open het opnieuw. Als het bestand zelf ongeldige JSON bevat, kan het wissen van de browsercache dit niet herstellen; vergelijk het met de oorspronkelijke versie in de repository zonder je niet-opgeslagen werk te overschrijven.

### Cel wordt niet uitgevoerd

**Probleem:** Cel blijft hangen op "In [*]" of duurt eindeloos

**Oplossing:**

1. **Onderbreek de kernel**: Klik op de knop "Interrupt" of druk op `I, I`
2. **Start de kernel opnieuw**: Menu Kernel → Restart
3. **Controleer op oneindige lussen** in je code
4. **Wis de uitvoer**: Cel → Alle uitvoer → Wissen

### Grafieken worden niet weergegeven

**Probleem:** `matplotlib` grafieken worden niet weergegeven in het notebook

**Oplossing:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Optionele interactieve grafieken:** installeer de compatibele `ipympl` backend in je omgeving voordat je de volgende magic-opdracht gebruikt, die alleen voor notebooks bedoeld is. Bij de standaardcontroles van de cursus worden statische grafieken gebruikt; daarvoor is deze niet nodig.

```python
%matplotlib widget
```

## Problemen met de quizapp

### npm ci mislukt

**Probleem:** Fouten tijdens `npm ci`

**Oplossing:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Behoud het lockbestand dat is opgenomen in de repository. Verwijder het niet en gebruik geen `--legacy-peer-deps` om een conflict tussen afhankelijkheden te verbergen. Gebruik bij authenticatie- of netwerkproblemen de pakketconfiguratie die door je organisatie is goedgekeurd. Vermeld de exacte foutmelding en runtimeversies in een ondersteuningsverzoek, maar verwijder tokens en gegevens van privéhosts.

### Quizapp start niet

**Probleem:** `npm run serve` mislukt

**Oplossing:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Poort is al in gebruik

**Probleem:** De standaardpoort van de quizapp, 5173, is al in gebruik.

**Oplossing:** Gebruik het adres dat Vite weergeeft; mogelijk kiest Vite een andere poort. Je kunt ook expliciet een ongebruikte poort selecteren. Beëindig geen niet-gerelateerde toepassing alleen om een poort vrij te maken.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quiz wordt niet geladen of pagina is leeg

**Probleem:** De quizapp wordt geladen, maar toont een lege pagina

**Oplossing:**

1. Controleer de browserconsole op fouten (F12)
2. Wis de browsercache en cookies
3. Probeer een andere browser
4. Controleer of JavaScript is ingeschakeld
5. Controleer of adblockers problemen veroorzaken

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemen met Git en GitHub

### Git wordt niet herkend

**Probleem:** `git: command not found`

**Oplossing:**

**Windows:**

- Installeer Git vanaf [git-scm.com](https://git-scm.com/)
- Start de terminal opnieuw na de installatie

**macOS:**

> **Opmerking:** Als Homebrew nog niet is geïnstalleerd, volg je de instructies op [https://brew.sh/](https://brew.sh/) om het eerst te installeren.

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

### Klonen mislukt

**Probleem:** `git clone` mislukt vanwege authenticatiefouten

**Oplossing:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Toegang geweigerd (publickey)

**Probleem:** Authenticatie met SSH-sleutel mislukt

**Oplossing:**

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

## Problemen met de Docsify-documentatie

### Docsify-opdracht niet gevonden

**Probleem:** `docsify: command not found`

**Oplossing:**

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

### Documentatie wordt niet geladen

**Probleem:** Docsify wordt uitgevoerd, maar de inhoud wordt niet geladen

**Oplossing:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Afbeeldingen worden niet weergegeven

**Probleem:** Afbeeldingen tonen een pictogram van een verbroken link

**Oplossing:**

1. Controleer of de afbeeldingspaden relatief zijn
2. Controleer of de afbeeldingsbestanden in de repository aanwezig zijn
3. Wis de browsercache
4. Controleer of de bestandsextensies overeenkomen (op sommige systemen wordt onderscheid gemaakt tussen hoofdletters en kleine letters)

## Problemen met gegevens en bestanden

### Fouten: bestand niet gevonden

**Probleem:** `FileNotFoundError` bij het laden van gegevens

**Oplossing:**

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

### Fouten bij het lezen van CSV-bestanden

**Probleem:** Fouten bij het lezen van CSV-bestanden

**Oplossing:**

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

### Geheugenproblemen bij grote gegevenssets

**Probleem:** `MemoryError` bij het laden van grote bestanden

**Oplossing:**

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

## Prestatieproblemen

### Notebook werkt traag

**Probleem:** Notebooks worden erg traag uitgevoerd

**Oplossing:**

1. **Start de kernel opnieuw en wis de uitvoer**
   - Kernel → Opnieuw starten en uitvoer wissen

2. **Sluit ongebruikte notebooks**

3. **Optimaliseer de code:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Gebruik steekproeven van grote gegevenssets:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Browser loopt vast

**Probleem:** Browser loopt vast of reageert niet meer

**Oplossing:**

1. Sluit ongebruikte tabbladen
2. Wis de browsercache
3. Vergroot het browsergeheugen (Chrome: `chrome://settings/system`)
4. Gebruik in plaats daarvan JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Extra hulp krijgen

### Voordat je om hulp vraagt

1. Raadpleeg deze handleiding voor probleemoplossing
2. Zoek in [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Raadpleeg [INSTALLATION.md](INSTALLATION.md) en [USAGE.md](USAGE.md)
4. Zoek online naar de foutmelding

### Zo vraag je om hulp

Vermeld het volgende wanneer je een issue aanmaakt of om hulp vraagt:

1. **Besturingssysteem**: Windows, macOS of Linux (welke distributie)
2. **Python-versie**: Voer uit `python --version`
3. **Foutmelding**: Kopieer de volledige foutmelding
4. **Stappen om het probleem te reproduceren**: Wat je deed voordat de fout optrad
5. **Wat je hebt geprobeerd**: Oplossingen die je al hebt geprobeerd

**Voorbeeld:**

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

### Hulpbronnen voor de community

- **GitHub Issues**: [Meld een reproduceerbare fout in een les of voorbeeld](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Stel vragen over de cursus of installatie in het daarvoor bestemde kanaal](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A-forums](https://docs.microsoft.com/answers/)

### Gerelateerde documentatie

- [INSTALLATION.md](INSTALLATION.md) - Installatie-instructies
- [USAGE.md](USAGE.md) - Zo gebruik je het lesprogramma
- [CONTRIBUTING.md](CONTRIBUTING.md) - Zo kun je bijdragen
- [README.md](README.md) - Projectoverzicht

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->