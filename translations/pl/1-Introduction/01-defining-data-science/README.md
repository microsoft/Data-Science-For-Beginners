# Definicja analizy danych

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definicja analizy danych - _Notatka graficzna autorstwa [@nitya](https://twitter.com/nitya)_               |

---

[![Film o definicji analizy danych](../../../../translated_images/pl/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Czym są dane?

W codziennym życiu nieustannie otaczają nas dane. Tekst, który teraz czytasz, to dane. Lista numerów telefonów znajomych w smartfonie to dane, podobnie jak aktualny czas wyświetlany na zegarku. Jako ludzie naturalnie posługujemy się danymi, licząc posiadane pieniądze lub pisząc listy do znajomych.

Jednak dane stały się znacznie ważniejsze wraz z pojawieniem się komputerów. Podstawową rolą komputerów jest wykonywanie obliczeń, ale potrzebują one danych, na których mogą działać. Musimy więc zrozumieć, jak komputery przechowują i przetwarzają dane.

Wraz z pojawieniem się Internetu wzrosła rola komputerów jako urządzeń do obsługi danych. Obecnie coraz częściej używamy komputerów do przetwarzania danych i komunikacji, a nie do samych obliczeń. Kiedy piszemy e-mail do znajomego lub szukamy informacji w Internecie, w istocie tworzymy, przechowujemy, przesyłamy i przekształcamy dane.
> Czy pamiętasz, kiedy ostatnio używano komputerów do wykonania rzeczywistych obliczeń? 

## Czym jest analiza danych?

W [Wikipedii](https://en.wikipedia.org/wiki/Data_science), **analiza danych** jest definiowana jako *dziedzina nauki, która wykorzystuje metody naukowe do wydobywania wiedzy i wniosków z danych ustrukturyzowanych i nieustrukturyzowanych oraz stosuje tę wiedzę i praktyczne wnioski z danych w wielu różnych obszarach zastosowań*. 

Ta definicja podkreśla następujące ważne aspekty analizy danych:

* Głównym celem analizy danych jest **wydobywanie wiedzy** z danych, innymi słowy - **zrozumienie** danych, znalezienie ukrytych zależności i zbudowanie **modelu**.
* Analiza danych wykorzystuje **metody naukowe**, takie jak rachunek prawdopodobieństwa i statystyka. W rzeczywistości, gdy termin *analiza danych* został wprowadzony, niektórzy twierdzili, że jest to tylko nowa, modna nazwa statystyki. Obecnie stało się jasne, że ta dziedzina jest znacznie szersza.    
* Uzyskaną wiedzę należy wykorzystać do wyciągnięcia **praktycznych wniosków**, czyli takich, które można zastosować w rzeczywistych sytuacjach biznesowych.
* Powinniśmy umieć pracować zarówno z danymi **ustrukturyzowanymi** jak i **nieustrukturyzowanymi** Różne rodzaje danych omówimy w dalszej części kursu.
* **Dziedzina zastosowania** jest ważnym pojęciem, a osoby zajmujące się analizą danych często potrzebują przynajmniej pewnej wiedzy o dziedzinie, której dotyczy problem, na przykład o finansach, medycynie czy marketingu.

> Innym ważnym aspektem analizy danych jest badanie sposobów gromadzenia, przechowywania i przetwarzania danych za pomocą komputerów. Statystyka dostarcza nam podstaw matematycznych, natomiast analiza danych stosuje pojęcia matematyczne, aby wyciągać wnioski z danych.

Jeden ze sposobów (przypisywany [Jimowi Grayowi](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) spojrzenia na analizę danych polega na uznaniu jej za odrębny paradygmat nauki:

* **Empiryczny**, w którym opieramy się głównie na obserwacjach i wynikach eksperymentów
* **Teoretyczny**, w którym nowe koncepcje wynikają z istniejącej wiedzy naukowej
* **Obliczeniowy**, w którym odkrywamy nowe zasady na podstawie eksperymentów obliczeniowych
* **Oparty na danych**, polegający na odkrywaniu zależności i wzorców w danych  

## Inne powiązane dziedziny

Ponieważ dane są wszechobecne, sama analiza danych jest również szeroką dziedziną, obejmującą zagadnienia z wielu innych dyscyplin.

<dl>
<dt>Bazy danych</dt>
<dd>
Kluczową kwestią jest <b>jak przechowywać</b> dane, czyli jak je ustrukturyzować, aby umożliwić ich szybsze przetwarzanie. Istnieją różne typy baz danych, które przechowują dane ustrukturyzowane i nieustrukturyzowane, a które <a href="../../2-Working-With-Data/README.md">omówimy na naszym kursie</a>.
</dd>
<dt>Big Data</dt>
<dd>
Często musimy przechowywać i przetwarzać bardzo duże ilości danych o stosunkowo prostej strukturze. Istnieją specjalne metody i narzędzia do przechowywania takich danych w sposób rozproszony w klastrze komputerów oraz ich wydajnego przetwarzania.
</dd>
<dt>Uczenie maszynowe</dt>
<dd>
Jednym ze sposobów zrozumienia danych jest <b>zbudowanie modelu</b> który będzie w stanie przewidzieć pożądany wynik. Tworzenie modeli na podstawie danych nazywa się <b>uczeniem maszynowym</b>. Warto zapoznać się z naszym <a href="https://aka.ms/ml-beginners">Programem nauczania „Uczenie maszynowe dla początkujących”</a> aby dowiedzieć się więcej na ten temat.
</dd>
<dt>Sztuczna inteligencja</dt>
<dd>
Sztuczna inteligencja (AI) rozwija systemy wykonujące takie zadania jak rozumowanie, percepcja i przetwarzanie języka. Niektóre metody wykorzystują wyuczone modele, inne zaś jawne reguły. Uczenie maszynowe jest jedną z dziedzin AI. Systemy te mogą pomóc w wydobywaniu ustrukturyzowanych informacji z tekstu lub obrazów, ale ich przewidywania nie świadczą o rozumieniu podobnym do ludzkiego.
</dd>
<dt>Wizualizacja</dt>
<dd>
Ogromne ilości danych są niezrozumiałe dla człowieka, ale kiedy tworzymy na ich podstawie przydatne wizualizacje, możemy lepiej zrozumieć dane i wyciągnąć pewne wnioski. Dlatego warto znać wiele sposobów wizualizacji informacji — zagadnienie to omówimy w <a href="../../3-Data-Visualization/README.md">Sekcji 3</a> naszego kursu. Powiązane dziedziny obejmują również <b>infografiki</b>oraz <b>interakcję człowiek–komputer</b> w ogólności. 
</dd>
</dl>

## Rodzaje danych

Jak już wspomnieliśmy, dane są wszędzie. Warto rozróżniać **ustrukturyzowane** i **nieustrukturyzowane** reprezentacje. Dane ustrukturyzowane są zgodne z określonym schematem, często mają postać tabeli lub zbioru tabel. Treści nieustrukturyzowane, takie jak proza lub obraz, nie są bezpośrednio zgodne ze schematem tabelarycznym. **Półustrukturyzowane** dane wykorzystują takie elementy jak nazwane pola lub tagi, niekoniecznie mając jeden stały układ tabeli. Plik może zawierać dowolną z tych reprezentacji.

| Ustrukturyzowane                                                                   | Częściowo ustrukturyzowane                                                                                | Nieustrukturyzowane                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista osób wraz z ich numerami telefonów                                      | Strony Wikipedii z linkami                                                                     | Tekst Encyclopedia Britannica        |
| Temperatura we wszystkich pomieszczeniach budynku co minutę przez ostatnie 20 lat | Zbiór artykułów naukowych w formacie JSON z autorami, datą publikacji i abstraktem | Udostępniony katalog plików z dokumentami firmowymi     |
| Liczba osób wchodzących do budynku w poszczególnych godzinach                              | Strony internetowe                                                                                 | Obrazy użyte za zgodą             |

## Skąd pozyskiwać dane

Istnieje wiele możliwych źródeł danych i nie sposób wymienić ich wszystkich! Wspomnijmy jednak o kilku typowych źródłach danych:

* **Ustrukturyzowane**
  - **Internet rzeczy** (IoT), w tym dane z różnych czujników, takich jak czujniki temperatury lub ciśnienia, dostarczają wielu przydatnych informacji. Na przykład, jeśli budynek biurowy jest wyposażony w czujniki IoT, możemy automatycznie sterować ogrzewaniem i oświetleniem, aby zminimalizować koszty. 
  - **Ankiety** które prosimy użytkowników wypełnić po dokonaniu zakupu lub odwiedzeniu witryny.
  - **Analiza zachowań** może na przykład pomóc nam zrozumieć, jak daleko użytkownik zagłębia się w witrynę i jaki jest typowy powód jej opuszczenia.
* **Nieustrukturyzowane**
  - **Teksty** mogą być bogatym źródłem informacji, takich jak ogólny **wynik analizy sentymentu**, lub wyodrębnienie słów kluczowych i znaczenia semantycznego.
  - **Obrazy** lub **wideo**. Nagranie z kamery monitoringu można wykorzystać do oszacowania natężenia ruchu na drodze i informowania ludzi o potencjalnych korkach.
* **Częściowo ustrukturyzowane**
  - serwera WWW **dzienniki**, takie jak rekordy JSON, mogą pomóc zliczać żądania kierowane do różnych stron. Sam znacznik czasu żądania nie mówi nam, jak długo ktoś czytał stronę.
  - **Dane z serwisów społecznościowych** mogą opisywać powiązania i interakcje. Nie określają czyjejś osobowości ani zamiarów. Zbieraj i analizuj dane osobowe wyłącznie w odpowiednim celu i za zgodą.

Znając różne możliwe źródła danych, możesz zastanowić się nad scenariuszami, w których techniki analizy danych pozwolą lepiej zrozumieć sytuację i usprawnić procesy biznesowe. 

## Co można zrobić z danymi

W analizie danych skupiamy się na następujących etapach pracy z danymi:

<dl>
<dt>1) Pozyskiwanie danych</dt>
<dd>
Pierwszym krokiem jest zebranie danych. W wielu przypadkach może to być prosty proces, na przykład gdy dane trafiają do bazy danych z aplikacji internetowej, ale czasami musimy zastosować specjalne techniki. Na przykład dane z czujników IoT mogą być przytłaczające, dlatego dobrą praktyką jest używanie punktów końcowych buforujących, takich jak IoT Hub, aby zebrać wszystkie dane przed dalszym przetwarzaniem.
</dd>
<dt>2) Przechowywanie danych</dt>
<dd>
Przechowywanie danych może być trudne, zwłaszcza gdy mówimy o dużych zbiorach danych. Decydując o sposobie przechowywania danych, warto przewidzieć, w jaki sposób chcemy je później odpytywać. Dane można przechowywać na kilka sposobów:
<ul>
<li>Relacyjna baza danych przechowuje zbiór tabel i używa specjalnego języka o nazwie SQL do ich odpytywania. Zazwyczaj tabele są zorganizowane w różne grupy zwane schematami. W wielu przypadkach musimy przekształcić dane z ich pierwotnej postaci, aby dopasować je do schematu.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> mogą przechowywać dokumenty, pary klucz-wartość, grafy lub inne modele. Na przykład Azure Cosmos DB for NoSQL przechowuje dokumenty JSON i obsługuje zapytania podobne do SQL. Walidacja schematów, złączenia i ograniczenia dotyczące relacji różnią się w zależności od produktu; elastyczny schemat nie eliminuje potrzeby walidowania danych.</li>
<li>Jezioro <a href="https://en.wikipedia.org/wiki/Data_lake">danych</a> może przechowywać dane ustrukturyzowane, częściowo ustrukturyzowane i nieustrukturyzowane w postaci pierwotnej lub przetworzonej. Duże zbiory mogą wymagać przetwarzania rozproszonego. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, na przykład, jest kolumnowym formatem danych tabelarycznych, często przechowywanym w jeziorze danych.</li>
</ul>
</dd>
<dt>3) Przetwarzanie danych</dt>
<dd>
To najbardziej ekscytująca część drogi danych, która polega na przekształcaniu danych z ich pierwotnej postaci w postać, którą można wykorzystać do wizualizacji/trenowania modeli. W przypadku pracy z danymi nieustrukturyzowanymi, takimi jak tekst lub obrazy, możemy potrzebować technik AI do wyodrębniania <b>cech</b> z danych, przekształcając je tym samym w postać ustrukturyzowaną.
</dd>
<dt>4) Wizualizacja / Wnioski człowieka</dt>
<dd>
Często musimy wizualizować dane, aby je zrozumieć. Różne wizualizacje mogą ujawnić wzorce, luki lub zaskakujące wartości. Techniki statystyczne pomagają oceniać hipotezy i określać siłę powiązań, ale zaobserwowana korelacja nie dowodzi związku przyczynowego.
</dd>
<dt>5) Trenowanie modelu predykcyjnego</dt>
<dd>
Ponieważ ostatecznym celem nauki o danych jest podejmowanie decyzji na podstawie danych, możemy chcieć skorzystać z technik <a href="http://github.com/microsoft/ml-for-beginners">uczenia maszynowego</a> do zbudowania modelu predykcyjnego. Następnie możemy używać go do przewidywania na podstawie nowych zbiorów danych o podobnej strukturze.
</dd>
</dl>

