# Praca z danymi: nierelacyjnymil Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Praca z danymi NoSQL – _Szkic: [@nitya](https://twitter.com/nitya)_ |

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Dane nie ograniczają się do relacyjnych baz danych. Ta lekcja skupia się na danych nierelacyjnych i omawia podstawy arkuszy kalkulacyjnych oraz NoSQL.

## Cele nauki i wymagania wstępne

Rozwiń wiedzę z lekcji 05, porównując skoroszyty tabelaryczne z dokumentami JSON, obliczając zysk za pomocą odwołań do komórek i filtrując pola dokumentów. Do ćwiczenia z arkuszem kalkulacyjnym potrzebny jest Excel lub LibreOffice Calc. Opcjonalne ćwiczenie z lokalnym Cosmos DB ma opisane poniżej wymagania zależne od platformy i nie wymaga subskrypcji Azure.

## Arkusze kalkulacyjne

Arkusze kalkulacyjne to znany sposób przechowywania i przeglądania danych bez konieczności wcześniejszego konfigurowania bazy danych. W tej lekcji poznasz ich podstawowe elementy, formuły i funkcje. Przykłady wykorzystują Microsoft Excel; inne aplikacje arkuszy kalkulacyjnych często oferują podobne funkcje pod innymi nazwami.

![Pusty skoroszyt programu Microsoft Excel z dwoma arkuszami](../../../../translated_images/pl/parts-of-spreadsheet.120711c82aa18a45.webp)

Arkusz kalkulacyjny to plik dostępny w systemie plików komputera, urządzenia lub w chmurowym systemie plików. Oprogramowanie może działać w przeglądarce albo być aplikacją instalowaną na komputerze lub pobieraną jako aplikacja. W programie Excel te pliki są również nazywane **skoroszytami** i tego określenia będziemy używać w dalszej części tej lekcji.

Skoroszyt zawiera co najmniej jeden **arkusz**, oznaczony kartą. Arkusz zawiera **komórki**, przechowujące wartości lub formuły. Komórka znajduje się na przecięciu wiersza i kolumny: kolumny są oznaczone literami, a wiersze — numerami. Na przykład `B3` to komórka w kolumnie B, wierszu 3. Komórki nagłówków opisują znaczenie wartości w wierszu lub kolumnie.

