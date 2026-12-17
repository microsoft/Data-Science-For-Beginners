# Powtarzalny eksperyment z Azure ML SDK v2

## Instrukcje

Użyj danych dotyczących niewydolności serca z lekcji albo zaproponuj inny licencjonowany tabelaryczny
zbiór danych do klasyfikacji z jawną zmienną docelową i momentem predykcji. Nie używaj
prywatnych kart pacjentów. Przygotuj słownik danych, źródło/licencję/sumę kontrolną,
treningowy/testowy podział danych i uzasadnienie wykluczenia wycieku danych.

Uruchom lokalne testy schematu/ładunku i skonstruuj zadanie AutoML w SDK v2 z
jawnymi wersjami danych, metryką walidacyjną i ograniczeniami czasu/obliczeń.
Wyjaśnij, jak porównasz wyniki z prostym punktem odniesienia. Nie używaj końcowego zbioru testowego
do wyboru modelu.

Tylko przy zatwierdzonym obszarze roboczym, uprawnieniach, limicie i budżecie uruchom trenowanie i
zarejestruj wybrany model. Zapisz skróty źródła/i podziału, wersję danych, identyfikatory zadań nadrzędnego
i podrzędnego, rozstrzygniętą wersję środowiska, metrykę i wersję modelu.
Opcjonalne wdrożenie zarządzane przez HTTPS wymaga osobnej zgody na budżet, prawidłowych kontroli
żądania/i odpowiedzi oraz udokumentowanych dowodów ograniczonego zakresu sprzątania. Omów ograniczenia modelu;
nie twierdź, że jest to kliniczny system predykcyjny ani że etykiety są gwarantowane.

Jeśli nie masz dostępu, prześlij lokalne dowody i oznacz każdy etap wymagający działania na żywo jako **zablokowany**.
Uczciwa praca wykonana offline może spełnić kryteria oceny; nie oznacza to
akceptacji w chmurze. Porównaj swoją pracę z [materiałem referencyjnym](solution/notebook.ipynb).

## Kryteria oceny

| Kryterium | Wzorowo | Zadowalająco | Wymaga poprawy |
| --- | --- | --- | --- |
| Dane/projekt ewaluacji | Podaje licencję i sumę kontrolną; uzasadnia dobór cech, moment predykcji, podział danych, metrykę i punkt odniesienia. | Definiuje zmienną docelową i podział danych, wskazując niektóre ograniczenia. | Wyciek zmiennej docelowej,/informacji z przyszłości lub brak informacji o pochodzeniu danych. |
| SDK/powtarzalność | Używa SDK v2, jawnych wersji oraz pomyślnie przechodzących lokalnych kontroli/API schematu; zapisuje pochodzenie danych i zadań w środowisku na żywo albo jasno oznacza zablokowane etapy. | Tworzy prawidłowe zadanie i zapisuje większość danych wejściowych. | Używa przestarzałych interfejsów API lub twierdzi, że nieuruchomione etapy zakończyły się powodzeniem. |
| Interpretacja | Wyjaśnia niepewność, niezrównoważenie klas i użycie zbioru holdout bez gwarantowania wyników. | Podaje wyniki z zastrzeżeniem dotyczącym ograniczeń. | Traktuje metryki rankingowe jako dowód trafności klinicznej lub związku przyczynowego. |
| Koszty/operacje | Stosuje trenowanie bez kosztów, ograniczone przeszukiwanie, opcjonalne udostępnianie i potwierdzenie sprzątania o ograniczonym zakresie (albo jawny plan sprzątania, którego nie zrealizowano). | Opisuje obliczenia i sprzątanie, ale pomija koszty pozostałe po zakończeniu. | Nie rozlicza płatnych zasobów albo proponuje szeroko zakrojone usuwanie. |

## Opcjonalna dalsza nauka

Kurs firmy Microsoft [Generatywna AI dla początkujących](https://github.com/microsoft/generative-ai-for-beginners)
to osobna ścieżka tworzenia aplikacji. W ramach nieocenianego ćwiczenia do czytania
porównaj pytania dotyczące ewaluacji z metrykami tego zadania klasyfikacyjnego i
wstrzymanym zbiorem testowym. Nie zastępuj przepływu pracy Azure ML SDK v2 ani nie wdrażaj
dodatkowych zasobów na potrzeby tego porównania.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->