Oczywiście, w zależności od danych, niektóre etapy mogą zostać pominięte (np. gdy mamy już dane w bazie lub gdy nie musimy trenować modelu), a niektóre mogą zostać powtórzone kilka razy (na przykład przetwarzanie danych).

## Cyfryzacja i transformacja cyfrowa

W ostatniej dekadzie wiele firm zaczęło rozumieć znaczenie danych przy podejmowaniu decyzji biznesowych. Aby zastosować zasady analizy danych w prowadzeniu firmy, trzeba najpierw zebrać dane, czyli przenieść procesy biznesowe do postaci cyfrowej. Nazywa się to **cyfryzacją**.  Zastosowanie technik analizy do tych danych w celu wspierania decyzji może prowadzić do znacznego wzrostu produktywności (a nawet zmiany modelu biznesowego), co nazywa się **transformacją cyfrową**.

Rozważmy przykład. Załóżmy, że mamy kurs analizy danych (taki jak ten) który prowadzimy online dla uczestników, i chcemy wykorzystać analizę danych do jego ulepszenia. Jak możemy to zrobić?

Możemy zacząć od pytania: „Co można scyfryzować?”. Najprostszym sposobem byłoby zmierzenie czasu, jakiego każda osoba potrzebuje na ukończenie każdego modułu, oraz sprawdzenie zdobytej wiedzy za pomocą testu wielokrotnego wyboru na koniec każdego modułu. Obliczając średni czas ukończenia dla wszystkich uczestników, możemy ustalić, które moduły sprawiają im najwięcej trudności, i popracować nad ich uproszczeniem.

