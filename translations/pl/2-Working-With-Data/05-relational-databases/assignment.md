# Wyświetlanie danych o lotniskach

Udostępniono [bazę danych](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) opartą na [SQLite](https://sqlite.org/index.html) zawierającą informacje o lotniskach. Schemat przedstawiono poniżej. Użyjesz rozszerzenia [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) w [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) do wyświetlania informacji o lotniskach w różnych miastach.

## Instrukcje

Aby rozpocząć zadanie, musisz wykonać kilka czynności. Zainstalujesz potrzebne narzędzia i pobierzesz przykładową bazę danych.

### Konfiguracja systemu

Do pracy z bazą danych możesz użyć Visual Studio Code i rozszerzenia SQLite.

1. Przejdź do [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) i postępuj zgodnie z instrukcjami, aby zainstalować Visual Studio Code
1. Zainstaluj rozszerzenie [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) zgodnie z instrukcjami na stronie Marketplace

### Pobieranie i otwieranie bazy danych

Następnie pobierz i otwórz bazę danych.

1. Pobierz [plik bazy danych z GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) i zapisz go w katalogu
1. Otwórz Visual Studio Code
1. Otwórz bazę danych w rozszerzeniu SQLite, wybierając **Ctl-Shift-P** (lub **Cmd-Shift-P** na komputerze Mac) i wpisując `SQLite: Open database`
1. Wybierz **Wybierz bazę danych z pliku** i otwórz pobrany wcześniej plik **airports.db** plik
1. Po otwarciu bazy danych (na ekranie nie pojawi się żadna zmiana), utwórz nowe okno zapytania, wybierając **Ctl-Shift-P** (lub **Cmd-Shift-P** na komputerze Mac) i wpisując `SQLite: New query`

Po otwarciu nowe okno zapytania umożliwia wykonywanie instrukcji SQL na bazie danych. Możesz użyć polecenia **Ctl-Shift-Q** (lub **Cmd-Shift-Q** na komputerze Mac) aby wykonywać zapytania na bazie danych.

> [!NOTE] 
> Więcej informacji o rozszerzeniu SQLite znajdziesz w [dokumentacji](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schemat bazy danych

Schemat bazy danych określa projekt i strukturę jej tabel. Baza danych **airports** ma dwie tabele: `cities`zawierającą listę miast w Wielkiej Brytanii i Irlandii oraz `airports`zawierającą listę wszystkich lotnisk. Ponieważ niektóre miasta mogą mieć kilka lotnisk, utworzono dwie tabele do przechowywania tych informacji. W tym ćwiczeniu użyjesz złączeń, aby wyświetlić informacje o różnych miastach.

| Miasta           |
| ---------------- |
| id (klucz główny, liczba całkowita) |
| city (tekst)      |
| country (tekst)   |

| Lotniska                         |
| -------------------------------- |
| id (klucz główny, liczba całkowita)                 |
| name (tekst)                      |
| code (tekst)                      |
| city_id (klucz obcy wskazujący id w tabeli **Cities**) |

## Zadanie

Utwórz zapytania zwracające następujące informacje:

1. wszystkie nazwy miast z tabeli `Cities` tabeli
1. wszystkie miasta w Irlandii z tabeli `Cities` tabeli
1. wszystkie nazwy lotnisk wraz z ich miastem i krajem
1. wszystkie lotniska w Londynie w Wielkiej Brytanii

## Kryteria oceny

| Wzorowo | Zadowalająco | Wymaga poprawy |
| --------- | -------- | ----------------- |
| Cztery wykonywalne zapytania tylko do odczytu zwracają wymagane kolumny i prawidłowe wiersze; wyjaśniają, dlaczego niektóre lotniska nie mają dopasowania | Działają co najmniej trzy zapytania, ale złączenia lub interpretacja wymagają wyjaśnienia | Mniej niż trzy poprawne zapytania lub złączenie bez pasującego klucza |

## Zapytania referencyjne i weryfikacja

Repozytorium zawiera już plik `airports.db`; po sklonowaniu nie trzeba go pobierać. Możesz odpytywać bazę lokalnie za pomocą edytora obsługującego SQLite lub modułu z biblioteki standardowej Pythona `sqlite3` Nie edytuj bazy danych, aby uzyskać zgodne liczby wierszy.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

W dołączonej wersji oczekuj **170**, **16**, **180** i **6** wierszy, odpowiednio. Jest 181 lotnisk, ale jedno nie ma pasującego miasta; złączenie wewnętrzne je pomija. Znajdź je za pomocą zapytania `LEFT JOIN` i `WHERE cities.id IS NULL`. Złączenie może też zwiększyć liczbę wierszy, jeśli klucze nie są unikatowe, dlatego zawsze sprawdzaj klucze, zamiast zakładać, że tabele mają taką samą liczbę wierszy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->