# Tworzenie znaczących wizualizacji

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Znaczące wizualizacje — _sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |

> „Jeśli będziesz torturować dane wystarczająco długo, wyznają wszystko” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jedną z podstawowych umiejętności analityka danych jest tworzenie znaczących wizualizacji, które pomagają znaleźć odpowiedzi na nurtujące pytania. Zanim zwizualizujesz dane, upewnij się, że zostały oczyszczone i przygotowane, tak jak w poprzednich lekcjach. Potem możesz zacząć decydować, jak najlepiej je zaprezentować.

W tej lekcji omówisz:

1. jak wybrać odpowiedni typ wykresu
2. jak unikać wprowadzających w błąd wykresów
3. jak pracować z kolorem
4. jak stylizować wykresy, aby były czytelne
5. kiedy animacja lub 3D pomagają, a kiedy zaciemniają obraz danych
6. jak tworzyć kreatywne wizualizacje

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Wybierz odpowiedni typ wykresu

W poprzednich lekcjach używano ggplot2 i base R do tworzenia wykresów. Wybierz [odpowiedni typ wykresu](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) do zadanego pytania, korzystając z tej tabeli:

| Cel:               | Użyj:                 |
| -------------------------- | ------------------------------- |
| Pokazanie trendów w danych na przestrzeni czasu | Wykresu liniowego                            |
| Porównanie kategorii         | Wykresu słupkowego z punktem odniesienia równym zero        |
| Porównanie sum i części   | Wykresu słupkowego lub skumulowanego wykresu słupkowego                |
| Pokazanie zależności         | Wykresu punktowego; użyj paneli, aby porównać grupy |
| Pokazanie rozkładów         | Histogramu, wykresu pudełkowego lub skrzypcowego          |
| Pokazanie proporcji           | Wykresu słupkowego; kołowego, pierścieniowego lub wafelkowego w przypadku kilku części całości |

> ✅ Przed utworzeniem wykresu zamień wartości liczbowe zapisane jako tekst na liczby oraz sprawdź jednostki i brakujące wartości. Łącz punkty linią tylko wtedy, gdy ich połączenie ma sens, na przykład w przypadku sekwencji czasowej; nazwy kategorii nie tworzą automatycznie skali ciągłej.

## Unikaj wprowadzania w błąd

Nawet jeśli analityk danych starannie dobierze wykres do danych, istnieje wiele sposobów przedstawienia ich tak, by udowodnić z góry założoną tezę, często kosztem rzetelności samych danych. Istnieje wiele przykładów mylących wykresów i infografik!

