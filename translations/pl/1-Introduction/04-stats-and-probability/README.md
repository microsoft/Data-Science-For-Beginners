# Krótkie wprowadzenie do statystykics and Probability

|![ Snotatka wizualna autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statystyka i prawdopodobieństwo — _Notatka wizualna autorstwa [@nitya](https://twitter.com/nitya)_ |

Teoria statystyki i prawdopodobieństwa to dwie ściśle powiązane dziedziny matematyki, które mają duże znaczenie w nauce o danych. Można pracować z danymi bez dogłębnej znajomości matematyki, ale warto znać przynajmniej podstawowe pojęcia. Poniżej przedstawiamy krótkie wprowadzenie, które pomoże Ci zacząć.

[![Film wprowadzający](../../../../translated_images/pl/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Cele nauki i wymagania wstępne

Korzystaj ze średnich i wykresów, aby podsumowywać dane, ostrożnie interpretuj przedziały ufności i wartości p oraz odróżniaj korelację liniową od związku przyczynowego. Do lektury wystarczy znajomość lekcji 03 i podstaw arytmetyki. Aby poćwiczyć w Pythonie, skorzystaj z głównego [przewodnika instalacji](../../INSTALLATION.md) i uruchom główny notatnik w tym katalogu (zadanie referencyjne z `solution`).

## [Test przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Prawdopodobieństwo i zmienne losowe

**Prawdopodobieństwo** to liczba z przedziału od 0 do 1, która określa, jak prawdopodobne jest **zdarzenie** . Definiuje się je jako liczbę wyników sprzyjających (danemu zdarzeniu), podzieloną przez łączną liczbę wyników, przy założeniu, że wszystkie wyniki są jednakowo prawdopodobne. Na przykład przy rzucie kostką prawdopodobieństwo wyrzucenia liczby parzystej wynosi 3/6 = 0.5.

Mówiąc o zdarzeniach, używamy **zmiennych losowych**. Na przykład zmienna losowa reprezentująca wynik rzutu kostką może przyjmować wartości od 1 do 6. Zbiór liczb od 1 do 6 nazywamy **przestrzenią zdarzeń elementarnych**. Możemy mówić o prawdopodobieństwie, że zmienna losowa przyjmie określoną wartość, na przykład P(X=3)=1/6.

Zmienną losową z poprzedniego przykładu nazywamy **dyskretną**, ponieważ ma przeliczalną przestrzeń zdarzeń elementarnych, czyli składa się z oddzielnych wartości, które można wyliczyć. Zdarza się, że przestrzenią zdarzeń elementarnych jest przedział liczb rzeczywistych lub cały zbiór liczb rzeczywistych. Takie zmienne nazywamy **ciągłymi**. Dobrym przykładem jest czas przyjazdu autobusu.

## Rozkład prawdopodobieństwa

W przypadku dyskretnych zmiennych losowych łatwo opisać prawdopodobieństwo każdego zdarzenia za pomocą funkcji P(X). Dla każdej wartości *s* z przestrzeni zdarzeń elementarnych *S* funkcja przypisuje liczbę od 0 do 1, a suma wszystkich wartości P(X=s) dla wszystkich zdarzeń wynosi 1.

Najbardziej znanym rozkładem dyskretnym jest **rozkład jednostajny**, w którym przestrzeń zdarzeń elementarnych zawiera N elementów, a prawdopodobieństwo każdego z nich wynosi 1/N. 

Trudniej opisać rozkład prawdopodobieństwa zmiennej ciągłej, której wartości pochodzą z pewnego przedziału [a,b]lub z całego zbioru liczb rzeczywistych &Ropf;. Rozważmy czas przyjazdu autobusu. W rzeczywistości prawdopodobieństwo, że autobus przyjedzie w dokładnie określonym momencie *t*, wynosi 0!

> Wiemy już, że zdarzenia o prawdopodobieństwie równym 0 zachodzą — i to bardzo często! na przykład za każdym razem, gdy przyjeżdża autobus!

Możemy mówić tylko o prawdopodobieństwie, że zmienna przyjmie wartość z danego przedziału, np. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). W tym przypadku rozkład prawdopodobieństwa opisuje **funkcja gęstości prawdopodobieństwa** p(x), taka że

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/pl/probability-density.a8aad29f17a14afb.webp)
  
Ciągłym odpowiednikiem rozkładu jednostajnego jest rozkład **jednostajny ciągły**, określony na skończonym przedziale. Prawdopodobieństwo, że wartość X znajdzie się w przedziale o długości l, jest proporcjonalne do l i rośnie aż do 1.

Innym ważnym rozkładem jest **rozkład normalny**, który omówimy dokładniej poniżej.

## Średnia, wariancja i odchylenie standardowe

Załóżmy, że obserwujemy n wartości zmiennej losowej X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Ich **średnia** (czyli **średnia arytmetyczna**) wynosi (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Średnia populacji nazywana jest również **wartością oczekiwaną**, oznaczaną jako **E**(X). Przy odpowiednich założeniach dotyczących próbkowania średnia z próby zbliża się do tej wartości oczekiwanej wraz ze wzrostem próby; do tych założeń wrócimy przy omawianiu prawa wielkich liczb.

> Można wykazać, że dla dowolnego rozkładu dyskretnego o wartościach {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} i odpowiadających im prawdopodobieństwach p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, wartość oczekiwana wynosi E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Aby określić rozproszenie wartości, możemy obliczyć wariancję &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, gdzie &mu; jest średnią ciągu. Wartość &sigma; nazywa się **odchyleniem standardowym**, a &sigma;<sup>2</sup> nazywa się **wariancją**.

Ten wzór opisuje wariancję zaobserwowanych wartości (domyślna wartość NumPy). Przy szacowaniu wariancji populacji na podstawie próby użyj wariancji z próby, której mianownikiem jest `n - 1`; pandas `var()` i `std()` domyślnie stosują tę konwencję. Wariancja ma jednostki podniesione do kwadratu, a odchylenie standardowe — jednostki pierwotne.

## Dominanta, mediana i kwartyle

Czasami średnia nie oddaje dobrze wartości „typowej”: kilka skrajnych obserwacji może znacznie ją przesunąć. Wartość **mediana** to środkowa wartość po uporządkowaniu danych; przy parzystej liczbie obserwacji zwykle obliczamy średnią z dwóch środkowych wartości. Co najmniej połowa obserwacji jest nie większa od mediany, a co najmniej połowa jest nie mniejsza, z uwzględnieniem remisów.

Aby lepiej zrozumieć rozkład danych, warto omówić **kwartyle**:

* Pierwszy kwartyl, czyli Q1, to wartość, poniżej której znajduje się 25% danych
* Trzeci kwartyl, czyli Q3, to wartość, poniżej której znajduje się 75% danych

Zależność między medianą a kwartylami można przedstawić graficznie na wykresie zwanym **wykresem pudełkowym**:

<img src="../../../../translated_images/pl/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Obliczamy tu również **rozstęp międzykwartylowy** IQR=Q3-Q1, a także tak zwane **wartości odstające** — wartości leżące poza granicami [Q1-1.5*IQR,Q3+1.5*IQR].

Moda **dominanta** to najczęściej obserwowana wartość; jest przydatna w przypadku danych kategorycznych, takich jak ulubione kolory. Jeśli czerwony zakodujemy jako 1, a niebieski jako 2, średnia tych kodów nie określa sensownej ulubionej barwy — kody są arbitralnymi etykietami. Dominanta wskazuje najpopularniejszy kolor. Jeśli dwa lub więcej kolorów ma taką samą, najwyższą liczbę wystąpień, występuje kilka dominant.

## Dane z rzeczywistego świata

Analizowane przez nas dane z rzeczywistego świata często nie są zmiennymi losowymi w ścisłym sensie, ponieważ nie przeprowadzamy eksperymentów o nieznanym wyniku. Rozważmy na przykład drużynę baseballową i dane o jej zawodnikach, takie jak wzrost, waga i wiek. Liczby te nie są dokładnie losowe, ale nadal możemy stosować te same pojęcia matematyczne. Na przykład ciąg wag osób można potraktować jako ciąg wartości pochodzących z pewnej zmiennej losowej. Poniżej znajduje się zestaw wag rzeczywistych zawodników baseballu z [Major League Baseball](http://mlb.mlb.com/index.jsp), zaczerpnięty z [tego zbioru danych](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (dla wygody pokazujemy tylko pierwsze 20 wartości):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Uwaga**: Przykład pracy z tym zbiorem danych można znaleźć w [towarzyszącym notatniku](notebook.ipynb). W tej lekcji znajdziesz również kilka zadań, które możesz rozwiązać, dodając kod do tego notatnika. Jeśli nie wiesz, jak pracować z danymi, nie martw się — później wrócimy do pracy z danymi w Pythonie. Jeśli nie wiesz, jak uruchamiać kod w Jupyter Notebook, zajrzyj do [tego artykułu](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Oto wykres pudełkowy przedstawiający średnią, medianę i kwartyle dla naszych danych:

![Wykres pudełkowy wag](../../../../translated_images/pl/weight-boxplot.1dbab1c03af26f8a.webp)

Ponieważ nasze dane zawierają informacje o różnych **pozycjach zawodników**, możemy też sporządzić wykres pudełkowy dla poszczególnych pozycji, aby zobaczyć, jak różnią się wartości parametrów. Tym razem przyjrzymy się wzrostowi:

![Wykres pudełkowy według pozycji](../../../../translated_images/pl/boxplot_byrole.036b27a1c3f52d42.webp)

Wykres sugeruje, że w tej próbie zawodnicy grający na pierwszej bazie są przeciętnie wyżsi niż zawodnicy z drugiej bazy. Później sprawdzimy tę różnicę w bardziej formalny sposób, omawiając założenia i ograniczenia takiego porównania.

> Model probabilistyczny może pomóc nam rozumować o obserwacjach, ale musimy wziąć pod uwagę sposób zebrania danych. Obserwacje mogą być zależne lub niereprezentatywne. Samo zastosowanie metody statystycznej nie sprawia, że prognoza jest wiarygodna.

Aby sprawdzić, jak wygląda rozkład naszych danych, możemy narysować wykres zwany **histogramem**. Na osi X znajdą się różne przedziały wag, tak zwane (zwane **koszykami**), a oś pionowa pokaże, ile razy próba naszej zmiennej losowej mieściła się w danym przedziale. 

![Histogram danych z rzeczywistego świata](../../../../translated_images/pl/weight-histogram.bfd00caf7fc30b14.webp)

Na histogramie widać, że wszystkie wartości skupiają się wokół pewnej średniej wagi, a im dalej od tej wagi, tym rzadziej występują wartości z danego zakresu. Innymi słowy, bardzo mało prawdopodobne jest, aby waga zawodnika baseballu znacznie różniła się od średniej. Wariancja wag pokazuje, jak bardzo mogą się one różnić od średniej.

> Inna populacja, na przykład studenci, może mieć inną średnią, wariancję **i kształt rozkładu**. Model wytrenowany na danych zawodników baseballu nie musi nadawać się do tej populacji. Dlatego warto sprawdzić, kto jest reprezentowany w zbiorze danych.
>
## Rozkład normalny

Rozkład wag przedstawiony powyżej jest bardzo typowy. Wiele pomiarów z rzeczywistego świata ma podobny rozkład, choć z inną średnią i wariancją. Rozkład ten nazywa się **rozkładem normalnym**, i odgrywa bardzo ważną rolę w statystyce.

Rozkład normalny jest użytecznym przybliżeniem dla niektórych pomiarów, ale nie oznacza to, że wszystkie pomiary podlegają temu rozkładowi. Po sprawdzeniu, czy takie przybliżenie jest odpowiednie, możemy symulować wagi przy użyciu zaobserwowanej średniej i odchylenia standardowego:

```python
samples = np.random.normal(mean,std,1000)
``` 

Jeśli sporządzimy histogram wygenerowanych próbek, zobaczymy obraz bardzo podobny do przedstawionego powyżej. Zwiększając liczbę próbek i przedziałów, możemy uzyskać wykres rozkładu normalnego bliższy idealnemu:

![Rozkład normalny o średniej=0 i odch. stand.=1](../../../../translated_images/pl/normal-histogram.dfae0d67c202137d.webp)

*Rozkład normalny o średniej=0 i odch. stand.=1*

## Przedziały ufności

Mówiąc o wagach zawodników baseballu, zakładamy istnienie pewnej **zmiennej losowej W** odpowiadającej idealnemu rozkładowi prawdopodobieństwa wag wszystkich zawodników baseballu (zwanej **populacją**). Nasz ciąg wag odpowiada podzbiorowi wszystkich zawodników baseballu, który nazywamy **próbą**. Ciekawe pytanie brzmi: czy możemy poznać parametry rozkładu W, czyli średnią i wariancję populacji?

Najprostszym rozwiązaniem byłoby obliczenie średniej i wariancji naszej próby. Może się jednak zdarzyć, że próba losowa nie odzwierciedla dokładnie całej populacji. Dlatego warto mówić o **przedziale ufności**.

> Przedział ufności **95%** wyznacza się za pomocą procedury, która przy jej założeniach obejmuje ustaloną średnią populacji w około 95% powtarzanych, niezależnych prób. Nie oznacza to, że 95% zawodników mieści się w przedziale ani że istnieje 95-procentowe prawdopodobieństwo, że już obliczony przedział zawiera średnią.

W kolejnych próbach zmieniają się średnia z próby i granice przedziału; średnia populacji &mu; pozostaje niezmienna. Potrzebujemy reprezentatywnego sposobu próbkowania i odpowiednich założeń o niezależności. Wąski przedział nie skoryguje błędu systematycznego w doborze próby.

W notatniku zastosowano **przedział t-Studenta**. Dla niezależnych obserwacji o rozkładzie normalnym standaryzowana średnia z próby, obliczona z użyciem oszacowanego odchylenia standardowego, ma rozkład t-Studenta. W przypadku innych populacji może to być tylko przybliżenie; należy uwzględnić liczebność próby, skośność i zależności.

> **Ciekawostka**: Rozkład t-Studenta zawdzięcza nazwę matematykowi Williamowi Sealy'emu Gossetowi, który opublikował swoją pracę pod pseudonimem „Student”. Pracował on w browarze Guinnessa i, według jednej z wersji, pracodawca nie chciał, aby opinia publiczna wiedziała, że do oceny jakości surowców wykorzystywano testy statystyczne.

Dla poziomu ufności p wybierz dodatni `(1+p)/2` kwantyl A rozkładu t-Studenta o `n-1` stopniach swobody. Przedział wynosi X&pm;A*D/&radic;n, gdzie X jest średnią z próby, a D odchyleniem standardowym z próby.

> **Uwaga**: Pomijamy również omówienie ważnego pojęcia [stopni swobody](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), które ma istotne znaczenie w przypadku rozkładu t-Studenta. Aby lepiej zrozumieć to pojęcie, możesz sięgnąć po bardziej szczegółowe podręczniki statystyki.

Przykład obliczania przedziałów ufności dla masy ciała i wzrostu znajduje się w [dołączonych notatnikach](notebook.ipynb).

| p | Średnia masa ciała |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Masy podano w funtach, a wzrost w calach. Dołączony plik TSV zawiera dane w kolejności: **najpierw wzrost, potem masa ciała**. Pominiemy jeden brakujący pomiar masy ciała, zamiast wymyślać wartość na podstawie poprzedniego zawodnika; do obliczenia tych przedziałów wykorzystano 1033 zaobserwowane wartości masy ciała.

Zauważ, że im większe prawdopodobieństwo ufności, tym szerszy przedział ufności. 

## Testowanie hipotez 

W naszym zbiorze danych o baseballistach występują różne pozycje zawodników, które można podsumować poniżej (zajrzyj do [dołączonego notatnika](notebook.ipynb) aby zobaczyć, jak można obliczyć tę tabelę):

| Pozycja | Wzrost | Masa ciała | Liczba |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Możemy zauważyć, że średni wzrost pierwszobazowych jest większy niż drugobazowych. Możemy więc ulec pokusie, by stwierdzić, że **pierwszobazowi są wyżsi od drugobazowych**.

> Takie stwierdzenie nazywamy **hipotezą**, ponieważ nie wiemy, czy jest ono prawdziwe, czy nie.

Nie zawsze jednak jest oczywiste, czy możemy wyciągnąć taki wniosek. Z powyższych rozważań wiemy, że każda średnia ma przypisany przedział ufności, a zatem ta różnica może być jedynie błędem statystycznym. Potrzebujemy bardziej formalnej metody sprawdzenia naszej hipotezy.

Obliczmy osobno przedziały ufności dla wzrostu pierwszo- i drugobazowych:

| Poziom ufności | Pierwszobazowi | Drugobazowi |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Przedstawione przedziały się nie pokrywają, co sugeruje różnicę. Porównywanie osobnych przedziałów nie jest tym samym co testowanie różnicy, a żadna z tych metod nie dowodzi twierdzenia dotyczącego każdego zawodnika ani całej populacji.

Mówiąc ściślej, chcemy sprawdzić, czy **dwa rozkłady prawdopodobieństwa są takie same**, lub przynajmniej mają takie same parametry. W zależności od rozkładu należy zastosować różne testy. Jeśli wiemy, że nasze rozkłady są normalne, możemy użyć **[testu t-Studenta](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Tutaj stosujemy **test t Welcha dla dwóch prób**, który nie zakłada równych wariancji w populacjach. Jego hipoteza zerowa zakłada, że średnie wzrostu w obu populacjach są równe. Statystyka t wyraża zaobserwowaną różnicę średnich w odniesieniu do oszacowanego błędu standardowego.

funkcja biblioteki SciPy `ttest_ind(..., equal_var=False)` zwraca statystykę t i dwustronną wartość p. Wartość p to prawdopodobieństwo, **przy założeniu prawdziwości hipotezy zerowej i spełnienia założeń testu,**, uzyskania wyniku co najmniej tak skrajnego jak zaobserwowany. Nie jest to prawdopodobieństwo, że hipoteza zerowa jest prawdziwa. Przed testowaniem wybierz poziom istotności i podaj różnicę w calach, a także wartość p.

Na przykład porównanie wzrostu pierwszo- i drugobazowych daje następujące wyniki: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Mała wartość p stanowi dowód przeciwko równości średniego wzrostu przy założeniach testu. W tej próbie średni wzrost pierwszobazowych jest o około 2,64 cala większy. To porównanie obserwacyjne nie dowodzi, że gra na danej pozycji powoduje różnicę wzrostu.

Istnieją też inne rodzaje hipotez, które możemy chcieć testować, na przykład:

* Sprawdzenie, czy zaobserwowane dane są zgodne z określonym rozkładem; brak podstaw do odrzucenia hipotezy nie dowodzi, że ten rozkład jest prawdziwy.
* Testowanie średniej populacji względem określonej wartości
* Porównywanie średnich w kilku próbach (np. jaka jest różnica w poziomie szczęścia między różnymi grupami wiekowymi)

## Prawo wielkich liczb i centralne twierdzenie graniczne

Twierdzenie **centralne twierdzenie graniczne** wyjaśnia, dlaczego dla średnich pojawiają się przybliżenia rozkładem normalnym. Dla niezależnych, jednakowo rozłożonych obserwacji o skończonej średniej &mu; i skończonej dodatniej wariancji &sigma;<sup>2</sup>, standaryzowana średnia z próby zbliża się do rozkładu normalnego, gdy N rośnie. Przy dostatecznie dużym N średnia z próby `(X₁ + ... + Xₙ)/N` ma w przybliżeniu rozkład normalny o średniej &mu; i wariancji &sigma;<sup>2</sup>/N.

> Dotyczy to rozkładu wielokrotnie obliczanych średnich z prób, a nie rozkładu pierwotnych obserwacji. Bez dodatkowych warunków twierdzenie to nie ma zastosowania do dowolnych zależnych obserwacji ani rozkładów o nieskończonej wariancji.

Prawo **wielkich liczb** jest odrębnym wynikiem: przy odpowiednich założeniach średnia z próby zbliża się dowolnie mocno do &mu; wraz ze wzrostem liczebności próby. Nie gwarantuje ono dokładnej równości dla próby o skończonej liczebności.

## Kowariancja i korelacja

Jednym z zadań nauki o danych jest znajdowanie zależności między danymi. Mówimy, że dwa ciągi **korelują** gdy wykazują podobne zachowanie w tym samym czasie, tzn. albo rosną/lub spadają jednocześnie, albo jeden ciąg rośnie, gdy drugi maleje, i na odwrót. Innymi słowy, wydaje się, że między tymi ciągami istnieje pewna zależność.

> Sama korelacja nie dowodzi związku przyczynowego. Współzmienne, efekty selekcji i przypadek mogą prowadzić do zaobserwowanego związku. Zanim zinterpretujesz korelację, przedstaw dane na wykresie i sprawdź, jak zostały zebrane.

 Matematycznie głównym pojęciem opisującym zależność między dwiema zmiennymi losowymi jest **kowariancja**, obliczana następująco: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Obliczamy odchylenia obu zmiennych od ich wartości średnich, a następnie mnożymy te odchylenia. Jeśli obie zmienne odchylają się w tę samą stronę, iloczyn będzie zawsze dodatni, co da dodatnią kowariancję. Jeśli odchylenia zmieniają się niesynchronicznie (czyli jedna zmienna spada poniżej średniej, gdy druga rośnie powyżej średniej), zawsze otrzymamy liczby ujemne, których suma da ujemną kowariancję. Jeśli odchylenia nie są zależne, ich suma będzie w przybliżeniu równa zeru.

Kowariancja zależy od jednostek miary. Dzielenie przez oba odchylenia standardowe daje **współczynnik korelacji Pearsona**, z przedziału od -1 do 1, gdy wariancja obu zmiennych jest niezerowa. Wartości 1 i -1 oznaczają doskonałą dodatnią i ujemną zależność liniową; 0 oznacza brak zależności liniowej, **a nie niezależność**. Na przykład X i X² mogą mieć zerową korelację dla symetrycznego rozkładu X, a jednocześnie być zależne.

**Przykład**: Możemy obliczyć korelację między masą ciała a wzrostem baseballistów ze wspomnianego wyżej zbioru danych:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

W rezultacie otrzymujemy **macierz korelacji** taką jak ta:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> W macierzy korelacji C element C<sub>ij</sub> jest korelacją między zmiennymi S<sub>i</sub> i S<sub>j</sub>. Wartości na przekątnej wynoszą 1, jeśli zmienna ma niezerową wariancję i wystarczającą liczbę poprawnych obserwacji. W przypadku kolumn stałych lub zawierających zbyt mało obserwacji mogą pojawić się wartości nieokreślone (`NaN`) zamiast nich.

W naszym przypadku wartość 0,53 wskazuje na pewną korelację między masą ciała a wzrostem. Możemy również sporządzić wykres punktowy, przedstawiając jedną wartość względem drugiej, aby zobaczyć tę zależność:

![Zależność między masą ciała a wzrostem](../../../../translated_images/pl/weight-height-relationship.3f06bde4ca2aba99.webp)

> Więcej przykładów korelacji i kowariancji można znaleźć w [dołączonym notatniku](notebook.ipynb).

## Podsumowanie

W tej części poznaliśmy:

* podstawowe właściwości statystyczne danych, takie jak średnia, wariancja, moda i kwartyle
* różne rozkłady zmiennych losowych, w tym rozkład normalny
* sposób znajdowania korelacji między różnymi właściwościami
* sposób wykorzystania testów statystycznych do oceny dowodów na rzecz hipotez, bez twierdzenia, że stanowią one dowód rozstrzygający,
* sposób obliczania przedziałów ufności dla zmiennej losowej na podstawie próby danych

Choć z pewnością nie jest to wyczerpująca lista zagadnień z rachunku prawdopodobieństwa i statystyki, powinna wystarczyć, by dać ci dobry początek nauki tego kursu.

## 🚀 Wyzwanie

Użyj przykładowego kodu w notatniku, aby przetestować inne hipotezy: 

1. Pierwszobazowi są starsi niż drugobazowi
2. Pierwszobazowi są wyżsi niż trzeciobazowi
3. Zawodnicy na pozycji shortstop są wyżsi niż drugobazowi

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Powtórka i samodzielna nauka

Rachunek prawdopodobieństwa i statystyka to tak rozległe zagadnienia, że zasługują na osobny kurs. Jeśli chcesz zgłębić teorię, możesz sięgnąć po jedną z poniższych książek:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) z New York University ma świetne notatki z wykładów [Rachunek prawdopodobieństwa i statystyka dla nauki o danych](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (dostępna online)
1. [Peter i Andrew Bruce. Statystyka praktyczna dla specjalistów ds. nauki o danych.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[przykładowy kod w R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statystyka dla nauki o danych](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[przykładowy kod w R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Zadanie

[Małe badanie dotyczące cukrzycy](assignment.md)

## Podziękowania

Ta lekcja została przygotowana z ♥️ przez [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->