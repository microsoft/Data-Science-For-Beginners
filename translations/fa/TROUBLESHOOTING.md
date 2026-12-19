# راهنمای عیب‌یابی

این راهنما راه‌حل‌هایی برای مشکلات رایجی ارائه می‌دهد که ممکن است هنگام کار با برنامهٔ درسی علم داده برای مبتدیان با آن‌ها روبه‌رو شوید.

## فهرست مطالب

- [مشکلات Python و Jupyter](#python-and-jupyter-issues)
- [مشکلات بسته‌ها و وابستگی‌ها](#package-and-dependency-issues)
- [مشکلات دفترچه‌های Jupyter](#jupyter-notebook-issues)
- [مشکلات برنامهٔ آزمون](#quiz-application-issues)
- [مشکلات Git و GitHub](#git-and-github-issues)
- [مشکلات مستندات Docsify](#docsify-documentation-issues)
- [مشکلات داده‌ها و فایل‌ها](#data-and-file-issues)
- [مشکلات عملکرد](#performance-issues)
- [دریافت راهنمایی بیشتر](#getting-additional-help)

## مشکلات Python و Jupyter

### پیدا نشدن Python یا نسخهٔ نادرست

**مشکل:** `python: command not found` یا نسخهٔ نادرست Python

**راه‌حل:**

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

**راه‌حل Windows:**

1. نصب دوبارهٔ Python از [python.org](https://www.python.org/)
2. هنگام نصب، گزینهٔ «Add Python to PATH» را علامت بزنید
3. پایانه را دوباره راه‌اندازی کنید/خط فرمان

### مشکلات فعال‌سازی محیط مجازی

**مشکل:** محیط مجازی فعال نمی‌شود

**راه‌حل:**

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

**بررسی فعال بودن:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### مشکلات هستهٔ Jupyter

**مشکل:** «هسته پیدا نشد» یا «هسته مرتب از کار می‌افتد»

**راه‌حل:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**مشکل:** نسخهٔ نادرست Python در Jupyter

**راه‌حل:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## مشکلات بسته‌ها و وابستگی‌ها

### خطاهای Import

**مشکل:** `ModuleNotFoundError: No module named 'pandas'` (یا بسته‌های دیگر)

**راه‌حل:**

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

### شکست در نصب pip

**مشکل:** `pip install` به‌دلیل خطاهای دسترسی ناموفق است

**راه‌حل:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**مشکل:** `pip install` به‌دلیل خطاهای گواهی SSL ناموفق است

**راه‌حل:**

ساعت سیستم، تنظیمات پروکسی و زنجیرهٔ گواهی را بررسی کنید. در شبکه‌ای که مدیریت می‌شود، پیکربندی بسته و گواهی CA تأییدشده را از مدیر سیستم خود بخواهید. تأیید گواهی را فعال نگه دارید؛ برای دور زدن بررسی اعتماد ناموفق از `--trusted-host` استفاده نکنید. نشانی‌های خصوصی مخزن بسته یا اطلاعات اعتبارنامه را در فایل‌های دوره کپی نکنید.

### ناسازگاری نسخه‌های بسته‌ها

**مشکل:** نسخه‌های بسته ناسازگارند

**راه‌حل:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## مشکلات دفترچه‌های Jupyter

### Jupyter شروع نمی‌شود

**مشکل:** `jupyter lab` دستور پیدا نشد

**راه‌حل:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### دفترچه بارگیری یا ذخیره نمی‌شود

**مشکل:** «بارگیری دفترچه ناموفق بود» یا خطاهای ذخیره‌سازی

**راه‌حل:**

1. مجوزهای فایل را بررسی کنید

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. خراب بودن فایل را بررسی کنید

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. پس از ذخیرهٔ یک نسخه از کارتان، JupyterLab را ببندید و دوباره باز کنید. اگر خود فایل JSON معتبری نیست، پاک کردن حافظهٔ پنهان مرورگر آن را تعمیر نمی‌کند؛ فایل را با نسخهٔ اصلی مخزن مقایسه کنید، بی‌آنکه کار ذخیره‌نشدهٔ خود را بازنویسی کنید.

### سلول اجرا نمی‌شود

**مشکل:** سلول روی «In [*]» گیر کرده یا اجرای آن بیش از حد طول می‌کشد

**راه‌حل:**

1. **اجرای هسته را متوقف کنید**: روی دکمهٔ «Interrupt» کلیک کنید یا کلید `I, I`
2. **هسته را دوباره راه‌اندازی کنید**: منوی Kernel → Restart
3. **وجود حلقه‌های بی‌نهایت را بررسی کنید** در کدتان
4. **خروجی را پاک کنید**: Cell → All Output → Clear

### نمودارها نمایش داده نمی‌شوند

**مشکل:** `matplotlib` نمودارها در دفترچه نمایش داده نمی‌شوند

**راه‌حل:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**نمودارهای تعاملی اختیاری:** مورد سازگار را نصب کنید `ipympl` پیش از استفاده از دستور جادویی زیر که فقط برای دفترچه است، backend را در محیط خود نصب کنید. بررسی‌های استاندارد دوره از نمودارهای ایستا استفاده می‌کنند و به آن نیازی ندارند.

```python
%matplotlib widget
```

## مشکلات برنامهٔ آزمون

### اجرای npm ci ناموفق است

**مشکل:** خطاها هنگام اجرا `npm ci`

**راه‌حل:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

فایل قفل ثبت‌شده در مخزن را نگه دارید. آن را حذف نکنید و از `--legacy-peer-deps` برای پنهان کردن تعارض وابستگی استفاده نکنید. اگر خطا به احراز هویت یا شبکه مربوط است، از پیکربندی بستهٔ تأییدشدهٔ سازمان خود استفاده کنید. متن دقیق خطا و نسخه‌های محیط اجرا را در درخواست پشتیبانی بگنجانید، اما توکن‌ها و جزئیات میزبان خصوصی را حذف کنید.

### برنامهٔ آزمون شروع نمی‌شود

**مشکل:** `npm run serve` با شکست مواجه می‌شود

**راه‌حل:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### درگاه از قبل در حال استفاده است

**مشکل:** درگاه پیش‌فرض برنامهٔ آزمون، یعنی 5173، از قبل در حال استفاده است.

**راه‌حل:** از نشانی‌ای استفاده کنید که Vite نمایش می‌دهد؛ ممکن است درگاه دیگری انتخاب کند. یا صریحاً یک درگاه آزاد انتخاب کنید. فقط برای آزاد کردن یک درگاه، برنامهٔ نامرتبطی را متوقف نکنید.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### آزمون بارگیری نمی‌شود یا صفحه خالی است

**مشکل:** برنامهٔ آزمون بارگیری می‌شود اما صفحه خالی نشان می‌دهد

**راه‌حل:**

1. کنسول مرورگر را برای یافتن خطا بررسی کنید (F12)
2. حافظهٔ پنهان و کوکی‌های مرورگر را پاک کنید
3. مرورگر دیگری را امتحان کنید
4. مطمئن شوید JavaScript فعال است
5. بررسی کنید مسدودکننده‌های تبلیغات تداخلی ایجاد نکرده باشند

```bash
# Rebuild the app
npm run build
npm run serve
```

## مشکلات Git و GitHub

### Git شناسایی نمی‌شود

**مشکل:** `git: command not found`

**راه‌حل:**

**Windows:**

- Git را از این نشانی نصب کنید [git-scm.com](https://git-scm.com/)
- پس از نصب، پایانه را دوباره راه‌اندازی کنید

**macOS:**

> **توجه:** اگر Homebrew را نصب نکرده‌اید، دستورالعمل‌های این نشانی را دنبال کنید [https://brew.sh/](https://brew.sh/) تا ابتدا آن را نصب کنید.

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

### کلون‌سازی ناموفق است

**مشکل:** `git clone` به‌دلیل خطاهای احراز هویت ناموفق است

**راه‌حل:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### دسترسی رد شد (publickey)

**مشکل:** احراز هویت با کلید SSH ناموفق است

**راه‌حل:**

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

## مشکلات مستندات Docsify

### دستور Docsify پیدا نشد

**مشکل:** `docsify: command not found`

**راه‌حل:**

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

### مستندات بارگیری نمی‌شوند

**مشکل:** Docsify اجرا می‌شود، اما محتوا بارگیری نمی‌شود

**راه‌حل:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### تصاویر نمایش داده نمی‌شوند

**مشکل:** تصاویر با نماد پیوند خراب نمایش داده می‌شوند

**راه‌حل:**

1. بررسی کنید مسیرهای تصاویر نسبی باشند
2. مطمئن شوید فایل‌های تصویر در مخزن وجود دارند
3. حافظهٔ پنهان مرورگر را پاک کنید
4. مطمئن شوید پسوندهای فایل مطابقت دارند (در بعضی سیستم‌ها به بزرگی و کوچکی حروف حساس است)

## مشکلات داده‌ها و فایل‌ها

### خطاهای پیدا نشدن فایل

**مشکل:** `FileNotFoundError` هنگام بارگیری داده‌ها

**راه‌حل:**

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

### خطاهای خواندن CSV

**مشکل:** خطا هنگام خواندن فایل‌های CSV

**راه‌حل:**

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

### خطاهای حافظه با مجموعه‌داده‌های بزرگ

**مشکل:** `MemoryError` هنگام بارگیری فایل‌های بزرگ

**راه‌حل:**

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

## مشکلات عملکرد

### عملکرد کند دفترچه

**مشکل:** اجرای دفترچه‌ها بسیار کند است

**راه‌حل:**

1. **هسته را دوباره راه‌اندازی و خروجی را پاک کنید**
   - Kernel → Restart & Clear Output

2. **دفترچه‌های بلااستفاده را ببندید**

3. **کد را بهینه کنید:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **از نمونه‌برداری از مجموعه‌داده‌های بزرگ استفاده کنید:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### مرورگر از کار می‌افتد

**مشکل:** مرورگر از کار می‌افتد یا پاسخ‌گو نمی‌شود

**راه‌حل:**

1. زبانه‌های بلااستفاده را ببندید
2. حافظهٔ پنهان مرورگر را پاک کنید
3. حافظهٔ مرورگر را افزایش دهید (Chrome: `chrome://settings/system`)
4. به‌جای آن از JupyterLab استفاده کنید:

```bash
pip install jupyterlab
jupyter lab
```

## دریافت راهنمایی بیشتر

### پیش از درخواست کمک

1. این راهنمای عیب‌یابی را بررسی کنید
2. در [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. جست‌وجو کنید [INSTALLATION.md](INSTALLATION.md) و [USAGE.md](USAGE.md)
4. پیام خطا را در اینترنت جست‌وجو کنید

### چگونه درخواست کمک کنیم

هنگام ایجاد یک issue یا درخواست کمک، این موارد را بگنجانید:

1. **سیستم‌عامل**: Windows، macOS یا Linux (و توزیع آن)
2. **نسخهٔ Python**: اجرا کنید `python --version`
3. **پیام خطا**: متن کامل پیام خطا را کپی کنید
4. **مراحل بازتولید**: پیش از رخ دادن خطا چه کارهایی انجام دادید
5. **کارهایی که امتحان کرده‌اید**: راه‌حل‌هایی که پیش‌تر امتحان کرده‌اید

**نمونه:**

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

### منابع انجمن

- **GitHub Issues**: [گزارش اشکال بازتولیدپذیر در درس یا نمونه](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [پرسش‌های مربوط به دوره یا راه‌اندازی را در کانال اختصاصی مطرح کنید](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [انجمن‌های پرسش‌وپاسخ](https://docs.microsoft.com/answers/)

### مستندات مرتبط

- [INSTALLATION.md](INSTALLATION.md) - دستورالعمل‌های راه‌اندازی
- [USAGE.md](USAGE.md) - نحوهٔ استفاده از برنامهٔ درسی
- [CONTRIBUTING.md](CONTRIBUTING.md) - نحوهٔ مشارکت
- [README.md](README.md) - نمای کلی پروژه

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->