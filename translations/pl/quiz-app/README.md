# Quizy

Quizy te są quizami przed wykładem i po nim, przeznaczonymi dla programu nauczania z zakresu data science w https://aka.ms/datascience-beginners
## Dodawanie przetłumaczonego zestawu quizów

Dodaj tłumaczenie quizu, tworząc odpowiadające mu struktury quizów w `assets/translations` folderach. Oryginalne quizy znajdują się w `assets/translations/en`. Quizy są podzielone na kilka grup. Upewnij się, że numeracja jest zgodna z odpowiednią sekcją quizów. Program nauczania obejmuje łącznie 40 quizów, numerowanych od 0.

Po edycji tłumaczeń zmodyfikuj plik index.js w folderze tłumaczenia, aby zaimportować wszystkie pliki zgodnie z konwencjami opisanymi w `en`.

Edytuj plik `index.js` w `assets/translations` , aby zaimportować nowe przetłumaczone pliki.

Następnie edytuj listę rozwijaną w `App.vue` tej aplikacji, aby dodać swój język. Dopasuj lokalny skrót do nazwy folderu swojego języka.

Na koniec zmodyfikuj wszystkie linki do quizów w przetłumaczonych lekcjach, jeśli występują, dodając do nich parametr zapytania określający lokalizację: `?loc=fr` na przykład.



## Konfiguracja projektu

Użyj Node.js w wersji 22.13.0 lub nowszej (22.x), 24+ (24.x), 26 lub nowszej oraz npm.
Uruchom te polecenia z `quiz-app`:

```sh
npm ci
```

### Kompiluje i uruchamia ponownie aplikację po zmianach na potrzeby programowania

```
npm run serve
```

### Kompiluje i minifikuje aplikację na potrzeby produkcji

```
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

Testy obejmują routing quizów, wybór lokalizacji, informację zwrotną o odpowiedziach i ukończenie quizu.

### Dostosowywanie konfiguracji

Aplikacja korzysta z Vue 3, Vue Router 4, vue-i18n 11 i Vite. Zobacz
[dokumentację konfiguracji Vite](https://vite.dev/config/). Vue CLI i Babel nie są
już wymagane. Dane quizów nadal znajdują się w `src/assets/translations`; są renderowane
jako zwykły tekst, a nie kompilowane jako szablony wiadomości vue-i18n.

Domyślna publiczna ścieżka bazowa to `/`. Aby wdrożyć aplikację w podścieżce, uruchom
`npm run build -- --base=/quizzes/` (lub `npm run serve -- --base=/quizzes/`
na potrzeby programowania lokalnego). Historia routera i adresy URL zasobów korzystają z tej samej ścieżki bazowej.
Skonfiguruj serwer tak, aby udostępniał `index.html` dla tras historii, takich jak `/quiz/0`;
przy wdrożeniu w podścieżce skonfiguruj ten fallback również dla tej podścieżki.
Istniejące pliki `public/routes.json` i favicon są kopiowane do `dist` bez zmian.
Wdróż `dist`, a nie folder źródłowy. Śledzone pliki `dist` są generowane ponownie
za pomocą `npm run build`; przebuduj aplikację po zmianach zależności lub kodu źródłowego.

`?loc=en`, `?loc=es`, a istniejące częściowe tłumaczenie `?loc=fr` nadal jest obsługiwane. Nieznane lub powtórzone parametry lokalizacji powodują przejście na język angielski.
Linki do strony głównej i quizów zachowują wybraną lokalizację.
Podziękowania: dziękujemy twórcom pierwotnej wersji tej aplikacji z quizami:

Wdrażanie w Azure https://github.com/arpan45/simple-quiz-vue

## Oto instrukcja krok po kroku, która pomoże Ci rozpocząć:

Forkuj repozytorium GitHub

1. Upewnij się, że kod statycznej aplikacji internetowej znajduje się w Twoim repozytorium GitHub. Utwórz fork tego repozytorium.
Utwórz statyczną aplikację internetową w Azure

2. Utwórz konto
- i [konto Azure](http://azure.microsoft.com)
- Przejdź do [portalu Azure](https://portal.azure.com) 
- Kliknij „Utwórz zasób” i wyszukaj „Static Web App”.
- Kliknij „Utwórz”.

3. Skonfiguruj statyczną aplikację internetową
- Podstawowe informacje: Subskrypcja: wybierz swoją subskrypcję Azure.
- Grupa zasobów: utwórz nową grupę zasobów lub użyj istniejącej.
- Nazwa: podaj nazwę statycznej aplikacji internetowej.
- Region: wybierz region położony najbliżej użytkowników.

- #### Szczegóły wdrożenia:
- Źródło: wybierz „GitHub”.
- Konto GitHub: zezwól Azure na dostęp do swojego konta GitHub.
- Organizacja: wybierz swoją organizację GitHub.
- Repozytorium: wybierz repozytorium zawierające kod statycznej aplikacji internetowej.
- Gałąź: wybierz gałąź, z której chcesz wdrażać aplikację.

- #### Szczegóły kompilacji:
- Ustawienia wstępne kompilacji: wybierz framework, w którym zbudowano aplikację (np. React, Angular, Vue itp.).
- Lokalizacja aplikacji: określ folder zawierający kod aplikacji (np. / jeśli znajduje się w katalogu głównym).
- Lokalizacja API: jeśli masz API, określ jego lokalizację (opcjonalnie).
- Lokalizacja wynikowa: określ folder, w którym generowane są pliki wynikowe kompilacji (np. build lub dist).

4. Sprawdź i utwórz
Sprawdź ustawienia i kliknij „Utwórz”. Azure skonfiguruje wymagane zasoby i utworzy przepływ pracy GitHub Actions w Twoim repozytorium.

5. Przepływ pracy GitHub Actions
Azure automatycznie utworzy plik przepływu pracy GitHub Actions w Twoim repozytorium (.github/workflows/azure-static-web-apps-<name>.yml). Ten przepływ pracy będzie obsługiwać proces kompilacji i wdrażania.

6. Monitorowanie wdrożenia
Przejdź do karty „Actions” w swoim repozytorium GitHub.
Powinien być widoczny uruchomiony przepływ pracy. Skompiluje on statyczną aplikację internetową i wdroży ją w Azure.
Po zakończeniu przepływu pracy aplikacja będzie dostępna pod podanym adresem URL Azure.

### Przykładowy plik przepływu pracy

Oto przykład tego, jak może wyglądać plik przepływu pracy GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Dodatkowe materiały
- [Dokumentacja Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentacja GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->