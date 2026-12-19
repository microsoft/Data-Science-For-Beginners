# Definiowanie danych

|![ Sketchnote autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definiowanie danych - _Sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |

Dane składają się z faktów, obserwacji i pomiarów wykorzystywanych do badania zagadnień i podejmowania świadomych decyzji. Pojedynczy **punkt danych** to pojedyncza obserwacja lub wartość w **zbiorze danych**, czyli zbiorze powiązanych danych. Zbiory danych mają różne formaty i struktury, zależnie od ich źródła i przeznaczenia. Na przykład miesięczne zarobki mogą być zapisane w arkuszu kalkulacyjnym, a smartwatch może rejestrować pomiary tętna w formacie JavaScript Object Notation (**JSON**), formacie tekstowym służącym do zapisywania nazwanych wartości i zagnieżdżonych obiektów. Jeden zbiór danych może zawierać kilka rodzajów danych.

Ta lekcja skupia się na identyfikacji i klasyfikacji danych według ich cech i źródeł.

## Cele nauczania i wymagania wstępne

Po lekcjach wprowadzających sklasyfikujesz reprezentacje, odróżnisz wielkości liczbowe od kodów kategorii oraz wyjaśnisz, czym różnią się dane pierwotne od wtórnych z perspektywy badacza. Programowanie nie jest wymagane. Ćwicz uzasadnianie klasyfikacji zamiast zapamiętywania rozszerzeń plików.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Jak opisujemy dane

### Surowe dane

Surowe dane to dane zachowane w postaci, w jakiej zostały zebrane, przed zastosowaniem przekształceń na potrzeby analizy. Mogą już mieć określoną strukturę: oryginalny eksport danych z czujnika do pliku CSV nadal jest surowymi danymi. Przed wprowadzeniem zmian sprawdź format źródłowy, jednostki i brakujące wartości oraz zachowaj oryginalną kopię. Określenia „ustrukturyzowane”, „częściowo ustrukturyzowane” i „nieustrukturyzowane” opisują organizację danych, a nie to, czy zostały poddane analizie.

### Dane ilościowe

Dane ilościowe to obserwacje numeryczne w zbiorze danych, które zazwyczaj mogą być analizowane, mierzone i wykorzystywane matematycznie. Przykładami danych ilościowych są: liczba ludności kraju, wzrost osoby lub kwartalne przychody firmy. Po dodatkowej analizie dane ilościowe mogą służyć do odkrywania sezonowych trendów Wskaźnika Jakości Powietrza (AQI) lub oszacowania prawdopodobieństwa wystąpienia korków w godzinach szczytu w zwykły dzień pracy.

### Dane jakościowe

Dane jakościowe opisują kategorie lub cechy, a nie ilości. Kategorie można rejestrować obiektywnie (model samochodu) lub subiektywnie (opinię danej osoby). Numer telefonu jest identyfikatorem, a nie ilością: uśrednianie numerów telefonów nie ma użytecznego znaczenia. Zapisuj identyfikatory jako ciągi znaków, aby zachować początkowe zera i prefiksy międzynarodowe. Znaczniki czasu to dane czasowe: różnice między znacznikami czasu mogą mierzyć czas trwania. Komentarze w postaci dowolnego tekstu są treścią jakościową, ale niekoniecznie należą do ustalonego zestawu kategorii.

### Dane strukturalne

Dane strukturalne są zgodne z określonym schematem, najczęściej w postaci wierszy i kolumn. Każda kolumna ma określone znaczenie i oczekiwany typ. Reguły walidacji pomagają zapewnić przydatność wartości: pole numeru telefonu może wymagać prefiksu międzynarodowego i odpowiedniej liczby cyfr, a zapisanie wartości jako tekstu pozwala zachować `+` i początkowe zera. Reguła powinna odpowiadać celowi i osobom, których dotyczy, zamiast zakładać, że format jest taki sam w każdym kraju.

Zaleta danych strukturalnych jest taka, że mogą być zorganizowane tak, aby można je było powiązać z innymi danymi strukturalnymi. Jednak ponieważ dane zaprojektowano tak, aby były zorganizowane w określony sposób, wprowadzanie zmian w ich ogólnej strukturze może wymagać dużego wysiłku. Na przykład dodanie kolumny z adresem e-mail do arkusza klientów, która nie może być pusta, oznacza, że trzeba będzie ustalić, jak dodać te wartości do istniejących wierszy klientów w zbiorze danych.

Przykłady danych strukturalnych: arkusz kalkulacyjny o spójnym układzie tabelarycznym, tabela relacyjna lub wyeksportowane transakcje bankowe o ustalonym schemacie. Numer telefonu jest wartością pola, a nie strukturą zbioru danych; zeskanowany wyciąg bankowy jest obrazem, a nie tabelą, dopóki jego zawartość nie zostanie wyodrębniona.

### Dane niestrukturalne

Dane nieustrukturyzowane nie pasują bezpośrednio do ustalonej tabeli pól. Przykładami są treść komentarza klienta, nagranie audio lub fotografia. Pliki te nadal mają formaty techniczne i zasady kodowania; „nieustrukturyzowane” nie oznacza „pozbawione jakiejkolwiek struktury”.

Aby przeanalizować tę zawartość jako tabelę, możesz najpierw wyodrębnić cechy, takie jak liczba słów lub wymiary obrazu. Zachowaj oryginalną zawartość i opisz, w jaki sposób te cechy zostały wyznaczone. Rekord z czujnika zawierający nazwane pola temperatury i ciśnienia jest zwykle ustrukturyzowany lub częściowo ustrukturyzowany, nawet jeśli niektórych wartości brakuje lub są nieprawidłowe.

Przykłady danych niestrukturalnych: pliki tekstowe, wiadomości tekstowe, pliki wideo

### Dane półstrukturalne

Dane półstrukturalne mają cechy łączące dane strukturalne i niestrukturalne. Zazwyczaj nie odpowiadają formatowi wierszy i kolumn, ale są zorganizowane w sposób uznawany za strukturalny i mogą mieć ustalony format lub zestaw zasad. Struktura będzie się różnić w zależności od źródeł, od dobrze określonej hierarchii do czegoś bardziej elastycznego, co ułatwia integrację nowych informacji. Metadane to wskaźniki pomagające zadecydować, jak dane są organizowane i przechowywane, i mają różne nazwy w zależności od rodzaju danych. Najczęstsze nazwy metadanych to tagi, elementy, jednostki i atrybuty. Na przykład typowa wiadomość e-mail ma temat, treść i zestaw odbiorców i może być zorganizowana według tego, kto lub kiedy ją wysłał.

Przykłady danych półustrukturyzowanych: HTML i zagnieżdżony JavaScript Object Notation (JSON). Plik CSV o stałych kolumnach to zazwyczaj strukturalne dane tabelaryczne; dokument JSON może również być zgodny ze ścisłym schematem. Klasyfikuj faktyczną reprezentację i pola, a nie tylko rozszerzenie nazwy pliku. Jeden zbiór danych może zawierać jednocześnie ilościowe wartości, kategoryczne identyfikatory i nieustrukturyzowane komentarze.

## Źródła danych

Źródło danych to miejsce, w którym dane zostały wygenerowane lub pozyskane. **Dane pierwotne** są zbierane bezpośrednio na potrzeby bieżącego badania; **dane wtórne** zostały zebrane wcześniej lub przez kogoś innego i są wykorzystywane ponownie. Rozróżnienie zależy od tego, kto zadaje pytanie i dlaczego zebrano dane, a nie od tego, czy zostały udostępnione za pośrednictwem API, czy w pliku. Obserwacje z lasu deszczowego mogą być danymi pierwotnymi dla zespołu prowadzącego badania terenowe, a wtórnymi dla innego zespołu, który z nich korzysta.

Bazy danych są powszechnym źródłem i opierają się na systemie zarządzania bazą danych do hostowania i utrzymywania danych, gdzie użytkownicy korzystają z poleceń zwanych zapytaniami, aby eksplorować dane. Pliki jako źródła danych mogą być plikami audio, obrazów, wideo, a także arkuszami kalkulacyjnymi, jak Excel. Źródła internetowe są powszechnym miejscem przechowywania danych, gdzie można znaleźć bazy danych i pliki. Interfejsy programistyczne aplikacji, znane jako API, pozwalają programistom tworzyć sposoby udostępniania danych zewnętrznym użytkownikom przez internet, podczas gdy proces web scrapingu wyodrębnia dane ze strony internetowej. [Lekcje z zakresu Pracy z danymi](../../../../../../../../../2-Working-With-Data) koncentrują się na tym, jak korzystać z różnych źródeł danych.

## Podsumowanie

Na tej lekcji dowiedzieliśmy się:

- Czym są dane
- Jak opisujemy dane
- Jak dane są klasyfikowane i kategoryzowane
- Gdzie można znaleźć dane

## 🚀 Wyzwanie

Skorzystaj z należącego do Kaggle [narzędzia do wyszukiwania zbiorów danych](https://www.kaggle.com/datasets) aby znaleźć 3–5 zbiorów danych. Sprawdź licencję i wymagania dotyczące dostępu do każdego zbioru, a następnie sklasyfikuj jego faktyczną zawartość:

- Które pola są ilościowe, jakościowe lub czasowe? Zbiór danych może obejmować wszystkie trzy rodzaje.
- Czy dane są ustrukturyzowane, nieustrukturyzowane czy częściowo ustrukturyzowane?

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Przegląd i samodzielna nauka

- Ten moduł Microsoft Learn, zatytułowany [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), zawiera szczegółowe omówienie danych strukturalnych, półstrukturalnych oraz niestrukturalnych.

## Zadanie

[Klasyfikacja zbiorów danych](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->