> Można argumentować, że to podejście nie jest idealne, ponieważ moduły mogą mieć różną długość. Prawdopodobnie sprawiedliwiej byłoby podzielić czas przez długość modułu (wyrażoną liczbą znaków)i zamiast tego porównać uzyskane wartości.

Gdy zaczynamy analizować wyniki testów wielokrotnego wyboru, możemy spróbować ustalić, które pojęcia sprawiają uczniom trudności ze zrozumieniem, i wykorzystać te informacje do ulepszenia treści. Aby to zrobić, musimy zaprojektować testy tak, by każde pytanie odpowiadało określonemu pojęciu lub partii wiedzy.

Możemy również porównywać wzorce ukończenia kursu w różnych warunkach nauki, takich jak rodzaj urządzenia czy dostęp do cichego miejsca do nauki, o ile informacje te można odpowiednio gromadzić. Sam czas ukończenia nie mierzy umiejętności: mogą na niego wpływać wcześniejsze doświadczenie, potrzeby związane z dostępnością, przerwy i jakość połączenia. Przed wprowadzeniem zmian w kursie połącz te pomiary z dobrowolnymi opiniami osób uczących się, zamiast wykluczać je ze względu na wiek lub inną kategorię demograficzną.

## Cele edukacyjne i wymagania wstępne

