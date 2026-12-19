# Poradnik nauki: nabierz pewności w pracy z danymi

Witaj! Nie musisz rozumieć całej dziedziny data science, zanim
zaczniesz. Zacznij od pytania, które Cię interesuje, przeanalizuj jeden niewielki przykład,
a następnie wykorzystaj zdobytą wiedzę, by zadać lepsze pytanie.

Ten poradnik pomoże Ci przejść przez [program obejmujący 20 lekcji](README.md#lessons).
To uzupełnienie lekcji, a nie zamiennik ich wyjaśnień,
zbiorów danych, quizów ani zadań. W miarę postępów rób własne notatki.

## Wprowadzenie

Nauka o danych wykorzystuje obserwacje do badania pytań. Na przykład lista
dziennych temperatur może pomóc opisać tydzień, ale nie wyjaśni wszystkich
przyczyn zmiany pogody. Umiejętność rozróżnienia tego, co pokazują dane, od tego, czego
nie można na ich podstawie stwierdzić, jest równie ważna jak nauka pisania kodu.

Przejdziesz od pytań i odpowiedzialnego korzystania z danych do ich przygotowania, tworzenia wykresów
i komunikacji. W dalszych lekcjach poznasz usługi chmurowe i uczenie
maszynowe, w którym program uczy się wzorców na przykładach. Najpierw wykonaj
ćwiczenia lokalne; do rozpoczęcia nauki nie potrzebujesz konta Azure.

## Cele nauki

Celem jest wyjaśnianie swoich wyborów, a nie tylko odtwarzanie wyników. Przydatny
wynik uwzględnia pytanie, użyte dane, wykonane kroki i ograniczenia
wyciągniętego wniosku.

Użyj poniższych celów, aby sprawdzić swoje postępy. Jeśli któryś nadal wydaje się nieznany,
wróć do odpowiedniej lekcji i spróbuj mniejszego przykładu, zanim przejdziesz dalej.

- **Zadawaj trafne pytania**: Określ, czego chcesz się dowiedzieć i czy dostępne
  obserwacje mogą pomóc znaleźć odpowiedź.
- **Odpowiedzialnie pracuj z danymi**: Sprawdź uprawnienia, prywatność i potencjalne obciążenie,
  czyli systematyczne zniekształcenie danych lub sposobu ich interpretacji.
- **Przygotowuj i analizuj obserwacje**: Znajduj brakujące wartości, porównuj grupy i
  dobieraj obliczenia odpowiednie do pytania.
- **Jasno wyjaśniaj wyniki**: Dobierz wykres, opisz jego jednostki
  i nie twierdź, że zależność dowodzi związku przyczynowo-skutkowego.
- **Dbaj o odtwarzalność swojej pracy**: Zapisuj wystarczająco dużo informacji, aby inna osoba
  mogła powtórzyć Twoje kroki na tych samych danych i w tym samym oprogramowaniu.

## Niezbędne podstawy

Zacznij od [instrukcji instalacji](INSTALLATION.md), a następnie uruchom jeden z
[przykładów wprowadzających](examples/README.md). Te krótkie programy pozwolą Ci
sprawdzić konfigurację przed otwarciem dłuższego notatnika.

Notatnik łączy objaśnienia z komórkami kodu, które można uruchamiać. Jego *jądro* to
proces uruchamiający kod i zapamiętujący wartości między komórkami. Ponowne uruchomienie
jądra i wykonywanie komórek po kolei pomaga wykryć kroki, które przypadkowo
zależą od wcześniejszego eksperymentu.

- **Podstawy Pythona**: Ćwicz zapisywanie wartości, korzystanie z listy elementów i wywoływanie
  funkcji, czyli nazwanej operacji, która może przyjmować dane wejściowe i zwracać
  wynik. Lekcja 07 rozwija te zagadnienia, zamiast uczyć całego Pythona od podstaw.
- **Osobne środowisko**: Korzystaj ze środowiska Pythona udokumentowanego w kursie,
  czyli zbioru pakietów odseparowanego od innych projektów. Zamiast
  instalować dowolne dostępne wersje, stosuj się do informacji o obsługiwanych wersjach i
  zabezpieczeniach w instrukcji instalacji.
- **Miejsce na Twoją pracę**: Przechowuj notatki i kopie ćwiczeń oddzielnie od
  rozwiązań referencyjnych. Udostępniając fork, nie zatwierdzaj danych uwierzytelniających, prywatnych rekordów ani wygenerowanych
  wyników.

## Zaplanuj swoją ścieżkę

Kurs proponuje dziesięć tygodni, po dwie lekcje tygodniowo. Potraktuj to jako
pomoc w planowaniu, a nie termin: statystyka lub nowe narzędzie programistyczne mogą
wymagać dodatkowej sesji nauki.

Tabela podpowiada mały cel do osiągnięcia na każdym etapie. Wykonaj również
ćwiczenia z danej lekcji; te krótkie punkty kontrolne nie zastępują jej
zadania ani wskazówek dotyczących oceniania.

| Tydzień | Lekcje | Przydatny punkt kontrolny |
| --- | --- | --- |
| 1 | [01: Definiowanie nauki o danych](1-Introduction/01-defining-data-science/README.md) i [02: Etyka](1-Introduction/02-ethics/README.md) | Sformułuj pytanie i określ, na kogo może wpłynąć wykorzystanie danych. |
| 2 | [03: Definiowanie danych](1-Introduction/03-defining-data/README.md) i [04: Statystyka i prawdopodobieństwo](1-Introduction/04-stats-and-probability/README.md) | Opisz typy wartości w zbiorze danych i wyjaśnij jedną miarę podsumowującą, nie formułując wniosku przyczynowego. |
| 3 | [05: Dane relacyjne](2-Working-With-Data/05-relational-databases/README.md) i [06: Dane nierelacyjne](2-Working-With-Data/06-non-relational/README.md) | Wyjaśnij, kiedy powiązane tabele lub rekordy w postaci dokumentów pasują do danego pytania. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) i [08: Przygotowanie danych](2-Working-With-Data/08-data-preparation/README.md) | Wczytaj tabelę, sprawdź brakujące wartości i wyjaśnij jedną decyzję dotyczącą czyszczenia danych. |
| 5 | [09: Wielkości](3-Data-Visualization/09-visualization-quantities/README.md) i [10: Rozkłady](3-Data-Visualization/10-visualization-distributions/README.md) | Porównaj grupy i pokaż rozrzut pomiarów. |
| 6 | [11: Proporcje](3-Data-Visualization/11-visualization-proportions/README.md) i [12: Zależności](3-Data-Visualization/12-visualization-relationships/README.md) | Oznacz porównanie części do całości i wyjaśnij, dlaczego korelacja nie dowodzi związku przyczynowego. |
| 7 | [13: Czytelne wizualizacje](3-Data-Visualization/13-meaningful-visualizations/README.md) i [14: Cykl życia nauki o danych](4-Data-Science-Lifecycle/14-Introduction/README.md) | Dobierz wykres do odbiorców i zanotuj pochodzenie danych. |
| 8 | [15: Analiza](4-Data-Science-Lifecycle/15-analyzing/README.md) i [16: Komunikacja](4-Data-Science-Lifecycle/16-communication/README.md) | Przedstaw jedno odkrycie wraz z dowodami i ograniczeniami. |
| 9 | [17: Pojęcia związane z chmurą](5-Data-Science-In-Cloud/17-Introduction/README.md) i [18: Uczenie maszynowe bez kodowania](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Wyjaśnij, kiedy przydatne są zasoby chmurowe, oraz wskaż wymagane uprawnienia, koszty i potrzebne działania porządkowe. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) i [20: Przykłady z życia](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Odróżnij uczenie (się wzorców) od wnioskowania (czyli używania wytrenowanego modelu do tworzenia prognoz), a następnie oceń twierdzenie dotyczące rzeczywistego przypadku. |

Jeśli wolisz inny język do tworzenia wykresów,
[ścieżka wizualizacji w R](3-Data-Visualization/R/README.md) obejmuje lekcje 09–12.
Skorzystaj z osobnych instrukcji konfiguracji; działające środowisko Pythona nie instaluje R.

## Wypracuj rutynę nauki

Masz już plan przejścia przez kurs. Powtarzalna rutyna ułatwia
ustalenie, czy trudność wynika z nowego pojęcia, danych czy konfiguracji.

Spróbuj stosować tę samą kolejność podczas każdej lekcji. Quizy pomagają zauważyć,
do czego warto wrócić — nie są powodem do pośpiechu ani porównywania swojego tempa
z tempem innych osób.

1. **Rozwiąż quiz przed lekcją** i zanotuj nieznane terminy.
2. **Czytaj lekcję w krótkich częściach,**, wyjaśniając każdą nową ideę własnymi
   słowami, zanim skopiujesz jej kod.
3. **Uruchom przykład w udokumentowanym środowisku i katalogu roboczym**.
   Katalog roboczy to folder używany do rozwiązywania ścieżek względnych do plików.
4. **Zmień jedno dane wejściowe i przewidź wynik**. Porównaj swoje przewidywanie z
   tym, co faktycznie się wydarzy, a następnie spróbuj wykonać zadanie przed otwarciem rozwiązania.
5. **Rozwiąż quiz po lekcji i zapisz krótką refleksję:**: co się udało,
   co Cię zaskoczyło i do czego chcesz wrócić.

Niewypełniona komórka ćwiczenia jest czasem pozostawiona celowo. Skorzystaj z
instrukcji do lekcji oraz [poradnika walidacji](VALIDATION.md) aby odróżnić pozostawione uczniowi
TODO od przykładu referencyjnego, który powinien działać bez zmian.

## Przećwicz proste obliczenie

Zanim zaczniesz pracę z większym zbiorem danych, wykonaj obliczenie, które możesz sprawdzić ręcznie.
Trzy poniższe masy ptaków to **wymyślone wartości ćwiczeniowe w gramach,**, a nie
obserwacje ze zbioru danych o ptakach używanego w kursie ani próbka rzeczywistej populacji.

Uruchom każdy przykład w osobnej komórce Pythona. Każdy blok zawiera potrzebne
dane wejściowe, więc możesz go uruchomić niezależnie. Najpierw policzymy obserwacje,
następnie obliczymy ich średnią, a na końcu zamienimy obliczenie w funkcję wielokrotnego użytku.

### Krok 1: policz obserwacje

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Nawiasy kwadratowe tworzą *listę*, uporządkowany zbiór wartości.
`len` zlicza jej elementy, a `print` wyświetla wynik: `3`. Potraktuj to jako
sprawdzenie, ile pomiarów znajduje się na karcie pomiarowej, zanim je podsumujesz.

### Krok 2: oblicz średnią

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Średnia *arytmetyczna* to suma pomiarów podzielona przez ich liczbę.
Tutaj `20 + 35 + 45` wynosi `100`, a `100 / 3` wynosi około `33.3` gramów.
Możesz też wyobrazić sobie, że całkowita masa jest dzielona po równo między trzy obserwacje.

Program wyświetla `Mean mass: 33.3 g`. Znak `f` przed cudzysłowem
pozwala wyświetlić w tekście wartość umieszczoną w nawiasach klamrowych; `:.1f` wyświetla jedno miejsce po przecinku
. Zaokrąglenie wyświetlanej wartości nie zmienia zapisanego wyniku obliczeń.

### Krok 3: użyj obliczenia ponownie

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definiuje funkcję, a `masses` to nazwa listy przekazanej, gdy funkcja jest
wywoływana. `return` zwraca obliczoną średnią do miejsca wywołania. Wynik nadal
wynosi `Mean mass: 33.3 g`, ale teraz możesz ponownie użyć tej samej operacji dla innej
listy pomiarów liczbowych w gramach.

`if not masses` sprawdza, czy lista jest pusta. W takim przypadku
`raise ValueError(...)` zatrzymuje działanie i wyświetla jasny komunikat, zamiast dzielić przez zero.
Pusta lista nie oznacza średniej równej zero; oznacza, że nie można obliczyć średniej
z przekazanych obserwacji.

## Całość w praktyce

Ten prosty przykład przebiega według tego samego schematu co większa analiza: zadaj
pytanie, zbadaj obserwacje, wykonaj odpowiednie obliczenie i wyjaśnij
znaczenie wyniku. Wykres lub wytrenowany model poszerza zestaw narzędzi w tym procesie;
nie zwalnia jednak z konieczności samodzielnej oceny.

Korzystaj z tego cyklu, aby łączyć poszczególne części kursu. Kwestie uprawnień, prywatności i możliwego
obciążenia są istotne na każdym etapie, a nieoczekiwany wynik może skłonić Cię do powrotu do
pierwotnego pytania.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagram wykorzystuje Mermaid, tekstowy format diagramów obsługiwany przez GitHub.
Jeśli w Twojej przeglądarce zamiast rysunku wyświetla się kod źródłowy, odczytaj kolejne kroki jako:
pytanie, dane, przygotowanie, analiza, komunikacja, a następnie kolejne pytanie.

## Ćwiczenia z podpowiedziami

Policzyłeś obserwacje i obliczyłeś średnią. Teraz zmień dane wejściowe,
aby zobaczyć, które elementy wyniku zależą od danych, a które od ich
kolejności.

Przed każdą zmianą przewidź wynik, a następnie ponownie uruchom trzeci przykład.
Zachowaj oryginalne wartości w notatkach, aby móc porównać wyniki, zamiast
próbować je zapamiętać.

1. Dodaj `100` do listy ćwiczeniowej. Przewidź, czy średnia wzrośnie, czy spadnie.
2. Przywróć oryginalne wartości i zmień ich kolejność na `[45, 20, 35]`. Przewidź,
   czy zmiana kolejności wpłynie na średnią.
3. Spróbuj `mean_mass([])` po zdefiniowaniu funkcji. Przeczytaj komunikat o błędzie
   i wyjaśnij, dlaczego zwrócenie zera wprowadzałoby w błąd.
4. Napisz dwa zdania: jedno opisujące obliczoną średnią, a drugie
   wyjaśniające, dlaczego te wymyślone obserwacje nie opisują wszystkich ptaków.

Aby przejść dalej i pracować z rzeczywistymi danymi kursu, wypróbuj
[przykłady wczytywania i analizy](examples/README.md). Sprawdź źródło danych,
opisy kolumn i jednostki, zanim zinterpretujesz wartość.

## Omówienie rozwiązania

Po wykonaniu ćwiczeń porównaj swoje rozumowanie z poniższymi wyjaśnieniami.
Nieoczekiwany wynik to przydatna wskazówka: sprawdź wartości wejściowe i
działanie, zanim uznasz, że potrzebujesz bardziej złożonej metody.

Ta sama funkcja obsługuje dwie pierwsze zmiany, ponieważ przyjmuje listę jako
dane wejściowe. Trzecia zmiana celowo sprawdza działanie kontroli pustych danych; ten
błąd jest oczekiwany i nie oznacza, że instalacja jest uszkodzona.

- **Dodawanie większej obserwacji**: Suma wynosi teraz `200` a liczba elementów
  wynosi `4`, więc średnia to `50.0 g`. Duża wartość może znacząco przesunąć średnią,
  co jest jednym z powodów, dla których warto również sprawdzić rozkład.
- **Zmiana kolejności**: Suma i liczba elementów pozostają równe `100` i `3`, więc
  wyświetlana średnia pozostaje taka sama. `33.3 g`.
- **Usunięcie wszystkich obserwacji**: Funkcja zgłasza błąd `ValueError` z komunikatem
  `Provide at least one mass in grams.` Zbierz lub podaj prawidłowe obserwacje
  przed obliczeniem średniej.
- **Wyjaśnienie ograniczenia**: Możesz napisać: „Średnia z tych trzech wartości
  ćwiczeniowych wynosi około 33,3 g. Wymyślono je na potrzeby tego ćwiczenia, więc nie
  pozwalają określić średniej masy żadnej populacji ptaków”

## Sprawdzenie wiedzy

Zatrzymaj się i wyjaśnij te zagadnienia bez zaglądania do kodu. Umiejętność
wyjaśnienia ich prostymi słowami to dobry sposób, by sprawdzić, czy obliczenie
jest dla Ciebie zrozumiałe.

Jeśli odpowiedź nie jest jasna, wróć do prostego przykładu, zamiast dodawać kolejne
narzędzia. Swoje rozumowanie możesz porównać z sugerowanymi odpowiedziami poniżej.

1. Dlaczego średnia z pustej listy nie powinna wynosić zero?
2. Jeśli dwa pomiary zwykle rosną jednocześnie, czy dowodzi to, że jeden powoduje zmianę
   drugiego?

<details>
<summary>Porównaj swoje rozumowanie</summary>

Pusta lista nie zawiera żadnych obserwacji. Zero jest możliwym wynikiem pomiaru,
nie zastępuje brakujących dowodów.

Nie. Zależność może odzwierciedlać inne czynniki, sposób, w jaki obserwacje zostały
wybrane, lub przypadek. Ustalenie związku przyczynowego wymaga dodatkowych dowodów i
odpowiedniego schematu badania.

</details>

## Świętuj swoje postępy i wybierz kolejny krok

Masz ścieżkę nauki, powtarzalną rutynę lekcji i niewielkie obliczenie, które
potrafisz wyjaśnić i dostosować. Zachowaj te nawyki, gdy zbiory danych staną się większe:
sprawdzaj dane wejściowe, weryfikuj działanie i określaj ograniczenia wyniku.

Przejdź do następnej lekcji programu nauczania, zanim dodasz kolejną platformę.
Aktywności w chmurze wymagają własnych uprawnień i sprzątania, a pomyślne
lokalne lub zautomatyzowane sprawdzenie nie potwierdza, że każda hostowana usługa jest
dostępna na Twoim koncie.

- **Pogłębiaj wiedzę o klasycznym uczeniu maszynowym**: Kontynuuj naukę z kursem
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  jeśli chcesz poćwiczyć wybieranie i ocenianie modeli.
- **Poznaj szersze zagadnienia związane ze sztuczną inteligencją**: Skorzystaj z kursu
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) aby poznać
  podejścia wykraczające poza ten kurs nauki o danych.
- **Osobno poznaj generatywną sztuczną inteligencję**: Skorzystaj z kursu
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  dotyczącego systemów generujących treści. To opcjonalne rozszerzenie nie zastępuje
  klasycznej ścieżki kursu Azure Machine Learning.

Jeśli jakiś krok nie zadziała, skorzystaj z sekcji [rozwiązywanie problemów](TROUBLESHOOTING.md) oraz
[pomoc](SUPPORT.md), albo zapytaj na
[dedykowanym kanale Discord](https://aka.ms/foundry/discord).
Prosząc o pomoc, podaj lekcję, polecenie,
wersje oprogramowania i komunikat o błędzie, ale usuń dane logowania i dane osobowe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->