# Руководство по устранению неполадок

В этом руководстве приведены решения распространённых проблем, с которыми вы можете столкнуться при работе с учебной программой Data Science for Beginners.

## Содержание

- [Проблемы с Python и Jupyter](#python-and-jupyter-issues)
- [Проблемы с пакетами и зависимостями](#package-and-dependency-issues)
- [Проблемы с блокнотами Jupyter](#jupyter-notebook-issues)
- [Проблемы с приложением викторины](#quiz-application-issues)
- [Проблемы с Git и GitHub](#git-and-github-issues)
- [Проблемы с документацией Docsify](#docsify-documentation-issues)
- [Проблемы с данными и файлами](#data-and-file-issues)
- [Проблемы с производительностью](#performance-issues)
- [Где получить дополнительную помощь](#getting-additional-help)

## Проблемы с Python и Jupyter

### Python не найден или установлена неправильная версия

**Проблема:** `python: command not found` или установлена неправильная версия Python

**Решение:**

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

**Решение для Windows:**

1. Переустановите Python с сайта [python.org](https://www.python.org/)
2. Во время установки установите флажок «Add Python to PATH»
3. Перезапустите терминал/командную строку

### Проблемы с активацией виртуальной среды

**Проблема:** Не удаётся активировать виртуальную среду

**Решение:**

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

**Проверьте, активирована ли среда:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Проблемы с ядром Jupyter

**Проблема:** «Ядро не найдено» или «Ядро постоянно завершает работу»

**Решение:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Проблема:** В Jupyter используется неправильная версия Python

**Решение:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Проблемы с пакетами и зависимостями

### Ошибки импорта

**Проблема:** `ModuleNotFoundError: No module named 'pandas'` (или других пакетов)

**Решение:**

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

### Сбои при установке с помощью pip

**Проблема:** `pip install` возникают ошибки прав доступа

**Решение:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Проблема:** `pip install` возникают ошибки сертификата SSL

**Решение:**

Проверьте системные часы, настройки прокси и цепочку сертификатов. В управляемой сети запросите у администратора утверждённую конфигурацию пакетов и сертификат ЦС. Не отключайте проверку сертификатов и не используйте `--trusted-host` для обхода ошибки проверки доверия. Не копируйте адреса закрытых репозиториев пакетов или учётные данные в файлы учебного курса.

### Конфликты версий пакетов

**Проблема:** Несовместимые версии пакетов

**Решение:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Проблемы с блокнотами Jupyter

### Jupyter не запускается

**Проблема:** `jupyter lab` команда не найдена

**Решение:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Блокнот не загружается или не сохраняется

**Проблема:** «Не удалось загрузить блокнот» или ошибки сохранения

**Решение:**

1. Проверьте права доступа к файлу

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Проверьте, не повреждён ли файл

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Закройте и снова откройте JupyterLab, предварительно сохранив копию своей работы. Если файл содержит недопустимый JSON, очистка кэша браузера не поможет; сравните его с исходной версией в репозитории, не перезаписывая несохранённые изменения.

### Ячейка не выполняется

**Проблема:** Ячейка зависла на «In [*]» или выполняется очень долго

**Решение:**

1. **Прервите работу ядра**: Нажмите кнопку «Interrupt» или клавишу `I, I`
2. **Перезапустите ядро**: Меню Kernel → Restart
3. **Проверьте, нет ли бесконечных циклов** в вашем коде
4. **Очистите вывод**: Cell → All Output → Clear

### Графики не отображаются

**Проблема:** `matplotlib` графики не отображаются в блокноте

**Решение:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Дополнительные возможности интерактивных графиков:** установите совместимый `ipympl` сервер в своей среде перед использованием следующей команды magic, предназначенной только для блокнотов. Для стандартных проверок в учебном курсе используются статические графики, поэтому этот сервер не требуется.

```python
%matplotlib widget
```

## Проблемы с приложением викторины

### Сбой команды npm ci

**Проблема:** Ошибки при выполнении `npm ci`

**Решение:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Не удаляйте зафиксированный файл блокировки и не используйте `--legacy-peer-deps` для сокрытия конфликта зависимостей. Если ошибка связана с аутентификацией или сетью, воспользуйтесь утверждённой в вашей организации конфигурацией пакетов. В запросе в службу поддержки укажите точный текст ошибки и версии среды выполнения, но удалите токены и сведения о закрытых хостах.

### Приложение викторины не запускается

**Проблема:** `npm run serve` возникает сбой

**Решение:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Порт уже используется

**Проблема:** Порт приложения викторины по умолчанию — 5173 — уже используется.

**Решение:** Используйте адрес, указанный Vite: возможно, он выберет другой порт. Или явно укажите свободный порт. Не завершайте работу постороннего приложения только ради освобождения порта.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Викторина не загружается или отображается пустая страница

**Проблема:** Приложение викторины загружается, но отображается пустая страница

**Решение:**

1. Проверьте наличие ошибок в консоли браузера (F12)
2. Очистите кэш и файлы cookie браузера
3. Попробуйте другой браузер
4. Убедитесь, что JavaScript включён
5. Проверьте, не мешают ли работе блокировщики рекламы

```bash
# Rebuild the app
npm run build
npm run serve
```

## Проблемы с Git и GitHub

### Git не распознаётся

**Проблема:** `git: command not found`

**Решение:**

**Windows:**

- Установите Git с сайта [git-scm.com](https://git-scm.com/)
- После установки перезапустите терминал

**macOS:**

> **Примечание:** Если Homebrew ещё не установлен, следуйте инструкциям на странице [https://brew.sh/](https://brew.sh/) чтобы сначала установить его.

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

### Не удаётся клонировать репозиторий

**Проблема:** `git clone` при клонировании возникают ошибки аутентификации

**Решение:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Отказано в доступе (publickey)

**Проблема:** Не удаётся пройти аутентификацию по ключу SSH

**Решение:**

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

## Проблемы с документацией Docsify

### Команда Docsify не найдена

**Проблема:** `docsify: command not found`

**Решение:**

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

### Документация не загружается

**Проблема:** Docsify запускается, но содержимое не загружается

**Решение:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Изображения не отображаются

**Проблема:** Вместо изображений отображается значок неработающей ссылки

**Решение:**

1. Убедитесь, что пути к изображениям относительные
2. Убедитесь, что файлы изображений есть в репозитории
3. Очистите кэш браузера
4. Проверьте, совпадают ли расширения файлов (в некоторых системах учитывается регистр)

## Проблемы с данными и файлами

### Ошибки «Файл не найден»

**Проблема:** `FileNotFoundError` при загрузке данных

**Решение:**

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

### Ошибки при чтении CSV-файлов

**Проблема:** Ошибки при чтении CSV-файлов

**Решение:**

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

### Ошибки памяти при работе с большими наборами данных

**Проблема:** `MemoryError` при загрузке больших файлов

**Решение:**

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

## Проблемы с производительностью

### Блокнот работает медленно

**Проблема:** Блокноты работают очень медленно

**Решение:**

1. **Перезапустите ядро и очистите вывод**
   - Kernel → Restart & Clear Output

2. **Закройте неиспользуемые блокноты**

3. **Оптимизируйте код:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Используйте выборки из больших наборов данных:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Сбои браузера

**Проблема:** Браузер аварийно завершает работу или перестаёт отвечать

**Решение:**

1. Закройте неиспользуемые вкладки
2. Очистите кэш браузера
3. Увеличьте объём памяти для браузера (Chrome: `chrome://settings/system`)
4. Вместо этого используйте JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Где получить дополнительную помощь

### Перед тем как обратиться за помощью

1. Ознакомьтесь с этим руководством по устранению неполадок
2. Поищите [в разделе GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Ознакомьтесь с файлами [INSTALLATION.md](INSTALLATION.md) и [USAGE.md](USAGE.md)
4. Попробуйте найти текст ошибки в интернете

### Как запросить помощь

Создавая issue или обращаясь за помощью, укажите:

1. **Операционная система**: Windows, macOS или Linux (и дистрибутив)
2. **Версия Python**: Выполните команду `python --version`
3. **Сообщение об ошибке**: Скопируйте сообщение об ошибке целиком
4. **Шаги для воспроизведения**: Что вы делали до возникновения ошибки
5. **Что вы уже пробовали**: Решения, которые вы уже пытались применить

**Пример:**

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

### Ресурсы сообщества

- **GitHub Issues**: [Сообщите о воспроизводимой ошибке в уроке или примере](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Задавайте вопросы о курсе или настройке в специальном канале](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Форумы вопросов и ответов](https://docs.microsoft.com/answers/)

### Связанная документация

- [INSTALLATION.md](INSTALLATION.md) — инструкции по настройке
- [USAGE.md](USAGE.md) — как пользоваться учебной программой
- [CONTRIBUTING.md](CONTRIBUTING.md) — как внести свой вклад
- [README.md](README.md) — обзор проекта

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->