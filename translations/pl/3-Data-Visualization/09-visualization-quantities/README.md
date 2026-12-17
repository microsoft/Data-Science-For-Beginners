# Wizualizacja wartości

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Wizualizacja wartości – _Szkic autorstwa [@nitya](https://twitter.com/nitya)_ |

W tej lekcji użyjesz języka Python do porównywania pomiarów i zliczania kategorii w zbiorze danych dotyczącym gatunków ptaków z Minnesoty. Każdy z 443 wierszy opisuje gatunek, a nie pojedynczego ptaka ani wyniki badania liczebności populacji. Zbadasz również podejrzane pomiary, zamiast zakładać, że przygotowany zbiór danych jest wolny od błędów.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Obserwowanie rozpiętości skrzydeł za pomocą Matplotlib

Doskonałą biblioteką do tworzenia zarówno prostych, jak i zaawansowanych wykresów różnego rodzaju jest [Matplotlib](https://matplotlib.org/stable/index.html). Ogólnie rzecz biorąc, wykreślanie danych za pomocą tych bibliotek obejmuje wskazanie części ramki danych, które chcesz wykorzystać, wykonanie niezbędnych przekształceń danych, przypisanie wartości do osi x i y, wybranie rodzaju wykresu, a następnie jego wyświetlenie. Matplotlib oferuje wiele rodzajów wizualizacji, ale w tej lekcji skupimy się na tych, które najlepiej nadają się do wizualizacji ilości: wykresach liniowych, punktowych i słupkowych.

> ✅ Wybierz wykres odpowiedni do struktury danych i historii, którą chcesz opowiedzieć. 
>
> - Do analizy trendów w czasie: wykres liniowy
> - Do porównywania wartości kategorii: wykres słupkowy lub kolumnowy
> - Do pokazania, jak części składają się na całość: wykres kołowy
> - Do pokazania rozkładu wartości liczbowych: histogram lub wykres pudełkowy
> - Do pokazania zależności między dwoma pomiarami: wykres punktowy

Jeśli masz zbiór danych i chcesz ustalić, ile zawiera określonego elementu, jednym z pierwszych zadań będzie sprawdzenie jego wartości. 

✅ Dostępne są bardzo dobre „ściągi” dotyczące Matplotlib [tutaj](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Utwórz wykres liniowy wartości rozpiętości skrzydeł ptaków

Otwórz plik `notebook.ipynb` znajdujący się w katalogu głównym folderu tej lekcji i dodaj komórkę.

> Uwaga: dane są przechowywane w folderze `/data` w katalogu głównym tego repozytorium.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Te dane zawierają zarówno tekst, jak i liczby:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Wykreślmy wartości maksymalnej rozpiętości skrzydeł. Ta pierwsza linia łączy wiersze w kolejności występowania w zbiorze danych, a nie w kolejności chronologicznej: łączące je odcinki służą jedynie do zademonstrowania wykresu i nie świadczą o trendzie. Długości i rozpiętości skrzydeł podano w centymetrach (cm), a masę ciała w gramach (g). Podejrzane wartości zbadamy poniżej.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maksymalna rozpiętość skrzydeł](../../../../translated_images/pl/max-wingspan-02.e79fd847b2640b89.webp)

Co od razu rzuca się w oczy? Wygląda na to, że jest tu co najmniej jedna wartość odstająca — rozpiętość skrzydeł jest ogromna! Rozpiętość skrzydeł wynosząca 2300 centymetrów to 23 metry — czy po Minnesocie chodzą pterodaktyle? Sprawdźmy to.

Możesz posortować pomiary w programie Excel, aby znaleźć nietypowe wartości. Tutaj kontynuuj ich badanie bezpośrednio na wykresie; nie poprawiaj ich bez sprawdzenia źródła i jednostek.

Dodaj etykiety do osi x, aby wskazać, o jakie ptaki chodzi:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![rozpiętość skrzydeł z etykietami](../../../../translated_images/pl/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Nawet po obróceniu etykiet o 45 stopni jest ich zbyt wiele, by można je było odczytać. Spróbujmy innego rozwiązania: oznaczmy tylko wartości odstające i umieśćmy etykiety na wykresie. Wykres punktowy zapewni więcej miejsca na etykiety:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Co tu się dzieje? Użyto `tick_params` do ukrycia etykiet u dołu, a następnie utworzono pętlę iterującą po zbiorze danych o ptakach. Wykres utworzono z małych, okrągłych, niebieskich punktów za pomocą `bo`, a następnie sprawdzono, czy któryś ptak ma maksymalną rozpiętość skrzydeł większą niż 500, i w takim przypadku wyświetlono jego etykietę obok punktu. Etykiety przesunięto nieco wzdłuż osi y (`y * (1 - 0.05)`) i jako etykiety użyto nazw ptaków.

Co udało Ci się odkryć?

![wartości odstające](../../../../translated_images/pl/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtruj dane

Bielik amerykański i sokół preriowy mają nietypowo duże odnotowane rozpiętości skrzydeł. Wartość **odstająca** znacznie różni się od większości pozostałych wartości; może wynikać z pomylenia jednostek, błędu zapisu lub rzeczywistej obserwacji. Sam wykres nie pozwala stwierdzić, która z tych możliwości jest prawdziwa. Dla porównania utwórz wykres, tymczasowo pomijając te dwa gatunki:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Ten wykres tymczasowo pomija dwie podejrzane wartości rozpiętości skrzydeł; nie zmienia `birds`. Przed poprawieniem pomiarów zweryfikuj jednostki w źródle. Przy zliczaniu i analizie długości uwzględnij wszystkie ptaki — te dane nie zależą od rozpiętości skrzydeł.

![wykres punktowy rozpiętości skrzydeł](../../../../translated_images/pl/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Teraz, gdy łatwiej porównać pozostałe wartości rozpiętości skrzydeł, wróćmy do pełnego zbioru danych, aby zbadać inne zagadnienia.

Wykresy liniowe i punktowe mogą przedstawiać wartości danych oraz ich rozkłady, ale chcemy przyjrzeć się wartościom zawartym w tym zbiorze danych. Możesz utworzyć wizualizacje, które pomogą odpowiedzieć na następujące pytania dotyczące liczebności:

> - Ile wymienionych gatunków należy do każdej kategorii ptaków?
> - Ile wymienionych gatunków ma przypisany dany status ochrony?
> - Ile wymienionych gatunków należy do każdego rodzaju lub rzędu (grupy klasyfikacji biologicznej)?

## Poznaj wykresy słupkowe

Wykresy słupkowe są przydatne, gdy chcesz pokazać grupy danych. Przyjrzyjmy się kategoriom ptaków występującym w tym zbiorze danych i sprawdźmy, która z nich jest najliczniejsza pod względem liczby gatunków.

W pliku notatnika utwórz podstawowy wykres słupkowy.

✅ Do zliczania kategorii wykorzystaj wszystkie 443 rekordy gatunków. Podejrzana wartość rozpiętości skrzydeł nie unieważnia kategorii przypisanej gatunkowi.

Wybierz jedną wielkość o jednoznacznej jednostce. Policz gatunki w każdej kategorii, zamiast układać warstwowo długości i masy, których nie można sensownie sumować:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Wiele nazw kategorii tłoczy się na osi poziomej. Ustaw słupki poziomo, aby etykiety były łatwiejsze do odczytania, nie zmieniając liczebności.

✅ Zwróć uwagę, że do zarządzania danymi używasz Pandas, a do tworzenia wykresu — Matplotlib.

Ponieważ kategorii jest wiele, umieść ich etykiety na osi pionowej i użyj poziomych słupków:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategoria i długość](../../../../translated_images/pl/category-counts-02.0b9a0a4de42275ae.webp)

Kategoria Ducks/Geese/Waterfowl ma najwięcej wymienionych gatunków: 45. Nie oznacza to, że w Minnesocie żyje najwięcej osobników z tej kategorii — zbiór danych nie mierzy liczebności populacji. Dołącz tabelę z liczebnościami kategorii obok wykresu, aby czytelnicy mogli sprawdzić dokładne wartości bez polegania na obrazie.

✅ Spróbuj policzyć inne rzeczy w tym zbiorze danych. Czy coś Cię zaskakuje?

## Porównywanie danych

Możesz porównywać różne grupy danych, tworząc nowe osie. Spróbuj porównać MaxLength ptaków w poszczególnych kategoriach:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![porównywanie danych](../../../../translated_images/pl/category-length-02.7304bf519375c980.webp)

Porównaj wartości z własnymi oczekiwaniami dotyczącymi tych ptaków, ale przed zaakceptowaniem wyniku sprawdź tabelę. Wiarygodnie wyglądający wykres nie dowodzi, że pomiary źródłowe są poprawne.

Możesz tworzyć ciekawsze wykresy słupkowe, nakładając na siebie dane. Nałóżmy na siebie minimalną i maksymalną długość ptaków w danej kategorii:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Dla każdej kategorii jeden słupek przedstawia największą wartość maksymalną, a drugi — najmniejszą wartość minimalną. Te skrajne wartości mogą dotyczyć różnych gatunków, więc różnica między nimi nie oznacza zakresu wzrostu pojedynczego ptaka. Starsze ilustracje przedstawiają wcześniejsze wersje; korzystaj z jawnie określonego sposobu agregacji i legendy w aktualnym kodzie.

![nałożone wartości](../../../../translated_images/pl/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Wyzwanie

Ten zbiór danych o ptakach zawiera wiele informacji o różnych typach ptaków żyjących w konkretnym ekosystemie. Poszukaj w internecie innych zbiorów danych dotyczących ptaków. Ćwicz tworzenie wykresów, aby odkrywać fakty, których wcześniej nie znałeś.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Powtórka i samodzielna nauka

Ta pierwsza lekcja zawierała informacje o tym, jak używać Matplotlib do wizualizacji wartości. Poszukaj informacji o innych sposobach pracy ze zbiorami danych na potrzeby wizualizacji. [Plotly](https://github.com/plotly/plotly.py) to biblioteka, której nie omówimy w tych lekcjach, więc sprawdź, jakie możliwości oferuje.

## Zadanie

[Wykresy liniowe, punktowe i słupkowe](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->