Opiszesz proces nauki o danych, odróżnisz obserwację od uzasadnionego wniosku i prześledzisz przykład tekstu od pozyskania do wizualizacji. Nie jest wymagana wcześniejsza znajomość statystyki; podstawowa znajomość Pythona przyda się w opcjonalnym notatniku. Skorzystaj z głównego [przewodnika instalacji](../../INSTALLATION.md).

Przed zebraniem danych określ cel, uprawnienia oraz okres przechowywania. Przydatna analiza może zakończyć się na czytelnej wizualizacji lub podjęciu decyzji; trenowanie modelu predykcyjnego nie zawsze jest konieczne.

## 🚀 Wyzwanie

### Konfiguracja i oczekiwany rezultat

Postępuj zgodnie z głównym [przewodnikiem instalacji](../../INSTALLATION.md) i zainstaluj wymagane zależności przed wybraniem jądra notatnika. Uruchamiaj każdy notatnik z jego własnego katalogu. Domyślnie wymagany jest dostęp do Wikipedii na żywo; notatnik wyjaśnia, jak dostarczyć zapisany artykuł HTML za pomocą `WIKIPEDIA_HTML` w trybie offline. Niedostępny artykuł oznacza zablokowany etap pozyskiwania danych, a nie pomyślną analizę pustego zbioru.

