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
Kluczową kwestią jest <b>sposób przechowywania</b> danych, czyli nadania im struktury umożliwiającej szybsze przetwarzanie. Istnieją różne rodzaje baz danych przechowujących dane ustrukturyzowane i nieustrukturyzowane, które <a href="../../2-Working-With-Data/README.md">omówimy w naszym kursie</a>.
</dd>
<dt>Big Data</dt>
<dd>
Często musimy przechowywać i przetwarzać bardzo duże ilości danych o stosunkowo prostej strukturze. Istnieją specjalne podejścia i narzędzia do rozproszonego przechowywania takich danych w klastrze komputerów i ich wydajnego przetwarzania.
</dd>
<dt>Uczenie maszynowe</dt>
<dd>
Jednym ze sposobów zrozumienia danych jest <b>zbudowanie modelu</b> który będzie w stanie przewidzieć pożądany wynik. Tworzenie modeli na podstawie danych nazywa się <b>uczeniem maszynowym</b>. Więcej na ten temat można dowiedzieć się z naszego programu <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> poświęconego uczeniu maszynowemu.
</dd>
<dt>Sztuczna inteligencja</dt>
<dd>
Sztuczna inteligencja (AI) również opiera się na danych i obejmuje budowanie bardzo złożonych modeli naśladujących ludzkie procesy myślowe. Uczenie maszynowe jest jednym z obszarów AI. Metody AI często pozwalają przekształcać dane nieustrukturyzowane (np. język naturalny) w ustrukturyzowane wnioski.
</dd>
<dt>Wizualizacja</dt>
<dd>
Ogromne ilości danych są dla człowieka trudne do zrozumienia, ale tworząc przydatne wizualizacje na ich podstawie, możemy lepiej je zrozumieć i wyciągnąć wnioski. Dlatego warto znać wiele sposobów wizualizacji informacji - omówimy je w <a href="../../3-Data-Visualization/README.md">części 3</a> naszego kursu. Powiązane dziedziny obejmują również <b>infografikę</b>, a także <b>interakcję człowiek-komputer</b> w szerszym ujęciu. 
</dd>
</dl>

## Rodzaje danych

Jak już wspomnieliśmy, dane są wszędzie. Musimy tylko odpowiednio je zebrać!  Warto rozróżniać dane **ustrukturyzowane** i **nieustrukturyzowane** Te pierwsze są zwykle przedstawione w uporządkowanej formie, często jako tabela lub zbiór tabel, podczas gdy drugie są po prostu zbiorem plików. Czasami można też mówić o danych **częściowo ustrukturyzowanych** które mają pewną strukturę, ale może się ona znacznie różnić.

| Ustrukturyzowane                                                                   | Częściowo ustrukturyzowane                                                                                | Nieustrukturyzowane                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista osób z ich numerami telefonów                                      | Strony Wikipedii z linkami                                                                     | Tekst Encyclopedia Britannica        |
| Temperatura we wszystkich pomieszczeniach budynku w każdej minucie przez ostatnie 20 lat | Zbiór artykułów naukowych w formacie JSON z autorami, datą publikacji i streszczeniem | Udostępniony zasób plików z dokumentami firmowymi     |
| Dane o wieku i płci wszystkich osób wchodzących do budynku                  | Strony internetowe                                                                                 | Surowy obraz z kamery monitoringu |

## Skąd pozyskiwać dane

Istnieje wiele możliwych źródeł danych i nie sposób wymienić ich wszystkich! Wspomnijmy jednak o kilku typowych źródłach danych:

* **Ustrukturyzowane**
  - **Internet rzeczy** (IoT), obejmujący dane z różnych czujników, takich jak czujniki temperatury czy ciśnienia, dostarcza wielu przydatnych danych. Na przykład, jeśli biurowiec jest wyposażony w czujniki IoT, możemy automatycznie sterować ogrzewaniem i oświetleniem, aby zminimalizować koszty. 
  - **Ankiety** które prosimy użytkowników o wypełnienie po zakupie lub odwiedzeniu strony internetowej.
  - **Analiza zachowania** może na przykład pomóc nam zrozumieć, jak głęboko użytkownik przegląda witrynę i co zwykle skłania go do jej opuszczenia.
