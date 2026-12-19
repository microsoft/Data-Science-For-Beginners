# Walidacja kursu w języku angielskim

Kurs zawiera uruchamialne przykłady referencyjne, celowo niekompletne ćwiczenia dla studentów
oraz zadania wymagające przeglądarki, arkusza kalkulacyjnego, R lub konta Azure.
Wymagają one różnych kontroli. Pomyślne zaimportowanie modułu Python lub zbudowanie projektu JavaScript nie
dowodzi, że każda lekcja działa.

Najpierw skorzystaj z pliku [INSTALLATION.md](INSTALLATION.md) Używaj odizolowanego środowiska Python
i sprawdzonego profilu zależności. Profil lokalny jest oddzielony od profilu
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Ścieżka chmurowa nadal obejmuje klasyczne uczenie maszynowe na danych tabelarycznych w Azure ML Studio
i SDK v2, a nie migrację na inną platformę AI.

## Zakres wyłącznie anglojęzyczny

`scripts/english-manifest.json` identyfikuje anglojęzyczne lekcje i źródła
materiałów. `scripts/python-assets.json` klasyfikuje notatniki według roli i wymagań
dotyczących uruchamiania. Uwzględnij utworzony katalog anglojęzycznych quizów poniżej
`quiz-app/src/assets/translations/en`; wyklucz wszystkie katalogi nieanglojęzyczne,
główną/i zagnieżdżone drzewa tłumaczeń oraz katalogi `translated_images`.
Wygenerowane `artifacts` są wykluczone, aby lokalne wyniki walidacji nie były
liczone jako źródła programu nauczania.

Nie uzupełniaj studenckich TODO tylko po to, by uzyskać pomyślny przebieg. Nie naprawiaj celowo wadliwego
formularza HTML w zadaniu przygotowawczym tak, jakby był rozwiązaniem
referencyjnym. Nie modyfikuj wygenerowanych sekcji tłumaczeń w plikach głównych.
Dodając materiał w języku angielskim, zaktualizuj jego wykaz i kryteria akceptacji.

## Lokalne przykłady w Pythonie

W katalogu głównym repozytorium:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Testy przykładów uruchamiają skrypty z katalogu głównego repozytorium, ich własnego katalogu
oraz niepowiązanego katalogu; sprawdzają istotne wyniki i sześć rzeczywistych plików PNG.
Obejmują też przekierowane dane wyjściowe Windows oraz przepływ pracy dotyczący ptaków w
trybach interaktywnym/i nieinteraktywnym. Wygenerowane pliki pozostają w katalogu tymczasowym.

Przypięty profil został rozwiązany w systemie Windows/z Pythonem 3.13; zależności specyficzne dla Windows
są odpowiednio oznaczone. CI instaluje go w nowych środowiskach Linux i Windows
dla dokładnej bazowej wersji CPython 3.13.5 wykorzystywanej w nauczaniu oraz obecnych wersji konserwacyjnych/3.13
Wyższa wersja bazowa nie jest zaleceniem dotyczącym aktualizacji zabezpieczeń; zobacz
[INSTALLATION.md](INSTALLATION.md). Zapisz rzeczywistą wersję interpretera i
wynik każdego zadania zamiast wnioskować o zgodności na podstawie innego lokalnego uruchomienia.
`requirements.in` dokumentuje bezpośrednie zakresy zależności; opiekunowie powinni świadomie rozwiązywać
i testować zmiany, zamiast odpinać cały zestaw środowiska w celu naprawienia
jednego pakietu. Ten profil dydaktyczny przypina pandas 2.3. Oddzielne zadanie zgodności dla Linuxa/CPython 3.13.5
aktualizuje tylko pandas do bieżącej wersji 3.x i uruchamia te same kontrole,
nie zmieniając pliku blokady używanego w nauczaniu. Zapisz rzeczywistą wersję pandas i wynik
tego zadania osobno.

## Notatniki w świeżym jądrze

Najpierw sprawdź strukturę i podaj rolę każdego zasobu:

```console
python scripts/validate_notebooks.py
```

Uruchom sprawdzone lokalne notatniki referencyjne w Pythonie:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Użyj `--only <path-fragment>` do ponownego uruchomienia wybranego fragmentu. Program uruchamiający korzysta z jądra
tego interpretera, a nie z dowolnego jądra Jupyter zainstalowanego przez użytkownika. Kopiuje pliki pomocnicze
do katalogu tymczasowego, uruchamia je z lokalizacji zadeklarowanej dla danego notatnika,
ogranicza czas wykonywania komórek i zapisuje wykonane notatniki poza `notebook-results.json`
katalogiem repozytorium. Nigdy nie zapisuje wyników uruchomienia w źródłach lekcji.

