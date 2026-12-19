# Cykl życia nauki o danych: analyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Cykl życia nauki o danych: analiza — _Szkic autorstwa [@nitya](https://twitter.com/nitya)_ |

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Cele nauki i wymagania wstępne

Skorzystaj ze środowiska Python używanego w kursie i uruchom notatnik z tej lekcji w katalogu
. Bazując na lekcjach 7 i 14, podsumujesz, pobierzesz próbki i
przeprowadzisz zapytania dotyczące danych; zidentyfikujesz niespójności i wyjaśnisz, dlaczego wzorce same w sobie nie dowodzą związku przyczynowego ani reprezentatywności.
themselves establish causation or representativeness.

Analiza w cyklu życia danych pozwala ocenić, czy dostępne dane mogą pomóc odpowiedzieć na pytanie. Może ujawnić, że potrzebne są dodatkowe lub inne dowody. Na tym etapie można też ocenić, czy model rozwiązuje właściwy problem. Ta lekcja koncentruje się na eksploracyjnej analizie danych (EDA): technikach pozwalających odkrywać cechy, zależności i ograniczenia przed modelowaniem.

 Jako przykład posłuży nam zbiór danych z serwisu [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) , aby pokazać, jak można wykorzystać go w Pythonie i bibliotece Pandas. Zbiór zawiera liczbę wystąpień niektórych popularnych słów w wiadomościach e-mail, których źródła są anonimowe. Skorzystaj z [notatnika](notebook.ipynb) w tym katalogu, aby śledzić kolejne kroki.

## Eksploracyjna analiza danych

Na etapie pozyskiwania w cyklu życia dane są gromadzone, a także określane są problemy i pytania. Skąd jednak wiadomo, że dane pomogą osiągnąć zamierzony cel? 
Przypomnij sobie, jakie pytania może zadać analityk danych podczas pozyskiwania danych:

-   Czy mam wystarczająco dużo danych, aby rozwiązać ten problem?
-   Czy jakość danych jest wystarczająca, by rozwiązać ten problem?
-   Jeśli dzięki tym danym odkryję dodatkowe informacje, czy powinniśmy rozważyć zmianę lub ponowne określenie celów?
Eksploracyjna analiza danych to proces poznawania danych. Można ją wykorzystać, aby odpowiedzieć na te pytania i zidentyfikować wyzwania związane z pracą ze zbiorem danych. Przyjrzyjmy się niektórym technikom, które służą temu celowi.

## Profilowanie danych, statystyki opisowe i Pandas

Jak ocenić, czy mamy wystarczająco dużo danych, aby rozwiązać ten problem? Profilowanie danych pozwala podsumować i zebrać ogólne informacje o zbiorze danych za pomocą technik statystyki opisowej. Dzięki profilowaniu danych dowiadujemy się, jakie dane są dostępne, a statystyki opisowe pomagają ustalić, ile ich mamy. 

Na poprzednich lekcjach używaliśmy w pandas [`describe()` metody](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) do podsumowywania kolumn numerycznych. Raportuje ona liczbę wartości niebędących brakami, wartości minimalne i maksymalne, średnie, odchylenia standardowe oraz kwantyle. Te podsumowania pomagają ocenić kompletność danych i znaleźć nietypowe wartości, ale same w sobie nie dowodzą, że dane są wystarczające lub reprezentatywne.

## Próbkowanie i wykonywanie zapytań

Analizowanie całego dużego zbioru danych może być czasochłonne. Próbka to mniejszy wybór danych, który ułatwia ich sprawdzenie. Większa, dobrze zaprojektowana próbka może ograniczyć losową niepewność, ale sam jej rozmiar nie usuwa błędu doboru próby. Uogólnianie wyników na całą populację wymaga zrozumienia, w jaki sposób wybrano obserwacje. W notatniku użyto `random_state=42` tak, aby kontrola dziesięciu wierszy była powtarzalna; nie oznacza to jednak, że źródłowe dane e-mail są reprezentatywne.
Pandas udostępnia [`sample()` funkcję ze swojej biblioteki](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) , do której można przekazać argument określający, ile losowych próbek ma zwrócić i których można użyć. 

Ogólne zapytania dotyczące danych mogą pomóc odpowiedzieć na ogólne pytania i sprawdzić przypuszczenia. W przeciwieństwie do próbkowania zapytania pozwalają skupić się na konkretnych częściach danych, których dotyczą pytania. 
Metoda [`query()` metoda](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtruje **wiersze** przy użyciu warunku. W notatniku `email_df.query("the < to")` wybiera wiadomości e-mail zawierające więcej wystąpień słowa „to” niż „the”. Wybieranie kolumn to osobna operacja, na przykład `email_df[["the", "to"]]`.

## Eksploracja za pomocą wizualizacji

Nie trzeba czekać, aż dane zostaną dokładnie oczyszczone i przeanalizowane, aby zacząć tworzyć wizualizacje. Przedstawienie danych w formie graficznej podczas eksploracji może wręcz pomóc w identyfikowaniu wzorców, zależności i problemów. Ponadto wizualizacje ułatwiają komunikację z osobami, które nie zajmują się zarządzaniem danymi, i mogą stanowić okazję do podzielenia się dodatkowymi pytaniami, które nie pojawiły się na etapie pozyskiwania danych, oraz do ich doprecyzowania. Więcej informacji znajdziesz w [sekcji poświęconej wizualizacjom](../../3-Data-Visualization/README.md) , w której opisano popularne sposoby eksploracji danych za pomocą wizualizacji.

## Eksploracja w celu wykrywania niespójności

Wszystkie zagadnienia omówione w tej lekcji mogą pomóc w wykrywaniu brakujących lub niespójnych wartości, a pandas udostępnia funkcje pozwalające sprawdzić niektóre z nich. [isna() or isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) pozwalają sprawdzać brakujące wartości. Ważnym elementem eksploracji takich wartości w danych jest ustalenie, dlaczego się tam znalazły. Może to pomóc zdecydować, jakie [działania podjąć, aby je rozwiązać](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Zadanie

[Poszukiwanie odpowiedzi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->