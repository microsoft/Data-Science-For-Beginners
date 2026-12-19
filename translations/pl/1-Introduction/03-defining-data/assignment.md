# Klasyfikowanie zbiorów danych

## Instrukcje

Postępuj zgodnie z poleceniami w tym zadaniu, aby wskazać i sklasyfikować dane, przypisując im po jednym z następujących typów:

**Typy struktury**: Ustrukturyzowane, częściowo ustrukturyzowane lub nieustrukturyzowane

**Typy wartości**: Jakościowe lub ilościowe 

**Typy źródeł**: Pierwotne lub wtórne

Określ, czyją perspektywę przyjmujesz i które pola klasyfikujesz. Uzasadnij każdy wybór jednym zdaniem; możesz uwzględnić mieszane pola i uzasadnione alternatywy. Samo rozszerzenie pliku nie przesądza o odpowiedzi.

1. Firma została przejęta i ma teraz spółkę macierzystą. Naukowcy zajmujący się danymi otrzymali od spółki macierzystej arkusz kalkulacyjny z numerami telefonów klientów. 

Typ struktury:

Typ wartości: 

Typ źródła: 

---

2. Inteligentny zegarek zbierał dane o tętnie użytkownika, a surowe dane zapisano w formacie JSON.

Typ struktury:

Typ wartości: 

Typ źródła: 

---

3. Ankieta dotycząca morale pracowników, przeprowadzona w miejscu pracy i zapisana w pliku CSV. 

Typ struktury:

Typ wartości: 

Typ źródła: 

---

4. Astrofizycy uzyskują dostęp do bazy danych galaktyk zebranych przez sondę kosmiczną. Dane zawierają liczbę planet w każdej galaktyce.

Typ struktury:

Typ wartości: 

Typ źródła: 

---

5. Aplikacja do zarządzania finansami osobistymi korzysta z interfejsów API, aby połączyć się z kontami finansowymi użytkownika i obliczyć jego majątek netto. Użytkownik widzi wszystkie swoje transakcje w układzie wierszy i kolumn, podobnym do arkusza kalkulacyjnego.

Typ struktury:

Typ wartości: 

Typ źródła: 

## Kryteria oceny

Wzorowo | Zadowalająco | Wymaga poprawy
--- | --- | -- |
Klasyfikuje wszystkie pięć scenariuszy, wyjaśnia typy pól i perspektywę badacza oraz uzasadnia niejednoznaczności | Podaje uzasadnione klasyfikacje i powody dla co najmniej trzech scenariuszy | Podaje nieuzasadnione etykiety lub omawia mniej niż trzy scenariusze |

## Przykładowe uzasadnienia

1. **Numery telefonów klientów**: ustrukturyzowany arkusz kalkulacyjny; jakościowe identyfikatory; wtórne dla analityków, którzy je otrzymali. Działania arytmetyczne na numerach telefonów nie mają sensu.
2. **Odczyty z zegarka**: częściowo ustrukturyzowany JSON (lub ustrukturyzowany, jeśli stosowany jest stały schemat); ilościowe dane o tętnie oraz znaczniki czasu; pierwotne dla użytkownika zbierającego odczyty na potrzeby tego badania, wtórne dla badacza, który wykorzystuje je ponownie.
3. **Ankieta dotycząca morale**: ustrukturyzowany plik CSV; kategorie porządkowe dla skal ocen oraz jakościowe odpowiedzi otwarte. Wyniki wymagają uzasadnionej analizy, a nie założenia, że odstępy między kategoriami są równe. Pierwotne dla zespołu przeprowadzającego ankietę; wtórne, gdy są ponownie wykorzystywane.
4. **Baza danych galaktyk**: ustrukturyzowana tabela; ilościowe liczby oraz jakościowe identyfikatory galaktyk; pierwotne dla badania prowadzonego w ramach misji zbierającej dane, wtórne dla innych analityków. To, czy pomiary rzeczywiście uzasadniają podane liczby planet, jest odrębną kwestią jakości danych.
5. **Aplikacja finansowa**: ustrukturyzowana tabela transakcji zawierająca ilościowe kwoty, jakościowe identyfikatory kont oraz daty. Zazwyczaj wtórne na potrzeby analiz aplikacji, ponieważ transakcje zostały zebrane przez bank.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->