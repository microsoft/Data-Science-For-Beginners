# Projekt wizualizacji danych „Niebezpieczne związki”

Użyj obsługiwanej wersji Node.js zgodnej z profilem obowiązującym w całym repozytorium w [INSTALLATION.md](../../../INSTALLATION.md), która również spełnia wymaganie tej aplikacji dotyczące silnika. npm jest dołączony do Node.js. Uruchom poniższe polecenia z tego `solution` katalogu.

## Konfiguracja projektu

```shell
npm ci
```

### Kompilacja i automatyczne ponowne ładowanie podczas programowania

```shell
npm run serve
```

### Kompilacja i minimalizacja na potrzeby produkcyjne

```shell
npm run build
```

### Sprawdzanie kodu za pomocą ESLint

```shell
npm run lint
```

### Dostosowywanie konfiguracji

Zobacz [dokumentację konfiguracji Vite](https://vite.dev/config/).
Serwer programistyczny nasłuchuje wyłącznie na localhost. Pliki produkcyjne są zapisywane w `dist`.
Tryb zgodności Vue sprawia, że komponent `vue-d3-network` z lekcji działa
bez konieczności zachowywania przestarzałego łańcucha zależności Vue CLI.

### Zweryfikuj graf

Uruchom `npm test` tutaj, aby sprawdzać tożsamość obu zbiorów danych (176 liter i 15 znaków, w tym litera 1) oraz odrzucania nieznanych nazw. Kod początkowy `createLinks()` pozostaje ćwiczeniem. Adapter D3 kopiuje węzły i łącza do niereaktywnego stanu symulacji, dzięki czemu aktualizacje współrzędnych D3 nie uruchamiają wielokrotnie obserwatorów wejścia Vue; jego callback ticka odświeża renderowany graf, a odmontowanie zatrzymuje symulację.

W przypadku testów w przeglądarce przygotuj Chromium dla Playwrighta, korzystając z zatwierdzonej procedury instalacji przeglądarki. Możesz ustawić `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` na istniejący plik wykonywalny Chromium zamiast go pobierać. W katalogu głównym repozytorium zbuduj obie aplikacje poza katalogami wyjściowymi w źródłach, a następnie uruchom:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Test uruchamia serwer dostępny wyłącznie lokalnie, blokuje zewnętrzne żądania przeglądarki i sprawdza węzły/łącza, animacje, zmianę rozmiaru i sprzątanie, zapisuje zrzuty ekranu w `3-Data-Visualization/artifacts`, a następnie zamyka przeglądarkę i serwer. Przed kompilacją zainstaluj zależności w obu katalogach aplikacji; Playwright jest zależnością deweloperską wyłącznie rozwiązania.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->