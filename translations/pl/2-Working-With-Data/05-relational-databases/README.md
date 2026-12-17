# Praca z danymi: relacyjne bazy dantabases

|![ Sketchnote bych [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Praca z danymi: relacyjne bazy danych – _Ilustracja autorstwa [@nitya](https://twitter.com/nitya)_ |

Prawdopodobnie w przeszłości używałeś arkusza kalkulacyjnego do przechowywania informacji. Miał on zestaw wierszy i kolumn, gdzie wiersze zawierały informacje (lub dane), a kolumny opisywały informacje (czasami nazywane metadanymi). Relacyjna baza danych opiera się na tej podstawowej zasadzie kolumn i wierszy w tabelach, umożliwiając przechowywanie informacji w wielu tabelach. Pozwala to pracować z bardziej złożonymi danymi, unikać duplikowania i elastycznie analizować dane. Przyjrzyjmy się pojęciom związanym z relacyjnymi bazami danych.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Wszystko zaczyna się od tabel

Podstawowym elementem relacyjnej bazy danych są tabele. Podobnie jak arkusz kalkulacyjny, tabela składa się z kolumn i wierszy. Wiersz zawiera dane lub informacje, na których chcemy pracować, takie jak nazwa miasta lub ilość opadów. Kolumny opisują przechowywane dane.

Zacznijmy od utworzenia tabeli do przechowywania informacji o miastach. Możemy zacząć od ich nazw i krajów. Można je zapisać w tabeli w następujący sposób:

| Miasto     | Kraj       |
| -------- | ------------- |
| Tokio    | Japonia         |
| Atlanta  | Stany Zjednoczone |
| Auckland | Nowa Zelandia   |

Zwróć uwagę, że nazwy kolumn **Miasto** i **Kraj** opisują przechowywane dane, a każdy wiersz zawiera informacje o jednym mieście.

## Wady podejścia opartego na jednej tabeli

Prawdopodobnie powyższa tabela wydaje Ci się dość znajoma. Dodajmy do naszej rozwijającej się bazy danych kolejne informacje – roczne opady (w milimetrach). Skupimy się na latach 2018, 2019 i 2020. Gdybyśmy dodali te dane dla Tokio, mogłoby to wyglądać tak:

| Miasto  | Kraj | Rok | Wartość |
| ----- | ------- | ---- | ------ |
| Tokio | Japonia   | 2020 | 1690   |
| Tokio | Japonia   | 2019 | 1874   |
| Tokio | Japonia   | 2018 | 1445   |

Co zauważasz w naszej tabeli? Możesz zauważyć, że wciąż powtarzamy nazwę miasta i kraju. Zajmuje to sporo miejsca, a przechowywanie wielu kopii jest w dużej mierze niepotrzebne. W końcu interesuje nas tylko jedna nazwa Tokio.

Dobrze, spróbujmy inaczej. Dodajmy nową kolumnę dla każdego roku:

| Miasto     | Kraj       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japonia         | 1445 | 1874 | 1690 |
| Atlanta  | Stany Zjednoczone | 1779 | 1111 | 1683 |
| Auckland | Nowa Zelandia   | 1386 | 942  | 1176 |

To pozwala uniknąć powielania wierszy, ale powoduje kilka innych problemów. Za każdym razem, gdy pojawi się nowy rok, musielibyśmy zmieniać strukturę tabeli. Ponadto, gdy nasze dane będą się rozrastać, przechowywanie lat w kolumnach utrudni pobieranie i obliczanie wartości.

Dlatego potrzebujemy wielu tabel i relacji. Rozdzielenie danych pozwala uniknąć duplikatów i zapewnia większą elastyczność w pracy z danymi.

## Pojęcie relacji

Wróćmy do naszych danych i zastanówmy się, jak je podzielić. Wiemy, że chcemy przechowywać nazwy miast i krajów, więc najlepiej umieścić je w jednej tabeli.

| Miasto     | Kraj       |
| -------- | ------------- |
| Tokio    | Japonia         |
| Atlanta  | Stany Zjednoczone |
| Auckland | Nowa Zelandia   |

Zanim jednak utworzymy następną tabelę, musimy ustalić, jak odwoływać się do poszczególnych miast. Potrzebujemy pewnego rodzaju identyfikatora, ID lub (w terminologii baz danych) klucza głównego. Klucz główny to wartość służąca do identyfikacji konkretnego wiersza w tabeli. Choć można by oprzeć go na samej wartości (na przykład użyć nazwy miasta), prawie zawsze powinien być liczbą lub innym identyfikatorem. Nie chcemy, aby identyfikator kiedykolwiek się zmienił, ponieważ zerwałoby to relację. W większości przypadków klucz główny, czyli ID, jest generowany automatycznie jako liczba.

> ✅ Klucz główny jest często określany skrótem PK

### cities

| city_id | Miasto     | Kraj       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japonia         |
| 2       | Atlanta  | Stany Zjednoczone |
| 3       | Auckland | Nowa Zelandia   |

> ✅ W tych tabelach każda wartość `city_id` jest kluczem głównym: musi być unikatowa i nie może mieć wartości null. Indeks pandas DataFrame, przedstawiony później, nie jest automatycznie kluczem głównym; pandas dopuszcza powtarzające się etykiety indeksu, chyba że zostaną sprawdzone lub ograniczone.

Po utworzeniu tabeli miast zapiszmy dane o opadach. Zamiast powtarzać pełny opis każdego miasta, możemy odwołać się do jego ID. Tutaj każdy rekord dotyczący opadów otrzymuje `rainfall_id` klucz główny. Klucz główny może też składać się z kilku kolumn: w przypadku jednego rocznego pomiaru dla każdego miasta `(city_id, year)` unikatową kombinację.

### rainfall

| rainfall_id | city_id | Rok | Wartość |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Zwróć uwagę na **city_id** kolumnę w nowo utworzonej tabeli **rainfall** . Ta kolumna zawiera wartości odwołujące się do ID w tabeli **cities** . W terminologii relacyjnych baz danych nazywa się ją **kluczem obcym**; to klucz główny z innej tabeli. Możesz po prostu traktować go jako odwołanie lub wskaźnik. **city_id** 1 odwołuje się do Tokio.

> [!NOTE] 
> Klucz obcy jest często określany skrótem FK

## Pobieranie danych

Gdy dane są rozdzielone między dwie tabele, możesz się zastanawiać, jak je pobrać. Jeśli korzystamy z relacyjnej bazy danych, takiej jak MySQL, SQL Server lub Oracle, możemy użyć języka zwanego Structured Query Language, czyli SQL. SQL (czasami wymawiany jak angielskie słowo „sequel”) to standardowy język służący do pobierania i modyfikowania danych w relacyjnej bazie danych.

Aby pobrać dane, używa się polecenia `SELECT`. Zasadniczo **wybierasz** kolumny, które chcesz zobaczyć **z** tabeli, w której się znajdują. Jeśli chcesz wyświetlić tylko nazwy miast, możesz użyć następującego zapytania:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` to miejsce, w którym podajesz kolumny, a `FROM` to miejsce, w którym podajesz tabele.

> [!NOTE] 
> W składni SQL wielkość liter nie ma znaczenia, więc `select` i `SELECT` oznaczają to samo. Jednak w zależności od używanego typu bazy danych nazwy kolumn i tabel mogą rozróżniać wielkość liter. Dlatego najlepiej zawsze traktować wszystkie elementy w programowaniu tak, jakby wielkość liter miała znaczenie. Zgodnie z powszechną konwencją słowa kluczowe w zapytaniach SQL zapisuje się wielkimi literami.

Powyższe zapytanie wyświetli wszystkie miasta. Załóżmy, że chcemy wyświetlić tylko miasta w Nowej Zelandii. Potrzebujemy pewnego rodzaju filtra. Słowem kluczowym SQL służącym do tego jest `WHERE`, czyli „gdzie coś jest prawdą”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Cele nauki i wymagania wstępne

Korzystając z przedstawionych wyżej tabel, będziesz wybierać kolumny, filtrować wiersze i łączyć rekordy za pomocą kluczy. Do lektury nie potrzebujesz konta ani serwera bazy danych. Do zadania użyj dołączonego pliku SQLite oraz lokalnego klienta SQLite; przykładowe zapytania objaśniają oczekiwane liczby rekordów i te, które nie mają dopasowania.

## Łączenie danych

Do tej pory pobieraliśmy dane z jednej tabeli. Teraz chcemy połączyć dane z tabel **cities** i **rainfall**. Robimy to, *łącząc* je ze sobą. W praktyce utworzymy połączenie między dwiema tabelami i dopasujemy do siebie wartości z kolumn w każdej z nich.

W naszym przykładzie dopasujemy kolumnę **city_id** w tabeli **rainfall** do kolumny **city_id** w tabeli **cities**. Dzięki temu wartość opadów zostanie dopasowana do odpowiedniego miasta. Użyjemy rodzaju połączenia zwanego *wewnętrznym* połączeniem, co oznacza, że wiersze, które nie mają odpowiednika w drugiej tabeli, nie zostaną wyświetlone. W naszym przypadku każde miasto ma dane o opadach, więc zobaczymy wszystkie dane.

Pobierzmy dane o opadach w 2019 roku dla wszystkich naszych miast.

Zrobimy to w kilku krokach. Najpierw połączymy dane, wskazując kolumny tworzące połączenie — **city_id** jak zaznaczono wcześniej.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Zaznaczyliśmy dwie kolumny, które chcemy wyświetlić, oraz wskazaliśmy, że chcemy połączyć tabele na podstawie **city_id**. Teraz możemy dodać instrukcję `WHERE` filtrującą wyniki tak, aby uwzględniały tylko rok 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Podsumowanie

Relacyjne bazy danych opierają się na podziale informacji między wiele tabel, które następnie łączy się w celu ich wyświetlania i analizowania. Zapewnia to dużą elastyczność w wykonywaniu obliczeń i innych operacjach na danych. Poznałeś podstawowe pojęcia dotyczące relacyjnych baz danych oraz sposób łączenia dwóch tabel.

## 🚀 Wyzwanie

W internecie dostępnych jest wiele relacyjnych baz danych. Możesz analizować dane, wykorzystując zdobyte wyżej umiejętności.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Powtórka i samodzielna nauka

Dostępnych jest kilka materiałów na stronie [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) które pozwolą Ci dalej zgłębiać SQL i pojęcia związane z relacyjnymi bazami danych

- [Opisz pojęcia związane z danymi relacyjnymi](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Pierwsze kroki w wykonywaniu zapytań w Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL to odmiana SQL)
- [Materiały dotyczące SQL w Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Zadanie

[Wyświetlanie danych lotniskowych](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->