# Wizualizacja proporcji

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Wizualizacja proporcji — _Sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |

W tej lekcji zobaczysz, jak wizualizować **proporcje**: liczby obserwacji w poszczególnych kategoriach podzielone przez łączną liczbę obserwacji. Zbiór danych dotyczący grzybów Agaricus/Lepiota zawiera 8124 hipotetyczne próbki i 23 kolumny. Liczba wierszy nie oznacza liczby różnych gatunków ani nie szacuje ich liczebności w przyrodzie.

Te próbki służą do nauki analizy danych, a nie do ustalania, czy prawdziwy grzyb jest bezpieczny do spożycia. Porównasz trzy sposoby przedstawiania części całości:

- Wykresy kołowe 🥧
- Wykresy pierścieniowe 🍩
- Wykresy wafelkowe 🧇

> 💡 Skorzystaj z przykładów ggplot2 w tej lekcji, aby poznać zbiór danych o grzybach. Repozytorium Microsoftu [Charticulator](https://github.com/microsoft/charticulator) zostało zarchiwizowane; jego historyczne samouczki nie są wymagane ani nie stanowią aktualizowanej ścieżki nauki.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Poznaj swoje grzyby 🍄

Uruchom R w katalogu tej lekcji za pomocą `ggplot2` oraz `dplyr` już zainstalowanymi; zobacz [przewodnik konfiguracji i weryfikacji R](../README.md). Te hipotetyczne próbki grzybów służą do nauki analizy, a nie bezpiecznego rozpoznawania grzybów ani oceny ich jadalności. Zaimportujmy je:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Wyświetlona zostanie tabela zawierająca ciekawe dane do analizy:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Kolumny zawierają kategorie opisane tekstem. Aby utworzyć wykres proporcji, policz wiersze w każdej kategorii; nie musisz przypisywać arbitralnych liczb nazwom kategorii. `names()` wyświetla nazwy kolumn, a nie ich typy danych. Domyślnie `read.csv()` zamienia łączniki w nazwach kolumn na kropki, dlatego w kodzie użyto `cap.color` zamiast `cap-color`:

```r
names(mushrooms)
```

Wynik:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Pogrupuj wiersze według kolumny `class` , a następnie użyj `n()` do policzenia próbek w każdej grupie:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Wyświetl nowe podsumowanie `grouped`; oryginalne wiersze w `mushrooms` pozostają dostępne:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Jeśli utworzysz etykiety kategorii class w kolejności przedstawionej w tej tabeli, możesz zbudować wykres kołowy. 

## Wykres kołowy!

Wykres **kołowy** dzieli okrąg na wycinki proporcjonalne do liczebności. Obie klasy składają się na całość obejmującą 8124 próbki: 51,8% jest jadalnych, a 48,2% trujących. Umieść tabelę obok wykresu, aby czytelnicy nie musieli szacować wartości na podstawie kątów wycinków.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Oto wykres kołowy przedstawiający proporcje danych w podziale na te dwie klasy grzybów. Poprawna kolejność etykiet jest bardzo ważna, szczególnie w tym przypadku, dlatego sprawdź kolejność, w jakiej zbudowano tablicę etykiet!

![wykres kołowy](../../../../../translated_images/pl/pie1-wb.685df063673751f4.webp)

## Wykresy pierścieniowe!

Nieco ciekawszą wizualnie wersją wykresu kołowego jest wykres pierścieniowy, czyli wykres kołowy z otworem pośrodku. Przyjrzyjmy się naszym danym w ten sposób.

Przyjrzyj się różnym siedliskom, w których rosną grzyby:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Wynik:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Tutaj grupujesz dane według siedliska. Wymieniono 7 kategorii, więc użyj ich jako etykiet wykresu pierścieniowego:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![wykres pierścieniowy](../../../../../translated_images/pl/donut-wb.34e6fb275da9d834.webp)

Ten kod korzysta wyłącznie z ggplot2: słupek skumulowany staje się pierścieniem we współrzędnych biegunowych. Etykiety pochodzą z tej samej kolumny habitat co liczebności.

W przypadku siedmiu kategorii etykietowany poziomy wykres słupkowy często ułatwia porównanie bardziej niż wycinki. Dołącz tabelę liczebności siedlisk do jednego z wykresów, aby wartości były dostępne bez polegania na kolorach.

Skoro wiesz już, jak grupować dane, a następnie przedstawiać je na wykresie kołowym lub pierścieniowym, możesz poznać inne typy wykresów. Wypróbuj wykres wafelkowy, który stanowi inny sposób przedstawiania wielkości.

## Wykresy wafelkowe!

Wykres wafelkowy przedstawia proporcje w postaci siatki kwadratów. Możemy go utworzyć za pomocą już załadowanego pakietu ggplot2, bez instalowania kolejnego pakietu w trakcie analizy.

Wybierz fragment danych do pogrupowania:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Utwórz wykres wafelkowy, tworząc etykiety, a następnie grupując dane:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Metoda największych reszt zaczyna od pełnych kafelków, a następnie przydziela pozostałe kafelki kategoriom z największymi częściami ułamkowymi. Łącznie 1000 kafelków stanowi 100%; udział każdej kategorii różni się od jej dokładnego udziału o mniej niż jeden kafelek. Nazwy kolorów są przypisane do kategorii, a nie do założonej kolejności sortowania.

![wykres wafelkowy](../../../../../translated_images/pl/waffle.aaa75c5337735a6e.webp)

Poznałeś trzy sposoby przedstawiania części całości. Zanim wybierzesz jeden z nich, sprawdź, czy kategorie się nie nakładają i czy ich liczebności sumują się do podanej wartości całkowitej. Udostępnij dokładne liczebności; jeśli najważniejsze są precyzyjne porównania, a nie przedstawienie części całości, użyj wykresu słupkowego.

## 🚀 Wyzwanie

Użyj ggplot2, aby porównać te same liczebności kategorii na wykresie kołowym i słupkowym. Zachowaj spójne etykiety i kolory kategorii, a następnie wyjaśnij, na którym wykresie łatwiej porównać niewielkie różnice.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Powtórka i samodzielna nauka

Czasem trudno zdecydować, kiedy użyć wykresu kołowego, pierścieniowego lub wafelkowego. Oto kilka artykułów na ten temat:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Poszukaj dodatkowych informacji na temat tej trudnej decyzji.

## Zadanie

[Wypróbuj w Excelu](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->