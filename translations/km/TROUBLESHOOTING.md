# មគ្គុទ្ទេសក៍ដោះស្រាយបញ្ហា

មគ្គុទ្ទេសក៍នេះផ្តល់ដំណោះស្រាយចំពោះបញ្ហាទូទៅដែលអ្នកអាចជួបប្រទះនៅពេលធ្វើការជាមួយកម្មវិធីសិក្សា Data Science for Beginners។

## តារាងមាតិកា

- [បញ្ហា Python និង Jupyter](#python-and-jupyter-issues)
- [បញ្ហាកញ្ចប់ និងភាពអាស្រ័យ](#package-and-dependency-issues)
- [បញ្ហា Jupyter Notebook](#jupyter-notebook-issues)
- [បញ្ហាកម្មវិធីសំណួរ](#quiz-application-issues)
- [បញ្ហា Git និង GitHub](#git-and-github-issues)
- [បញ្ហាឯកសារ Docsify](#docsify-documentation-issues)
- [បញ្ហាទិន្នន័យ និងឯកសារ](#data-and-file-issues)
- [បញ្ហាដំណើរការ](#performance-issues)
- [ទទួលបានជំនួយបន្ថែម](#getting-additional-help)

## បញ្ហា Python និង Jupyter

### រកមិនឃើញ Python ឬមានកំណែខុស

**បញ្ហា:** `python: command not found` ឬកំណែ Python ខុស

**ដំណោះស្រាយ:**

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

**ដំណោះស្រាយសម្រាប់ Windows:**

1. ដំឡើង Python ឡើងវិញពី [python.org](https://www.python.org/)
2. ក្នុងអំឡុងពេលដំឡើង សូមធីក «Add Python to PATH»
3. ចាប់ផ្តើមស្ថានីយរបស់អ្នកឡើងវិញ/ប្រអប់បញ្ចូលពាក្យបញ្ជា

### បញ្ហាបើកដំណើរការបរិស្ថាននិម្មិត

**បញ្ហា:** មិនអាចបើកដំណើរការបរិស្ថាននិម្មិតបានទេ

**ដំណោះស្រាយ:**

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

**ផ្ទៀងផ្ទាត់ថាបានបើកដំណើរការ:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### បញ្ហា Jupyter Kernel

**បញ្ហា:** «រកមិនឃើញ Kernel» ឬ «Kernel ឈប់ដំណើរការម្តងហើយម្តងទៀត»

**ដំណោះស្រាយ:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**បញ្ហា:** កំណែ Python ខុសនៅក្នុង Jupyter

**ដំណោះស្រាយ:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## បញ្ហាកញ្ចប់ និងភាពអាស្រ័យ

### កំហុសពេលនាំចូល

**បញ្ហា:** `ModuleNotFoundError: No module named 'pandas'` (ឬកញ្ចប់ផ្សេងទៀត)

**ដំណោះស្រាយ:**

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

### ការដំឡើង Pip បរាជ័យ

**បញ្ហា:** `pip install` បរាជ័យដោយសារកំហុសសិទ្ធិប្រើប្រាស់

**ដំណោះស្រាយ:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**បញ្ហា:** `pip install` បរាជ័យដោយសារកំហុសវិញ្ញាបនបត្រ SSL

**ដំណោះស្រាយ:**

ពិនិត្យម៉ោងប្រព័ន្ធ ការកំណត់ប្រូកស៊ី និងខ្សែសង្វាក់វិញ្ញាបនបត្រ។ ប្រសិនបើប្រើបណ្តាញដែលគ្រប់គ្រងដោយស្ថាប័ន សូមសួរអ្នកគ្រប់គ្រងអំពីការកំណត់កញ្ចប់ និងវិញ្ញាបនបត្រ CA ដែលបានអនុម័ត។ សូមទុកការផ្ទៀងផ្ទាត់វិញ្ញាបនបត្រឱ្យបើកដំណើរការ កុំប្រើ `--trusted-host` ដើម្បីរំលងការត្រួតពិនិត្យភាពជឿទុកចិត្តដែលបរាជ័យ។ កុំចម្លងអាសយដ្ឋានមតិព័ត៌មានឯកជន ឬព័ត៌មានសម្ងាត់ទៅក្នុងឯកសារវគ្គសិក្សា។

### កំណែកញ្ចប់មានទំនាស់គ្នា

**បញ្ហា:** កំណែកញ្ចប់មិនឆបគ្នា

**ដំណោះស្រាយ:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## បញ្ហា Jupyter Notebook

### Jupyter មិនចាប់ផ្តើម

**បញ្ហា:** `jupyter lab` រកមិនឃើញពាក្យបញ្ជា

**ដំណោះស្រាយ:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook មិនផ្ទុក ឬរក្សាទុក

**បញ្ហា:** «Notebook មិនអាចផ្ទុកបាន» ឬមានកំហុសពេលរក្សាទុក

**ដំណោះស្រាយ:**

1. ពិនិត្យសិទ្ធិប្រើប្រាស់ឯកសារ

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ពិនិត្យមើលថាឯកសារខូចឬអត់

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. រក្សាទុកច្បាប់ចម្លងការងាររបស់អ្នក រួចបិទ និងបើក JupyterLab ឡើងវិញ។ ប្រសិនបើឯកសារខ្លួនវាមានទម្រង់ JSON មិនត្រឹមត្រូវ ការលុបឃ្លាំងសម្ងាត់កម្មវិធីរុករកនឹងមិនអាចជួសជុលវាបានទេ។ សូមប្រៀបធៀបវាជាមួយកំណែដើមនៅក្នុងឃ្លាំងដោយមិនសរសេរជាន់លើការងារដែលមិនទាន់បានរក្សាទុក។

### ក្រឡាកូដមិនដំណើរការ

**បញ្ហា:** ក្រឡាជាប់គាំងនៅ «In [*]» ឬចំណាយពេលយូរខ្លាំង

**ដំណោះស្រាយ:**

1. **បញ្ឈប់ Kernel**: ចុចប៊ូតុង «Interrupt» ឬចុច `I, I`
2. **ចាប់ផ្តើម Kernel ឡើងវិញ**: ម៉ឺនុយ Kernel → Restart
3. **ពិនិត្យរករង្វិលជុំគ្មានទីបញ្ចប់** នៅក្នុងកូដរបស់អ្នក
4. **សម្អាតលទ្ធផល**: Cell → All Output → Clear

### ក្រាហ្វមិនបង្ហាញ

**បញ្ហា:** `matplotlib` ក្រាហ្វមិនបង្ហាញក្នុង notebook

**ដំណោះស្រាយ:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ក្រាហ្វអន្តរកម្មជាជម្រើស:** ដំឡើង `ipympl` backend ដែលឆបគ្នានៅក្នុងបរិស្ថានរបស់អ្នក មុនពេលប្រើ magic ដែលមានសម្រាប់ notebook តែប៉ុណ្ណោះដូចខាងក្រោម។ ការត្រួតពិនិត្យស្តង់ដាររបស់វគ្គសិក្សាប្រើក្រាហ្វឋិតិវន្ត ហើយមិនត្រូវការវាទេ។

```python
%matplotlib widget
```

## បញ្ហាកម្មវិធីសំណួរ

### npm ci បរាជ័យ

**បញ្ហា:** កំហុសកំឡុងពេល `npm ci`

**ដំណោះស្រាយ:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

រក្សាទុក lockfile ដែលបានដាក់បញ្ចូលក្នុងឃ្លាំង។ កុំលុបវា ឬប្រើ `--legacy-peer-deps` ដើម្បីលាក់បាំងភាពទាស់ទែងគ្នានៃភាពអាស្រ័យ។ ប្រសិនបើកំហុសពាក់ព័ន្ធនឹងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ឬបណ្តាញ សូមប្រើការកំណត់កញ្ចប់ដែលស្ថាប័នរបស់អ្នកបានអនុម័ត។ បញ្ចូលកំហុសពេញលេញ និងកំណែ runtime ក្នុងសំណើសុំជំនួយ ប៉ុន្តែត្រូវដក token និងព័ត៌មានលម្អិតអំពីម៉ាស៊ីនឯកជនចេញ។

### កម្មវិធីសំណួរមិនចាប់ផ្តើម

**បញ្ហា:** `npm run serve` បរាជ័យ

**ដំណោះស្រាយ:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### ច្រកកំពុងត្រូវបានប្រើរួច

**បញ្ហា:** ច្រកលំនាំដើមរបស់កម្មវិធីសំណួរ គឺ 5173 កំពុងត្រូវបានប្រើរួច។

**ដំណោះស្រាយ:** ប្រើអាសយដ្ឋានដែល Vite បង្ហាញ ព្រោះវាអាចជ្រើសច្រកផ្សេងទៀត ឬជ្រើសច្រកដែលមិនទាន់ប្រើដោយផ្ទាល់។ កុំបញ្ឈប់កម្មវិធីផ្សេងដែលមិនពាក់ព័ន្ធ គ្រាន់តែដើម្បីទំនេរច្រកមួយ។

```bash
# From quiz-app
npm run serve -- --port 5174
```

### សំណួរមិនផ្ទុក ឬបង្ហាញទំព័រទទេ

**បញ្ហា:** កម្មវិធីសំណួរផ្ទុកឡើង ប៉ុន្តែបង្ហាញទំព័រទទេ

**ដំណោះស្រាយ:**

1. ពិនិត្យកំហុសនៅក្នុងកុងសូលកម្មវិធីរុករក (F12)
2. សម្អាតឃ្លាំងសម្ងាត់ និងខូគីរបស់កម្មវិធីរុករក
3. សាកល្បងកម្មវិធីរុករកផ្សេង
4. ប្រាកដថា JavaScript បានបើកដំណើរការ
5. ពិនិត្យមើលថាកម្មវិធីទប់ស្កាត់ការផ្សាយពាណិជ្ជកម្មរំខានឬអត់

```bash
# Rebuild the app
npm run build
npm run serve
```

## បញ្ហា Git និង GitHub

### មិនស្គាល់ Git

**បញ្ហា:** `git: command not found`

**ដំណោះស្រាយ:**

**Windows:**

- ដំឡើង Git ពី [git-scm.com](https://git-scm.com/)
- ចាប់ផ្តើមស្ថានីយឡើងវិញបន្ទាប់ពីដំឡើង

**macOS:**

> **ចំណាំ:** ប្រសិនបើអ្នកមិនទាន់បានដំឡើង Homebrew ទេ សូមធ្វើតាមការណែនាំនៅ [https://brew.sh/](https://brew.sh/) ដើម្បីដំឡើងវាជាមុន។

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

### ការក្លូនបរាជ័យ

**បញ្ហា:** `git clone` បរាជ័យដោយសារកំហុសផ្ទៀងផ្ទាត់អត្តសញ្ញាណ

**ដំណោះស្រាយ:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### បដិសេធសិទ្ធិចូលប្រើ (publickey)

**បញ្ហា:** ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណតាម SSH key បរាជ័យ

**ដំណោះស្រាយ:**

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

## បញ្ហាឯកសារ Docsify

### រកមិនឃើញពាក្យបញ្ជា Docsify

**បញ្ហា:** `docsify: command not found`

**ដំណោះស្រាយ:**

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

### ឯកសារមិនផ្ទុក

**បញ្ហា:** Docsify បង្ហាញឯកសារ ប៉ុន្តែខ្លឹមសារមិនផ្ទុក

**ដំណោះស្រាយ:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### រូបភាពមិនបង្ហាញ

**បញ្ហា:** រូបភាពបង្ហាញរូបតំណាងតំណខូច

**ដំណោះស្រាយ:**

1. ពិនិត្យថាផ្លូវទៅកាន់រូបភាពជាផ្លូវធៀប
2. ប្រាកដថាឯកសាររូបភាពមាននៅក្នុងឃ្លាំង
3. សម្អាតឃ្លាំងសម្ងាត់កម្មវិធីរុករក
4. ផ្ទៀងផ្ទាត់ថាកន្ទុយឯកសារត្រូវគ្នា (ប្រព័ន្ធខ្លះប្រកាន់អក្សរធំតូចខុសគ្នា)

## បញ្ហាទិន្នន័យ និងឯកសារ

### កំហុសរកមិនឃើញឯកសារ

**បញ្ហា:** `FileNotFoundError` នៅពេលផ្ទុកទិន្នន័យ

**ដំណោះស្រាយ:**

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

### កំហុសពេលអាន CSV

**បញ្ហា:** កំហុសពេលអានឯកសារ CSV

**ដំណោះស្រាយ:**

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

### កំហុសអង្គចងចាំជាមួយសំណុំទិន្នន័យធំ

**បញ្ហា:** `MemoryError` នៅពេលផ្ទុកឯកសារធំ

**ដំណោះស្រាយ:**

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

## បញ្ហាដំណើរការ

### ដំណើរការ Notebook យឺត

**បញ្ហា:** Notebook ដំណើរការយឺតខ្លាំង

**ដំណោះស្រាយ:**

1. **ចាប់ផ្តើម Kernel ឡើងវិញ និងសម្អាតលទ្ធផល**
   - Kernel → Restart & Clear Output

2. **បិទ notebook ដែលមិនប្រើ**

3. **បង្កើនប្រសិទ្ធភាពកូដ:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **យកសំណាកពីសំណុំទិន្នន័យធំ:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### កម្មវិធីរុករកគាំង

**បញ្ហា:** កម្មវិធីរុករកគាំង ឬឈប់ឆ្លើយតប

**ដំណោះស្រាយ:**

1. បិទផ្ទាំងដែលមិនប្រើ
2. សម្អាតឃ្លាំងសម្ងាត់កម្មវិធីរុករក
3. បង្កើនអង្គចងចាំកម្មវិធីរុករក (Chrome៖ `chrome://settings/system`)
4. ប្រើ JupyterLab ជំនួសវិញ៖

```bash
pip install jupyterlab
jupyter lab
```

## ទទួលបានជំនួយបន្ថែម

### មុនពេលស្នើសុំជំនួយ

1. ពិនិត្យមើលមគ្គុទ្ទេសក៍ដោះស្រាយបញ្ហានេះ
2. ស្វែងរក [បញ្ហានៅលើ GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ពិនិត្យមើល [INSTALLATION.md](INSTALLATION.md) និង [USAGE.md](USAGE.md)
4. សាកល្បងស្វែងរកសារកំហុសតាមអ៊ីនធឺណិត

### របៀបស្នើសុំជំនួយ

នៅពេលបង្កើតបញ្ហា ឬស្នើសុំជំនួយ សូមបញ្ចូលព័ត៌មានដូចខាងក្រោម៖

1. **ប្រព័ន្ធប្រតិបត្តិការ**: Windows, macOS ឬ Linux (ការចែកចាយមួយណា)
2. **កំណែ Python**: ដំណើរការ `python --version`
3. **សារកំហុស**: ចម្លងសារកំហុសទាំងមូល
4. **ជំហានដើម្បីបង្កើតបញ្ហាឡើងវិញ**: អ្វីដែលអ្នកបានធ្វើមុនពេលកំហុសកើតឡើង
5. **អ្វីដែលអ្នកបានសាកល្បង**: ដំណោះស្រាយដែលអ្នកបានសាកល្បងរួចហើយ

**ឧទាហរណ៍:**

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

### ធនធានសហគមន៍

- **បញ្ហានៅលើ GitHub**: [រាយការណ៍កំហុសដែលអាចបង្កើតឡើងវិញបានក្នុងមេរៀន ឬឧទាហរណ៍](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [សួរសំណួរអំពីវគ្គសិក្សា ឬការដំឡើងនៅក្នុងឆានែលដែលបានកំណត់](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [វេទិកាសំណួរ និងចម្លើយ](https://docs.microsoft.com/answers/)

### ឯកសារពាក់ព័ន្ធ

- [INSTALLATION.md](INSTALLATION.md) - ការណែនាំអំពីការដំឡើង
- [USAGE.md](USAGE.md) - របៀបប្រើកម្មវិធីសិក្សា
- [CONTRIBUTING.md](CONTRIBUTING.md) - របៀបចូលរួមចំណែក
- [README.md](README.md) - ទិដ្ឋភាពទូទៅនៃគម្រោង

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->