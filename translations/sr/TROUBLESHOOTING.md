# Водич за решавање проблема

Овај водич нуди решења за уобичајене проблеме на које можете наићи док радите са наставним програмом Data Science for Beginners.

## Садржај

- [Проблеми са Python-ом и Jupyter-ом](#python-and-jupyter-issues)
- [Проблеми са пакетима и зависностима](#package-and-dependency-issues)
- [Проблеми са Jupyter Notebook-ом](#jupyter-notebook-issues)
- [Проблеми са апликацијом за квизове](#quiz-application-issues)
- [Проблеми са Git-ом и GitHub-ом](#git-and-github-issues)
- [Проблеми са Docsify документацијом](#docsify-documentation-issues)
- [Проблеми са подацима и датотекама](#data-and-file-issues)
- [Проблеми са перформансама](#performance-issues)
- [Како добити додатну помоћ](#getting-additional-help)

## Проблеми са Python-ом и Jupyter-ом

### Python није пронађен или је пронађена погрешна верзија

**Проблем:** `python: command not found` или погрешну верзију Python-а

**Решење:**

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

**Решење за Windows:**

1. Поново инсталирајте Python са сајта [python.org](https://www.python.org/)
2. Током инсталације означите опцију „Add Python to PATH“
3. Поново покрените терминал/командну линију

### Проблеми са активирањем виртуелног окружења

**Проблем:** Виртуелно окружење не може да се активира

**Решење:**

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

**Проверите да ли је окружење активирано:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Проблеми са Jupyter кернелом

**Проблем:** „Кернел није пронађен“ или „Кернел се стално гаси“

**Решење:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Проблем:** Погрешна верзија Python-а у Jupyter-у

**Решење:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Проблеми са пакетима и зависностима

### Грешке при увозу

**Проблем:** `ModuleNotFoundError: No module named 'pandas'` (или других пакета)

**Решење:**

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

### Неуспела инсталација помоћу pip-а

**Проблем:** `pip install` не успева због грешака са дозволама

**Решење:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Проблем:** `pip install` не успева због грешака са SSL сертификатом

**Решење:**

Проверите системски сат, подешавања проксија и ланац сертификата. Ако сте на мрежи којом управља организација, затражите од администратора одобрену конфигурацију пакета и CA сертификат. Оставите проверу сертификата укљученом; немојте користити `--trusted-host` да бисте заобишли неуспелу проверу поверења. Немојте копирати адресе приватних извора пакета нити акредитиве у датотеке курса.

### Сукоби верзија пакета

**Проблем:** Некомпатибилне верзије пакета

**Решење:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Проблеми са Jupyter Notebook-ом

### Jupyter не може да се покрене

**Проблем:** `jupyter lab` команда није пронађена

**Решење:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Бележница не може да се учита или сачува

**Проблем:** „Бележница није успела да се учита“ или грешке при чувању

**Решење:**

1. Проверите дозволе за датотеку

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Проверите да ли је датотека оштећена

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Сачувајте копију свог рада, па затворите и поново отворите JupyterLab. Ако датотека није исправан JSON, брисање кеша прегледача неће је поправити; упоредите је са оригиналном верзијом из репозиторијума, али немојте преписивати несачувани рад.

### Ћелија се не извршава

**Проблем:** Ћелија је заглављена на „In [*]“ или се извршава бесконачно дуго

**Решење:**

1. **Прекините рад кернела**: Кликните на дугме „Interrupt“ или притисните `I, I`
2. **Поново покрените кернел**: Мени Kernel → Restart
3. **Проверите да ли постоје бесконачне петље** у вашем коду
4. **Обришите излаз**: Cell → All Output → Clear

### Графикони се не приказују

**Проблем:** `matplotlib` графикони се не приказују у бележници

**Решење:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Опционални интерактивни графикони:** инсталирајте компатибилни `ipympl` позадински модул у свом окружењу пре коришћења следеће магичне команде, која важи само за бележнице. Стандардне провере курса користе статичке графиконе и не захтевају га.

```python
%matplotlib widget
```

## Проблеми са апликацијом за квизове

### npm ci не успева

**Проблем:** Грешке током извршавања `npm ci`

**Решење:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Задржите датотеку закључавања у репозиторијуму. Немојте је брисати нити користити `--legacy-peer-deps` да бисте прикрили сукоб зависности. Ако је грешка повезана са аутентификацијом или мрежом, користите одобрено подешавање пакета своје организације. У захтев за подршку укључите тачну грешку и верзије окружења за извршавање, али уклоните токене и податке о приватним хостовима.

### Апликација за квизове не покреће се

**Проблем:** `npm run serve` не успева

**Решење:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Порт је већ у употреби

**Проблем:** Подразумевани порт апликације за квизове, 5173, већ је у употреби.

**Решење:** Користите адресу коју је приказао Vite; он може да изабере други порт. Или изричито изаберите слободан порт. Немојте прекидати рад неповезане апликације само да бисте ослободили порт.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Квиз се не учитава или се приказује празна страница

**Проблем:** Апликација за квизове се учитава, али приказује празну страницу

**Решење:**

1. Проверите да ли у конзоли прегледача има грешака (F12)
2. Обришите кеш и колачиће прегледача
3. Пробајте други прегледач
4. Проверите да ли је JavaScript омогућен
5. Проверите да ли блокатори огласа ометају рад

```bash
# Rebuild the app
npm run build
npm run serve
```

## Проблеми са Git-ом и GitHub-ом

### Git није препознат

**Проблем:** `git: command not found`

**Решење:**

**Windows:**

- Инсталирајте Git са сајта [git-scm.com](https://git-scm.com/)
- Поново покрените терминал након инсталације

**macOS:**

> **Напомена:** Ако немате инсталиран Homebrew, пратите упутства на адреси [https://brew.sh/](https://brew.sh/) да бисте га прво инсталирали.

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

### Клонирање не успева

**Проблем:** `git clone` не успева због грешака при аутентификацији

**Решење:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Приступ је одбијен (publickey)

**Проблем:** Аутентификација SSH кључем не успева

**Решење:**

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

## Проблеми са Docsify документацијом

### Команда Docsify није пронађена

**Проблем:** `docsify: command not found`

**Решење:**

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

### Документација се не учитава

**Проблем:** Docsify покреће сервер, али се садржај не учитава

**Решење:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Слике се не приказују

**Проблем:** Уместо слика приказује се икона покварене везе

**Решење:**

1. Проверите да ли су путање до слика релативне
2. Проверите да ли датотеке слика постоје у репозиторијуму
3. Обришите кеш прегледача
4. Проверите да ли се екстензије датотека подударају (на неким системима разликују велика и мала слова)

## Проблеми са подацима и датотекама

### Грешке због непронађене датотеке

**Проблем:** `FileNotFoundError` при учитавању података

**Решење:**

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

### Грешке при читању CSV датотека

**Проблем:** Грешке при читању CSV датотека

**Решење:**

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

### Грешке са меморијом при раду са великим скуповима података

**Проблем:** `MemoryError` при учитавању великих датотека

**Решење:**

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

## Проблеми са перформансама

### Спор рад бележнице

**Проблем:** Бележнице се извршавају веома споро

**Решење:**

1. **Поново покрените кернел и обришите излаз**
   - Kernel → Restart & Clear Output

2. **Затворите бележнице које не користите**

3. **Оптимизујте код:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Узмите узорак великих скупова података:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Прегледач се руши

**Проблем:** Прегледач се руши или престаје да реагује

**Решење:**

1. Затворите картице које не користите
2. Обришите кеш прегледача
3. Повећајте количину меморије доступне прегледачу (Chrome: `chrome://settings/system`)
4. Уместо тога користите JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Како добити додатну помоћ

### Пре него што затражите помоћ

1. Погледајте овај водич за решавање проблема
2. Претражите [проблеме на GitHub-у](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Погледајте датотеку [INSTALLATION.md](INSTALLATION.md) и [USAGE.md](USAGE.md)
4. Покушајте да претражите поруку о грешци на интернету

### Како затражити помоћ

Када отварате пријаву проблема или тражите помоћ, наведите:

1. **Оперативни систем**: Windows, macOS или Linux (коју дистрибуцију)
2. **Верзија Python-а**: Покрените `python --version`
3. **Порука о грешци**: Копирајте целу поруку о грешци
4. **Кораци за понављање грешке**: Шта сте радили пре него што је дошло до грешке
5. **Шта сте већ испробали**: Решења која сте већ покушали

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

### Ресурси заједнице

- **Проблеми на GitHub-у**: [Пријавите поновљиву грешку у лекцији или примеру](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Поставите питања о курсу или подешавању у одговарајућем каналу](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Форуми за питања и одговоре](https://docs.microsoft.com/answers/)

### Повезана документација

- [INSTALLATION.md](INSTALLATION.md) - Упутства за подешавање
- [USAGE.md](USAGE.md) - Како користити наставни програм
- [CONTRIBUTING.md](CONTRIBUTING.md) - Како допринети пројекту
- [README.md](README.md) - Преглед пројекта

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->