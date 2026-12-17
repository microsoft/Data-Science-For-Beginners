# Małe badanie dotyczące cukrzycy

W tym zadaniu będziemy pracować z małym zbiorem danych pacjentów z cukrzycą, pochodzącym z [tego źródła](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instrukcje

* Otwórz [notatnik z zadaniem](assignment.ipynb) w środowisku Jupyter Notebook
* Wykonaj wszystkie zadania wymienione w notatniku, a mianowicie:
   * [ ] Oblicz średnie wartości i wariancję dla wszystkich zmiennych
   * [ ] Narysuj wykresy pudełkowe dla BMI, BP i Y według zarejestrowanej kategorii SEX; nie wyciągaj wniosków na temat tożsamości płciowej na podstawie tego kodu
   * [ ] Jaki jest rozkład zmiennych Age, Sex, BMI i Y?
   * [ ] Zbadaj korelacje między różnymi zmiennymi a postępem choroby (Y)
   * [ ] Użyj dwustronnego testu Welcha, aby porównać średnie wartości Y w dwóch zarejestrowanych kategoriach SEX; podaj statystykę, wartość p i ograniczenia

Uruchom z katalogu tej lekcji, używając głównego środowiska Python. Dołączony zbiór danych zawiera **442 wiersze i 11 kolumn**. Y to ilościowa miara postępu choroby po roku. SEX jest zmienną kategoryczną pomimo kodowania liczbowego, dlatego jej średnia arytmetyczna nie ma sensownej interpretacji jako wielkość fizyczna. S5 to logarytm poziomu triglicerydów w surowicy, a S6 to poziom cukru we krwi.

## Wynik referencyjny

Notatnik [z rozwiązaniem](solution/assignment.ipynb) uruchamia się z jego `solution` BMI i S5 wykazują największe dodatnie korelacje z Y spośród cech. Test Welcha daje w przybliżeniu `p = 0.3674`: przy wcześniej ustalonym progu 0,05 nie stanowi to wystarczającego dowodu na różnicę średnich wartości Y ani dowodu na ich równość czy związku przyczynowego. Same histogramy nie dowodzą, że dane mają określoną rodzinę rozkładów. To historyczne ćwiczenie obserwacyjne nie stanowi porady klinicznej.
   
## Kryteria oceny

Wzorowo | Zadowalająco | Wymaga poprawy
--- | --- | -- |
Wszystkie wymagane zadania są wykonane, zilustrowane graficznie i objaśnione | Większość zadań jest wykonana, brakuje objaśnień lub wniosków z wykresów i/lub uzyskanych wartości | Wykonano tylko podstawowe zadania, takie jak obliczenie średniej/wariancji i sporządzenie podstawowych wykresów; nie wyciągnięto żadnych wniosków z danych

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->