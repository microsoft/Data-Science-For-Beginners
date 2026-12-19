# Poznaj zbiór danych Planetary Computer

## Instrukcje

Skorzystaj z publicznego [Catalog](https://planetarycomputer.microsoft.com/catalog) i
[Explorer](https://planetarycomputer.microsoft.com/explore) aby zbadać jeden
niewielki, powtarzalny przykład dotyczący zrównoważonego rozwoju. Subskrypcja Azure, konto,
aplikacja ani zarządzany Hub nie są wymagane do wykonania tego zadania.

1. Zapoznaj się z [przewodnikiem po Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   oraz opisem kolekcji, licencją, dostawcami, jednostkami i rozdzielczością.
2. Wybierz [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   lub inną udokumentowaną kolekcję. W ograniczonym przykładzie użyj obszaru Seattle
   obejmującego (długości geograficzne od -122.4 do -122.2; szerokości geograficzne od 47.5 do 47.7) oraz lipiec 2023 r.
3. Wyświetl pojedynczą scenę przed rozszerzeniem zapytania. Zapisz identyfikator elementu kolekcji/,
   pole ograniczające, daty, wybrane pasma/skalę kolorów i datę dostępu. Nie
   pobieraj całej kolekcji.
4. Dołącz zrzut ekranu i tekstowy opis tych samych widocznych danych.
   Odróżnij własne obserwacje od hipotez wymagających większej ilości danych.

### Alternatywa oparta na publicznych metadanych

Poniższy przykład w Pythonie, korzystający ze standardowej biblioteki, pobiera najwyżej jedną stronę zawierającą jeden
element. Wymaga dostępu do Internetu, ale nie logowania ani płatnych zasobów obliczeniowych. Nie pobiera
rastrów satelitarnych ani nie dowodzi, że Explorer je wyświetlił.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

To zapytanie zwróciło `LC08_L2SP_046027_20230731_02_T1` podczas przeglądu 11 grudnia 2026 r.
Kolejność lub zawartość Catalog może się zmienić; zapisz faktycznie otrzymany element,
zamiast wymuszać ten identyfikator. Obszar zajmowany przez scenę może wykraczać poza
żądane pole ograniczające. Metadane opisują obserwację, a nie wniosek
dotyczący środowiska.

Otwórz zwrócony link podglądu HTTPS, aby wyświetlić tę jedną scenę bez pobierania
jej pasm rastrowych w pełnej rozdzielczości. Podczas przeglądu pobrano przykładowy plik PNG o rozmiarze 1,24 MB i
poddano go oględzinom: przedstawia wodę, tereny zabudowane, roślinność,
góry i rozproszone jasne chmury/śnieg. Te obserwacje nie dowodzą
zmiany użytkowania gruntów ani trendu klimatycznego. Zapisz wybrane pasma czerwone/zielone/niebieskie oraz
ustawienia kolorów w zwróconym linku; działanie interaktywnego Explorer wymaga
osobnej weryfikacji.

### Alternatywa offline

Jeśli usługa, przeglądarka lub sieć są niedostępne, skorzystaj z dołączonej historycznej
ilustracji Explorer. Oznacz ją jako **ilustrację historyczną, a nie wynik nowego zapytania**.
Opisz wyłącznie to, co widać; oznacz kolekcję,/datę/i szczegóły pasm jako
nieznane i wyjaśnij, co należałoby zweryfikować. Możesz odpowiedzieć na te same pięć
pytań, ale nie wolno twierdzić, że przedstawiono nowy pomiar środowiskowy ani że zweryfikowano obecny interfejs
użytkownika.

![Historyczny interfejs Planetary Computer Explorer wykorzystany do krytycznej analizy offline](../../../../translated_images/pl/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Twoje zadanie

Odpowiedz na wszystkie pięć pytań:

1. Jakie cechy, jednostki oraz zasięg przestrzenny/i czasowy ma zbiór danych?
2. Jakie obserwacje uzasadnia wizualizacja, a co pozostaje hipotezą?
3. W jaki sposób te obserwacje mogą pomóc w analizie zagadnienia zrównoważonego rozwoju?
4. Jakie ograniczenia wynikają z rozdzielczości, chmur, próbkowania, zakresu dat lub sposobu renderowania?
5. Jaka alternatywna wizualizacja byłaby pomocna i jakich dodatkowych danych by wymagała?

## Rozszerzenie opcjonalne

Skorzystaj z udokumentowanego przykładowego notesu kolekcji na **swoim komputerze lokalnym** aby
zbadać niewielki podzbiór i utworzyć alternatywną wizualizację. Najpierw zapoznaj się z wymaganiami dotyczącymi jej
zależności, rozmiaru pobieranych danych i licencji. Podpisane adresy URL zasobów
mogą wygasnąć; zamiast publikować tokeny, skorzystaj z udokumentowanego procesu podpisywania Planetary Computer
. Przetwarzanie w chmurze nie jest wymagane ani dozwolone w ramach
tego zadania.

## Kryteria oceny

| Znakomicie | Zadowalająco | Wymaga poprawy |
| --- | --- | --- |
| Odpowiada na wszystkie pięć pytań; zapisuje możliwe do odtworzenia zapytanie/i ustawienia renderowania lub wyraźnie oznacza wariant offline; podaje licencję/i dostawcę; odróżnia obserwacje, niepewność i hipotezy dotyczące zrównoważonego rozwoju; przedstawia alternatywę tekstową. | Odpowiada na wszystkie pięć pytań, podając źródło i pewne ograniczenia, ale opis odtwarzalności lub interpretacji wymaga doprecyzowania. | Pomija pytania lub atrybucję, przedstawia historyczny obraz jako świeże dane albo wyciąga wnioski, których wizualizacja nie uzasadnia. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->