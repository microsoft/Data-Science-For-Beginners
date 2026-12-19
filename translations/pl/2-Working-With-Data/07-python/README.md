# Praca z danymi: Python i biblioteka Pandas

| ![ Sketchnote autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                Praca z Pythonem - _Sketchnote autorstwa [@nitya](https://twitter.com/nitya)_                   |

[![Intro Video](../../../../translated_images/pl/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Podczas gdy bazy danych oferują bardzo efektywne sposoby przechowywania danych i ich zapytań za pomocą języków zapytań, najbardziej elastycznym sposobem przetwarzania danych jest napisanie własnego programu do manipulacji danymi. W wielu przypadkach wykonanie zapytania do bazy danych jest bardziej efektywne. Jednak w pewnych sytuacjach, gdy potrzebne jest bardziej złożone przetwarzanie danych, nie można tego łatwo zrobić za pomocą SQL.
Przetwarzanie danych można programować w dowolnym języku programowania, ale istnieją pewne języki, które są wyższego poziomu pod względem pracy z danymi. Naukowcy zajmujący się danymi zazwyczaj preferują jeden z następujących języków:

* **[Python](https://www.python.org/)**, język programowania ogólnego przeznaczenia, często uznawany za jeden z najlepszych wyborów dla początkujących ze względu na swoją prostotę. Python ma wiele dodatkowych bibliotek, które mogą pomóc w rozwiązywaniu różnych praktycznych problemów, takich jak wyodrębnianie danych z archiwum ZIP czy konwertowanie obrazu do skali szarości. Oprócz nauki o danych Python jest też często używany do tworzenia stron internetowych. 
* **[R](https://www.r-project.org/)** to język programowania i środowisko przeznaczone do obliczeń statystycznych oraz tworzenia grafiki. Repozytorium pakietów CRAN udostępnia wiele narzędzi do analizy.
* **[Julia](https://julialang.org/)** to język ogólnego przeznaczenia zaprojektowany z myślą o wydajnych obliczeniach numerycznych. Wydajność zależy od implementacji i rodzaju obciążenia, a nie tylko od języka.

W tej lekcji skupimy się na używaniu Pythona do prostego przetwarzania danych. Zakładamy podstawową znajomość języka. Jeśli chcesz głębsze wprowadzenie do Pythona, możesz sięgnąć po jedną z poniższych zasobów:

* [Ucz się Pythona w zabawny sposób z grafiką Turtle i fraktalami](https://github.com/shwars/pycourse) – szybki kurs wprowadzający do programowania w Pythonie na GitHubie
* [Zrób swoje pierwsze kroki z Pythonem](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Ścieżka nauki na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Dane mogą przybierać wiele form. W tej lekcji rozważymy trzy formy danych – **dane tabelaryczne**, **tekst** oraz **obrazy**.

Skupimy się na kilku przykładach przetwarzania danych, zamiast przedstawiać pełny przegląd wszystkich bibliotek powiązanych z tym tematem. Pozwoli to zrozumieć główną ideę i da Ci świadomość, gdzie szukać rozwiązań na swoje problemy, gdy zajdzie taka potrzeba.

> **Najbardziej przydatna rada**. Kiedy potrzebujesz wykonać określoną operację na danych, której nie znasz, spróbuj jej poszukać w internecie. [Stackoverflow](https://stackoverflow.com/) zazwyczaj zawiera wiele przydatnych przykładów kodu w Pythonie dla typowych zadań.



## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Cele nauczania i wymagania wstępne

Wyrównasz obiekty Series według indeksu, przefiltrujesz i pogrupujesz obiekty DataFrames, obsłużysz zliczenia indeksowane czasem i wyodrębnisz proste współwystępowanie terminów. Wymagania wstępne to podstawowa znajomość Pythona oraz wymagania z katalogu głównego. Uruchamiaj notatniki z katalogu tej lekcji; przed próbą użycia opcjonalnych danych zewnętrznych skorzystaj z lokalnych historycznych zestawów/syntetycznych danych wejściowych.

## Dane tabelaryczne i DataFrame'y

Już zetknąłeś się z danymi tabelarycznymi, rozmawiając o relacyjnych bazach danych. Gdy masz dużo danych i są one zawarte w wielu powiązanych tabelach, zdecydowanie warto użyć SQL do ich przetwarzania. Jednak istnieje wiele przypadków, gdy mamy tabelę danych i potrzebujemy uzyskać pewne **zrozumienie** lub **wgląd** w te dane, takie jak rozkład, korelacje między wartościami itd. W nauce o danych często zachodzi potrzeba wykonania transformacji oryginalnych danych, a następnie ich wizualizacji. Oba te kroki można z łatwością wykonać przy użyciu Pythona.

W Pythonie istnieją dwie najważniejsze biblioteki, które pomogą Ci obsługiwać dane tabelaryczne:

* **[Pandas](https://pandas.pydata.org/)** pozwala na manipulację tak zwanymi **DataFrame'ami**, które są analogiczne do tabel relacyjnych. Możesz mieć nazwane kolumny i wykonać różne operacje na wierszach, kolumnach oraz na DataFrame'ach w ogóle.
* **[Numpy](https://numpy.org/)** to biblioteka do pracy z **tensorami**, tzn. wielowymiarowymi **tablicami** danych. Tablica ma wartości tego samego typu i jest prostsza niż DataFrame, ale oferuje więcej operacji matematycznych oraz stwarza mniejsze obciążenie.

Są też inne biblioteki, które warto znać:

* **[Matplotlib](https://matplotlib.org/)** to biblioteka używana do wizualizacji danych i rysowania wykresów
* **[SciPy](https://www.scipy.org/)** to biblioteka z dodatkowymi funkcjami naukowymi. Już mieliśmy z nią do czynienia, rozmawiając o prawdopodobieństwie i statystyce

Oto przykładowy fragment kodu, którego zwykle używasz, aby zaimportować te biblioteki na początku programu w Pythonie:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas opiera się na kilku podstawowych pojęciach.

### Series

**Series** to sekwencja wartości, podobna do listy lub tablicy numpy. Główna różnica polega na tym, że Series posiada także **indeks** i podczas wykonywania operacji na seriach (np. dodawania) indeks jest brany pod uwagę. Indeks może być tak prosty jak liczba całkowita reprezentująca numer wiersza (jest to domyślny indeks przy tworzeniu Series z listy lub tablicy) lub mieć bardziej złożoną strukturę, na przykład przedział datowy.

> **Uwaga**: W notebooku towarzyszącym [`notebook.ipynb`](notebook.ipynb) znajduje się wprowadzający kod dotyczący Pandas. Tutaj przedstawiamy tylko niektóre przykłady, ale zachęcamy do zapoznania się z całym notebookiem.

Rozważmy przykład: chcemy analizować sprzedaż naszego punktu z lodami. Wygenerujmy serię liczb sprzedaży (liczby sprzedanych sztuk każdego dnia) na pewien okres czasu:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Wykres szeregów czasowych](../../../../translated_images/pl/timeseries-1.80de678ab1cf727e.webp)

Załóżmy, że co tydzień organizujemy imprezę dla przyjaciół i zabieramy dodatkowe 10 opakowań lodów. Możemy utworzyć inną serię indeksowaną według tygodnia, by to zobrazować:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Kiedy dodamy dwie serie, otrzymamy całkowitą liczbę:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Wykres szeregów czasowych](../../../../translated_images/pl/timeseries-2.aae51d575c55181c.webp)

> **Uwaga** że `items_sold + additional_items` spowodowałoby `NaN` (*nie jest liczbą*) w datach nieobecnych w `additional_items`. pandas dopasowuje obie serie według etykiet dat. Tutaj `fill_value=0` jest odpowiednie, ponieważ brak wpisu tygodniowego oznacza zero dodatkowych opakowań, a nie nieznaną liczbę sprzedaży.

W przypadku szeregów czasowych możemy także **próbkować ponownie** dane z różnymi interwałami czasowymi. Na przykład, jeśli chcemy obliczyć średnią sprzedaż miesięczną, możemy użyć następującego kodu:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Średnie miesięczne szeregów czasowych](../../../../translated_images/pl/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame to zasadniczo kolekcja Series o tym samym indeksie. Możemy połączyć kilka Series w jeden DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

To stworzy tabelę poziomą taką jak ta:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Możemy też użyć Series jako kolumn i określić nazwy kolumn za pomocą słownika:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

To da nam tabelę taką jak ta:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Uwaga**: tę samą organizację tabeli możemy uzyskać przez transpozycję poprzedniej tabeli, np. pisząc

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Tutaj `.T` oznacza operację transpozycji DataFrame, czyli zamianę wierszy z kolumnami, a `rename` pozwala nam zmienić nazwy kolumn, aby pasowały do poprzedniego przykładu.

Oto kilka najważniejszych operacji, które możemy wykonywać na DataFrame'ach:

**Wybranie kolumny**. Możemy wybrać pojedynczą kolumnę, pisząc `df['A']` — ta operacja zwraca Series. Możemy też wybrać podzbiór kolumn tworząc nowy DataFrame, pisząc `df[['B','A']]` — to zwraca nowy DataFrame.

**Filtrowanie** wierszy według kryteriów. Na przykład, aby pozostawić tylko wiersze, gdzie kolumna `A` jest większa niż 5, można napisać `df[df['A']>5]`.

> **Uwaga**: Filtrowanie działa w ten sposób, że wyrażenie `df['A']<5` zwraca serię wartości logicznych (`True` albo `False`) dla każdego elementu oryginalnej serii `df['A']`. Gdy taka seria logiczna jest używana jako indeks, zwraca podzbiór wierszy DataFrame'a. Dlatego nie można pisać dowolnego wyrażenia logicznego Pythona, np. `df[df['A']>5 and df['A']<7]` jest błędne. Zamiast tego należy użyć specjalnej operacji `&` dla serii logicznych, pisząc `df[(df['A']>5) & (df['A']<7)]` (*nawiasy są tu istotne*).

**Tworzenie nowych kolumn obliczeniowych**. Możemy łatwo tworzyć nowe kolumny oparte na obliczeniach w naszym DataFrame, używając intuicyjnych wyrażeń jak to:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Ten przykład oblicza odchylenie wartości A od jej średniej. Właściwie to tworzymy serię, którą następnie przypisujemy z lewej strony, tworząc kolejną kolumnę. Nie możemy więc używać operacji niekompatybilnych z seriami, na przykład poniższy kod jest błędny:

```python
# Niepoprawny kod -> df['ADescr'] = "Low" jeśli df['A'] < 5 w przeciwnym razie "Hi"
df['LenB'] = len(df['B']) # <- Niepoprawny wynik
``` 

Ten przykład, mimo że jest składniowo poprawny, daje zły wynik, ponieważ przypisuje długość serii `B` do wszystkich wartości w kolumnie, a nie długość poszczególnych elementów, jak zamierzaliśmy.

Jeśli potrzebujemy obliczyć złożone wyrażenia, możemy użyć funkcji `apply`. Ostatni przykład można napisać tak:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# lub
df['LenB'] = df['B'].apply(len)
```

Po tych operacjach otrzymamy następujący DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Wybór wierszy na podstawie indeksów** możemy wykonać przy pomocy `iloc`. Na przykład, aby wybrać pierwsze 5 wierszy z DataFrame:

```python
df.iloc[:5]
```

**Grupowanie** jest często stosowane, aby uzyskać rezultat podobny do *tabel przestawnych* w Excelu. Załóżmy, że chcemy obliczyć średnią kolumny `A` dla każdej wartości `LenB`. Możemy wtedy pogrupować DataFrame po `LenB` i wywołać `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Jeśli potrzebujemy wyliczyć średnią i liczbę elementów w grupie, możemy użyć bardziej zaawansowanej funkcji `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Otrzymamy tabelę:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Pozyskiwanie danych

Widzieliśmy już, jak tworzyć obiekty Series i DataFrame z obiektów Pythona. Dane mogą również pochodzić z pliku CSV. Uruchom poniższe polecenie w katalogu tej lekcji, aby wczytać dołączony zbiór danych dotyczący miodu:

```python
df = pd.read_csv('../../data/honey.csv')
```

Zobaczymy więcej przykładów ładowania danych, w tym pobierania ich z zewnętrznych stron internetowych, w sekcji "Challenge"


### Wyświetlanie i wykresy

Data Scientist często musi eksplorować dane, dlatego ważne jest umiejętność ich wizualizacji. Gdy DataFrame jest duży, wielokrotnie chcemy tylko upewnić się, że robimy wszystko poprawnie, wyświetlając pierwsze kilka wierszy. Można to zrobić, wywołując `df.head()`. Jeśli uruchamiasz to w Jupyter Notebook, zostanie wyświetlony DataFrame w ładnej, tabelarycznej formie.

Widzieliśmy również użycie funkcji `plot` do wizualizacji niektórych kolumn. Choć `plot` jest bardzo użyteczny w wielu zadaniach i obsługuje wiele różnych typów wykresów poprzez parametr `kind=`, zawsze można użyć surowej biblioteki `matplotlib` do wykreślenia czegoś bardziej złożonego. Omówimy wizualizację danych bardziej szczegółowo w oddzielnych lekcjach kursu.

Ta przeglądowa sekcja omawia najważniejsze koncepcje Pandas, jednak biblioteka jest bardzo bogata i nie ma ograniczeń co do tego, co można z nią zrobić! Teraz zastosujmy tę wiedzę do rozwiązania konkretnego problemu.

## 🚀 Wyzwanie 1: Analiza rozprzestrzeniania się COVID

Najpierw zapoznaj się z **historycznymi danymi o zgłoszonych przypadkach COVID-19**, korzystając z dołączonego zrzutu danych Johns Hopkins CSSE obejmującego **22 stycznia–15 czerwca 2020 r.**. To [repozytorium źródłowe](https://github.com/CSSEGISandData/COVID-19) zaprzestało codziennych aktualizacji 10 marca 2023 r. Są to zgłoszone liczby, a nie wszystkie zakażenia ani dane z bieżącego nadzoru epidemiologicznego. Notatnik wyświetla zakres dat i odczytuje lokalny plik z danymi o populacji, dzięki czemu domyślna analiza działa offline.

Ponieważ chcemy pokazać, jak radzić sobie z danymi, zachęcamy do otwarcia [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) i przeczytania go od początku do końca. Możesz także wykonywać komórki i spróbować wyzwań, które zostawiliśmy dla Ciebie na końcu.

![COVID Spread](../../../../translated_images/pl/covidspread.f3d131c4f1d260ab.webp)

> Jeśli nie wiesz, jak uruchomić kod w Jupyter Notebook, zajrzyj do [tego artykułu](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Praca z danymi nieustrukturyzowanymi

Chociaż dane bardzo często występują w formie tabeli, w niektórych przypadkach musimy pracować z mniej ustrukturyzowanymi danymi, na przykład tekstem lub obrazami. W takim przypadku, aby zastosować techniki przetwarzania danych omówione powyżej, musimy jakoś **wydobyć** dane ustrukturyzowane. Oto kilka przykładów:

* Wyodrębnianie słów kluczowych z tekstu i sprawdzanie, jak często się pojawiają
* Wykorzystywanie sieci neuronowych do wyodrębniania informacji o obiektach na obrazie
* Wyodrębnianie wymiarów obrazu lub etykiet obiektów przy jednoczesnym sprawdzaniu uprawnień i niepewności

## 🚀 Wyzwanie 2: Analiza artykułów naukowych o COVID

Ćwicz przetwarzanie tekstu na przykładzie ośmiu **fikcyjnych abstraktów** osadzonych w notatniku. Ten niewielki zestaw danych testowych, objęty licencją repozytorium, sprawia, że domyślne ćwiczenie można powtórzyć bez pobierania dużych plików. Nie jest to rzeczywisty korpus biomedyczny i nie może służyć do formułowania zaleceń dotyczących leczenia.

Opcjonalna ścieżka korzystająca z rzeczywistych danych wykorzystuje historyczny [zbiór danych CORD-19](https://github.com/allenai/cord19). Jego ostatnie wydanie ukazało się **2 czerwca 2022 r.**, z ponad milionem zindeksowanych artykułów według jego opiekunów. Pobierz `metadata.csv` z oficjalnych instrukcji dotyczących wydania lub z serwisu Kaggle (może być wymagana rejestracja), przejrzyj licencje zbioru danych i poszczególnych artykułów oraz ustaw `CORD19_METADATA` na lokalną ścieżkę do pliku CSV. Zapisz adres URL źródła, datę wydania, rozmiar w bajtach i sumę kontrolną SHA-256. Ostatnie kompletne archiwum ma według wykazu rozmiar **18,7 GB**; unikaj pobierania pełnych tekstów wyłącznie w celu uzyskania metadanych. Żadne pobieranie zewnętrzne nie odbywa się automatycznie.

Obie ścieżki wymagają `abstract` oraz `publish_time` kolumn. Brakujące abstrakty są zastępowane pustym tekstem; nieparsowalne daty są zgłaszane i pomijane w analizach uwzględniających daty, ale nie we wszystkich zliczeniach terminów. Notatnik zlicza wzmianki o całych słowach i tworzy **nieujemną macierz współwystępowania 11 × 7**. Wspomnienie dwóch terminów razem nie dowodzi, że lek leczy dane schorzenie; znaczenie mają negacja, stronniczość publikacyjna i zmieniająca się liczba publikacji. Zliczeń ze stycznia nie usuwa się, by wykresy wyglądały na gładsze.

Otwórz [`notebook-papers.ipynb`](notebook-papers.ipynb) i przeczytaj go od początku do końca. Możesz także wykonywać komórki i spróbować wyzwań, które zostawiliśmy dla Ciebie na końcu.

![Covid Medical Treatment](../../../../translated_images/pl/covidtreat.b2ba59f57ca45fbc.webp)

## Przetwarzanie danych obrazowych

Ostatnio zostały opracowane bardzo potężne modele AI, które pozwalają nam rozumieć obrazy. Istnieje wiele zadań, które można rozwiązać za pomocą wstępnie wytrenowanych sieci neuronowych lub usług chmurowych. Oto kilka przykładów:

* **Klasyfikacja obrazów** przypisuje obraz do wcześniej zdefiniowanej kategorii.
* **Wykrywanie obiektów** lokalizuje obiekty i przewiduje ich kategorie.
* **Wykrywanie twarzy** lokalizuje twarze; różni się od identyfikowania osoby i nie pozwala ustalić jej emocji, tożsamości płciowej ani wieku.

Są to opcjonalne koncepcje, a nie wymóg udostępniania usługi w chmurze. Lekcje [widzenia komputerowego w kursie AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) zapewniają dodatkową ścieżkę koncepcyjną. Ten kurs zachowuje klasyczną naukę o danych oraz usługę Azure Machine Learning na potrzeby późniejszych ćwiczeń w chmurze.

**Nota serwisowa (sprawdzono w grudniu 2026 r.):** Dokumentacja Face API dotycząca [atrybutów](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) stwierdza, że funkcje rozpoznawania emocji i płci zostały wycofane, a funkcje związane z wiekiem są ograniczone. Nie korzystaj ze starszych warsztatów obiecujących nieograniczone wnioskowanie. Sprawdź [aktualny przegląd](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) i [zasady ograniczonego dostępu](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) przed rozważeniem usługi biometrycznej. Funkcje rozpoznawania podlegają wymogom kwalifikacyjnym i zatwierdzeniu. Uzyskaj odpowiednią zgodę, ogranicz okres przechowywania i unikaj wnioskowania o stanach wewnętrznych ludzi na podstawie wyglądu.

## Podsumowanie

Niezależnie od tego, czy masz już dane ustrukturyzowane, czy nieustrukturyzowane, korzystając z Pythona możesz wykonać wszystkie kroki związane z przetwarzaniem i analizą danych. Jest to prawdopodobnie najbardziej elastyczny sposób przetwarzania danych, i z tego powodu większość data scientistów używa Pythona jako swojego głównego narzędzia. Nauka Pythona w praktyce jest prawdopodobnie dobrym pomysłem, jeśli poważnie traktujesz swoją drogę w data science!

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Przegląd i samodzielna nauka

**Książki**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Zasoby online**

* Oficjalny [10 minut z Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) samouczek
* [Dokumentacja dotycząca wizualizacji w Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Uczenie maszynowe dla początkujących: przygotowywanie danych do regresji](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) łączy te tabele i wykresy z klasycznym przewidywaniem; jest materiałem uzupełniającym, a nie zastępuje tej lekcji.

### Konfiguracja i wyniki referencyjne

Skorzystaj z głównego [przewodnika instalacji](../../INSTALLATION.md) oraz wymagań, a następnie uruchom notatniki Pythona z katalogu tej lekcji. Żaden notatnik nie instaluje pakietów. Podstawowy przykład grupowania jawnie wybiera pola numeryczne `A` i `DivA` jako kolumny; liczebności grup sumują się do dziewięciu. `ME` to częstotliwość resamplingu na koniec miesiąca. Ścieżki dotyczące COVID i syntetycznych artykułów nie wymagają sieci.

Opcjonalny [notatnik R](R/notebook.ipynb) korzysta z jądra R oraz `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, oraz `repr` pakiety. Uruchom go z poziomu `R`; korzysta z wygenerowanych danych i nie jest weryfikowany za pomocą uruchomienia w Pythonie. Zainstaluj zależności R poza notatnikiem, postępując zgodnie z instrukcjami dotyczącymi Twojego środowiska R.

Mając `Rscript` i te sześć pakietów już dostępnych, uruchom procedurę walidacji niewymagającą instalacji z katalogu głównego repozytorium:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Runner używa wyłącznie biblioteki standardowej Pythona do wyodrębnienia każdej komórki kodu R bez zmian, a następnie uruchamia `Rscript --vanilla` w katalogu tego notatnika `R` jako katalogu roboczym. Sprawdza daty lat przestępnych, 52 dodania niedziel, obsługę brakujących wartości, średnie miesięczne, średnie grupowe/liczebności oraz pięć jednostronicowych wykresów PDF. Widoczne wyrażenia ggplot są jawnie wypisywane, zgodnie z zachowaniem wyświetlania notatnika. Nigdy nie uzupełnia ćwiczeń, nie instaluje pakietów ani nie edytuje notatnika.

Artefakty są przechowywane w unikatowym katalogu podrzędnym względem `2-Working-With-Data/tests/artifacts`; użyj `--output-dir <directory>` aby wybrać inny katalog główny artefaktów. Brak R lub pakietów zgłasza **BLOCKED** z niezerowym kodem zakończenia, a nie jako zaliczone. Wykonanie ma limit czasu wynoszący 180 sekund. Testy strukturalne można uruchomić bez R za pomocą `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, ale one **nie** potwierdzają, że przykłady R dają się uruchomić.

**Nauka Pythona**

* [Ucz się Pythona w zabawny sposób z grafiką Turtle i fraktalami](https://github.com/shwars/pycourse)
* [Zrób pierwsze kroki z Pythonem](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) - ścieżka nauki na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Zadanie

[Wykonaj bardziej szczegółową analizę danych do powyższych wyzwań](assignment.md)

## Podziękowania

Lekcję tę stworzył z ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->