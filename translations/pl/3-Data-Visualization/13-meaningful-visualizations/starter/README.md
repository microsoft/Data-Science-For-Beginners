# Projekt wizualizacji danych „Niebezpieczne związki”

Użyj obsługiwanej wersji Node.js z profilu obejmującego całe repozytorium w [INSTALLATION.md](../../../INSTALLATION.md), która spełnia również wymagania tej aplikacji dotyczące silnika. npm jest dołączony do Node.js. Uruchom poniższe polecenia z tego `starter` katalogu.

## Konfiguracja projektu

```shell
npm ci
```

### Kompiluje i automatycznie przeładowuje zmiany na potrzeby programowania

```shell
npm run serve
```

### Kompiluje i minimalizuje kod na potrzeby produkcji

```shell
npm run build
```

### Sprawdza kod za pomocą ESLint

```shell
npm run lint
```

### Dostosowywanie konfiguracji

Zobacz [dokumentację konfiguracji Vite](https://vite.dev/config/).
Serwer programistyczny nasłuchuje wyłącznie na localhost. Pliki produkcyjne są zapisywane w `dist`.
Kompilacja zgodności Vue pozwala zachować działanie komponentu `vue-d3-network` z lekcji
bez zachowywania przestarzałego łańcucha zależności Vue CLI.

`createLinks()` w `src/components/Nodes.vue` jest celowo niedokończony: wersja początkowa wyświetla 15 odizolowanych węzłów znaków, dopóki go nie zaimplementujesz. Postępuj zgodnie z [algorytmem z lekcji bezpiecznym pod względem tożsamości](../README.md); rozwiązanie referencyjne ma 176 linków. Zobacz [instrukcje weryfikacji rozwiązania](../solution/README.md#validate-the-graph) dotyczące kontroli zestawu danych i przeglądarki, wspólne dla obu aplikacji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->