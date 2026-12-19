# Zaplanuj i oceń eksperyment klasyfikacyjny z użyciem narzędzi low-code

## Instrukcje

Użyj zbioru danych z lekcji lub zaproponuj licencjonowany, nieprywatny zbiór danych tabelarycznych.
Opisz zmienną docelową, moment predykcji, źródło,/licencję, typy kolumn i ryzyko wycieku danych.
Przygotuj oddzielne zbiory treningowy i testowy oraz uzasadnij metrykę oceny
i prosty punkt odniesienia.

Skonfiguruj (lub, jeśli nie masz dostępu, udokumentuj) ograniczone zadanie AutoML w Azure ML Studio:
wersjonowane dane, zero minimalnych/jeden maksymalny węzeł treningowy, jedną równoczesną próbę i
wyraźne limity czasu/i liczby prób. Uruchomienie na żywo wymaga zatwierdzonego obszaru roboczego, ról,
limitu przydziału i budżetu. Zapisz rzeczywiste identyfikatory danych,/modelu,/środowiska,/zadania i metryki tylko
jeśli je uruchomiono; w przeciwnym razie oznacz te kroki jako **zablokowane**.

Zarządzane wdrożenie HTTPS jest opcjonalne i wymaga osobnego budżetu. Jeśli je wykonasz,
sprawdź kształt uwierzytelnionego żądania/i odpowiedzi oraz obsługę nieprawidłowych danych wejściowych, oceń
końcowy zbiór testowy bez ponownego dostrajania i zweryfikuj usuwanie zasobów w określonym zakresie. Wyjaśnij, dlaczego
model nie jest narzędziem klinicznym. Nie twierdź, że konkretny algorytm lub etykieta są
gwarantowane.

## Kryteria oceny

| Kryterium | Wzorowo | Zadowalająco | Wymaga poprawy |
| --- | --- | --- | --- |
| Kontrakt danych | Podaje licencję,/źródło, sprawdza schemat i wersje, wyjaśnia moment predykcji i wykluczone przypadki wycieku danych. | Określa zmienną docelową i sprawdza większość kolumn. | Brak informacji o pochodzeniu danych lub/wyciek zmiennej docelowej z przyszłości. |
| Eksperyment | Odtwarzalne, ograniczone ustawienia, uzasadniony podział walidacyjny,/zbiór testowy i punkt odniesienia; zapisuje dowody uruchomienia na żywo lub jawne przeszkody. | Opisuje podstawowe ustawienia, ale pomija niektóre limity lub dowody. | Używa niekontrolowanych ustawień domyślnych lub zmyśla pomyślne uruchomienie. |
| Interpretacja | Wyjaśnia metrykę, niezrównoważenie klas, niepewność i nieprzyczynowe interpretacje. | Podaje wyniki wraz z jednym ograniczeniem. | Traktuje zwycięzcę rankingu jako dowód bezpieczeństwa w rzeczywistych warunkach. |
| Operacje | Opcjonalne udostępnianie jest autoryzowane; odnotowuje usunięcie zasobów w określonym zakresie i pozostałe koszty albo uczciwie opisuje plan, który nie został zrealizowany. | Uwzględnia usuwanie zasobów, ale pomija niektóre z nich. | Pozostawia działające zasoby bez rozliczenia lub proponuje szeroko zakrojone usuwanie. |

## Opcjonalne dalsze materiały

Przeczytaj materiały firmy Microsoft: [Generatywna AI dla początkujących](https://github.com/microsoft/generative-ai-for-beginners)
aby porównać generowanie treści z przewidywaniem klasyfikacji na danych tabelarycznych.
Ten odrębny temat nie jest tu oceniany i nie wymaga dodatkowego wdrożenia;
skup się w tym zadaniu na klasycznym Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->