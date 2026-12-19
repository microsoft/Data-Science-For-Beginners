# Przygotowanie danychion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Przygotowanie danych – _Szkic autorstwa [@nitya](https://twitter.com/nitya)_ |

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Surowe dane mogą zawierać niespójności zależnie od ich źródła, co utrudnia analizę i modelowanie. Innymi słowy, dane te mogą być „brudne” i wymagać oczyszczenia. Ta lekcja omawia techniki czyszczenia i przekształcania danych, które pozwalają radzić sobie z brakującymi, nieprawidłowymi lub niekompletnymi danymi. Tematy poruszane w tej lekcji wykorzystują Python i bibliotekę Pandas i zostaną [zademonstrowane w notatniku](notebook.ipynb) w tym katalogu.

Skorzystaj z głównych wymagań Pythona i uruchom notebook z katalogu tej lekcji. Notebook celowo zgłasza `TypeError` podczas sumowania tablicy zawierającej `None`; przeczytaj wyjaśnienie, a następnie przejdź do następnej komórki. Ta pojedyncza komórka jest oznaczona jako `raises-exception` walidacja o ograniczonym zakresie. Komórki ćwiczeniowe zawierające wyłącznie komentarze oraz końcowe TODO pozostają zadaniem dla ucznia, a nie gotowymi rozwiązaniami.

Jawnie przypisuj uzupełnione kolumny, na przykład `df['age'] = df['age'].fillna(df['age'].median())`. Nie używaj `df['age'].fillna(..., inplace=True)`: modyfikowanie wybranej Series nie zawsze niezawodnie aktualizuje jej obiekt nadrzędny, zwłaszcza przy włączonej funkcji Copy-on-Write w pandas. Uzupełnianie w przód i/wstecz korzysta z `.ffill()` i `.bfill()`; stosuj je tylko wtedy, gdy kolejność wierszy ma znaczenie.

W przypadku niemal identycznych wpisów `.str.strip()` usuwa jedynie białe znaki z początku i końca; `.str.replace(r'\s+', ' ', regex=True).str.strip()` usuwa również wielokrotne białe znaki wewnątrz tekstu. Pasujące nazwy są kandydatami do sprawdzenia, **a nie unikatowymi identyfikatorami osób**. Notebook oznacza kandydatów i zachowuje odrębne identyfikatory oraz rekordy zakupów, zamiast po cichu usuwać osoby.

## Cele nauki i wymagania wstępne

Po lekcji 07 sprawdzisz brakujące wartości, wybierzesz i uzasadnisz strategię czyszczenia oraz odróżnisz zduplikowany rekord od potencjalnie wspólnej nazwy. Główne środowisko Pythona zawiera wymagane biblioteki; konto usługi nie jest potrzebne. Zachowuj oryginalne wartości i objaśniaj każdą transformację, aby ktoś inny mógł zweryfikować Twoje decyzje.

## Dlaczego czyszczenie danych jest ważne

- **Łatwość użycia i ponownego wykorzystania**: Prawidłowo uporządkowane i znormalizowane dane łatwiej wyszukiwać, wykorzystywać i udostępniać innym.

- **Spójność**: Praca w data science często wymaga korzystania z więcej niż jednego zbioru danych, które pochodzą z różnych źródeł i trzeba je połączyć. Ujednolicenie formatu każdego zbioru danych sprawi, że dane pozostaną użyteczne po połączeniu ich w jeden zbiór.

- **Jakość modelu**: Odpowiednie czyszczenie może poprawić jakość modelu, ale nieuzasadnione imputowanie lub usuwanie danych może również wprowadzić obciążenie. Dopasowuj wyuczone etapy przetwarzania wstępnego wyłącznie na danych treningowych i oceniaj ich wpływ, zamiast zakładać, że każdy etap czyszczenia pomaga.

## Typowe cele i strategie czyszczenia

- **Eksploracja zbioru danych**: Eksploracja danych, omawiana w [późniejszej lekcji](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) może pomóc wykryć dane wymagające oczyszczenia. Wizualne obserwowanie wartości w zbiorze danych pozwala wyrobić sobie oczekiwania co do pozostałych danych lub zorientować się, jakie problemy można rozwiązać. Eksploracja może obejmować podstawowe zapytania, wizualizacje i próbkowanie.

