# تنصیب کی رہنما

یہ رہنما آپ کو ابتدائیوں کے لیے ڈیٹا سائنس کے نصاب کے ساتھ کام کرنے کے لیے اپنا ماحول ترتیب دینے میں مدد دے گی۔

## فہرستِ مضامین

- [پیشگی تقاضے](#prerequisites)
- [فوری آغاز کے اختیارات](#quick-start-options)
- [مقامی تنصیب](#local-installation)
- [اپنی تنصیب کی تصدیق کریں](#verify-your-installation)

## پیشگی تقاضے

شروع کرنے سے پہلے، آپ کے پاس یہ ہونا چاہیے:

- کمانڈ لائن سے بنیادی واقفیت/ٹرمینل
- GitHub اکاؤنٹ (مفت)
- ابتدائی سیٹ اپ کے لیے مستحکم انٹرنیٹ کنکشن

## فوری آغاز کے اختیارات

### اختیار 1: GitHub Codespaces

GitHub Codespaces آپ کے براؤزر میں ایک ترقیاتی مشین فراہم کرتا ہے۔ اس ریپوزٹری میں حسبِ ضرورت Dev Container کنفیگریشن موجود نہیں، اس لیے Codespace کھولنے سے یہ **نہیں** ہوتا کہ کورس کے dependencies تنصیب ہو جائیں۔

1. یہاں جائیں: [ریپوزٹری](https://github.com/microsoft/Data-Science-For-Beginners)
2. پر کلک کریں **Code** ڈراپ ڈاؤن مینو
3. منتخب کریں **Codespaces** ٹیب
4. کلک کریں **Create codespace on main**
5. ماحول کے شروع ہونے کا انتظار کریں، پھر اس کے ٹرمینل میں نیچے دیے گئے مراحل 3 تا 5 پر عمل کریں۔

اپنے اکاؤنٹ میں Codespaces کے استعمال کی حد دیکھیں اور کام ختم ہونے پر Codespace روک دیں۔ براؤزر پر مبنی ترقی سہل ہے، لیکن حد سے زیادہ کمپیوٹنگ کے اخراجات لاگو ہو سکتے ہیں۔

### اختیار 2: مقامی ترقی

اپنے کمپیوٹر پر کام کرنے کے لیے، نیچے دی گئی تفصیلی ہدایات پر عمل کریں۔

## مقامی تنصیب

### مرحلہ 1: Git تنصیب کریں

ریپوزٹری کلون کرنے اور اپنی تبدیلیوں کا ریکارڈ رکھنے کے لیے Git درکار ہے۔

**Windows:**

- یہاں سے ڈاؤن لوڈ کریں: [git-scm.com](https://git-scm.com/download/win)
- ڈیفالٹ ترتیبات کے ساتھ انسٹالر چلائیں

**macOS:**

- Homebrew کے ذریعے تنصیب کریں: `brew install git`
- یا یہاں سے ڈاؤن لوڈ کریں: [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### مرحلہ 2: ریپوزٹری کلون کریں

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### مرحلہ 3: Python اور Jupyter تنصیب کریں

تدریس کے لیے قابلِ تکرار بنیادی ورژن ہے **CPython 3.13.5**. کورس کا dependency
پروفائل Python 3.12 اور Python 3.13 کے موجودہ دیکھ بھال والے اجرا بھی سپورٹ کرتا ہے؛
CI انہیں Linux اور Windows پر عین بنیادی ورژن کے ساتھ جانچتا ہے۔

**سیکیورٹی نوٹ:** 3.13.5 ایک پرانا پیچ اجرا ہے، تازہ ترین سیکیورٹی اجرا
نہیں۔ صرف اسباق پر عمل کرنے کے لیے پہلے سے موجود زیرِ نگہداشت ماحول کو پرانے ورژن پر نہ لائیں۔
روزمرہ کے نئے کام کے لیے موجودہ معاونت یافتہ 3.13 پیچ ورژن کو ترجیح دیں؛
اس عین تدریسی بنیادی ورژن کو دوبارہ بنانے کے لیے الگ تھلگ 3.13.5 ماحول استعمال کریں۔
یہ [3.13.5 اجرا کا صفحہ](https://www.python.org/downloads/release/python-3135/)
اس کے سرکاری انسٹالر فراہم کرتا ہے۔

کورس کے dependencies کو پرانے عالمی Python ماحول کے ساتھ نہ ملائیں۔
Azure Machine Learning کے اسباق کے لیے الگ ماحول اور اجازتوں کی
چیک لسٹ [سبق 19 میں ہے۔](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. معاونت یافتہ Python 3.13 انسٹالر یہاں سے ڈاؤن لوڈ کریں: [python.org](https://www.python.org/downloads/)یا اوپر لنک کیے گئے عین بنیادی ورژن کے اجرا کو استعمال کریں۔
2. تنصیب کے دوران، "Add Python to PATH" منتخب کریں
3. تنصیب کی تصدیق کریں:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

اگر یہ معاونت یافتہ 3.12 سے باہر ہو/3.13 کی حد، تو معاونت یافتہ انٹرپریٹر تنصیب کریں
اپنی ڈسٹری بیوشن کی ہدایات یا منظور شدہ ورژن مینیجر کے ذریعے۔
آپریٹنگ سسٹم کے اپنے Python کو تبدیل نہ کریں۔ macOS اور/Linux پر، نیچے ورچوئل ماحول بنانے کے لیے
تصدیق شدہ انٹرپریٹر کی کمانڈ (مثلاً `python3.13`) کے بجائے `python`
استعمال کریں۔

### مرحلہ 4: Python ماحول ترتیب دیں

dependencies کو الگ تھلگ رکھنے کے لیے ورچوئل ماحول استعمال کرنے کی سفارش کی جاتی ہے۔

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

اگر آپ کی تنظیم PowerShell activation پر پابندی لگاتی ہے تو اس کی پالیسی تبدیل نہ کریں: آئندہ کمانڈز میں `.\venv\Scripts\python.exe` کے بجائے `python` استعمال کریں۔

### مرحلہ 5: Python پیکیجز تنصیب کریں

چیک اِن شدہ dependency پروفائل کو اپنے ورچوئل ماحول میں تنصیب کریں:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` براہِ راست dependencies کی فہرست دیتا ہے؛ `requirements.txt` حل شدہ ورژنز ریکارڈ کرتا ہے۔ اپنی تنظیم کی پیکیج کنفیگریشن اس ریپوزٹری سے باہر رکھیں۔ ٹوکنز یا نجی رجسٹری کے پتے پروجیکٹ فائلوں میں نقل نہ کریں۔ R اسباق کے لیے الگ R تنصیب اور ان کے [سیٹ اپ گائیڈ](3-Data-Visualization/R/README.md)میں درج پیکیجز درکار ہیں؛ Python پیکیجز تنصیب کرنے سے R تنصیب نہیں ہوتا۔

### مرحلہ 6: Node.js اور npm تنصیب کریں (Quiz App کے لیے)

یہ استعمال کریں: **Node.js 22.24 یا کوئی معاونت یافتہ نیا LTS ورژن جو ہر ایپ کی `engines` ضرورت**, پر پورا اترتا ہو، npm کے ساتھ۔ Node کی ضرورت کوئز، ویژولائزیشن ویب پروجیکٹ اور PDF برآمد کرنے کے لیے ہے، نہ کہ تعارفی Python اسکرپٹس کے لیے۔

**Windows/macOS:**

- یہاں سے ڈاؤن لوڈ کریں: [nodejs.org](https://nodejs.org/) (تجویز کردہ LTS ورژن)
- انسٹالر چلائیں

**Linux:**
اپنی ڈسٹری بیوشن یا منظور شدہ ورژن مینیجر کے لیے [Node.js کی سرکاری تنصیب کی ہدایات](https://nodejs.org/en/download)
پر عمل کریں۔ تصدیق کریں کہ منتخب کردہ
ورژن پروجیکٹ کی `engines` ضرورت پوری کرتا ہے؛ ڈسٹری بیوشن کا ڈیفالٹ
پیکیج پرانا ہو سکتا ہے۔ غیر جانچے گئے ڈاؤن لوڈ کو مراعات یافتہ شیل میں نہ بھیجیں۔

```bash
# Verify installation
node --version
npm --version
```

### مرحلہ 7: Quiz App کے dependencies تنصیب کریں

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### مرحلہ 8: Docsify تنصیب کریں (اختیاری)

دستاویزات مقامی طور پر پیش کرنے کے لیے:

```bash
npm install -g docsify-cli
```

مقامی ہوسٹنگ آف لائن استعمال جیسی نہیں ہے: Docsify کے CDN اثاثوں، ویڈیوز، بیرونی لنکس اور کلاؤڈ سروسز کے لیے اب بھی نیٹ ورک تک رسائی درکار ہے۔

## اپنی تنصیب کی تصدیق کریں

### Python اور Jupyter آزمائیں

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

آپ کے براؤزر میں Jupyter انٹرفیس کھلنا چاہیے۔ سبق کی `.ipynb` فائل کھولیں اور ورچوئل ماحول کا Python kernel منتخب کریں۔ اس سے پہلے kernel دوبارہ شروع کریں کہ **سب چلائیں**. سبق میں دی گئی ورکنگ ڈائریکٹری کی ہدایات پر عمل کریں: بہت سی نوٹ بکس اپنے ڈیٹا کو اپنی ڈائریکٹری کے لحاظ سے لوڈ کرتی ہیں۔

ریپوزٹری کی جڑ سے، تعارفی مثالوں کی تصدیق کریں:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

دیکھیں [VALIDATION.md](VALIDATION.md) انگریزی نوٹ بک، R، ویب اور کلاؤڈ کی توثیق کی حدود کے لیے۔ مقامی جانچ کامیاب ہونے کا مطلب یہ نہیں کہ بامعاوضہ Azure کارروائیوں کی توثیق ہو گئی ہے۔

### Quiz Application آزمائیں

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite کے دکھائے ہوئے پتے کو کھولیں، جو عموماً `http://localhost:5173`ہوتا ہے۔ اگر وہ پورٹ مصروف ہو تو Vite کوئی دوسرا پورٹ منتخب کر سکتا ہے۔

### دستاویزات کا سرور آزمائیں

```bash
# From the root directory of the repository
docsify serve
```

دستاویزات اس پتے پر دستیاب ہونی چاہئیں: `http://localhost:3000`.

## VS Code استعمال کرنا

VS Code کی Python اور Jupyter ایکسٹینشنز تنصیب کریں، ریپوزٹری کھولیں اور اس کے اندر موجود انٹرپریٹر منتخب کریں `venv`. آپ اوپر مقامی تنصیب کے لیے دی گئی وہی کمانڈز استعمال کر سکتے ہیں۔

اس ریپوزٹری میں پہلے سے شامل `.devcontainer` کنفیگریشن موجود نہیں۔ اگر آپ ایسی کنفیگریشن بنانے کا انتخاب کرتے ہیں تو وہی dependency پروفائل تنصیب کریں اور کلاس کے ساتھ شیئر کرنے سے پہلے اس کی تصدیق کریں؛ صرف “Reopen in Container” مکمل کورس سیٹ اپ نہیں ہے۔

## اگلے مراحل

- جائزہ لیں [README.md](README.md) نصاب کے خلاصے کے لیے
- پڑھیں [USAGE.md](USAGE.md) عام طریقہ ہائے کار اور مثالوں کے لیے
- دیکھیں [TROUBLESHOOTING.md](TROUBLESHOOTING.md) اگر آپ کو مسائل پیش آئیں
- ملاحظہ کریں [CONTRIBUTING.md](CONTRIBUTING.md) اگر آپ تعاون کرنا چاہتے ہیں

## مدد حاصل کریں

اگر آپ کو مسائل پیش آئیں:

1. دیکھیں [TROUBLESHOOTING.md](TROUBLESHOOTING.md) رہنما
2. موجودہ مسائل تلاش کریں [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. شامل ہوں [ہماری Discord کمیونٹی میں](https://aka.ms/ds4beginners/discord)
4. اپنے مسئلے کی تفصیلی معلومات کے ساتھ نیا مسئلہ درج کریں

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->