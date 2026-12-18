# সমস্যা সমাধান নির্দেশিকা

এই নির্দেশিকায় Data Science for Beginners পাঠ্যক্রম নিয়ে কাজ করার সময় হতে পারে এমন সাধারণ সমস্যার সমাধান দেওয়া হয়েছে।

## সূচিপত্র

- [Python ও Jupyter-সংক্রান্ত সমস্যা](#python-and-jupyter-issues)
- [প্যাকেজ ও নির্ভরতা-সংক্রান্ত সমস্যা](#package-and-dependency-issues)
- [Jupyter Notebook-সংক্রান্ত সমস্যা](#jupyter-notebook-issues)
- [কুইজ অ্যাপ্লিকেশন-সংক্রান্ত সমস্যা](#quiz-application-issues)
- [Git ও GitHub-সংক্রান্ত সমস্যা](#git-and-github-issues)
- [Docsify ডকুমেন্টেশন-সংক্রান্ত সমস্যা](#docsify-documentation-issues)
- [ডেটা ও ফাইল-সংক্রান্ত সমস্যা](#data-and-file-issues)
- [কর্মক্ষমতা-সংক্রান্ত সমস্যা](#performance-issues)
- [অতিরিক্ত সহায়তা পাওয়া](#getting-additional-help)

## Python ও Jupyter-সংক্রান্ত সমস্যা

### Python খুঁজে পাওয়া যাচ্ছে না বা ভুল সংস্করণ

**সমস্যা:** `python: command not found` অথবা Python-এর ভুল সংস্করণ

**সমাধান:**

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

**Windows-এর সমাধান:**

1. Python পুনরায় ইনস্টল করুন এখান থেকে [python.org](https://www.python.org/)
2. ইনস্টলেশনের সময়, “Add Python to PATH” নির্বাচন করুন
3. আপনার টার্মিনাল পুনরায় চালু করুন/কমান্ড প্রম্পট

### ভার্চুয়াল পরিবেশ সক্রিয় করার সমস্যা

**সমস্যা:** ভার্চুয়াল পরিবেশ সক্রিয় হচ্ছে না

**সমাধান:**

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

**সক্রিয় হয়েছে কি না যাচাই করুন:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter কার্নেল-সংক্রান্ত সমস্যা

**সমস্যা:** “কার্নেল খুঁজে পাওয়া যায়নি” অথবা “কার্নেল বারবার বন্ধ হয়ে যাচ্ছে”

**সমাধান:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**সমস্যা:** Jupyter-এ Python-এর ভুল সংস্করণ

**সমাধান:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## প্যাকেজ ও নির্ভরতা-সংক্রান্ত সমস্যা

### ইমপোর্ট-সংক্রান্ত ত্রুটি

**সমস্যা:** `ModuleNotFoundError: No module named 'pandas'` (অথবা অন্যান্য প্যাকেজ)

**সমাধান:**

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

### Pip ইনস্টলেশন ব্যর্থতা

**সমস্যা:** `pip install` অনুমতি-সংক্রান্ত ত্রুটিসহ ব্যর্থ হয়

**সমাধান:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**সমস্যা:** `pip install` SSL সার্টিফিকেট-সংক্রান্ত ত্রুটিসহ ব্যর্থ হয়

**সমাধান:**

সিস্টেমের ঘড়ি, প্রক্সি সেটিংস এবং সার্টিফিকেটের চেইন পরীক্ষা করুন। পরিচালিত নেটওয়ার্কে থাকলে, অনুমোদিত প্যাকেজ কনফিগারেশন ও CA সার্টিফিকেটের জন্য আপনার প্রশাসকের সঙ্গে যোগাযোগ করুন। সার্টিফিকেট যাচাইকরণ চালু রাখুন; ব্যর্থ ট্রাস্ট যাচাই এড়াতে `--trusted-host` ব্যবহার করবেন না। কোর্সের ফাইলে ব্যক্তিগত ফিডের ঠিকানা বা পরিচয়পত্র কপি করবেন না।

### প্যাকেজ সংস্করণের অসামঞ্জস্য

**সমস্যা:** প্যাকেজের অসামঞ্জস্যপূর্ণ সংস্করণ

**সমাধান:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook-সংক্রান্ত সমস্যা

### Jupyter চালু হচ্ছে না

**সমস্যা:** `jupyter lab` কমান্ড খুঁজে পাওয়া যাচ্ছে না

**সমাধান:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### নোটবুক লোড বা সংরক্ষণ হচ্ছে না

**সমস্যা:** “নোটবুক লোড হতে ব্যর্থ হয়েছে” বা সংরক্ষণ-সংক্রান্ত ত্রুটি

**সমাধান:**

1. ফাইলের অনুমতি পরীক্ষা করুন

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ফাইলটি নষ্ট হয়েছে কি না পরীক্ষা করুন

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. আপনার কাজের একটি কপি সংরক্ষণ করার পর JupyterLab বন্ধ করে আবার খুলুন। ফাইলটি নিজেই অবৈধ JSON হলে, ব্রাউজারের ক্যাশে খালি করে সেটি মেরামত হবে না; আপনার অসংরক্ষিত কাজের ওপর লিখে না দিয়ে মূল রিপোজিটরির সংস্করণের সঙ্গে তুলনা করুন।

### সেল চালানো যাচ্ছে না

**সমস্যা:** সেলটি “In [*]” অবস্থায় আটকে আছে বা চালাতে অনেক সময় নিচ্ছে

**সমাধান:**

1. **কার্নেল থামান**: “Interrupt” বোতামে ক্লিক করুন অথবা চাপুন `I, I`
2. **কার্নেল পুনরায় চালু করুন**: Kernel মেনু → Restart
3. **অসীম লুপ আছে কি না পরীক্ষা করুন** আপনার কোডে
4. **আউটপুট মুছুন**: Cell → All Output → Clear

### প্লট দেখা যাচ্ছে না

**সমস্যা:** `matplotlib` নোটবুকে প্লট দেখা যাচ্ছে না

**সমাধান:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ঐচ্ছিক ইন্টারেক্টিভ প্লট:** সামঞ্জস্যপূর্ণটি ইনস্টল করুন `ipympl` নিচের শুধু-নোটবুকের ম্যাজিক ব্যবহার করার আগে আপনার পরিবেশে ব্যাকএন্ডটি ইনস্টল করুন। কোর্সের সাধারণ যাচাইয়ে স্থির প্লট ব্যবহার করা হয় এবং এর প্রয়োজন নেই।

```python
%matplotlib widget
```

## কুইজ অ্যাপ্লিকেশন-সংক্রান্ত সমস্যা

### npm ci ব্যর্থ হয়

**সমস্যা:** চালানোর সময় ত্রুটি `npm ci`

**সমাধান:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

রিপোজিটরিতে থাকা lockfile অক্ষত রাখুন। নির্ভরতার দ্বন্দ্ব আড়াল করতে এটি মুছবেন না বা `--legacy-peer-deps` ব্যবহার করবেন না। ত্রুটিটি প্রমাণীকরণ বা নেটওয়ার্ক-সংক্রান্ত হলে, আপনার প্রতিষ্ঠানের অনুমোদিত প্যাকেজ সেটআপ ব্যবহার করুন। সহায়তার অনুরোধে নির্দিষ্ট ত্রুটি এবং রানটাইমের সংস্করণগুলো উল্লেখ করুন, তবে টোকেন ও ব্যক্তিগত হোস্টের বিবরণ সরিয়ে দিন।

### কুইজ অ্যাপ চালু হচ্ছে না

**সমস্যা:** `npm run serve` ব্যর্থ হয়

**সমাধান:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### পোর্ট আগে থেকেই ব্যবহৃত হচ্ছে

**সমস্যা:** কুইজ অ্যাপের ডিফল্ট পোর্ট 5173 আগে থেকেই ব্যবহৃত হচ্ছে।

**সমাধান:** Vite যে ঠিকানাটি দেখায় সেটি ব্যবহার করুন—এটি অন্য পোর্ট বেছে নিতে পারে—অথবা স্পষ্টভাবে অব্যবহৃত পোর্ট নির্বাচন করুন। শুধু পোর্ট খালি করার জন্য সম্পর্কহীন কোনো অ্যাপ্লিকেশন বন্ধ করবেন না।

```bash
# From quiz-app
npm run serve -- --port 5174
```

### কুইজ লোড হচ্ছে না বা পৃষ্ঠা ফাঁকা

**সমস্যা:** কুইজ অ্যাপ লোড হয়, কিন্তু ফাঁকা পৃষ্ঠা দেখায়

**সমাধান:**

1. ত্রুটির জন্য ব্রাউজার কনসোল পরীক্ষা করুন (F12)
2. ব্রাউজারের ক্যাশে ও কুকি মুছুন
3. অন্য ব্রাউজার ব্যবহার করে দেখুন
4. JavaScript চালু আছে কি না নিশ্চিত করুন
5. বিজ্ঞাপন-ব্লকারে সমস্যা হচ্ছে কি না পরীক্ষা করুন

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git ও GitHub-সংক্রান্ত সমস্যা

### Git চিনতে পারছে না

**সমস্যা:** `git: command not found`

**সমাধান:**

**Windows:**

- Git ইনস্টল করুন এখান থেকে [git-scm.com](https://git-scm.com/)
- ইনস্টলেশনের পর টার্মিনাল পুনরায় চালু করুন

**macOS:**

> **দ্রষ্টব্য:** Homebrew ইনস্টল করা না থাকলে, নির্দেশাবলীর জন্য দেখুন [https://brew.sh/](https://brew.sh/) প্রথমে এটি ইনস্টল করতে।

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

### ক্লোন ব্যর্থ হয়

**সমস্যা:** `git clone` প্রমাণীকরণ-সংক্রান্ত ত্রুটিসহ ব্যর্থ হয়

**সমাধান:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### অনুমতি প্রত্যাখ্যাত (publickey)

**সমস্যা:** SSH কী দিয়ে প্রমাণীকরণ ব্যর্থ হয়

**সমাধান:**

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

## Docsify ডকুমেন্টেশন-সংক্রান্ত সমস্যা

### Docsify কমান্ড খুঁজে পাওয়া যাচ্ছে না

**সমস্যা:** `docsify: command not found`

**সমাধান:**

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

### ডকুমেন্টেশন লোড হচ্ছে না

**সমস্যা:** Docsify সার্ভ করছে, কিন্তু বিষয়বস্তু লোড হচ্ছে না

**সমাধান:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### ছবি দেখা যাচ্ছে না

**সমস্যা:** ছবির জায়গায় ভাঙা লিংকের আইকন দেখা যাচ্ছে

**সমাধান:**

1. ছবির পাথগুলো আপেক্ষিক কি না পরীক্ষা করুন
2. রিপোজিটরিতে ছবির ফাইলগুলো আছে কি না নিশ্চিত করুন
3. ব্রাউজারের ক্যাশে খালি করুন
4. ফাইলের এক্সটেনশন মেলে কি না যাচাই করুন (কিছু সিস্টেমে অক্ষরের বড়-ছোট হাতের পার্থক্য বিবেচিত হয়)

## ডেটা ও ফাইল-সংক্রান্ত সমস্যা

### ফাইল খুঁজে পাওয়া যায়নি—এ ধরনের ত্রুটি

**সমস্যা:** `FileNotFoundError` ডেটা লোড করার সময়

**সমাধান:**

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

### CSV পড়ার ত্রুটি

**সমস্যা:** CSV ফাইল পড়তে ত্রুটি

**সমাধান:**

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

### বড় ডেটাসেটের কারণে মেমরির সমস্যা

**সমস্যা:** `MemoryError` বড় ফাইল লোড করার সময়

**সমাধান:**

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

## কর্মক্ষমতা-সংক্রান্ত সমস্যা

### নোটবুক ধীরগতিতে চলছে

**সমস্যা:** নোটবুকগুলো খুব ধীরগতিতে চলছে

**সমাধান:**

1. **কার্নেল পুনরায় চালু করুন এবং আউটপুট মুছুন**
   - Kernel → Restart & Clear Output

2. **অব্যবহৃত নোটবুক বন্ধ করুন**

3. **কোড অপ্টিমাইজ করুন:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **বড় ডেটাসেটের নমুনা ব্যবহার করুন:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ব্রাউজার ক্র্যাশ করছে

**সমস্যা:** ব্রাউজার ক্র্যাশ করছে বা সাড়া দিচ্ছে না

**সমাধান:**

1. অব্যবহৃত ট্যাব বন্ধ করুন
2. ব্রাউজারের ক্যাশে খালি করুন
3. ব্রাউজারের মেমরি বাড়ান (Chrome: `chrome://settings/system`)
4. এর বদলে JupyterLab ব্যবহার করুন:

```bash
pip install jupyterlab
jupyter lab
```

## অতিরিক্ত সহায়তা পাওয়া

### সহায়তা চাওয়ার আগে

1. এই সমস্যা সমাধান নির্দেশিকা দেখুন
2. খুঁজুন [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. দেখে নিন [INSTALLATION.md](INSTALLATION.md) এবং [USAGE.md](USAGE.md)
4. ত্রুটির বার্তাটি অনলাইনে খুঁজে দেখুন

### কীভাবে সহায়তা চাইবেন

কোনো issue তৈরি করার সময় বা সহায়তা চাইলে, এগুলো অন্তর্ভুক্ত করুন:

1. **অপারেটিং সিস্টেম**: Windows, macOS, অথবা Linux (কোন ডিস্ট্রিবিউশন)
2. **Python-এর সংস্করণ**: চালান `python --version`
3. **ত্রুটির বার্তা**: সম্পূর্ণ ত্রুটির বার্তাটি কপি করুন
4. **পুনরুৎপাদনের ধাপ**: ত্রুটি ঘটার আগে আপনি কী করেছিলেন
5. **আপনি যা যা চেষ্টা করেছেন**: আপনি ইতিমধ্যে যেসব সমাধান চেষ্টা করেছেন

**উদাহরণ:**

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

### কমিউনিটি রিসোর্স

- **GitHub Issues**: [পুনরুৎপাদনযোগ্য পাঠ বা নমুনার বাগ জানান](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [কোর্স বা সেটআপ-সংক্রান্ত প্রশ্ন নির্দিষ্ট চ্যানেলে করুন](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [প্রশ্নোত্তর ফোরাম](https://docs.microsoft.com/answers/)

### সম্পর্কিত ডকুমেন্টেশন

- [INSTALLATION.md](INSTALLATION.md) - সেটআপের নির্দেশাবলি
- [USAGE.md](USAGE.md) - পাঠ্যক্রম কীভাবে ব্যবহার করবেন
- [CONTRIBUTING.md](CONTRIBUTING.md) - কীভাবে অবদান রাখবেন
- [README.md](README.md) - প্রকল্পের সারসংক্ষেপ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->