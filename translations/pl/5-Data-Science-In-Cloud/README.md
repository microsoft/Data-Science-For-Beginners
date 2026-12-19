# Nauka o danych w chmurze

![obraz chmury](../../../translated_images/pl/cloud-picture.f5526de3c6c6387b.webp)

> Zdjęcie: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) z [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Gdy dane lub obciążenia związane z trenowaniem przekraczają możliwości laptopa, pomocne mogą być zasoby chmurowe.
Te trzy lekcje wprowadzają zagadnienia związane z chmurą, a następnie omawiają klasyfikację danych tabelarycznych
za pomocą Azure Machine Learning Studio i obsługiwanego zestawu SDK Python
v2 (`azure-ai-ml`). Historyczny zbiór danych dotyczących niewydolności serca zawiera informacje o **zgonach w trakcie
obserwacji kontrolnej pacjentów z niewydolnością serca**, a nie o zawałach serca ani wystąpieniu
niewydolności serca. To przykład edukacyjny, a nie narzędzie do podejmowania decyzji klinicznych.

Obie ścieżki korzystają ze wspólnego kontraktu danych/schematu oraz opcjonalnego wdrożenia HTTPS zarządzanego przez usługę.
Przygotowanie lokalne i weryfikacja obiektów SDK nie wymagają konta Azure. Trenowanie na żywo
i wdrażanie wymagają jawnego zatwierdzenia obszaru roboczego, uprawnień, limitu przydziału i budżetu
; te elementy **nie** zostały zweryfikowane za pomocą testów offline.

![project-schema](../../../translated_images/pl/project-schema.420e56d495624541.webp)

## Tematy

1. [Dlaczego warto używać chmury w nauce o danych?](17-Introduction/README.md)
2. [Nauka o danych w chmurze: podejście „low-code/bez kodu” ](18-Low-Code/README.md)
3. [Nauka o danych w chmurze: ścieżka „Azure ML SDK” ](19-Azure/README.md)

## Dodatkowe materiały do nauki (opcjonalne)

Firma Microsoft [Generatywna sztuczna inteligencja dla początkujących](https://github.com/microsoft/generative-ai-for-beginners)
to materiał omawiający tworzenie aplikacji wykorzystujących generatywną sztuczną inteligencję. To odrębna, opcjonalna ścieżka nauki
— nie jest warunkiem wstępnym ani zamiennikiem klasycznego uczenia maszynowego na danych tabelarycznych omawianego w tym module
za pomocą Azure Machine Learning Studio i zestawu SDK v2.

## Podziękowania

Te lekcje powstały z ☁️ i 💕 dzięki pracy [Maud Levy](https://twitter.com/maudstweets) i [Tiffany Souterre](https://twitter.com/TiffanySouterre)

W przykładach dotyczących chmury wykorzystano zbiór danych [UCI Heart failure clinical records](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lekcja 19 wskazuje dokładny plik źródłowy i sumę kontrolną wykorzystane w obu lekcjach dotyczących chmury. Zbiór danych ma również
kopię [w serwisie Kaggle udostępnioną przez Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
nie zastępuj po cichu bajtów z kopii bajtami ze sprawdzonego źródła.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->