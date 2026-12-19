# Wizualizacja rozkładów

|![Szkicowe podsumowanie rozkładów i histogramów](../../../../../translated_images/pl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Wizualizacja rozkładów — _Szkic autorstwa [@nitya](https://twitter.com/nitya)_ |

Na poprzedniej lekcji przyglądałeś się podejrzanym wartościom rozpiętości skrzydeł i porównywałeś kategorie ptaków pod względem długości. Tutaj sprawdzisz, jak rozkładają się pomiary wśród wymienionych gatunków. Podejrzana wartość zasługuje na zbadanie; wartość odstająca nie musi być błędem.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Poznaj zbiór danych o ptakach

Innym sposobem analizowania danych jest przyjrzenie się ich rozkładowi, czyli temu, jak dane układają się wzdłuż osi. Możesz na przykład chcieć poznać ogólny rozkład maksymalnej rozpiętości skrzydeł lub maksymalnej masy ciała ptaków z Minnesoty w tym zbiorze danych. 

Uruchom R w katalogu tej lekcji, używając `ggplot2` już zainstalowanego (zobacz [przewodnik konfiguracji i weryfikacji R](../README.md)). Przy tworzeniu histogramów masy ciała uwzględnij wszystkie ptaki: filtr z lekcji 09, obejmujący tylko rozpiętość skrzydeł, nie dotyczy masy ciała.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Ogólnie rzecz biorąc, możesz szybko przyjrzeć się rozkładowi danych za pomocą wykresu punktowego, tak jak zrobiliśmy to na poprzedniej lekcji:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maksymalna długość według rzędu](../../../../../translated_images/pl/max-length-per-order.e5b283d952c78c12.webp)

Każdy punkt przedstawia maksymalną długość jednego gatunku w centymetrach, pogrupowanego według rzędu biologicznego. Aby sprawdzić, ile gatunków mieści się w poszczególnych przedziałach pomiaru, użyj histogramu.

## Praca z histogramami

A **histogram** dzieli wartości liczbowe na przedziały nazywane **koszykami**, a następnie zlicza obserwacje w każdym przedziale. W przeciwieństwie do wykresu słupkowego przedstawiającego nazwane kategorie jego oś pozioma ma skalę liczbową. W ggplot2 służy do rysowania tych słupków. Każdy wiersz oznacza tu jeden gatunek, a nie pojedynczego ptaka. `geom_histogram()` rysuje te słupki. Każdy wiersz oznacza tu jeden gatunek, a nie pojedynczego ptaka.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![rozkład w całym zbiorze danych](../../../../../translated_images/pl/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Maksymalna masa ciała większości wymienionych gatunków nie przekracza 2000 g. Spróbuj użyć 30 koszyków zamiast 10, aby zobaczyć więcej szczegółów. Wybór koszyków zmienia sposób prezentacji, ale nie same obserwacje:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![rozkład z 30 koszykami](../../../../../translated_images/pl/distribution-30bins.6a3921ea7a421bf7.webp)

Pełny rozkład jest **prawostronnie skośny**: większość obserwacji znajduje się przy dolnym końcu skali, a długi ogon sięga ku większym masom. Aby zbadać mniejsze gatunki, wybierz podzbiór, ale jasno opisz filtr, ponieważ nowy wykres nie będzie już przedstawiał wszystkich gatunków.

Odfiltruj dane, aby pozostawić tylko te ptaki, których maksymalna masa ciała jest większa niż 1 i mniejsza niż 60 gramów, i wyświetl 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histogram z filtrem](../../../../../translated_images/pl/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Aby wrócić do wszystkich 443 gatunków, użyj `data=birds` zamiast `data=birds_filtered_1`. Użyj `aes(x=MaxBodyMass)` aby wybrać ten sam pomiar.

Histogram można też wzbogacić o kolory i etykiety. Oto kilka ulepszeń do wypróbowania:

Dwuwymiarowy **histogram** dzieli dwie osie liczbowe na prostokątne koszyki. Kolor każdego prostokąta pokazuje, ile obserwacji mieści się w danej parze przedziałów. Porównaj maksymalną masę ciała w gramach z maksymalną długością w centymetrach:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Skala kolorów przedstawia liczbę gatunków, a nie siłę korelacji. Sprawdź, gdzie skupiają się obserwacje, a następnie zobacz, czy pozorna zależność utrzymuje się przy różnych ustawieniach koszyków.

![wykres 2D](../../../../../translated_images/pl/2d-plot.c504786f439bd7eb.webp)

Histogramy domyślnie dobrze sprawdzają się w przypadku danych liczbowych. Co zrobić, jeśli chcesz zobaczyć rozkłady według danych tekstowych? 

## Poznaj rozkłady w zbiorze danych tekstowych 

Ten zbiór danych zawiera też przydatne informacje o kategorii ptaka, jego rodzaju, gatunku i rodzinie, a także o jego statusie ochrony. Przyjrzyjmy się bliżej tym informacjom. Jaki jest rozkład ptaków według ich statusu ochrony?

> ✅ W zbiorze danych do opisu statusu ochrony użyto kilku skrótów. Pochodzą one z [kategorii Czerwonej księgi IUCN](https://www.iucnredlist.org/), organizacji katalogującej status gatunków.
> 
> - CR: krytycznie zagrożony
> - EN: zagrożony
> - EX: wymarły
> - LC: najmniejszej troski
> - NT: bliski zagrożenia
> - VU: narażony na wyginięcie

Pogrupuj minimalną rozpiętość skrzydeł według statusu ochrony, używając wspólnych granic koszyków. Histogram skumulowany dodaje liczebności pionowo; nakładany rysuje przezroczyste słupki jeden na drugim, nie sumując ich wysokości. Zachowaj oryginalne kody statusu i przypisuj etykiety według nazw, a nie ich przypadkowej kolejności.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![rozpiętość skrzydeł i status ochrony](../../../../../translated_images/pl/wingspan-conservation-collation.4024e9aa6910866a.webp)

Podzbiór obejmujący 193 gatunki zawiera LC=179, NT=10, VU=3 i EN=1. Surowe liczebności odzwierciedlają głównie grupę LC; nie dowodzą, że rozpiętość skrzydeł pozwala przewidywać status ochrony. Starsze obrazy przedstawiają wcześniejsze wersje; korzystaj z etykiet wspólnych koszyków i sum w aktualnym kodzie.

## Wykresy gęstości

Estymator gęstości **jądrowej (KDE)** rysuje wygładzone oszacowanie rozkładu wartości liczbowych. Oś pionowa przedstawia gęstość prawdopodobieństwa, a nie liczebność: pole pod znormalizowaną krzywą wynosi 1. Nie ma to związku z zagęszczeniem populacji ptaków, do którego obliczenia potrzebna byłaby liczba osobników na jednostkę powierzchni.

Użyj `geom_density()` aby oszacować rozkład minimalnej rozpiętości skrzydeł:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![wykres gęstości](../../../../../translated_images/pl/density-plot.675ccf865b76c690.webp)

Krzywa podsumowuje te same obserwacje minimalnej rozpiętości skrzydeł co histogram, ale jej wysokości nie można bezpośrednio porównywać z liczebnością słupka. Wygładzanie może ukrywać strukturę lub wykraczać poza dopuszczalne granice pomiaru. Teraz oszacuj rozkład maksymalnej masy ciała na podstawie obserwacji:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![gęstość masy ciała](../../../../../translated_images/pl/bodymass-smooth.d31ce526d82b0a1f.webp)

Parametr **przepustowości** kontroluje wygładzanie. Mniejsza `adjust` wartość ujawnia więcej lokalnych różnic, a większa — silniej wygładza. Żadne z tych ustawień nie jest automatycznie dokładniejsze:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![mniej wygładzony wykres gęstości masy ciała](../../../../../translated_images/pl/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Przeczytaj o parametrach dostępnych dla tego typu wykresu i poeksperymentuj!

Porównaj rozkłady masy ciała według rzędów biologicznych. Krzywa każdej grupy ma pole równe 1, więc porównujesz kształty, a nie liczebność grup. Obok wykresu umieść tabelę liczebności, aby pokazać, ile danych reprezentuje każda krzywa:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Krzywą gęstości rysuje się tylko dla grup zawierających co najmniej pięć różnych obserwacji. Ten dydaktyczny warunek zapobiega dopasowywaniu gładkiej krzywej do pojedynczej obserwacji; nie stanowi gwarancji statystycznej. Małe grupy warto analizować za pomocą punktów.
![masa ciała według rzędu](../../../../../translated_images/pl/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Wyzwanie

Znajdź przykłady histogramów stosowanych w innej dziedzinie. Jaki pomiar jest przedstawiony, co zlicza każdy koszyk i jak szerokość koszyków wpływa na interpretację? Bardziej złożony wykres nie zawsze jest bardziej użyteczny.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Powtórka i samodzielna nauka

Użyłeś `ggplot2` do porównania rozkładów liczbowych. Aby poćwiczyć dalej, poznaj `geom_density_2d()`, który rysuje linie konturowe oszacowanej gęstości dla dwóch zmiennych liczbowych. Przeczytaj [dokumentację](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) i porównaj kontury z wykresem punktowym tych samych obserwacji.

## Zadanie

[Wykorzystaj swoje umiejętności](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->