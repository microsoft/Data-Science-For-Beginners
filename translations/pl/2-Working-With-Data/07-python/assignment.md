# Zadanie z przetwarzania danych w języku Python

W tym zadaniu poprosimy Cię o rozwinięcie kodu, którego tworzenie rozpoczęliśmy w naszych wyzwaniach. Zadanie składa się z dwóch części:

## Modelowanie rozprzestrzeniania się COVID-19

 - [ ] Wykreśl dla 5–6 krajów czterodniowy wskaźnik wzrostu liczby zgłoszonych przypadków z notebooka, używając zgodnych dat; oznacz go jako wskaźnik zastępczy, a nie zwalidowane oszacowanie Rₜ
 - [ ] Sprawdź, jak liczba zgonów i wyzdrowień koreluje z liczbą zakażonych osób.
 - [ ] Porównaj przesunięte krzywe zachorowań/i zgonów oraz omów opóźnienia w raportowaniu i anomalie. Wyjaśnij, dlaczego krzywe zagregowane nie pozwalają określić czasu trwania choroby u pojedynczej osoby.
 - [ ] Oblicz opisowy stosunek zgłoszonych zgonów/zgłoszonych przypadków z jawną obsługą wartości zerowych/i brakujących. Wyjaśnij, dlaczego nie jest to wskaźnik śmiertelności wśród zakażonych oraz jaki wpływ mają na niego niepełne wykrywanie przypadków i obserwacja.

## Analiza publikacji dotyczących COVID-19

- [ ] Utwórz macierz współwystępowania różnych leków i sprawdź, które leki często występują razem (tj. są wymienione w jednym abstrakcie). Możesz zmodyfikować kod tworzący macierz współwystępowania leków i diagnoz.
- [ ] Zwizualizuj tę macierz za pomocą mapy cieplnej.
- [ ] Jako dodatkowy cel zwizualizuj współwystępowanie leków za pomocą [diagramu cięciwowego](https://en.wikipedia.org/wiki/Chord_diagram). [Ta biblioteka](https://pypi.org/project/chord/) może pomóc w narysowaniu diagramu cięciwowego.
- [ ] Jako kolejny dodatkowy cel wyodrębnij dawki różnych leków (na przykład **400 mg** w wyrażeniu *przyjmować codziennie 400 mg chlorochiny*) za pomocą wyrażeń regularnych i utwórz ramkę danych przedstawiającą różne dawki poszczególnych leków. **Uwaga**: uwzględnij wartości liczbowe znajdujące się w niewielkiej odległości tekstowej od nazwy leku.

## Kryteria oceny

Wzorowo | Zadowalająco | Wymaga poprawy
--- | --- | -- |
Wykonuje cztery zadania dotyczące szeregów czasowych oraz analizę współwystępowania leków/i mapę cieplną, podaje pochodzenie danych wejściowych i ograniczenia oraz sprawdza istotne niezmienniki | Wykonuje co najmniej cztery podstawowe zadania, tworzy czytelne wykresy i omawia niektóre ograniczenia | Mniej niż cztery podstawowe zadania lub wnioski przyczynowe dotyczące medycyny/niepoparte tymi danymi |

Dodatkowe cele są opcjonalne i nie są wymagane do uzyskania pełnej punktacji. Korzystaj z domyślnych syntetycznych abstraktów albo z wyraźnie wskazanego rzeczywistego wydania zbioru CORD-19; nigdy nie przedstawiaj wyników syntetycznych jako ustaleń biomedycznych.

## Kontrole referencyjne

W przypadku leków/i ich współwystępowania utwórz binarną macierz obecności `present = df[medications].gt(0).to_numpy(dtype=int)` i oblicz `present.T @ present`. Wynik ma wymiary 11 × 11, jest symetryczny i nieujemny, a jego przekątna jest równa liczbie abstraktów, w których wymieniono każdy lek. Wielokrotne wzmianki w jednym abstrakcie liczą się tylko raz.

W przypadku COVID-19 każda agregacja kraj/i dat musi być równa sumie wierszy dotyczących prowincji. Pozostaw brakujące wartości w oknach wskaźnika wzrostu, gdy mianownik wynosi zero lub gdy korekty raportowania są ujemne. Podaj rzeczywiste daty migawek danych i odróżnij historyczne zgłoszone liczby od obecnej sytuacji. Dobre wyjaśnienie niepewności jest ważniejsze niż wizualnie gładka krzywa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->