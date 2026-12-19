# راهنمای نصب

این راهنما به شما کمک می‌کند محیط خود را برای کار با برنامهٔ درسی علم داده برای مبتدیان آماده کنید.

## فهرست مطالب

- [پیش‌نیازها](#prerequisites)
- [گزینه‌های شروع سریع](#quick-start-options)
- [نصب محلی](#local-installation)
- [بررسی نصب](#verify-your-installation)

## پیش‌نیازها

پیش از شروع، باید موارد زیر را داشته باشید:

- آشنایی ابتدایی با خط فرمان/ترمینال
- یک حساب GitHub (رایگان)
- اتصال اینترنت پایدار برای راه‌اندازی اولیه

## گزینه‌های شروع سریع

### گزینهٔ ۱: GitHub Codespaces

GitHub Codespaces یک ماشین توسعه را در مرورگرتان فراهم می‌کند. این مخزن پیکربندی سفارشی Dev Container ارائه نمی‌دهد؛ بنابراین باز کردن یک Codespace، وابستگی‌های دوره را **نصب نمی‌کند** .

1. به [مخزن](https://github.com/microsoft/Data-Science-For-Beginners)
2. روی منوی کشویی **Code** کلیک کنید
3. برگهٔ **Codespaces** را انتخاب کنید
4. روی **Create codespace on main**
5. کلیک کنید

منتظر بمانید تا محیط آماده شود، سپس مراحل ۳ تا ۵ زیر را در ترمینال آن دنبال کنید.

### سهمیهٔ Codespaces حساب خود را بررسی کنید و پس از پایان کار، Codespace را متوقف کنید. توسعه در مرورگر راحت است، اما استفاده از توان پردازشی بیش از سهمیه ممکن است هزینه داشته باشد.

گزینهٔ ۲: توسعهٔ محلی

## برای کار روی رایانهٔ خودتان، دستورالعمل‌های مشروح زیر را دنبال کنید.

### نصب محلی

مرحلهٔ ۱: نصب Git

**برای شبیه‌سازی مخزن و پیگیری تغییراتتان به Git نیاز دارید.:**

- ویندوز [از](https://git-scm.com/download/win)
- git-scm.com

**بارگیری کنید:**

- نصب‌کننده را با تنظیمات پیش‌فرض اجرا کنید `brew install git`
- macOS [از طریق Homebrew نصب کنید:](https://git-scm.com/download/mac)

**یا از:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### بارگیری کنید

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### git-scm.com

لینوکس **مرحلهٔ ۲: شبیه‌سازی مخزن**. مرحلهٔ ۳: نصب Python و Jupyter
نسخهٔ پایهٔ بازتولیدپذیر برای آموزش
CPython 3.13.5

**است. نمایهٔ وابستگی‌های دوره:** همچنین از Python 3.12 و نسخه‌های نگه‌داری فعلی Python 3.13 پشتیبانی می‌کند؛
CI این نسخه‌ها را در کنار نسخهٔ پایهٔ دقیق، در Linux و Windows بررسی می‌کند.
نکتهٔ امنیتی
3.13.5 نسخه‌ای قدیمی از به‌روزرسانی اصلاحی است، نه آخرین نسخهٔ امنیتی
. برای پیروی از [درس‌ها، محیطی را که از قبل نگه‌داری می‌شود به نسخهٔ پایین‌تر برنگردانید. برای کار روزمرهٔ جدید، از نسخهٔ اصلاحی فعلی و پشتیبانی‌شدهٔ 3.13 استفاده کنید؛ برای بازتولید دقیق نسخهٔ پایهٔ آموزشی، از محیط جداگانهٔ 3.13.5 استفاده کنید.](https://www.python.org/downloads/release/python-3135/)
صفحهٔ انتشار

3.13.5
نصب‌کننده‌های رسمی آن را ارائه می‌دهد.
وابستگی‌های دوره را با یک محیط Python سراسری و قدیمی ترکیب نکنید. درس‌های Azure Machine Learning محیطی جداگانه و فهرست بررسی مجوزها دارند که در [درس ۱۹](5-Data-Science-In-Cloud/19-Azure/README.md).

**آمده است.:**

1. ویندوز [یک نصب‌کنندهٔ پشتیبانی‌شدهٔ Python 3.13 را از](https://www.python.org/downloads/)python.org
2. بارگیری کنید، یا از نسخهٔ پایهٔ دقیقی که پیوندش در بالا آمده استفاده کنید.
3. هنگام نصب، گزینهٔ «Add Python to PATH» را علامت بزنید

```bash
python --version
```

**نصب را بررسی کنید::**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**macOS:**

```bash
# Check your distribution's existing Python version
python3 --version
```

لینوکس/اگر نسخه خارج از بازهٔ پشتیبانی‌شدهٔ 3.12 تا
3.13 است، مفسر پشتیبانی‌شده‌ای را
با پیروی از دستورالعمل‌های توزیع خود یا از طریق یک مدیر نسخهٔ تأییدشده نصب کنید./Python خود سیستم‌عامل را جایگزین نکنید. در macOS و
Linux، از دستور (مفسر تأییدشده استفاده کنید `python3.13`) برای مثال `python`
به‌جای

### تا محیط مجازی زیر را ایجاد کنید.

مرحلهٔ ۴: راه‌اندازی محیط Python

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**توصیه می‌شود برای جدا نگه‌داشتن وابستگی‌ها از یک محیط مجازی استفاده کنید.:**

```powershell
.\venv\Scripts\Activate.ps1
```

**PowerShell:**

```cmd
venv\Scripts\activate.bat
```

**Command Prompt/macOS:**

```bash
source venv/bin/activate
```

Linux `.\venv\Scripts\python.exe` اگر سازمانتان فعال‌سازی PowerShell را محدود کرده است، سیاست آن را تغییر ندهید: در دستورهای بعدی به‌جای `python` از

### استفاده کنید.

مرحلهٔ ۵: نصب بسته‌های Python

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` نمایهٔ وابستگی ثبت‌شده در مخزن را در محیط مجازی خود نصب کنید: `requirements.txt` وابستگی‌های مستقیم را فهرست می‌کند؛ [نسخه‌های حل‌شده را ثبت می‌کند. پیکربندی بسته‌های سازمانتان را خارج از این مخزن نگه دارید. توکن‌ها یا نشانی‌های رجیستری خصوصی را در فایل‌های پروژه کپی نکنید. درس‌های R به نصب جداگانهٔ R و بسته‌های فهرست‌شده در](3-Data-Visualization/R/README.md)راهنمای راه‌اندازی

### آن نیاز دارند؛ نصب بسته‌های Python، R را نصب نمی‌کند. (مرحلهٔ ۶: نصب Node.js و npm)

برای برنامهٔ آزمون **از `engines` Node.js 22.24 یا نسخهٔ جدیدتر و پشتیبانی‌شدهٔ LTS که نیازمندی هر برنامه را برآورده کند،**, استفاده کنید

**همراه با npm. Node برای آزمون، پروژهٔ وبِ مصورسازی و خروجی PDF لازم است، نه اسکریپت‌های مقدماتی Python./ویندوز:**

- macOS [از](https://nodejs.org/) (nodejs.org)
- بارگیری کنید (نسخهٔ LTS توصیه می‌شود)

**نصب‌کننده را اجرا کنید:**
لینوکس [دستورالعمل‌های رسمی نصب Node.js را](https://nodejs.org/en/download)
برای توزیع خود یا یک مدیر نسخهٔ تأییدشده دنبال کنید. بررسی کنید که نسخهٔ انتخاب‌شده
نیازمندی پروژه را برآورده کند؛ ممکن است `engines` نسخهٔ پیش‌فرض توزیع قدیمی‌تر باشد. محتوای بارگیری‌شده‌ای را که بررسی نکرده‌اید، به یک پوستهٔ دارای دسترسی ویژه لوله نکنید.
مرحلهٔ ۷: نصب وابستگی‌های برنامهٔ آزمون

```bash
# Verify installation
node --version
npm --version
```

### مرحلهٔ ۸: نصب Docsify

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### اختیاری (برای نمایش مستندات به‌صورت محلی:)

میزبانی محلی با کارکرد آفلاین یکسان نیست: دارایی‌های CDN مربوط به Docsify، ویدئوها، پیوندهای خارجی و سرویس‌های ابری همچنان به دسترسی شبکه نیاز دارند.

```bash
npm install -g docsify-cli
```

بررسی نصب

## آزمایش Python و Jupyter

### مرورگرتان باید با رابط Jupyter باز شود. فایل یکی از درس‌ها را باز کنید و هستهٔ Python محیط مجازی را انتخاب کنید. پیش از

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Run All `.ipynb` هسته را راه‌اندازی مجدد کنید. دستورالعمل‌های درس دربارهٔ دایرکتوری کاری را دنبال کنید: بسیاری از دفترچه‌ها داده‌ها را نسبت به دایرکتوری خودشان بارگیری می‌کنند. **از ریشهٔ مخزن، نمونه‌های مقدماتی را بررسی کنید:**. برای محدوده‌های اعتبارسنجی دفترچه‌های انگلیسی، R، وب و ابر، به

VALIDATION.md

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

مراجعه کنید. موفقیت بررسی محلی، عملیات پولی Azure را اعتبارسنجی نمی‌کند. [آزمایش برنامهٔ آزمون](VALIDATION.md) نشانی چاپ‌شده توسط Vite را باز کنید؛ معمولاً

### است. اگر آن درگاه مشغول باشد، Vite ممکن است درگاه دیگری انتخاب کند.

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

آزمایش سرور مستندات `http://localhost:5173`مستندات باید در نشانی زیر در دسترس باشند:

### استفاده از VS Code

```bash
# From the root directory of the repository
docsify serve
```

افزونه‌های Python و Jupyter مربوط به VS Code را نصب کنید، مخزن را باز کنید و مفسر داخل `http://localhost:3000`.

## را انتخاب کنید. می‌توانید از همان دستورهای نصب محلی بالا استفاده کنید.

پیکربندی `venv`در مخزن ثبت نشده است. اگر تصمیم گرفتید پیکربندی‌ای ایجاد کنید، همان نمایهٔ وابستگی را نصب و پیش از به‌اشتراک‌گذاری با کلاس، آن را بررسی کنید؛ «Reopen in Container» به‌تنهایی راه‌اندازی کامل دوره نیست.

مراحل بعدی `.devcontainer` برای آشنایی کلی با برنامهٔ درسی،

## README.md

- را مرور کنید [برای گردش‌کارها و نمونه‌های رایج،](README.md) USAGE.md
- را بخوانید [اگر با مشکلی روبه‌رو شدید،](USAGE.md) TROUBLESHOOTING.md
- را بررسی کنید [اگر می‌خواهید مشارکت کنید،](TROUBLESHOOTING.md) CONTRIBUTING.md
- را مرور کنید [دریافت راهنمایی](CONTRIBUTING.md) اگر با مشکلی روبه‌رو شدید:

## راهنمای

TROUBLESHOOTING.md

1. را بررسی کنید [موارد موجود در](TROUBLESHOOTING.md) GitHub Issues
2. را جست‌وجو کنید [به انجمن](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Discord [ما بپیوندید](https://aka.ms/ds4beginners/discord)
4. با ارائهٔ جزئیات مشکل خود، یک issue جدید ایجاد کنید

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->