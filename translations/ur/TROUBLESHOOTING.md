# مسائل حل کرنے کی رہنما

یہ رہنما ان عام مسائل کے حل فراہم کرتی ہے جن کا سامنا آپ کو Data Science for Beginners نصاب کے ساتھ کام کرتے ہوئے ہو سکتا ہے۔

## فہرستِ مضامین

- [Python اور Jupyter کے مسائل](#python-and-jupyter-issues)
- [پیکیج اور انحصارات کے مسائل](#package-and-dependency-issues)
- [Jupyter Notebook کے مسائل](#jupyter-notebook-issues)
- [کوئز ایپلیکیشن کے مسائل](#quiz-application-issues)
- [Git اور GitHub کے مسائل](#git-and-github-issues)
- [Docsify دستاویزات کے مسائل](#docsify-documentation-issues)
- [ڈیٹا اور فائل کے مسائل](#data-and-file-issues)
- [کارکردگی کے مسائل](#performance-issues)
- [مزید مدد حاصل کرنا](#getting-additional-help)

## Python اور Jupyter کے مسائل

### Python نہیں مل رہا یا غلط ورژن ہے

**مسئلہ:** `python: command not found` یا Python کا غلط ورژن

**حل:**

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

**Windows کا حل:**

1. Python کو یہاں سے دوبارہ انسٹال کریں [python.org](https://www.python.org/)
2. انسٹالیشن کے دوران، "Add Python to PATH" منتخب کریں
3. اپنا ٹرمینل دوبارہ شروع کریں/کمانڈ پرامپٹ

### ورچوئل ماحول فعال کرنے کے مسائل

**مسئلہ:** ورچوئل ماحول فعال نہیں ہو رہا

**حل:**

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

**فعال ہونے کی تصدیق کریں:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter کرنل کے مسائل

**مسئلہ:** "Kernel not found" یا "Kernel keeps dying"

**حل:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**مسئلہ:** Jupyter میں Python کا غلط ورژن

**حل:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## پیکیج اور انحصارات کے مسائل

### امپورٹ کی خرابیاں

**مسئلہ:** `ModuleNotFoundError: No module named 'pandas'` (یا دوسرے پیکیجز)

**حل:**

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

### Pip کی انسٹالیشن میں ناکامیاں

**مسئلہ:** `pip install` اجازت سے متعلق خرابیوں کے ساتھ ناکام ہوتا ہے

**حل:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**مسئلہ:** `pip install` SSL سرٹیفکیٹ کی خرابیوں کے ساتھ ناکام ہوتا ہے

**حل:**

سسٹم کی گھڑی، پراکسی کی ترتیبات اور سرٹیفکیٹ چین چیک کریں۔ منظم نیٹ ورک پر اپنے منتظم سے منظور شدہ پیکیج کی ترتیب اور CA سرٹیفکیٹ کے بارے میں پوچھیں۔ سرٹیفکیٹ کی توثیق فعال رکھیں؛ ناکام اعتماد کی جانچ کو نظرانداز کرنے کے لیے `--trusted-host` استعمال نہ کریں۔ نجی فیڈ کے پتے یا اسناد کورس کی فائلوں میں نقل نہ کریں۔

### پیکیج کے ورژن میں تضادات

**مسئلہ:** پیکیج کے ورژن ایک دوسرے سے مطابقت نہیں رکھتے

**حل:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook کے مسائل

### Jupyter شروع نہیں ہو رہا

**مسئلہ:** `jupyter lab` کمانڈ نہیں مل رہی

**حل:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook لوڈ یا محفوظ نہیں ہو رہا

**مسئلہ:** "Notebook failed to load" یا محفوظ کرنے میں خرابیاں

**حل:**

1. فائل کی اجازتیں چیک کریں

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. فائل خراب ہونے کی جانچ کریں

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. اپنے کام کی ایک نقل محفوظ کرنے کے بعد JupyterLab بند کرکے دوبارہ کھولیں۔ اگر فائل خود درست JSON نہیں ہے تو براؤزر کیش صاف کرنے سے اس کی مرمت نہیں ہوگی؛ اپنے غیر محفوظ شدہ کام کو بدلے بغیر اس کا موازنہ اصل repository کے ورژن سے کریں۔

### سیل پر عمل نہیں ہو رہا

**مسئلہ:** سیل "In پر اٹکا ہوا [*]" یا بہت دیر لے رہا ہے

**حل:**

1. **کرنل کو روکیں**: "Interrupt" بٹن پر کلک کریں یا دبائیں `I, I`
2. **کرنل دوبارہ شروع کریں**: Kernel مینو → Restart
3. **لامتناہی لوپس کی جانچ کریں** اپنے کوڈ میں
4. **آؤٹ پٹ صاف کریں**: Cell → All Output → Clear

### پلاٹس دکھائی نہیں دے رہے

**مسئلہ:** `matplotlib` پلاٹس نوٹ بک میں نہیں دکھتے

**حل:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**اختیاری انٹرایکٹو پلاٹس:** مطابقت رکھنے والا انسٹال کریں `ipympl` مندرجہ ذیل صرف نوٹ بک کے لیے مخصوص magic استعمال کرنے سے پہلے اپنے ماحول میں backend انسٹال کریں۔ کورس کی معیاری جانچ میں جامد پلاٹس استعمال ہوتے ہیں اور اس کی ضرورت نہیں ہوتی۔

```python
%matplotlib widget
```

## کوئز ایپلیکیشن کے مسائل

### npm ci ناکام ہو رہا ہے

**مسئلہ:** کے دوران خرابیاں `npm ci`

**حل:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

ریپوزٹری میں شامل lockfile برقرار رکھیں۔ اسے حذف نہ کریں اور نہ ہی انحصار کے تضاد کو چھپانے کے لیے استعمال کریں `--legacy-peer-deps` اگر خرابی توثیق یا نیٹ ورک سے متعلق ہو تو اپنی تنظیم کی منظور شدہ پیکیج ترتیب استعمال کریں۔ مدد کی درخواست میں مکمل خرابی اور runtime کے ورژن شامل کریں، لیکن ٹوکن اور نجی میزبان کی تفصیلات ہٹا دیں۔

### کوئز ایپ شروع نہیں ہو رہی

**مسئلہ:** `npm run serve` ناکام ہوتا ہے

**حل:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### پورٹ پہلے سے استعمال میں ہے

**مسئلہ:** کوئز ایپ کا طے شدہ پورٹ، 5173، پہلے سے استعمال میں ہے۔

**حل:** Vite کے دکھائے ہوئے پتے کا استعمال کریں، جو کوئی دوسرا پورٹ منتخب کر سکتا ہے، یا واضح طور پر کوئی غیر استعمال شدہ پورٹ منتخب کریں۔ صرف پورٹ خالی کرنے کے لیے کسی غیر متعلقہ ایپلیکیشن کو بند نہ کریں۔

```bash
# From quiz-app
npm run serve -- --port 5174
```

### کوئز لوڈ نہیں ہو رہا یا صفحہ خالی ہے

**مسئلہ:** کوئز ایپ لوڈ ہوتی ہے لیکن صفحہ خالی دکھاتی ہے

**حل:**

1. غلطیوں کے لیے براؤزر کنسول چیک کریں (F12)
2. براؤزر کیش اور کوکیز صاف کریں
3. کوئی دوسرا براؤزر آزمائیں
4. یقینی بنائیں کہ JavaScript فعال ہے
5. دیکھیں کہ اشتہار روکنے والے ایکسٹینشن رکاوٹ تو نہیں بن رہے

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git اور GitHub کے مسائل

### Git کی شناخت نہیں ہو رہی

**مسئلہ:** `git: command not found`

**حل:**

**Windows:**

- Git یہاں سے انسٹال کریں [git-scm.com](https://git-scm.com/)
- انسٹالیشن کے بعد ٹرمینل دوبارہ شروع کریں

**macOS:**

> **نوٹ:** اگر Homebrew انسٹال نہیں ہے تو اسے پہلے انسٹال کرنے کے لیے یہاں دی گئی ہدایات پر عمل کریں [https://brew.sh/](https://brew.sh/) تاکہ اسے پہلے انسٹال کیا جا سکے۔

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

### کلون ناکام ہو رہا ہے

**مسئلہ:** `git clone` توثیق کی خرابیوں کے ساتھ ناکام ہوتا ہے

**حل:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### اجازت مسترد ہوئی (publickey)

**مسئلہ:** SSH کلید کی توثیق ناکام ہو رہی ہے

**حل:**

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

## Docsify دستاویزات کے مسائل

### Docsify کمانڈ نہیں مل رہی

**مسئلہ:** `docsify: command not found`

**حل:**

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

### دستاویزات لوڈ نہیں ہو رہیں

**مسئلہ:** Docsify چل رہا ہے لیکن مواد لوڈ نہیں ہوتا

**حل:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### تصاویر دکھائی نہیں دے رہیں

**مسئلہ:** تصاویر کے بجائے ٹوٹے ہوئے لنک کا نشان دکھائی دیتا ہے

**حل:**

1. یقینی بنائیں کہ تصاویر کے راستے نسبتی ہیں
2. یقینی بنائیں کہ تصویری فائلیں ریپوزٹری میں موجود ہیں
3. براؤزر کیش صاف کریں
4. تصدیق کریں کہ فائل کی توسیعات مطابقت رکھتی ہیں (کچھ سسٹمز پر حروف کے بڑے یا چھوٹے ہونے میں فرق اہم ہوتا ہے)

## ڈیٹا اور فائل کے مسائل

### فائل نہیں ملنے کی خرابیاں

**مسئلہ:** `FileNotFoundError` ڈیٹا لوڈ کرتے وقت

**حل:**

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

### CSV پڑھنے میں خرابیاں

**مسئلہ:** CSV فائلیں پڑھنے میں خرابیاں

**حل:**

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

### بڑے ڈیٹاسیٹس کے ساتھ میموری کی خرابیاں

**مسئلہ:** `MemoryError` بڑی فائلیں لوڈ کرتے وقت

**حل:**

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

## کارکردگی کے مسائل

### نوٹ بک کی کارکردگی سست ہے

**مسئلہ:** نوٹ بکس بہت آہستہ چلتی ہیں

**حل:**

1. **کرنل دوبارہ شروع کریں اور آؤٹ پٹ صاف کریں**
   - Kernel → Restart & Clear Output

2. **استعمال نہ ہونے والی نوٹ بکس بند کریں**

3. **کوڈ کو بہتر بنائیں:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **بڑے ڈیٹاسیٹس کا نمونہ استعمال کریں:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### براؤزر کریش ہو جاتا ہے

**مسئلہ:** براؤزر کریش ہو جاتا ہے یا جواب دینا بند کر دیتا ہے

**حل:**

1. استعمال نہ ہونے والے ٹیب بند کریں
2. براؤزر کیش صاف کریں
3. براؤزر کی میموری بڑھائیں (Chrome: `chrome://settings/system`)
4. اس کے بجائے JupyterLab استعمال کریں:

```bash
pip install jupyterlab
jupyter lab
```

## مزید مدد حاصل کرنا

### مدد مانگنے سے پہلے

1. مسائل حل کرنے کی یہ رہنما دیکھیں
2. تلاش کریں [GitHub کے مسائل](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. دیکھیں [INSTALLATION.md](INSTALLATION.md) اور [USAGE.md](USAGE.md)
4. خرابی کے پیغام کو آن لائن تلاش کرنے کی کوشش کریں

### مدد کیسے مانگیں

مسئلہ درج کرتے یا مدد مانگتے وقت یہ معلومات شامل کریں:

1. **آپریٹنگ سسٹم**: Windows، macOS یا Linux (کون سی تقسیم)
2. **Python کا ورژن**: چلائیں `python --version`
3. **خرابی کا پیغام**: خرابی کا مکمل پیغام نقل کریں
4. **خرابی دوبارہ پیدا کرنے کے مراحل**: خرابی پیش آنے سے پہلے آپ نے کیا کیا
5. **آپ نے کیا کوشش کی ہے**: وہ حل جو آپ پہلے ہی آزما چکے ہیں

**مثال:**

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

### کمیونٹی کے وسائل

- **GitHub کے مسائل**: [سبق یا نمونے میں دوبارہ پیدا کی جا سکنے والی خرابی کی رپورٹ کریں](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [کورس یا سیٹ اپ سے متعلق سوالات مخصوص چینل میں پوچھیں](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [سوال و جواب کے فورمز](https://docs.microsoft.com/answers/)

### متعلقہ دستاویزات

- [INSTALLATION.md](INSTALLATION.md) - سیٹ اپ کی ہدایات
- [USAGE.md](USAGE.md) - نصاب استعمال کرنے کا طریقہ
- [CONTRIBUTING.md](CONTRIBUTING.md) - تعاون کرنے کا طریقہ
- [README.md](README.md) - پروجیکٹ کا جائزہ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->