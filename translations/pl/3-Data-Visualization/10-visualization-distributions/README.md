# Wizualizacja rozkładów

|![ Sketchnote by [(@sketchthedokumentacja)](https://sketchthedocs.dev) ](../../../../translated_images/pl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Wizualizacja rozkładów — _Szkic autorstwa [@nitya](https://twitter.com/nitya)_ |

W poprzedniej lekcji analizowano podejrzane wartości rozpiętości skrzydeł i porównywano kategorie ptaków pod względem długości. Tutaj przyjrzysz się rozkładom pomiarów wśród wymienionych gatunków. Podejrzana wartość wymaga zbadania; wartość odstająca nie musi być błędem.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Poznaj zbiór danych o ptakach

Innym sposobem analizowania danych jest przyjrzenie się ich rozkładowi, czyli temu, jak są rozmieszczone wzdłuż osi. Możesz na przykład sprawdzić ogólny rozkład maksymalnej rozpiętości skrzydeł lub maksymalnej masy ciała ptaków z Minnesoty w tym zbiorze danych. 

Poznajmy kilka faktów dotyczących rozkładów danych w tym zbiorze. W pliku _notebook.ipynb_ znajdującym się w głównym folderze tej lekcji zaimportuj Pandas, Matplotlib i swoje dane:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Nazwa                         | ScientificName         | Kategoria              | Rząd        | Rodzina   | Rodzaj       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Drzewica czarnobrzucha | Dendrocygna autumnalis | Kaczki/Gęsi/Ptactwo wodne | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Drzewica płowa       | Dendrocygna bicolor    | Kaczki/Gęsi/Ptactwo wodne | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Śnieżyca duża                   | Anser caerulescens     | Kaczki/Gęsi/Ptactwo wodne | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Śnieżyca mała                 | Anser rossii           | Kaczki/Gęsi/Ptactwo wodne | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Gęś białoczelna  | Anser albifrons        | Kaczki/Gęsi/Ptactwo wodne | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Ogólny rozkład danych można szybko obejrzeć za pomocą wykresu punktowego, tak jak w poprzedniej lekcji:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maksymalna długość według rzędu](../../../../translated_images/pl/scatter-wb.9d98b0ed7f0388af.webp)

Każdy punkt przedstawia maksymalną długość jednego gatunku w centymetrach, pogrupowanego według rzędu biologicznego. Aby zobaczyć, ile gatunków mieści się w poszczególnych przedziałach danej miary, użyj histogramu.

## Praca z histogramami

Histogram **histogram** dzieli wartości liczbowe na przedziały nazywane **koszykami**, a następnie zlicza obserwacje w każdym przedziale. W odróżnieniu od wykresu słupkowego przedstawiającego nazwane kategorie, jego oś pozioma ma skalę liczbową. Tutaj `kind='hist'` tworzy histogram maksymalnej masy ciała; każdy wiersz zlicza jeden gatunek, a nie pojedynczego ptaka.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![rozkład w całym zbiorze danych](../../../../translated_images/pl/dist1-wb.0d0cac82e2974fbb.webp)

Większość wymienionych gatunków ma maksymalną masę ciała poniżej 2000 g. Spróbuj użyć 30 koszyków zamiast 10, aby zobaczyć więcej szczegółów. Wybór koszyków zmienia sposób prezentacji, a nie same obserwacje:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![rozkład w całym zbiorze danych z większą liczbą koszyków](../../../../translated_images/pl/dist2-wb.2c0a7a3499b2fbf5.webp)

Pełny rozkład jest **prawostronnie skośny**: większość obserwacji znajduje się przy dolnym końcu skali, a długi ogon ciągnie się w kierunku większych mas. Aby zbadać mniejsze gatunki, wybierz podzbiór danych — ale dokładnie opisz filtr, ponieważ nowy wykres nie przedstawia już wszystkich gatunków.

Wybierz gatunki, których maksymalna masa ciała jest większa niż 1 g i mniejsza niż 60 g, i użyj 40 koszyków:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histogram po filtrowaniu](../../../../translated_images/pl/dist3-wb.64b88db7f9780200.webp)

✅ Aby wrócić do pełnego rozkładu, narysuj wykres dla `birds['MaxBodyMass']` zamiast `filteredBirds['MaxBodyMass']`. Wybieranie kolumn i filtrowanie wierszy to różne operacje.

Możesz też wypróbować przydatne opcje kolorów i etykiet histogramu:

Histogram **dwuwymiarowy** dzieli dwie osie liczbowe na prostokątne koszyki. Kolor każdego prostokąta pokazuje liczbę obserwacji mieszczących się w danej parze przedziałów. Porównaj maksymalną masę ciała w gramach z maksymalną długością w centymetrach:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Pasek kolorów przedstawia liczbę gatunków, a nie siłę korelacji. Sprawdź, gdzie skupiają się obserwacje, a następnie zweryfikuj, czy pozorna zależność utrzymuje się przy różnych ustawieniach koszyków.

![wykres dwuwymiarowy](../../../../translated_images/pl/2D-wb.ae22fdd33936507a.webp)

Histogramy domyślnie dobrze sprawdzają się w przypadku danych liczbowych. Co zrobić, jeśli chcesz zobaczyć rozkłady według danych tekstowych? 

## Poznaj rozkłady w zbiorze danych na podstawie danych tekstowych 

Ten zbiór danych zawiera również przydatne informacje o kategorii ptaka oraz jego rodzaju, gatunku i rodzinie, a także o jego statusie ochrony. Przyjrzyjmy się bliżej informacjom dotyczącym ochrony. Jaki jest rozkład ptaków według statusu ochrony?