-  **Formatowanie**: W zależności od źródła dane mogą być prezentowane w niespójny sposób. Może to utrudniać wyszukiwanie i przedstawianie wartości: są one widoczne w zbiorze danych, ale nie są prawidłowo prezentowane na wizualizacjach ani w wynikach zapytań. Typowe problemy z formatowaniem dotyczą białych znaków, dat i typów danych. Usuwanie problemów z formatowaniem zwykle należy do osób korzystających z danych. Na przykład standardy zapisu dat i liczb mogą się różnić w zależności od kraju. 

- **Duplikaty**: Powtarzające się wiersze mogą wynikać z przypadkowego ponownego importu, prawidłowo powtórzonego zdarzenia albo złączenia jeden-do-wielu. Przed usunięciem czegokolwiek określ, co reprezentuje jeden rekord. Sprawdź identyfikatory i sumy, aby odróżnić zduplikowane rekordy od powtarzających się wartości.

- **Brakujące dane**: Brakujące dane mogą powodować niedokładności oraz słabe lub obciążone wyniki. Czasami można rozwiązać ten problem, ponownie wczytując dane, uzupełniając brakujące wartości za pomocą obliczeń i kodu, na przykład w Pythonie, albo po prostu usuwając daną wartość i powiązane z nią dane. Przyczyn brakujących danych jest wiele, a działania podejmowane w celu uzupełnienia braków mogą zależeć od tego, jak i dlaczego do nich doszło. 

## Eksplorowanie informacji o DataFrame
>
> **Cel nauki:** Po zakończeniu tej części będziesz umieć znajdować ogólne informacje o danych przechowywanych w obiektach DataFrame biblioteki pandas.

