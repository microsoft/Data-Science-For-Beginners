# AGENTS.md

## Przegląd projektu

Data Science for Beginners to kompleksowy, 10&#45;tygodniowy program nauczania obejmujący 20 lekcji, stworzony przez Microsoft Azure Cloud Advocates&#46; Repozytorium jest materiałem edukacyjnym, który uczy podstawowych pojęć z zakresu nauki o danych poprzez lekcje oparte na projektach, w tym notatniki Jupyter, interaktywne quizy i praktyczne zadania&#46;

Skorzystaj z [study_guide.md](study_guide.md) aby zapoznać się ze ścieżką nauki,
[INSTALLATION.md](INSTALLATION.md) z informacjami o obsługiwanych środowiskach,
[VALIDATION.md](VALIDATION.md) z testami akceptacyjnymi, a
[CHANGELOG.md](CHANGELOG.md) z historią aktualizacji angielskiej wersji&#46;

**Kluczowe technologie:**

- **Notatniki Jupyter**: Podstawowe medium nauki wykorzystujące Python 3
- **Biblioteki Pythona**: pandas, numpy, matplotlib do analizy i wizualizacji danych
- **Vue&#46;js 3 i Vite**: Aplikacja quizowa (folder quiz&#45;app)
- **Docsify**: Lokalne hostowanie dokumentacji; zasoby CDN nadal wymagają dostępu do sieci
- **Node.js/npm**: Zarządzanie pakietami komponentów JavaScript
- **Markdown**: Cała zawartość lekcji i dokumentacja
- **R i SQL**: Oddzielne przykłady w R oraz ćwiczenia z relacyjnymi danymi lokalnymi
- **Azure Machine Learning SDK v2**: Klasyczne uczenie maszynowe na danych tabelarycznych; wymagane są oddzielne środowisko Pythona i walidacja działającej usługi

**Architektura:**