Notatnik generuje niepusty tekst artykułu, wyniki słów kluczowych, wykres słupkowy i chmurę słów w `outputs` (lub `COURSE_OUTPUT_DIR`). Nigdy nie nadpisuje śledzonej ilustracji. [notatnik referencyjny](solution/notebook.ipynb) analizuje uczenie maszynowe; rankingi zależą od pobranego artykułu. Porównaj co najmniej trzy frazy i wyjaśnij, dlaczego wynik słowa kluczowego nie jest wnioskiem naukowym.

W tym wyzwaniu spróbujemy znaleźć pojęcia związane z dziedziną nauki o danych, analizując teksty. Pobierzemy i przetworzymy artykuł z Wikipedii o nauce o danych, a następnie stworzymy taką chmurę słów:

![Chmura słów dla nauki o danych](../../../../translated_images/pl/ds_wordcloud.664a7c07dca57de0.webp)

Odwiedź [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore'), aby zapoznać się z kodem. Możesz też uruchomić kod i zobaczyć, jak wykonuje wszystkie przekształcenia danych w czasie rzeczywistym. 

> Jeśli nie wiesz, jak uruchamiać kod w notatniku Jupyter, zajrzyj do [tego artykułu](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Zadania

* **Zadanie 1**: Zmodyfikuj powyższy kod, aby znaleźć powiązane pojęcia dotyczące dziedzin **Big Data** i **uczenia maszynowego**
* **Zadanie 2**: [Przemyśl scenariusze związane z nauką o danych](assignment.md)

## Podziękowania

Ta lekcja została opracowana z ♥️ przez [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->