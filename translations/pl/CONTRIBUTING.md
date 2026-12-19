# Współtworzenie programu nauczania Data Science for Beginners

Dziękujemy za zainteresowanie współtworzeniem programu nauczania Data Science for Beginners! Zapraszamy do współpracy całą społeczność.

## Spis treści

- [Kodeks postępowania](#code-of-conduct)
- [Jak mogę wnieść swój wkład?](#how-can-i-contribute)
- [Pierwsze kroki](#getting-started)
- [Wytyczne dotyczące współtworzenia](#contribution-guidelines)
- [Proces tworzenia pull requesta](#pull-request-process)
- [Wytyczne stylistyczne](#style-guidelines)
- [Umowa licencyjna współtwórcy](#contributor-license-agreement)

## Kodeks postępowania

W tym projekcie obowiązuje [Kodeks postępowania dotyczący oprogramowania open source firmy Microsoft](https://opensource.microsoft.com/codeofconduct/).
Więcej informacji znajdziesz w [sekcji FAQ dotyczącej kodeksu postępowania](https://opensource.microsoft.com/codeofconduct/faq/)
lub skontaktuj się z [opencode@microsoft.com](mailto:opencode@microsoft.com) w razie dodatkowych pytań lub uwag.

## Jak mogę wnieść swój wkład?

### Zgłaszanie błędów

Pytania dotyczące kursu lub konfiguracji zadaj na
[dedykowanym kanale Discord](https://aka.ms/foundry/discord).
W przypadku błędu w lekcji lub przykładzie, który można odtworzyć, sprawdź istniejące
[zgłoszenia](https://github.com/microsoft/Data-Science-For-Beginners/issues) aby uniknąć duplikatów.
Jeśli nie masz pewności, czy problem jest błędem, zapytaj na Discordzie i opisz, co już zostało przez Ciebie wypróbowane.
Zgłaszając błąd, podaj jak najwięcej szczegółów:

- **Użyj jasnego i opisowego tytułu**
- **Opisz dokładne kroki pozwalające odtworzyć problem**
- **Podaj konkretne przykłady** (fragmenty kodu, zrzuty ekranu)
- **Opisz zaobserwowane zachowanie i oczekiwany rezultat**
- **Podaj szczegóły dotyczące swojego środowiska** (system operacyjny, wersja Pythona, przeglądarka)

Nie umieszczaj danych logowania ani prywatnych danych w zgłoszeniach lub na zrzutach ekranu. Podejrzenia dotyczące
luk w zabezpieczeniach zgłaszaj prywatnie zgodnie z opisem w pliku [SECURITY.md](SECURITY.md).

### Propozycje ulepszeń

Zapraszamy do zgłaszania propozycji ulepszeń! Zgłaszając propozycje ulepszeń:

- **Użyj jasnego i opisowego tytułu**
- **Szczegółowo opisz proponowane ulepszenie**
- **Wyjaśnij, dlaczego to ulepszenie byłoby przydatne**
- **W stosownych przypadkach wymień podobne funkcje w innych projektach**

### Współtworzenie dokumentacji

Zawsze doceniamy ulepszenia dokumentacji:

- **Popraw literówki i błędy gramatyczne**
- **Zwiększ przejrzystość wyjaśnień**
- **Dodaj brakującą dokumentację**
- **Zaktualizuj nieaktualne informacje**
- **Dodaj przykłady lub przypadki użycia**

### Współtworzenie kodu

Zapraszamy do współtworzenia kodu, w tym:

- **nowych lekcji lub ćwiczeń**
- **poprawek błędów**
- **ulepszeń istniejących notatników**
- **nowych zbiorów danych lub przykładów**
- **ulepszeń aplikacji quizowej**

## Pierwsze kroki

### Wymagania wstępne

Zanim wniesiesz swój wkład, upewnij się, że masz:

1. konto GitHub
2. Git zainstalowany w systemie
3. Pythona 3.12 lub 3.13 oraz główne `requirements.txt` środowisko do lokalnego uruchamiania lekcji Pythona
4. Node.js i npm (w przypadku współtworzenia aplikacji quizowej)
5. znajomość struktury programu nauczania

Zapoznaj się z [INSTALLATION.md](INSTALLATION.md) aby uzyskać szczegółowe instrukcje konfiguracji.

### Utwórz fork i sklonuj repozytorium

1. **Utwórz fork repozytorium** w serwisie GitHub
2. **Sklonuj swój fork** lokalnie:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Dodaj zdalne repozytorium upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Utwórz gałąź

Utwórz nową gałąź na potrzeby swoich prac:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Konwencje nazewnictwa gałęzi:

- `feature/` - Nowe funkcje lub lekcje
- `fix/` - Poprawki błędów
- `docs/` - Zmiany w dokumentacji
- `refactor/` - Refaktoryzacja kodu

## Wytyczne dotyczące współtworzenia

### Treść lekcji

Współtworząc lekcje lub modyfikując istniejące:

1. **Zachowaj istniejącą strukturę**:
   - README.md z treścią lekcji
   - notatnik Jupyter z ćwiczeniami
   - zadanie (jeśli dotyczy)
   - odnośnik do quizów wstępnego i końcowego

2. **Uwzględnij następujące elementy**:
   - jasne cele nauczania
   - wyjaśnienia krok po kroku
   - przykłady kodu z komentarzami
   - ćwiczenia do samodzielnego wykonania
   - odnośniki do dodatkowych materiałów

3. **Zadbaj o dostępność**:
   - Używaj jasnego, prostego języka
   - Dodawaj tekst alternatywny do obrazów
   - Umieszczaj komentarze w kodzie
   - Uwzględniaj różne style uczenia się

### Notatniki Jupyter

1. **Wyczyść wszystkie wyniki** przed zatwierdzeniem zmian:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Dodaj komórki Markdown** z objaśnieniami

3. **Stosuj spójne formatowanie**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Przetestuj notatnik** dokładnie przed przesłaniem

### Kod w Pythonie

Przestrzegaj wytycznych [PEP 8](https://www.python.org/dev/peps/pep-0008/) dotyczących stylu:

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Współtworzenie aplikacji quizowej

Modyfikując aplikację quizową:

1. **Przetestuj lokalnie**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Uruchom linter**:
   ```bash
   npm run lint
   ```

3. **Upewnij się, że kompilacja przebiega pomyślnie**:
   ```bash
   npm run build
   ```

4. **Przestrzegaj wytycznych stylistycznych Vue.js** i stosuj istniejące wzorce

### Tłumaczenia

Dodając lub aktualizując tłumaczenia:

1. Postępuj zgodnie ze strukturą w `translations/` folderze
2. Używaj kodu języka jako nazwy folderu (np. `fr` dla języka francuskiego)
3. Zachowaj taką samą strukturę plików jak w wersji angielskiej
4. Zaktualizuj odnośniki do quizów, dodając parametr języka: `?loc=fr`
5. Przetestuj wszystkie odnośniki i formatowanie

## Proces tworzenia pull requesta

### Przed przesłaniem

1. **Zaktualizuj swoją gałąź** o najnowsze zmiany:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Przetestuj swoje zmiany**:
   - Uruchom wszystkie zmodyfikowane notatniki
   - Przetestuj aplikację quizową, jeśli została zmodyfikowana
   - Sprawdź, czy wszystkie odnośniki działają
   - Sprawdź pisownię i gramatykę

3. **Zatwierdź swoje zmiany**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Pisz jasne komunikaty zatwierdzenia:
   - Używaj czasu teraźniejszego („Add feature”, a nie „Added feature”)
   - Używaj trybu rozkazującego („Move cursor to...”, a nie „Moves cursor to...”)
   - Ogranicz pierwszą linię do 72 znaków
   - W stosownych przypadkach odwołuj się do zgłoszeń i pull requestów

4. **Wypchnij zmiany do swojego forka**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Tworzenie pull requesta

1. Przejdź do [repozytorium](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknij „Pull requests” → „New pull request”
3. Kliknij „compare across forks”
4. Wybierz swój fork i gałąź
5. Kliknij „Create pull request”

### Format tytułu pull requesta

Używaj jasnych, opisowych tytułów w następującym formacie:

```text
[Component] Brief description
```

Przykłady:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Opis pull requesta

W opisie pull requesta uwzględnij:

- **Co**: Jakie zmiany zostały wprowadzone?
- **Dlaczego**: Dlaczego te zmiany są potrzebne?
- **Jak**: Jak wprowadzono te zmiany?
- **Testowanie**: Jak przetestowano zmiany?
- **Zrzuty ekranu**: W przypadku zmian wizualnych dołącz zrzuty ekranu
- **Powiązane zgłoszenia**: Odnośnik do powiązanych zgłoszeń (np. „Naprawia #123")

### Proces weryfikacji

1. **Automatyczne kontrole** zostaną uruchomione dla Twojego pull requesta
2. **Opiekunowie projektu zweryfikują** Twój wkład
3. **Uwzględnij uwagi** wprowadzając dodatkowe zmiany
4. Po zatwierdzeniu **opiekun projektu scali** Twój pull request

### Po scaleniu pull requesta

1. Usuń swoją gałąź:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Zaktualizuj swój fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Wytyczne stylistyczne

### Markdown

- Stosuj spójne poziomy nagłówków
- Umieszczaj puste wiersze między sekcjami
- Używaj bloków kodu z oznaczeniem języka:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Dodawaj tekst alternatywny do obrazów: `![Alt text](image.png)`
- Zachowuj rozsądną długość wierszy (około 80–100 znaków)

### Python

- Przestrzegaj wytycznych stylistycznych PEP 8
- Używaj znaczących nazw zmiennych
- Dodawaj docstringi do funkcji
- W stosownych przypadkach dodawaj adnotacje typów:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Stosuj istniejące wzorce komponentów Vue.js 3
- Korzystaj z dostarczonej konfiguracji ESLint
- Pisz modularne, wielokrotnego użytku komponenty
- Dodawaj komentarze do złożonej logiki

### Organizacja plików

- Przechowuj powiązane pliki razem
- Używaj opisowych nazw plików
- Zachowuj istniejącą strukturę katalogów
- Nie zatwierdzaj niepotrzebnych plików (.DS_Store, .pyc, node_modules, itp.)

## Umowa licencyjna współtwórcy

Ten projekt zaprasza do współtworzenia i zgłaszania sugestii. Większość form współpracy wymaga
zaakceptowania umowy licencyjnej współtwórcy (CLA) potwierdzającej, że masz prawo
i faktycznie udzielasz nam praw do korzystania z Twojego wkładu. Szczegóły znajdziesz na stronie
https://cla.microsoft.com.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz
dostarczyć CLA, i odpowiednio oznaczy pull request (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z
instrukcjami przekazanymi przez bota. Wystarczy zrobić to tylko raz we wszystkich repozytoriach korzystających z naszego CLA.

## Pytania?

Pytania dotyczące kursu lub konfiguracji zadaj na
[dedykowanym kanale Discord](https://aka.ms/foundry/discord).
Zapoznaj się z [SUPPORT.md](SUPPORT.md) aby znaleźć przewodniki konfiguracji oraz
instrukcje zgłaszania błędów, które można odtworzyć, lub próśb o dodanie funkcji.

## Dziękujemy!

Twój wkład sprawia, że ten program nauczania staje się lepszy dla wszystkich. Dziękujemy za poświęcony czas i zaangażowanie.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->