# Przewodnik instalacji

Ten przewodnik pomoże Ci skonfigurować środowisko do pracy z programem nauczania Data Science for Beginners.

## Spis treści

- [Wymagania wstępne](#prerequisites)
- [Szybkie opcje rozpoczęcia](#quick-start-options)
- [Instalacja lokalna](#local-installation)
- [Weryfikacja instalacji](#verify-your-installation)

## Wymagania wstępne

Zanim rozpoczniesz, przygotuj:

- Podstawową znajomość wiersza poleceń/terminala
- Konto GitHub (bezpłatne)
- Stabilne połączenie internetowe na potrzeby początkowej konfiguracji

## Szybkie opcje rozpoczęcia

### Opcja 1: GitHub Codespaces

GitHub Codespaces udostępnia maszynę deweloperską w przeglądarce. To repozytorium nie zawiera niestandardowej konfiguracji Dev Container, więc otwarcie Codespace **nie** instaluje zależności kursu.

1. Przejdź do [repozytorium](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknij menu rozwijane **Code** (Kod)
3. Wybierz kartę **Codespaces** (Przestrzenie kodu)
4. Kliknij **Create codespace on main**
5. (Utwórz Codespace na gałęzi main)

Pamiętaj o limicie Codespaces na swoim koncie i zatrzymaj Codespace po zakończeniu pracy. Programowanie w przeglądarce jest wygodne, ale korzystanie z mocy obliczeniowej po przekroczeniu limitu może wiązać się z opłatami.

### Opcja 2: Praca lokalna

Aby pracować na własnym komputerze, wykonaj szczegółowe instrukcje poniżej.

## Instalacja lokalna

### Krok 1: Instalacja Git

Git jest wymagany do sklonowania repozytorium i śledzenia zmian.

**Windows:**

- Pobierz z witryny [git-scm.com](https://git-scm.com/download/win)
- Uruchom instalator z ustawieniami domyślnymi

**macOS:**

- Zainstaluj za pomocą Homebrew: `brew install git`
- Możesz też pobrać z witryny [git-scm.com](https://git-scm.com/download/mac)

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

### Krok 2: Klonowanie repozytorium

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Krok 3: Instalacja Pythona i Jupyter

Bazowa wersja środowiska do odtwarzania materiałów dydaktycznych to **CPython 3.13.5**. Profil zależności kursu
obsługuje również Python 3.12 i aktualne wydania serwisowe Pythona 3.13;
CI sprawdza je równolegle z dokładną wersją bazową w systemach Linux i Windows.

**Informacja dotycząca bezpieczeństwa:** 3.13.5 to starsze wydanie poprawkowe, a nie najnowsze wydanie związane z bezpieczeństwem
. Nie obniżaj wersji istniejącego, aktualizowanego środowiska tylko po to, by korzystać z
lekcji. Do nowej, codziennej pracy wybierz aktualne, obsługiwane wydanie poprawkowe 3.13; użyj
odizolowanego środowiska 3.13.5, jeśli chcesz odtworzyć dokładnie tę bazową konfigurację dydaktyczną.
Strona wydania [3.13.5](https://www.python.org/downloads/release/python-3135/)
zawiera oficjalne instalatory.

Nie łącz zależności kursu ze starszym, globalnym środowiskiem Pythona.
Lekcje dotyczące Azure Machine Learning mają osobne środowisko i listę kontrolną uprawnień
w [lekcji 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Pobierz obsługiwany instalator Pythona 3.13 ze strony [python.org](https://www.python.org/downloads/)lub użyj wskazanego powyżej dokładnego wydania bazowego.
2. Podczas instalacji zaznacz opcję „Add Python to PATH”
3. Weryfikacja instalacji:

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

Jeśli jego wersja wykracza poza obsługiwany zakres od 3.12 do/3.13, zainstaluj obsługiwany interpreter
zgodnie z instrukcjami swojej dystrybucji lub za pomocą zatwierdzonego menedżera wersji.
Nie zastępuj systemowego Pythona. W systemach macOS i/Linux użyj polecenia
zweryfikowanego interpretera (na przykład `python3.13`) zamiast `python`
podczas tworzenia poniższego środowiska wirtualnego.

### Krok 4: Konfiguracja środowiska Pythona

Zalecamy używanie środowiska wirtualnego, aby odizolować zależności.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Wiersz polecenia:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Jeśli Twoja organizacja ogranicza aktywację PowerShell, nie zmieniaj tych zasad: w kolejnych poleceniach użyj `.\venv\Scripts\python.exe` zamiast `python` .

### Krok 5: Instalacja pakietów Pythona

Zainstaluj sprawdzony profil zależności do swojego środowiska wirtualnego:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` zawiera listę zależności bezpośrednich; `requirements.txt` zapisuje rozwiązane wersje. Konfigurację pakietów swojej organizacji przechowuj poza tym repozytorium. Nie umieszczaj tokenów ani adresów prywatnych rejestrów w plikach projektu. Lekcje R wymagają osobnej instalacji R i pakietów wymienionych w ich [przewodniku konfiguracji](3-Data-Visualization/R/README.md); instalacja pakietów Pythona nie instaluje R.

### Krok 6: Instalacja Node.js i npm (Na potrzeby aplikacji quizowej)

Użyj **Node.js 22.24 lub nowszej, obsługiwanej wersji LTS spełniającej `engines` wymagania**, oraz npm. Node jest potrzebny do quizu, projektu internetowego z wizualizacjami i eksportu PDF, ale nie do wprowadzających skryptów Pythona.

**Windows/macOS:**

- Pobierz z witryny [nodejs.org](https://nodejs.org/) (Zalecana wersja LTS)
- Uruchom instalator

**Linux:**
Postępuj zgodnie z [oficjalnymi instrukcjami instalacji Node.js](https://nodejs.org/en/download)
dla swojej dystrybucji lub skorzystaj z zatwierdzonego menedżera wersji. Sprawdź, czy wybrana
wersja spełnia `engines` wymagania projektu; domyślny pakiet danej dystrybucji
może być starszy. Nie przesyłaj niezweryfikowanego pliku do powłoki z uprawnieniami administratora.

```bash
# Verify installation
node --version
npm --version
```

### Krok 7: Instalacja zależności aplikacji quizowej

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Krok 8: Instalacja Docsify (Opcjonalnie)

Aby lokalnie udostępniać dokumentację:

```bash
npm install -g docsify-cli
```

Lokalne hostowanie nie oznacza działania w trybie offline: zasoby CDN Docsify, filmy, linki zewnętrzne i usługi chmurowe nadal wymagają dostępu do sieci.

## Weryfikacja instalacji

### Testowanie Pythona i Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

W przeglądarce powinien otworzyć się interfejs Jupyter. Otwórz `.ipynb` plik lekcji i wybierz jądro Pythona ze środowiska wirtualnego. Uruchom ponownie jądro przed **wybraniem opcji Run All**. Postępuj zgodnie z instrukcjami lekcji dotyczącymi katalogu roboczego: wiele notatników wczytuje dane względem własnego katalogu.

Sprawdź wprowadzające przykłady z katalogu głównego repozytorium:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Zobacz [VALIDATION.md](VALIDATION.md) aby poznać zakresy weryfikacji angielskich notatników, R, aplikacji internetowej i chmury. Pomyślne lokalne sprawdzenie nie oznacza, że płatne operacje Azure zostały zweryfikowane.

### Testowanie aplikacji quizowej

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Otwórz adres wyświetlony przez Vite, zazwyczaj `http://localhost:5173`. Jeśli port jest zajęty, Vite może wybrać inny.

### Testowanie serwera dokumentacji

```bash
# From the root directory of the repository
docsify serve
```

Dokumentacja powinna być dostępna pod adresem `http://localhost:3000`.

## Korzystanie z VS Code

Zainstaluj rozszerzenia Python i Jupyter dla VS Code, otwórz repozytorium i wybierz interpreter znajdujący się w `venv`. Możesz użyć tych samych poleceń, co w powyższej instrukcji instalacji lokalnej.

W repozytorium nie ma gotowej konfiguracji `.devcontainer` . Jeśli zdecydujesz się ją utworzyć, zainstaluj ten sam profil zależności i sprawdź go przed udostępnieniem klasie; samo wybranie opcji „Reopen in Container” nie wystarczy do skonfigurowania kursu.

## Następne kroki

- Zapoznaj się z plikiem [README.md](README.md) zawierającym przegląd programu nauczania
- Przeczytaj [USAGE.md](USAGE.md) z opisem typowych sposobów pracy i przykładów
- Sprawdź [TROUBLESHOOTING.md](TROUBLESHOOTING.md) w przypadku problemów
- Zapoznaj się z plikiem [CONTRIBUTING.md](CONTRIBUTING.md) jeśli chcesz wnieść swój wkład

## Uzyskiwanie pomocy

W przypadku problemów:

1. Sprawdź [TROUBLESHOOTING.md](TROUBLESHOOTING.md) zawierający wskazówki
2. Wyszukaj istniejące [zgłoszenia w GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Dołącz do naszej [społeczności Discord](https://aka.ms/ds4beginners/discord)
4. Utwórz nowe zgłoszenie ze szczegółowym opisem problemu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->