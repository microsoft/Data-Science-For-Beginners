# Wizualizacje w R

Angielskie alternatywy w R obejmują lekcje 09–12 i korzystają z tych samych dołączonych zbiorów danych co ścieżka Python. Lekcja 13 wykorzystuje [wspólny projekt sieciowy JavaScript](../13-meaningful-visualizations/README.md), a nie osobną aplikację R.

Przed rozpoczęciem przygotuj aktualnie wspieraną instalację R z **ggplot2 w wersji 4.0 lub nowszej** oraz **dplyr w wersji 1.1 lub nowszej** zatwierdzonym przez organizację procesem korzystania z pakietów z serwera lustrzanego CRAN/; przykłady analityczne nigdy nie instalują pakietów ani nie pobierają danych. W tych przykładach nie potrzebujesz tidyverse, lubridate, colorspace, webr ani waffle.

## Uruchamianie lekcji

Ustaw katalog roboczy R na katalog zawierający plik README danej lekcji (na przykład `3-Data-Visualization/R/09-visualization-quantities`). Uruchom jej `r` bloki kodu po kolei w nowej sesji R. Ścieżki do danych, takie jak `../../../data/birds.csv` są względne wobec tego katalogu. Istniejące ilustracje są historyczne; kod definiuje aktualne etykiety, agregację i semantykę wykresów.

Wymagane pakiety można sprawdzić bez instalowania czegokolwiek:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Weryfikacja angielskich przykładów

Z katalogu głównego repozytorium, przy dostępnych Pythonie i `Rscript` w PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Program uruchamiający wyodrębnia bloki R tylko z czterech angielskich plików README lekcji i wykonuje każdą sekwencję w **nowym** `Rscript --vanilla` procesie, drukuje obiekty ggplot do pliku PDF oraz sprawdza sumy zbiorów danych i agregację. Nigdy nie wykonuje bloków oznaczonych w powłoce jako/ani treści zlokalizowanych. Skrypty, pliki PDF i dzienniki są zapisywane w ignorowanym katalogu `3-Data-Visualization/artifacts/r`; żaden notatnik źródłowy ani ilustracja nie zostają nadpisane.

Brak środowiska uruchomieniowego R lub pakietu oznacza **niezaliczony etap walidacji**, a nie zaliczenie. Uruchom to polecenie na komputerze z R, aby sprawdzić swoje zmiany; testy notebooków w Pythonie ani testy JavaScript nie weryfikują R. Zobacz [raport walidacji](../../VALIDATION.md) repozytorium, w którym wyjaśniono różnicę między lokalną dostępnością środowiska uruchomieniowego a ukończonymi przebiegami CI dla R.

## Ćwiczenia i oczekiwane wyniki

- [09: Ilości](09-visualization-quantities/README.md): 443 rekordy gatunków ptaków; suma liczebności kategorii wynosi 443. Zachowaj w źródle podejrzane obserwacje rozpiętości skrzydeł.
- [10: Rozkłady](10-visualization-distributions/README.md): 193 rekordy gatunków w podzbiorze 1–60 g; wspólne przedziały i rzetelne etykiety liczebności.
- [11: Proporcje](11-visualization-proportions/README.md): 8124 obserwacje grzybów; 4208 jadalnych i 3916 trujących. Wykres typu waffle z 1000 kafelków stosuje jawne zaokrąglanie.
- [12: Zależności](12-visualization-relationships/README.md): 626 obserwacji miodu w poszczególnych stanach/i latach; sumy oraz wydajność ważona liczbą kolonii różnią się od nieważonej średniej ceny w stanie.
- [13: Znaczące wizualizacje](13-meaningful-vizualizations/README.md): wspólne ćwiczenie i zadanie dotyczące grafów.

Zadania pozostają pracą uczących się. Ćwiczenie w Excelu polega na ręcznym przeglądzie wykresu; uruchomienie tych kontroli nie oznacza jego ukończenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->