* **Nieustrukturyzowane**
  - **Teksty** mogą być bogatym źródłem informacji, takich jak ogólny **wynik analizy sentymentu**, a także słów kluczowych i znaczenia semantycznego.
  - **Obrazy** lub **wideo**. Nagranie z kamery monitoringu można wykorzystać do oszacowania natężenia ruchu na drodze i informowania ludzi o potencjalnych korkach.
  - Dzienniki **serwera WWW** mogą pomóc zrozumieć, które strony naszej witryny są odwiedzane najczęściej i jak długo trwają odwiedziny.
* Częściowo ustrukturyzowane
  - **Sieci społecznościowe** przedstawione w postaci grafów mogą być doskonałym źródłem danych o osobowościach użytkowników i potencjalnej skuteczności rozpowszechniania informacji.
  - Mając zbiór zdjęć z imprezy, możemy spróbować wyodrębnić dane dotyczące **dynamiki grupy** tworząc graf osób fotografujących się nawzajem.

Znając różne możliwe źródła danych, możesz zastanowić się nad scenariuszami, w których techniki analizy danych pozwolą lepiej zrozumieć sytuację i usprawnić procesy biznesowe. 

## Co można zrobić z danymi

W analizie danych skupiamy się na następujących etapach pracy z danymi:

<dl>
<dt>1) Pozyskiwanie danych</dt>
<dd>
Pierwszym krokiem jest zebranie danych. W wielu przypadkach może to być prosty proces, jak w przypadku danych trafiających do bazy z aplikacji internetowej, ale czasem trzeba zastosować specjalne techniki. Na przykład ilość danych z czujników IoT może być przytłaczająca, dlatego dobrą praktyką jest używanie buforujących punktów końcowych, takich jak IoT Hub, do zebrania wszystkich danych przed dalszym przetwarzaniem.
</dd>
<dt>2) Przechowywanie danych</dt>
<dd>
Przechowywanie danych może stanowić wyzwanie, zwłaszcza w przypadku Big Data. Decydując o sposobie przechowywania danych, warto przewidzieć, jak będziemy chcieli kierować do nich zapytania w przyszłości. Istnieje kilka sposobów przechowywania danych:
<ul>
<li>Relacyjna baza danych przechowuje zbiór tabel i używa specjalnego języka SQL do kierowania do nich zapytań. Tabele są zwykle organizowane w grupy zwane schematami. W wielu przypadkach musimy przekształcić dane z ich pierwotnej postaci, aby pasowały do schematu.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Baza danych NoSQL</a> taka jak <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, nie narzuca danych schematów i pozwala przechowywać bardziej złożone dane, na przykład hierarchiczne dokumenty JSON lub grafy. Bazy NoSQL nie mają jednak rozbudowanych możliwości zapytań dostępnych w SQL i nie mogą wymuszać integralności referencyjnej, czyli reguł określających strukturę danych w tabelach oraz relacje między tabelami.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> to rodzaj magazynu używanego do przechowywania dużych zbiorów danych w surowej, nieustrukturyzowanej postaci. Jeziora danych są często wykorzystywane w przypadku Big Data, gdy wszystkie dane nie mieszczą się na jednej maszynie i muszą być przechowywane oraz przetwarzane przez klaster serwerów. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> to format danych często używany w połączeniu z Big Data.</li> 
</ul>
</dd>
<dt>3) Przetwarzanie danych</dt>
<dd>
To najbardziej ekscytująca część pracy z danymi, polegająca na przekształcaniu ich z pierwotnej postaci w formę nadającą się do wizualizacji/trenowania modelu. W przypadku danych nieustrukturyzowanych, takich jak tekst lub obrazy, może być konieczne użycie technik AI w celu wyodrębnienia <b>cech</b> z danych, a tym samym przekształcenia ich w postać ustrukturyzowaną.
</dd>
<dt>4) Wizualizacja / Wnioski człowieka</dt>
<dd>
Aby zrozumieć dane, często musimy je zwizualizować. Dysponując wieloma technikami wizualizacji, możemy znaleźć odpowiedni sposób przedstawienia danych i wyciągnąć wnioski. Osoba zajmująca się analizą danych często musi „bawić się danymi”, wielokrotnie je wizualizując i szukając zależności. Możemy także stosować techniki statystyczne do testowania hipotez lub wykazywania korelacji między różnymi danymi.   
</dd>
<dt>5) Trenowanie modelu predykcyjnego</dt>
<dd>
Ponieważ ostatecznym celem analizy danych jest umożliwienie podejmowania decyzji na podstawie danych, możemy wykorzystać techniki <a href="http://github.com/microsoft/ml-for-beginners">uczenia maszynowego</a> do zbudowania modelu predykcyjnego. Następnie możemy go użyć do przewidywania wyników na podstawie nowych zbiorów danych o podobnej strukturze.
</dd>
</dl>

