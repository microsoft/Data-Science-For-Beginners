# Mwongozo wa Kutatua Matatizo

Mwongozo huu unatoa suluhisho kwa matatizo ya kawaida unayoweza kukumbana nayo unapotumia mtaala wa Data Science for Beginners.

## Yaliyomo

- [Matatizo ya Python na Jupyter](#python-and-jupyter-issues)
- [Matatizo ya Vifurushi na Mahitaji Tegemezi](#package-and-dependency-issues)
- [Matatizo ya Daftari la Jupyter](#jupyter-notebook-issues)
- [Matatizo ya Programu ya Maswali](#quiz-application-issues)
- [Matatizo ya Git na GitHub](#git-and-github-issues)
- [Matatizo ya Nyaraka za Docsify](#docsify-documentation-issues)
- [Matatizo ya Data na Faili](#data-and-file-issues)
- [Matatizo ya Utendaji](#performance-issues)
- [Kupata Usaidizi wa Ziada](#getting-additional-help)

## Matatizo ya Python na Jupyter

### Python Haipatikani au Toleo Si Sahihi

**Tatizo:** `python: command not found` au toleo lisilo sahihi la Python

**Suluhisho:**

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

**Suluhisho la Windows:**

1. Sakinisha upya Python kutoka [python.org](https://www.python.org/)
2. Wakati wa usakinishaji, chagua "Add Python to PATH"
3. Washa upya terminal yako/au kidokezo cha amri

### Matatizo ya Kuwasha Mazingira Pepe

**Tatizo:** Mazingira pepe hayawashwi

**Suluhisho:**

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

**Thibitisha kuwa yamewashwa:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Matatizo ya Kernel ya Jupyter

**Tatizo:** "Kernel haijapatikana" au "Kernel huacha kufanya kazi mara kwa mara"

**Suluhisho:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Tatizo:** Toleo lisilo sahihi la Python katika Jupyter

**Suluhisho:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Matatizo ya Vifurushi na Mahitaji Tegemezi

### Hitilafu za Uingizaji

**Tatizo:** `ModuleNotFoundError: No module named 'pandas'` (au vifurushi vingine)

**Suluhisho:**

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

### Hitilafu za Usakinishaji wa Pip

**Tatizo:** `pip install` inafeli kwa sababu ya hitilafu za ruhusa

**Suluhisho:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Tatizo:** `pip install` inafeli kwa sababu ya hitilafu za cheti cha SSL

**Suluhisho:**

Angalia saa ya mfumo, mipangilio ya proksi na msururu wa vyeti. Kwenye mtandao unaosimamiwa, muulize msimamizi wako kuhusu usanidi wa vifurushi na cheti cha CA kilichoidhinishwa. Acha uthibitishaji wa vyeti ukiwa umewashwa; usitumie `--trusted-host` ili kukwepa ukaguzi wa uaminifu unaofeli. Usiweke anwani za mipasho binafsi au vitambulisho kwenye faili za kozi.

### Migongano ya Toleo la Kifurushi

**Tatizo:** Matoleo ya vifurushi yasiyooana

**Suluhisho:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Matatizo ya Daftari la Jupyter

### Jupyter Haianzi

**Tatizo:** `jupyter lab` amri haipatikani

**Suluhisho:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Daftari Halipakii au Kuhifadhi

**Tatizo:** "Daftari limeshindwa kupakiwa" au hitilafu za kuhifadhi

**Suluhisho:**

1. Angalia ruhusa za faili

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Angalia kama faili imeharibika

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Funga na ufungue tena JupyterLab baada ya kuhifadhi nakala ya kazi yako. Ikiwa faili yenyewe si JSON halali, kufuta akiba ya kivinjari hakutarekebisha tatizo; ilinganishe na toleo asili la hazina bila kubatilisha kazi ambayo bado hujahifadhi.

### Seli Haitekelezwi

**Tatizo:** Seli imekwama kwenye "In [*]" au inachukua muda mrefu sana

**Suluhisho:**

1. **Sitisha kernel**: Bofya kitufe cha "Interrupt" au bonyeza `I, I`
2. **Anzisha upya kernel**: Menyu ya Kernel → Restart
3. **Angalia kama kuna mizunguko isiyoisha** kwenye msimbo wako
4. **Futa matokeo**: Seli → Matokeo Yote → Futa

### Michoro Haionekani

**Tatizo:** `matplotlib` michoro haionekani kwenye daftari

**Suluhisho:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Michoro shirikishi ya hiari:** sakinisha kifurushi kinachooana cha `ipympl` backend katika mazingira yako kabla ya kutumia amri ya magic ifuatayo, ambayo ni ya daftari pekee. Ukaguzi wa kawaida wa kozi hutumia michoro tuli na hauhitaji kifurushi hicho.

```python
%matplotlib widget
```

## Matatizo ya Programu ya Maswali

### npm ci Inafeli

**Tatizo:** Hitilafu wakati wa `npm ci`

**Suluhisho:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Hifadhi faili ya lock iliyojumuishwa kwenye hazina. Usiifute wala kutumia `--legacy-peer-deps` kuficha mgongano wa vitegemezi. Ikiwa hitilafu inahusu uthibitishaji au mtandao, tumia usanidi wa vifurushi ulioidhinishwa na shirika lako. Jumuisha ujumbe kamili wa hitilafu na matoleo ya mazingira ya utekelezaji unapoomba usaidizi, lakini ondoa tokeni na maelezo ya wapangishaji binafsi.

### Programu ya Maswali Haianzi

**Tatizo:** `npm run serve` inafeli

**Suluhisho:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Lango Tayari Linatumika

**Tatizo:** Lango chaguomsingi la programu ya maswali, 5173, tayari linatumika.

**Suluhisho:** Tumia anwani iliyoonyeshwa na Vite, ambayo inaweza kuchagua lango jingine, au uchague mwenyewe lango lisilotumika. Usizime programu isiyohusiana ili tu kuachia lango.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Maswali Hayapaki au Ukurasa Ni Tupu

**Tatizo:** Programu ya maswali inapakia lakini inaonyesha ukurasa tupu

**Suluhisho:**

1. Angalia hitilafu kwenye dashibodi ya kivinjari (F12)
2. Futa akiba na vidakuzi vya kivinjari
3. Jaribu kivinjari kingine
4. Hakikisha JavaScript imewashwa
5. Angalia kama vizuia matangazo vinasababisha hitilafu

```bash
# Rebuild the app
npm run build
npm run serve
```

## Matatizo ya Git na GitHub

### Git Haitambuliki

**Tatizo:** `git: command not found`

**Suluhisho:**

**Windows:**

- Sakinisha Git kutoka [git-scm.com](https://git-scm.com/)
- Washa upya terminal baada ya usakinishaji

**macOS:**

> **Dokezo:** Ikiwa huna Homebrew iliyosakinishwa, fuata maagizo kwenye [https://brew.sh/](https://brew.sh/) ili uisakinishe kwanza.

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

### Kushindwa Kufanya Clone

**Tatizo:** `git clone` inafeli kwa hitilafu za uthibitishaji

**Suluhisho:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Ruhusa Imekataliwa (publickey)

**Tatizo:** Uthibitishaji wa funguo za SSH unafeli

**Suluhisho:**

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

## Matatizo ya Nyaraka za Docsify

### Amri ya Docsify Haipatikani

**Tatizo:** `docsify: command not found`

**Suluhisho:**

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

### Nyaraka Hazipakii

**Tatizo:** Docsify inaendesha lakini maudhui hayapaki

**Suluhisho:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Picha Hazionekani

**Tatizo:** Picha zinaonyesha ikoni ya kiungo kilichovunjika

**Suluhisho:**

1. Hakikisha njia za picha ni za kulingana
2. Hakikisha faili za picha zipo kwenye hazina
3. Futa akiba ya kivinjari
4. Thibitisha kuwa viendelezi vya faili vinafanana (huathiriwa na herufi kubwa na ndogo kwenye baadhi ya mifumo)

## Matatizo ya Data na Faili

### Hitilafu za Faili Kutopatikana

**Tatizo:** `FileNotFoundError` wakati wa kupakia data

**Suluhisho:**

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

### Hitilafu za Kusoma CSV

**Tatizo:** Hitilafu za kusoma faili za CSV

**Suluhisho:**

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

### Hitilafu za Kumbukumbu zenye Seti Kubwa za Data

**Tatizo:** `MemoryError` wakati wa kupakia faili kubwa

**Suluhisho:**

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

## Matatizo ya Utendaji

### Utendaji Polepole wa Daftari

**Tatizo:** Madaftari yanafanya kazi polepole sana

**Suluhisho:**

1. **Anzisha upya kernel na ufute matokeo**
   - Kernel → Anzisha Upya na Futa Matokeo

2. **Funga madaftari usiyotumia**

3. **Boresha msimbo:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Chukua sampuli za seti kubwa za data:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Kivinjari Kuacha Kufanya Kazi

**Tatizo:** Kivinjari huacha kufanya kazi au hakijibu

**Suluhisho:**

1. Funga vichupo usivyotumia
2. Futa akiba ya kivinjari
3. Ongeza kumbukumbu ya kivinjari (Chrome: `chrome://settings/system`)
4. Tumia JupyterLab badala yake:

```bash
pip install jupyterlab
jupyter lab
```

## Kupata Usaidizi wa Ziada

### Kabla ya Kuomba Usaidizi

1. Angalia mwongozo huu wa utatuzi wa matatizo
2. Tafuta katika [Masuala ya GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Kagua [INSTALLATION.md](INSTALLATION.md) na [USAGE.md](USAGE.md)
4. Jaribu kutafuta ujumbe wa hitilafu mtandaoni

### Jinsi ya Kuomba Usaidizi

Unapowasilisha suala au kuomba usaidizi, jumuisha:

1. **Mfumo wa Uendeshaji**: Windows, macOS, au Linux (na usambazaji wake)
2. **Toleo la Python**: Endesha `python --version`
3. **Ujumbe wa Hitilafu**: Nakili ujumbe kamili wa hitilafu
4. **Hatua za Kurudia Tatizo**: Ulichofanya kabla ya kutokea kwa hitilafu
5. **Ulichokwisha Jaribu**: Suluhisho ambazo tayari umejaribu

**Mfano:**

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

### Rasilimali za Jumuiya

- **Masuala ya GitHub**: [Ripoti hitilafu inayoweza kurudiwa katika somo au sampuli](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Uliza maswali kuhusu kozi au usanidi kwenye chaneli maalum](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Mijadala ya Maswali na Majibu](https://docs.microsoft.com/answers/)

### Nyaraka Zinazohusiana

- [INSTALLATION.md](INSTALLATION.md) - Maagizo ya usanidi
- [USAGE.md](USAGE.md) - Jinsi ya kutumia mtaala
- [CONTRIBUTING.md](CONTRIBUTING.md) - Jinsi ya kuchangia
- [README.md](README.md) - Muhtasari wa mradi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->