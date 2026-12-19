# Wizualizacja zależności: wszystko obout Honey 🍯

|![ Sketchnotatka autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Wizualizacja zależności — _notatka autorstwa [@nitya](https://twitter.com/nitya)_ |

Kontynuując przykłady związane z naturą, zbadaj zależności między produkcją miodu, liczbą rodzin pszczelich, wydajnością i ceną, korzystając ze zbioru danych opracowanego na podstawie danych [Departamentu Rolnictwa Stanów Zjednoczonych](https://www.nass.usda.gov/About_NASS/index.php). Wiersze opisują stany i lata, a nie odmiany miodu.

Zbiór danych zawiera 626 obserwacji dla stanów/i lat z okresu 1998–2012. Kolumny zawierają liczbę rodzin pszczelich, wydajność na rodzinę, całkowitą produkcję, zapasy, cenę za funt i wartość produkcji. Nie każdy stan występuje w danych dla każdego roku.

Możesz sprawdzić, jak produkcja i cena zmieniają się w obrębie jednego stanu, albo porównać wydajność na rodzinę między stanami. Okres ten pokrywa się z doniesieniami o [zespole masowego ginięcia pszczół](https://npic.orst.edu/envir/ccd.html), ale ten zbiór danych nie zawiera bezpośrednich pomiarów tego zjawiska, chorób ani stanu zdrowia poszczególnych pszczół.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Użyj pakietu ggplot2 i funkcji `geom_point()` oraz `geom_line()` do badania [zależności statystycznych](https://ggplot2.tidyverse.org/). Zacznij od pojedynczych obserwacji, a następnie jawnie oblicz podsumowania potrzebne do sporządzenia wykresu liniowego dla kolejnych lat.

## Wykresy punktowe

Użyj wykresu punktowego, aby pokazać, jak zmieniała się z roku na rok cena miodu w poszczególnych stanach. Pakiet ggplot2, wykorzystując `ggplot` oraz `geom_point`, wygodnie grupuje dane stanów i wyświetla punkty danych zarówno dla danych kategorycznych, jak i liczbowych. 

Zacznijmy od zaimportowania danych:

Uruchom R w katalogu tej lekcji, mając już zainstalowany pakiet `ggplot2` ; zobacz [przewodnik po konfiguracji i weryfikacji R](../README.md). 626 obserwacji obejmuje 44 raportujące stany w latach 1998–2012, przy czym zakres danych różni się w zależności od roku. Produkcję mierzono w funtach, wydajność w funtach na rodzinę, a ceny w nominalnych USD za funt (bez uwzględnienia inflacji). Ten historyczny zbiór danych nie pozwala ustalić przyczyn zmian stanu zdrowia pszczół ani opisać obecnej sytuacji.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Zauważysz, że dane o miodzie zawierają kilka interesujących kolumn, w tym rok i cenę za funt. Przyjrzyjmy się tym danym, grupując je według stanu USA:

| stan | liczba rodzin | wydajność na rodzinę | całkowita produkcja | zapasy   | cena za funt | wartość produkcji | rok |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Utwórz podstawowy wykres punktowy, aby pokazać zależność między ceną miodu za funt a stanem USA, z którego pochodzi. Ustaw `y` oś wystarczająco wysoko, aby wyświetlić wszystkie stany:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![wykres punktowy 1](../../../../../translated_images/pl/scatter1.86b8900674d88b26.webp)

Teraz przypisz rok do ciągłej skali kolorów, aby pokazać, kiedy zarejestrowano każdą obserwację:

> ✅ Dowiedz się więcej o percepcyjnie jednolitych skalach kolorów [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), zaprojektowanych tak, by pozostawały czytelne przy częstych rodzajach zaburzeń widzenia barw.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![wykres punktowy 2](../../../../../translated_images/pl/scatter2.4d1cbc693bad20e2.webp)

Sprawdź rzeczywiste wartości dla danego stanu, zamiast polegać wyłącznie na kolorach. Nominalna cena w Arizonie jest pod koniec okresu wyższa niż na jego początku, ale nie rośnie co roku. Zachowaj tabelę obok wykresu, aby zapewnić dostęp do dokładnych wartości:

| stan | liczba rodzin | wydajność na rodzinę | całkowita produkcja | zapasy  | cena za funt | wartość produkcji | rok |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Innym sposobem zakodowania roku jest rozmiar punktów. Większe punkty oznaczają późniejsze lata, a nie wyższe ceny; położenie w poziomie nadal wskazuje cenę. Zachowaj legendę rozmiarów, aby można było rozróżnić te kodowania.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Widać, że punkty stopniowo stają się większe.

![wykres punktowy 3](../../../../../translated_images/pl/scatter3.722d21e6f20b3ea2.webp)

Czy zmiany produkcji mogą pomóc wyjaśnić wzorce cen? To pytanie do zbadania, a nie wniosek. Same te dane nie pozwalają oddzielić wpływu podaży, popytu, inflacji, zmian w raportowaniu ani czynników środowiskowych. Zacznij od porównania podsumowań rocznych.

## Wykresy liniowe

Pytanie: Czy cena miodu za funt wyraźnie rośnie z roku na rok? Najłatwiej to sprawdzić, tworząc pojedynczy wykres liniowy:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` to nieważona średnia cen raportowanych przez stany, a nie ważona cena krajowa. `totalprod` oraz `numcol` to sumy dla raportujących stanów; `yieldpercol` to całkowita produkcja podzielona przez łączną liczbę rodzin pszczelich. `geom_line()` łączy te jawnie obliczone podsumowania roczne, bez wygładzania ani pasma ufności. Przedział wokół średnich dla stanów nie mierzyłby niepewności dotyczącej sumy krajowej.

Średnia cena dla stanów ogólnie rośnie w całym okresie, ale nie każdego roku. Na przykład wzrosła z około $1.37/za funt w 2002 r. do $1.49/za funt w 2003 r., a następnie spadła do $1.28/za funt w 2004 r. Liczba raportujących stanów zmieniła się również z 44 na 41 w 2004 r.

![wykres liniowy 1](../../../../../translated_images/pl/line1.299b576fbb2a59e6.webp)

Czy produkcja miodu w raportujących stanach wzrosła, czy spadła w latach 2002–2003? Porównaj sumy roczne:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![wykres liniowy 2](../../../../../translated_images/pl/line2.3b18fcda7176ceba.webp)

Produkcja wzrosła ze 171 265 000 funtów w 2002 r. do 181 372 000 funtów w 2003 r.; w obu latach dane obejmują 44 raportujące stany. W tym okresie wzrosła zarówno produkcja, jak i średnia cena dla stanów, więc proste wyjaśnienie „mniejsza produkcja oznacza wyższą cenę” nie opisuje tej sytuacji.

To porównanie nie pozwala ustalić przyczyny zmiany ceny. Następnie przyjrzyj się obserwacjom na poziomie stanów, aby sprawdzić, jakie wzorce są ukryte w sumach rocznych.

## Siatki wykresów

Siatka **wykresów fasetowych** powiela ten sam wykres na osobnych panelach dla różnych grup obserwacji (w tym przypadku po jednym roku na panel). Użyj tych samych zmiennych i skal osi, aby ułatwić porównania. Pakiet ggplot2 przedstawia każdą obserwację stanu/i roku jako punkt; nie łącz linii punktów pochodzących z różnych stanów, ponieważ na tej osi nie mają one naturalnej kolejności.

Utwórz siatkę wykresów fasetowych, używając `facet_wrap` zgodnie z zaleceniem zawartym w [dokumentacji ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Na tej wizualizacji możesz porównać rok do roku wydajność na rodzinę i liczbę rodzin pszczelich, zestawiając wykresy obok siebie i ustawiając zawijanie kolumn na 3:

![siatka wykresów fasetowych](../../../../../translated_images/pl/facet.491ad90d61c2a7cc.webp)

Poszukaj stanów o nietypowo dużej liczbie rodzin pszczelich lub wysokiej wydajności, a następnie sprawdź interesujące punkty w tabeli. Podobieństwo paneli nie dowodzi, że warunki się nie zmieniły.

## Wykresy z dwiema liniami

Wykres liniowy z **dwiema osiami** ma jedną wspólną oś poziomą, ale osobną skalę pionową dla każdej serii. Funkcje R `par()` oraz `plot()` pozwalają porównać łączną liczbę rodzin pszczelich z wydajnością na rodzinę, które są wyrażone w różnych jednostkach. Odczytuj każdą linię względem jej własnej, opisanej osi:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![nałożone wykresy](../../../../../translated_images/pl/dual-line.fc4665f360a54018.webp)

Osie mają niezależnie dobrane skale; ich przecięcia nie oznaczają równych wartości ani związku przyczynowego. Zamiast tego wypróbuj osobne wykresy ustawione pionowo jeden nad drugim. Powyższe historyczne obrazy pochodzą sprzed dodania jawnych sum i wykresów punktowych z fasetami: interpretuj aktualny kod, okres 1998–2012 oraz zmienny zakres raportowania stanów, a nie obecny stan zdrowia pszczół.

Dalej, pszczoły!!

🐝❤️

## 🚀 Wyzwanie

W tej lekcji poznano inne zastosowania wykresów punktowych i siatek wykresów liniowych, w tym siatek wykresów fasetowych. Podejmij wyzwanie i utwórz siatkę wykresów fasetowych z użyciem innego zbioru danych, być może takiego, z którego korzystano przed tymi lekcjami. Zwróć uwagę, ile czasu zajmuje jej utworzenie i jak ważne jest staranne dobranie liczby siatek do narysowania przy użyciu tych technik.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Powtórka i samodzielna nauka

Wykresy liniowe mogą być proste albo dość złożone. Poczytaj trochę w [dokumentacji ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) o różnych sposobach ich tworzenia. Spróbuj wzbogacić wykresy liniowe utworzone w tej lekcji o inne metody opisane w dokumentacji.

## Zadanie

[Zajrzyj do ula](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->