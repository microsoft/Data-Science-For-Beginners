# Przewodnik rozwiązywania problemów

Ten przewodnik zawiera rozwiązania typowych problemów, które mogą wystąpić podczas pracy z programem nauczania Data Science for Beginners.

## Spis treści

- [Problemy z Pythonem i Jupyterem](#python-and-jupyter-issues)
- [Problemy z pakietami i zależnościami](#package-and-dependency-issues)
- [Problemy z notatnikami Jupyter](#jupyter-notebook-issues)
- [Problemy z aplikacją quizową](#quiz-application-issues)
- [Problemy z Git i GitHubem](#git-and-github-issues)
- [Problemy z dokumentacją Docsify](#docsify-documentation-issues)
- [Problemy z danymi i plikami](#data-and-file-issues)
- [Problemy z wydajnością](#performance-issues)
- [Dodatkowa pomoc](#getting-additional-help)

## Problemy z Pythonem i Jupyterem

### Nie znaleziono Pythona lub używana jest niewłaściwa wersja

**Problem:** `python: command not found` lub niewłaściwa wersja Pythona

**Rozwiązanie:**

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

**Rozwiązanie dla systemu Windows:**

1. Zainstaluj ponownie Pythona ze strony [python.org](https://www.python.org/)
2. Podczas instalacji zaznacz opcję „Add Python to PATH”
3. Uruchom ponownie terminal/lub wiersz polecenia

### Problemy z aktywacją środowiska wirtualnego

**Problem:** Nie można aktywować środowiska wirtualnego

**Rozwiązanie:**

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

**Sprawdź, czy środowisko jest aktywne:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemy z jądrem Jupyter

**Problem:** „Nie znaleziono jądra” lub „Jądro ciągle przestaje działać”

**Rozwiązanie:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problem:** Niewłaściwa wersja Pythona w Jupyterze

**Rozwiązanie:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemy z pakietami i zależnościami

### Błędy importowania

**Problem:** `ModuleNotFoundError: No module named 'pandas'` (lub innych pakietów)

**Rozwiązanie:**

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

### Błędy instalacji za pomocą pip

**Problem:** `pip install` kończy się błędami uprawnień

**Rozwiązanie:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` kończy się błędami certyfikatu SSL

**Rozwiązanie:**

Sprawdź zegar systemowy, ustawienia serwera proxy i łańcuch certyfikatów. W zarządzanej sieci poproś administratora o zatwierdzoną konfigurację pakietów i certyfikat CA. Weryfikację certyfikatów pozostaw włączoną; nie używaj `--trusted-host` aby ominąć nieudaną weryfikację zaufania. Nie umieszczaj adresów prywatnych repozytoriów pakietów ani danych logowania w plikach kursu.

### Konflikty wersji pakietów

**Problem:** Niezgodne wersje pakietów

**Rozwiązanie:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemy z notatnikami Jupyter

### Nie można uruchomić Jupytera

**Problem:** `jupyter lab` nie znaleziono polecenia

**Rozwiązanie:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Nie można wczytać ani zapisać notatnika

**Problem:** „Nie udało się wczytać notatnika” lub błędy zapisu

**Rozwiązanie:**

1. Sprawdź uprawnienia do pliku

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Sprawdź, czy plik nie jest uszkodzony

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Po zapisaniu kopii swojej pracy zamknij i ponownie otwórz JupyterLab. Jeśli plik zawiera nieprawidłowy kod JSON, wyczyszczenie pamięci podręcznej przeglądarki go nie naprawi; porównaj go z oryginalną wersją w repozytorium, nie nadpisując niezapisanej pracy.

### Nie można wykonać komórki

**Problem:** Komórka zawiesiła się na etapie „In [*]” lub wykonuje się bez końca

**Rozwiązanie:**

1. **Przerwij działanie jądra**: Kliknij przycisk „Interrupt” lub naciśnij `I, I`
2. **Uruchom ponownie jądro**: Menu Kernel → Restart
3. **Sprawdź, czy nie ma nieskończonych pętli** w swoim kodzie
4. **Wyczyść wyniki**: Cell → All Output → Clear

### Wykresy się nie wyświetlają

**Problem:** `matplotlib` wykresy nie pojawiają się w notatniku

**Rozwiązanie:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Opcjonalne wykresy interaktywne:** zainstaluj zgodny `ipympl` backend w swoim środowisku przed użyciem poniższej magii dostępnej tylko w notatniku. Standardowe testy kursu korzystają z wykresów statycznych i nie wymagają tego dodatku.

```python
%matplotlib widget
```

## Problemy z aplikacją quizową

### Błąd polecenia npm ci

**Problem:** Błędy podczas `npm ci`

**Rozwiązanie:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Zachowaj plik blokady znajdujący się w repozytorium. Nie usuwaj go ani nie używaj `--legacy-peer-deps` do ukrycia konfliktu zależności. Jeśli błąd dotyczy uwierzytelniania lub sieci, skorzystaj z zatwierdzonej konfiguracji pakietów swojej organizacji. Zgłaszając problem, podaj dokładny błąd i wersje środowiska uruchomieniowego, ale usuń tokeny i szczegóły prywatnych hostów.

### Nie można uruchomić aplikacji quizowej

**Problem:** `npm run serve` kończy się błędem

**Rozwiązanie:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port jest już używany

**Problem:** Domyślny port aplikacji quizowej (5173) jest już używany.

**Rozwiązanie:** Użyj adresu wyświetlonego przez Vite, który może wskazywać inny port, albo wybierz jawnie wolny port. Nie zamykaj niezwiązanej aplikacji tylko po to, by zwolnić port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quiz się nie wczytuje lub wyświetla pustą stronę

**Problem:** Aplikacja quizowa się wczytuje, ale wyświetla pustą stronę

**Rozwiązanie:**

1. Sprawdź błędy w konsoli przeglądarki (F12)
2. Wyczyść pamięć podręczną i pliki cookie przeglądarki
3. Spróbuj użyć innej przeglądarki
4. Upewnij się, że JavaScript jest włączony
5. Sprawdź, czy przyczyną nie są blokery reklam

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemy z Git i GitHubem

### Git nie jest rozpoznawany

**Problem:** `git: command not found`

**Rozwiązanie:**

**Windows:**

- Zainstaluj Git ze strony [git-scm.com](https://git-scm.com/)
- Po instalacji uruchom ponownie terminal

**macOS:**

> **Uwaga:** Jeśli nie masz zainstalowanego Homebrew, postępuj zgodnie z instrukcjami na stronie [https://brew.sh/](https://brew.sh/) aby najpierw go zainstalować.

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

### Nie można sklonować repozytorium

**Problem:** `git clone` kończy się błędami uwierzytelniania

**Rozwiązanie:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Odmowa dostępu (publickey)

**Problem:** Uwierzytelnianie za pomocą klucza SSH nie działa

**Rozwiązanie:**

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

## Problemy z dokumentacją Docsify

### Nie znaleziono polecenia Docsify

**Problem:** `docsify: command not found`

**Rozwiązanie:**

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

### Dokumentacja się nie wczytuje

**Problem:** Docsify działa, ale treść się nie wczytuje

**Rozwiązanie:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Obrazy się nie wyświetlają

**Problem:** Przy obrazach wyświetla się ikona niedziałającego łącza

**Rozwiązanie:**

1. Sprawdź, czy ścieżki do obrazów są względne
2. Upewnij się, że pliki obrazów znajdują się w repozytorium
3. Wyczyść pamięć podręczną przeglądarki
4. Sprawdź, czy rozszerzenia plików są zgodne (w niektórych systemach rozróżniana jest wielkość liter)

## Problemy z danymi i plikami

### Błędy informujące o braku pliku

**Problem:** `FileNotFoundError` podczas wczytywania danych

**Rozwiązanie:**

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

### Błędy odczytu plików CSV

**Problem:** Błędy podczas odczytu plików CSV

**Rozwiązanie:**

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

### Błędy pamięci przy dużych zbiorach danych

**Problem:** `MemoryError` podczas wczytywania dużych plików

**Rozwiązanie:**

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

## Problemy z wydajnością

### Wolne działanie notatnika

**Problem:** Notatniki działają bardzo wolno

**Rozwiązanie:**

1. **Uruchom ponownie jądro i wyczyść wyniki**
   - Kernel → Restart & Clear Output

2. **Zamknij nieużywane notatniki**

3. **Zoptymalizuj kod:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Próbkuj duże zbiory danych:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Przeglądarka ulega awarii

**Problem:** Przeglądarka ulega awarii lub przestaje odpowiadać

**Rozwiązanie:**

1. Zamknij nieużywane karty
2. Wyczyść pamięć podręczną przeglądarki
3. Zwiększ ilość pamięci dostępnej dla przeglądarki (Chrome: `chrome://settings/system`)
4. Zamiast tego użyj JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Dodatkowa pomoc

### Zanim poprosisz o pomoc

1. Zapoznaj się z tym przewodnikiem rozwiązywania problemów
2. Przeszukaj [zgłoszenia w GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Zapoznaj się z [INSTALLATION.md](INSTALLATION.md) oraz [USAGE.md](USAGE.md)
4. Spróbuj wyszukać treść komunikatu o błędzie w internecie

### Jak poprosić o pomoc

Zgłaszając problem lub prosząc o pomoc, podaj:

1. **System operacyjny**: Windows, macOS lub Linux (wraz z nazwą dystrybucji)
2. **Wersję Pythona**: Uruchom `python --version`
3. **Komunikat o błędzie**: Skopiuj pełny komunikat o błędzie
4. **Kroki pozwalające odtworzyć problem**: Co udało Ci się zrobić przed wystąpieniem błędu
5. **Podjęte próby**: Rozwiązania, które zostały już wypróbowane

**Przykład:**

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

### Zasoby społeczności

- **GitHub Issues**: [Zgłoś powtarzalny błąd w lekcji lub przykładzie](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Zadawaj pytania dotyczące kursu lub konfiguracji na odpowiednim kanale](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forum pytań i odpowiedzi](https://docs.microsoft.com/answers/)

### Powiązana dokumentacja

- [INSTALLATION.md](INSTALLATION.md) - instrukcje konfiguracji
- [USAGE.md](USAGE.md) - jak korzystać z programu nauczania
- [CONTRIBUTING.md](CONTRIBUTING.md) - jak wnieść swój wkład
- [README.md](README.md) - opis projektu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->