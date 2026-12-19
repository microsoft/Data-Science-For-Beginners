# Przykłady nauki o danych dla początkujących

Witamy w katalogu przykładów! Ten zbiór prostych, dobrze skomentowanych przykładów pomoże Ci rozpocząć naukę o danych, nawet jeśli dopiero zaczynasz.

## 📚 Co tu znajdziesz

Każdy przykład jest samodzielny i zawiera:

- **Jasne komentarze** wyjaśniające każdy krok
- **Prosty, czytelny kod** demonstrujący jedną koncepcję naraz
- **Kontekst z życia wzięty** pomagający zrozumieć, kiedy i dlaczego używać tych technik
- **Oczekiwane wyniki** aby wiedzieć, czego się spodziewać

## 🚀 Pierwsze kroki

### Wymagania wstępne

Przed uruchomieniem tych przykładów upewnij się, że masz:

- Środowisko opisane w [Przewodniku instalacji](../INSTALLATION.md): CPython 3.13.5 to powtarzalna wersja bazowa używana w materiałach dydaktycznych; obsługiwane są również Python 3.12 i aktualizowane wydania 3.13. Zanim wybierzesz starszą, konkretną wersję poprawkową, zapoznaj się z uwagą dotyczącą bezpieczeństwa w przewodniku.
- Podstawową umiejętność uruchamiania skryptów Pythona

### Instalowanie wymaganych bibliotek

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Uruchamianie przykładów

Skrypty wyszukują dołączone zbiory danych względem położenia własnych plików, dlatego działają zarówno z poziomu katalogu głównego repozytorium, jak i z `examples`. Na przykład:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Przykład 05 zatrzymuje się po przedstawieniu pytań. Użyj `--no-pause` aby uruchomić go bez nadzoru. Przykłady 04 i 05 zapisują odpowiednio cztery wykresy dotyczące miodu i dwa wykresy dotyczące ptaków; jeśli nie podasz `--output-dir`, obrazy zostaną zapisane w bieżącym katalogu. Nie zatwierdzaj wygenerowanych wykresów w repozytorium. Na komputerze bez interfejsu graficznego ustaw `MPLBACKEND=Agg` w powłoce przed uruchomieniem.

Oczekiwane wyniki kontrolne: przykład 01 podaje średnią równą **87.60** oraz najwyższy wynik Diany równy **95**; ; przykład 02 wczytuje **443 wiersze i 13 kolumn**; ; przykład 03 wskazuje **ND** o wartości **33 120 000 funtów** w 2012 r. Przykład 05 wskazuje łabędzia niemego jako najcięższego ptaka, a bielika jako ptaka o największej rozpiętości skrzydeł w dołączonym zbiorze danych. Są to wyniki historyczne pochodzące ze zbioru danych, a nie aktualne szacunki populacji ani produkcji.

Uruchom `python -m unittest discover -s scripts -p "test_examples.py"` z katalogu głównego repozytorium, aby sprawdzić skrypty, katalogi robocze, przekierowane wyjście oraz wygenerowane pliki PNG.

## 📖 Przegląd przykładów

### 1. Hello World — nauka o danych

**Plik:** `01_hello_world_data_science.py`

Twój pierwszy program do nauki o danych! Dowiesz się, jak:

- Wczytać prosty zbiór danych
- Wyświetlić podstawowe informacje o danych
- Wyświetlić pierwsze wyniki nauki o danych

Idealny przykład dla początkujących, którzy chcą zobaczyć w praktyce swój pierwszy program do nauki o danych.

---

### 2. Wczytywanie i eksploracja danych

**Plik:** `02_loading_data.py`

Poznaj podstawy pracy z danymi:

- Wczytywanie danych z plików CSV
- Wyświetlanie kilku pierwszych wierszy zbioru danych
- Uzyskiwanie podstawowych statystyk dotyczących danych
- Poznawanie typów danych

To często pierwszy krok w każdym projekcie z zakresu nauki o danych!

---

### 3. Prosta analiza danych

**Plik:** `03_simple_analysis.py`

Przeprowadź swoją pierwszą analizę danych:

- Obliczanie podstawowych statystyk ((średnia, mediana, moda))
- Znajdowanie wartości maksymalnych i minimalnych
- Zliczanie wystąpień wartości
- Filtrowanie danych według warunków

Zobacz, jak odpowiadać na proste pytania dotyczące danych.

---

### 4. Podstawy wizualizacji danych

**Plik:** `04_basic_visualization.py`

Utwórz swoje pierwsze wizualizacje:

- Tworzenie prostego wykresu słupkowego
- Tworzenie wykresu liniowego
- Tworzenie wykresu kołowego
- Zapisywanie wizualizacji jako obrazów

Naucz się przedstawiać swoje ustalenia w formie wizualnej!

---

### 5. Praca z rzeczywistymi danymi

**Plik:** `05_real_world_example.py`

Połącz wszystko w kompletny przykład:

- Wczytaj rzeczywiste dane z repozytorium
- Sprawdź brakujące dane i wyjaśnij, jakie metody ich czyszczenia będą odpowiednie
- Przeprowadź analizę
- Utwórz czytelne wizualizacje
- Wyciągnij wnioski

Ten przykład pokazuje kompletny proces pracy — od początku do końca.

---

## 🎯 Jak korzystać z tych przykładów

1. **Zacznij od początku**: Przykłady są ponumerowane według rosnącego poziomu trudności. Zacznij od `01_hello_world_data_science.py` i przechodź dalej po kolei.

2. **Czytaj komentarze**: Każdy plik zawiera szczegółowe komentarze wyjaśniające, co robi kod i dlaczego. Czytaj je uważnie!

3. **Eksperymentuj**: Spróbuj zmodyfikować kod. Co się stanie, jeśli zmienisz jakąś wartość? Zepsuj coś i napraw — tak właśnie się uczysz!

4. **Uruchamiaj kod**: Uruchom każdy przykład i obserwuj wyniki. Porównaj je ze swoimi oczekiwaniami.

5. **Rozwijaj przykłady**: Gdy zrozumiesz przykład, spróbuj go rozbudować, dodając własne pomysły.

## 💡 Wskazówki dla początkujących

- **Nie spiesz się**: Poświęć czas na zrozumienie każdego przykładu, zanim przejdziesz do następnego
- **Samodzielnie wpisuj kod**: Nie ograniczaj się do kopiowania i wklejania. Wpisywanie kodu pomaga się uczyć i zapamiętywać
- **Sprawdzaj nieznane pojęcia**: Jeśli napotkasz coś, czego nie rozumiesz, poszukaj informacji w internecie lub w głównych lekcjach
- **Zadawaj pytania**: Dołącz do [dedykowanego kanału Discord](https://aka.ms/foundry/discord) jeśli potrzebujesz pomocy
- **Ćwicz regularnie**: Staraj się programować codziennie choć przez chwilę, zamiast odbywać długie sesje raz w tygodniu

## 🔗 Następne kroki

Po ukończeniu tych przykładów możesz:

- Przejść przez lekcje głównego programu nauczania
- Wykonać zadania w folderach poszczególnych lekcji
- Poznać notatniki Jupyter, aby zgłębić temat
- Stworzyć własne projekty z zakresu nauki o danych

## 📚 Dodatkowe materiały

- [Główny program nauczania](../README.md) — kompletny kurs składający się z 20 lekcji
- [Dla nauczycieli](../for-teachers.md) — jak korzystać z tego programu w klasie
- [Microsoft Learn](https://docs.microsoft.com/learn/) — bezpłatne materiały edukacyjne online
- [Dokumentacja Pythona](https://docs.python.org/3/) — oficjalna dokumentacja języka Python

## 🤝 Współtworzenie

Znalazłeś błąd lub masz pomysł na nowy przykład? Zachęcamy do współtworzenia! Zapoznaj się z naszym [Przewodnikiem dla współtwórców](../CONTRIBUTING.md).

---

**Powodzenia w nauce! 🎉**

Pamiętaj: każdy ekspert kiedyś był początkujący. Rób małe kroki i nie bój się popełniać błędów — są częścią procesu nauki!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->