Po wczytaniu danych do pandas najprawdopodobniej będą one przechowywane w obiekcie DataFrame(zobacz poprzednią [lekcję](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) zawierającą szczegółowy przegląd). Jeśli jednak DataFrame zawiera 60 000 wierszy i 400 kolumn, od czego w ogóle zacząć, by zorientować się, z czym pracujesz? Na szczęście [pandas](https://pandas.pydata.org/) udostępnia wygodne narzędzia, które pozwalają szybko sprawdzić ogólne informacje o DataFrame, a także wyświetlić kilka pierwszych i ostatnich wierszy.

Aby poznać te funkcje, zaimportujemy bibliotekę scikit-learn dla Pythona i skorzystamy z kultowego zbioru danych: **zbioru danych Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |długość działki kielicha (cm)|szerokość działki kielicha (cm)|długość płatka (cm)|szerokość płatka (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Na początek metoda `info()` służy do wyświetlania podsumowania zawartości `DataFrame`. Przyjrzyjmy się temu zbiorowi danych:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Wiemy z tego, że zbiór danych *Iris* zawiera 150 wpisów w czterech kolumnach i nie ma w nim wartości null. Wszystkie dane są przechowywane jako 64-bitowe liczby zmiennoprzecinkowe.

- **DataFrame.head()**: Następnie, aby sprawdzić rzeczywistą zawartość `DataFrame`, używamy metody `head()` . Zobaczmy, jak wyglądają pierwsze wiersze naszego `iris_df` :

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Z kolei, aby sprawdzić kilka ostatnich wierszy `DataFrame`, używamy metody `tail()` :

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Najważniejszy wniosek:** Nawet samo spojrzenie na metadane DataFrame lub kilka pierwszych i ostatnich wartości pozwala od razu zorientować się w rozmiarze, kształcie i zawartości przetwarzanych danych.

## Praca z brakującymi danymi
>
> **Cel nauki:** Po zakończeniu tej części będziesz wiedzieć, jak zastępować lub usuwać wartości null z obiektów DataFrame.

Wiele zbiorów danych zawiera brakujące wartości. Sposób postępowania z nimi może wpływać zarówno na analizę, jak i na podejmowane na jej podstawie decyzje.

Jednym z poznanych już oznaczeń jest `NaN`, czyli Not a Number (nie jest liczbą). To specjalna wartość zmiennoprzecinkowa, której pandas często używa do oznaczania brakującej obserwacji liczbowej.

Oznaczenie brakującej wartości zależy od dtype: w kolumnach zmiennoprzecinkowych zwykle używa się `NaN`, w kolumnach daty i czasu — `NaT`, a w typach pandas obsługujących wartości null można użyć `pd.NA`. W kolumnach typu object może również występować Pythonowy `None` lub może on zostać przekonwertowany na oznaczenie braku właściwe dla kolumny. Zamiast bezpośrednio porównywać wartości z tymi oznaczeniami, używaj `isna()`/`notna()` i sprawdź dtype przed wyborem operacji.

Przyjrzyj się `NaN` oraz `None` w [notatniku](notebook.ipynb)do tej lekcji. Celowy przykład `TypeError` demonstruje tablicę obiektów NumPy, a nie zachowanie każdej operacji redukcji w pandas.

- **Wykrywanie wartości null**: W bibliotece `pandas`metody `isnull()` i `notnull()` są podstawowymi sposobami wykrywania brakujących danych. Obie zwracają maski wartości logicznych dla danych. Użyjemy `numpy` do `NaN` wartości:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Przyjrzyj się uważnie wynikowi. Zero jest prawidłową liczbą, a nie brakującą wartością. Pusty ciąg znaków `''` jest tu również traktowany jako obecna wartość. Jeśli w źródle pusty ciąg oznacza „nieznane”, zapisz tę konwencję i jawnie przekonwertuj go na oznaczenie brakującej wartości przed analizą.

Teraz odwróćmy podejście i użyjmy tych metod w sposób bliższy praktycznemu zastosowaniu. Maski wartości logicznych można stosować bezpośrednio jako ``Series`` lub jako ``DataFrame`` indeks, co może być przydatne podczas pracy z wybranymi brakującymi (lub obecnymi) wartościami.

> **Najważniejszy wniosek**: Metody `isnull()` i `notnull()` dają podobne wyniki, gdy używa się ich w `DataFrame`s: pokazują wyniki i indeksy tych wyników, co znacznie ułatwi pracę z danymi.

- **Usuwanie wartości null**: pandas może usuwać brakujące wpisy z `Series` albo wiersze i kolumny z `DataFrame`. Sam rozmiar zbioru danych nie uzasadnia usuwania: najpierw zastanów się, dlaczego brakuje wartości i czy ich usunięcie nie obciąży wyników. Aby zobaczyć tę operację, wróć do `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Przed przypisaniem wyniku z powrotem `example1.dropna()` wybiera te same wartości co `example1[example1.notnull()]`. Przypisanie wyniku zastępuje naszą zmienną przefiltrowaną Series; pozostałe etykiety indeksu to nadal 0 i 2.

Ponieważ `DataFrame`są dwuwymiarowe, oferują więcej możliwości usuwania danych.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Czy zauważyłeś, że pandas przekonwertował dwie kolumny na liczby zmiennoprzecinkowe, aby obsłużyć wartości `NaN`?)

Nie można usunąć pojedynczej wartości z `DataFrame`, więc trzeba usuwać całe wiersze lub kolumny. W zależności od wykonywanego zadania możesz chcieć zrobić jedno albo drugie, dlatego pandas udostępnia obie możliwości. Ponieważ w data science kolumny zazwyczaj reprezentują zmienne, a wiersze obserwacje, częściej usuwa się wiersze danych; domyślne ustawienie metody `dropna()` powoduje usunięcie wszystkich wierszy zawierających jakiekolwiek wartości null:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

W razie potrzeby możesz usuwać wartości NA z kolumn. Użyj `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Zwróć uwagę, że może to usunąć wiele danych, które warto byłoby zachować, zwłaszcza w mniejszych zbiorach. A co, jeśli chcesz usuwać tylko wiersze lub kolumny zawierające kilka albo nawet wszystkie wartości null? Te ustawienia określa się w `dropna` za pomocą parametrów `how` i `thresh` .

Domyślnie `how='any'`. Użyj `help(example2.dropna)` , aby sprawdzić dostępne opcje. Ustawienie `how='all'` powoduje usunięcie wyłącznie tych wierszy lub kolumn, których wszystkie wartości są brakujące. Dodajmy do naszego przykładu kolumnę zawierającą wyłącznie brakujące wartości:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parametr `thresh` pozwala precyzyjniej kontrolować działanie: określasz liczbę *niebrakujących* wartości, które musi zawierać wiersz lub kolumna, aby zostać zachowane:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

W tym przypadku usunięto pierwszy i ostatni wiersz, ponieważ zawierają tylko dwie niebrakujące wartości.

- **Wypełnianie wartości null**: W zależności od zbioru danych czasem sensowniejsze może być zastąpienie wartości null prawidłowymi wartościami zamiast ich usuwania. Możesz użyć `isnull` aby zrobić to bezpośrednio, ale może to być żmudne, szczególnie jeśli masz wiele wartości do uzupełnienia. Ponieważ jest to bardzo częste zadanie w nauce o danych, pandas udostępnia `fillna`, która zwraca kopię `Series` lub `DataFrame` z brakującymi wartościami zastąpionymi wybraną wartością. Utwórzmy kolejny przykład `Series` aby zobaczyć, jak działa to w praktyce.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Możesz wypełnić wszystkie puste wpisy jedną wartością, na przykład `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Możesz **uzupełniać w przód** wartości null, czyli używać ostatniej prawidłowej wartości do uzupełnienia wartości null:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Możesz także **uzupełniać wstecz** aby propagować następną prawidłową wartość wstecz i uzupełnić wartość null:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

W przypadku `DataFrame`, możesz określić `axis` wzdłuż którego mają być uzupełniane brakujące wartości. Używając ponownie `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Zauważ, że gdy wcześniejsza wartość nie jest dostępna do uzupełniania w przód, wartość null pozostaje bez zmian.

To mechaniczna demonstracja, a nie zalecenie kopiowania wartości między niezwiązanymi kolumnami. Uzupełnianie brakującej temperatury na podstawie sąsiedniej kolumny z populacją nie miałoby sensu. Uzupełniaj wartości w przód tylko wtedy, gdy uzasadniają to kolejność i znaczenie obserwacji.

> **Najważniejsze informacje:** Istnieje wiele sposobów postępowania z brakującymi wartościami w zbiorach danych. Konkretna zastosowana strategia (ich usuwanie, zastępowanie lub nawet sposób ich zastępowania) powinna wynikać ze specyfiki danych. Im częściej będziesz pracować ze zbiorami danych i wchodzić z nimi w interakcję, tym lepiej nauczysz się radzić sobie z brakującymi wartościami.

## Usuwanie zduplikowanych danych

> **Cel nauki:** Po ukończeniu tej podsekcji powinieneś umieć identyfikować i usuwać zduplikowane wartości z obiektów DataFrame.

Oprócz brakujących danych w rzeczywistych zbiorach danych często napotkasz zduplikowane dane. Na szczęście `pandas` udostępnia prosty sposób wykrywania i usuwania zduplikowanych wpisów.

- **Identyfikowanie duplikatów: `duplicated`**: Możesz łatwo wykryć zduplikowane wartości za pomocą metody `duplicated` w pandas, która zwraca maskę wartości logicznych wskazującą, czy wpis w obiekcie `DataFrame` jest duplikatem wcześniejszego wpisu. Utwórzmy kolejny przykład `DataFrame` aby zobaczyć to w działaniu.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |litery|liczby|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Usuwanie duplikatów: `drop_duplicates`:** zwraca po prostu kopię danych, w której wszystkie `duplicated` wartości są unikatowe `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Zarówno `duplicated` jak i `drop_duplicates` domyślnie uwzględniają wszystkie kolumny, ale możesz określić, aby analizowały tylko podzbiór kolumn w obiekcie `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Najważniejsze informacje:** Przed usunięciem sprawdź zduplikowane rekordy. Powtarzające się transakcje, pomiary lub wspólne nazwiska mogą być prawidłowe. Określ klucz rekordu i sprawdź wpływ na sumy; udokumentuj wszystkie usunięte wiersze.


## 🚀 Wyzwanie

Wszystkie omówione materiały są dostępne jako [notatnik Jupyter](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Ponadto po każdej sekcji znajdują się ćwiczenia — spróbuj je wykonać!

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Powtórka i samodzielna nauka

Istnieje wiele sposobów odkrywania i przygotowywania danych do analizy i modelowania, a czyszczenie danych jest ważnym, praktycznym etapem. Wykonaj poniższe wyzwania z Kaggle, aby poznać techniki, których nie omówiono w tej lekcji.

- [Wyzwanie z czyszczenia danych: analizowanie dat](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Wyzwanie z czyszczenia danych: skalowanie i normalizacja danych](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Zadanie

[Analiza danych z formularza](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->