Nieoczekiwane błędy powodują niepowodzenie przebiegu. Celowy wyjątek dydaktyczny w lekcji przygotowania
danych jest wskazany według komórki i typu wyjątku; nie oznacza to zgody
na dowolne błędy. Komórki powłoki instalujące zależności/są odrzucane w lokalnej ścieżce
uruchamiania. Zainstaluj zależności przed analizą.

Podawaj rzetelnie **zaliczone**, **niezaliczone**, **zablokowane**, **celowe ćwiczenie**, lub
**kontrola struktury zaliczona** . Zaliczenie kontroli struktury nie jest dowodem wykonania.
Wpisy notatników chmurowych i R pozostają zablokowane w programie uruchamiającym Python, dopóki nie zostaną przeprowadzone ich
osobne kontrole. `--require-all` zwraca niepowodzenie, jeśli wpis referencyjny
nadal jest zablokowany; zwykłe lokalne polecenie celowo sprawdza tylko zadeklarowany
zakres lokalny.

## Wykresy, R, bazy danych i zadania

Po uruchomieniu notatnika do tworzenia wykresów sprawdź wykresy oraz kod zakończenia:
jednostki, etykiety, agregacja, legendy, ostrzeżenia o nielicznych grupach i wnioski muszą
być zgodne z danymi. Sam niepusty obraz nie dowodzi, że wykres jest poprawny.

Skorzystaj z [anglojęzycznego przewodnika po R](3-Data-Visualization/R/README.md) w rzeczywistym środowisku R
. Wyniki w Pythonie i archiwalne obrazy nie weryfikują kodu R. Uruchom
przykłady niewymagające instalacji za pomocą `Rscript --vanilla`, a następnie sprawdź wygenerowane wykresy.

Sprawdź przykłady SQL na świeżych lokalnych zestawach danych testowych i dostarczonej bazie
danych lotnisk, w tym oczekiwane liczby wyników złączeń. Ćwiczenia w arkuszach kalkulacyjnych wymagają rzeczywistej
aplikacji arkuszowej lub zgodnego silnika obliczeniowego; poprawność ZIP nie
dowodzi poprawności formuł ani wykresów. Nie włączaj makr skoroszytu tylko po to,
by sprawdzić lekcję o formułach. W przypadku otwartych zadań analitycznych stosuj kryteria oceny
danego zadania, zamiast wymagać identycznych wniosków od wszystkich uczących się.

### Ponowne obliczanie i renderowanie arkuszy kalkulacyjnych

Powtarzalna kontrola arkuszy wymaga zainstalowanego LibreOffice Calc oraz
narzędzi Poppler (`pdftotext` i `pdftoppm`). Korzysta z tymczasowych kopii skoroszytu finansowego z lekcji 6
i skoroszytu komunikacyjnego z lekcji 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Program uruchamiający usuwa buforowane wyniki formuł, zleca Calc ponowne obliczenie i sprawdza
obliczenia zysku brutto i średniej. Zmienia wartości wejściowe w osobnych kopiach,
aby sprawdzić aktualizację formuł i serii danych wykresu. Renderuje także wykresy
komunikacyjne do PDF i PNG oraz sprawdza oczekiwane etykiety wykresów.
Raporty i tymczasowe skoroszyty trafiają do
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; skróty kontrolne skoroszytów źródłowych
muszą pozostać niezmienione.

Brak silnika zwraca kod zakończenia 2 i jest **zablokowany**, , a nie zaliczony. Pomyślne uruchomienie bez interfejsu graficznego w
Calc potwierdza zgodność obliczeń i renderowania, ale nie zachowanie interfejsu Microsoft
Excel. Zapisz osobny przebieg w Excelu obejmujący wprowadzanie formuł,
zmianę danych wykresu i obserwację wynikowych wartości oraz etykiet.

### Cosmos DB for NoSQL

Opcjonalny profil Cosmos jest oddzielony od lokalnego środowiska Python:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Te testy jednostkowe sprawdzają dane testowe, ograniczenia punktów końcowych, odpowiedzialność za czyszczenie i
obsługę błędów bez łączenia się z usługą. Nie dowodzą, że
emulator ani konto Azure działają.

