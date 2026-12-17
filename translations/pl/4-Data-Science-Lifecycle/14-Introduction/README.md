# Wprowadzenie do nauki o danych Lifecycle

|![ Sketchnote autorstwa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Wprowadzenie do cyklu życia nauki o danych – _Szkic autorstwa [@nitya](https://twitter.com/nitya)_ |

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Cele edukacyjne i wymagania wstępne

Rozwijaj wiedzę z lekcji 1–8: rozróżniaj decyzje dotyczące pozyskiwania, przetwarzania i utrzymania danych;
zadawaj interesariuszom pytania, na które można odpowiedzieć za pomocą mierzalnych danych; oceniaj, czy zbiór danych pozwala
na udzielenie odpowiedzi. Zadanie wykorzystuje dołączony plik CSV z danymi o taksówkach oraz podstawy pandas z lekcji 7
(lub przeglądarkę arkuszy kalkulacyjnych). Nie potrzebujesz konta w chmurze.

Na tym etapie zapewne zdajesz sobie już sprawę, że nauka o danych to proces. Można go podzielić na 5 etapów:

- Pozyskiwanie
- Przetwarzanie
- Analiza
- Komunikacja
- Utrzymanie


Ta lekcja skupia się na 3 częściach cyklu życia: pozyskiwaniu, przetwarzaniu i utrzymaniu.

![Schemat cyklu życia nauki o danych](../../../../translated_images/pl/data-science-lifecycle.a1e362637503c4fb.webp)
> Zdjęcie: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Pozyskiwanie

Przed rozpoczęciem zadania skorzystaj ze środowiska Python kursu i otwórz
`notebook.ipynb` z tym katalogiem lekcji jako katalogiem roboczym. Konto Azure
nie jest potrzebne: przykładowe dane o taksówkach są już dołączone do repozytorium.

Pierwszy etap cyklu życia jest bardzo ważny, ponieważ od niego zależą kolejne etapy. W praktyce łączy dwa etapy: pozyskiwanie danych oraz określanie celu i problemów, które należy rozwiązać. 
Określenie celów projektu wymaga dokładniejszego zrozumienia problemu lub pytania. Najpierw musimy ustalić, kto potrzebuje rozwiązania swojego problemu, i nawiązać z tymi osobami kontakt. Mogą to być interesariusze w firmie lub sponsorzy projektu, którzy pomogą ustalić, kto lub co skorzysta na projekcie, a także co jest potrzebne i dlaczego. Dobrze określony cel powinien być mierzalny i możliwy do wyrażenia ilościowo, aby można było zdefiniować akceptowalny rezultat. 

Pytania, które może zadać specjalista ds. danych:

-	Czy wcześniej próbowano rozwiązać ten problem? Czego się wtedy dowiedziano?
-	Czy wszyscy zaangażowani rozumieją cel i jego przeznaczenie?
-	Czy występują niejasności i jak można je ograniczyć?
-	Jakie są ograniczenia?
-	Jak może wyglądać wynik końcowy?
-	Jakie zasoby ((czas, ludzie, moc obliczeniowa)) są dostępne?

Następnie należy zidentyfikować i zebrać dane potrzebne do osiągnięcia określonych celów, a na końcu je zbadać. Na tym etapie pozyskiwania danych specjaliści ds. danych muszą również ocenić ich ilość i jakość. Wymaga to wstępnego zbadania danych, aby potwierdzić, że pozyskane dane pomogą osiągnąć oczekiwany rezultat.  

Pytania, które specjalista ds. danych może zadać na temat danych:

-	Jakie dane są już dostępne?
-	Kto jest właścicielem tych danych?
-	Jakie kwestie dotyczące prywatności należy wziąć pod uwagę? 
-	Czy mam wystarczająco dużo danych, aby rozwiązać ten problem?
-	Czy jakość danych jest wystarczająca do rozwiązania tego problemu?
-	Jeśli na podstawie tych danych odkryję dodatkowe informacje, czy powinniśmy rozważyć zmianę lub ponowne określenie celów?

## Przetwarzanie

Etap przetwarzania w cyklu życia skupia się na odkrywaniu wzorców w danych oraz na modelowaniu. Niektóre techniki stosowane na tym etapie wymagają metod statystycznych, aby odkryć wzorce. Zazwyczaj byłoby to żmudne zadanie dla człowieka w przypadku dużego zbioru danych, dlatego ciężką pracę wykonują komputery, przyspieszając cały proces. Na tym etapie nauka o danych łączy się również z uczeniem maszynowym. Jak dowiedziałeś się w pierwszej lekcji, uczenie maszynowe polega na budowaniu modeli, które pomagają zrozumieć dane. Modele przedstawiają zależności między zmiennymi w danych i pomagają przewidywać wyniki.

Typowe techniki wykorzystywane na tym etapie omawiamy w programie nauczania ML for Beginners. Skorzystaj z poniższych linków, aby dowiedzieć się więcej:

- [Klasyfikacja](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): porządkowanie danych w kategorie w celu ich efektywniejszego wykorzystania.
- [Grupowanie](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): łączenie podobnych danych w grupy.
- [Regresja](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): określanie zależności między zmiennymi w celu przewidywania lub prognozowania wartości.

## Utrzymanie

Na schemacie cyklu życia możesz zauważyć, że utrzymanie znajduje się między pozyskiwaniem a przetwarzaniem. Utrzymanie to ciągły proces zarządzania danymi, ich przechowywania i zabezpieczania przez cały czas trwania projektu, który należy uwzględniać na każdym jego etapie. 

### Przechowywanie danych

Decyzje dotyczące tego, jak i gdzie przechowywać dane, mogą wpływać zarówno na koszt ich przechowywania, jak i na szybkość dostępu do nich. Takie decyzje prawdopodobnie nie będą podejmowane wyłącznie przez specjalistę ds. danych, ale może on wybierać sposoby pracy z danymi w zależności od tego, jak są przechowywane.

Oto kilka aspektów nowoczesnych systemów przechowywania danych, które mogą wpływać na te wybory: 

**Lokalnie, poza siedzibą czy w chmurze publicznej lub prywatnej**

**Lokalnie** oznacza przechowywanie i zarządzanie danymi na infrastrukturze znajdującej się w siedzibie organizacji; **poza siedzibą** oznacza przechowywanie ich w innym miejscu. Dostawcy chmur publicznych współdzielą podstawową infrastrukturę między klientów, jednocześnie logicznie oddzielając ich zasoby. Nadal trzeba wybrać odpowiednie regiony, mechanizmy kontroli dostępu, ustawienia przechowywania oraz środki ochrony danych; korzystanie z chmury nie zwalnia z tych obowiązków. Chmura prywatna obsługuje jedną organizację i może być hostowana lokalnie lub poza jej siedzibą. Możesz poznać te możliwości w [lekcjach o chmurze](../../5-Data-Science-In-Cloud/README.md).

**Dane rzadko i często używane**

Podczas trenowania modeli możesz potrzebować większej ilości danych treningowych. Gdy uznasz, że model jest gotowy, nadal będą napływać dane potrzebne mu do realizacji jego zadań. W każdym przypadku koszt przechowywania danych i uzyskiwania do nich dostępu będzie rosnąć wraz z ich ilością. Oddzielenie rzadko używanych danych, zwanych danymi zimnymi, od często wykorzystywanych danych gorących może obniżyć koszty przechowywania dzięki zastosowaniu odpowiednich rozwiązań sprzętowych lub programowych. Dostęp do danych zimnych może wymagać nieco więcej czasu niż do danych gorących.

### Zarządzanie danymi

Pracując z danymi, możesz odkryć, że niektóre z nich wymagają oczyszczenia przy użyciu technik omawianych w lekcji poświęconej [przygotowywaniu danych](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) w celu budowania dokładnych modeli. Gdy pojawią się nowe dane, trzeba będzie zastosować podobne rozwiązania, aby utrzymać ich jakość na stałym poziomie. Niektóre projekty obejmują użycie zautomatyzowanego narzędzia do oczyszczania, agregowania i kompresowania danych przed przeniesieniem ich do miejsca docelowego. Przykładem takiego narzędzia jest Azure Data Factory.

### Zabezpieczanie danych

Jednym z głównych celów zabezpieczania danych jest zapewnienie, że osoby, które z nich korzystają, mają kontrolę nad tym, jakie dane są zbierane i w jakim kontekście są używane. Ochrona danych obejmuje ograniczenie dostępu wyłącznie do osób, które go potrzebują, przestrzeganie lokalnych przepisów i regulacji oraz utrzymywanie standardów etycznych, o których mowa w [lekcji o etyce](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Oto kilka działań, które zespół może podjąć z myślą o bezpieczeństwie:

- Potwierdź, że wszystkie dane są zaszyfrowane
- Poinformuj klientów, w jaki sposób wykorzystywane są ich dane
- Odbierz dostęp do danych osobom, które opuściły projekt 
- Zezwól na modyfikowanie danych tylko wybranym członkom projektu


## 🚀 Wyzwanie

Istnieje wiele wersji cyklu życia nauki o danych. Poszczególne etapy mogą mieć różne nazwy i różną liczbę faz, ale obejmują te same procesy, które omówiono w tej lekcji.

Zapoznaj się z [cyklem życia Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) oraz [międzybranżowym standardowym procesem eksploracji danych](https://www.datascience-pm.com/crisp-dm-2/). Wymień 3 podobieństwa i różnice między nimi.

|Team Data Science Process (TDSP)|Międzybranżowy standardowy proces eksploracji danych (CRISP-DM)|
|--|--|
|![Cykl życia nauki o danych](../../../../translated_images/pl/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Ilustracja Data Science Process Alliance](../../../../translated_images/pl/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Ilustracja: [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Ilustracja: [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Powtórka i samodzielna nauka

Zastosowanie cyklu życia nauki o danych obejmuje wiele ról i zadań, a niektóre z nich mogą koncentrować się na określonych częściach poszczególnych etapów. Team Data Science Process udostępnia kilka materiałów objaśniających rodzaje ról i zadań, które można pełnić w projekcie.

* [Role i zadania w Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Wykonywanie zadań związanych z nauką o danych: eksploracja, modelowanie i wdrażanie](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Zadanie

[Ocena zbioru danych](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->