Oczywiście, w zależności od danych, niektóre etapy mogą zostać pominięte (np. gdy mamy już dane w bazie lub gdy nie musimy trenować modelu), a niektóre mogą zostać powtórzone kilka razy (na przykład przetwarzanie danych).

## Cyfryzacja i transformacja cyfrowa

W ostatniej dekadzie wiele firm zaczęło rozumieć znaczenie danych przy podejmowaniu decyzji biznesowych. Aby zastosować zasady analizy danych w prowadzeniu firmy, trzeba najpierw zebrać dane, czyli przenieść procesy biznesowe do postaci cyfrowej. Nazywa się to **cyfryzacją**.  Zastosowanie technik analizy do tych danych w celu wspierania decyzji może prowadzić do znacznego wzrostu produktywności (a nawet zmiany modelu biznesowego), co nazywa się **transformacją cyfrową**.

Rozważmy przykład. Załóżmy, że mamy kurs analizy danych (taki jak ten) który prowadzimy online dla uczestników, i chcemy wykorzystać analizę danych do jego ulepszenia. Jak możemy to zrobić?

Możemy zacząć od pytania: „Co można scyfryzować?”. Najprostszym sposobem byłoby zmierzenie czasu, jakiego każda osoba potrzebuje na ukończenie każdego modułu, oraz sprawdzenie zdobytej wiedzy za pomocą testu wielokrotnego wyboru na koniec każdego modułu. Obliczając średni czas ukończenia dla wszystkich uczestników, możemy ustalić, które moduły sprawiają im najwięcej trudności, i popracować nad ich uproszczeniem.

> Można argumentować, że to podejście nie jest idealne, ponieważ moduły mogą mieć różną długość. Prawdopodobnie sprawiedliwiej byłoby podzielić czas przez długość modułu (wyrażoną liczbą znaków)i zamiast tego porównać uzyskane wartości.

Gdy zaczynamy analizować wyniki testów wielokrotnego wyboru, możemy spróbować ustalić, które pojęcia sprawiają uczniom trudności ze zrozumieniem, i wykorzystać te informacje do ulepszenia treści. Aby to zrobić, musimy zaprojektować testy tak, by każde pytanie odpowiadało określonemu pojęciu lub partii wiedzy.

Jeśli chcemy podejść do tego jeszcze bardziej szczegółowo, możemy zestawić czas potrzebny na ukończenie każdego modułu z kategorią wiekową uczniów. Może się okazać, że w przypadku niektórych kategorii wiekowych ukończenie modułu zajmuje nieodpowiednio dużo czasu lub że uczniowie rezygnują przed jego ukończeniem. Może nam to pomóc w określeniu zaleceń wiekowych dla modułu i ograniczyć niezadowolenie użytkowników wynikające z błędnych oczekiwań.

## 🚀 Wyzwanie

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