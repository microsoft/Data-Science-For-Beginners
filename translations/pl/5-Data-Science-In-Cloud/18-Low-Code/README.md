# Nauka o danych w chmurze: podejście low-code/i no-code

## Wprowadzenie

Ćwiczyłeś(-aś) już przechwytywanie, analizowanie i przekazywanie danych. Teraz zastosuj te
same decyzje w **Azure Machine Learning Studio** aby skonfigurować klasyczny eksperyment AutoML dla
danych tabelarycznych. AutoML testuje algorytmy i ustawienia; nadal
to Ty decydujesz, czy dane, zmienna docelowa i ocena są odpowiednie.

Przygotowanie lokalne można wykonać bez konta Azure. Trenowanie i
opcjonalne wdrożenie korzystają z płatnych zasobów i wymagają wyraźnej autoryzacji.
Tworzenie danych, ograniczone trenowanie, sprawdzanie wyników i rejestrowanie modelu
zostały sprawdzone w pełnej przeglądarce. Opcjonalne udostępnianie przeszło kontrole SDK i HTTPS,
ale panel Test w przeglądarce zgłosił błąd sieci. Wdrożenie i
zapis walidacji poniżej wyjaśniają to ograniczenie. Etykiety interfejsu mogą się różnić; korzystaj z
powiązanych oficjalnych przewodników i odnotowuj różnice, zamiast zgadywać podczas
płatnej operacji.

