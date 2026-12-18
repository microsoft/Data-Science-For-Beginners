# Ръководство за отстраняване на неизправности

Това ръководство предлага решения на често срещани проблеми, с които може да се сблъскате, докато работите с учебната програма „Наука за данните за начинаещи“.

## Съдържание

- [Проблеми с Python и Jupyter](#python-and-jupyter-issues)
- [Проблеми с пакетите и зависимостите](#package-and-dependency-issues)
- [Проблеми с Jupyter Notebook](#jupyter-notebook-issues)
- [Проблеми с приложението за тестове](#quiz-application-issues)
- [Проблеми с Git и GitHub](#git-and-github-issues)
- [Проблеми с документацията на Docsify](#docsify-documentation-issues)
- [Проблеми с данните и файловете](#data-and-file-issues)
- [Проблеми с производителността](#performance-issues)
- [Получаване на допълнителна помощ](#getting-additional-help)

## Проблеми с Python и Jupyter

### Python не е намерен или е инсталирана грешна версия

**Проблем:** `python: command not found` или е инсталирана грешна версия на Python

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

**Решение за Windows:**

1. Преинсталирайте Python от [python.org](https://www.python.org/)
2. По време на инсталацията поставете отметка на „Add Python to PATH“
3. Рестартирайте терминала/командния ред

### Проблеми с активирането на виртуалната среда

**Проблем:** Виртуалната среда не се активира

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

**Проверете дали средата е активирана:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Проблеми с ядрото на Jupyter

**Проблем:** „Ядрото не е намерено“ или „Ядрото непрекъснато се изключва“

**Решение:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Проблем:** Грешна версия на Python в Jupyter

**Решение:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Проблеми с пакетите и зависимостите

### Грешки при импортиране

**Проблем:** `ModuleNotFoundError: No module named 'pandas'` (или други пакети)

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

### Неуспешно инсталиране с pip

**Проблем:** `pip install` не успява поради грешки с разрешенията

**Решение:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Проблем:** `pip install` не успява поради грешки със SSL сертификата

**Решение:**

Проверете системния часовник, настройките на прокси сървъра и веригата от сертификати. Ако работите в управлявана мрежа, попитайте администратора си за одобрената конфигурация на пакетите и CA сертификата. Оставете проверката на сертификатите включена; не използвайте `--trusted-host` за заобикаляне на неуспешна проверка на доверието. Не копирайте адреси на частни хранилища или идентификационни данни във файловете на курса.

### Конфликти между версиите на пакетите

**Проблем:** Несъвместими версии на пакетите

**Решение:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Проблеми с Jupyter Notebook

### Jupyter не се стартира

**Проблем:** `jupyter lab` командата не е намерена

**Решение:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Бележникът не се зарежда или записва

**Проблем:** „Неуспешно зареждане на бележника“ или грешки при записването

**Решение:**

1. Проверете разрешенията за файла

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Проверете дали файлът е повреден

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. След като запазите копие на работата си, затворете и отворете отново JupyterLab. Ако самият файл не е валиден JSON, изчистването на кеша на браузъра няма да го поправи; сравнете го с оригиналната версия в хранилището, без да презаписвате незаписаната си работа.

### Клетката не се изпълнява

**Проблем:** Клетката е блокирала на „In [*]“ или се изпълнява безкрайно

**Решение:**

1. **Прекъснете работата на ядрото**: Щракнете върху бутона „Interrupt“ или натиснете `I, I`
2. **Рестартирайте ядрото**: Меню „Kernel“ → „Restart“
3. **Проверете за безкрайни цикли** в кода си
4. **Изчистете изхода**: „Cell“ → „All Output“ → „Clear“

### Графиките не се показват

**Проблем:** `matplotlib` графиките не се показват в бележника

**Решение:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Интерактивни графики по избор:** инсталирайте съвместимия `ipympl` бекенд в средата си, преди да използвате следния магически израз, предназначен само за бележници. Стандартните проверки в курса използват статични графики и не изискват този бекенд.

```python
%matplotlib widget
```

## Проблеми с приложението за тестове

### Неуспешно изпълнение на npm ci

**Проблем:** Грешки при изпълнение на `npm ci`

**Решение:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Запазете файла за заключване, включен в хранилището. Не го изтривайте и не използвайте `--legacy-peer-deps` за прикриване на конфликт между зависимости. Ако грешката е свързана с удостоверяването или мрежата, използвайте одобрената от организацията ви конфигурация на пакетите. В заявката си за поддръжка посочете точната грешка и версиите на средата за изпълнение, но премахнете токените и данните за частни хостове.

### Приложението за тестове не се стартира

**Проблем:** `npm run serve` не се стартира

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

### Портът вече се използва

**Проблем:** Портът по подразбиране на приложението за тестове — 5173 — вече се използва.

**Решение:** Използвайте адреса, показан от Vite, който може да избере друг порт, или изберете изрично свободен порт. Не прекратявайте работата на несвързано приложение само за да освободите порт.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Тестът не се зарежда или страницата е празна

**Проблем:** Приложението за тестове се зарежда, но показва празна страница

**Решение:**

1. Проверете конзолата на браузъра за грешки (F12)
2. Изчистете кеша и бисквитките на браузъра
3. Опитайте с друг браузър
4. Уверете се, че JavaScript е активиран
5. Проверете дали блокирането на реклами не създава проблеми

```bash
# Rebuild the app
npm run build
npm run serve
```

## Проблеми с Git и GitHub

### Git не е разпознат

**Проблем:** `git: command not found`

**Решение:**

**Windows:**

- Инсталирайте Git от [git-scm.com](https://git-scm.com/)
- След инсталирането рестартирайте терминала

**macOS:**

> **Забележка:** Ако Homebrew не е инсталиран, следвайте инструкциите на [https://brew.sh/](https://brew.sh/) за да го инсталирате първо.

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

### Неуспешно клониране

**Проблем:** `git clone` не успява поради грешки при удостоверяването

**Решение:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Отказан достъп (publickey)

**Проблем:** Удостоверяването със SSH ключ е неуспешно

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

## Проблеми с документацията на Docsify

### Командата Docsify не е намерена

**Проблем:** `docsify: command not found`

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

### Документацията не се зарежда

**Проблем:** Docsify стартира, но съдържанието не се зарежда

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

### Изображенията не се показват

**Проблем:** Вместо изображенията се показва икона за невалидна връзка

**Решение:**

1. Проверете дали пътищата до изображенията са относителни
2. Уверете се, че файловете с изображения съществуват в хранилището
3. Изчистете кеша на браузъра
4. Проверете дали файловите разширения съвпадат (в някои системи се различават главните и малките букви)

## Проблеми с данните и файловете

### Грешки за ненамерен файл

**Проблем:** `FileNotFoundError` при зареждане на данни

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

### Грешки при четене на CSV файлове

**Проблем:** Грешки при четене на CSV файлове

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

### Грешки с паметта при големи набори от данни

**Проблем:** `MemoryError` при зареждане на големи файлове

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

## Проблеми с производителността

### Бавна работа на бележника

**Проблем:** Бележниците се изпълняват много бавно

**Решение:**

1. **Рестартирайте ядрото и изчистете изхода**
   - Kernel → Restart & Clear Output

2. **Затворете неизползваните бележници**

3. **Оптимизирайте кода:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Използвайте извадка от големите набори от данни:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Браузърът се срива

**Проблем:** Браузърът се срива или спира да отговаря

**Решение:**

1. Затворете неизползваните раздели
2. Изчистете кеша на браузъра
3. Увеличете паметта, достъпна за браузъра (Chrome: `chrome://settings/system`)
4. Вместо това използвайте JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Получаване на допълнителна помощ

### Преди да поискате помощ

1. Прегледайте това ръководство за отстраняване на неизправности
2. Потърсете в [проблемите в GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Прегледайте [INSTALLATION.md](INSTALLATION.md) и [USAGE.md](USAGE.md)
4. Опитайте да потърсите съобщението за грешка онлайн

### Как да поискате помощ

Когато създавате проблем или искате помощ, включете:

1. **Операционна система**: Windows, macOS или Linux (коя дистрибуция)
2. **Версия на Python**: Изпълнете `python --version`
3. **Съобщение за грешка**: Копирайте цялото съобщение за грешка
4. **Стъпки за възпроизвеждане**: Какво сте направили преди да възникне грешката
5. **Какво сте опитали**: Решенията, които вече сте изпробвали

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

### Ресурси на общността

- **Проблеми в GitHub**: [Съобщете за възпроизводим проблем с урок или пример](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Задавайте въпроси за курса или настройката в специалния канал](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [форуми с въпроси и отговори](https://docs.microsoft.com/answers/)

### Свързана документация

- [INSTALLATION.md](INSTALLATION.md) - Инструкции за настройка
- [USAGE.md](USAGE.md) - Как да използвате учебната програма
- [CONTRIBUTING.md](CONTRIBUTING.md) - Как да допринесете
- [README.md](README.md) - Общ преглед на проекта

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->