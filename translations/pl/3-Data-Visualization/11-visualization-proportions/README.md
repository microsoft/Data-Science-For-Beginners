# Wizualizacja proporcji

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Wizualizacja proporcji — _Sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |

Na tej lekcji zwizualizujesz **proporcje**: liczebności kategorii podzielone przez łączną liczbę obserwacji. Zbiór danych dotyczący grzybów z rodzaju Agaricus/i Lepiota zawiera 8124 hipotetyczne próbki z 23 kolumnami. Liczba wierszy nie oznacza liczby odrębnych gatunków ani nie jest szacunkiem ich liczebności w przyrodzie.

Te próbki służą do nauki analizy danych, a nie do rozstrzygania, czy prawdziwy grzyb nadaje się do jedzenia. Porównasz trzy sposoby przedstawiania części całości:

- Wykresy kołowe 🥧
- Wykresy pierścieniowe 🍩
- Wykresy wafelkowe 🧇

> 💡 Skorzystaj z przykładów Matplotlib i PyWaffle z tej lekcji, aby poznać zbiór danych dotyczący grzybów. Repozytorium Microsoftu [Charticulator](https://github.com/microsoft/charticulator) zostało zarchiwizowane; zawarte w nim historyczne samouczki nie są wymaganą ani aktualizowaną ścieżką nauki.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Poznaj swoje grzyby 🍄

Grzyby są bardzo interesujące. Zaimportujmy zbiór danych, aby go zbadać:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Wyświetlona zostaje tabela zawierająca ciekawe dane do analizy:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Trujący | Wypukły    | Gładka      | Brązowy     | Siniaki | Ostry | Wolne            | Gęste        | Wąskie    | Czarny      | Powiększający się   | Równy      | Gładka                   | Gładka                   | Biały                  | Biały                  | Częściowy   | Biały      | Jeden         | Wiszący   | Czarny             | Rozproszone  | Miejski   |
| Jadalny    | Wypukły    | Gładka      | Żółty    | Siniaki | Migdałowy  | Wolne            | Gęste        | Szerokie     | Czarny      | Powiększający się   | Maczugowaty       | Gładka                   | Gładka                   | Biały                  | Biały                  | Częściowy   | Biały      | Jeden         | Wiszący   | Brązowy             | Liczne   | Trawy |
| Jadalny    | Dzwonkowaty      | Gładka      | Biały     | Siniaki | Anyżowy   | Wolne            | Gęste        | Szerokie     | Brązowy      | Powiększający się   | Maczugowaty       | Gładka                   | Gładka                   | Biały                  | Biały                  | Częściowy   | Biały      | Jeden         | Wiszący   | Brązowy             | Liczne   | Łąki |
| Trujący | Wypukły    | Łuskowata       | Biały     | Siniaki | Ostry | Wolne            | Gęste        | Wąskie    | Brązowy      | Powiększający się   | Równy      | Gładka                   | Gładka                   | Biały                  | Biały                  | Częściowy   | Biały      | Jeden         | Wiszący   | Czarny             | Rozproszone  | Miejski   |

Kolumny opisują kategorie za pomocą tekstu. Aby narysować wykres proporcji, policz wiersze w każdej kategorii; nie musisz przypisywać arbitralnych liczb nazwom kategorii. W wykorzystywanym w kursie profilu dydaktycznym pandas 2.3 te kolumny tekstowe mają typ `object` dtype (typ danych):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Wynik:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Nowsze wersje pandas mogą zamiast tego wnioskować dedykowany typ string, więc powyższa lista może się różnić. Poniższa opcjonalna konwersja zmienia wykryte kolumny tekstowe na typ pandas `category` dtype; kroki zliczania działają zarówno w przypadku kolumn tekstowych, jak i kategorialnych.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` to nowe podsumowanie pogrupowane według klasy jadalności i/klasy trujących; oryginalne wiersze w `mushrooms` pozostają dostępne. `count()` zlicza niebrakujące wpisy w każdej kolumnie. W tym przypadku te liczby są zgodne, ponieważ kolumny użyte do utworzenia wykresów nie zawierają brakujących wpisów.


| Klasa | Liczba próbek | Udział z 8124 próbek |
| --- | ---: | ---: |
| Jadalny | 4,208 | 51.8% |
| Trujący | 3,916 | 48.2% |

Ta zwięzła tabela podsumowuje liczebności wykorzystane poniżej. Kolumna źródłowa `population` zawiera etykiety kategorii, takie jak „Scattered”; `edibleclass['population']` zawiera **liczbę niebrakujących wpisów,**, a nie zmierzoną populację grzybów.

Jeśli użyjesz kolejności przedstawionej w tej tabeli do utworzenia etykiet kategorii klas, możesz zbudować wykres kołowy:

## Wykresy kołowe!

Wykres **kołowy** dzieli okrąg na wycinki proporcjonalne do liczebności. Używaj kategorii, które wzajemnie się wykluczają i łącznie tworzą określoną całość. Umieść obok wykresu tabelę liczebności, aby czytelnicy nie musieli szacować wartości na podstawie kątów wycinków.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

I voilà — wykres kołowy pokazujący proporcje tych danych w podziale na dwie klasy grzybów. Bardzo ważne jest prawidłowe ustawienie kolejności etykiet, zwłaszcza w tym przypadku, dlatego koniecznie sprawdź kolejność, w jakiej tworzona jest tablica etykiet!

![wykres kołowy](../../../../translated_images/pl/pie1-wb.e201f2fcc3354131.webp)

## Wykresy pierścieniowe!

Nieco ciekawszą wizualnie odmianą wykresu kołowego jest wykres pierścieniowy, czyli wykres kołowy z otworem pośrodku. Przyjrzyjmy się naszym danym za pomocą tej metody.

Przyjrzyj się różnym siedliskom, w których rosną grzyby:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Tutaj grupujesz dane według siedliska. Wymieniono ich 7, więc użyj ich jako etykiet wykresu pierścieniowego:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![wykres pierścieniowy](../../../../translated_images/pl/donut-wb.be3c12a22712302b.webp)

Ten kod nakłada biały okrąg na środek wykresu kołowego. Zmień `0.40` aby dostosować promień otworu, a nie leżące u jego podstaw proporcje. W przypadku siedmiu kategorii oznaczenie ich na poziomym wykresie słupkowym często ułatwia porównywanie niż przedstawianie ich jako wycinków.

Wykresy pierścieniowe można dostosować na kilka sposobów, zmieniając etykiety. Dla czytelności można w szczególności wyróżnić etykiety. Więcej informacji znajdziesz w [dokumentacji](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Skoro wiesz już, jak grupować dane, a następnie przedstawiać je na wykresie kołowym lub pierścieniowym, możesz poznać inne rodzaje wykresów. Wypróbuj wykres wafelkowy — to po prostu inny sposób przedstawiania liczebności.

## Wykresy wafelkowe!

Wykres „wafelkowy” przedstawia proporcje jako siatkę kwadratów. Użyj [PyWaffle](https://pywaffle.readthedocs.io/) z [współdzielonego środowiska kursowego](../../INSTALLATION.md); przygotuj je przed otwarciem notatnika, zamiast instalować pakiety w komórkach analizy.

Wybierz część danych do pogrupowania:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Utwórz wykres wafelkowy, tworząc etykiety, a następnie grupując dane:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Każda z 1000 płytek reprezentuje około 0,1% obserwacji. Zaokrąglenie dokładnych przydziałów w dół i przypisanie pozostałych płytek kategoriom z największymi częściami ułamkowymi pozwala uzyskać dokładnie 1000 płytek; udział każdej kategorii różni się od jej dokładnego udziału o mniej niż jedną płytkę. Etykiety i kolory odpowiadają tym samym indeksom kategorii, więc nie mogą się niepostrzeżenie rozminąć. Te hipotetyczne próbki służą do analizy, a nie do oceny, czy grzyby są jadalne.

![wykres wafelkowy](../../../../translated_images/pl/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle obsługuje również ikony z dołączonych zasobów Font Awesome; dostępne ikony zależą od zainstalowanej wersji. Jeśli wypróbujesz ikony, zachowaj jednakowy ich rozmiar i podaj liczebności lub wartości procentowe w tekście, zamiast polegać wyłącznie na kolorze.

Poznałeś trzy sposoby przedstawiania części całości. Zanim wybierzesz jeden z nich, sprawdź, czy kategorie się nie pokrywają i czy ich liczebności sumują się do podanej wartości całkowitej. Udostępnij dokładne liczebności i wybierz wykres słupkowy, jeśli precyzyjne porównania są ważniejsze niż przedstawienie części i całości.

## 🚀 Wyzwanie

Użyj Matplotlib, aby porównać te same liczebności kategorii na wykresie kołowym i słupkowym. Zadbaj o spójne etykiety i kolory kategorii, a następnie wyjaśnij, na którym wykresie łatwiej porównywać niewielkie różnice.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Powtórka i samodzielna nauka

Czasami trudno zdecydować, kiedy użyć wykresu kołowego, pierścieniowego lub wafelkowego. Oto kilka artykułów na ten temat:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Poszukaj dodatkowych informacji, które pomogą Ci podjąć tę trudną decyzję.

## Zadanie

[Wypróbuj w Excelu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->