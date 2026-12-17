# Zyski Soda

## Instrukcje

Ten [arkusz kalkulacyjny Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) nie zawiera niektórych obliczeń. Najpierw otwórz osobną kopię w Excelu lub LibreOffice Calc. Podstawowe odejmowanie i `AVERAGE` są obsługiwane w obu programach, choć formatowanie może się różnić. Nie włączaj makr — w tym ćwiczeniu nie są potrzebne.

Twoje zadanie:

1. Oblicz zyski brutto za lata fiskalne 2015, 2016, 2017 i 2018
    - Zysk brutto = przychody operacyjne netto − koszt sprzedanych towarów
1. Oblicz średnią wszystkich zysków brutto. Spróbuj użyć do tego funkcji.
    - Średnia = suma zysków brutto podzielona przez liczbę lat fiskalnych (10)
    - Dokumentacja funkcji [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Źródło danych: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Kryteria oceny

Wzorowo | Zadowalająco | Wymaga poprawy
--- | --- | -- |
Wszystkie cztery brakujące zyski obliczono za pomocą formuł, średnia z dziesięciu lat odwołuje się do dziesięciu wartości liczbowych zysków, a jeden wynik został niezależnie sprawdzony | Zyski i średnia są poprawne, ale brakuje formuł lub niezależnego sprawdzenia | Brakujące lata, nieprawidłowe odejmowanie lub średnia obliczona dla niewłaściwego zakresu |

## Metoda referencyjna

W kolumnie każdego roku fiskalnego wpisz `=<revenue cell>-<cost cell>` w wierszu Zysk brutto, a następnie przeciągnij formułę przez cztery brakujące lata. Do podsumowania użyj `=AVERAGE(<ten gross-profit cells>)` i sprawdź, czy zakres zawiera dziesięć wartości liczbowych, a nie etykiety ani puste komórki. Zaznacz wypełnioną komórkę, aby sprawdzić, czy odwołania wskazują na **ten sam rok**. `SUM` z tych dziesięciu zysków, podzielona przez 10, powinna dać wynik `AVERAGE`.

W dołączonym skoroszycie wpisz `=I4-I5` w `I6` i przeciągnij do `L6`. Oczekiwane zyski (mln USD) wynoszą **26,812**, **25,398**, **22,155**, oraz **20,086**. W komórce `C8`, `=AVERAGE(C6:L6)` otrzymasz **25 061,2 mln USD**. Sprawdź `=SUM(C6:L6)/10` niezależnie. Te wartości dotyczą lat fiskalnych 2009–2018, a nie obecnej sytuacji finansowej firmy.

Zapisz osobny, uzupełniony skoroszyt i prześlij cztery zyski, średnią z dziesięciu lat, odwołania w formułach oraz zrzut ekranu lub dostępny tekstowy eksport. Pomyślne otwarcie kontenera ZIP nie potwierdza poprawnego przeliczenia formuł.

Aby umożliwić powtarzalne kontrole przez opiekunów, uruchom `python 2-Working-With-Data/tests/validate_spreadsheets.py` z katalogu głównego repozytorium, mając zainstalowane LibreOffice Calc i Poppler (`pdftotext` oraz `pdftoppm`) Zadanie kończy się powodzeniem i przelicza tymczasowe kopie, zmienia jeden z przychodów, aby sprawdzić aktualizację zależnych wyników, a także osobno weryfikuje przykład wykresu z lekcji 16. Raporty i wyrenderowane pliki trafiają do `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Ta bezinterfejsowa kontrola w Calc nie gwarantuje zgodności z interfejsem Excela ani nie uzupełnia oryginalnego skoroszytu ucznia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->