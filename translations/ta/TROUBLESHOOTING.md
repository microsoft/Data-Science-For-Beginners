# சிக்கல்களுக்கான தீர்வு வழிகாட்டி

Data Science for Beginners பாடத்திட்டத்தைப் பயன்படுத்தும்போது நீங்கள் எதிர்கொள்ளக்கூடிய பொதுவான சிக்கல்களுக்கான தீர்வுகளை இந்த வழிகாட்டி வழங்குகிறது.

## உள்ளடக்க அட்டவணை

- [Python மற்றும் Jupyter சிக்கல்கள்](#python-and-jupyter-issues)
- [தொகுப்புகள் மற்றும் சார்புநிலைச் சிக்கல்கள்](#package-and-dependency-issues)
- [Jupyter Notebook சிக்கல்கள்](#jupyter-notebook-issues)
- [வினாடி வினா பயன்பாட்டுச் சிக்கல்கள்](#quiz-application-issues)
- [Git மற்றும் GitHub சிக்கல்கள்](#git-and-github-issues)
- [Docsify ஆவணச் சிக்கல்கள்](#docsify-documentation-issues)
- [தரவு மற்றும் கோப்புச் சிக்கல்கள்](#data-and-file-issues)
- [செயல்திறன் சிக்கல்கள்](#performance-issues)
- [கூடுதல் உதவி பெறுதல்](#getting-additional-help)

## Python மற்றும் Jupyter சிக்கல்கள்

### Python கிடைக்கவில்லை அல்லது தவறான பதிப்பு

**சிக்கல்:** `python: command not found` அல்லது தவறான Python பதிப்பு

**தீர்வு:**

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

**Windows-க்கான தீர்வு:**

1. இதிலிருந்து Python-ஐ மீண்டும் நிறுவவும் [python.org](https://www.python.org/)
2. நிறுவலின்போது, "Add Python to PATH" என்பதைத் தேர்ந்தெடுக்கவும்
3. உங்கள் முனையத்தை மறுதொடக்கம் செய்யவும்/கட்டளை வரி

### மெய்நிகர் சூழலைச் செயல்படுத்துவதில் சிக்கல்கள்

**சிக்கல்:** மெய்நிகர் சூழலைச் செயல்படுத்த முடியவில்லை

**தீர்வு:**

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

**செயல்படுத்தப்பட்டுள்ளதா என்பதைச் சரிபார்க்கவும்:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter கர்னல் சிக்கல்கள்

**சிக்கல்:** "Kernel not found" அல்லது "Kernel keeps dying"

**தீர்வு:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**சிக்கல்:** Jupyter-இல் தவறான Python பதிப்பு

**தீர்வு:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## தொகுப்புகள் மற்றும் சார்புநிலைச் சிக்கல்கள்

### இறக்குமதிப் பிழைகள்

**சிக்கல்:** `ModuleNotFoundError: No module named 'pandas'` (அல்லது பிற தொகுப்புகள்)

**தீர்வு:**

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

### Pip நிறுவல் தோல்விகள்

**சிக்கல்:** `pip install` அனுமதிப் பிழைகளுடன் தோல்வியடைகிறது

**தீர்வு:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**சிக்கல்:** `pip install` SSL சான்றிதழ் பிழைகளுடன் தோல்வியடைகிறது

**தீர்வு:**

கணினி நேரம், ப்ராக்ஸி அமைப்புகள் மற்றும் சான்றிதழ் சங்கிலியைச் சரிபார்க்கவும். நிர்வகிக்கப்படும் நெட்வொர்க்கில் இருந்தால், அங்கீகரிக்கப்பட்ட தொகுப்பு உள்ளமைவு மற்றும் CA சான்றிதழை உங்கள் நிர்வாகியிடம் கேளுங்கள். சான்றிதழ் சரிபார்ப்பை இயக்கத்தில் வைத்திருக்கவும்; தோல்வியடைந்த நம்பகத்தன்மைச் சரிபார்ப்பைத் தவிர்க்க `--trusted-host` பயன்படுத்த வேண்டாம். தனிப்பட்ட தொகுப்புக் களஞ்சிய முகவரிகள் அல்லது நற்சான்றுகளைப் பாடக் கோப்புகளில் நகலெடுக்க வேண்டாம்.

### தொகுப்புப் பதிப்பு முரண்பாடுகள்

**சிக்கல்:** ஒத்துப்போகாத தொகுப்புப் பதிப்புகள்

**தீர்வு:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook சிக்கல்கள்

### Jupyter தொடங்கவில்லை

**சிக்கல்:** `jupyter lab` கட்டளை கிடைக்கவில்லை

**தீர்வு:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook ஏற்றப்படவில்லை அல்லது சேமிக்கப்படவில்லை

**சிக்கல்:** "Notebook failed to load" அல்லது சேமிப்புப் பிழைகள்

**தீர்வு:**

1. கோப்பு அனுமதிகளைச் சரிபார்க்கவும்

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. கோப்பு சேதமடைந்துள்ளதா எனச் சரிபார்க்கவும்

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. உங்கள் பணியின் நகலைச் சேமித்த பிறகு JupyterLab-ஐ மூடி மீண்டும் திறக்கவும். கோப்பே தவறான JSON வடிவத்தில் இருந்தால், உலாவியின் தற்காலிகச் சேமிப்பை அழிப்பதால் அதைச் சரிசெய்ய முடியாது; சேமிக்கப்படாத பணியை மேலெழுதாமல், அசல் களஞ்சியப் பதிப்புடன் ஒப்பிடவும்.

### செல் இயக்கப்படவில்லை

**சிக்கல்:** செல் "In [*]" நிலையில் சிக்கியுள்ளது அல்லது மிக நீண்ட நேரம் எடுக்கிறது

**தீர்வு:**

1. **கர்னலை இடைநிறுத்தவும்**: "Interrupt" பொத்தானைக் கிளிக் செய்யவும் அல்லது அழுத்தவும் `I, I`
2. **கர்னலை மறுதொடக்கம் செய்யவும்**: Kernel மெனு → Restart
3. **முடிவில்லா சுழற்சிகள் உள்ளனவா எனச் சரிபார்க்கவும்** உங்கள் குறியீட்டில்
4. **வெளியீட்டை அழிக்கவும்**: Cell → All Output → Clear

### வரைபடங்கள் காட்டப்படவில்லை

**சிக்கல்:** `matplotlib` வரைபடங்கள் notebook-இல் காட்டப்படவில்லை

**தீர்வு:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**விருப்பத்தேர்வான ஊடாடும் வரைபடங்களுக்கு:** இணக்கமானதை நிறுவவும் `ipympl` பின்வரும் notebook-இல் மட்டும் பயன்படுத்தப்படும் magic-ஐப் பயன்படுத்துவதற்கு முன், உங்கள் சூழலில் backend-ஐ நிறுவவும். வழக்கமான பாடச் சரிபார்ப்புகளுக்கு நிலையான வரைபடங்களே போதுமானவை; இதை நிறுவ வேண்டியதில்லை.

```python
%matplotlib widget
```

## வினாடி வினா பயன்பாட்டுச் சிக்கல்கள்

### npm ci தோல்வியடைகிறது

**சிக்கல்:** இயக்கும்போது பிழைகள் `npm ci`

**தீர்வு:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

களஞ்சியத்தில் சேர்க்கப்பட்டுள்ள lockfile-ஐ அப்படியே வைத்திருக்கவும். சார்புநிலை முரண்பாட்டை மறைக்க அதை நீக்கவோ அல்லது `--legacy-peer-deps` பயன்படுத்தவோ வேண்டாம். பிழை அங்கீகாரம் அல்லது நெட்வொர்க் தொடர்பானதாக இருந்தால், உங்கள் நிறுவனத்தால் அங்கீகரிக்கப்பட்ட தொகுப்பு அமைப்பைப் பயன்படுத்தவும். ஆதரவைக் கோரும்போது, துல்லியமான பிழையையும் இயக்கநேரப் பதிப்புகளையும் குறிப்பிடுங்கள்; ஆனால் டோக்கன்கள் மற்றும் தனிப்பட்ட ஹோஸ்ட் விவரங்களை நீக்கிவிடுங்கள்.

### வினாடி வினா பயன்பாடு தொடங்கவில்லை

**சிக்கல்:** `npm run serve` தோல்வியடைகிறது

**தீர்வு:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### போர்ட் ஏற்கெனவே பயன்பாட்டில் உள்ளது

**சிக்கல்:** வினாடி வினா பயன்பாட்டின் இயல்புநிலை போர்ட்டான 5173 ஏற்கெனவே பயன்பாட்டில் உள்ளது.

**தீர்வு:** Vite காட்டும் முகவரியைப் பயன்படுத்தவும்; அது வேறொரு போர்ட்டைத் தேர்ந்தெடுக்கக்கூடும். அல்லது பயன்படுத்தப்படாத போர்ட்டைத் தெளிவாகத் தேர்ந்தெடுக்கவும். போர்ட்டைக் காலி செய்வதற்காகத் தொடர்பில்லாத பயன்பாட்டை நிறுத்த வேண்டாம்.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### வினாடி வினா ஏற்றப்படவில்லை அல்லது வெற்றுப் பக்கம்

**சிக்கல்:** வினாடி வினா பயன்பாடு ஏற்றப்படுகிறது, ஆனால் வெற்றுப் பக்கத்தைக் காட்டுகிறது

**தீர்வு:**

1. பிழைகள் உள்ளனவா என உலாவி கன்சோலைச் சரிபார்க்கவும் (F12)
2. உலாவியின் தற்காலிகச் சேமிப்பையும் குக்கீகளையும் அழிக்கவும்
3. வேறொரு உலாவியில் முயற்சிக்கவும்
4. JavaScript இயக்கப்பட்டுள்ளதா என்பதை உறுதிப்படுத்தவும்
5. விளம்பரத் தடுப்பான்கள் குறுக்கிடுகின்றனவா எனச் சரிபார்க்கவும்

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git மற்றும் GitHub சிக்கல்கள்

### Git அடையாளம் காணப்படவில்லை

**சிக்கல்:** `git: command not found`

**தீர்வு:**

**Windows:**

- இதிலிருந்து Git-ஐ நிறுவவும் [git-scm.com](https://git-scm.com/)
- நிறுவிய பிறகு முனையத்தை மறுதொடக்கம் செய்யவும்

**macOS:**

> **குறிப்பு:** Homebrew நிறுவப்படவில்லை என்றால், அதை முதலில் நிறுவுவதற்கான வழிமுறைகளைப் பின்பற்றவும் [https://brew.sh/](https://brew.sh/) இல்.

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

### நகலெடுப்பு தோல்வியடைகிறது

**சிக்கல்:** `git clone` அங்கீகாரப் பிழைகளுடன் தோல்வியடைகிறது

**தீர்வு:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### அனுமதி மறுக்கப்பட்டது (publickey)

**சிக்கல்:** SSH விசை அங்கீகாரம் தோல்வியடைகிறது

**தீர்வு:**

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

## Docsify ஆவணச் சிக்கல்கள்

### Docsify கட்டளை கிடைக்கவில்லை

**சிக்கல்:** `docsify: command not found`

**தீர்வு:**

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

### ஆவணம் ஏற்றப்படவில்லை

**சிக்கல்:** Docsify வழங்கப்படுகிறது, ஆனால் உள்ளடக்கம் ஏற்றப்படவில்லை

**தீர்வு:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### படங்கள் காட்டப்படவில்லை

**சிக்கல்:** படங்களுக்குப் பதிலாக உடைந்த இணைப்புக் குறியீடு காட்டப்படுகிறது

**தீர்வு:**

1. படப் பாதைகள் தொடர்புடையவையா எனச் சரிபார்க்கவும்
2. படக் கோப்புகள் களஞ்சியத்தில் உள்ளனவா என உறுதிப்படுத்தவும்
3. உலாவியின் தற்காலிகச் சேமிப்பை அழிக்கவும்
4. கோப்பு நீட்டிப்புகள் பொருந்துகின்றனவா எனச் சரிபார்க்கவும் (சில கணினிகளில் பெரியெழுத்து, சிறியெழுத்து வேறுபாடு முக்கியமானது)

## தரவு மற்றும் கோப்புச் சிக்கல்கள்

### கோப்பு கிடைக்கவில்லை என்ற பிழைகள்

**சிக்கல்:** `FileNotFoundError` தரவை ஏற்றும்போது

**தீர்வு:**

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

### CSV வாசிப்புப் பிழைகள்

**சிக்கல்:** CSV கோப்புகளை வாசிப்பதில் பிழைகள்

**தீர்வு:**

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

### பெரிய தரவுத்தொகுப்புகளால் நினைவகப் பிழைகள்

**சிக்கல்:** `MemoryError` பெரிய கோப்புகளை ஏற்றும்போது

**தீர்வு:**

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

## செயல்திறன் சிக்கல்கள்

### Notebook மெதுவாகச் செயல்படுகிறது

**சிக்கல்:** Notebook-கள் மிகவும் மெதுவாக இயங்குகின்றன

**தீர்வு:**

1. **கர்னலை மறுதொடக்கம் செய்து வெளியீட்டை அழிக்கவும்**
   - Kernel → Restart & Clear Output

2. **பயன்படுத்தாத notebook-களை மூடவும்**

3. **குறியீட்டை மேம்படுத்தவும்:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **பெரிய தரவுத்தொகுப்புகளிலிருந்து மாதிரித் தரவைப் பயன்படுத்தவும்:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### உலாவி செயலிழக்கிறது

**சிக்கல்:** உலாவி செயலிழக்கிறது அல்லது பதிலளிக்காமல் போகிறது

**தீர்வு:**

1. பயன்படுத்தாத தாவல்களை மூடவும்
2. உலாவியின் தற்காலிகச் சேமிப்பை அழிக்கவும்
3. உலாவியின் நினைவகத்தை அதிகரிக்கவும் (Chrome: `chrome://settings/system`)
4. அதற்குப் பதிலாக JupyterLab-ஐப் பயன்படுத்தவும்:

```bash
pip install jupyterlab
jupyter lab
```

## கூடுதல் உதவி பெறுதல்

### உதவி கேட்பதற்கு முன்

1. இந்தச் சிக்கல் தீர்வு வழிகாட்டியைப் பார்க்கவும்
2. தேடவும் [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. பார்க்கவும் [INSTALLATION.md](INSTALLATION.md) மற்றும் [USAGE.md](USAGE.md)
4. பிழைச் செய்தியை இணையத்தில் தேடிப் பார்க்கவும்

### உதவி கேட்பது எப்படி

சிக்கலைப் பதிவு செய்யும்போதோ உதவி கேட்கும்போதோ, பின்வருவனவற்றைச் சேர்க்கவும்:

1. **இயக்க முறைமை**: Windows, macOS அல்லது Linux (எந்த விநியோகம்)
2. **Python பதிப்பு**: இயக்கவும் `python --version`
3. **பிழைச் செய்தி**: முழுப் பிழைச் செய்தியையும் நகலெடுக்கவும்
4. **மீண்டும் உருவாக்குவதற்கான படிகள்**: பிழை ஏற்படுவதற்கு முன் நீங்கள் செய்தவை
5. **நீங்கள் முயற்சித்தவை**: நீங்கள் ஏற்கெனவே முயற்சித்த தீர்வுகள்

**எடுத்துக்காட்டு:**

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

### சமூக வளங்கள்

- **GitHub Issues**: [மீண்டும் உருவாக்கக்கூடிய பாடம் அல்லது மாதிரிப் பிழையைப் புகாரளிக்கவும்](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [பாடம் அல்லது அமைப்பு தொடர்பான கேள்விகளை அதற்கென உள்ள சேனலில் கேளுங்கள்](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [கேள்வி-பதில் மன்றங்கள்](https://docs.microsoft.com/answers/)

### தொடர்புடைய ஆவணங்கள்

- [INSTALLATION.md](INSTALLATION.md) - அமைப்பு வழிமுறைகள்
- [USAGE.md](USAGE.md) - பாடத்திட்டத்தைப் பயன்படுத்துவது எப்படி
- [CONTRIBUTING.md](CONTRIBUTING.md) - பங்களிப்பது எப்படி
- [README.md](README.md) - திட்டத்தின் மேலோட்டம்

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->