> ✅ W zbiorze danych do opisu statusu ochrony użyto kilku skrótów. Pochodzą one z [kategorii Czerwonej listy IUCN](https://www.iucnredlist.org/), organizacji katalogującej status gatunków.
> 
> - CR: krytycznie zagrożony
> - EN: zagrożony
> - EX: wymarły
> - LC: najmniejszej troski
> - NT: bliski zagrożenia
> - VU: narażony

Pogrupuj minimalną rozpiętość skrzydeł w wartościach liczbowych według statusu ochrony. Dla każdej grupy użyj tych samych granic koszyków, aby można było porównywać liczebności. Tutaj **układamy** liczebności jedna na drugiej: całkowita wysokość słupka zlicza wszystkie gatunki w danym koszyku. Z kolei **nakładanie**, polega na rysowaniu przezroczystych słupków jeden na drugim bez sumowania ich wysokości. Oś y przedstawia liczebność, a nie rozpiętość skrzydeł ani masę.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![zestawienie rozpiętości skrzydeł i statusu ochrony](../../../../translated_images/pl/histogram-conservation-wb.3c40450eb072c14d.webp)

W przefiltrowanej próbie są 179 gatunków LC, 10 NT, 3 VU i 1 EN; dla EX i CR nie ma żadnych obserwacji. Surowe liczebności odzwierciedlają więc głównie grupę LC, a nie dowodzą, że rozpiętość skrzydeł pozwala przewidywać status ochrony. Przed wyciągnięciem wniosków porównaj proporcje lub zastosuj inne filtry. Powyższa historyczna ilustracja poprzedza wersję ze wspólnymi granicami koszyków i układem skumulowanym; aktualny wykres powinien zawierać etykiety i liczebności określone w kodzie.

## Wykresy gęstości

Estymator **gęstości jądrowej (KDE)** przedstawia wygładzone oszacowanie rozkładu liczbowego. Oś pionowa pokazuje gęstość prawdopodobieństwa, a nie liczebność: pole pod znormalizowaną krzywą wynosi 1. Nie ma to związku z zagęszczeniem populacji ptaków, do którego potrzebne byłyby liczby pojedynczych ptaków przypadających na jednostkę powierzchni.

Aby tworzyć wykresy gęstości, zapoznaj się z nową biblioteką do tworzenia wykresów, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Po załadowaniu Seaborn wypróbuj podstawowy wykres gęstości:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Wykres gęstości](../../../../translated_images/pl/density1.8801043bd4af2567.webp)

Krzywa podsumowuje te same wartości minimalnej rozpiętości skrzydeł co histogram, ale jej wysokości nie można bezpośrednio porównywać ze słupkami liczebności. Jak wyjaśnia [dokumentacja Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , wygładzanie może ukryć strukturę lub wykraczać poza dopuszczalne granice. Nietypowe obserwacje są powodem do zbadania danych, a nie do ich automatycznego usuwania.

Teraz oszacuj rozkład maksymalnej masy ciała. Gęstość jest szacowana na podstawie oryginalnych obserwacji; nie jest to wygładzanie wysokości słupków istniejącego histogramu:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![wygładzona krzywa masy ciała](../../../../translated_images/pl/density2.8e7647257060ff54.webp)

Parametr **szerokości pasma** określa stopień wygładzania. Mniejsza `bw_adjust` wartość pokazuje więcej lokalnych zróżnicowań; większa wartość daje silniejsze wygładzenie. Żadne ustawienie nie jest automatycznie dokładniejsze:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![mniej wygładzona krzywa masy ciała](../../../../translated_images/pl/density3.84ae27da82f31e6b.webp)

✅ Zapoznaj się z dostępnymi parametrami tego typu wykresu i poeksperymentuj!

Porównaj rozkłady masy ciała według rzędu biologicznego. Przy ustawieniu `common_norm=False`krzywa każdej grupy ma pole równe 1, dzięki czemu porównujesz kształty, a nie liczebność grup. Umieść obok wykresu tabelę liczebności, aby pokazać, ile danych stanowi podstawę każdej krzywej:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![masa ciała według rzędu](../../../../translated_images/pl/density4.e9d6c033f15c500f.webp)

Możesz także porównać dwie zmienne. Estymator gęstości jądrowej (KDE) wymaga odpowiedniej liczby zróżnicowanych obserwacji. Pozostaw wszystkie gatunki jako punkty, ale oszacuj gęstość tylko dla grup liczących co najmniej pięć obserwacji i mających niesingularną macierz kowariancji (zróżnicowanie w obu kierunkach). To zabezpieczenie dydaktyczne nie gwarantuje wiarygodności statystycznej.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![wiele nałożonych na siebie wykresów gęstości](../../../../translated_images/pl/multi.56548caa9eae8d0f.webp)

Trzy obserwacje dla kategorii VU i jedna dla EN pozostają widoczne jako punkty, a nie niewiarygodne kontury gęstości. Zanim zinterpretujesz pozorne grupowanie, sprawdź, czy większa próba potwierdziłaby ten wzorzec.

## 🚀 Wyzwanie

Znajdź przykłady histogramów stosowanych w innej dziedzinie. Jaki pomiar przedstawiono, co zlicza każdy koszyk i jak szerokość koszyków wpływa na interpretację? Bardziej złożony wykres nie musi być użyteczniejszy.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Powtórka i samodzielna nauka

W tej lekcji użyto Matplotlib i rozpoczęto pracę z Seaborn, aby tworzyć bardziej zaawansowane wykresy. Dowiedz się więcej o `kdeplot` w bibliotece Seaborn — „ciągłej krzywej gęstości prawdopodobieństwa w jednym lub większej liczbie wymiarów”. Przeczytaj [dokumentację](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) aby zrozumieć, jak to działa.

## Zadanie

[Zastosuj swoje umiejętności](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->