# دليل استكشاف الأخطاء وإصلاحها

يقدّم هذا الدليل حلولًا للمشكلات الشائعة التي قد تواجهها أثناء العمل على منهج علم البيانات للمبتدئين.

## جدول المحتويات

- [مشكلات Python وJupyter](#python-and-jupyter-issues)
- [مشكلات الحزم والتبعيات](#package-and-dependency-issues)
- [مشكلات دفاتر Jupyter](#jupyter-notebook-issues)
- [مشكلات تطبيق الاختبارات](#quiz-application-issues)
- [مشكلات Git وGitHub](#git-and-github-issues)
- [مشكلات توثيق Docsify](#docsify-documentation-issues)
- [مشكلات البيانات والملفات](#data-and-file-issues)
- [مشكلات الأداء](#performance-issues)
- [الحصول على مساعدة إضافية](#getting-additional-help)

## مشكلات Python وJupyter

### لم يتم العثور على Python أو الإصدار غير صحيح

**المشكلة:** `python: command not found` أو إصدار Python غير صحيح

**الحل:**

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

**حل Windows:**

1. أعِد تثبيت Python من [python.org](https://www.python.org/)
2. أثناء التثبيت، حدّد «Add Python to PATH»
3. أعِد تشغيل الطرفية/موجّه الأوامر

### مشكلات تفعيل البيئة الافتراضية

**المشكلة:** تعذّر تفعيل البيئة الافتراضية

**الحل:**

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

**التحقق من التفعيل:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### مشكلات نواة Jupyter

**المشكلة:** «لم يتم العثور على النواة» أو «تتوقف النواة عن العمل باستمرار»

**الحل:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**المشكلة:** إصدار Python غير صحيح في Jupyter

**الحل:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## مشكلات الحزم والتبعيات

### أخطاء الاستيراد

**المشكلة:** `ModuleNotFoundError: No module named 'pandas'` (أو حزم أخرى)

**الحل:**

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

### إخفاقات تثبيت pip

**المشكلة:** `pip install` يفشل بسبب أخطاء الأذونات

**الحل:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**المشكلة:** `pip install` يفشل بسبب أخطاء شهادة SSL

**الحل:**

تحقّق من ساعة النظام وإعدادات الوكيل وسلسلة الشهادات. إذا كنت تستخدم شبكة مُدارة، فاطلب من المسؤول إعداد الحزم المعتمد وشهادة CA. أبقِ التحقق من الشهادات مفعّلًا، ولا تستخدم `--trusted-host` لتجاوز فشل التحقق من الثقة. لا تنسخ عناوين الخلاصات الخاصة أو بيانات الاعتماد إلى ملفات الدورة التدريبية.

### تعارض إصدارات الحزم

**المشكلة:** إصدارات حزم غير متوافقة

**الحل:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## مشكلات دفاتر Jupyter

### تعذّر بدء Jupyter

**المشكلة:** `jupyter lab` الأمر غير موجود

**الحل:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### تعذّر تحميل الدفتر أو حفظه

**المشكلة:** «فشل تحميل الدفتر» أو أخطاء الحفظ

**الحل:**

1. تحقّق من أذونات الملف

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. تحقّق من تلف الملف

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. أغلِق JupyterLab وأعِد فتحه بعد حفظ نسخة من عملك. إذا كان الملف نفسه بتنسيق JSON غير صالح، فلن يؤدي مسح ذاكرة التخزين المؤقت للمتصفح إلى إصلاحه؛ قارنه بنسخة المستودع الأصلية دون الكتابة فوق عملك غير المحفوظ.

### تعذّر تنفيذ الخلية

**المشكلة:** الخلية عالقة عند «In [*]» أو يستغرق تنفيذها وقتًا طويلًا

**الحل:**

1. **أوقف النواة**: انقر زر «Interrupt» أو اضغط `I, I`
2. **أعِد تشغيل النواة**: قائمة Kernel ← Restart
3. **تحقّق من وجود حلقات لا نهائية** في الشيفرة البرمجية
4. **امسح المخرجات**: Cell ← All Output ← Clear

### لا تظهر المخططات

**المشكلة:** `matplotlib` لا تظهر المخططات في الدفتر

**الحل:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**المخططات التفاعلية الاختيارية:** ثبّت `ipympl` الواجهة الخلفية المتوافقة في بيئتك قبل استخدام الأمر السحري التالي المخصص للدفتر. تستخدم الفحوص القياسية للدورة مخططات ثابتة ولا تتطلبها.

```python
%matplotlib widget
```

## مشكلات تطبيق الاختبارات

### إخفاق npm ci

**المشكلة:** أخطاء أثناء `npm ci`

**الحل:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

احتفظ بملف القفل المضمّن في المستودع. لا تحذفه ولا تستخدم `--legacy-peer-deps` لإخفاء تعارض في التبعيات. إذا كان الخطأ متعلقًا بالمصادقة أو الشبكة، فاستخدم إعداد الحزم المعتمد في مؤسستك. أدرج الخطأ الدقيق وإصدارات بيئة التشغيل في طلب الدعم، لكن أزل الرموز المميزة وتفاصيل المضيف الخاص.

### تعذّر بدء تطبيق الاختبارات

**المشكلة:** `npm run serve` يفشل

**الحل:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### المنفذ قيد الاستخدام بالفعل

**المشكلة:** المنفذ الافتراضي لتطبيق الاختبارات، 5173، قيد الاستخدام بالفعل.

**الحل:** استخدم العنوان الذي يعرضه Vite، فقد يختار منفذًا آخر، أو حدّد صراحةً منفذًا غير مستخدم. لا تُنهِ تطبيقًا غير ذي صلة لمجرد إخلاء منفذ.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### لا يتم تحميل الاختبار أو تظهر صفحة فارغة

**المشكلة:** يتم تحميل تطبيق الاختبارات لكن تظهر صفحة فارغة

**الحل:**

1. تحقّق من أخطاء وحدة تحكم المتصفح (F12)
2. امسح ذاكرة التخزين المؤقت وملفات تعريف الارتباط في المتصفح
3. جرّب متصفحًا آخر
4. تأكّد من تفعيل JavaScript
5. تحقّق مما إذا كانت أدوات حظر الإعلانات تتسبب في المشكلة

```bash
# Rebuild the app
npm run build
npm run serve
```

## مشكلات Git وGitHub

### Git غير معروف

**المشكلة:** `git: command not found`

**الحل:**

**Windows:**

- ثبّت Git من [git-scm.com](https://git-scm.com/)
- أعِد تشغيل الطرفية بعد التثبيت

**macOS:**

> **ملاحظة:** إذا لم يكن Homebrew مثبتًا لديك، فاتبع التعليمات على [https://brew.sh/](https://brew.sh/) لتثبيته أولًا.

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

### فشل الاستنساخ

**المشكلة:** `git clone` يفشل بسبب أخطاء المصادقة

**الحل:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### تم رفض الإذن (publickey)

**المشكلة:** فشلت المصادقة باستخدام مفتاح SSH

**الحل:**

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

## مشكلات توثيق Docsify

### أمر Docsify غير موجود

**المشكلة:** `docsify: command not found`

**الحل:**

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

### تعذّر تحميل التوثيق

**المشكلة:** يقدّم Docsify المحتوى لكن لا يتم تحميله

**الحل:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### لا تظهر الصور

**المشكلة:** تظهر أيقونة رابط معطوب بدل الصور

**الحل:**

1. تحقّق من أن مسارات الصور نسبية
2. تأكّد من وجود ملفات الصور في المستودع
3. امسح ذاكرة التخزين المؤقت للمتصفح
4. تحقّق من تطابق امتدادات الملفات (حسّاسة لحالة الأحرف في بعض الأنظمة)

## مشكلات البيانات والملفات

### أخطاء عدم العثور على الملف

**المشكلة:** `FileNotFoundError` عند تحميل البيانات

**الحل:**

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

### أخطاء قراءة CSV

**المشكلة:** أخطاء في قراءة ملفات CSV

**الحل:**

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

### أخطاء الذاكرة مع مجموعات البيانات الكبيرة

**المشكلة:** `MemoryError` عند تحميل ملفات كبيرة

**الحل:**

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

## مشكلات الأداء

### بطء أداء الدفتر

**المشكلة:** تعمل الدفاتر ببطء شديد

**الحل:**

1. **أعِد تشغيل النواة وامسح المخرجات**
   - Kernel ← Restart & Clear Output

2. **أغلِق الدفاتر غير المستخدمة**

3. **حسّن الشيفرة البرمجية:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **استخدم عينات من مجموعات البيانات الكبيرة:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### تعطّل المتصفح

**المشكلة:** يتعطّل المتصفح أو يتوقف عن الاستجابة

**الحل:**

1. أغلِق علامات التبويب غير المستخدمة
2. امسح ذاكرة التخزين المؤقت للمتصفح
3. زِد الذاكرة المتاحة للمتصفح (Chrome: `chrome://settings/system`)
4. استخدم JupyterLab بدلًا من ذلك:

```bash
pip install jupyterlab
jupyter lab
```

## الحصول على مساعدة إضافية

### قبل طلب المساعدة

1. راجع دليل استكشاف الأخطاء وإصلاحها هذا
2. ابحث في [مشكلات GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. راجع [INSTALLATION.md](INSTALLATION.md) و [USAGE.md](USAGE.md)
4. جرّب البحث عن رسالة الخطأ على الإنترنت

### كيفية طلب المساعدة

عند إنشاء مشكلة أو طلب المساعدة، أدرج ما يلي:

1. **نظام التشغيل**: Windows أو macOS أو Linux (التوزيعة المستخدمة)
2. **إصدار Python**: شغّل `python --version`
3. **رسالة الخطأ**: انسخ رسالة الخطأ كاملةً
4. **خطوات إعادة إنتاج المشكلة**: ما فعلته قبل حدوث الخطأ
5. **ما جرّبته**: الحلول التي جرّبتها بالفعل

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

### مصادر المجتمع

- **مشكلات GitHub**: [أبلِغ عن خطأ قابل لإعادة الإنتاج في درس أو عينة](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [اطرح أسئلة الدورة التدريبية أو الإعداد في القناة المخصصة](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [منتديات الأسئلة والأجوبة](https://docs.microsoft.com/answers/)

### وثائق ذات صلة

- [INSTALLATION.md](INSTALLATION.md) - تعليمات الإعداد
- [USAGE.md](USAGE.md) - كيفية استخدام المنهج
- [CONTRIBUTING.md](CONTRIBUTING.md) - كيفية المساهمة
- [README.md](README.md) - نظرة عامة على المشروع

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->