W przypadku istniejącego lokalnego emulatora ustaw `COSMOS_KEY` prywatnie i zaufaj jego
certyfikatowi za pośrednictwem `COSMOS_CA_BUNDLE` w razie potrzeby. Nie wyłączaj weryfikacji
TLS. Domyślny punkt końcowy to `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Testy na żywo w Azure wymagają ponadto jawnie autoryzowanego, dedykowanego
`dsbeg-validate-*` konta, `dsbeg-validation-*` bazy danych oraz `Persons` i
`Tweets` kontenerów z kluczem partycji `/id`. Przygotuj je za pomocą interfejsów
API do zarządzania, użyj minimalnych uprawnień do zakresu płaszczyzny danych i ustaw `COSMOS_ENDPOINT`
prywatnie punkt końcowy HTTPS tego konta. Zastąp poniższe symbole zastępcze
zweryfikowaną subskrypcją testową i bazą danych:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Program sprawdza sześć osób, cztery osoby poniżej 40 lat, dziesięć tweetów i sześć
dopasowań Microsoft z rozróżnianiem wielkości liter. Wymaga HTTP 409 dla zduplikowanego elementu
i HTTP 400 dla nieprawidłowego zapytania oraz weryfikuje, czy pliki danych testowych
nie uległy zmianie. Raporty nie zawierają poświadczeń ani surowych komunikatów o błędach dostawcy.

Pomocniczy skrypt chmurowy nie przygotowuje ani nie usuwa przygotowanego konta/ani bazy danych:
upoważniony właściciel grupy zasobów musi usunąć te zasoby testowe i zweryfikować
ich usunięcie, również w razie niepowodzenia. Lokalna ścieżka emulatora usuwa wyłącznie
własną tymczasową bazę danych. Brak zależności lub flag zgody oznacza stan **zablokowany**, , a nie
zaliczony. Dowody działania SDK NoSQL na żywo nie są dowodami działania interfejsu emulatora.

## Anglojęzyczne quizy, witryna i PDF

Zainstaluj zależności katalogu głównego i quizów z odpowiednich plików blokady:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Użyj anglojęzycznych poleceń walidacyjnych wymienionych w katalogu głównym `package.json` do
sprawdzania katalogu, lokalnych odnośników i przeglądarki. Uruchom kontrolę lint lekcji 13,/budowania i zachowania grafu
w jej katalogach z plikami początkowymi i/rozwiązaniami. Graf początkowy bez krawędzi
przed wykonaniem ćwiczenia jest celowy; rozwiązanie referencyjne przypisujące
krawędź niewłaściwej postaci — nie.

W przypadku zmian w Markdown uruchom:

```console
npm run test:markdown
npm run validate:markdown
```

Kontrola jakości korzysta z anglojęzycznego wykazu i obejmuje również katalog główny
`AGENTS.md`. Sprawdza strukturę nagłówków, opisane i zamknięte bloki kodu,
kolumny tabel, odstępy potrzebne do czytelnego formatowania bloków, puste odnośniki i lokalne
cele/odnośników. Wygenerowane bloki tłumaczeń są wykluczane bez przesuwania
zgłaszanych numerów wierszy źródłowych. Nadal konieczna jest weryfikacja przez człowieka pod kątem
znaczenia objaśnienia, dostępnego opisu wykresu lub twierdzenia naukowego; linter nie potwierdzi
merytorycznej poprawności.

Wstępny zestaw testów w Pythonie uruchamia też trzy sprawdzone przykłady
niezależnie `study_guide.md` i sprawdza ich obliczenia oraz zachowanie dla pustych danych wejściowych.
Nie uruchamia dowolnych poleceń powłoki skopiowanych z Markdown.

Testy akceptacyjne w przeglądarce obejmują pierwszy i ostatni quiz anglojęzyczny, nieprawidłowe identyfikatory,
punktację,/ukończenie, bezpośrednie ponowne wczytanie i udokumentowaną bazę wdrożenia. Testy witryny
obejmują nawigację i reprezentatywne lokalne obrazy. Zachowaj działanie treści nieanglojęzycznych
bez edytowania ich wygenerowanej zawartości.

Testy akceptacyjne PDF muszą sprawdzać wszystkie 20 rozdziałów, przykładowy tekst i
obrazy oraz docelowe adresy odnośników, a nie tylko `%PDF-` sygnaturę. Odnośniki w rozpowszechnianym
pliku PDF nie mogą ujawniać lokalnej ścieżki do kopii roboczej programisty. Wygenerowane pliki PDF i odizolowane
kompilacje testowe nie są zmianami źródłowymi; nie zatwierdzaj ich. Istniejący śledzony
`quiz-app/dist` plik jest celowym wyjątkiem: wygeneruj go ponownie z końcowego źródła
za pomocą `npm --prefix quiz-app run build`, nigdy nie kopiuj pakietu z innej gałęzi.

## Kontrola na żywo w Azure Machine Learning

Uruchom [testy offline lekcji 19](5-Data-Science-In-Cloud/19-Azure/README.md)
przed zleceniem zadania w chmurze. Tworzą rzeczywiste encje SDK bez dostępu do sieci
i weryfikują schemat źródłowy, deterministyczny podział oraz ładunek punktacji.
Nie **dowodzą** uprawnień Azure, trenowania, rejestracji modelu ani wnioskowania.

W celu akceptacji na żywo jawnie wybierz subskrypcję, obszar roboczy,/grupę
zasobów i region, a następnie sprawdź uprawnienia, limity przydziału, dostępność jednostki SKU i budżet.
Użyj unikatowego, otagowanego przebiegu testowego; minimalna liczba węzłów treningowych: zero, maksymalna: jeden; ogranicz
liczbę prób i czas działania AutoML; opcjonalnie użyj krótkotrwałego, uwierzytelnionego wnioskowania HTTPS.
Nigdy nie używaj ponownie cudzego punktu końcowego ani nie osłabiaj zasad organizacji, aby uzyskać
pomyślny wynik testu.

Zapisz skróty źródła i danych pochodnych,/modelu,/wersje środowiska, identyfikatory zadań nadrzędnych/i podrzędnych,
skończone metryki oceny, kształt odpowiedzi punktacji i oczekiwane zachowanie dla nieprawidłowych
danych wejściowych. Przewidywania nie są gwarantowanymi etykietami ani poradą kliniczną. Przetestuj
osobno bieżący przepływ w Studio i orkiestrację SDK.

Adapter punktacji lekcji działa w sprawdzonym, wersjonowanym środowisku zdalnym,
a nie w lokalnym środowisku SDK. Zweryfikuj prawidłowe przewidywania oraz nieprawidłowe
żądanie względem rzeczywiście wdrożonego adaptera. Oczekiwaną odpowiedzią jest HTTP 400/422,
lub HTTP 424 z nagłówkiem błędu modelu wskazującym 400/albo 422. Błąd uwierzytelniania,
wyjątek podczas analizowania odpowiedzi SDK ani HTTP 404 po usunięciu zasobów nie dowodzą, że
kontrakt danych wejściowych działa. Zapisz odpowiedź przed czyszczeniem i zanotuj
dokładny skrót źródła punktacji, aby późniejszej lokalnej poprawki nie uznać błędnie za pomyślny test na żywo.

Anuluj niedokończone zadania, usuń wyłącznie autoryzowane zasoby testowe
i zweryfikuj ich usunięcie. Magazyn, obrazy i dzienniki mogą nadal generować koszty po
zatrzymaniu obliczeń. Usuń całą grupę zasobów tylko wtedy, gdy została jawnie przeznaczona wyłącznie do tego
przebiegu, a jej usunięcie zatwierdzono. Cel wydatków nie stanowi egzekwowanego limitu
rozliczeń Azure.

## Automatyzacja pull requestów

Przepływ pracy programu nauczania w języku angielskim uruchamia się przy zmianach anglojęzycznych lekcji, materiałów
pomocniczych, przykładów, kodu dostarczającego treści i własnych kontroli. Ścieżki zawierające wyłącznie tłumaczenia są
wykluczone, a utworzony katalog quizów anglojęzycznych jest jawnie uwzględniony.

Przepływ pracy sprawdza Markdown i lokalne odnośniki, quizy, działanie przeglądarki, interakcje
z grafem, dostarczanie plików PDF, przykłady w Pythonie i notatniki w świeżym jądrze. Oddzielne
zadania testują R i kontrakty SDK Azure offline. Zadanie SDK instaluje i
sprawdza oddzielne profile ML i Cosmos oraz uruchamia testy danych testowych
Cosmos i izolacji bez uwierzytelniania. Jedno przypięte zadanie dla Linuxa/Python 3.13
instaluje rzeczywisty silnik arkuszy kalkulacyjnych i zachowuje dowody ponownego obliczania
i renderowania, w tym raporty z nieudanych przebiegów.

Testy kontraktów przepływu pracy i actionlint ze sprawdzonymi sumami kontrolnymi weryfikują samą automatyzację.
Akcje korzystają z niezmiennych wersji, checkout nie utrwala poświadczeń,
a uprawnienia PR są tylko do odczytu. Zwykłe przebiegi PR nie otrzymują poświadczeń Azure
ani nie tworzą płatnych zasobów chmurowych. Testy Azure na żywo i uwierzytelnione
przeglądy portalu pozostają oddzielnymi, autoryzowanymi etapami akceptacji.

## Dowody ukończenia

Zapisz wersje interpretera,/Node,/R,/przeglądarki,/SDK, dokładne polecenia, wyniki, istotne
asercje i pozostałe blokady w pull requeście lub raporcie walidacji.
Nie zatwierdzaj poświadczeń, prywatnych adresów URL pakietów, konfiguracji specyficznej dla subskrypcji,
zbędnych wyników wykonania notatników ani wygenerowanych zbiorów danych/i modeli.

Wszystkie 20 lekcji musi mieć sprawdzony wynik ćwiczenia i jawny status walidacji.
Niedostępne kontrole R, arkuszy kalkulacyjnych, Studio lub chmury na żywo pozostają widocznymi
blokadami dla twierdzenia, że cały kurs „działa w pełni”, nawet jeśli lokalne CI przechodzi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->