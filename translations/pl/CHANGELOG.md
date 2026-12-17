# Dziennik zmian

Ten dziennik zmian opisuje zmiany w anglojęzycznym programie nauczania skierowane do osób uczących się oraz
testy służące do jego utrzymania. Jeśli wracasz do kursu, zacznij od najnowszego wpisu.
kursu.

Aby zapoznać się z kolejnością lekcji, skorzystaj z [przewodnika do nauki](study_guide.md).
Aby uzyskać powtarzalne polecenia i poznać ograniczenia poszczególnych testów, skorzystaj z
[VALIDATION.md](VALIDATION.md). Wpis dotyczący nieopublikowanych zmian nie oznacza, że
zostały one już scalone lub wdrożone.

## Nieopublikowane

Pytania dotyczące kursu i konfiguracji należy teraz kierować na
[dedykowany kanał na Discordzie](https://aka.ms/foundry/discord).
Zgłoszenia błędów możliwych do odtworzenia i propozycje funkcji nadal należy publikować w GitHub Issues, a zgłoszenia dotyczące bezpieczeństwa
nadal należy przesyłać prywatnie, zgodnie z opisem w `SECURITY.md`.

Poniższe poprawki uzupełniające dotyczące Studio i uwagi walidacyjne nie zostały uwzględnione w
scalonym odświeżeniu poniżej.

### Uzupełnienia dotyczące Studio

- **Układ PDF**: Dodano marginesy boczne i zadbano o to, by nagłówki pozostawały razem z następującą po nich
  treścią, co poprawia czytelność wyeksportowanego kursu.
- **Wskazówki dotyczące logowania do Studio**: Dodano wskazówki dotyczące logowania w pełnej przeglądarce i kontrole
  potwierdzające, że Studio używa zatwierdzonego konta, zamiast zakładać, że korzysta z tej samej tożsamości co CLI.
  tożsamości.
- **Dowody walidacji obsługi żądań**: Poprawne testy uzupełniające w działającym środowisku potwierdziły prawidłowe
  i nieprawidłowe żądania zarówno przez SDK, jak i uwierzytelnione połączenie HTTPS; potwierdzono też ograniczony zakres czyszczenia zasobów. Dowody z interfejsu Studio pozostają odrębne od tych
  testów obsługi żądań na żywo i regresji obsługi błędów w trybie offline.
  testów obsługi na żywo i regresji obsługi błędów w trybie offline.
- **Przesyłanie danych do Studio**: Poprawiono instrukcje dotyczące wyłącznie plików CSV, dostosowując je do aktualnego kreatora
  Table (mltable) . Prześlij wyłącznie przygotowany folder treningowy zawierający
  plik CSV i jego `MLTable` instrukcje odczytu; dane holdout przechowuj lokalnie.
- **Schemat zmiennej docelowej klasyfikacji**: Funkcja pomocnicza do przygotowania danych teraz jawnie
  konwertuje `DEATH_EVENT` wartości na liczby całkowite w instrukcjach MLTable. Studio
  odrzucało etykiety dziesiętne wywnioskowane automatycznie, mimo że ich wartości wynosiły 0 i 1.
  Poprawka zachowuje bajty pliku CSV i wydzielony zbiór testowy; istniejące zasoby
  wymagają nowej wersji zamiast nadpisywania plików zaplecza. Studio potwierdziło
  poprawny typ docelowy Integer. W instrukcji ponownie wybiera się też zaktualizowane zasoby
  i ponownie sprawdza podział na foldy walidacyjne po zmianie wyboru danych.
- **Limity zadań w Studio**: Udokumentowano minimalny limit czasu próby wynoszący 15 minut w interfejsie
  oraz osobne ustawienie stacking. Pięciominutowe próby SDK i
  jawne wyłączenie obu metod zespołowych to odmienny profil;
  ani limity czasu wyszukiwania, ani klaster z zerowym minimum nie gwarantują limitu wydatków.
- **Inspekcja wyników w Studio**: Zastąpiono dowody ograniczone do nawigacji opisem
  ukończonego eksperymentu przesłanego przez przeglądarkę, interpretacją macierzy pomyłek,
  inspekcją środowiska wykonawczego MLflow i rejestracją modelu. Zaawansowane instrukcje wdrażania
  rozróżniają teraz obsługę niestandardowego oceniania przez Entra/od dostępności
  dokładnej wersji wyselekcjonowanego środowiska; wersja niewymieniona na liście wymaga
  jawnego użycia zapasowego rozwiązania SDK, a nie niezweryfikowanego, nowszego środowiska uruchomieniowego.
- **Dowody obsługi żądań w Studio**: Zweryfikowano model wytrenowany w Studio za pomocą SDK
  i uwierzytelnionego połączenia HTTPS, używając prawidłowych i nieprawidłowych żądań. W przeglądarkowym
  panelu Test wyświetlił się błąd sieci; instrukcja odnotowuje tę
  nierozwiązaną ścieżkę w interfejsie, nie twierdząc, że testy usługi potwierdzają wnioskowanie w przeglądarce ani nie sugerując słabszego uwierzytelniania.
  wnioskowania w przeglądarce ani nie sugerując słabszego uwierzytelniania.

## 2026-12-11

Odświeżenie anglojęzycznej wersji scalono w
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Zachowuje ono dotychczasową strukturę 20 lekcji i klasyczną ścieżkę Azure Machine Learning,
a jednocześnie aktualizuje przykłady, objaśnienia i walidację.

Tłumaczenia i generowane sekcje tłumaczeń nie wchodzą w zakres tego odświeżenia.
Dotychczasowe ćwiczenia dla osób uczących się nadal są ćwiczeniami: celowo pozostawionych znaczników TODO nie uzupełniono
wyłącznie po to, by zaliczyć testy automatyczne.

### Dodano

- **Przewodnik dla początkujących**: Dziesięciotygodniowy plan nauki, punkty kontrolne lekcji, stopniowo rozwijane
  przykłady w Pythonie, objaśnienia ćwiczeń i opcjonalne kursy uzupełniające Microsoft
  dla początkujących.
- **Jawny zakres walidacji**: W wykazach rozróżniono uruchamialne
  odwołania, konfiguracje ćwiczeń, puste szablony początkowe i odrębne ścieżki/R w chmurze.
  Notatniki są uruchamiane w świeżych jądrach, a wyniki zapisywane poza
  kopią repozytorium.
- **Testy regresyjne**: Testy obejmują skrypty wprowadzające, lokalne zestawy danych SQL,
  statystykę, przygotowanie danych w pandas, obliczenia w R, wykresy, quizy, trasy przeglądarki,
  działanie grafów, generowanie PDF i kontrakty SDK Azure w trybie offline.
- **Bramki jakości Markdown i przepływów pracy**: Kontrole ograniczone do języka angielskiego obejmują strukturę dokumentów
  i lokalne odwołania. Kontrole PR weryfikują też kontrakty przepływów pracy,
  ich składnię oraz sprzątanie w przeglądarce w razie błędu.
- **Testy z użyciem rzeczywistego silnika arkuszy kalkulacyjnych**: Tymczasowe kopie skoroszytów są
  przeliczane, a ich wykresy renderowane w konfiguracji Linux CI; przypadki ze zmienionymi danymi wejściowymi
  wykrywają nieaktualne wyniki formuł i serie danych wykresów.
- **Walidacja NoSQL uruchamiana opcjonalnie**: Osobna konfiguracja SDK Cosmos i runner sprawdzają
  importy, zapytania i przypadki odrzucenia używane w lekcji. PR-y uruchamiają wyłącznie kontrole
  izolacji/offline zestawu danych testowych; testy na żywo wymagają autoryzowanego, wydzielonego
  zasobu docelowego oraz wyraźnie przypisanej odpowiedzialności za sprzątanie.
- **Powtarzalne konfiguracje**: Kontrole w systemach Linux i Windows obejmują Python 3.12, 3.13
  oraz dokładną wersję bazową 3.13.5 wykorzystywaną w nauczaniu; osobno sprawdzana jest zgodność z pandas 3.
  Starsza, dokładnie określona wersja bazowa nie jest zaleceniem, by
  unikać aktualnych poprawek bezpieczeństwa.

### Zmieniono

- **Lekcje o klasycznym Azure ML**: Zastąpiono przestarzały przepływ pracy SDK v1
  klientami SDK v2, wersjonowanymi danymi wejściowymi, zadaniami AutoML z limitami i uwierzytelnionymi
  kontraktami punktów końcowych. Wyraźnie opisano uprawnienia w chmurze, limity przydziałów, ograniczenia czasu działania i
  sprzątanie zasobów.
- **Wskazówki dotyczące nauki**: Zaktualizowano instrukcje konfiguracji, rozwiązywania problemów i dla nauczycieli,
  w tym informację o braku Dev Container w repozytorium,
  aktualnym sposobie działania tworzenia quizów oraz wymaganiach sieciowych Docsify.
- **Kontekst narzędzi i usług**: Rozróżniono zasoby historyczne i
  wycofane usługi od obsługiwanych ścieżek nauki. Powiązane materiały dotyczące generatywnej AI
  stanowią opcjonalną kontynuację, a nie zamiennik klasycznego uczenia maszynowego.
- **Wskazówki dla opiekunów projektu**: Zaktualizowano `AGENTS.md` tak, by opisywał rzeczywiste
  środowiska, ograniczenia dotyczące wyłącznie języka angielskiego, wykazy źródeł i obowiązki związane z walidacją.
  obowiązki związane z walidacją.

### Naprawiono

- **Analiza i przygotowanie**: Poprawiono objaśnienia statystyczne, przykłady SQL,
  agregację w pandas,/sposób działania imputacji, obsługę kalendarza oraz
  ścieżki zależne od katalogu roboczego terminala. Wyjaśniono teraz poprawnie, że imputacja średnią wykorzystuje średnie dla poszczególnych kolumn, oraz opisano kolumny, w których wszystkie wartości są brakujące.
  wyjaśniono teraz poprawnie średnie dla poszczególnych kolumn i kolumny całkowicie pozbawione danych.
- **Interpretacja danych**: Rozróżniono liczbę osobników danego gatunku od gęstości
  zaludnienia, kategorię bliską zagrożenia od kategorii gatunków zagrożonych, związek od
  związku przyczynowego oraz sentyment tekstu od dowodów dotyczących stanu psychicznego danej osoby.
- **Wizualizacje i quizy**: Poprawiono połączenia na grafie odwołań,
  interpretację wykresów oraz niejednoznaczne lub błędne angielskie klucze odpowiedzi,
  zachowując identyfikatory quizów i celowo pozostawiając szablon początkowy bez zmian.
- **Publikowanie**: Zastąpiono przestarzałą konfigurację routingu Static Web Apps,
  ponownie wygenerowano śledzone wyniki quizów i wzmocniono kontrole/odnośników w PDF.
- **Wykaz źródeł**: Wykluczono generowane `artifacts` katalogi, tak aby lokalne
  wyniki walidacji nie były mylone ze źródłami programu nauczania.
- **Kontrakty obsługi żądań**: Dodano adapter oceniania uwzględniający sygnaturę modelu,
  ustrukturyzowane odpowiedzi na nieprawidłowe żądania, zweryfikowane metadane artefaktów modelu
  oraz ograniczenia czasu oczekiwania na operacje Azure. Dowody z testów na żywo pozostają odrębne od
  regresyjnych testów obsługi błędów w trybie offline.

### Podstawy bezpieczeństwa i konsolidacja

- **Wymaganie wstępne dotyczące bezpieczeństwa**: Ta praca obejmuje wcześniejszą aktualizację zabezpieczeń
  w [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  w tym `css-what` nadpisanie. Ta aktualizacja jest wymaganiem wstępnym, a nie nową
  poprawką bezpieczeństwa wprowadzoną przez ten dziennik zmian.
- **Bezpieczeństwo zależności Markdown**: Ograniczono zależność walidatora od matematyki do
  załatanej wersji KaTeX 0.18.2 i dodano testy regresyjne odziedziczonych
  ustawień zaufania, bez zmiany dotychczasowego profilu zgodności frontendu.
- **Jeden PR odświeżający**: Wybrane, uzupełniające się usprawnienia z
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  uwzględniono w #877. Duplikat zamknięto, zachowując jego gałąź i
  historię.
- **Zachowano poprawki współtwórców**: Przydatny cel zmian z
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  autorstwa @kmsudhir i
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  autorstwa @aman7052 uwzględniono w skonsolidowanym odświeżeniu, w tym
  objaśnienie średniej obliczanej dla każdej kolumny. Te PR-y zamknięto jako zastąpione po
  weryfikacji i potwierdzeniu, zachowując ich gałęzie.

### Ograniczenia walidacji

- **Kontrole lokalne i usługi na żywo to różne rzeczy**: Pomyślne przejście kompilacji lub
  test SDK offline nie potwierdza uprawnień Azure, rejestracji modelu,
  wnioskowania we wdrożonej usłudze ani aktualnego interfejsu Studio.
- **Działanie arkuszy kalkulacyjnych i przeglądarki wymaga uruchomienia testów**: Struktura skoroszytu
  nie potwierdza ponownego przeliczenia, a poprawne wyświetlenie pustej strony w przeglądarce nie dowodzi, że
  trasy kursu i interakcje działają.
- **Dowody dotyczą konkretnej rewizji**: Zapisuj dokładne polecenia, wersje
  oprogramowania, wyniki i nierozstrzygnięte kontrole dla testowanego commita. Korzystaj z
  aktualnych dowodów PR-a, zamiast traktować starszy pomyślny przebieg jako potwierdzenie
  dla późniejszych zmian.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->