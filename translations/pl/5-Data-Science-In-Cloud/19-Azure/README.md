# Nauka o danych w chmurze: Azure Machine Learning SDK v2

## Wprowadzenie

W lekcji 18 użyto Azure Machine Learning Studio do opisania
eksperymentu treningowego. Tutaj to samo klasyczne zadanie klasyfikacji danych tabelarycznych opisujemy w
Pythonie. Platformą nadal jest **Azure Machine Learning**, a nie inna usługa
AI.

Zacznij lokalnie: możesz sprawdzać dane i tworzyć obiekty SDK bez logowania
się i ponoszenia kosztów. Trenowanie i opcjonalne wdrożenie to osobne, wyraźnie
autoryzowane kroki. **Kontrole offline nie dowodzą, że zadanie w chmurze lub punkt końcowy
działa.**

[Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Cele nauki

Powiążesz etapy cyklu życia: gromadzenie, analizę i utrzymanie, z
wersjonowanymi zasobami Azure ML. Wersja to nazwana migawka, która pozwala
ustalić, jakie dane wejściowe dały określony wynik.

Po ukończeniu lekcji będziesz umieć przygotować podział ograniczający wyciek danych, opisać ograniczone zadanie AutoML, prześledzić pochodzenie danych,
zadania/zadania/środowiska/modelu oraz wyjaśnić, jak przetestować i
usunąć opcjonalny, uwierzytelniony zarządzany punkt końcowy.

## Podstawy pojęciowe

Wartość docelowa `DEATH_EVENT` oznacza **zgon w okresie obserwacji wśród pacjentów z niewydolnością
serca**. Nie oznacza zawału serca ani początku niewydolności serca. Ten
niewielki historyczny zbiór danych służy celom edukacyjnym, a nie diagnozowaniu, segregacji medycznej ani leczeniu.
Zróżnicowane okresy obserwacji i wyselekcjonowana populacja ograniczają możliwość uogólniania wyników.

Pominiemy `time` (czas obserwacji) wśród predyktorów, ponieważ nie jest znany w
proponowanym momencie bazowej predykcji. Usunięcie tej zmiennej nie zmienia ćwiczenia
w zwalidowany model kliniczny. Zobacz [lekcję 18](../18-Low-Code/README.md) aby poznać
znaczenie cech, źródło danych i odpowiadające im ustawienia Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Przygotuj lokalne środowisko

Do notatników użyj środowiska Python z kursu. Zainstaluj dodatkowy
[profil chmurowy](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) w odizolowanym środowisku, a nie w
środowisku, w którym działa aplikacja produkcyjna. Python 3.10–3.13 spełnia wymagania
tego pakietu klienckiego; zdalnie zarządzane środowisko treningowe AutoML
jest innym środowiskiem.

Stabilne publiczne wydania sprawdzone **11 grudnia 2026 r.** to
`azure-ai-ml==1.35.2` oraz `azure-identity==1.27.1`. „SDK v2” oznacza generację API;
numer `1.x` wersji pakietu nie **sprawia, że jest to** SDK v1. Wycofana ścieżka
`azureml.core`/`azureml-sdk` nie jest używana. Nie kopiuj jej przykładów `AutoMLConfig`,
`AciWebservice` ani `Model.deploy` do tego notatnika.

Uruchom `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Te testy tworzą i serializują rzeczywiste obiekty SDK przy zablokowanej komunikacji sieciowej.
Odrzucają też nieprawidłowe dane wejściowe do oceny. Nie uwierzytelniają, nie przesyłają
zadań ani nie weryfikują uprawnień do usługi.

### Pobierz i przygotuj dane

Pobierz archiwum ZIP [UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
i rozpakuj je `heart_failure_clinical_records_dataset.csv` do `artifacts/source`.
Możesz też pobrać te same bajty z [kursowego lustra Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Nie przesyłaj danych osobowych pacjentów. Bajty źródłowe sprawdzono względem tej sumy kontrolnej SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skrypt [przygotowujący dane](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) sprawdza tę sumę kontrolną, 13 kolumn źródłowych,
skończone wartości liczbowe, 299 wierszy i liczebności klas docelowych: (203 zera, 96 jedynek).
Inny plik do pobrania należy zbadać, a nie po cichu zaakceptować jako wersję 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Zapisuje 239 wierszy treningowych i 60 wierszy testowych, plik `MLTable` obok każdego pliku CSV
`request.json` oraz `data-manifest.json`. MLTable opisuje sposób odczytu tabeli.
Każdy plik jawnie konwertuje `DEATH_EVENT` na liczbę całkowitą: tekst CSV nie
deklaruje typów kolumn, a Studio odrzuca wywnioskowane wartości docelowe typu dziesiętnego przy
klasyfikacji. Ta instrukcja odczytu nie zmienia wartości w pliku CSV.
SDK przesyła folder tylko wtedy, gdy jawnie zarejestrujesz dane.

Podział wykonuje się z ziarnem 42 w obrębie każdej klasy docelowej, z 19 dodatnimi przypadkami w zbiorze testowym.
Nie używaj tego zbioru testowego do wyboru modelu. Przygotowane pliki CSV zawierają 11 predyktorów bazowych
oraz wartość docelową; w żadnym z nich nie ma `time`.

### Otwórz notatniki

Uruchom [notatnik z instrukcjami](notebook.ipynb) z katalogu tej lekcji. Zaczyna
od syntetycznych danych wejściowych wyłącznie w celu przetestowania formatu żądania, a nie symulowania dowodów klinicznych. Uruchom
notatnik referencyjny [z](solution/notebook.ipynb) tego katalogu; `solution`;
jawnie lokalizuje on katalog nadrzędny i artefakty.

Wszystkie przełączniki chmurowe w notatniku referencyjnym domyślnie mają wartość `False`. Pozostaw je wyłączone, dopóki nie zostanie spełniony
poniższy warunek. Po włączeniu operacji chmurowych nie używaj opcji „Run all”.

## 2. Autoryzuj niewielkie zadanie treningowe

Użyj istniejącego obszaru roboczego Azure ML, na którego użycie wyraźnie uzyskano zgodę. Przed zalogowaniem uzgodnij subskrypcję,
grupę zasobów, region, uprawnienia zatwierdzone przez administratora, limit procesora i
budżet pieniężny. Notatnik nigdy nie tworzy obszaru roboczego ani nie
przypisuje ról. Poproś administratora wyłącznie o wymagane uprawnienia do danych obszaru roboczego, zadań/i
zasobów obliczeniowych oraz (w razie potrzeby) operacji na punktach końcowych, a nie o dostęp Właściciela w całej subskrypcji.

Po uzyskaniu autoryzacji uwierzytelnij się na komputerze za pomocą Azure CLI i wybierz
zatwierdzoną subskrypcję. W rozwiązaniu referencyjnym użyto `AzureCliCredential` po to,
by skorzystać z tego świadomego logowania, zamiast próbować używać niezwiązanych z nim poświadczeń. Ustaw
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` oraz
`AZUREML_TRAINING_SKU` w lokalnej powłoce. Te identyfikatory są konfiguracją,
a nie sekretami; nigdy nie umieszczaj tokenów ani poświadczeń w notatniku.

Jednostka SKU jest świadomym wyborem dokonanym po sprawdzeniu dostępności w regionie, pamięci,
ceny i limitu. Rozmiar CPU, taki jak `Standard_DS3_v2` , jest przykładem, a nie
gwarancją dostępnej mocy ani stałej ceny.

| Ustawienie | Domyślna wartość kursu | Uzasadnienie |
| --- | --- | --- |
| Węzły treningowe | Minimum 0, maksimum 1 | Skaluj bezczynne zasoby obliczeniowe treningu do zera. |
| Skalowanie bezczynnych zasobów | 120 sekund | Unikaj stale uruchomionego węzła minimalnego. |
| Równoległość prób | 1 | Ogranicz liczbę równoczesnych zadań treningowych. |
| Limit czasu AutoML / limit czasu próby | 20 / 5 minut | Ogranicz wyszukiwanie; nie ma gwarancji uzyskania użytecznego modelu. |
| Próby / fałdy walidacji | 3 / 3 | Niewielkie wyszukiwanie z walidacją krzyżową wyłącznie na danych treningowych. |
| Zespół / zadania wyjaśnialności | Początkowo wyłączone | Unikaj dodatkowej pracy poza głównym limitem czasu. |
| Instancja obliczeniowa notatnika | Niewymagana | Orkiestruj lokalnie, zamiast wynajmować kolejną maszynę wirtualną. |
| Wdrożenie online | Wyłączone | Udostępnione zasoby na potrzeby wnioskowania mogą generować opłaty nawet w stanie bezczynności. |

Limity czasu nie ograniczają kosztów: kolejka,/udostępnianie zasobów, przechowywanie i czyszczenie mogą
wydłużyć czas całkowity. Rozwiązanie referencyjne dodatkowo anuluje niedokończone zadanie treningowe
po 30-minutowym lokalnym oknie monitorowania. Monitoruj Koszty w Cost Management i
zadanie w Studio; rozłączenie notatnika **nie** anuluje zdalnej pracy.

## 3. Utwórz zadanie, sprawdź je i prześledź jego pochodzenie

Funkcja pomocnicza tworzy zadanie bez wysyłania go do Azure. Zacznij od niewielkiego obiektu:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Rozwiązanie referencyjne rejestruje przygotowany folder jako jawnie wersjonowaną MLTable,
a następnie przekazuje do tej funkcji zwrócony identyfikator zasobu. Używa klasyfikacji,
`AUC_weighted` oraz trzykrotnej walidacji krzyżowej. AUC mierzy ranking w różnych
progach; nie jest skalibrowanym prawdopodobieństwem dla konkretnej osoby ani zatwierdzeniem klinicznym.
Sprawdź też czułość dla poszczególnych klas, macierz pomyłek i ograniczenia populacji.

Po **ukończeniu** zadania nadrzędnego użyj w Studio widoku **Models + child jobs** aby sprawdzić
wybraną próbę. Zapisz dokładną nazwę podrzędnego zadania i skończoną wartość głównej metryki z przedziału od 0 do 1. Nie wybieraj modelu na podstawie wyników
zbioru testowego. Rozwiązanie referencyjne celowo prosi o sprawdzenie tego zadania podrzędnego, zamiast wprowadzać
drugie lokalne środowisko uruchomieniowe AutoML
MLflow/.

W sekcji **Outputs + logs**, sprawdź, czy folder `outputs/mlflow-model` zawiera
`MLmodel`, sygnaturę modelu i jego plik `conda.yaml`. Notatnik rejestruje
ten folder, a nie odgadnięty plik pickle, używając jawnej nazwy i wersji modelu.
Następnie pobiera zarejestrowany model za pomocą API zasobów modelu i sprawdza
sygnaturę cech, lokalizację pliku zależności oraz skróty plików bez
odtwarzania modelu z pickle. Pozwala to również uniknąć `jobs.download()`, które wewnętrznie wywołuje
nieobsługiwane pobieranie zadania podrzędnego w przypadku niektórych uruchomień AutoML.
Sprawdza, czy wybrane zadanie jest ukończonym zadaniem podrzędnym wymienionym w ramach tego zadania nadrzędnego.
Niektóre zadania podrzędne AutoML można wyświetlić za pomocą SDK, ale nie można ich pobrać za pomocą
`jobs.get(child_name)`. Rozwiązanie referencyjne korzysta z listy, a nie z tego nieobsługiwanego
pobierania. Jeśli na liście nie ma środowiska, skopiuj z Studio rozstrzygnięte,
wersjonowane odwołanie do **środowiska** wybranego zadania do `REVIEWED_ENVIRONMENT_ID`.
. Nie zastępuj go odgadniętą wersją ani `latest` etykietą.

Rozwiązanie referencyjne wyszukuje dokładnie tę wersję środowiska w rejestrze lub
bieżącym obszarze roboczym; poprawnie sformatowany, ale nieistniejący identyfikator nie wystarczy.
Zapisuje rozstrzygnięty identyfikator środowiska i jego pochodzenie wraz z identyfikatorami danych,
zadania nadrzędnego, zadania podrzędnego i modelu w `lineage.json`. Zachowaj definicję środowiska,
wygenerowany kod treningowy oraz pliki zależności modelu jako dowody przebiegu
uruchomienia. Nie twierdzimy, że ręcznie sprawdzone odwołanie do środowiska zostało
automatycznie wywnioskowane z SDK.

Rozwiązanie referencyjne odmawia nadpisania istniejącego `lineage.json`. Przed rozpoczęciem
kolejnego uruchomienia zakończ i zweryfikuj czyszczenie, a następnie zachowaj potwierdzenie w katalogu dowodów, pod identyfikatorem tego uruchomienia.
Nigdy nie usuwaj potwierdzenia niedokończonego procesu tylko po to, by ominąć
to sprawdzenie; dzięki niemu można znaleźć zasoby po nieudanej sesji notatnika.

AutoML wybiera zarządzane środowisko treningowe; lokalnie przypięta wersja SDK nie
przypina zdalnego środowiska uruchomieniowego. Nie zastępuj go wymyślonym obrazem „latest”.
Aby zapewnić ścisłą powtarzalność ponownego treningu, sprawdź wyeksportowany kod treningowy i
rozstrzygnięte środowisko przed utworzeniem osobnego zadania polecenia.

## 4. Opcjonalne zarządzane wnioskowanie HTTPS i czyszczenie

Rozwiązanie referencyjne łączy zarejestrowany model MLflow `python_function` z
[jawnym adapterem oceny](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) i rozstrzygniętym środowiskiem treningowym. W tym przykładzie AutoML użyj odpowiedniego,
wyselekcjonowanego przez Microsoft środowiska i sprawdź, czy obsługuje wyeksportowany model oraz serwer
wnioskowania. Nie wymyślaj tagu obrazu ani nie instaluj pakietów w niezweryfikowanym
obrazie kontenera.
budowania kontenera.

To udokumentowana ścieżka niestandardowej oceny, a nie automatyczne generowanie środowiska bez kodu.
Adapter ładuje zweryfikowany model jeden raz, pobiera nazwy cech z sygnatury
modelu, sprawdza żądania i zwraca numeryczne etykiety klas.
Nie instaluje pakietów. Samo podanie środowiska treningowego nie
dowodzi, że automatycznie wygenerowany kontener wnioskowania zostanie uruchomiony.

Sprawdź [rezerwację limitu dla zarządzanego punktu końcowego](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
a nie tylko liczbę rdzeni jednej maszyny wirtualnej. W przypadku jednostek SKU objętych rezerwą instancji 20%,
jedna instancja wymaga limitu na dwie po zaokrągleniu w górę. Dlatego dla DS3_v2
DS3_v2 podczas weryfikacji wymaganych było osiem dostępnych rdzeni z rodziny, a nie sześć. Wybierz
zatwierdzoną jednostkę SKU, która spełnia zarówno wymagania dotyczące pamięci w czasie działania, jak i faktyczne wymagania limitu;
nie omijaj tego sprawdzenia i nie zakładaj, że mniejsza instancja zawsze zadziała.

Funkcja pomocnicza ponownie sprawdza skróty pobranych artefaktów przed wdrożeniem. Sprawdź
sygnaturę modelu przed wysłaniem przygotowanego pliku `input_data` JSON. Wygenerowany
skrypt oceny `Inputs` ma inny **kontrakt** .

Po uzyskaniu osobnej zgody na limit obsługi/i budżet ustaw `AZUREML_SERVING_SKU` oraz
włącz wdrożenie. Zarządzany punkt końcowy używa uwierzytelniania Microsoft Entra,
(`aad_token`)jednej instancji i HTTPS. Tożsamość wywołująca również musi mieć
odpowiednie uprawnienie do oceny punktu końcowego. Nie wyłączaj weryfikacji TLS ani
nie drukuj tokenów bearer. Notatnik weryfikuje identyfikator URI HTTPS do oceny, wywołuje
konkretne wdrożenie i sprawdza jeden wynik z zakresu od 0/do 1 dla każdego wejścia. Nie obiecuje
określonych etykiet. Żądania z brakującymi kolumnami muszą nie przejść walidacji; Azure może
zwrócić bezpośrednio HTTP 400/lub 422, albo HTTP 424 z nagłówkiem błędu modelu wskazującym
400/422. Błędy uwierzytelniania nie są poprawnymi testami nieprawidłowych danych wejściowych.
W przypadku niepowodzenia wdrożenia funkcja pomocnicza próbuje zapisać lokalnie dzienniki diagnostyczne
przed czyszczeniem. Zachowaj je jako prywatne. Błąd uruchamiania kontenera wymaga diagnostyki
środowiska wykonawczego, a nie słabszego uwierzytelniania ani założenia, że przyczyną jest limit.

Użyj etykiet ze zbioru testowego jeden raz, aby podać dokładność i czułość dla poszczególnych klas,
uwzględniając klasę większościową jako punkt odniesienia i niewielki rozmiar testu. Wielokrotne
dostrajanie do tego zbioru testowego zmieniłoby go w kolejny zbiór walidacyjny. Opcjonalne wyjaśnienia modelu
wymagają dodatkowej pracy i wyjaśniają dopasowany model, a nie przyczynowość.

Uruchom jawnie potwierdzone czyszczenie w rozwiązaniu referencyjnym, także po awariach. Usuwa ono
wyłącznie punkt końcowy i klaster treningowy o unikatowych nazwach i tagach właściciela dla tego przebiegu.
Usunięcie punktu końcowego usuwa jego wdrożenia. Potwierdź usunięcie
i sprawdź w Studio uruchomione zadania, węzły oraz wszelkie osobno utworzone instancje obliczeniowe.
Zasoby modelu,/dane, przesłane obiekty blob, obrazy w rejestrze i dzienniki mogą
pozostać i generować opłaty. Zarchiwizowanie zasobu nie usuwa przechowywanych bajtów.
Usuń całą grupę zasobów wyłącznie w ramach osobno zatwierdzonego
procesu czyszczenia wydzielonych zasobów — nie za pomocą tego notatnika.

Azure ML [miękkie usuwanie obszaru roboczego](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
może zachować metadane i zarezerwować nazwę usuniętego obszaru roboczego na 14 dni. Usunięcie
grupy zasobów nie oznacza, że nazwa będzie od razu dostępna. W przypadku
osobno autoryzowanego, tymczasowego obszaru roboczego zapoznaj się z procedurą trwałego usuwania **przed** usunięciem
jego grupy zasobów; nigdy nie usuwaj trwale istniejącego/współdzielonego obszaru roboczego, aby ominąć
konflikt nazw.

## Podsumowanie

Masz teraz dwa odrębne rodzaje dowodów: lokalne kontrole schematu/i API oraz,
dopiero po autoryzowanym uruchomieniu, wyniki działającej usługi. Zapisuj je osobno.
Przechowuj razem skrót źródła, skróty pochodnych podziałów, dokładne zasoby/środowiska/identyfikatory zadań,
metrykę, sygnaturę modelu, kształt odpowiedzi i potwierdzenie czyszczenia zasobów.

11 grudnia 2026 r. zakończono w izolowanym klasycznym środowisku Azure ML rejestrację danych,
wszystkie trzy ograniczone próby AutoML, rejestrację modelu i weryfikację pięciu
pobranych plików modelu. Jawny adapter oceniania wdrożono w DS2_v2
instancji z rozpoznanym środowiskiem Microsoftu i uzyskano 60
wartościowych predykcji przez uwierzytelniony punkt końcowy HTTPS.

Dokładność na zbiorze testowym wyniosła **70%**, w porównaniu z **68.3%** klasą większościową
jako punktem odniesienia. Czułość dla klasy zgonów wyniosła zaledwie **36.8%**; czułość dla klasy bez zgonu wyniosła
**85.4%**. AUC walidacji krzyżowej podczas treningu wynoszące **0.7738** to inna metryka
obliczona dla innych wierszy. Wyniki uzyskane na tak małej kohorcie nie stanowią walidacji klinicznej.

Pierwsze sprawdzenie nieprawidłowego żądania ujawniło błąd analizowania błędów przez SDK, ponieważ
adapter zwrócił ciąg znaków z błędem zamiast obiektu zawierającego kod i
komunikat. Po tej poprawce ograniczony test na żywo zweryfikował zarówno wywołanie SDK,
jak i bezpośrednie uwierzytelnione żądanie HTTPS. Każda z metod zwróciła te same 60 predykcji
dla prawidłowych danych wejściowych. Żądania z brakującą kolumną i zbyt dużą liczbą całkowitą zwróciły
błąd o strukturze `InvalidRequest` W tym przypadku
kod 424 oznacza, że model odrzucił dane wejściowe; są to oczekiwane testy odrzucenia,
a nie poprawne predykcje ani błędy uwierzytelniania.

W teście uzupełniającym użyto zweryfikowanego modelu i dokładnie tego samego, wcześniej utworzonego środowiska, bez
ponownego trenowania, a skrót kodu źródłowego oceniania był zgodny z opublikowanym adapterem. Punkt końcowy
i dedykowany obszar roboczy usunięto, a brak grupy zasobów potwierdzono niezależnie. Błędy uruchamiania kontenera
i limity przydziału zasobów do obsługi pozostają rzeczywistymi wcześniejszymi błędami,
a nie oczekiwanymi testami negatywnymi.

W osobnym, pełnym przejściu w przeglądarce utworzono następnie wersjonowany zasób treningowy,
ukończono ograniczone zadanie przesłane ze Studio i sprawdzono jego metryki,
macierz pomyłek, pięć plików MLflow i metadane środowiska wykonawczego. Zwycięski
VotingEnsemble zarejestrowano przez Studio. Jego AUC walidacji krzyżowej wyniosło
**0.7644**; nie myl tego przebiegu z modelem wytrenowanym przez SDK, który oceniono powyżej.
Zobacz [instruktaż w lekcji 18](../18-Low-Code/README.md#putting-it-together)
aby poznać konfigurację interfejsu i interpretację wyników.

Zaawansowany kreator punktu końcowego udostępniał uwierzytelnianie Entra i niestandardowe ocenianie,
ale selektor środowisk wyselekcjonowanych nie wyświetlał rozpoznanej wersji modelu.
Wersjonowana strona rejestru pozostała dostępna. Zatwierdzony wariant awaryjny wykorzystujący SDK
wdrożył dokładnie to środowisko i niezmieniony adapter wraz z modelem zarejestrowanym przez
Studio. Wywołanie SDK i uwierzytelnione żądanie HTTPS ponownie zwróciły
60 zgodnych predykcji, a oba przypadki nieprawidłowych danych wejściowych zwróciły HTTP 424 ze
statusem modelu 400 i `InvalidRequest`.

W przypadku tego modelu wytrenowanego przez Studio dokładność na zbiorze testowym wyniosła **71.67%** wobec
tego samego **68.33%** punktu odniesienia. Czułość dla klasy zgonów wyniosła **26.32%** a czułość dla klasy bez zgonu
wyniosła **92.68%**. Wyższa dokładność nie oznaczała lepszego rozpoznawania
klasy zgonów. Te wyniki dotyczą osobnego przebiegu VotingEnsemble,
a nie wcześniejszego modelu RandomForest wytrenowanego przez SDK. Nie obliczono AUC na zbiorze testowym na podstawie
zebranych etykiet klas.

Natywna karta **Test** w Studio pojawiła się po zakończeniu wdrażania. Jej
ręcznie uruchomione żądanie z jednym wierszem wyświetliło komunikat **Nie udało się przetestować modelu: błąd sieci**,
mimo że to samo żądanie powiodło się przez uwierzytelnione HTTPS. Wnioskowanie w przeglądarce
nie zostało więc zweryfikowane; powodzenie usługi nie usuwa błędu interfejsu.
Nie przełączaj po cichu środowiska wykonawczego, nie wyłączaj uwierzytelniania ani nie osłabiaj
zabezpieczeń przeglądarki. Zachowuj potwierdzenia ograniczonego czyszczenia zasobów dla każdego przebiegu; końcowe
koszty w chmurze nie zostały jeszcze zweryfikowane.

## Czas na ćwiczenia

Wykonaj [zadanie](assignment.md). Jeśli nie masz dostępu do Azure, prześlij lokalne
kontrole i sprawdzoną specyfikację zadania, wyraźnie oznaczając zablokowane kroki na żywo.
To wartościowe dowody, ale nie podstawa do twierdzenia, że wdrożono model.

Porównaj swoje wyjaśnienie klasyfikacji i oceny z lekcjami Microsoftu
[ML for Beginners dotyczących klasyfikacji](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Ten dodatkowy materiał o klasycznym uczeniu maszynowym nie zastępuje platformy Azure ML.

Jeśli później zechcesz tworzyć aplikacje generatywnej AI, kurs Microsoftu
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
to osobna, opcjonalna ścieżka nauki. Jej modele i przepływy pracy związane z aplikacjami
nie zastępują eksperymentu z klasycznym Azure ML SDK v2 omawianego w tej lekcji.

## Omówienie rozwiązania

Referencyjny [notatnik](solution/notebook.ipynb) rozdziela przygotowanie, trenowanie,
wybór/rejestrację, wdrażanie i czyszczenie zasobów. Przed włączeniem każdego etapu przeczytaj objaśnienie w komórce.
Pomocnik jest współdzielony z notatnikiem z instrukcjami, więc
ich schemat ładunku i bezpieczne ustawienia zadania nie mogą się niezależnie rozjechać.

Oczekiwane wyniki lokalne to 239/wierszy treningowych i 60/wierszy testowych, bez kolumn docelowych/w uzupełniających żądaniach
oraz pomyślne testy offline. Zwycięskie modele, metryki i etykiety predykcji na żywo
zależą od przebiegu; należy zgłaszać błędy i brak dostępnego limitu zasobów.

## Sprawdzenie wiedzy

1. Dlaczego wykluczenie `time` ogranicza wyciek informacji w czasie predykcji, ale nie dowodzi ważności klinicznej?
2. Jakie koszty mogą pozostać po przejściu klastra treningowego z minimalną liczbą węzłów równą zero w stan bezczynności?

## Podsumowanie rozdziału

Powiązano kontrakt danych z ograniczonym, wersjonowanym przepływem pracy AutoML i określono,
gdzie kończą się lokalne dowody. W następnej lekcji, 20, omówimy, jak kwestionować dowody
w zastosowaniach rzeczywistych.

[Test po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Źródła i przegląd wersji

Przegląd z 11 grudnia 2026 r.:

- [Historia wydań Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) oraz [historia wydań Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): aktualne stabilne przypięte wersje klienta powyżej; niewydane wersje nie są przeznaczone do instalacji.
- [Wydania PyYAML](https://github.com/yaml/pyyaml/releases): przypięty parser odczytuje wyeksportowane metadane modelu za pomocą `safe_load`; profil nie jest pełnym plikiem blokady zależności.
- [Konfigurowanie AutoML za pomocą SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, klasyfikacja i limity.
- [Oficjalny przykład AutoML dla danych tabelarycznych](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): zadania podrzędne i wygenerowane artefakty; jego zestaw danych różni się od naszego.
- [Przewodnik MLflow dotyczący zarządzanych punktów końcowych](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): zarejestrowane modele, ocenianie bez kodu i jawne ocenianie niestandardowe oraz `input_data`.
- [Uwierzytelnianie punktu końcowego](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) i [uprawnienia obszaru roboczego](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Informacja o pomocy technicznej dla SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): pomoc techniczna zakończyła się 30 czerwca 2026 r.; nie oznacza to, że każde istniejące zadanie v1 przestało działać.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->