Aby przećwiczyć te zagadnienia, skorzystamy z dołączonego przykładu inwentarza, pierwotnie udostępnionego w ramach [Szablonów Microsoft](https://templates.office.com/).

### Zarządzanie inwentarzem 

Plik arkusza kalkulacyjnego o nazwie „InventoryExample” to sformatowany arkusz z pozycjami inwentarza. Zawiera trzy arkusze, których karty noszą nazwy „Inventory List”, „Inventory Pick List” i „Bin Lookup”. Wiersz 4 arkusza Inventory List to nagłówek opisujący znaczenie każdej komórki w kolumnie nagłówka.

Otwórz kopię pliku `InventoryExample.xltm` w programie Excel z **wyłączonymi makrami**. Ćwiczenie z odczytywania formuł nie wymaga VBA. W LibreOffice Calc sprawdź formuły, ale pamiętaj, że formatowanie może się nieco różnić; samo wczytanie pliku ani wyświetlenie zapisanej wartości nie potwierdza ponownego przeliczenia.

![Zaznaczona formuła z przykładowej listy inwentarza w programie Microsoft Excel](../../../../translated_images/pl/formula-excel.ad1068c220892f5e.webp)

Zdarza się, że wartość komórki zależy od wartości innych komórek. Arkusz Inventory List śledzi koszt każdej pozycji w inwentarzu, ale co zrobić, jeśli chcemy poznać wartość całego inwentarza? [**Formuły**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) wykonują działania na danych w komórkach i służą w tym przykładzie do obliczania wartości inwentarza. W tym arkuszu formuła w kolumnie Inventory Value oblicza wartość każdej pozycji, mnożąc ilość pod nagłówkiem QTY przez koszt z komórek pod nagłówkiem COST. Dwukrotne kliknięcie lub zaznaczenie komórki wyświetli formułę. Zauważysz, że formuły zaczynają się od znaku równości, po którym następuje obliczenie lub działanie. 

![Zaznaczona funkcja z przykładowej listy inwentarza w programie Microsoft Excel](../../../../translated_images/pl/function-excel.be2ae4feddc10ca0.webp)

Aby zsumować kolumnę Inventory Value, użyj funkcji [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funkcja to nazwana operacja obliczeniowa; jej **argumenty** to wartości lub zakresy komórek, z których korzysta. Na przykład `=SUM(D5:D10)` sumuje wartości w komórkach od D5 do D10. W przykładzie inwentarza sprawdź formułę w komórce `B3` aby zobaczyć, które komórki z wartościami inwentarza składają się na sumę.

## NoSQL

NoSQL to ogólne określenie różnych sposobów przechowywania danych nierelacyjnych. Można je rozumieć jako „nie-SQL”, „nierelacyjne” lub „nie tylko SQL”. Tego typu systemy baz danych można podzielić na 4 rodzaje.

![Graficzne przedstawienie magazynu danych typu klucz-wartość: cztery unikatowe klucze liczbowe powiązane z różnymi wartościami](../../../../translated_images/pl/kv-db.e8f2b75686bbdfcb.webp)
> Źródło: [blog Michała Białeckiego](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Klucz-wartość](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Bazy danych tego typu łączą unikatowe klucze, czyli niepowtarzalne identyfikatory, z wartościami. Pary te są przechowywane za pomocą [tablicy mieszającej](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) z odpowiednią funkcją skrótu.


![Graficzne przedstawienie grafowej składnicy danych, pokazujące relacje między ludźmi, ich zainteresowaniami i lokalizacjami](../../../../translated_images/pl/graph-db.d13629152f79a9da.webp)
> Źródło: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafowe](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) bazy danych opisują relacje w danych i są reprezentowane jako zbiór węzłów i krawędzi. Węzeł reprezentuje jednostkę — coś, co istnieje w rzeczywistym świecie, na przykład studenta lub wyciąg bankowy. Krawędzie przedstawiają relację między dwiema jednostkami. Każdy węzeł i każda krawędź mają właściwości dostarczające dodatkowych informacji o węzłach i krawędziach.

![Graficzne przedstawienie kolumnowej składnicy danych: baza klientów z dwiema rodzinami kolumn o nazwach Identity i Contact Info](../../../../translated_images/pl/columnar-db.ffcfe73c3e9063a8.webp)

[Kolumnowe](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) składnice danych organizują dane w kolumny i wiersze, podobnie jak relacyjna struktura danych, ale każda kolumna jest podzielona na grupy zwane rodzinami kolumn. Wszystkie dane w ramach jednej kolumny są ze sobą powiązane i można je pobierać oraz modyfikować jako jedną całość. 


### Składnice danych dokumentowych w usłudze Azure Cosmos DB 

[Dokumentowe](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) składnice danych opierają się na koncepcji magazynu danych klucz-wartość i składają się z szeregu pól oraz obiektów. W tej sekcji omówimy bazy danych dokumentów za pomocą emulatora Cosmos DB. 

Azure Cosmos DB for NoSQL przechowuje dokumenty JSON i obsługuje język zapytań podobny do SQL. `SELECT` i `WHERE` będzie znajomy z [poprzedniej lekcji](../05-relational-databases/README.md), ale nie jest to ten sam dialekt SQL ani ten sam model relacyjny. Na przykład złączenia w Cosmos DB działają w obrębie elementu, a nie między kontenerami, jak złączenia relacyjne między tabelami. Do ćwiczenia importowania dokumentów i wykonywania zapytań użyjemy lokalnego emulatora Cosmos DB.

Dokument to zbiór pól i wartości obiektów, w którym pola opisują, co reprezentuje dana wartość obiektu. Poniżej znajduje się przykład dokumentu.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Interesujące nas pola w tym dokumencie to: `firstname`, `id`oraz `age`. Pozostałe pola z podkreśleniami zostały wygenerowane przez Cosmos DB.

#### Przeglądanie danych za pomocą emulatora Cosmos DB

Użyj lokalnie emulatora **Azure Cosmos DB for NoSQL** , a nie płatnego konta Azure. Oficjalny [przewodnik konfiguracji](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) zawiera instalator dla systemu Windows (64-bitowy Windows 10/11 lub Windows Server 2019, uprawnienia administratora do instalacji, co najmniej 2 GB pamięci RAM i 10 GB miejsca na dysku). Postępuj zgodnie z tym przewodnikiem, aby uruchomić emulator i otworzyć lokalny Eksplorator danych. Instaluj go tylko na komputerze, na którym masz uprawnienia do modyfikowania certyfikatów i reguł zapory.

Użytkownicy systemu Linux/i macOS powinni zapoznać się z [wariantami emulatora i ich ograniczeniami](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) oraz z [dokumentacją emulatora dla systemu Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), zamiast zakładać, że instrukcje dla systemu Windows będą działać bez zmian. Warianty różnią się obsługą platform i funkcji. Postępuj zgodnie ze wskazówkami dotyczącymi importowania certyfikatów; nie wyłączaj weryfikacji TLS. Te instrukcje źródłowe sprawdzono w grudniu 2026 r.; podczas aktualizacji nie testowano interfejsu emulatora.

Emulator otwiera okno przeglądarki, w którym widok Eksploratora pozwala przeglądać dokumenty.

![Widok Eksploratora emulatora Cosmos DB](../../../../translated_images/pl/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Utwórz lokalną bazę danych o nazwie `SampleDB` i kontener o nazwie `Persons` z kluczem partycji `/id`. Kontener przechowuje dokumenty. Aby wyniki były powtarzalne, użyj sześciu rekordów z `PersonsData.json`, **a nie** zestawu danych „Start with Sample”, którego zawartość zależy od wersji. Za pomocą **opcji New Item**, wklejaj po jednym obiekcie i dodaj unikatowy ciąg znaków `id` (`"person-1"` do `"person-6"`), a następnie zapisz. Nie wklejaj zewnętrznej tablicy JSON jako jednego elementu. Jeśli korzystasz z interfejsu do zbiorczego przesyłania, sprawdź, czy importuje sześć osobnych dokumentów i generuje lub zachowuje unikatowe identyfikatory będące ciągami znaków.

![Przeglądanie przykładowych danych w emulatorze Cosmos DB](../../../../translated_images/pl/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Wykonywanie zapytań dotyczących danych dokumentów za pomocą emulatora Cosmos DB

Możemy również wykonać zapytanie dotyczące przykładowych danych, klikając nowy przycisk SQL Query, (drugi przycisk od lewej).

`SELECT * FROM c` który zwraca wszystkie dokumenty w kontenerze. Dodajmy klauzulę WHERE i znajdźmy wszystkie osoby poniżej 40. roku życia.

`SELECT * FROM c where c.age < 40`

 ![Wykonywanie zapytania SELECT na przykładowych danych w emulatorze Cosmos DB w celu znalezienia dokumentów, których wartość pola age jest mniejsza niż 40](../../../../translated_images/pl/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

W przypadku sześciu dołączonych rekordów osób zapytanie zwraca **cztery** dokumenty: Christophe, Prema, Arthur i Zoe. Starszy zrzut ekranu przedstawia inny zestaw danych; wyniki powinny odpowiadać dołączonym rekordom.

#### JSON i dokumenty

JSON reprezentuje obiekty, tablice i wartości proste. Plik `PersonsData.json` zawiera sześć użytych powyżej obiektów. Przed importem sprawdź unikatowe identyfikatory będące ciągami znaków oraz klucz partycji; odpowiedź JSON nie jest automatycznie prawidłowym elementem bazy danych.

Odpowiedź JSON interfejsu API może wymagać przygotowania, zanim stanie się elementem bazy danych: sprawdź jej strukturę, identyfikator, klucz partycji i zarezerwowane pola. Poniższy historyczny przykład przedstawia tweeta pobranego z konta Microsoft na Twitterze i zapisanego jako dokument.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Interesujące nas pola w tym dokumencie to: `created_at`, `id`oraz `text`.

To **historyczny zrzut danych z Twittera z 2021 r.**, a nie instrukcja korzystania z obecnego interfejsu API X/Twittera. Konto API nie jest potrzebne. Importując dostarczone obiekty tweetów, zachowaj ich ciąg znaków `id`, `text` oraz `created_at`; pomiń generowane przez Cosmos `_rid`, `_self`, `_etag`, `_attachments` i `_ts` pola. Emulator generuje własne metadane.

## 🚀 Wyzwanie


Użyj dziesięciu historycznych rekordów z pliku `TwitterData.json` w osobnym kontenerze:

1. Utwórz osobną kopię roboczą pliku JSON. W każdym obiekcie zachowaj `id`, `text` oraz `created_at`; usuń wymienione powyżej pola generowane przez Cosmos.
1. Wybierz **New Container**, wybierz istniejącą `SampleDB` bazę danych i nadaj kontenerowi nazwę `Tweets`.
1. Ustaw klucz partycji na `/id`. Upewnij się, że korzystasz z **lokalnego emulatora**, , a nie płatnego konta Azure.
1. Otwórz `Tweets` i użyj opcji **Upload Item** aby zaimportować oczyszczoną kopię. Jeśli w Twoim wariancie emulatora nie ma funkcji zbiorczego przesyłania, użyj opcji **New Item** dla każdego obiektu.
1. Uruchom `SELECT * FROM c` i sprawdź, czy jest **dziesięć osobnych elementów**, , z których każdy ma pierwotny unikatowy ciąg znaków `id`. Nie zapisuj zewnętrznej tablicy jako jednego elementu.

Spróbuj uruchomić kilka zapytań SELECT, aby znaleźć dokumenty, których pole text zawiera Microsoft. Wskazówka: spróbuj użyć słowa kluczowego [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Przykładowe zapytanie: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Zwróć uwagę na wielkość liter w podanym przykładzie: sześć z dziesięciu dostarczonych obiektów tweetów zawiera `Microsoft`. Jeśli emulator jest niedostępny, nadal możesz przejrzeć plik JSON i zastosować równoważny filtr w Pythonie (`'Microsoft' in item['text']`) aby zrozumieć dane, ale to **nie potwierdza** wykonania zapytania w Cosmos.

### Opcjonalna walidacja w działającym środowisku

Pomocniczy skrypt opiekuna repozytorium [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) wykonuje te importy i zapytania wobec już działającego punktu końcowego **NoSQL** . W trybie emulatora tworzy unikatowo nazwaną bazę danych do walidacji, sprawdza `/id` klucze partycji i pełny cykl przesyłania dokumentów, a następnie usuwa tylko tę bazę danych. Sprawdza też, czy odrzucany jest zduplikowany element z odpowiedzią HTTP 409 oraz nieprawidłowe zapytanie z odpowiedzią HTTP 400. Nie instaluje emulatora, nie tworzy konta Azure ani nie weryfikuje interfejsu Eksploratora danych.

W katalogu głównym repozytorium zainstaluj opcjonalne zależności w odizolowanym środowisku:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Przed uruchomieniem przekaż `COSMOS_KEY` poufnie przez środowisko i ustaw `COSMOS_ENDPOINT` na punkt końcowy HTTPS emulatora (domyślnie jest to `https://localhost:8081/`). Postępuj zgodnie z oficjalnymi instrukcjami importowania certyfikatu; `COSMOS_CA_BUNDLE` może wskazywać zaufany pakiet certyfikatów PEM. Nigdy nie wyłączaj weryfikacji TLS ani nie zatwierdzaj kluczy w repozytorium. Oczekiwane liczby to **6 osób, 4 osoby poniżej 40 lat, 10 tweetów i 6 wyników dopasowania „Microsoft” z uwzględnieniem wielkości liter**. Brakujące zależności lub konfiguracja oznaczają zablokowane sprawdzenie, a nie zaliczenie.

Testowanie w chmurze to odrębna, wyraźnie autoryzowana ścieżka dla opiekunów i wykorzystuje **uwierzytelnianie Microsoft Entra bez klucza**, a nie `COSMOS_KEY`dedykowane `dsbeg-validate-*` konto NoSQL, `dsbeg-validation-*` bazę danych i puste `Persons`/`Tweets` kontenery z kluczem partycji `/id` za pośrednictwem interfejsów API zarządzania platformy Azure. Uprawnienia Entra do płaszczyzny danych nie zastępują uprawnień do zarządzania potrzebnych do tworzenia baz danych i kontenerów. Skorzystaj ze wskazówek dotyczących [natywnej roli płaszczyzny danych usługi Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), ograniczając wbudowaną rolę Współautora danych do tej dedykowanej bazy danych.

Po potwierdzeniu tożsamości zalogowanej w interfejsie CLI i subskrypcji podaj prywatnie punkt końcowy i uruchom:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

dedykowanej grupy zasobów konta/w ramach ścieżki `finally` czyszczenia oraz niezależnie sprawdzić, czy zasoby nie istnieją, nawet jeśli walidacja zakończy się niepowodzeniem. Pomyślny raport interfejsu API nie potwierdza, że czyszczenie zostało wykonane. Nigdy nie przyznawaj uprawnień obejmujących całą subskrypcję na potrzeby tej kontroli.

Testowanie w chmurze może wiązać się z opłatami, a jego wynik nie dowodzi, że lokalny emulator lub jego interfejs użytkownika działa poprawnie. Zwykłe żądania ściągnięcia nie mogą tworzyć zasobów w chmurze ani otrzymywać poświadczeń platformy Azure. Mogą uruchamiać testy izolacji i testy oparte na wbudowanym module `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Powtórka i samodzielna nauka

- W tym arkuszu dodano dodatkowe opcje formatowania i funkcje, których ta lekcja nie omawia. Firma Microsoft udostępnia [obszerną bibliotekę dokumentacji i filmów](https://support.microsoft.com/excel) dotyczących programu Excel, jeśli chcesz dowiedzieć się więcej.

- Ta dokumentacja architektury opisuje cechy różnych typów danych nierelacyjnych: [Dane nierelacyjne i NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB to oparta na chmurze nierelacyjna baza danych, która może również przechowywać różne typy NoSQL omówione w tej lekcji. Więcej informacji o tych typach znajdziesz w tym [module Microsoft Learn dotyczącym Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Zadanie

[Zyski ze sprzedaży napojów gazowanych](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->