# Projekt wizualizacji danych „Niebezpieczne związki”

Aby rozpocząć, zainstaluj npm i Node.js **20.19+ lub 22.12+**. Zainstaluj zależności (`npm ci`), a następnie uruchom projekt lokalnie (`npm run serve`).

## Konfiguracja projektu
```
npm ci
```

### Kompiluje i automatycznie przeładowuje zmiany na potrzeby programowania
```
npm run serve
```

### Kompiluje i minimalizuje kod na potrzeby produkcji
```
npm run build
```

### Sprawdza kod za pomocą ESLint
```
npm run lint
```

### Dostosowywanie konfiguracji
Zobacz [dokumentację konfiguracji Vite](https://vite.dev/config/).
Serwer programistyczny nasłuchuje wyłącznie na localhost. Pliki produkcyjne są zapisywane w `dist`.
Kompilacja zgodności Vue pozwala zachować działanie komponentu `vue-d3-network` z lekcji
bez zachowywania przestarzałego łańcucha zależności Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->