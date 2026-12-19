# Wizualizacje

![pszczoła na kwiecie lawendy](../../../translated_images/pl/bee.0aa1d91132b12e3a.webp)
> Zdjęcie: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> w serwisie <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Wizualizacja danych to jedno z najważniejszych zadań analityka danych. Obrazy są warte tysiąca słów, a wizualizacja może pomóc zidentyfikować różne interesujące cechy danych, takie jak skoki, wartości odstające, skupienia, tendencje i inne, dzięki którym można zrozumieć historię, którą opowiadają dane.

W tych pięciu lekcjach poznasz dane pochodzące z natury i stworzysz interesujące, piękne wizualizacje, wykorzystując różne techniki.

Przed otwarciem notatników przygotuj [współdzielone środowisko Python](../INSTALLATION.md) notatników (pandas, NumPy, Matplotlib, Seaborn i PyWaffle). Uruchamiaj każdy notatnik, ustawiając jego katalog jako katalog roboczy: przykłady w plikach README lekcji używają `../../data`, natomiast notatniki referencyjne w `solution` używają `../../../data`. Notatniki startowe zawierające tylko nagłówki celowo pozostawiają analizę do wykonania przez Ciebie. Informacje dotyczące pakietów R, katalogów roboczych i sprawdzania wykonania znajdziesz w [przewodniku konfiguracji R](R/README.md).

Uruchom ukierunkowane testy Pythona z katalogu głównego repozytorium za pomocą `python -m unittest discover -s 3-Data-Visualization/tests -v`. Wykonują one cztery notatniki referencyjne, notatnik dotyczący korelacji oraz bloki kodu Python w lekcjach w języku angielskim, zapisują wyrenderowane wykresy w pomijanym przez system kontroli wersji katalogu `artifacts`i sprawdzają wyniki liczbowe. Aby poćwiczyć klasyczne metody predykcji, skorzystaj z materiałów Microsoftu [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) , które rozwijają umiejętności eksploracji danych.

| Numer tematu | Temat | Powiązana lekcja | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Wizualizacja wielkości | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Wizualizacja rozkładu | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Wizualizacja proporcji | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Wizualizacja zależności | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Tworzenie znaczących wizualizacji | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Podziękowania

Autorami tych lekcji o wizualizacji są 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) oraz [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Dane dotyczące produkcji miodu w USA pochodzą z projektu Jessiki Li w serwisie [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Dane](https://usda.library.cornell.edu/concern/publications/rn301137d) pochodzą z [Departamentu Rolnictwa Stanów Zjednoczonych](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Dane dotyczące grzybów z rodzajów Agaricus/i Lepiota pochodzą z serwisu [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), a ich rewizji dokonał Hatteras Dunton. Opisują hipotetyczne próbki odpowiadające 23 gatunkom grzybów blaszkowych i opierają się na publikacji *The Audubon Society Field Guide to North American Mushrooms* (1981). Pierwotny zbiór danych przekazano do UCI Machine Learning Repository w 1987 roku. To ćwiczenie analityczne, a nie przewodnik po rozpoznawaniu grzybów jadalnych.

🦆 Dane dotyczące ptaków w Minnesocie pochodzą z serwisu [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) i zostały pobrane ze strony [Wikipedii](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) przez Hannah Collins.

Wszystkie te zbiory danych są udostępnione na licencji [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->