# Wprowadzenie do nauki o danych w the Cloud

|![ Sketchnote autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Nauka o danych w chmurze: wprowadzenie — _Sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |


W tej lekcji poznasz podstawowe zasady działania chmury, a następnie dowiesz się, dlaczego warto korzystać z usług chmurowych do realizacji projektów z zakresu nauki o danych. Przyjrzymy się też przykładom takich projektów realizowanych w chmurze. 


## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Czym jest chmura?

Chmura, czyli przetwarzanie w chmurze, to szeroki zakres usług obliczeniowych udostępnianych przez Internet w modelu płatności za użycie i hostowanych na infrastrukturze. Usługi te obejmują między innymi pamięć masową, bazy danych, sieci, oprogramowanie, analitykę i usługi inteligentne. 

Zwykle wyróżniamy chmury publiczne, prywatne i hybrydowe: 

* Chmura publiczna: jest własnością zewnętrznego dostawcy usług chmurowych i jest przez niego obsługiwana. Dostawca udostępnia swoje zasoby obliczeniowe publicznie przez Internet. 
* Chmura prywatna: zasoby przetwarzania w chmurze są używane wyłącznie przez jedną firmę lub organizację, a usługi i infrastruktura są utrzymywane w sieci prywatnej. 
* Chmura hybrydowa: łączy infrastrukturę chmury prywatnej lub lokalną z usługami chmury publicznej, pozwalając organizacjom decydować, gdzie umieścić poszczególne obciążenia i dane.

Większość usług przetwarzania w chmurze należy do jednej z trzech kategorii: infrastruktura jako usługa (IaaS), platforma jako usługa (PaaS) oraz oprogramowanie jako usługa (SaaS).

* Infrastruktura jako usługa (IaaS): użytkownicy wynajmują infrastrukturę IT, taką jak serwery i maszyny wirtualne (VM), pamięć masową, sieci i systemy operacyjne 
* Platforma jako usługa (PaaS): użytkownicy wynajmują środowisko do tworzenia, testowania, dostarczania i zarządzania aplikacjami. Nie muszą się martwić konfiguracją ani zarządzaniem podstawową infrastrukturą serwerów, pamięci masowej, sieci i baz danych potrzebnych do programowania. 
* Oprogramowanie jako usługa (SaaS): użytkownicy uzyskują dostęp do aplikacji przez Internet, na żądanie i zazwyczaj w ramach subskrypcji. Nie muszą się martwić hostowaniem ani zarządzaniem aplikacją, podstawową infrastrukturą ani jej konserwacją, taką jak aktualizacje oprogramowania i instalowanie poprawek zabezpieczeń. 

Do największych dostawców usług chmurowych należą Amazon Web Services, Google Cloud Platform i Microsoft Azure.

Odpowiedzialność jest współdzielona: nawet jeśli dostawca zarządza serwerami i aktualizacjami
oprogramowania, nadal musisz odpowiednio zadbać o uprawnienia do danych, kontrolę dostępu,
konfigurację i zasady przechowywania danych. Płatność za użycie nie oznacza limitu wydatków.
Pamięć masowa i udostępniony punkt końcowy wnioskowania mogą generować opłaty, nawet gdy nie działa żadne
zadanie trenowania.

## Dlaczego warto korzystać z chmury w nauce o danych? 

Programiści i specjaliści IT wybierają pracę z chmurą z wielu powodów, między innymi:

* Innowacyjność: możesz wzbogacić swoje aplikacje, integrując z nimi innowacyjne usługi oferowane przez dostawców chmury.
* Elastyczność: płacisz tylko za potrzebne usługi i możesz wybierać spośród szerokiej oferty. Zazwyczaj płacisz za użycie i dostosowujesz usługi do zmieniających się potrzeb. 
* Budżet: nie musisz ponosić początkowych kosztów zakupu sprzętu i oprogramowania ani konfigurowania i utrzymywania lokalnych centrów danych — płacisz tylko za to, z czego korzystasz. 
* Skalowalność: zasoby można skalować zgodnie z potrzebami projektu. Oznacza to, że aplikacje mogą w dowolnym momencie korzystać z większej lub mniejszej mocy obliczeniowej, przestrzeni dyskowej i przepustowości, dostosowując się do zmieniających się warunków. 
* Produktywność: możesz skupić się na swojej działalności, zamiast poświęcać czas na zadania, którymi może zająć się ktoś inny, takie jak zarządzanie centrami danych. 
* Niezawodność: przetwarzanie w chmurze oferuje różne sposoby ciągłego tworzenia kopii zapasowych danych. Możesz też przygotować plany odzyskiwania po awarii, aby zapewnić ciągłość działania firmy i usług, nawet w kryzysowych sytuacjach.
* Bezpieczeństwo: możesz korzystać z zasad, technologii i mechanizmów kontroli, które zwiększają bezpieczeństwo projektu. 

 Oto niektóre z najczęstszych powodów, dla których ludzie korzystają z usług chmurowych. Skoro wiemy już więcej o tym, czym jest chmura i jakie są jej główne zalety, przyjrzyjmy się konkretniej zadaniom naukowców zajmujących się danymi oraz programistów pracujących z danymi, a także temu, jak chmura może pomóc im sprostać różnym wyzwaniom: 

* Przechowywanie dużych ilości danych: zamiast kupować, zarządzać i zabezpieczać duże serwery, możesz przechowywać dane bezpośrednio w chmurze, korzystając z rozwiązań takich jak Azure Cosmos DB, Azure SQL Database i Azure Data Lake Storage.
* Integracja danych: jest niezbędnym elementem nauki o danych, który pozwala przejść od zbierania danych do podejmowania działań. Usługi integracji danych dostępne w chmurze, takie jak Data Factory, umożliwiają zbieranie, przekształcanie i łączenie danych z różnych źródeł w jednym magazynie danych. 
* Przetwarzanie danych: przetwarzanie ogromnych ilości danych wymaga dużej mocy obliczeniowej, a nie każdy ma dostęp do wystarczająco wydajnych maszyn. Dlatego wiele osób korzysta bezpośrednio z ogromnej mocy obliczeniowej chmury, aby uruchamiać i wdrażać swoje rozwiązania. 
* Korzystanie z usług analitycznych: usługi chmurowe, takie jak Azure Synapse Analytics, Azure Stream Analytics i Azure Databricks, pomagają przekształcać dane w praktyczne wnioski. 
* Korzystanie z usług uczenia maszynowego i analizy danych: zamiast zaczynać od zera, możesz użyć algorytmów uczenia maszynowego udostępnianych przez dostawcę chmury, na przykład za pośrednictwem AzureML. Możesz też korzystać z usług kognitywnych, takich jak zamiana mowy na tekst, zamiana tekstu na mowę, wizja komputerowa i inne.

## Cele nauki i wymagania wstępne

Wykorzystaj cykl życia danych, aby wyjaśnić, kiedy zdalne zasoby obliczeniowe i/pamięć masowa są przydatne,
porównaj zakres odpowiedzialności za usługi chmurowe i ich koszty oraz określ, kiedy wystarczy analiza lokalna. To lekcja poświęcona czytaniu i
poszukiwaniu informacji: nie potrzebujesz konta, wdrażania/ani płatnych zasobów. Dwie kolejne lekcje będą dotyczyć uczenia maszynowego Azure
i klasycznego uczenia maszynowego na danych tabelarycznych.
Przykłady nauki o danych w chmurze

## Przykłady nauki o danych w chmurze 

Aby lepiej to zobrazować, przyjrzyjmy się kilku scenariuszom. 
 
### Analiza nastrojów w mediach społecznościowych w czasie rzeczywistym

To historyczna ilustracja architektury, a nie ćwiczenie do uruchomienia. Według stanu na
przegląd kursu z dnia (11 grudnia 2026 r.)serwisu X/dane z Twittera wymagają odrębnego
zweryfikowanego dostępu do API, uwzględnienia warunków korzystania, prywatności,/zgody i cen. Zasoby przesyłania strumieniowego Azure
również mogą generować koszty. Nie udostępniaj ich na potrzeby zadania badawczego z tej lekcji; do omówienia projektu
użyj odpowiednio licencjonowanej próbki statycznej.

Zaczniemy od scenariusza często omawianego przez osoby rozpoczynające przygodę z uczeniem maszynowym: analizy nastrojów w mediach społecznościowych w czasie rzeczywistym. 

Załóżmy, że prowadzisz serwis informacyjny i chcesz wykorzystać dane na żywo, aby dowiedzieć się, jakie treści mogą zainteresować czytelników. Możesz w tym celu stworzyć program analizujący w czasie rzeczywistym nastroje wyrażane w postach na Twitterze dotyczących tematów istotnych dla odbiorców. 

Najważniejsze wskaźniki, które będziesz obserwować, to liczba tweetów dotyczących określonych tematów (hashtagów) oraz nastroje, ustalane za pomocą narzędzi analitycznych analizujących sentyment związany z wybranymi tematami. 

Aby zrealizować ten projekt, należy wykonać następujące kroki: 

* Utwórz centrum zdarzeń do strumieniowego przesyłania danych wejściowych, które będzie zbierać dane z Twittera 
* Skonfiguruj i uruchom aplikację kliencką Twittera, która będzie wywoływać interfejsy API Twitter Streaming 
* Utwórz zadanie Stream Analytics 
* Określ dane wejściowe i zapytanie zadania 
* Utwórz ujście wyjściowe i określ dane wyjściowe zadania 
* Uruchom zadanie 

Aby zobaczyć cały proces, zapoznaj się z [dokumentacją](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analiza publikacji naukowych

Przyjrzyjmy się kolejnemu przykładowi projektu stworzonego przez [Dmitrija Soshnikova](http://soshnikov.com), jednego z autorów tego programu nauczania. 

Dmitrij stworzył narzędzie do analizowania publikacji naukowych dotyczących COVID-19. Analizując ten projekt, zobaczysz, jak stworzyć narzędzie, które wydobywa wiedzę z publikacji naukowych, dostarcza wniosków i pomaga badaczom sprawnie poruszać się po dużych zbiorach artykułów.

Oto kolejne etapy tego procesu: 

* Wyodrębnianie i wstępne przetwarzanie informacji za pomocą [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Użycie [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) do równoległego przetwarzania
* Przechowywanie i wyszukiwanie informacji za pomocą [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Utworzenie interaktywnego pulpitu nawigacyjnego do eksploracji i wizualizacji danych za pomocą Power BI

Aby poznać cały proces, odwiedź [bloga Dmitrija](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Jak widać, usługi chmurowe można wykorzystać na wiele sposobów do realizacji zadań z zakresu nauki o danych. 

## Przypis

Źródła:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz po lekcji

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Zadanie

[Badanie rynku](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->