[![„Jak kłamią wykresy” Alberto Cairo](../../../../../translated_images/pl/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknij powyższy obraz, aby obejrzeć konferencyjne wystąpienie o mylących wykresach

Ten wykres odwraca oś X, aby pokazać coś przeciwnego do prawdy, w zależności od daty:

![zły wykres 1](../../../../../translated_images/pl/bad-chart-1.596bc93425a8ac30.webp)

[Ten wykres](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) jest jeszcze bardziej mylący, ponieważ wzrok kieruje się w prawo, skłaniając do wniosku, że z czasem liczba przypadków COVID-19 w poszczególnych hrabstwach spadła. Jeśli jednak przyjrzysz się datom, zauważysz, że zostały przestawione tak, by stworzyć mylący trend spadkowy.

![zły wykres 2](../../../../../translated_images/pl/bad-chart-2.62edf4d2f30f4e51.webp)

W tym przykładzie użyto koloru i odwróconej osi pionowej: większe liczby zgonów znajdują się niżej na stronie. Może to sprawiać wrażenie, że wzrost jest spadkiem. Samo umieszczenie na wykresie daty wprowadzenia ustawy nie dowodzi, że ustawa spowodowała zmianę:

![zły wykres 3](../../../../../translated_images/pl/bad-chart-3.e201e2e915a230bc.webp)

Ten dziwny wykres pokazuje, jak można manipulować proporcjami — z przezabawnym skutkiem:

![zły wykres 4](../../../../../translated_images/pl/bad-chart-4.8872b2b881ffa96c.webp)

Pozorna **korelacja** to widoczny związek statystyczny, który nie potwierdza istnienia istotnej zależności przyczynowej. [Pozorne korelacje](https://tylervigen.com/spurious-correlations) pokazują to na przykładzie niezwiązanych ze sobą szeregów czasowych, takich jak wskaźniki rozwodów i spożycie margaryny. Grupa na Reddicie również zbiera [mylące lub niejasne wykresy](https://www.reddit.com/r/dataisugly/top/?t=all).

Warto pamiętać, jak łatwo mylące wykresy mogą zmylić odbiorców. Nawet jeśli analityk danych ma dobre intencje, wybór niewłaściwego typu wykresu — na przykład kołowego wykresu przedstawiającego zbyt wiele kategorii — może wprowadzać w błąd.

## Kolor

Na omówionym wyżej wykresie dotyczącym przemocy z użyciem broni palnej na Florydzie widać, jak kolor może dodawać wykresom kolejną warstwę znaczenia. Dotyczy to zwłaszcza wykresów tworzonych bez bibliotek takich jak ggplot2 i RColorBrewer, które zawierają sprawdzone biblioteki kolorów i palety. Jeśli tworzysz wykres ręcznie, poświęć trochę czasu na zapoznanie się z [teorią koloru](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nie polegaj wyłącznie na kolorze. Dodaj bezpośrednie etykiety, łatwe do odróżnienia kształty znaczników lub style linii, zadbaj o odpowiedni kontrast i podsumowanie tekstowe albo tabelę danych. Podpowiedzi powinny uzupełniać informacje, a nie zastępować te dostępne bez najeżdżania kursorem.

Znaczenie kolorów różni się w zależności od kultury i kontekstu; czerwony nie zawsze oznacza zagrożenie, a zielony — sukces. Objaśnij znaczenie kolorów za pomocą etykiet, zamiast oczekiwać, że czytelnicy sami je odgadną.

Wybierz paletę odpowiednią do rodzaju zmiennej:

| Zmienna | Paleta | Przykład |
| --- | --- | --- |
| Kategorie nieuporządkowane | Różne kolory bez sugerowania kolejności | Gatunki ptaków |
| Uporządkowane wartości liczbowe | Sekwencyjna: wyraźne przejście od jasnego do ciemnego | Wielkość produkcji od niskiej do wysokiej |
| Wartości wokół istotnego punktu środkowego | Rozbieżna: dwa kierunki od neutralnego środka | Zmiana poniżej lub powyżej zera |

## Stylizowanie wykresów z myślą o czytelności

Wykresy nie mają sensu, jeśli są nieczytelne. Wybierz rozmiar, który zapewni czytelność etykiet. Jeśli zmienna kategorialna ma wiele długich etykiet, takich jak nazwy stanów, użyj poziomych słupków lub podziel wykres na mniejsze panele.

Opisz osie, w razie potrzeby dodaj legendę i udostępnij podpowiedzi, aby ułatwić zrozumienie danych.

Jeśli etykiety są długie, spróbuj najpierw zawinąć je do kolejnych wierszy, zamiast obracać. Opcjonalny pakiet [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) umożliwia tworzenie wykresów danych trójwymiarowych, ale perspektywa może ukrywać punkty i zniekształcać porównania. Jeśli trzeci wymiar nie pomaga odpowiedzieć na pytanie, wybierz widok dwuwymiarowy lub małe panele. Ta lekcja nie wymaga instalacji plot3D.

![wykresy 3D](../../../../../translated_images/pl/3d.db1734c151eee87d.webp)

## Animacje i wykresy 3D

Animacja może pomóc odbiorcom śledzić zmiany, ale może też rozpraszać lub utrudniać zapamiętywanie porównań. Projektując animowany wykres, dodaj przyciski pauzy, respektuj preferencje ograniczenia ruchu i udostępnij statyczne podsumowanie.

Historycznym przykładem jest projekt Guardiana *Bussed Out*, który łączy interaktywne mapy i wykresy z przewijanym artykułem, aby zbadać programy przenoszące osoby doświadczające bezdomności w różne miejsca w Stanach Zjednoczonych. Potraktuj go jako przykład opowiadania historii, a nie aktualny przewodnik po konfiguracji bibliotek.

![przewożenie autobusami](../../../../../translated_images/pl/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: How America Moves its Homeless” z [Guardiana](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Wizualizacje: Nadieh Bremer i Shirley Wu

Ta lekcja nie wystarczy, by szczegółowo nauczyć korzystania z tych zaawansowanych bibliotek do wizualizacji, ale możesz spróbować użyć D3 w aplikacji Vue.js i wyświetlić za pomocą biblioteki wizualizację książki „Niebezpieczne związki” w formie animowanej sieci społecznościowej.

> *Niebezpieczne związki* (1782), autorstwa Choderlosa de Laclos, to **powieść epistolarna**: czyli historia opowiedziana za pomocą listów. Jej bohaterami są między innymi wicehrabia de Valmont i markiza de Merteuil. Zmapowanie nadawców i odbiorców pozwala sprawdzić, kto z kim koresponduje, ale nie należy traktować grafu jako pełnego obrazu fabuły.

Utworzysz aplikację internetową z użyciem [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 i trybu zgodności Vue. Węzeł **node** reprezentuje postać, a łącze **link**, lub krawędź reprezentuje list. Symulacja siłowa rozmieszcza węzły, tworząc czytelny układ. Przeciąganie węzłów zmienia ich położenie, a nie dane dotyczące korespondencji. Odległości wynikają z układu, a nie z pomiaru przyjaźni czy znaczenia.

Starszy komponent grafu pozostawiono na potrzeby tego ćwiczenia; nie jest on przedstawiany jako natywna implementacja Vue 3. Korzystaj z zależności dołączonych do projektu zamiast zastępować je wersjami z zewnętrznego samouczka. Animowany widok nie zapewnia w pełni dostępnej alternatywy: jeśli udostępniasz go innym, dodaj tabelę nadawców i odbiorców oraz podsumowanie tekstowe.

![niebezpieczne związki](../../../../../translated_images/pl/liaisons.90ce7360bcf84765.webp)

## Projekt: utwórz wykres sieciowy z użyciem D3.js

> Ta ścieżka dla R korzysta ze wspólnego [szablonu początkowego](../../13-meaningful-visualizations/starter/README.md) i [rozwiązania](../../13-meaningful-visualizations/solution/README.md) ze ścieżką dla Pythona; nie ma osobnych lokalnych aplikacji internetowych.

1. Postępuj zgodnie z instrukcjami we wspólnym pliku README szablonu początkowego, do którego link znajduje się powyżej. Przed instalacją zależności projektu upewnij się, że masz npm i obsługiwaną wersję Node.js.

2. Otwórz `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Jego `assets` folder zawiera ponumerowane listy z adnotacjami „do” i „od”.

3. Uzupełnij `createLinks()` w `components/Nodes.vue` na podstawie poniższej tabeli. Nazwy muszą dokładnie się zgadzać; w obu zbiorach danych konsekwentnie użyto `Cécile Volanges` (w tym w liście 1, której pierwotna pisownia brzmiała `Cécile de Volanges`).

Utwórz tabelę mapującą nazwy postaci na identyfikatory węzłów, a następnie dodaj jeden wpis do tablicy `links` dla każdego listu. Odrzucaj nierozpoznane nazwy zamiast po cichu łączyć list z niewłaściwą postacią:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Sprawdź przynależność za pomocą `Map.has`: identyfikator węzła `0` jest prawidłowy, ale nieznana nazwa musi spowodować błąd, zamiast ponownego użycia końców łącza z poprzedniego listu. Ponowne utworzenie tablicy zastępuje jej zawartość, a nie powiela krawędzie. Zobacz [wspólną lekcję](../../13-meaningful-visualizations/README.md) — znajdziesz tam polecenie testu regresyjnego grafu i oczekiwane 176 łączy między 15 węzłami.

Uruchom `npm run serve` ze wspólnego katalogu szablonu początkowego i sprawdź graf. Przed interpretacją sieci porównaj kilka połączeń z danymi listów.

## 🚀 Wyzwanie

Rozejrzyj się po internecie i znajdź mylące wizualizacje. W jaki sposób ich autor wprowadza odbiorców w błąd i czy robi to celowo? Spróbuj poprawić te wizualizacje, aby pokazywały dane we właściwy sposób.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Powtórka i samodzielna nauka

Oto kilka artykułów o mylących wizualizacjach danych:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Zapoznaj się z tymi wizualizacjami historycznych zasobów i artefaktów:

https://handbook.pubpub.org/

Przeczytaj ten artykuł o tym, jak animacja może wzbogacić wizualizacje:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadanie

[Stwórz własną, niestandardową wizualizację](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->