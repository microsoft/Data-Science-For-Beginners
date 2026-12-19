# Tworzenie znaczących wizualizacji

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Znaczące wizualizacje — _Sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |

> „Jeśli będziesz torturować dane wystarczająco długo, przyznają się do wszystkiego” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jedną z podstawowych umiejętności analityka danych jest tworzenie znaczących wizualizacji, które pomagają znaleźć odpowiedzi na nurtujące pytania. Zanim zwizualizujesz dane, upewnij się, że zostały oczyszczone i przygotowane, tak jak w poprzednich lekcjach. Potem możesz zacząć decydować, jak najlepiej je przedstawić.

W tej lekcji omówisz:

1. jak wybrać odpowiedni typ wykresu
2. jak unikać mylących wykresów
3. jak pracować z kolorem
4. jak stylizować wykresy, aby były czytelne
5. kiedy animacja lub 3D pomagają, a kiedy zniekształcają dane
6. jak stworzyć kreatywną wizualizację

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Wybierz odpowiedni typ wykresu

W poprzednich lekcjach eksperymentowano z tworzeniem różnego rodzaju interesujących wizualizacji danych za pomocą bibliotek Matplotlib i Seaborn. Ogólnie rzecz biorąc, możesz wybrać [odpowiedni rodzaj wykresu](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) do pytania, które zadajesz, korzystając z tej tabeli:

| Chcesz:               | Użyj:                 |
| -------------------------- | ------------------------------- |
| Pokazać trendy danych w czasie | Wykresu liniowego                            |
| Porównać kategorie         | Wykresu słupkowego z osią zaczynającą się od zera        |
| Porównać sumy i ich części   | Wykresu słupkowego lub skumulowanego wykresu słupkowego                |
| Pokazać zależności         | Wykresu punktowego; użyj paneli, aby porównać grupy |
| Pokazać rozkłady         | Histogramu, wykresu pudełkowego lub skrzypcowego          |
| Pokazać proporcje           | Wykresu słupkowego; dla kilku części całości — wykresu kołowego, pierścieniowego lub waflowego |

> ✅ Przed utworzeniem wykresu zamień tekst zawierający liczby na wartości liczbowe oraz sprawdź jednostki i brakujące wartości. Łącz obserwacje liniami tylko wtedy, gdy ma to sens, na przykład w szeregu czasowym; nazwy kategorii nie tworzą automatycznie skali ciągłej.

## Unikaj wprowadzania w błąd

Nawet jeśli analityk danych starannie dobierze wykres do danych, istnieje wiele sposobów przedstawienia danych tak, aby dowodziły określonej tezy, często kosztem zniekształcenia samych danych. Istnieje wiele przykładów wprowadzających w błąd wykresów i infografik!

