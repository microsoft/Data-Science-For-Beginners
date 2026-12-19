# ပြဿနာဖြေရှင်းရန် လမ်းညွှန်

ဤလမ်းညွှန်တွင် Data Science for Beginners သင်ရိုးညွှန်းတမ်းကို အသုံးပြုစဉ် ကြုံတွေ့နိုင်သည့် အဖြစ်များသောပြဿနာများအတွက် ဖြေရှင်းနည်းများကို ဖော်ပြထားသည်။

## မာတိကာ

- [Python နှင့် Jupyter ပြဿနာများ](#python-and-jupyter-issues)
- [ပက်ကေ့ဂျ်နှင့် မှီခိုမှုဆိုင်ရာ ပြဿနာများ](#package-and-dependency-issues)
- [Jupyter Notebook ပြဿနာများ](#jupyter-notebook-issues)
- [Quiz အက်ပ် ပြဿနာများ](#quiz-application-issues)
- [Git နှင့် GitHub ပြဿနာများ](#git-and-github-issues)
- [Docsify စာတမ်းပြဿနာများ](#docsify-documentation-issues)
- [ဒေတာနှင့် ဖိုင်ဆိုင်ရာ ပြဿနာများ](#data-and-file-issues)
- [စွမ်းဆောင်ရည်ဆိုင်ရာ ပြဿနာများ](#performance-issues)
- [နောက်ထပ်အကူအညီရယူခြင်း](#getting-additional-help)

## Python နှင့် Jupyter ပြဿနာများ

### Python ကို ရှာမတွေ့ခြင်း သို့မဟုတ် ဗားရှင်းမှားနေခြင်း

**ပြဿနာ:** `python: command not found` သို့မဟုတ် Python ဗားရှင်းမှားနေခြင်း

**ဖြေရှင်းနည်း:**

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

**Windows အတွက် ဖြေရှင်းနည်း:**

1. Python ကို ပြန်လည်ထည့်သွင်းပါ [python.org](https://www.python.org/)
2. ထည့်သွင်းနေစဉ် "Add Python to PATH" ကို အမှန်ခြစ်ပါ
3. သင်၏ terminal ကို ပြန်ဖွင့်ပါ/command prompt

### Virtual Environment ကို အသက်သွင်းရာတွင် ပြဿနာရှိခြင်း

**ပြဿနာ:** Virtual environment ကို အသက်သွင်း၍မရပါ

**ဖြေရှင်းနည်း:**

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

**အသက်သွင်းပြီးကြောင်း အတည်ပြုပါ:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter Kernel ပြဿနာများ

**ပြဿနာ:** "Kernel ကို ရှာမတွေ့ပါ" သို့မဟုတ် "Kernel ဆက်တိုက်ရပ်သွားသည်"

**ဖြေရှင်းနည်း:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**ပြဿနာ:** Jupyter တွင် Python ဗားရှင်းမှားနေခြင်း

**ဖြေရှင်းနည်း:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## ပက်ကေ့ဂျ်နှင့် မှီခိုမှုဆိုင်ရာ ပြဿနာများ

### Import အမှားများ

**ပြဿနာ:** `ModuleNotFoundError: No module named 'pandas'` (သို့မဟုတ် အခြားပက်ကေ့ဂျ်များ)

**ဖြေရှင်းနည်း:**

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

### Pip ထည့်သွင်းမှု မအောင်မြင်ခြင်း

**ပြဿနာ:** `pip install` ခွင့်ပြုချက်ဆိုင်ရာ အမှားများဖြင့် မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**ပြဿနာ:** `pip install` SSL လက်မှတ်အမှားများဖြင့် မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**

စနစ်နာရီ၊ ပရောက်စီဆက်တင်များနှင့် လက်မှတ်ကွင်းဆက်ကို စစ်ဆေးပါ။ စီမံခန့်ခွဲထားသော ကွန်ရက်တွင် အသုံးပြုနေပါက ခွင့်ပြုထားသော ပက်ကေ့ဂျ်ပြင်ဆင်သတ်မှတ်မှုနှင့် CA လက်မှတ်ကို သင့်စီမံခန့်ခွဲသူထံ မေးမြန်းပါ။ လက်မှတ်စစ်ဆေးခြင်းကို ဖွင့်ထားပါ။ မအောင်မြင်သော ယုံကြည်မှုစစ်ဆေးမှုကို ကျော်လွှားရန် `--trusted-host` ကို မသုံးပါနှင့်။ ကိုယ်ပိုင် feed လိပ်စာများ သို့မဟုတ် အထောက်အထားများကို သင်ခန်းစာဖိုင်များထဲသို့ မကူးထည့်ပါနှင့်။

### ပက်ကေ့ဂျ်ဗားရှင်းများ အချင်းချင်းမကိုက်ညီခြင်း

**ပြဿနာ:** ပက်ကေ့ဂျ်ဗားရှင်းများ ကိုက်ညီမှုမရှိခြင်း

**ဖြေရှင်းနည်း:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook ပြဿနာများ

### Jupyter စတင်၍မရခြင်း

**ပြဿနာ:** `jupyter lab` command ကို ရှာမတွေ့ပါ

**ဖြေရှင်းနည်း:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook ကို ဖွင့်၍မရခြင်း သို့မဟုတ် သိမ်း၍မရခြင်း

**ပြဿနာ:** "Notebook ကို ဖွင့်၍မရပါ" သို့မဟုတ် သိမ်းဆည်းမှုဆိုင်ရာ အမှားများ

**ဖြေရှင်းနည်း:**

1. ဖိုင်ခွင့်ပြုချက်များကို စစ်ဆေးပါ

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ဖိုင်ပျက်စီးမှုရှိမရှိ စစ်ဆေးပါ

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. သင့်အလုပ်၏ မိတ္တူကို သိမ်းပြီးနောက် JupyterLab ကို ပိတ်ကာ ပြန်ဖွင့်ပါ။ ဖိုင်ကိုယ်တိုင်က JSON ပုံစံမှန်ကန်မှုမရှိပါက ဘရောက်ဇာ cache ကိုရှင်းလင်းခြင်းဖြင့် ပြုပြင်နိုင်မည်မဟုတ်ပါ။ မသိမ်းရသေးသောအလုပ်ကို မဖျက်မိစေရန် မူရင်း repository ဗားရှင်းနှင့် နှိုင်းယှဉ်ပါ။

### Cell ကို လုပ်ဆောင်၍မရခြင်း

**ပြဿနာ:** Cell သည် "In [*]" တွင် ရပ်နေခြင်း သို့မဟုတ် အလွန်ကြာနေခြင်း

**ဖြေရှင်းနည်း:**

1. **Kernel ကို ရပ်တန့်ပါ**: "Interrupt" ခလုတ်ကို နှိပ်ပါ သို့မဟုတ် `I, I`
2. **Kernel ကို ပြန်လည်စတင်ပါ**: Kernel မီနူး → Restart
3. **အဆုံးမရှိလည်ပတ်မှုများ ရှိမရှိ စစ်ဆေးပါ** သင့်ကုဒ်ထဲတွင်
4. **ရလဒ်ကို ရှင်းလင်းပါ**: Cell → All Output → Clear

### ပုံများ မပေါ်ခြင်း

**ပြဿနာ:** `matplotlib` Notebook ထဲတွင် ပုံများ မပေါ်ပါ

**ဖြေရှင်းနည်း:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ရွေးချယ်အသုံးပြုနိုင်သော အပြန်အလှန်လုပ်ဆောင်နိုင်သည့် ပုံများ:** ကိုက်ညီသော `ipympl` backend ကို သင့်ပတ်ဝန်းကျင်တွင် ထည့်သွင်းပြီးမှ အောက်ပါ notebook သီးသန့် magic ကို အသုံးပြုပါ။ သင်ရိုးညွှန်းတမ်း၏ ပုံမှန်စစ်ဆေးမှုများတွင် တည်ငြိမ်သောပုံများကို အသုံးပြုထားပြီး ၎င်းကို မလိုအပ်ပါ။

```python
%matplotlib widget
```

## Quiz အက်ပ် ပြဿနာများ

### npm ci မအောင်မြင်ခြင်း

**ပြဿနာ:** အမှားများ `npm ci`

**ဖြေရှင်းနည်း:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

repository ထဲတွင် ထည့်သွင်းထားသော lockfile ကို မဖျက်ပါနှင့်။ ၎င်းကို မဖျက်ပါနှင့်၊ မှီခိုမှုပဋိပက္ခကို ဖုံးကွယ်ရန် `--legacy-peer-deps` ကိုလည်း မသုံးပါနှင့်။ အမှားသည် အထောက်အထားစစ်ဆေးခြင်း သို့မဟုတ် ကွန်ရက်ဆိုင်ရာဖြစ်ပါက သင့်အဖွဲ့အစည်းက ခွင့်ပြုထားသော ပက်ကေ့ဂျ်ပြင်ဆင်မှုကို အသုံးပြုပါ။ အကူအညီတောင်းခံရာတွင် အမှားအတိအကျနှင့် runtime ဗားရှင်းများကို ထည့်ပါ၊ သို့သော် တိုကင်များနှင့် ကိုယ်ပိုင် host အသေးစိတ်များကို ဖယ်ရှားပါ။

### Quiz အက်ပ် စတင်၍မရခြင်း

**ပြဿနာ:** `npm run serve` မအောင်မြင်ပါ

**ဖြေရှင်းနည်း:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port ကို အခြားအရာက အသုံးပြုနေခြင်း

**ပြဿနာ:** Quiz အက်ပ်၏ မူလ port ဖြစ်သော 5173 ကို အသုံးပြုနေပြီးဖြစ်သည်။

**ဖြေရှင်းနည်း:** အခြား port ကို ရွေးချယ်ထားနိုင်သည့် Vite က ဖော်ပြသောလိပ်စာကို အသုံးပြုပါ၊ သို့မဟုတ် အသုံးမပြုရသေးသော port တစ်ခုကို ကိုယ်တိုင်ရွေးပါ။ Port လွတ်စေရန် သက်ဆိုင်မှုမရှိသော အက်ပ်တစ်ခုကို မပိတ်ပါနှင့်။

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quiz မတင်နိုင်ခြင်း သို့မဟုတ် စာမျက်နှာအလွတ်ပေါ်ခြင်း

**ပြဿနာ:** Quiz အက်ပ် တင်လာသော်လည်း စာမျက်နှာအလွတ်သာ ပြနေခြင်း

**ဖြေရှင်းနည်း:**

1. ဘရောက်ဇာ console တွင် အမှားများရှိမရှိ စစ်ဆေးပါ (F12)
2. ဘရောက်ဇာ cache နှင့် cookies များကို ရှင်းလင်းပါ
3. အခြားဘရောက်ဇာတစ်ခုကို စမ်းသုံးပါ
4. JavaScript ကို ဖွင့်ထားကြောင်း သေချာပါစေ
5. ကြော်ငြာပိတ်ဆို့သည့် ဆော့ဖ်ဝဲများက အနှောင့်အယှက်ဖြစ်မဖြစ် စစ်ဆေးပါ

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git နှင့် GitHub ပြဿနာများ

### Git ကို အသိအမှတ်မပြုခြင်း

**ပြဿနာ:** `git: command not found`

**ဖြေရှင်းနည်း:**

**Windows:**

- Git ကို ထည့်သွင်းပါ [git-scm.com](https://git-scm.com/)
- ထည့်သွင်းပြီးနောက် terminal ကို ပြန်ဖွင့်ပါ

**macOS:**

> **မှတ်ချက်:** Homebrew ကို မထည့်သွင်းရသေးပါက အောက်ပါညွှန်ကြားချက်များကို လိုက်နာပါ [https://brew.sh/](https://brew.sh/) ၎င်းကို ဦးစွာထည့်သွင်းရန်။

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

### Clone လုပ်၍မရခြင်း

**ပြဿနာ:** `git clone` အထောက်အထားစစ်ဆေးမှုဆိုင်ရာ အမှားများဖြင့် မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### ခွင့်ပြုချက်မရှိပါ (publickey)

**ပြဿနာ:** SSH key အထောက်အထားစစ်ဆေးမှု မအောင်မြင်ခြင်း

**ဖြေရှင်းနည်း:**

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

## Docsify စာတမ်းပြဿနာများ

### Docsify command ကို ရှာမတွေ့ခြင်း

**ပြဿနာ:** `docsify: command not found`

**ဖြေရှင်းနည်း:**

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

### စာတမ်း မတင်နိုင်ခြင်း

**ပြဿနာ:** Docsify စတင်လည်ပတ်သော်လည်း အကြောင်းအရာများ မတင်နိုင်ခြင်း

**ဖြေရှင်းနည်း:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### ပုံများ မပေါ်ခြင်း

**ပြဿနာ:** ပုံများအစား ပျက်နေသောလင့်ခ် အိုင်ကွန်ပေါ်ခြင်း

**ဖြေရှင်းနည်း:**

1. ပုံဖိုင်လမ်းကြောင်းများသည် relative ဖြစ်ကြောင်း စစ်ဆေးပါ
2. repository ထဲတွင် ပုံဖိုင်များ ရှိကြောင်း သေချာပါစေ
3. ဘရောက်ဇာ cache ကို ရှင်းလင်းပါ
4. ဖိုင် extension များ ကိုက်ညီကြောင်း စစ်ဆေးပါ (အချို့စနစ်များတွင် စာလုံးအကြီးအသေးကို ခွဲခြားသည်)

## ဒေတာနှင့် ဖိုင်ဆိုင်ရာ ပြဿနာများ

### ဖိုင်ကို ရှာမတွေ့သည့် အမှားများ

**ပြဿနာ:** `FileNotFoundError` ဒေတာကို ဖတ်သွင်းစဉ်

**ဖြေရှင်းနည်း:**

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

### CSV ဖတ်ရှုမှု အမှားများ

**ပြဿနာ:** CSV ဖိုင်များကို ဖတ်ရာတွင် အမှားများဖြစ်ခြင်း

**ဖြေရှင်းနည်း:**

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

### ဒေတာအစုကြီးများကြောင့် မှတ်ဉာဏ်ဆိုင်ရာ အမှားများဖြစ်ခြင်း

**ပြဿနာ:** `MemoryError` ဖိုင်ကြီးများကို ဖတ်သွင်းစဉ်

**ဖြေရှင်းနည်း:**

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

## စွမ်းဆောင်ရည်ဆိုင်ရာ ပြဿနာများ

### Notebook စွမ်းဆောင်ရည် နှေးကွေးခြင်း

**ပြဿနာ:** Notebook များ အလွန်နှေးကွေးစွာ လည်ပတ်ခြင်း

**ဖြေရှင်းနည်း:**

1. **Kernel ကို ပြန်လည်စတင်ပြီး ရလဒ်များကို ရှင်းလင်းပါ**
   - Kernel → Restart & Clear Output

2. **အသုံးမပြုသော Notebook များကို ပိတ်ပါ**

3. **ကုဒ်ကို အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ပါ:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **ဒေတာအစုကြီးများကို နမူနာယူပါ:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ဘရောက်ဇာ ပျက်သွားခြင်း

**ပြဿနာ:** ဘရောက်ဇာ ပျက်သွားခြင်း သို့မဟုတ် တုံ့ပြန်မှုမရှိတော့ခြင်း

**ဖြေရှင်းနည်း:**

1. အသုံးမပြုသော tab များကို ပိတ်ပါ
2. ဘရောက်ဇာ cache ကို ရှင်းလင်းပါ
3. ဘရောက်ဇာ၏ မှတ်ဉာဏ်အသုံးပြုနိုင်မှုကို တိုးမြှင့်ပါ (Chrome: `chrome://settings/system`)
4. ၎င်းအစား JupyterLab ကို အသုံးပြုပါ။

```bash
pip install jupyterlab
jupyter lab
```

## နောက်ထပ်အကူအညီရယူခြင်း

### အကူအညီမတောင်းမီ

1. ဤပြဿနာဖြေရှင်းရန် လမ်းညွှန်ကို စစ်ဆေးပါ
2. ရှာဖွေပါ [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ပြန်လည်သုံးသပ်ပါ [INSTALLATION.md](INSTALLATION.md) နှင့် [USAGE.md](USAGE.md)
4. အမှားမက်ဆေ့ချ်ကို အွန်လိုင်းတွင် ရှာကြည့်ပါ

### အကူအညီတောင်းခံနည်း

Issue တစ်ခုဖွင့်ခြင်း သို့မဟုတ် အကူအညီတောင်းခံခြင်းပြုလုပ်ရာတွင် အောက်ပါတို့ကို ထည့်သွင်းပါ-

1. **လည်ပတ်မှုစနစ်**: Windows၊ macOS သို့မဟုတ် Linux (မည်သည့်ဖြန့်ချိမှုဗားရှင်းဖြစ်ကြောင်း)
2. **Python ဗားရှင်း**: လုပ်ဆောင်ပါ `python --version`
3. **အမှားမက်ဆေ့ချ်**: အမှားမက်ဆေ့ချ်အပြည့်အစုံကို ကူးယူပါ
4. **ပြန်လည်ဖြစ်ပေါ်စေသည့် အဆင့်များ**: အမှားမဖြစ်မီ သင်လုပ်ဆောင်ခဲ့သည့်အရာ
5. **သင်စမ်းကြည့်ပြီးသည့်အရာများ**: သင်ကြိုးစားပြီးဖြစ်သော ဖြေရှင်းနည်းများ

**ဥပမာ:**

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

### အသိုင်းအဝိုင်း အရင်းအမြစ်များ

- **GitHub Issues**: [ပြန်လည်ဖြစ်ပေါ်စေနိုင်သော သင်ခန်းစာ သို့မဟုတ် နမူနာအမှားကို သတင်းပို့ပါ](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [သီးသန့်ချန်နယ်တွင် သင်ရိုးညွှန်းတမ်း သို့မဟုတ် စနစ်ထည့်သွင်းမှုဆိုင်ရာ မေးခွန်းများ မေးပါ](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [အမေးအဖြေဖိုရမ်များ](https://docs.microsoft.com/answers/)

### ဆက်စပ်စာတမ်းများ

- [INSTALLATION.md](INSTALLATION.md) - စနစ်ထည့်သွင်းရန် ညွှန်ကြားချက်များ
- [USAGE.md](USAGE.md) - သင်ရိုးညွှန်းတမ်းကို အသုံးပြုနည်း
- [CONTRIBUTING.md](CONTRIBUTING.md) - ပါဝင်ကူညီနည်း
- [README.md](README.md) - ပရောဂျက်အကျဉ်းချုပ်

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->