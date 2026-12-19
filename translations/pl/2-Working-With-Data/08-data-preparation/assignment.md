# Analiza danych z formularza

Klient testował [krótki formularz](../../../../2-Working-With-Data/08-data-preparation/index.html) służący do zebrania podstawowych danych o swojej bazie klientów. Przekazał Ci swoje ustalenia, abyś zweryfikował zebrane dane. Możesz otworzyć `index.html` stronę w przeglądarce, aby obejrzeć formularz.

Otrzymano [zestaw danych z rekordami CSV](../../../../data/form.csv) zawierający wpisy z formularza oraz kilka podstawowych wizualizacji. Klient zauważył, że niektóre wizualizacje wyglądają niepoprawnie, ale nie wie, jak to naprawić. Możesz je przeanalizować w [notatniku do zadania](assignment.ipynb).

## Instrukcje

Wykorzystaj techniki omówione w tej lekcji, aby zaproponować zmiany w formularzu, dzięki którym będzie on zbierał dokładne i spójne informacje. 

## Kryteria oceny

Wzorowo | Zadowalająco | Wymaga poprawy
--- | --- | -- |
Rozpoznaje niespójne stany//miesiące i problemy z walidacją formularza, proponuje dostępne rozwiązania, zachowuje surowe wartości i wyjaśnia brakujące// niejednoznaczne wpisy | Znajduje co najmniej dwa problemy i proponuje wiarygodne rozwiązania, ale nie przedstawia dowodów ani nie uwzględnia niejednoznaczności | Traktuje każdy odmienny zapis jako nową kategorię lub po cichu usuwa// odgaduje wartości |

## Przykładowe rozwiązanie

Kod HTML jest **celowo wadliwym przykładem**, nie jest to formularz przeznaczony do wdrożenia. Uruchom notatnik zadania z tego katalogu, korzystając z głównego środowiska Python; wczytuje on 10 wierszy i 3 kolumny z `data/form.csv`.

Sprawdź unikalne `state` i `birth_month` wartości przed czyszczeniem. Przyporządkuj zweryfikowane skróty i pełne nazwy stanów do jednej kanonicznej wartości, ujednolić białe znaki//wielkość liter oraz zweryfikuj miesiące względem znanej listy. Zachowaj surowe kolumny, oznacz nierozstrzygnięte wartości i porównaj liczbę wpisów przed//po; łączna liczba wpisów w kategoriach wraz z brakującymi wartościami musi nadal wynosić dziesięć. Nie zgaduj, w jakim stanie mieszka dana osoba ani w którym miesiącu się urodziła.

Zaproponuj jednoznaczne etykiety pól, czytelne formaty, odpowiednie listy wyboru, obsługę klawiatury i przydatne komunikaty o błędach. Walidacja w przeglądarce ułatwia przekazywanie informacji zwrotnej, ale w prawdziwej aplikacji należy ją powtórzyć po stronie serwera. Zbieraj tylko informacje potrzebne do określonego celu. Prześlij zastosowane mapowanie, poprawione wykresy i trzy uzasadnione rekomendacje dotyczące formularza; nie przesyłaj prawdziwych danych klientów.

## Rozwiązanie zadania w głównym notatniku

W osobnym końcowym TODO w `notebook.ipynb`, wiersz 13 powinien zachować `customer_id=13` oraz `purchase_amount=150.00`, znormalizować nazwę do `Diana Prince`, przyporządkować `U.S.A.` do `USA`, a wiek 250 oznaczyć jako brakujący do czasu wyjaśnienia. Dołącz go za pomocą `pd.concat` i oznacz do sprawdzenia oba rekordy o znormalizowanej nazwie; nie usuwaj nowego zakupu ani nie zakładaj, że oba rekordy dotyczą tej samej osoby. Pełna odpowiedź wyjaśnia każdą transformację i zachowuje wszystkie 13 identyfikatorów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->