[![„Jak kłamią wykresy” Alberta Cairo](../../../../translated_images/pl/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknij powyższy obraz, aby obejrzeć wystąpienie konferencyjne o wykresach wprowadzających w błąd

Na tym wykresie odwrócono oś X, aby pokazać coś przeciwnego do prawdy, w zależności od daty:

![zły wykres 1](../../../../translated_images/pl/bad-chart-1.93130f495b748bed.webp)

[Ten wykres](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) jest jeszcze bardziej mylący, ponieważ wzrok kieruje się w prawo, skłaniając do wniosku, że liczba przypadków COVID-19 w różnych hrabstwach z czasem spadła. Jeśli jednak dokładnie przyjrzysz się datom, zauważysz, że zostały przestawione, aby uzyskać ten mylący trend spadkowy.

![zły wykres 2](../../../../translated_images/pl/bad-chart-2.c20e36dd4e6f617c.webp)

W tym przykładzie użyto koloru i odwróconej osi pionowej: większe liczby zgonów znajdują się niżej na stronie. Może to sprawiać wrażenie, że wzrost jest spadkiem. Samo zaznaczenie daty uchwalenia ustawy na wykresie nie dowodzi, że ustawa spowodowała zmianę:

![zły wykres 3](../../../../translated_images/pl/bad-chart-3.6865d0afac4108d7.webp)

Ten osobliwy wykres pokazuje, jak można manipulować proporcjami — z przezabawnym skutkiem:

![zły wykres 4](../../../../translated_images/pl/bad-chart-4.68cfdf4011b45447.webp)

Pozorna **korelacja przypadkowa** to obserwowana zależność statystyczna, która nie dowodzi istnienia znaczącego związku przyczynowego. [Korelacje pozorne](https://tylervigen.com/spurious-correlations) ilustrują to na przykładzie niepowiązanych szeregów czasowych, takich jak wskaźnik rozwodów i spożycie margaryny. Grupa na Reddicie gromadzi również [mylące lub niejasne wykresy](https://www.reddit.com/r/dataisugly/top/?t=all).

Warto pamiętać, jak łatwo mylące wykresy mogą oszukać wzrok. Nawet jeśli analityk danych ma dobre intencje, wybór niewłaściwego rodzaju wykresu, na przykład kołowego z nadmierną liczbą kategorii, może wprowadzać w błąd.

## Kolor

Na przedstawionym wcześniej wykresie „Przemoc z użyciem broni na Florydzie” widać, jak kolor może nadać wykresowi dodatkowe znaczenie, zwłaszcza jeśli nie został on utworzony za pomocą bibliotek takich jak Matplotlib i Seaborn, które zawierają sprawdzone biblioteki i palety kolorów. Jeśli tworzysz wykres ręcznie, poświęć trochę czasu na poznanie [teorii koloru](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nie polegaj wyłącznie na kolorze. Dodaj bezpośrednie etykiety, wyraźnie różniące się kształty znaczników lub style linii, odpowiedni kontrast oraz podsumowanie tekstowe lub tabelę danych. Podpowiedzi powinny uzupełniać informacje, a nie zastępować te dostępne bez najechania kursorem.

Znaczenie kolorów różni się w zależności od kultury i kontekstu; czerwień nie zawsze oznacza zagrożenie, a zieleń — sukces. Objaśnij znaczenie kolorów za pomocą etykiet, zamiast oczekiwać, że czytelnicy sami je odgadną.

Dobierz paletę do rodzaju zmiennej:

| Zmienna | Paleta | Przykład |
| --- | --- | --- |
| Kategorie bez określonego porządku | Różne kolory bez sugerowania hierarchii | Gatunki ptaków |
| Uporządkowane wartości liczbowe | Sekwencyjna: wyraźna gradacja od jasnego do ciemnego | Wielkość produkcji od niskiej do wysokiej |
| Wartości wokół istotnego punktu środkowego | Rozbieżna: dwa kierunki od neutralnego środka | Zmiana poniżej lub powyżej zera |

## Stylizowanie wykresów z myślą o czytelności

Wykresy nie mają znaczenia, jeśli są nieczytelne. Wybierz rozmiar, który zapewni czytelność etykiet. Jeśli zmienna kategorialna ma wiele długich etykiet, takich jak nazwy stanów, użyj poziomych słupków lub podziel wykres na mniejsze panele.

Opisz osie, w razie potrzeby dodaj legendę i udostępnij podpowiedzi, aby ułatwić zrozumienie danych.

Jeśli etykiety są długie, spróbuj zawinąć je przed obróceniem. [Zestaw narzędzi 3D Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) umożliwia tworzenie wykresów danych trójwymiarowych, ale perspektywa może zasłaniać punkty i zniekształcać porównania. Jeśli trzeci wymiar nie pomaga odpowiedzieć na pytanie, wybierz widok dwuwymiarowy lub małe panele.

![wykresy 3D](../../../../translated_images/pl/3d.0cec12bcc60f0ce7.webp)

## Animacja i wykresy 3D

Animacja może pomóc czytelnikom śledzić zmiany, ale może też rozpraszać lub utrudniać zapamiętywanie porównań. Projektując animowany wykres, udostępnij sterowanie pauzą, uwzględnij preferencje ograniczenia ruchu i zapewnij statyczne podsumowanie.

Historycznym przykładem jest projekt Guardiana *Bussed Out*, który łączy interaktywne mapy i wykresy z przewijanym artykułem, aby zbadać programy przesiedlania osób doświadczających bezdomności w różnych częściach Stanów Zjednoczonych. Potraktuj go jako przykład opowiadania historii, a nie aktualny przewodnik po konfiguracji bibliotek.

![przewożenie autobusami](../../../../translated_images/pl/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: Jak Ameryka przemieszcza osoby bezdomne” — materiał [Guardiana](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Wizualizacje: Nadieh Bremer i Shirley Wu

Ta lekcja nie wystarczy, by szczegółowo nauczyć korzystania z tych zaawansowanych bibliotek do wizualizacji, ale spróbuj użyć D3 w aplikacji Vue.js i biblioteki do przedstawienia książki „Niebezpieczne związki” jako animowanej sieci społecznościowej.

> *Niebezpieczne związki* (1782), autorstwa Choderlosa de Laclos, to **powieść epistolarna**: czyli historia opowiedziana za pomocą listów. Jej bohaterami są między innymi wicehrabia de Valmont i markiza de Merteuil. Mapowanie nadawców i odbiorców pozwala sprawdzić, kto z kim się komunikuje, ale nie należy traktować grafu jako pełnego obrazu opowieści.

Ukończysz aplikację internetową, korzystając z [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 i kompilacji zgodności z Vue. Węzeł **reprezentuje** bohatera, a łącze **reprezentuje**, list lub krawędź. Symulacja siłowa rozmieszcza węzły, tworząc czytelny układ. Przeciąganie węzłów zmienia ich położenie, a nie dane o korespondencji. Odległości są elementem układu, a nie miarą przyjaźni ani ważności.

Starszy komponent grafu pozostawiono na potrzeby tego ćwiczenia; nie jest on przedstawiany jako natywna implementacja Vue 3. Korzystaj z zależności zapisanych w projekcie, zamiast zastępować je wersjami z zewnętrznego samouczka. Widok animowany nie zapewnia w pełni dostępnej alternatywy: dostosowując go dla innych osób, dodaj tabelę nadawca–odbiorca i podsumowanie tekstowe.

![liaisons](../../../../translated_images/pl/liaisons.7b440b28f6d07ea4.webp)

## Projekt: utwórz wykres sieciowy za pomocą D3.js

> W folderze tej lekcji znajduje się `solution` folder z ukończonym projektem, z którego możesz skorzystać w celach referencyjnych.

1. Postępuj zgodnie z instrukcjami w pliku README.md w głównym folderze startowym. Przed zainstalowaniem zależności projektu upewnij się, że na komputerze masz uruchomione NPM i Node.js.

2. Otwórz `starter/src` folder. Znajdziesz w nim `assets` folder zawierający plik .json ze wszystkimi listami z powieści, opatrzonymi numerami i adnotacjami „to” oraz „from”.

3. Uzupełnij kod w `components/Nodes.vue` aby uruchomić wizualizację. Znajdź metodę o nazwie `createLinks()` i dodaj poniższy kod.

Utwórz mapowanie nazw postaci na identyfikatory ich węzłów, a następnie utwórz jedno łącze dla każdego listu. Nazwy muszą być dokładnie zgodne: w zbiorze danych konsekwentnie użyto `Cécile Volanges`, także w liście 1 (którego zapis źródłowy to `Cécile de Volanges`). Przed utworzeniem krawędzi sprawdź oba końce; jeśli nazwa jest nieznana, nigdy nie zastępuj jej węzłem zero ani nie używaj końców z poprzedniego listu.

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

`Map.has` odróżnia nieznaną nazwę od prawidłowego identyfikatora `0`. Zastąpienie `this.links` zapobiega również powstawaniu zduplikowanych krawędzi przy ponownym tworzeniu grafu. W rozwiązaniu referencyjnym algorytm ten wydzielono do `src/graph.mjs` , aby można go było testować bez przeglądarki. Uruchom z katalogu tej lekcji polecenie `node --test tests/graph.test.mjs`: oba zbiory danych powinny dać 176 prawidłowo rozpoznanych łączy między 15 postaciami. Powtarzające się listy między tymi samymi postaciami pozostają osobnymi krawędziami.

Dodatkowe informacje o tablicach JavaScript i zdarzeniach przeglądarki znajdziesz w zasobie Microsoftu [Tworzenie stron internetowych dla początkujących](https://github.com/microsoft/Web-Dev-For-Beginners). Materiał ten uzupełnia ćwiczenie z wizualizacji, ale go nie zastępuje.

Uruchom `npm run serve` z katalogu startowego i sprawdź graf. Zanim zinterpretujesz sieć, porównaj kilka łączy z treścią listów.

## 🚀 Wyzwanie

Wyrusz w podróż po internecie i poszukaj mylących wizualizacji. W jaki sposób autor wprowadza użytkownika w błąd i czy robi to celowo? Spróbuj poprawić wykresy, aby pokazać, jak powinny wyglądać.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Powtórka i samodzielna nauka

Oto kilka artykułów o wizualizacjach danych, które wprowadzają w błąd:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Zapoznaj się z tymi wizualizacjami historycznych dóbr i artefaktów:

https://handbook.pubpub.org/

Przeczytaj ten artykuł o tym, jak animacja może wzbogacić wizualizacje:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadanie

[Stwórz własną, niestandardową wizualizację](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->