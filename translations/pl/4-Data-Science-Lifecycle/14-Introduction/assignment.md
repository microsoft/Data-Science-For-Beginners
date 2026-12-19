# Ocena zbioru danych

Klient zwrócił się do Twojego zespołu o pomoc w zbadaniu sezonowych zwyczajów dotyczących napiwków u klientów taksówek w Nowym Jorku.

Chcą wiedzieć: **Czy pasażerowie żółtych taksówek w Nowym Jorku dają kierowcom większe napiwki zimą czy latem?**

Twój zespół znajduje się na [etapie pozyskiwania danych](README.md#capturing) w cyklu życia nauki o danych, a Ty odpowiadasz za obsługę zbioru danych. Udostępniono Ci notatnik i [dane](../../../../data/taxi.csv) do analizy.

W tym katalogu znajduje się [notatnik](notebook.ipynb) wykorzystujący Pythona do wczytania danych o przejazdach żółtymi taksówkami z [Komisji ds. Taksówek i Limuzyn w Nowym Jorku](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Plik z danymi o taksówkach możesz też otworzyć w edytorze tekstu lub arkuszu kalkulacyjnym, takim jak Excel.

## Instrukcje

- Oceń, czy dane w tym zbiorze mogą pomóc odpowiedzieć na pytanie.
- Zapoznaj się z [katalogiem NYC Open Data](https://data.cityofnewyork.us/browse). Wskaż dodatkowy zbiór danych, który mógłby pomóc odpowiedzieć na pytanie klienta.
- Zapisz trzy pytania, które zadałbyś klientowi, aby doprecyzować problem.

Skorzystaj ze [słownika danych](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) i [podręcznika użytkownika](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) , aby uzyskać więcej informacji.

## Kryteria oceny

| Kryterium | Wzorowo | Zadowalająco | Wymaga poprawy |
| --- | --- | --- | --- |
| Przydatność danych | Sprawdza daty, jednostki, brakujące wartości i próbkę 200 wierszy; odróżnia tę próbkę od wszystkich przejazdów w Nowym Jorku. Wyjaśnia, że zarejestrowane napiwki nie obejmują napiwków wręczanych gotówką. | Sprawdza daty i istotne kolumny; wskazuje co najmniej jedno ograniczenie. | Zakłada, że próbka reprezentuje wszystkie przejazdy, nie sprawdzając tego. |
| Dodatkowe dane | Podaje dodatkowy zbiór danych i wyjaśnia, jak można go połączyć z obecnym zbiorem, jaki jest jego zakres i jak pomógłby odpowiedzieć na pytanie. | Wskazuje odpowiedni zbiór danych i jego przeznaczenie. | Nie podaje źródła ani związku z pytaniem. |
| Pytania do interesariusza | Zadaje trzy odrębne pytania dotyczące znaczenia słowa „więcej” (kwota lub odsetek), populacja/okres i zamierzona decyzja. | Zadaje trzy istotne pytania, które częściowo się pokrywają. | Zadaje mniej niż trzy istotne pytania. |
| Wniosek | Uzasadnia, czy potrzebne są dodatkowe dane, nie twierdząc, że pora roku ma przyczynowy wpływ na wysokość napiwków. | Formułuje wniosek, wskazując jedno ograniczenie. | Bezpodstawnie wskazuje porę roku, w której napiwki są wyższe. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->