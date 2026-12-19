# Wizualizacja ilości

|![Sketchnotka podsumowująca sposoby wizualizacji ilości](../../../../../translated_images/pl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Wizualizacja ilości — _sketchnotka autorstwa [@nitya](https://twitter.com/nitya)_ |

W tej lekcji użyjesz R, aby porównać pomiary i policzyć kategorie w zbiorze danych o gatunkach ptaków z Minnesoty. Każdy z 443 wierszy opisuje gatunek, a nie pojedynczego ptaka ani wyniki badania populacji. Zbadasz też podejrzane pomiary, zamiast zakładać, że przygotowany zbiór danych jest wolny od błędów.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Obserwuj rozpiętość skrzydeł za pomocą ggplot2

Doskonałą biblioteką do tworzenia zarówno prostych, jak i zaawansowanych wykresów różnego rodzaju jest [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Ogólnie rzecz biorąc, tworzenie wykresów za pomocą tych bibliotek polega na wskazaniu części ramki danych, które chcesz wykorzystać, wykonaniu potrzebnych przekształceń tych danych, przypisaniu wartości do osi x i y, wybraniu rodzaju wykresu, a następnie jego wyświetleniu.

`ggplot2` opiera się na [gramatyce grafiki](https://en.wikipedia.org/wiki/Ggplot2): sposobie opisywania wykresu za pomocą danych, odwzorowań wizualnych i warstw. Odwzorowanie **estetyczne** łączy kolumnę z właściwością wizualną, taką jak położenie poziome lub kolor. Obiekt **geometryczny** określa rysowane znaki, takie jak punkty, linie lub słupki.

> ✅ Wykres = dane + estetyka + geometria
>
> - Dane odnoszą się do zbioru danych
> - Estetyka wskazuje analizowane zmienne (zmienne x i y)
> - Geometria określa rodzaj wykresu (wykres liniowy, słupkowy itp.)

Wybierz najlepszą geometrię (rodzaj wykresu) odpowiednio do danych i historii, którą chcesz opowiedzieć za pomocą wykresu. 

> - Aby analizować trendy w czasie: wykres liniowy
> - Aby porównywać wartości kategorii: wykres słupkowy lub kolumnowy
> - Aby pokazać, jak części składają się na całość: wykres kołowy
> - Aby pokazać rozkład wartości liczbowych: histogram lub wykres pudełkowy
> - Aby pokazać zależności między dwoma pomiarami: wykres punktowy

✅ Możesz też sprawdzić ten opisowy [ściągawkę](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) dotyczącą ggplot2.

## Utwórz wykres liniowy rozpiętości skrzydeł ptaków

Otwórz konsolę R, ustawiając katalog tej lekcji jako katalog roboczy, i zaimportuj zbiór danych. Przed rozpoczęciem przygotuj R za pomocą `ggplot2` oraz `dplyr` z zatwierdzonego przez Twoją instytucję źródła pakietów. Żaden przykład nie instaluje pakietów; zobacz [instrukcje weryfikacji R](../README.md).
> Uwaga: zbiór danych znajduje się w katalogu głównym tego repozytorium, w folderze `/data` folderze.

Zaimportujmy zbiór danych i obejrzyjmy jego pierwsze wiersze. Funkcja R `head()` domyślnie wyświetla sześć wierszy; poniższa tabela zawiera fragment z pięcioma wierszami.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Pierwsze wiersze danych zawierają zarówno tekst, jak i liczby:

|      | Nazwa                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | gwizdacz czarnobrzuchy | Dendrocygna autumnalis | Kaczki/Gęsi/Ptaki wodne | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | gwizdacz płowy       | Dendrocygna bicolor    | Kaczki/Gęsi/Ptaki wodne | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | śnieżyca                   | Anser caerulescens     | Kaczki/Gęsi/Ptaki wodne | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | gęś Rossa                 | Anser rossii           | Kaczki/Gęsi/Ptaki wodne | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | gęś białoczelna  | Anser albifrons        | Kaczki/Gęsi/Ptaki wodne | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Narysujmy wykres maksymalnej rozpiętości skrzydeł. Długości i rozpiętości skrzydeł podane są w centymetrach (cm), a masy ciała w gramach (g). Podejrzane wartości sprawdzimy poniżej.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Tutaj wczytujesz już zainstalowany pakiet `ggplot2` za pomocą `library("ggplot2")`. `ggplot()` określa zbiór danych i zmienne osi; `geom_line()` dodaje linię. Nazwy ptaków nie tworzą szeregu czasowego, więc ten pierwszy wykres liniowy służy do eksploracji wartości, a nie do wykazania trendu.

![Wykres liniowy maksymalnej rozpiętości skrzydeł](../../../../../translated_images/pl/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Co od razu zauważasz? Wygląda na to, że jest tu co najmniej jedna wartość odstająca — to naprawdę duża rozpiętość skrzydeł! Rozpiętość skrzydeł przekraczająca 2000 centymetrów to ponad 20 metrów — czy po Minnesocie wędrują pterodaktyle? Sprawdźmy.

Możesz posortować pomiary w Excelu, aby znaleźć te nietypowe wartości. Tutaj kontynuuj ich analizę bezpośrednio na wykresie; nie poprawiaj ich bez sprawdzenia źródła i jednostek.

Dodaj etykiety do osi x, aby pokazać, o jakie ptaki chodzi:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kąt określamy w `theme` a etykiety osi x i y w `xlab()` i `ylab()` odpowiednio. Funkcja `ggtitle()` nadaje wykresowi nazwę/wykres.

![Ulepszony wykres liniowy maksymalnej rozpiętości skrzydeł](../../../../../translated_images/pl/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Nawet po obróceniu etykiet o 45 stopni jest ich zbyt wiele, by można je było odczytać. Spróbujmy innego podejścia: oznaczmy tylko wartości odstające i umieśćmy etykiety na wykresie. Wykres punktowy zapewni więcej miejsca na etykiety:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Co się tu dzieje? Użyto funkcji `geom_point()` do narysowania punktów na wykresie rozrzutu. Dzięki temu dodano etykiety ptakom, których `MaxWingspan > 500` a także ukryto etykiety na osi x, aby uporządkować wykres. 

Co udało Ci się odkryć?

![Wykres punktowy maksymalnej rozpiętości skrzydeł](../../../../../translated_images/pl/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtruj dane

Bielik amerykański i sokół preriowy mają wyjątkowo dużą zarejestrowaną rozpiętość skrzydeł. Wartość **odstająca** znacznie odbiega od większości pozostałych wartości; może wynikać z pomylenia jednostek, błędu pomiaru lub rzeczywistej obserwacji. Sam wykres nie pozwala rozstrzygnąć, która możliwość jest prawdziwa. Utwórz osobną ramkę danych z rozpiętościami skrzydeł poniżej 500 cm, aby porównać pozostałe wartości:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Utworzyliśmy osobną ramkę danych `birds_filtered` na potrzeby tego przykładu dotyczącego rozpiętości skrzydeł. Zachowaj oryginalne dane `birds` do obliczania liczebności i analizy innych pomiarów: podejrzana rozpiętość skrzydeł nie unieważnia kategorii ani masy ptaka. Przed poprawieniem lub usunięciem obserwacji sprawdź jednostki w źródle.

![Ulepszony wykres punktowy maksymalnej rozpiętości skrzydeł](../../../../../translated_images/pl/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Teraz, gdy pozostałe rozpiętości skrzydeł łatwiej porównać, wróć do pełnego zbioru danych, aby zbadać inne zagadnienia.

Wykresy liniowe i punktowe mogą przedstawiać wartości danych i ich rozkłady, ale chcemy też przyjrzeć się wartościom nieodłącznie związanym z tym zbiorem danych. Możesz utworzyć wizualizacje, które odpowiedzą na następujące pytania dotyczące liczebności:

> - Ile wymienionych gatunków należy do każdej kategorii ptaków?
> - Ile wymienionych gatunków ma każdy odnotowany status ochrony?
> - Ile wymienionych gatunków należy do każdego rodzaju lub rzędu (grupy klasyfikacji biologicznej)?

## Poznaj wykresy słupkowe

Wykresy słupkowe są przydatne, gdy trzeba przedstawić grupy danych. Przyjrzyjmy się kategoriom ptaków występującym w tym zbiorze danych i sprawdźmy, która jest najliczniejsza pod względem liczby gatunków.
Policzmy gatunki w oryginalnym zbiorze danych. Nie sumuj długości, mas i rozpiętości skrzydeł: nie można sensownie dodawać wartości wyrażonych w różnych jednostkach.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funkcja [dplyr `count()` zwraca](https://dplyr.tidyverse.org/reference/count.html) po jednym wierszu dla każdej kategorii. `geom_col()` wykorzystuje te liczebności jako wysokości słupków. Ich suma odpowiada wszystkim 443 gatunkom.

Nazwy kategorii stłoczyły się na osi poziomej. Możemy poprawić ich czytelność bez zmiany liczebności.

Ponieważ kategorii jest wiele, umieść ich etykiety na osi pionowej i zastosuj poziome słupki:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` zlicza wiersze dla każdej kategorii, a `sort = TRUE` sortuje liczebności od największej do najmniejszej. Ustawienie poziomów czynnika pozwala zachować tę kolejność kategorii na wykresie. `coord_flip()` zamienia osie, tworząc poziome słupki.

![Długość w kategorii](../../../../../translated_images/pl/category-length.7e34c296690e85d6.webp)

Kategoria kaczek,/gęsi i ptaków wodnych/obejmuje najwięcej wymienionych gatunków: 45. Nie oznacza to, że w Minnesocie żyje najwięcej pojedynczych ptaków należących do tej kategorii; zbiór danych nie mierzy liczebności populacji. Dodaj `birds_count` jako tabelę obok wykresu, aby czytelnicy mogli odczytać dokładne wartości bez polegania na obrazie.

✅ Spróbuj obliczyć inne liczebności w tym zbiorze danych. Czy coś Cię zaskakuje?

## Porównywanie danych

Możesz wypróbować różne porównania pogrupowanych danych, tworząc nowe osie. Spróbuj porównać MaxLength ptaka w zależności od jego kategorii:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Podsumowujemy oryginalne `birds` dane według `Category`: najdłuższej maksymalnej i najkrótszej minimalnej długości w każdej kategorii, w centymetrach. Te dwie skrajne wartości mogą dotyczyć różnych gatunków; nie określają zakresu długości jednego ptaka.

![Porównywanie danych](../../../../../translated_images/pl/comparingdata.f486a450d61c7ca5.webp)

Porównaj wartości ze swoimi oczekiwaniami dotyczącymi tych ptaków, ale sprawdź tabelę, zanim zaakceptujesz wynik. Wiarygodnie wyglądający wykres nie dowodzi, że pomiary źródłowe są poprawne.

Możesz tworzyć ciekawsze wizualizacje za pomocą wykresów słupkowych, nakładając na siebie dane. Nałóżmy wartości minimalnej i maksymalnej długości dla danej kategorii ptaków:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![Nałożone wartości](../../../../../translated_images/pl/superimposed-values.5363f0705a1da416.webp)

Niebieski słupek przedstawia największą zarejestrowaną długość maksymalną w danej kategorii, a pomarańczowy — najmniejszą długość minimalną. Słupki są nałożone, a nie zsumowane. Przedstaw te wartości w tabeli i wyjaśnij znaczenie kolorów, aby czytelnicy nie musieli zgadywać, co oznaczają oba słupki.

## 🚀 Wyzwanie

Ten zbiór danych o ptakach zawiera mnóstwo informacji o różnych typach ptaków w określonym ekosystemie. Poszukaj w internecie innych zbiorów danych dotyczących ptaków. Poćwicz tworzenie wykresów przedstawiających te ptaki i odkryj nieznane Ci wcześniej fakty.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Powtórka i samodzielna nauka

Użyto `ggplot2` do wizualizacji ilości. Jeśli chcesz poćwiczyć, poznaj inną bibliotekę do wizualizacji, taką jak [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) lub [Plotly](https://github.com/plotly/plotly.R#readme), i porównaj, jak przedstawia te same dane.

## Zadanie

[Wykresy liniowe, punktowe i słupkowe](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->