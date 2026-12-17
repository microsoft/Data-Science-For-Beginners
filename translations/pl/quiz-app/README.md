# Quizy

Quizy te są quizami przed wykładem i po nim, przeznaczonymi dla programu nauczania z zakresu data science w https://aka.ms/datascience-beginners

## Dodawanie przetłumaczonego zestawu quizów

Dodaj tłumaczenie quizu, tworząc odpowiadające mu struktury quizów w `src/assets/translations` folderach. Oryginalne quizy znajdują się w `src/assets/translations/en`. Quizy są podzielone na kilka grup. Pamiętaj, aby dopasować numerację do właściwej sekcji quizu. W tym programie nauczania są łącznie 40 quizy, a numeracja zaczyna się od 0.

Po edycji tłumaczeń zmodyfikuj plik index.js w folderze tłumaczenia, aby zaimportować wszystkie pliki zgodnie z konwencjami opisanymi w `en`.

Edytuj plik `index.js` w `src/assets/translations` , aby zaimportować nowe przetłumaczone pliki.

Następnie edytuj listę rozwijaną w `App.vue` tej aplikacji, aby dodać swój język. Dopasuj lokalny skrót do nazwy folderu swojego języka.

Na koniec zmodyfikuj wszystkie linki do quizów w przetłumaczonych lekcjach, jeśli występują, dodając do nich parametr zapytania określający lokalizację: `?loc=fr` na przykład.



## Konfiguracja projektu

Użyj Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), lub 26+ oraz npm.
Wspólne kontrole procesu dostarczania przeprowadzono przy użyciu Node.js 22.24.0.
Uruchom te polecenia w `quiz-app`:

```sh
npm ci
```

### Kompiluje i uruchamia ponownie aplikację po zmianach na potrzeby programowania

```sh
npm run serve
```

Otwórz adres wyświetlony przez Vite, zwykle `http://localhost:5173`.

### Kompiluje i minifikuje aplikację na potrzeby produkcji

```sh
npm run build
```

### Sprawdza pliki pod kątem błędów

```sh
npm run lint
```

Aby automatycznie naprawić błędy, uruchom `npm run lint -- --fix`.

### Uruchamia testy regresji

```sh
npm test
npm audit
```

Testy weryfikują wszystkie 40 angielskich identyfikatorów quizów i kluczy odpowiedzi, a także dla każdego pytania
obsługę błędnych odpowiedzi,/ponawianie prób,/zachowanie po ukończeniu, odzyskiwanie po nieprawidłowym ID, wybór języka,
ponowne użycie tras i baz wdrożeniowych. Pytania są wyświetlane zgodnie z danymi każdego quizu,
a nie według ustalonej na sztywno liczby pytań. Po ukończeniu quizu przyciski odpowiedzi są ukrywane.

### Dostosowywanie konfiguracji

Aplikacja korzysta z Vue 3, Vue Router 4, vue-i18n 11 i Vite. Zobacz
[dokumentację konfiguracji Vite](https://vite.dev/config/). Vue CLI i Babel nie są
już wymagane. Dane quizów nadal znajdują się w `src/assets/translations`; są renderowane
jako zwykły tekst, a nie kompilowane jako szablony wiadomości vue-i18n.

Domyślną publiczną ścieżką bazową jest `/`. W przypadku wdrożenia w podścieżce uruchom
`npm run build -- --base=/quizzes/` (lub `npm run serve -- --base=/quizzes/`
na potrzeby lokalnego developmentu). Historia routera i adresy URL zasobów korzystają z tej samej ścieżki bazowej.
Skonfiguruj serwer tak, aby obsługiwał `index.html` dla tras historii, takich jak `/quiz/0`;
w przypadku wdrożenia w podścieżce ogranicz ten mechanizm zapasowy również do podścieżki.
`public/staticwebapp.config.json` zapewnia mechanizm zapasowy historii dla wdrożenia w katalogu głównym w Azure Static
Web Apps; zasoby są wykluczone, więc brakujące pliki zwracają błąd 404.
W przypadku wdrożenia w podścieżce zmień mechanizm zapasowy serwera na `/quizzes/index.html`.
Przestarzała `routes.json` konfiguracja nie jest używana.
Wdróż `dist`, a nie folder źródłowy. Śledzone `dist` pliki są ponownie generowane
za pomocą `npm run build`; przebuduj projekt po zmianach zależności lub źródeł.

`?loc=en`, `?loc=es`, a istniejące częściowe `?loc=fr` tłumaczenie nadal
jest obsługiwane. Nieznane lub powtórzone parametry lokalizacji powodują powrót do języka angielskiego.
Linki do strony głównej i quizu zachowują wybraną lokalizację.
Nieprawidłowe identyfikatory quizów wyświetlają link umożliwiający powrót zamiast pustej karty quizu.

Z katalogu głównego repozytorium, `npm run test:browser` tworzy odizolowane kopie produkcyjne
dla `/` oraz `/quizzes/`, testuje bezpośrednie ładowanie i ponowne ładowanie w Chromium, a następnie
sprawdza pasek boczny Docsify oraz obrazy lokalne. Usuwa swoje kopie kompilacji i
zatrzymuje lokalny serwer nawet w razie niepowodzenia; nigdy nie zastępuje śledzonych `dist` plików.
Część Docsify wymaga dostępu do przypiętych zasobów CDN w `index.html`.

Wdrażanie w Azure https://github.com/arpan45/simple-quiz-vue

## Oto instrukcja krok po kroku, która pomoże Ci rozpocząć:

Wdrożenie na platformie Azure jest opcjonalne; program nauczania i lokalne quizy nie wymagają
płatnego zasobu w chmurze. Najpierw sprawdź wybrany plan, uprawnienia i koszty.

Postępuj zgodnie z aktualnym [przewodnikiem szybkiego startu Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
aby połączyć repozytorium, nad którym masz kontrolę. Użyj następujących ustawień kompilacji dla tej aplikacji:

| Ustawienie | Wartość |
| --- | --- |
| Lokalizacja aplikacji | `quiz-app` |
| Lokalizacja API | Pozostaw puste; ta aplikacja quizowa nie ma API |
| Lokalizacja wyjściowa | `dist` |
| Polecenie kompilacji | `npm run build` |

Przejrzyj przepływ pracy wygenerowany dla wdrożenia, zamiast kopiować stary
szablon przepływu pracy. Przechowuj dane uwierzytelniające do wdrożenia w sekretach GitHub Actions, nigdy
w plikach źródłowych ani wynikach notebooków. Użyj obsługiwanej wersji Node.js opisanej
powyżej i instaluj zależności za pomocą `npm ci`.

Kompilacja kopiuje `public/staticwebapp.config.json` do `dist`. Zobacz aktualną
[dokumentację konfiguracji](https://learn.microsoft.com/azure/static-web-apps/configuration)
dotyczącą mechanizmu awaryjnego nawigacji i wdrożeń w podścieżkach. Po wdrożeniu otwórz i
odśwież bezpośredni adres URL quizu, taki jak `/quiz/0?loc=en`; sprawdź, czy brakujące adresy URL zasobów
zwracają kod 404 zamiast strony HTML będącej punktem wejścia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->