# Poszukiwanie odpowiedzi

To kontynuacja poprzedniej lekcji dotycząca [zadania](../14-Introduction/assignment.md), w którym krótko przyjrzeliśmy się zbiorowi danych. Teraz przyjrzymy się mu dokładniej.

Przypomnijmy pytanie, na które klient chce uzyskać odpowiedź: **Czy pasażerowie żółtych taksówek w Nowym Jorku dają kierowcom większe napiwki zimą czy latem?**

Twój zespół znajduje się na etapie [Analizy](README.md) cyklu życia projektu z zakresu data science. Odpowiadasz na nim za eksploracyjną analizę danych w zbiorze. Udostępniono Ci notatnik i zbiór danych obejmujący 200 przejazdów taksówką ze stycznia i lipca 2019 roku.

## Instrukcje

W tym katalogu znajduje się [notatnik](assignment.ipynb) oraz dane z [Komisji ds. Taksówek i Limuzyn](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Więcej informacji o danych znajdziesz w [słowniku zbioru danych](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) oraz [przewodniku użytkownika](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


Wykorzystaj niektóre techniki z tej lekcji, aby samodzielnie przeprowadzić eksploracyjną analizę danych w notatniku (możesz dodać komórki) i odpowiedzieć na następujące pytania:

- Jakie inne czynniki obecne w danych mogą wpływać na wysokość napiwku?
- Które kolumny najprawdopodobniej nie będą potrzebne do udzielenia odpowiedzi na pytania klienta?
- Czy na podstawie dotychczasowych informacji dane wydają się wskazywać na sezonowe różnice w dawaniu napiwków?


## Kryteria oceny

| Kryterium | Wzorowo | Zadowalająco | Wymaga poprawy |
| --- | --- | --- | --- |
| Odtwarzalność analizy | Notatnik uruchamia się z tego katalogu; sprawdza 200 wierszy, daty, brakujące wartości i jednostki oraz dokumentuje wszelkie filtrowanie. | Kod działa i zawiera podstawowe podsumowania. | Nie można odtworzyć wyników lub filtrowanie nie zostało wyjaśnione. |
| Porównania | Porównuje styczeń z lipcem za pomocą podsumowań i opisanego wykresu; rozróżnia wysokość napiwku od jego procentowej wartości i wyraźnie uwzględnia przejazdy bez opłaty. | Przedstawia opisane porównanie z użyciem jednego odpowiedniego podsumowania. | Porównuje nieporównywalne wielkości lub nie wyjaśnia jednostek. |
| Błąd systematyczny i czynniki zakłócające | Omawia rodzaj płatności (napiwki gotówkowe nie są rejestrowane)opłaty za przejazd/długość przejazdów i małą, niereprezentatywną próbę. | Wyjaśnia co najmniej jeden istotny czynnik zakłócający lub limit próby. | Traktuje korelację jako dowód, że pora roku powoduje zmianę wysokości napiwków. |
| Odpowiedź | Odpowiada na wszystkie trzy pytania, przedstawiając dowody i uwzględniając niepewność; dopuszczalna jest odpowiedź „brak wystarczających dowodów”. | Odpowiada na pytania, przedstawiając pewne dowody. | Wymusza niepoparty wniosek o zimie/lecie. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->