- Wielojęzyczne repozytorium edukacyjne z rozbudowanymi tłumaczeniami
- Podział na moduły lekcji (od 1&#45;Introduction do 6&#45;Data&#45;Science&#45;In&#45;Wild)
- Każda lekcja zawiera plik README, notatniki, zadania i quizy
- Samodzielna aplikacja quizowa Vue&#46;js do testów przed/i po lekcji
- Z GitHub Codespaces można korzystać po wykonaniu udokumentowanej konfiguracji; repozytorium nie zawiera konfiguracji Dev Container

## Zakres i bezpieczeństwo

W przypadku prac nad angielskim programem nauczania zmieniaj źródła autorskie, a nie wygenerowane
tłumaczenia&#46; `scripts/english-manifest.json` określa wykaz źródeł&#46;
Obejmuje on `quiz-app/src/assets/translations/en` jako wyraźny wyjątek od
wykluczenia katalogów tłumaczeń&#46;

- Pozostaw wszystkie pozostałe drzewa tłumaczeń, zlokalizowane notatniki i wygenerowane
  bloki CO&#45;OP TRANSLATOR w dokumentach głównych&#46;
- Zachowaj kolejność 20 lekcji, identyfikatory quizów i celowe zadania TODO dla uczących się&#46;
  Nie zamieniaj ćwiczenia w gotowe rozwiązanie tylko po to, by test zakończył się powodzeniem&#46;
- Zachowaj klasyczne Azure Machine Learning w lekcjach 18–19&#46; Powiązane programy nauczania dotyczące Foundry lub
  generatywnej AI są opcjonalnymi rozszerzeniami, a nie platformami zastępczymi&#46;
- Nie umieszczaj w commitach danych uwierzytelniających, konfiguracji zależnej od konta, zbiorów danych wygenerowanych przez test,
  pobranych modeli ani wyników wykonania notatników&#46;
- Korzystaj wyłącznie z jawnie autoryzowanych zasobów Azure&#46; Przed testem na żywo wybierz konto,
  subskrypcję, region i właściciela zasobu; nie osłabiaj uwierzytelniania, zasad ani ustawień współdzielonych zasobów, aby test przeszedł&#46;
  &#45;

## Polecenia konfiguracji

### Konfiguracja repozytorium

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Konfiguracja środowiska Pythona

Lokalny profil dydaktyczny obsługuje Python 3&#46;12 i 3&#46;13&#46; CI sprawdza również
dokładną wersję bazową CPython 3&#46;13&#46;5; to starszy cel zapewniający odtwarzalność, a nie
zalecenie unikania nowszych poprawek zabezpieczeń&#46; Nie mieszaj lokalnych profili zależności z profilami Azure
ML&#46;

W PowerShell można używać środowiska bez zmieniania zasad aktywacji&#58;

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

W przypadku innych powłok postępuj zgodnie z instrukcjami aktywacji w `INSTALLATION.md`.
Poniższe polecenia zakładają, że właściwe środowisko jest aktywne; w przeciwnym razie użyj pełnej ścieżki interpretera&#46; Traktuj
jako specyfikację zależności bezpośrednich, `requirements.in` a
jako rozstrzygnięty profil&#46; Zmiany zależności `requirements.txt` testuj zamiast zastępować przypięte wersje nieograniczonymi
instalacjami&#46; `latest` &#45;

### Konfiguracja aplikacji quizowej

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Użyj wersji Node&#46;js spełniającej wymagania pola `engines` &#46; Adres
programistyczny Vite to zwykle `http://localhost:5173`; jeśli port jest zajęty, użyj adresu wyświetlonego
przez serwer&#46;

### Serwer dokumentacji Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Konfiguracja projektów wizualizacyjnych

W przypadku projektów wizualizacyjnych, takich jak meaningful&#45;visualizations (lekcja 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

W lekcji 13 celowo użyto kompilacji zgodności Vue dla istniejącego komponentu
wykresu&#46; Zachowaj `vue` i `@vue/compat` zgodne wersje i uruchamiaj testy działania wykresu
po zmianach zależności lub komponentów&#46;

## Przepływ pracy programistycznej

### Praca z notatnikami Jupyter

1. Uruchom Jupyter w katalogu głównym repozytorium&#58; `jupyter notebook`
2. Przejdź do wybranego folderu lekcji
3. Otwórz pliki `.ipynb` i wykonaj ćwiczenia
4. Postępuj zgodnie z zadeklarowanym w notatniku katalogiem roboczym i ścieżkami do danych pomocniczych
5. Większość notatników korzysta z pandas, numpy i matplotlib — upewnij się, że są zainstalowane

### Struktura lekcji

Każda lekcja zazwyczaj zawiera&#58;

- `README.md` &#45; Główną treść lekcji z teorią i przykładami
- `notebook.ipynb` &#45; Praktyczne ćwiczenia w notatnikach Jupyter
- `assignment.ipynb` lub `assignment.md` &#45; Zadania praktyczne
- `solution/` folder — notatniki z rozwiązaniami i kodem
- `images/` folder — pomocnicze materiały wizualne

### Tworzenie aplikacji quizowej

- Aplikacja Vue&#46;js 3 z automatycznym przeładowywaniem Vite podczas programowania
- Quizy przechowywane w `quiz-app/src/assets/translations/`
- Każdy język ma własny folder tłumaczenia (en, fr, es itd&#46;)
- Numeracja quizów zaczyna się od 0 i kończy na 39 (łącznie 40 quizów)

### Dodawanie tłumaczeń

- Tłumaczenia umieszczaj w folderze `translations/` w katalogu głównym repozytorium
- Struktura lekcji w każdym języku odzwierciedla pełną strukturę angielską
- Skonfigurowany w repozytorium Co&#45;op Translator znajduje się w
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, a nie w aktywnym przepływie pracy&#46;
  Przed ponownym generowaniem treści potwierdź proces tłumaczenia u opiekunów repozytorium&#46;
- Zmiany tłumaczeń są osobnym zadaniem&#58; zapoznaj się z plikiem `AGENTS.md`
  dla tego języka i zachowaj wygenerowaną strukturę&#46; Nie uwzględniaj ich w odświeżeniu wyłącznie angielskiej wersji&#46;
  &#45;

## Instrukcje testowania

### Testowanie aplikacji quizowej

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Testowanie notatników

- Uruchom `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` z katalogu głównego repozytorium; katalog wyjściowy musi znajdować się poza kopią roboczą
- Wykaz zasobów angielskiej wersji przechowuj w `scripts/python-assets.json` aktualnym stanie
- Zachowaj celowe zadania TODO dla uczących się i ściśle określone wyjątki dydaktyczne
- Sprawdź, czy pliki danych są dostępne i czy wyniki są generowane prawidłowo
- Sprawdź, czy wizualizacje są poprawnie renderowane
- Uruchom `python -m unittest discover -s scripts -p "test_*.py"` dla przykładów wprowadzających i zabezpieczeń uruchamiacza
- Ścieżki R, arkuszy kalkulacyjnych, przeglądarki i działającej usługi Azure waliduj oddzielnie; zobacz `VALIDATION.md`
- Lokalny uruchamiacz notatników oznacza zasoby z oddzielnych profili jako zablokowane, zamiast
  uruchamiać płatne usługi&#46; Zwykłe powodzenie w lokalnym zakresie nie oznacza zaliczenia całego kursu&#46; Użyj
  tylko wtedy, gdy dostępne są wszystkie wymagane profile&#46; `--require-all` &#45;
  &#45;

### Testowanie arkuszy kalkulacyjnych i baz danych

Uruchom lokalne testy regresyjne pomocników baz danych i arkuszy kalkulacyjnych z katalogu głównego
repozytorium&#58;

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Drugie polecenie wymaga LibreOffice Calc i Poppler&#46; Przelicza
tymczasowe kopie skoroszytów i renderuje wykresy; brakujące silniki oznaczane są jako zablokowane,
a nie zaliczone&#46; Angielski przepływ pracy uruchamia tę bramkę w jednym profilu Linux
i zachowuje wyniki&#46; Osobnym testem jest sprawdzenie interfejsu Excela&#46;

Walidacja Cosmos jest opcjonalna i odrębna od lokalnego profilu Pythona&#46; Pomocnik
nie tworzy konta Azure&#46; Najpierw zweryfikuj wybraną tożsamość i
dedykowany cel testowy, użyj minimalnego zakresu uprawnień i jawnie
wyznacz osobę odpowiedzialną za sprzątanie zasobów&#46; Nie uruchamiaj płatnych testów chmurowych ani procesów logowania w portalu
w zwykłych zadaniach pull requestów&#46;

Zadanie SDK w trybie offline instaluje i sprawdza profile ML oraz Cosmos, a następnie
uruchamia testy kontraktów i izolacji bez uwierzytelniania&#46; Obsługa ML na żywo
korzysta z adaptera punktacji lekcji w sprawdzonym, wersjonowanym środowisku zdalnym;
lokalny profil SDK nie jest środowiskiem uruchomieniowym tej obsługi&#46; Zapisz rzeczywiste poprawne i
niepoprawne odpowiedzi HTTP przed sprzątaniem zasobów, a nie tylko wyjątki po stronie klienta&#46;

### Testowanie dokumentacji

Z katalogu głównego repozytorium&#58;

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Te kontrole korzystają z angielskiego wykazu, zachowują wygenerowane bloki tłumaczeń
i sprawdzają lokalne cele oraz kotwice&#46; Kontrole Markdown obejmują również pliki główne
`AGENTS.md`&#46; Nie potwierdzają dostępności każdego zewnętrznego adresu URL ani hostowanej usługi&#46; Po znaczących zmianach układu
lub treści sprawdź wyrenderowany dokument przeznaczony dla uczących się&#46;
&#45;

Użyj `npm run test:browser` do sprawdzenia rzeczywistej witryny/i przepływu quizu, a nie tylko pustej strony
przeglądarki&#46; Lekcja 13 ma osobne testy wykresu w przeglądarce&#46; W razie potrzeby
użyj `PUPPETEER_EXECUTABLE_PATH` lub
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` aby wybrać zainstalowaną, obsługiwaną przeglądarkę&#46;
Pozostaw włączoną piaskownicę i zatrzymuj wyłącznie procesy uruchomione przez test&#46;

### Automatyzacja pull requestów

`.github/workflows/english-curriculum-validation.yml` to główny
przepływ pracy akceptacyjnej obejmujący różne środowiska uruchomieniowe&#46; `.github/workflows/curriculum-build-validation.yml`
i `.github/workflows/codeql.yml` zapewniają uzupełniające kontrole kompilacji/i bezpieczeństwa&#46;
W miarę możliwości rozbudowuj istniejące zadania zamiast powielać kosztowne kontrole&#46;

- Zadbaj, by zwykłe kontrole pull requestów były powtarzalne, nieuprzywilejowane i nie wymagały
  poświadczeń Azure ani płatnego provisioningu&#46;
- Przypinaj akcje innych firm zgodnie z dotychczasową praktyką repozytorium&#46;
  Nie uruchamiaj kodu z pull requestów z uprzywilejowanym `pull_request_target`
  tokenem&#46;
- Dołączaj przydatne informacje diagnostyczne dotyczące błędów, bez poświadczeń ani prywatnych
  szczegółów konfiguracji&#46; Pominięte lub zablokowane środowisko uruchomieniowe nie jest środowiskiem zaliczonym&#46;
- Dodawaj bezpośrednio powiązane testy regresyjne przy naprawianiu działania&#46; Podaj
  faktycznie testowaną wersję, środowisko i wynik polecenia&#46;

### Kontrole jakości kodu

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Zasady stylu kodu

### Python (Notatniki Jupyter)

- Przestrzegaj wytycznych PEP 8 dotyczących stylu kodu Pythona
- Używaj czytelnych nazw zmiennych, które wyjaśniają analizowane dane
- Przed komórkami kodu umieszczaj komórki Markdown z objaśnieniami
- Ograniczaj komórki kodu do pojedynczych zagadnień lub operacji
- Do przetwarzania danych używaj pandas, a do wizualizacji matplotlib
- Typowy wzorzec importów&#58;
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Stosuj istniejące wzorce i dobre praktyki komponentów Vue&#46;js 3
- Konfiguracja ESLint w `quiz-app/eslint.config.js`
- Używaj jednoplikowych komponentów Vue (plikach &#46;vue)
- Zachowuj architekturę opartą na komponentach
- Uruchom `npm run lint` przed zatwierdzeniem zmian

### Dokumentacja w Markdown

- Stosuj przejrzystą hierarchię nagłówków (# ## ### itd&#46;)
- Dodawaj bloki kodu z oznaczeniem języka
- Dodawaj tekst alternatywny do obrazów
- Odsyłaj do powiązanych lekcji i materiałów
- Zachowuj rozsądną długość wierszy dla czytelności
- Definiuj nowe terminy techniczne, wyjaśniaj znaczenie przykładu i łącz go
  z poprzednim zagadnieniem&#46; Wybieraj jasny, zachęcający język zamiast obietnic
  gwarantowanej dokładności lub rezultatów&#46;
- W nowych przewodnikach edukacyjnych wprowadzaj sekcje przed listami lub kodem&#46; Rozwijaj przykłady kodu
  od niewielkiej podstawy, przez dodanie jednego pomysłu, aż po wielokrotnego użytku
  operację; objaśniaj wyniki i prawdopodobne błędy&#46;
- Zachowuj przydatne kotwice nagłówków&#46; Wyraźnie oznaczaj pseudokod i materiały historyczne
  oraz dbaj o zgodność wierszy tabeli z definicjami kolumn&#46;
- Aktualizuj `study_guide.md` i `CHANGELOG.md` gdy zmiana wpływa na ścieżkę nauki
  lub obsługiwany sposób nauki&#46;

### Organizacja plików

- Treści lekcji w ponumerowanych folderach (01&#45;defining&#45;data&#45;science itd&#46;)
- Rozwiązania w dedykowanych `solution/` podfolderach
- Tłumaczenia odzwierciedlają angielską strukturę w `translations/` folderze
- Pliki danych przechowuj w `data/` lub folderach właściwych dla lekcji

## Kompilacja i wdrażanie

### Wdrażanie aplikacji quizowej

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Wdrażanie w Azure Static Web Apps

Aplikację quiz&#45;app można wdrożyć w Azure Static Web Apps&#58;

1. Utwórz zasób Azure Static Web App
2. Połącz repozytorium GitHub
3. Skonfiguruj ustawienia kompilacji&#58;
   - Lokalizacja aplikacji&#58; `quiz-app`
   - Lokalizacja wyników&#58; `dist`
4. Osobno skonfiguruj przepływ pracy hostingu i sprawdź bezpośredni link do wdrożonej podstrony

Przepływy pracy walidacji same nie konfigurują hostingu produkcyjnego&#46;
Użyj `public/staticwebapp.config.json`; przestarzałe `routes.json` nie jest
obsługiwaną konfiguracją&#46; Istniejący śledzony plik `quiz-app/dist` stanowi celowy
wyjątek od reguły dotyczącej wygenerowanych wyników&#58; odbuduj go na podstawie końcowych zmian źródłowych,
nigdy nie kopiuj zahaszowanego pakietu z innej gałęzi&#46;

### Witryna dokumentacji

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- To repozytorium nie zawiera konfiguracji kontenera programistycznego
- Postępuj zgodnie z `INSTALLATION.md` w dostępnym środowisku Codespaces
- Otwórz repozytorium w Codespace za pomocą interfejsu GitHub
- Jawnie zainstaluj przypięte zależności Pythona i JavaScript

## Wytyczne dotyczące pull requestów

### Przed wysłaniem

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format tytułu PR

- Używaj jasnych, opisowych tytułów
- Format: `[Component] Brief description`
- Przykłady&#58;
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Wymagane kontrole

- Upewnij się, że cały kod działa bez błędów
- Sprawdź, czy referencyjne notatniki i zadeklarowane komórki konfiguracji ćwiczeń wykonują się;
  zachowaj celowe ćwiczenia i ściśle określone wyjątki dydaktyczne
- Potwierdź, że aplikacje Vue&#46;js kompilują się pomyślnie
- Sprawdź, czy odnośniki w dokumentacji działają
- Przetestuj aplikację quizową, jeśli została zmieniona
- Sprawdź, czy niezwiązane z zadaniem/wygenerowane tłumaczenia pozostały bez zmian
- Osobno sprawdź odpowiednie kontrole R, baz danych, arkuszy kalkulacyjnych, przeglądarki i chmury;
  udokumentuj niedostępne kontrole, zamiast twierdzić, że pomyślne lokalne uruchomienie
  dowodzi poprawności działania całego kursu

### Wytyczne dotyczące współtworzenia

- Przestrzegaj istniejącego stylu i wzorców kodu
- Dodawaj objaśniające komentarze do złożonej logiki
- Aktualizuj odpowiednią dokumentację
- W stosownych przypadkach testuj zmiany w różnych modułach lekcji
- Zapoznaj się z plikiem CONTRIBUTING&#46;md

## Dodatkowe uwagi

### Często używane biblioteki

- **pandas**: Przetwarzanie i analiza danych
- **numpy**: Obliczenia numeryczne
- **matplotlib**: Wizualizacja danych i tworzenie wykresów
- **seaborn**: Statystyczna wizualizacja danych (niektóre lekcje)
- **scikit-learn**: Uczenie maszynowe (zaawansowane lekcje)

### Praca z plikami danych

- Pliki danych znajdujące się w `data/` folderze lub katalogach właściwych dla danej lekcji
- Większość notatników oczekuje plików danych w ścieżkach względnych
- Podstawowym formatem danych są pliki CSV
- Niektóre lekcje wykorzystują format JSON w przykładach danych nierelacyjnych

### Obsługa wielu języków

- Ponad 40 tłumaczeń językowych ze wskazówkami dotyczącymi Co-op Translatora w repozytorium
- YAML Co-op Translatora to szablon/materiał referencyjny w
  `.github/PULL_REQUEST_TEMPLATE/`; nie jest uruchamiany z tego katalogu
- Tłumaczenia w `translations/` folderze z kodami języków
- Tłumaczenia quizów w `quiz-app/src/assets/translations/`

### Opcje środowiska programistycznego

1. **Programowanie lokalne**: Zainstaluj lokalnie Python, Jupyter i Node.js
2. **GitHub Codespaces**: Środowisko programistyczne w przeglądarce z jawną konfiguracją kursu
3. **Kontenery niestandardowe**: Środowiska zarządzane przez współtwórców; nie ma dostarczonej konfiguracji Dev Container
4. **Inne platformy do obsługi notatników**: Opcjonalne środowiska wymagające własnego sprawdzenia zależności i sposobu uruchamiania

### Wytyczne dotyczące zawartości lekcji

- Każda lekcja jest samodzielna, ale opiera się na wcześniejszych zagadnieniach
- Quizy przed lekcją sprawdzają wcześniejszą wiedzę
- Quizy po lekcji utrwalają wiedzę
- Zadania zapewniają praktyczne ćwiczenia
- Notatki graficzne przedstawiają podsumowania w formie wizualnej

### Rozwiązywanie typowych problemów

**Problemy z jądrem Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Błędy podczas instalacji npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Błędy importowania w notatnikach:**

- Sprawdź, czy zainstalowano wszystkie wymagane biblioteki
- W lokalnym profilu kursu używaj Pythona 3.12 lub 3.13; Azure ML ma osobny profil zależności
- Upewnij się, że środowisko wirtualne jest aktywne

**Docsify się nie ładuje:**

- Sprawdź, czy serwer działa z katalogu głównego repozytorium
- Sprawdź, czy `index.html` istnieje
- Upewnij się, że dostęp do sieci jest prawidłowy (port 3000)

### Zagadnienia dotyczące wydajności

- Wczytywanie dużych zbiorów danych w notatnikach może zająć trochę czasu
- Renderowanie złożonych wykresów może być powolne
- Serwer deweloperski Vue.js umożliwia automatyczne przeładowywanie, co przyspiesza iterację
- Kompilacje produkcyjne są zoptymalizowane i zminifikowane

### Uwagi dotyczące bezpieczeństwa

- Nie należy zatwierdzać w repozytorium poufnych danych ani danych uwierzytelniających
- Korzystaj z udokumentowanej metody uwierzytelniania platformy Azure bez kluczy. Nie umieszczaj
  tożsamości kont, danych uwierzytelniających, prywatnych źródeł pakietów ani ciągów
  połączeń w przykładach, zrzutach ekranu, wynikach notatników ani publicznych raportach.
- Lekcje związane z platformą Azure mogą wymagać danych uwierzytelniających do konta Azure
- Aktualizuj zależności, aby uwzględniały poprawki zabezpieczeń

## Współtworzenie tłumaczeń

- Postępuj zgodnie z procesem tłumaczenia przyjętym przez opiekunów projektu; nie uruchamiaj ani nie zmieniaj
  automatyzacji tłumaczeń w ramach aktualizacji dotyczącej wyłącznie treści w języku angielskim
- Ręczne poprawki zwiększające dokładność tłumaczenia są mile widziane
- Zachowaj istniejącą strukturę folderów tłumaczeń
- Zaktualizuj linki do quizów, dodając parametr języka: `?loc=fr`
- Sprawdź, czy przetłumaczone lekcje są prawidłowo wyświetlane

## Powiązane materiały

- Główny program nauczania: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Centrum dla uczniów: https://learn.microsoft.com/training/student-hub/
- Dedykowany kanał na Discordzie: https://aka.ms/foundry/discord
- Inne programy nauczania Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Utrzymanie projektu

- Regularne aktualizacje, dzięki którym treści pozostają aktualne
- Zapraszamy do współtworzenia społeczności
- Zgłoszenia są śledzone w GitHubie
- Pull requesty są sprawdzane przez opiekunów programu nauczania
- Comiesięczne przeglądy i aktualizacje treści

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->