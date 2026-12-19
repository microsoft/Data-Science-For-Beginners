# Посібник з усунення несправностей

У цьому посібнику наведено рішення поширених проблем, із якими ви можете зіткнутися під час роботи з навчальною програмою «Наука про дані для початківців».

## Зміст

- [Проблеми з Python і Jupyter](#python-and-jupyter-issues)
- [Проблеми з пакетами та залежностями](#package-and-dependency-issues)
- [Проблеми з блокнотами Jupyter](#jupyter-notebook-issues)
- [Проблеми із застосунком вікторини](#quiz-application-issues)
- [Проблеми з Git і GitHub](#git-and-github-issues)
- [Проблеми з документацією Docsify](#docsify-documentation-issues)
- [Проблеми з даними та файлами](#data-and-file-issues)
- [Проблеми з продуктивністю](#performance-issues)
- [Додаткова допомога](#getting-additional-help)

## Проблеми з Python і Jupyter

### Python не знайдено або використовується неправильна версія

**Проблема:** `python: command not found` або неправильна версія Python

**Рішення:**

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

**Рішення для Windows:**

1. Перевстановіть Python із сайту [python.org](https://www.python.org/)
2. Під час встановлення поставте прапорець «Add Python to PATH»
3. Перезапустіть термінал/командний рядок

### Проблеми з активацією віртуального середовища

**Проблема:** Не вдається активувати віртуальне середовище

**Рішення:**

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

**Перевірте активацію:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Проблеми з ядром Jupyter

**Проблема:** «Ядро не знайдено» або «Ядро постійно аварійно завершує роботу»

**Рішення:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Проблема:** У Jupyter використовується неправильна версія Python

**Рішення:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Проблеми з пакетами та залежностями

### Помилки імпорту

**Проблема:** `ModuleNotFoundError: No module named 'pandas'` (або інших пакетів)

**Рішення:**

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

### Помилки встановлення через pip

**Проблема:** `pip install` помилка через недостатні дозволи

**Рішення:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Проблема:** `pip install` помилка через сертифікат SSL

**Рішення:**

Перевірте системний годинник, налаштування проксі та ланцюжок сертифікатів. У керованій мережі попросіть адміністратора надати схвалені налаштування пакетів і сертифікат центру сертифікації (CA). Не вимикайте перевірку сертифікатів; не використовуйте `--trusted-host` для обходу помилки перевірки довіри. Не копіюйте адреси приватних каналів постачання пакетів або облікові дані у файли курсу.

### Конфлікти версій пакетів

**Проблема:** Несумісні версії пакетів

**Рішення:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Проблеми з блокнотами Jupyter

### Не запускається Jupyter

**Проблема:** `jupyter lab` команду не знайдено

**Рішення:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Блокнот не завантажується або не зберігається

**Проблема:** «Не вдалося завантажити блокнот» або помилки збереження

**Рішення:**

1. Перевірте дозволи на доступ до файлу

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Перевірте, чи не пошкоджено файл

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Збережіть копію своєї роботи, закрийте й знову відкрийте JupyterLab. Якщо сам файл містить некоректний JSON, очищення кешу браузера не допоможе; порівняйте його з оригінальною версією в репозиторії, не перезаписуючи незбережену роботу.

### Комірка не виконується

**Проблема:** Комірка зависла на «In [*]» або виконується нескінченно довго

**Рішення:**

1. **Перервіть роботу ядра**: Натисніть кнопку «Interrupt» або натисніть `I, I`
2. **Перезапустіть ядро**: Меню Kernel → Restart
3. **Перевірте, чи немає нескінченних циклів** у вашому коді
4. **Очистьте вивід**: Cell → All Output → Clear

### Графіки не відображаються

**Проблема:** `matplotlib` графіки не відображаються в блокноті

**Рішення:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Інтерактивні графіки (необов’язково):** установіть сумісний `ipympl` модуль обробки у своєму середовищі перед використанням наведеної нижче магічної команди, призначеної лише для блокнотів. Для стандартних перевірок курсу використовуються статичні графіки, тому цей модуль не потрібен.

```python
%matplotlib widget
```

## Проблеми із застосунком вікторини

### Помилка під час виконання npm ci

**Проблема:** Помилки під час виконання `npm ci`

**Рішення:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Не видаляйте файл блокування, що зберігається в репозиторії. Не видаляйте його й не використовуйте `--legacy-peer-deps` для приховування конфлікту залежностей. Якщо помилка пов’язана з автентифікацією або мережею, скористайтеся схваленими у вашій організації налаштуваннями пакетів. У запиті до служби підтримки вкажіть повний текст помилки й версії середовища виконання, але видаліть токени та відомості про приватні хости.

### Застосунок вікторини не запускається

**Проблема:** `npm run serve` не виконується

**Рішення:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Порт уже використовується

**Проблема:** Порт 5173, який застосунок вікторини використовує за замовчуванням, уже зайнятий.

**Рішення:** Скористайтеся адресою, яку виводить Vite: можливо, він вибере інший порт. Або явно виберіть вільний порт. Не завершуйте роботу сторонньої програми лише для того, щоб звільнити порт.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Вікторина не завантажується або сторінка порожня

**Проблема:** Застосунок вікторини завантажується, але сторінка порожня

**Рішення:**

1. Перевірте наявність помилок у консолі браузера (F12)
2. Очистьте кеш і файли cookie браузера
3. Спробуйте інший браузер
4. Переконайтеся, що JavaScript увімкнено
5. Перевірте, чи не заважають блокувальники реклами

```bash
# Rebuild the app
npm run build
npm run serve
```

## Проблеми з Git і GitHub

### Git не розпізнається

**Проблема:** `git: command not found`

**Рішення:**

**Windows:**

- Установіть Git із сайту [git-scm.com](https://git-scm.com/)
- Після встановлення перезапустіть термінал

**macOS:**

> **Примітка:** Якщо Homebrew не встановлено, виконайте інструкції на сторінці [https://brew.sh/](https://brew.sh/) щоб спочатку встановити його.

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

### Не вдається клонувати репозиторій

**Проблема:** `git clone` помилка автентифікації

**Рішення:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### У доступі відмовлено (publickey)

**Проблема:** Не вдається автентифікуватися за допомогою ключа SSH

**Рішення:**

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

## Проблеми з документацією Docsify

### Команду Docsify не знайдено

**Проблема:** `docsify: command not found`

**Рішення:**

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

### Документація не завантажується

**Проблема:** Docsify запускається, але вміст не завантажується

**Рішення:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Зображення не відображаються

**Проблема:** Замість зображень відображається піктограма непрацюючого посилання

**Рішення:**

1. Перевірте, чи шляхи до зображень відносні
2. Переконайтеся, що файли зображень є в репозиторії
3. Очистьте кеш браузера
4. Переконайтеся, що розширення файлів збігаються (у деяких системах враховується регістр літер)

## Проблеми з даними та файлами

### Помилки «Файл не знайдено»

**Проблема:** `FileNotFoundError` під час завантаження даних

**Рішення:**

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

### Помилки читання CSV

**Проблема:** Помилки під час читання файлів CSV

**Рішення:**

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

### Помилки пам’яті під час роботи з великими наборами даних

**Проблема:** `MemoryError` під час завантаження великих файлів

**Рішення:**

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

## Проблеми з продуктивністю

### Блокнот працює повільно

**Проблема:** Блокноти працюють дуже повільно

**Рішення:**

1. **Перезапустіть ядро й очистьте вивід**
   - Kernel → Restart & Clear Output

2. **Закрийте невикористовувані блокноти**

3. **Оптимізуйте код:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Використовуйте вибірки з великих наборів даних:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Браузер аварійно завершує роботу

**Проблема:** Браузер аварійно завершує роботу або перестає відповідати

**Рішення:**

1. Закрийте невикористовувані вкладки
2. Очистьте кеш браузера
3. Збільште обсяг пам’яті, доступний браузеру (Chrome: `chrome://settings/system`)
4. Натомість скористайтеся JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Додаткова допомога

### Перш ніж звертатися по допомогу

1. Перегляньте цей посібник з усунення несправностей
2. Пошукайте [у GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Перегляньте [INSTALLATION.md](INSTALLATION.md) і [USAGE.md](USAGE.md)
4. Спробуйте пошукати текст помилки в інтернеті

### Як звернутися по допомогу

Створюючи запит або звертаючись по допомогу, вкажіть:

1. **Операційну систему**: Windows, macOS або Linux (і дистрибутив)
2. **Версію Python**: Виконайте команду `python --version`
3. **Текст помилки**: Скопіюйте повний текст помилки
4. **Кроки для відтворення**: Що ви робили до появи помилки
5. **Що ви вже пробували**: Які рішення ви вже випробували

**Приклад:**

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

### Ресурси спільноти

- **GitHub Issues**: [Повідомте про відтворювану помилку в уроці або прикладі](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Ставте запитання про курс або налаштування у відповідному каналі](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Форуми запитань і відповідей](https://docs.microsoft.com/answers/)

### Пов’язана документація

- [INSTALLATION.md](INSTALLATION.md) - Інструкції з налаштування
- [USAGE.md](USAGE.md) - Як користуватися навчальною програмою
- [CONTRIBUTING.md](CONTRIBUTING.md) - Як долучитися до проєкту
- [README.md](README.md) - Огляд проєкту

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->