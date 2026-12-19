# Wizualizacja zależności: wszystko obout Honey 🍯

|![ Sketchnnotatka autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Wizualizacja zależności — _notatka autorstwa [@nitya](https://twitter.com/nitya)_ |

Kontynuując przykłady związane z przyrodą, przyjrzyj się zależnościom między produkcją miodu, liczbą kolonii, wydajnością i ceną, korzystając ze zbioru danych opracowanego na podstawie danych [Departamentu Rolnictwa Stanów Zjednoczonych](https://www.nass.usda.gov/About_NASS/index.php). Wiersze opisują stany i lata, a nie odmiany miodu.

Ten historyczny zbiór danych zawiera 626 obserwacji z 44 stanów USA z lat 1998–2012, po jednym wierszu dla każdego stanu raportującego dane w danym/roku. Zakres danych różni się w zależności od roku. Ceny podano w nominalnych USD za funt (bez korekty o inflację); produkcję mierzy się w funtach, a wydajność — w funtach na kolonię. Te obserwacje mogą ujawnić korelacje, ale nie pozwalają ustalić przyczyn zmian w kondycji pszczół ani opisać obecnej sytuacji.

Możesz sprawdzić, jak produkcja i cena zmieniają się w obrębie jednego stanu, albo porównać wydajność na kolonię w różnych stanach. Ten okres pokrywa się z doniesieniami o [zespole masowego ginięcia rodzin pszczelich](https://npic.orst.edu/envir/ccd.html), ale ten zbiór danych nie zawiera bezpośrednich pomiarów tego zjawiska, chorób ani kondycji poszczególnych pszczół.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Na tej lekcji możesz użyć biblioteki Seaborn, którą znasz już z wcześniejszych zajęć, do wizualizacji zależności między zmiennymi. Szczególnie przydatna jest `relplot` funkcja, która pozwala szybko wizualizować „[zależności statystyczne](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)” za pomocą wykresów punktowych i liniowych, ułatwiając analitykowi danych zrozumienie powiązań między zmiennymi.

## Wykresy punktowe

Użyj wykresu punktowego, aby pokazać, jak z roku na rok zmieniała się cena miodu w poszczególnych stanach. Seaborn, używając `relplot`, wygodnie grupuje dane według stanu i wyświetla punkty danych zarówno dla danych kategorialnych, jak i liczbowych. 

Zacznijmy od zaimportowania danych i Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Zwróć uwagę, że dane o miodzie zawierają kilka interesujących kolumn, między innymi rok i cenę za funt. Przyjrzyjmy się tym danym w podziale na stany USA:

| stan | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | rok |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Utwórz podstawowy wykres punktowy, aby pokazać zależność między ceną miodu za funt a stanem USA, z którego pochodzi. Ustaw odpowiednią wysokość `y` osi, aby wyświetlić wszystkie stany:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![wykres punktowy 1](../../../../translated_images/pl/scatter1.5e1aa5fd6706c5d1.webp)

Teraz przedstaw te same dane, używając palety barw kojarzących się z miodem, aby pokazać zmiany ceny na przestrzeni lat. Możesz to zrobić, dodając parametr „hue”, który pozwoli zobrazować zmiany z roku na rok:

> ✅ W przypadku wartości uporządkowanych, takich jak rok, wybierz paletę sekwencyjną z wyraźnym przejściem od jasnych do ciemnych barw. Zobacz [przewodnik Seaborn po paletach kolorów](https://seaborn.pydata.org/tutorial/color_palettes.html). Pozostaw legendę i alternatywę tabelaryczną; kolor sam w sobie nie jest dostępny dla wszystkich czytelników.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![wykres punktowy 2](../../../../translated_images/pl/scatter2.c0041a58621ca702.webp)

Sprawdź rzeczywiste wartości dla wybranego stanu, zamiast polegać wyłącznie na kolorach. Nominalna cena w Arizonie pod koniec badanego okresu jest wyższa niż na jego początku, ale nie rośnie każdego roku:

| stan | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | rok |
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


Rok można też zakodować rozmiarem punktów zamiast kolorem. Większe punkty oznaczają późniejsze lata, a nie wyższe ceny; położenie w poziomie nadal pokazuje cenę. Legenda rozmiarów ułatwia czytelnikom rozróżnienie obu sposobów kodowania:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Widać, że punkty stopniowo zwiększają rozmiar.

![wykres punktowy 3](../../../../translated_images/pl/scatter3.3c160a3d1dcb36b3.webp)

Czy zmiany w produkcji mogą pomóc wyjaśnić wzorce cen? To pytanie do zbadania, a nie gotowy wniosek. Same te dane nie pozwalają rozdzielić wpływu podaży, popytu, inflacji, zmian w raportowaniu ani czynników środowiskowych. Zacznij od porównania podsumowań rocznych.

## Wykresy liniowe

Pytanie: Czy cena miodu za funt wyraźnie rośnie z roku na rok? Najłatwiej to sprawdzić, tworząc pojedynczy wykres liniowy:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Średnia cena w stanach zasadniczo rośnie w całym badanym okresie, ale nie w każdym roku. Na przykład wzrasta z około $1.37/za funt w 2002 r. do $1.49/za funt w 2003 r., po czym spada do $1.28/za funt w 2004 r. Zmienia się też liczba stanów raportujących dane — w 2004 r. spada z 44 do 41.

![wykres liniowy 1](../../../../translated_images/pl/line1.f36eb465229a3b1f.webp)

✅ Przed utworzeniem wykresu jawnie agregujemy dane: `mean_price` to nieważona średnia cen raportowanych przez stany, a nie średnia krajowa ważona wielkością produkcji. `totalprod` i `numcol` to sumy dla stanów raportujących dane. `yieldpercol` to całkowita produkcja podzielona przez łączną liczbę kolonii (wydajność ważona liczbą kolonii). `estimator=None, errorbar=None` zapobiega ponownej agregacji lub dodaniu bootstrapowego przedziału ufności. Przedział wokół średniej dla stanów nie wyrażałby niepewności dotyczącej sumy krajowej. Zobacz [samouczek Seaborn dotyczący zależności](https://seaborn.pydata.org/tutorial/relational.html).

Czy produkcja miodu w stanach raportujących dane wzrosła, czy spadła w latach 2002–2003? Porównaj sumy roczne:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![wykres liniowy 2](../../../../translated_images/pl/line2.a5b3493dc01058af.webp)

Produkcja wzrosła ze 171 265 000 lb w 2002 r. do 181 372 000 lb w 2003 r.; w obu latach dane raportowały 44 stany. W tym okresie wzrosły zarówno produkcja, jak i średnia cena w stanach, więc proste wyjaśnienie „mniejsza produkcja oznacza wyższą cenę” nie pasuje do tego porównania.

To porównanie nie pozwala ustalić przyczyny zmiany ceny. Następnie przyjrzyj się obserwacjom dla poszczególnych stanów, aby sprawdzić, jakie wzorce skrywają sumy roczne.

## Siatki wykresów

Siatka **wykresów** powiela ten sam wykres w osobnych panelach dla grup obserwacji. Tutaj każdy panel przedstawia jeden rok, z tymi samymi zmiennymi i skalami osi, co ułatwia porównania. Piętnaście paneli rocznych to już dużo: nie dziel danych jednocześnie według stanu i roku, chyba że czytelnicy nadal będą w stanie zrozumieć wynik.

Utwórz siatkę wykresów, nadal korzystając z `relplot` zgodnie z zaleceniami [dokumentacji Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Każdy punkt to obserwacja dla stanu i/roku. Nie łącz linią różnych stanów — na tej osi nie mają naturalnej kolejności. Porównaj wydajność i liczbę kolonii w każdym roku, układając po trzy panele w rzędzie:

![siatka wykresów](../../../../translated_images/pl/facet.6a34851dcd540050.webp)

Poszukaj stanów o nietypowo dużej liczbie kolonii lub wysokiej wydajności, a interesujące punkty sprawdź w tabeli. Podobieństwo paneli nie dowodzi, że warunki się nie zmieniły.

## Wykresy z dwiema liniami

Wykres **liniowy z dwiema osiami** ma jedną wspólną oś poziomą, ale osobną skalę pionową dla każdej serii. Funkcja Matplotliba [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) pozwala porównać całkowitą liczbę kolonii z wydajnością na kolonię, wyrażonymi w różnych jednostkach. Odczytuj każdą linię względem właściwej, opisanej osi:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![wykresy nałożone na siebie](../../../../translated_images/pl/dual-line.a4c28ce659603fab.webp)

Osie mają niezależnie dobrane skale: przecięcia linii nie oznaczają równych wartości ani związku przyczynowego. Mniej dwuznaczną alternatywą mogą być osobne, wyrównane pionowo wykresy. Powyższe obrazy historyczne przedstawiają wcześniejsze wersje; aktualne, wykonywalne przykłady pokazują teraz jawne sumy dla stanów raportujących dane, wydajność ważoną i wykresy punktowe w układzie fasetowym. Interpretuj wyłącznie dane z lat 1998–2012 i sprawdź `annual['states']` zmiany w zakresie danych.

Naprzód, pszczoły!!

🐝❤️

## 🚀 Wyzwanie

Na tej lekcji poznano kolejne zastosowania wykresów punktowych i siatek wykresów liniowych, w tym siatki fasetowe. Podejmij wyzwanie i utwórz siatkę fasetową z użyciem innego zbioru danych, być może takiego, z którego korzystano przed tymi lekcjami. Zwróć uwagę, ile czasu zajmuje jej utworzenie i jak ważne jest, by starannie dobrać liczbę siatek do narysowania przy użyciu tych technik.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Powtórka i samodzielna nauka

Wykresy liniowe mogą być proste lub dość złożone. Przeczytaj trochę [dokumentacji Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) o różnych sposobach ich tworzenia. Spróbuj rozbudować wykresy liniowe utworzone na tej lekcji, wykorzystując inne metody opisane w dokumentacji.

## Zadanie

[Zajrzyj do ula](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->