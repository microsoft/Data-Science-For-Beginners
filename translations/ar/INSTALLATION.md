# دليل التثبيت

سيساعدك هذا الدليل على إعداد بيئتك للعمل مع منهج علوم البيانات للمبتدئين.

## جدول المحتويات

- [المتطلبات الأساسية](#prerequisites)
- [خيارات البدء السريع](#quick-start-options)
- [التثبيت المحلي](#local-installation)
- [التحقق من التثبيت](#verify-your-installation)

## المتطلبات الأساسية

قبل البدء، ينبغي أن يتوفر لديك:

- إلمام أساسي بسطر الأوامر/والطرفية
- حساب على GitHub (مجاني)
- اتصال إنترنت مستقر للإعداد الأولي

## خيارات البدء السريع

### الخيار 1: GitHub Codespaces

يوفر GitHub Codespaces جهاز تطوير في متصفحك. لا يتضمن هذا المستودع إعداد Dev Container مخصصًا، لذا فإن فتح Codespace **لا** يثبّت تبعيات الدورة التدريبية.

1. انتقل إلى [المستودع](https://github.com/microsoft/Data-Science-For-Beginners)
2. انقر على قائمة **Code** المنسدلة
3. حدد علامة التبويب **Codespaces** ،
4. انقر على **Create codespace on main**
5. انتظر حتى تتهيأ البيئة، ثم اتبع الخطوات من 3 إلى 5 أدناه في طرفيتها.

تحقق من الحصة المسموح بها لحسابك في Codespaces وأوقف Codespace عند الانتهاء. التطوير عبر المتصفح مريح، لكن استخدام موارد حوسبة يتجاوز حصتك قد يترتب عليه رسوم.

### الخيار 2: التطوير المحلي

للعمل على جهازك، اتبع التعليمات المفصلة أدناه.

## التثبيت المحلي

### الخطوة 1: تثبيت Git

يلزم Git لاستنساخ المستودع وتتبع تغييراتك.

**Windows:**

- نزّل البرنامج من [git-scm.com](https://git-scm.com/download/win)
- شغّل أداة التثبيت بالإعدادات الافتراضية

**macOS:**

- ثبّت عبر Homebrew: `brew install git`
- أو نزّل البرنامج من [git-scm.com](https://git-scm.com/download/mac)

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

### الخطوة 2: استنساخ المستودع

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### الخطوة 3: تثبيت Python وJupyter

البيئة الأساسية القابلة لإعادة الإنتاج للتدريس هي **CPython 3.13.5**. كما يدعم
ملف تبعيات الدورة التدريبية Python 3.12 وإصدارات الصيانة الحالية من Python 3.13؛
وتتحقق CI من توافقها إلى جانب الإصدار الأساسي المحدد تمامًا على Linux وWindows.

**ملاحظة أمنية:** الإصدار 3.13.5 هو إصدار تصحيح أقدم، وليس أحدث إصدار أمني
إصدار. لا تعد إلى إصدار أقدم في بيئة قائمة ومدعومة لمجرد اتباع
الدروس. يُفضّل استخدام أحدث إصدار تصحيح مدعوم من 3.13 للعمل اليومي الجديد؛ واستخدم
بيئة معزولة للإصدار 3.13.5 عند إعادة إنتاج تلك البيئة التعليمية الأساسية المحددة.
توفر [صفحة إصدار 3.13.5](https://www.python.org/downloads/release/python-3135/)
أدوات التثبيت الرسمية الخاصة به.

لا تدمج تبعيات الدورة التدريبية مع بيئة Python عامة قديمة.
لدروس Azure Machine Learning بيئة منفصلة وقائمة
تحقق في [الدرس 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. نزّل مُثبّت Python 3.13 مدعومًا من [python.org](https://www.python.org/downloads/)، أو استخدم إصدار البيئة الأساسية المحدد المرتبط أعلاه.
2. أثناء التثبيت، حدد خيار "Add Python to PATH"
3. تحقق من التثبيت:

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

إذا كان الإصدار خارج النطاق المدعوم من 3.12 إلى/3.13، فثبّت مفسرًا مدعومًا
وفقًا لتعليمات توزيعتك أو باستخدام مدير إصدارات معتمد.
لا تستبدل إصدار Python الخاص بنظام التشغيل. على macOS و/Linux، استخدم أمر
المفسر الذي تحققت منه (على سبيل المثال `python3.13`) بدلًا من `python`
لإنشاء البيئة الافتراضية أدناه.

### الخطوة 4: إعداد بيئة Python

يوصى باستخدام بيئة افتراضية لعزل التبعيات.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**موجه الأوامر:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

إذا كانت مؤسستك تقيّد تفعيل PowerShell، فلا تغيّر سياستها: استخدم `.\venv\Scripts\python.exe` بدلًا من `python` في الأوامر اللاحقة.

### الخطوة 5: تثبيت حزم Python

ثبّت ملف التبعيات المحدد والمحفوظ في المستودع ضمن بيئتك الافتراضية:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` يسرد التبعيات المباشرة؛ أما `requirements.txt` فيسجل الإصدارات التي تم حلها. أبقِ إعدادات الحزم الخاصة بمؤسستك خارج هذا المستودع. لا تنسخ الرموز المميزة أو عناوين السجلات الخاصة إلى ملفات المشروع. تتطلب دروس R تثبيت R منفصلًا والحزم المدرجة في [دليل الإعداد](3-Data-Visualization/R/README.md)؛ فتثبيت حزم Python لا يثبّت R.

### الخطوة 6: تثبيت Node.js وnpm (لتطبيق الاختبارات)

استخدم **Node.js 22.24 أو إصدار LTS أحدث ومدعوم يستوفي متطلبات كل تطبيق `engines` ،**, مع npm. يلزم Node للاختبارات ومشروع تصورات البيانات على الويب وتصدير PDF، وليس لبرامج Python النصية التمهيدية.

**Windows/macOS:**

- نزّل البرنامج من [nodejs.org](https://nodejs.org/) (يوصى بإصدار LTS)
- شغّل أداة التثبيت

**Linux:**
اتبع [تعليمات تثبيت Node.js الرسمية](https://nodejs.org/en/download)
الخاصة بتوزيعتك أو استخدم مدير إصدارات معتمدًا. تحقق من أن
الإصدار المحدد يستوفي `engines` متطلبات المشروع؛ فقد يكون إصدار
الحزمة الافتراضي في التوزيعة أقدم. لا تمرر تنزيلًا لم تراجعه إلى صدفة بصلاحيات مرتفعة.

```bash
# Verify installation
node --version
npm --version
```

### الخطوة 7: تثبيت تبعيات تطبيق الاختبارات

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### الخطوة 8: تثبيت Docsify (اختياري)

لتشغيل التوثيق محليًا:

```bash
npm install -g docsify-cli
```

الاستضافة المحلية ليست مثل التشغيل دون اتصال: فما تزال أصول CDN الخاصة بـ Docsify ومقاطع الفيديو والروابط الخارجية والخدمات السحابية بحاجة إلى اتصال بالشبكة.

## التحقق من التثبيت

### اختبار Python وJupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

ينبغي أن يفتح المتصفح واجهة Jupyter. افتح ملف أحد الدروس `.ipynb` واختر نواة Python الخاصة بالبيئة الافتراضية. أعد تشغيل النواة قبل **تشغيل الكل**. اتبع تعليمات دليل العمل الخاصة بالدرس: إذ تحمّل دفاتر ملاحظات كثيرة البيانات نسبةً إلى مجلدها.

تحقق من الأمثلة التمهيدية من جذر المستودع:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

راجع [VALIDATION.md](VALIDATION.md) للاطلاع على حدود التحقق من دفاتر ملاحظات Python وR والويب والسحابة باللغة الإنجليزية. لا يعني نجاح التحقق محليًا أن عمليات Azure المدفوعة قد تم التحقق منها.

### اختبار تطبيق الاختبارات

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

افتح العنوان الذي يطبعه Vite، ويكون عادةً `http://localhost:5173`. إذا كان المنفذ مشغولًا، فقد يختار Vite منفذًا آخر.

### اختبار خادم التوثيق

```bash
# From the root directory of the repository
docsify serve
```

ينبغي أن يكون التوثيق متاحًا على `http://localhost:3000`.

## استخدام VS Code

ثبّت إضافتي Python وJupyter في VS Code، وافتح المستودع، وحدد المفسر الموجود داخل `venv`. يمكنك استخدام الأوامر نفسها الواردة في التثبيت المحلي أعلاه.

لا يوجد إعداد `.devcontainer` محفوظ في المستودع. إذا اخترت إنشاء إعداد، فثبّت ملف التبعيات نفسه وتحقق منه قبل مشاركته مع صف؛ إذ إن «إعادة الفتح في حاوية» وحدها لا تكفي لإعداد الدورة التدريبية بالكامل.

## الخطوات التالية

- استكشف [README.md](README.md) للاطلاع على نظرة عامة على المنهج
- اقرأ [USAGE.md](USAGE.md) للتعرف على سير العمل الشائع والأمثلة
- راجع [TROUBLESHOOTING.md](TROUBLESHOOTING.md) إذا واجهت مشكلات
- اطّلع على [CONTRIBUTING.md](CONTRIBUTING.md) إذا رغبت في المساهمة

## الحصول على المساعدة

إذا واجهت مشكلات:

1. راجع دليل [TROUBLESHOOTING.md](TROUBLESHOOTING.md) استكشاف الأخطاء وإصلاحها
2. ابحث في [مشكلات GitHub الحالية](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. انضم إلى [مجتمع Discord](https://aka.ms/ds4beginners/discord)
4. أنشئ مشكلة جديدة مع تقديم معلومات مفصلة عن المشكلة التي تواجهها

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->