[Test przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Cele nauczania

Opiszesz problem klasyfikacji, sprawdzisz wersjonowany zasób danych,
skonfigurujesz niewielkie wyszukiwanie AutoML i zinterpretujesz jego wyniki walidacji. Te
umiejętności można wykorzystać w procesie pracy z Python SDK v2 na tej samej platformie, opisanym w lekcji 19.

Nauczysz się także oddzielać trenowanie od opcjonalnego wnioskowania oraz prowadzić
zapis czyszczenia zasobów. Pomyślne wykonanie czynności w interfejsie nie dowodzi, że model jest
bezpieczny ani przydatny dla proponowanej populacji.

## Podstawy koncepcyjne

„ **Eksperyment** ” grupuje powiązane zadania trenowania. „ **Zadanie** ” to konkretne uruchomienie,
a jego **zadania podrzędne** to próby testujące różne modele. „ **Zasób
danych** ” określa zbiór danych i jego wersję, aby później można było prześledzić dane wejściowe.

W naszym przykładzie używamy historycznego zbioru danych Heart Failure Clinical Records.
`DEATH_EVENT` to zgon podczas obserwacji pacjentów, u których wcześniej wystąpiła niewydolność serca
— nie zawał serca ani początek niewydolności serca. To wyłącznie ćwiczenie edukacyjne,
a nie usługa prognozowania medycznego. Okresy obserwacji są różne, kohorta jest niewielka, a
ćwiczenie z klasyfikacji binarnej nie zastępuje analizy przeżycia
ani walidacji klinicznej.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Zrozumienie i przygotowanie danych

Zacznij od ustalenia, jakie informacje byłyby dostępne w chwili dokonywania prognozy. W tym
ćwiczeniu używamy pomiarów początkowych i wykluczamy czas obserwacji `time`.
Uwzględnienie pomiaru, który staje się znany dopiero później, to **wyciek
danych**: może sprawić, że walidacja będzie wyglądać lepiej, nie poprawiając rzeczywistej prognozy.

Oryginalny plik CSV ma te 13 kolumn. Zachowaj liczbowe kolumny binarne jako 0/1;
lub 1; nie konwertuj ich arbitralnie na ciągi znaków ani wartości logiczne JSON między
trenowaniem a wnioskowaniem.

| Kolumna | Znaczenie / jednostki |
| --- | --- |
| `age` | Wiek w latach |
| `anaemia` | Zmniejszenie liczby czerwonych krwinek lub stężenia hemoglobiny, kodowane jako 0/1 |
| `creatinine_phosphokinase` | Poziom enzymu CPK, mcg/L w opisie źródłowym |
| `diabetes` | Wskaźnik cukrzycy, 0/1 |
| `ejection_fraction` | Odsetek krwi wypychanej z serca przy każdym skurczu |
| `high_blood_pressure` | Wskaźnik nadciśnienia, 0/1 |
| `platelets` | Płytki krwi, kilopłytki/mL w opisie źródłowym |
| `serum_creatinine` | Kreatynina w surowicy, mg/dL |
| `serum_sodium` | Sód w surowicy, mEq/L |
| `sex` | Binarne kodowanie płci zastosowane w źródle; nie należy traktować go jako pełnej definicji płci |
| `smoking` | Wskaźnik palenia, 0/1 |
| `time` | Okres obserwacji w dniach; wyklucz go z predyktorów początkowych |
| `DEATH_EVENT` | Zgon podczas obserwacji, 0/1; zmienna docelowa, nigdy cecha wejściowa |

Użyj [zbioru danych UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([pliku ZIP do pobrania](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Lustro [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
jest alternatywnym źródłem tylko wtedy, gdy plik CSV ma sumę kontrolną podaną poniżej.
Zachowaj informację o [licencji CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
i podaj źródło: Chicco i Jurman (2020), *Uczenie maszynowe może przewidywać
przeżycie pacjentów z niewydolnością serca wyłącznie na podstawie kreatyniny w surowicy i frakcji
wyrzutowej*. Oryginalna kohorta kliniczna została opisana w powiązanej
dokumentacji zbioru danych. Tytuł artykułu nie stanowi rekomendacji klinicznej.

Sprawdzony zbiór źródłowy zawiera **299 wierszy: 203 z wartością docelową 0 i 96 z wartością 1**. Suma kontrolna SHA-256 pliku CSV
to:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skorzystaj z [lokalnych instrukcji przygotowania danych z lekcji 19](../19-Azure/README.md#acquire-and-prepare-the-data)
aby uzyskać dokładny podział na 239 wierszy treningowych i/60 wierszy testowych. Uruchomienie tego niewielkiego lokalnego
skryptu pomocniczego jest opcjonalnym przygotowaniem do tej lekcji low-code, a nie trenowaniem za pomocą Azure SDK.
Instruktor może udostępnić przygotowane foldery i manifest osobom uczącym się, które
wolą korzystać wyłącznie z interfejsu. Nie zastępuj po cichu
niezweryfikowanego zbioru danych.

Prześlij tylko `artifacts/train` folder `records.csv`, który zawiera
z 11 `DEATH_EVENT`predyktorami początkowymi oraz `MLTable` plik `MLTable` to niewielki
plik tekstowy z instrukcjami odczytu: podaje nazwę pliku CSV i określa jego separator,
kodowanie, nagłówki oraz typ całkowity kolumny `DEATH_EVENT`. Tekst CSV nie zawiera
typów kolumn. Bez jawnej konwersji na liczby całkowite Studio może odczytać
etykiety jako dziesiętne i odrzucić je podczas klasyfikacji, nawet jeśli każda wartość wynosi 0 lub 1.
Proces **Tabela (mltable)** w Studio wymaga tego pliku obok danych;
samo przesłanie pliku CSV nie wystarczy.

Sprawdź, czy folder zawiera tylko te dwa pliki i czy `time` został
usunięty z pliku CSV. Zachowaj pliki `artifacts/test/records.csv` i `request.json` lokalnie
do końcowej oceny. W zbiorze testowym jest 19 przypadków pozytywnych. Nie przesyłaj całego folderu
artefaktów, bo połączyłby wiersze treningowe i testowe.

## 2. Konfigurowanie niewielkiego eksperymentu w Studio

Przed otwarciem Studio uzgodnij użycie istniejącego obszaru roboczego, subskrypcji i/grupy
zasobów, regionu, uprawnień zatwierdzonych przez administratora, limitu procesora, budżetu pieniężnego
oraz osoby odpowiedzialnej za czyszczenie zasobów. Nie twórz obszaru roboczego ani nie proś o szeroką rolę Właściciela
tylko po to, by ominąć problem z uprawnieniami. Oferta subskrypcji ani środki na koncie nie
gwarantują, że ten eksperyment będzie bezpłatny.

Zaloguj się do [Azure Machine Learning Studio](https://ml.azure.com) dopiero po uzyskaniu
zgody. W [oficjalnym samouczku no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
opisano ekrany tworzenia zadań, ale użyto w nim **innego zbioru danych**. Część
przykładów wdrażania na tej stronie nadal opisuje usługę ACI z/wyłączonym uwierzytelnianiem
; **nie używaj tutaj tych ustawień**. Nasze opcjonalne wdrożenie korzysta natomiast z
aktualnego przewodnika dotyczącego zarządzanego punktu końcowego MLflow.

Do interaktywnego logowania użyj pełnej przeglądarki i dokończ w niej wszystkie monity Windows Hello,
klucza bezpieczeństwa lub uwierzytelniania wieloskładnikowego. Sprawdź sekcje **Profil** i **Przełącz
katalog** tak, aby przeglądarka używała zatwierdzonego konta, katalogu i subskrypcji.
Uwierzytelnianie w Azure CLI jest odrębne: działająca sesja CLI nie potwierdza,
z którego konta korzysta Studio.

1. Wybierz zatwierdzony obszar roboczy. Przejdź do **Tworzenie → Automatyczne uczenie maszynowe → Nowe
   zadanie automatycznego uczenia maszynowego**. W sprawdzonym kreatorze ustawienia są pogrupowane w sekcjach **Metoda
   trenowania**, **Ustawienia podstawowe**, **Typ zadania i dane**, **Ustawienia zadania**,
   **Obliczenia** i **Przegląd**. Jeśli pojawi się pytanie o metodę, wybierz trenowanie automatyczne.
2. W sekcji **Ustawienia podstawowe**, nazwij eksperyment, na przykład `heart-failure-education`
   i nadaj zadaniu unikatową nazwę, którą zapiszesz.
3. W sekcji **Typ zadania i dane**, wybierz **Klasyfikacja**. W przypadku nowego zasobu
   wybierz **Utwórz** i nazwij go `heart-failure-baseline-studio`. Jeśli ta nazwa
   już istnieje, pozostaw otwarty kreator zadania i otwórz listę **Dane**
   obszaru roboczego w innej karcie przeglądarki. Wybierz istniejący zasób i kliknij
   **Nowa wersja** zamiast tworzyć duplikat nazwy. W obu przypadkach zachowaj typ
   **Tabela (mltable)** a następnie wybierz **Z plików lokalnych**.
4. Wybierz zatwierdzony magazyn danych, a następnie **Prześlij folder** i wybierz tylko
   `artifacts/train`. Jego plik `MLTable` musi wskazywać na `./records.csv` z separatorem przecinka,
   kodowaniem UTF-8, nagłówkami w pierwszym wierszu i konwersją na liczby całkowite dla
   `DEATH_EVENT`; te ustawienia zapisuje skrypt pomocniczy do przygotowania danych. Potwierdź przesłanie obu
   plików, pozostawiając opcję
   **Zastąp, jeśli już istnieje** wyłączoną. Ten proces korzysta z `MLTable`
   instrukcji odczytu, a nie z osobnego ekranu formatu CSV.
5. Sprawdź ustawienia i utwórz zasób. Nowy zasób zaczyna się od wersji `1`; poprawka
   tworzy nową wersję. Zapisz typ zasobu, jego identyfikator i wersję. Wróć do kreatora zadania,
   kliknij **Odśwież** listę danych i jawnie ponownie wybierz zasób:
   samo odświeżenie może pozostawić wcześniejszy wybór. Nie nadpisuj plików
   stanowiących podstawę wcześniejszej wersji. Odrębna nazwa zapobiega pomyleniu z zasobem z lekcji 19
   `heart-failure-baseline-train:1` MLTable. Sprawdź, czy plik źródłowy ma 239 wierszy
   i 12 kolumn numerycznych, obie klasy docelowe oraz nie zawiera `time`, a następnie sprawdź
   kolumny odczytane przez Studio przed rozpoczęciem trenowania.
6. Wybierz `DEATH_EVENT` jako zmienną docelową i sprawdź, czy Studio rozpoznaje typ całkowity,
   a nie **Dziesiętny**. Jako metrykę podstawową wybierz **AUCWeighted** . Wybierz
   (Nazwa w SDK: `AUC_weighted`). Wybierz **walidację krzyżową k-krotną** i ustaw wartość
   **Liczba walidacji krzyżowych** na **3**. Zmiana wyboru danych może
   zresetować to pole, więc sprawdź je ponownie przed wysłaniem. Pozostaw opcję **Dane testowe** ustawioną na
   **Brak**; i nie używaj odłożonego pliku testowego do wyboru modelu.
7. Otwórz **Wyświetl dodatkowe ustawienia konfiguracji**. Wyłącz **Wyjaśnij najlepszy
   model** i **Włącz łączenie zespołów**. Wyłącz opcję **Użyj wszystkich obsługiwanych
   modeli**, a następnie wybierz **LogisticRegression** i **RandomForest** w sekcji
   **Dozwolone modele**. Pozostaw opcjonalne pole **Etykieta klasy pozytywnej** puste, aby
   wybrać ją automatycznie. To ustawienie modelu, a nie pole logowania: zamknij
   podpowiedzi menedżera haseł i usuń automatycznie wstawione dane konta.
   Zapisz te ustawienia. Zapisz równoważną listę blokowanych modeli, jeśli interfejs
   oferuje taką możliwość.
8. Rozwiń sekcję **Limity**. Ustaw **Maksymalną liczbę prób** na **3**, **Maksymalną liczbę prób równoczesnych**
   na **1**, **Maksymalną liczbę węzłów** na **1**, **Limit czasu eksperymentu (minut)** na **20**
   a **limit czasu iteracji (minut)** na **15**. Sprawdzony interfejs Studio
   odrzuca limity czasu iteracji krótsze niż 15 minut; nie wpisuj w to pole pięciominutowego limitu z przykładu SDK.
   Przed kontynuowaniem sprawdź, czy nie pojawiły się komunikaty walidacyjne w polach
   .
9. Wybierz zatwierdzony klaster obliczeniowy CPU **obliczeniowy**, z minimalną liczbą węzłów **0**, i maksymalną liczbą **1** węzłów,
   z **120 sekundami** bezczynności przed zmniejszeniem skali. Nie używaj stale działającej
   instancji obliczeniowej ani niezweryfikowanych ustawień bezserwerowych. Wybierz rzeczywistą jednostkę SKU
   dopiero po sprawdzeniu pamięci, ceny, dostępności w regionie i limitu.
10. Przed **wysłaniem zadania trenowania**. sprawdź wszystkie ustawienia. Jeśli bieżący interfejs nie pozwala
    ustawić tych limitów, zatrzymaj się przed wysłaniem i użyj jawnej konfiguracji SDK v2
    z lekcji 19, zamiast akceptować nieograniczone ustawienia domyślne.

Sprawdzony interfejs Studio udostępnia przełącznik łączenia modeli, ale nie osobny przełącznik głosowania.
Obie metody łączą wytrenowane modele; samo wyłączenie łączenia modeli nie
dowodzi, że głosowanie jest wyłączone. Zadanie z zespołem głosującym może dodać pracę po
próbach wyszukiwania. Profil SDK z lekcji 19 jawnie wyłącza obie metody i
ustawia pięciominutowe limity czasu prób. Wybierz profil odpowiedni dla zatwierdzonego
budżetu, zamiast uznawać te dwie konfiguracje za identyczne.

Monitoruj zadanie i koszty. Po upływie limitu 30 minut czasu zegarowego anuluj niedokończone
uruchomienie w Studio, potwierdź anulowanie, a następnie wyczyść zasoby. Limity czasu wyszukiwania nie są
sztywnym limitem wydatków: aprowizacja, objaśnienia i inne operacje mogą zwiększyć czas
i koszt. Niewielki budżet może zgodnie z założeniami nie wystarczyć na uzyskanie działającego modelu.

## 3. Sprawdź wyniki, a nie tylko tabelę liderów

Gdy zadanie nadrzędne osiągnie stan **Ukończono**, otwórz sekcję **Modele i zadania podrzędne** i sprawdź
metryki wybranej próby w sekcji **Metryki**. Zapisz identyfikatory zadań nadrzędnego i podrzędnego, wersję danych
treningowych, rozwiązaną wersję środowiska, metrykę i metodę walidacji.
Oprócz AUC sprawdź macierz pomyłek i czułość dla poszczególnych klas.

„Najlepszy” oznacza najlepszy spośród prób wykonanych według tej metryki — nie najlepszy z możliwych,
bezstronny ani klinicznie prawidłowy. Objaśnienia cech opisują zachowanie dopasowanego modelu,
a nie związki przyczynowe. Generowanie objaśnień jest opcjonalnym
zadaniem z osobnym budżetem.

W sekcji **Dane wyjściowe i dzienniki**, wybranego zadania podrzędnego znajdź folder modelu MLflow
zawierający `MLmodel`, jego sygnaturę, `conda.yaml`, `python_env.yaml`,
`requirements.txt` i zapisany model. Oprócz nazw cech sprawdź metadane środowiska wykonawczego:
środowisko użyte do trenowania jest odrębne od lokalnego środowiska
Python.

Na pasku narzędzi zadania podrzędnego otwórz **Więcej poleceń → Zarejestruj model**. Wybierz nazwane
dane wyjściowe zawierające ten folder, potwierdź typ **MLflow** i podaj nazwę oraz wersję
modelu. Przed rejestracją sprawdź ustawienia **Zarejestruj**. Skorzystaj z łącza potwierdzającego pomyślne wykonanie i sprawdź
typ oraz wersję modelu, a także łącze **Utworzono przez zadanie** odnoszące się do wybranego zadania podrzędnego.
Jeśli brakuje artefaktów, zbadaj zadanie zamiast wybierać
losowy plik pickle&#46; Porównaj z
[oficjalnym przewodnikiem rejestracji](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; Opcjonalne wdrożenie HTTPS i czyszczenie zasobów

Możesz ukończyć lekcję szkoleniową bez pozostawiania uruchomionej usługi sieciowej&#46;
Wdrożenie jest opcjonalne i podlega osobnym limitom/uprawnień/i budżetu&#46;
Zarządzane instancje online mogą generować opłaty, nawet gdy nie otrzymują żądań&#46;

Aby wypróbować wnioskowanie, użyj **Punkty końcowe → Punkty końcowe czasu rzeczywistego → Utwórz** i wybierz
zarejestrowany model MLflow&#46; Wybierz **Więcej opcji** zamiast od razu
przesyłać panel szybkiego wdrażania&#58; domyślnie zaznaczone były trzy instancje&#46;
W sekcji **Punkt końcowy**, wybierz unikatową nazwę, **Zarządzane** zasoby obliczeniowe i **Microsoft Entra
uwierzytelnianie oparte na tokenach (Azure AD)** uwierzytelnianie (`aad_token`)&#46; Sprawdź, czy zalogowana
tożsamość ma uprawnienia do oceniania&#46; Przed przesłaniem przejrzyj ustawienia wdrożenia i zasobów obliczeniowych,
w tym upewnij się, że zatwierdzono dokładnie jedną instancję obsługującą model&#46;

Wdrożenie bez kodu w MLflow może wygenerować środowisko oceniania na podstawie modelu&#46;
Przed zezwoleniem na kompilację przejrzyj jego zależności i zatwierdzone źródła pakietów swojej organizacji&#46;
Lekcja 19 udostępnia natomiast rozwiązane środowisko wyselekcjonowane przez Microsoft
z jawnym adapterem oceniania i weryfikuje pobrane artefakty
modelu&#46;

W kroku **Kod &#43; środowisko** zaawansowanego kreatora znajduje się przełącznik **Dostosuj środowisko
i skrypt oceniania** &#46; Wybierając tę jawną ścieżkę, wybierz
[adapter oceniania z lekcji 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) oraz dokładną wyselekcjonowaną
wersję środowiska zarejestrowaną dla modelu&#46; Nie zastępuj jej najnowszą wersją dostępną w selektorze&#46; W sprawdzonym interfejsie
widniała wersja `ai-ml-automl:65` , ale
filtrowanie według rozwiązanej wersji modelu `41` nie zwróciło wyników&#46; Nadal dostępne były strona rejestru z wersjami
i dokumentacja SDK&#46; Jeśli w kreatorze brakuje wymaganej
wersji lub ustawień uwierzytelniania, zatrzymaj się przed kliknięciem
**Wdróż** i za zgodą użyj jawnej konfiguracji SDK z lekcji 19; nie
wyłączaj uwierzytelniania ani nie twórz niezweryfikowanego środowiska zastępczego&#46;

Zapisz, czy wdrożenie utworzono za pomocą Studio, czy SDK&#46; Następnie sprawdź
rzeczywiste środowisko obsługujące model oraz sygnaturę modelu pod kątem żądania z 11 cechami&#46; Poczekaj, aż wdrożenie osiągnie stan
Powodzenie **— w sprawdzonym interfejsie**; nie było widać przycisku
Testuj **w trakcie tworzenia wdrożenia&#46; Otwórz** Testuj **, jawnie wybierz docelowe wdrożenie i wklej przygotowane**,
To krótszy przykład przedstawiający tę samą strukturę dla jednego wiersza&#58; `request.json`.
Powyższy wiersz jest syntetyczny i pokazuje wyłącznie format&#46; Nigdy nie umieszczaj w żądaniu wartości docelowej

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

ani czasu obserwacji&#46; Ta
otoczka `input_data` jest zgodna z obsługą bez kodu MLflow
i adapterem z lekcji 19; inne niestandardowe skrypty mogą wymagać innego formatu&#46; Sprawdź, czy
identyfikator URI punktu końcowego zaczyna się od
HTTPS **, weryfikacja TLS jest włączona i nigdy nie**, wklejaj danych uwierzytelniających do zapisanego notesu&#46;
Wybierz

Testuj **i sprawdź rzeczywistą odpowiedź&#46; Jeśli panel zgłasza** Błąd sieci
**, nie traktuj tego komunikatu jako predykcji ani nie zmieniaj**, uwierzytelniania, TLS lub zabezpieczeń przeglądarki, aby go usunąć&#46; Zapisz
błąd przeglądarki oddzielnie od wszelkich autoryzowanych testów SDK przez
HTTPS&#46; Podczas/weryfikacji jednożądaniowy test z zarezerwowanego zbioru testowego zakończył się powodzeniem przez
uwierzytelnione HTTPS, ale to samo żądanie w Studio wyświetliło komunikat
Nie udało się przetestować modelu&#58; Błąd sieci
**Oczekuj jednej etykiety klasy dla każdego wiersza, a nie gwarantowanej**.

sekwencji&#46; Wartość zero `[true, false]` oznacza, że dopasowany model wybrał klasę „brak odnotowanego zgonu w okresie obserwacji”;
nie potwierdza, że dana osoba jest bezpieczna ani że nie dozna zawału serca&#46; Użyj
rzeczywistych etykiet ze zbioru odłożonego na bok tylko raz, aby obliczyć dokładność, czułość i punkt odniesienia dla klasy większościowej&#46; Udokumentuj niepewność, zamiast dostrajać model do końcowego zbioru testowego&#46;
Po testach — lub po nieudanym wdrożeniu — usuń
wyłącznie punkt końcowy i wdrożenia utworzone na potrzeby tego ćwiczenia&#46; Anuluj niezakończone zadania, usuń dedykowany klaster szkoleniowy i zatrzymaj

usuń każdą instancję obliczeniową utworzoną osobno&#46; Sprawdź, czy tych nazw już nie ma i czy nie działają żadne węzły&#46; Zapisz potwierdzenie czyszczenia&#46; Przesłane dane, zasoby modelu, pamięć masowa, obrazy rejestru i dzienniki mogą nadal generować opłaty; **archiwizacja zasobów nie oznacza usunięcia przechowywanych danych&#46; Usunięcie całej grupy zasobów**
wymaga osobnego potwierdzenia, że wszystkie zasoby należą do tego ćwiczenia&#46; Okres przechowywania po miękkim usunięciu w Azure ML może zarezerwować usuniętą nazwę obszaru roboczego; przy nowym jednorazowym ćwiczeniu użyj
nowej nazwy, zamiast odzyskiwać lub trwale usuwać obszar roboczy, którego właściciela nie udało Ci się zweryfikować&#46;/Zbieranie całości
Studio i SDK v2 odzwierciedlają te same decyzje dotyczące uczenia maszynowego, nawet jeśli kreatory zasobów danych różnią się między sobą&#46; Zachowaj oryginalny skrót danych, przygotowany manifest podziału i dokładne
identyfikatory zasobów
oraz wersje, zadanie,
środowisko,
identyfikatory modeli, wyniki oceny i informacje o czyszczeniu razem&#46;
11 grudnia 2026 r&#46; w pełnym przebiegu w przeglądarce przesłano przygotowane dane szkoleniowe, utworzono poprawioną wersję zasobu z całkowitoliczbową wartością docelową i przesłano jedno ograniczone zadanie
Studio&#46; Zakończyło się po około 12 minutach&#46; Tabela wyników zawierała dwie próby RandomForest i jeden zwycięski VotingEnsemble, z walidacją krzyżową i

## ważonym AUC

&#46; Przed zarejestrowaniem zwycięskiego modelu w Studio sprawdzono jego metryki, pliki MLflow i metadane środowiska uruchomieniowego&#46;
Surowa macierz pomyłek łączyła trzy fałdy walidacyjne&#46; Wiersze to etykiety rzeczywiste, a kolumny — etykiety przewidziane&#58;
Klasa rzeczywista/Przewidziane 0/Przewidziane 1/Dla klasy 1

czułość
to odsetek rzeczywistych przypadków pozytywnych, które wykryto&#58;
albo
&#46; To przydatne ostrzeżenie przed ocenianiem
modelu wyłącznie na podstawie AUC&#46; Te liczby opisują wiersze walidacji krzyżowej ze zbioru treningowego, **0.7644**. a nie 60&#45;wierszowy zbiór testowy odłożony na bok&#46; Współczynniki obliczone na podstawie połączonych zliczeń mogą się też
różnić od średnich Studio dla metryk obliczanych osobno dla każdego fałdu&#46;

Kreator punktu końcowego sprawdzono osobno&#58; dostępne były uwierzytelnianie Entra i niestandardowy
skrypt oceniania, ale na liście nie było dokładnego wyselekcjonowanego środowiska uruchomieniowego&#46;

| Zatwierdzona alternatywa oparta na SDK wdrożyła model zarejestrowany w Studio z adapterem kursu | i dokładnym środowiskiem uruchomieniowym&#46; Zarówno wywołanie przez SDK, jak i uwierzytelnione HTTPS zwróciły | te same 60 predykcji dla zbioru odłożonego na bok&#46; Żądania z brakującymi kolumnami i zbyt dużymi liczbami całkowitymi |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

zostały odrzucone z kodem HTTP 424 i statusem modelu 400, a nie uznane za predykcje&#46; **Na nietkniętym zbiorze odłożonym na bok dokładność wyniosła** w porównaniu z wartością dla
`38 / (39 + 38)`klasy większościowej&#46; Czułość dla klasy zgonu wyniosła **49.35%**. &#40;5 z 19 przypadków&#41;; czułość dla klasy bez zgonu wyniosła
&#40;38 z 41&#41;&#46; To inne wiersze i
metryki niż wyniki walidacji krzyżowej powyżej&#46; Zebrano wyłącznie etykiety klas, więc nie obliczono AUC dla zbioru odłożonego na bok&#46;
Po wdrożeniu sprawdzono natywną kartę Test&#46; Żądanie wywołane przez użytkownika

wyświetliło komunikat
Nie udało się przetestować modelu&#58; Błąd sieci
, dlatego wnioskowanie w przeglądarce pozostaje
niezweryfikowane, mimo pomyślnych testów usługi&#46; Nie oznacza to, że wdrożenie wykonano wyłącznie przez interfejs ani że cały proces w interfejsie zakończył się powodzeniem&#46; Odmienne wyniki modelu wytrenowanego przez SDK opisano w lekcji 19&#46; Nadal trzeba zweryfikować własny limit, uprawnienia,
zgodność środowiska, wdrożenie, koszty i czyszczenie zasobów; wcześniejsze sprawdzenie nie stanowi gwarancji ani walidacji klinicznej&#46;
Czas na ćwiczenia

Ukończ **71.67%**, zadanie **68.33%**
&#46; Jeśli dostęp do chmury jest niedostępny, prześlij **26.32%** (kontrakt danych i opatrzony komentarzami plan konfiguracji, wyraźnie oznaczając kroki wymagające działania na żywo jako zablokowane; nie wymyślaj zrzutów ekranu ani metryk&#46;);
Więcej informacji o klasycznym uczeniu maszynowym znajdziesz w kursie firmy Microsoft&#58; **92.68%** (program nauczania klasyfikacji ML for Beginners)&#46; Uzupełnia on wiedzę o ocenie modeli, nie zmieniając platformy używanej w tej lekcji&#46;
Jako osobny, opcjonalny temat poznaj
Generative AI for Beginners firmy Microsoft

&#46; Lekcje o aplikacjach generatywnej AI nie zastępują tego eksperymentu w klasycznym Azure ML Studio ani nie dodają wymagań do zadania&#46;
Omówienie rozwiązania **Porównaj swoją konfigurację z tabelą i ograniczonymi ustawieniami zadania w**, lekcji 19
&#46; Materiał referencyjny zawiera sprawdzanie żądań lokalnych
oraz opcjonalny, zabezpieczony przepływ pracy w Azure&#46; Inny zwycięski algorytm lub
predykcja sama w sobie nie oznacza błędu&#46;
Zamiast tego sprawdź, czy cechy docelowe
są poprawne, zbiór testowy został odłożony na bok,

## metryki są skończone, pochodzenie zostało zapisane, a czyszczenie zasobów zweryfikowane&#46; Brak limitu

lub nieudane zadanie szkoleniowe należy uczciwie udokumentować&#46; [Sprawdzenie wiedzy](assignment.md)Dlaczego pomiaru kontrolnego nie należy uwzględniać w predykcji bazowej?
Dlaczego wysokie AUC walidacyjne nie dowodzi użyteczności klinicznej?
Podsumowanie rozdziału

Powiązano decyzje dotyczące zbioru danych z przepływem pracy AutoML w Studio i nauczono się odróżniać mały eksperyment edukacyjny od systemu operacyjnego&#46; W
[następnej lekcji te same decyzje zostaną wyrażone za pomocą obsługiwanego SDK v2&#46;](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Quiz po wykładzie

Powtórka i samodzielna nauka
[Źródła przejrzane 11 grudnia 2026 r&#46;&#58;](https://github.com/microsoft/generative-ai-for-beginners).
Konfigurowanie AutoML
Zarządzane punkty końcowe MLflow i format danych wejściowych

## Uwierzytelnianie punktów końcowych online

Zbiór danych UCI i przypisanie autorstwa
[Starsze zrzuty ekranu z repozytorium to historyczne ilustracje, a nie dowód obecnego działania interfejsu&#46; Nie sugeruje się wycofania Azure Container Instances;](../19-Azure/README.md)w tym kursie wybrano teraz zarządzane punkty końcowe z uwierzytelnianiem&#46;
losowy plik pickle&#46; Porównaj z
oficjalnym przewodnikiem rejestracji

4&#46; Opcjonalne wdrożenie HTTPS i czyszczenie zasobów/Możesz ukończyć lekcję szkoleniową bez pozostawiania uruchomionej usługi sieciowej&#46;
Wdrożenie jest opcjonalne i podlega osobnym limitom
uprawnień

## i budżetu&#46;

1. Zarządzane instancje online mogą generować opłaty, nawet gdy nie otrzymują żądań&#46;
2. Aby wypróbować wnioskowanie, użyj

## Punkty końcowe → Punkty końcowe czasu rzeczywistego → Utwórz

i wybierz
zarejestrowany model MLflow&#46; Wybierz
Więcej opcji

[zamiast od razu](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## przesyłać panel szybkiego wdrażania&#58; domyślnie zaznaczone były trzy instancje&#46;

W sekcji

- [Punkt końcowy](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [wybierz unikatową nazwę,](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Zarządzane](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [zasoby obliczeniowe i](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Microsoft Entra
uwierzytelnianie oparte na tokenach
Azure AD

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->