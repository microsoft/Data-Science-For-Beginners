# Wprowadzenie do etyki danych

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pl/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etyka w nauce o danych – _sketchnote autorstwa [@nitya](https://twitter.com/nitya)_ |

---

Wszyscy jesteśmy obywatelami świata, w którym dane są wszechobecne.

Rynki danych umożliwiają organizacjom wymianę zbiorów danych. Jako **twórcy aplikacji**, możemy integrować oparte na danych wnioski i automatyzację opartą na algorytmach z doświadczeniami użytkowników, ale dostępność nie oznacza pozwolenia, jakości ani przydatności. Musimy także rozważyć potencjalne szkody, gdy algorytmy są wykorzystywane na dużą skalę.

W przypadku **specjalistów ds. danych**, duże zbiory danych osobowych i behawioralnych umożliwiają szczegółowe profilowanie. Takie profile mogą wpływać na decyzje, a ludzie mogą nie rozumieć, w jaki sposób. Rodzi to pytania dotyczące prywatności, autonomii, świadomej zgody oraz tego, czy gromadzenie tych danych jest w ogóle konieczne. Przedstawione tu zasady nie zależą od konkretnej prognozy globalnej ilości danych.

Etyka danych stanowi _niezbędne zabezpieczenia_ dla nauki o danych i inżynierii, pomagając nam minimalizować potencjalne szkody i niezamierzone konsekwencje. Poniższa ilustracja firmy Gartner z 2020 roku to historyczny przykład zainteresowania branży tymi zagadnieniami, a nie aktualna prognoza.

![Cykl hype’u Gartnera dla AI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

W tej lekcji przyjrzymy się fascynującej dziedzinie etyki danych – od podstawowych pojęć i wyzwań po studia przypadków oraz stosowane koncepcje AI, takie jak zarządzanie – które pomagają budować kulturę etyczną w zespołach i organizacjach pracujących z danymi i AI.




## Cele nauczania i wymagania wstępne

Korzystając z procesu nauki o danych omówionego w lekcji 01, zidentyfikuj osoby, których to dotyczy, odróżnij kwestie etyczne od ustaleń prawnych i zaproponuj praktyczne zabezpieczenia. Nie jest wymagane programowanie ani konto. Przykłady historyczne ilustrują zasady; nie stanowią aktualnej porady prawnej.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Podstawowe definicje

Zacznijmy od poznania podstawowej terminologii.

Słowo „etyka” pochodzi od [greckiego słowa „ethikos”](https://en.wikipedia.org/wiki/Ethics) (i jego rdzenia „ethos”) oznaczającego _charakter lub naturę moralną_. 

**Etyka** dotyczy wspólnych wartości i zasad moralnych, które regulują nasze zachowanie w społeczeństwie. Etyka nie opiera się na prawach, lecz na
powszechnie akceptowanych normach tego, co jest „dobre, a co złe”. Względy etyczne mogą jednak wpływać na inicjatywy z zakresu ładu korporacyjnego i regulacje rządowe, które zwiększają motywację do przestrzegania zasad.

**Etyka danych** to [nowa gałąź etyki](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) która „bada i ocenia problemy moralne związane z _danymi, algorytmami i powiązanymi praktykami_". Tutaj **"dane"** odnoszą się do działań związanych z generowaniem, rejestrowaniem, selekcją, przetwarzaniem, rozpowszechnianiem, udostępnianiem i wykorzystywaniem danych, **"algorytmy"** odnoszą się do AI, agentów, uczenia maszynowego i robotów, a **"praktyki"** odnoszą się do takich zagadnień, jak odpowiedzialne innowacje, programowanie, hakowanie i kodeksy etyczne.

**Etyka stosowana** to [praktyczne zastosowanie rozważań moralnych](https://en.wikipedia.org/wiki/Applied_ethics). Jest to proces badania kwestii etycznych w kontekście _działań, produktów i procesów w rzeczywistym świecie_, a następnie podejmowania działań naprawczych, aby były zgodne z naszymi wartościami etycznymi.

**Kultura etyczna** dotyczy [_wdrażania_ etyki stosowanej](https://hbr.org/2019/05/how-to-design-an-ethical-organization) w celu zapewnienia, że nasze zasady i praktyki etyczne są konsekwentnie i na dużą skalę stosowane w całej organizacji. Skuteczne kultury etyczne określają zasady etyczne obowiązujące w całej organizacji, zapewniają znaczące zachęty do ich przestrzegania i wzmacniają normy etyczne, zachęcając do pożądanych zachowań na każdym szczeblu organizacji oraz je upowszechniając.


## Pojęcia etyczne

W tej sekcji omówimy takie pojęcia jak **wspólne wartości** (zasady) oraz **wyzwania etyczne** (problemy) związane z etyką danych – i przyjrzymy się **studium przypadków** które pomogą zrozumieć te pojęcia w kontekście rzeczywistych sytuacji.

### 1. Zasady etyczne

Każda strategia etyki danych zaczyna się od określenia _zasad etycznych_ – „wspólnych wartości”, które opisują akceptowalne zachowania i wskazują zgodne z zasadami działania w naszych projektach związanych z danymi i AI. Można je określić na poziomie jednostki lub zespołu. Większość dużych organizacji przedstawia je jednak w _misji lub ramach odpowiedzialnej AI_ określanych na poziomie korporacyjnym i konsekwentnie stosowanych we wszystkich zespołach.

**Przykład:** Misja firmy Microsoft dotycząca [odpowiedzialnej AI](https://www.microsoft.com/en-us/ai/responsible-ai) brzmi: _"Zobowiązujemy się rozwijać AI w oparciu o zasady etyczne, które stawiają ludzi na pierwszym miejscu"_ – w poniższych ramach określono 6 zasad etycznych:

![Odpowiedzialna AI w firmie Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Przyjrzyjmy się krótko tym zasadom. _Przejrzystość_ i _odpowiedzialność_ to podstawowe wartości, na których opierają się pozostałe zasady – zacznijmy więc od nich:

* [**Odpowiedzialność**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) sprawia, że osoby pracujące z danymi i AI są _odpowiedzialne_ za swoje działania związane z danymi i AI oraz za przestrzeganie tych zasad etycznych.
* [**Przejrzystość**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) gwarantuje, że działania związane z danymi i AI są _zrozumiałe_ (interpretowalne) dla użytkowników, a także wyjaśnia, co i dlaczego kryje się za podejmowanymi decyzjami.
* [**Sprawiedliwość**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – polega na zapewnieniu, że AI traktuje _wszystkich ludzi_ sprawiedliwie, uwzględniając wszelkie systemowe lub ukryte uprzedzenia społeczno-techniczne w danych i systemach.
* [**Niezawodność i bezpieczeństwo**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – zapewniają, że AI działa _konsekwentnie_ zgodnie z określonymi wartościami, minimalizując potencjalne szkody i niezamierzone konsekwencje.
* [**Prywatność i bezpieczeństwo**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – dotyczą zrozumienia pochodzenia danych i zapewniania użytkownikom _ochrony prywatności danych i powiązanych zabezpieczeń_ .
* [**Inkluzywność**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – polega na celowym projektowaniu rozwiązań AI i dostosowywaniu ich do _szerokiego zakresu ludzkich potrzeb_ i możliwości.

> 🚨 Zastanów się, jak mogłaby brzmieć misja dotycząca etyki danych. Zapoznaj się z ramami odpowiedzialnej AI innych organizacji – oto przykłady: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), oraz [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Jakie wspólne wartości mają? W jaki sposób zasady te wiążą się z produktem AI lub branżą, w której działają?

### 2. Wyzwania etyczne

Po określeniu zasad etycznych kolejnym krokiem jest ocena naszych działań związanych z danymi i AI, aby sprawdzić, czy są zgodne ze wspólnymi wartościami. Rozważ swoje działania w dwóch kategoriach: _gromadzenie danych_ oraz _projektowanie algorytmów_. 

W przypadku gromadzenia danych działania będą prawdopodobnie obejmować **dane osobowe** lub informacje umożliwiające identyfikację osoby (PII) dotyczące możliwych do zidentyfikowania żyjących osób. Obejmuje to [różne rodzaje danych nieosobowych](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) które _łącznie_ umożliwiają identyfikację osoby. Wyzwania etyczne mogą dotyczyć _prywatności danych_, _własności danych_, oraz powiązanych zagadnień, takich jak _świadoma zgoda_ i _prawa własności intelektualnej_ użytkowników.

Projektowanie algorytmów będzie obejmować gromadzenie i selekcję **zbiorów danych**, a następnie wykorzystywanie ich do trenowania i wdrażania **modeli danych** które przewidują wyniki lub automatyzują podejmowanie decyzji w rzeczywistych sytuacjach. Wyzwania etyczne mogą wynikać z _stronniczości zbiorów danych_, _jakości danych_ i jej problemów, _niesprawiedliwości_ , a także _błędnego przedstawiania_ w algorytmach – w tym problemów o charakterze systemowym.

W obu przypadkach wyzwania etyczne wskazują obszary, w których nasze działania mogą być sprzeczne ze wspólnymi wartościami. Aby wykryć, ograniczyć, zminimalizować lub wyeliminować te problemy, musimy zadawać dotyczące naszych działań pytania moralne, na które można odpowiedzieć „/tak” lub „nie”, a następnie w razie potrzeby podejmować działania naprawcze. Przyjrzyjmy się niektórym wyzwaniom etycznym i pytaniom moralnym, które rodzą:


#### 2.1 Własność danych

Gromadzenie danych często obejmuje dane osobowe umożliwiające identyfikację osób, których dane dotyczą. [Własność danych](https://permission.io/blog/data-ownership) dotyczy _kontroli_ i [_praw użytkowników_](https://permission.io/blog/data-ownership) związanych z tworzeniem, przetwarzaniem i rozpowszechnianiem danych. 

Oto pytania moralne, które należy zadać: 

 * Kto jest właścicielem danych? (użytkownik czy organizacja)
 * Jakie prawa mają osoby, których dane dotyczą? (np. dostęp, usunięcie, przenoszenie)
 * Jakie prawa mają organizacje? (np. poprawianie złośliwych opinii użytkowników)

#### 2.2 Świadoma zgoda

[Świadoma zgoda](https://legaldictionary.net/informed-consent/) oznacza, że użytkownicy zgadzają się na określone działanie, (takie jak gromadzenie danych,) w _pełni świadomi_ istotnych faktów, w tym celu, potencjalnych zagrożeń i alternatyw. 

Warto rozważyć następujące pytania:

 * Czy użytkownik, (czyli osoba, której dane dotyczą,) wyraził zgodę na przechwytywanie i wykorzystywanie danych?
 * Czy użytkownik rozumiał cel, w jakim dane zostały przechwycone?
 * Czy użytkownik rozumiał potencjalne zagrożenia związane ze swoim udziałem?

#### 2.3 Własność intelektualna

[Własność intelektualna](https://en.wikipedia.org/wiki/Intellectual_property) odnosi się do niematerialnych wytworów będących rezultatem działalności człowieka, które mogą _mieć wartość ekonomiczną_ dla osób fizycznych lub firm. 

Warto rozważyć następujące pytania:

 * Czy zgromadzone dane miały wartość ekonomiczną dla użytkownika lub firmy?
 * Czy **użytkownikowi** przysługują tu prawa własności intelektualnej?
 * Czy **organizacji** przysługują tu prawa własności intelektualnej?
 * Jeśli takie prawa istnieją, jak je chronimy?

#### 2.4 Prywatność danych

[Prywatność danych](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) lub prywatność informacji oznacza zachowanie prywatności użytkowników i ochronę ich tożsamości w odniesieniu do informacji umożliwiających identyfikację osoby. 

Warto rozważyć następujące pytania:

 * Czy (dane osobowe) użytkowników są zabezpieczone przed włamaniami i wyciekami?
 * Czy dostęp do danych użytkowników mają wyłącznie upoważnione osoby i czy jest on ograniczony do określonych kontekstów?
 * Czy anonimowość użytkowników jest zachowana, gdy dane są udostępniane lub rozpowszechniane?
 * Czy można ponownie zidentyfikować osobę, łącząc ten zbiór danych z innymi informacjami?


#### 2.5 Prawo do bycia zapomnianym

Prawo do [bycia zapomnianym](https://en.wikipedia.org/wiki/Right_to_be_forgotten) lub [prawo do usunięcia danych](https://www.gdpreu.org/right-to-be-forgotten/) zapewnia użytkownikom dodatkową ochronę danych osobowych. W szczególności daje im prawo do żądania usunięcia danych osobowych z wyników wyszukiwania w Internecie i innych miejsc, _w określonych okolicznościach_ – umożliwiając im nowy początek w sieci bez obciążania ich konsekwencjami przeszłych działań.

Warto rozważyć następujące pytania:

 * Czy system umożliwia osobom, których dane dotyczą, zażądanie ich usunięcia?
 * Czy wycofanie zgody użytkownika powinno uruchamiać automatyczne usunięcie danych?
 * Czy dane zostały zgromadzone bez zgody lub w sposób niezgodny z prawem?
 * Czy przestrzegamy przepisów rządowych dotyczących prywatności danych?


#### 2.6 Stronniczość zbioru danych

Stronniczość zbioru danych lub [stronniczość doboru danych](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) dotyczy wyboru _niereprezentatywnego_ podzbioru danych do opracowania algorytmu, co może prowadzić do niesprawiedliwych wyników dla różnych grup. Rodzaje stronniczości obejmują stronniczość doboru lub próbkowania, stronniczość ochotników i stronniczość narzędzia pomiarowego. 

Warto rozważyć następujące pytania:

 * Czy zrekrutowaliśmy reprezentatywną grupę osób, których dane dotyczą?
 * Czy zbadaliśmy zgromadzony lub wyselekcjonowany zbiór danych pod kątem różnych rodzajów stronniczości?
 * Czy możemy ograniczyć lub usunąć wykryte uprzedzenia?

#### 2.7 Jakość danych

[Jakość danych](https://lakefs.io/data-quality-testing/) dotyczy poprawności wyselekcjonowanego zbioru danych wykorzystywanego do opracowania naszych algorytmów. Sprawdza się, czy cechy i rekordy spełniają wymagania dotyczące dokładności i spójności niezbędnych do realizacji celu AI.

Warto rozważyć następujące pytania:

 * Czy zgromadziliśmy prawidłowe _cechy_ odpowiednie do naszego przypadku użycia?
 * Czy dane były gromadzone _w sposób spójny_ z różnych źródeł?
 * Czy zbiór danych jest _kompletny_ dla różnych warunków lub scenariuszy?
 * Czy informacje są rejestrowane _dokładnie_ i odzwierciedlają rzeczywistość?

#### 2.8 Sprawiedliwość algorytmów

[Sprawiedliwość algorytmów](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) polega na sprawdzeniu, czy projekt algorytmu systematycznie dyskryminuje określone podgrupy osób, których dane dotyczą, prowadząc do [potencjalnych szkód](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) w zakresie _alokacji_ (gdy tej grupie odmawia się zasobów lub się je przed nią wstrzymuje,) oraz _jakości usług_ (gdy AI działa mniej dokładnie w przypadku niektórych podgrup niż innych.). 

Warto rozważyć następujące pytania:

 * Czy oceniliśmy dokładność modelu dla różnych podgrup i warunków?
 * Czy przeanalizowaliśmy system pod kątem potencjalnych szkód, (np. stereotypizacji?)?
 * Czy możemy zmienić dane lub ponownie wytrenować modele, aby ograniczyć wykryte szkody?

Zapoznaj się z materiałami takimi jak [listy kontrolne dotyczące sprawiedliwości AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) aby dowiedzieć się więcej.

#### 2.9 Błędne przedstawianie danych

[Błędne przedstawianie danych](https://www.sciencedirect.com/topics/computer-science/misrepresentation) polega na zadaniu pytania, czy w celu poparcia pożądanej narracji nie przedstawiamy w sposób wprowadzający w błąd wniosków wynikających z rzetelnie raportowanych danych. 

Warto rozważyć następujące pytania:

 * Czy raportujemy niekompletne lub niedokładne dane?
 * Czy wizualizujemy dane w sposób prowadzący do mylących wniosków?
 * Czy stosujemy wybiórcze metody statystyczne, aby manipulować wynikami?
 * Czy istnieją alternatywne wyjaśnienia, które mogą prowadzić do innego wniosku?

#### 2.10 Swoboda wyboru

Iluzja [swobodnego wyboru](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) pojawia się, gdy „architektury wyboru” systemów wykorzystują algorytmy podejmowania decyzji, aby skłaniać ludzi do preferowanego wyniku, pozornie dając im wybór i kontrolę. Te [zwodnicze wzorce projektowe](https://www.darkpatterns.org/) mogą powodować szkody społeczne i ekonomiczne dla użytkowników. Ponieważ decyzje użytkowników wpływają na profile behawioralne, działania te mogą kształtować przyszłe wybory, wzmacniając lub rozszerzając wpływ tych szkód.

Warto rozważyć następujące pytania:

 * Czy użytkownik rozumiał konsekwencje dokonania tego wyboru?
 * Czy użytkownik wiedział o (alternatywnych) możliwościach wyboru oraz zaletach i wadach każdej z nich?
 * Czy użytkownik może później cofnąć zautomatyzowany wybór lub wybór, na który ktoś wpłynął?

### 3. Studia przypadków

Aby umieścić te wyzwania etyczne w realnym kontekście, warto przyjrzeć się studiom przypadków, które pokazują potencjalne szkody i konsekwencje dla jednostek i społeczeństwa, gdy takie naruszenia zasad etycznych są ignorowane. 

Oto kilka przykładów:

| Wyzwanie etyczne | Studium przypadku  | 
|--- |--- |
| **Świadoma zgoda** | 1972 - [Badanie kiły w Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) — Afroamerykańskim mężczyznom biorącym udział w badaniu obiecano bezpłatną opiekę medyczną, _ale zostali wprowadzeni w błąd_ przez badaczy, którzy nie poinformowali uczestników o diagnozie ani o dostępności leczenia. Wielu uczestników zmarło, a ucierpieli także ich partnerzy lub dzieci; badanie trwało 40 lat. | 
| **Prywatność danych** |  2007 r. — [konkurs Netflix Prize dotyczący danych](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) udostępnił badaczom _10 mln zanonimizowanych ocen filmów wystawionych przez 50 tys. klientów_ w celu ulepszenia algorytmów rekomendacji. Badaczom udało się jednak powiązać zanonimizowane dane z danymi umożliwiającymi identyfikację osób w _zewnętrznych zbiorach danych_ (np. w komentarzach na IMDb) — skutecznie „deanonimizując” część subskrybentów Netflixa.|
| **Stronniczość w gromadzeniu danych**  | 2013 r. — miasto Boston [opracowało aplikację Street Bump](https://www.boston.gov/transportation/street-bump), która umożliwiała mieszkańcom zgłaszanie dziur w jezdni, dostarczając miastu lepszych danych o drogach, by można było znaleźć i naprawić usterki. Jednak [osoby o niższych dochodach miały mniejszy dostęp do samochodów i telefonów](https://hbr.org/2013/04/the-hidden-biases-in-big-data), przez co problemy drogowe w ich okolicy pozostawały niewidoczne w tej aplikacji. Twórcy współpracowali z naukowcami, aby rozwiązać problemy związane z _równym dostępem i wykluczeniem cyfrowym_ oraz zapewnić sprawiedliwe traktowanie. |
| **Sprawiedliwość algorytmiczna** | 2018 r. — badanie [Gender Shades](http://gendershades.org/overview.html) zmierzyło różnice w odsetku błędów między grupami o różnym odcieniu skóry i różnej płci w komercyjnych klasyfikatorach. Osobne skargi z 2019 r. dotyczące Apple Card wzbudziły obawy o sprawiedliwe traktowanie; [dochodzenie nowojorskiego organu nadzoru z 2021 r.](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) nie **wykazało** dowodów na bezprawną dyskryminację, ale ujawniło niedociągnięcia w zakresie przejrzystości i obsługi klienta. Należy odróżniać zarzut, zmierzoną rozbieżność i ustalenie prawne. |
| **Nieprawdziwe przedstawianie danych** | 2020 r. — [Departament Zdrowia Publicznego stanu Georgia opublikował wykresy dotyczące COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) które zdawały się wprowadzać mieszkańców w błąd co do trendów w liczbie potwierdzonych przypadków, ponieważ dane na osi X nie były uporządkowane chronologicznie. To przykład fałszywego przedstawiania danych za pomocą sztuczek wizualizacyjnych. |
| **Iluzja wolnego wyboru** | 2020 r. — aplikacja edukacyjna [ABCmouse zapłaciło $10 mln dolarów, aby zawrzeć ugodę w sprawie skargi FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) w związku z pułapkami, w które wpadali rodzice, płacąc za subskrypcje, z których nie mogli zrezygnować. To przykład manipulacyjnych wzorców projektowych w architekturze wyboru, które skłaniają użytkowników do potencjalnie szkodliwych decyzji. |
| **Prywatność danych i prawa użytkowników** | 2021 r. — doniesienia o tym, że [ujawniono dane ponad 530 mln użytkowników Facebooka](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) wzbudziły pytania o powiadamianie użytkowników i przejrzystość. Nie było to przyczyną odrębnej [2019 $ugody FTC w sprawie prywatności na kwotę 5 mld dolarów](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Należy odróżniać udokumentowane zdarzenia, ustalenia prawne i własną ocenę etyczną. |

Chcesz poznać więcej studiów przypadków? Zajrzyj do tych materiałów:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) — dylematy etyczne w różnych branżach. 
* [Kurs Etyka w nauce o danych](https://www.coursera.org/learn/data-science-ethics#syllabus) — omówienie przełomowych studiów przypadków.
* [Przykłady niepowodzeń](https://deon.drivendata.org/examples/) — lista kontrolna Deon z przykładami

> 🚨 Pomyśl o poznanych studiach przypadków — czy zdarzyło Ci się doświadczyć podobnego wyzwania etycznego lub odczuć jego skutki? Czy przychodzi Ci do głowy choć jedno inne studium przypadku ilustrujące jedno z wyzwań etycznych omówionych w tej części?

## Etyka w praktyce

Omówiliśmy pojęcia i wyzwania etyczne oraz studia przypadków osadzone w realnym świecie. Ale jak zacząć _stosować_ zasady i praktyki etyczne w naszych projektach? I jak możemy _wdrażać_ te praktyki, by poprawić zarządzanie? Przyjrzyjmy się rozwiązaniom stosowanym w praktyce: 

### 1. Kodeksy zawodowe

Kodeksy zawodowe to jeden ze sposobów, w jaki organizacje mogą „zachęcać” swoich członków do przestrzegania zasad etycznych i realizowania misji organizacji. Kodeksy to _wytyczne moralne_ dotyczące postępowania zawodowego, które pomagają pracownikom lub członkom organizacji podejmować decyzje zgodne z jej zasadami. Ich skuteczność zależy od dobrowolnego przestrzegania przez członków; wiele organizacji oferuje jednak dodatkowe nagrody i kary, by motywować ich do stosowania się do kodeksu.

Przykłady:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Kodeks etyki
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Kodeks postępowania (utworzony w 2013 r.)
 * [Kodeks etyki i postępowania zawodowego ACM](https://www.acm.org/code-of-ethics) (obowiązuje od 1993 r.)

> 🚨 Czy należysz do zawodowej organizacji inżynierów lub specjalistów ds. nauki o danych? Zajrzyj na jej stronę i sprawdź, czy określa zawodowy kodeks etyczny. Co mówi on o jej zasadach etycznych? Jak organizacja „zachęca” członków do przestrzegania kodeksu?

### 2. Listy kontrolne dotyczące etyki

Kodeksy zawodowe określają wymagane _etyczne zachowanie_ specjalistów, ale [mają znane ograniczenia](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) w zakresie egzekwowania zasad, zwłaszcza w dużych projektach. Zamiast tego wielu ekspertów w dziedzinie nauki o danych [opowiada się za listami kontrolnymi](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), które mogą **łączyć zasady z praktyką** w bardziej jednoznaczny i praktyczny sposób. 

Listy kontrolne przekształcają pytania w zadania typu „tak/lub nie”, które można wdrożyć i śledzić w ramach standardowych procesów publikowania produktów. 

Przykłady:

 * [Deon](https://deon.drivendata.org/) — uniwersalna lista kontrolna etyki danych opracowana na podstawie [zaleceń branżowych](https://deon.drivendata.org/#checklist-citations) i wyposażona w narzędzie wiersza poleceń ułatwiające integrację.
 * [Lista kontrolna audytu prywatności](https://cyber.harvard.edu/ecommerce/privacyaudit.html) — zawiera ogólne wskazówki dotyczące postępowania z informacjami z punktu widzenia ryzyka prawnego i społecznego.
 * [Lista kontrolna sprawiedliwości AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) — opracowana przez specjalistów AI, by wspierać przyjmowanie i wdrażanie kontroli sprawiedliwości na kolejnych etapach tworzenia AI.
 * [22 pytania o etykę w danych i AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) — bardziej otwarte ramy, przygotowane do wstępnego rozpoznawania problemów etycznych związanych z projektowaniem, wdrażaniem i organizacją.

### 3. Regulacje dotyczące etyki

Etyka polega na określaniu wspólnych wartości i dobrowolnym postępowaniu właściwie, _z własnej woli_. **Zgodność** polega na _przestrzeganiu prawa_ tam, gdzie zostało ono ustanowione. **Zarządzanie** obejmuje szeroko rozumiane sposoby działania organizacji, które służą egzekwowaniu zasad etycznych i przestrzeganiu obowiązujących przepisów.

Obecnie zarządzanie w organizacjach przybiera dwie formy. Po pierwsze, polega na określaniu zasad **etycznej AI** i ustanawianiu praktyk, które wdrażają je we wszystkich projektach związanych z AI w organizacji. Po drugie, polega na przestrzeganiu wszystkich narzuconych przez rządy **przepisów o ochronie danych** obowiązujących w regionach, w których organizacja działa.

Przykłady przepisów o ochronie danych i prywatności:

 * `1974`, [Ustawa o prywatności Stanów Zjednoczonych](https://www.justice.gov/opcl/privacy-act-1974) — reguluje _gromadzenie, wykorzystywanie i ujawnianie przez rząd federalny._ danych osobowych.
 * `1996`, [Ustawa Stanów Zjednoczonych o przenośności i odpowiedzialności w ubezpieczeniach zdrowotnych (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) — chroni dane dotyczące zdrowia.
 * `1998`, [Ustawa Stanów Zjednoczonych o ochronie prywatności dzieci w internecie (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) — chroni prywatność danych dzieci poniżej 13. roku życia.
 * `2018`, [Ogólne rozporządzenie o ochronie danych (RODO)](https://gdpr-info.eu/) — zapewnia użytkownikom prawa oraz ochronę danych i prywatności.
 * `2018`, [Kalifornijska ustawa o ochronie prywatności konsumentów (CCPA)](https://www.oag.ca.gov/privacy/ccpa) przyznaje konsumentom więcej _praw_ dotyczących ich (danych osobowych) .
 * `2021`, a chińska [Ustawa o ochronie danych osobowych](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) została uchwalona i weszła w życie 1 listopada 2021 r. To ważny moment w historii, a nie podsumowanie wszystkich aktualnych obowiązków. Sprawdź przepisy i wytyczne organów nadzorczych właściwe dla Twojej jurysdykcji i danego okresu.

> 🚨 Unia Europejska ustanowiła RODO — (Ogólne rozporządzenie o ochronie danych) — które do dziś pozostaje jednym z najbardziej wpływowych przepisów dotyczących prywatności danych. Czy wiesz, że określa ono również [8 praw użytkowników](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) chroniących prywatność cyfrową i dane osobowe obywateli? Dowiedz się, jakie to prawa i dlaczego są ważne.


### 4. Kultura etyczna

Zwróć uwagę, że istnieje trudna do uchwycenia przepaść między _zgodnością_ (— zrobieniem wystarczająco dużo, by spełnić „literę prawa” —) a rozwiązywaniem [problemów systemowych](https://www.coursera.org/learn/data-science-ethics/home/week/4) (takich jak skostnienie, asymetria informacji i nierówności w podziale zasobów,) które mogą przyspieszać wykorzystywanie AI jako broni. 

To drugie wymaga [wspólnego kształtowania kultury etycznej](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) budującego więzi emocjonalne i trwałe, wspólne wartości _w organizacjach z branży. Wymaga to silniejszego zakorzenienia_ bardziej sformalizowanych kultur etyki danych [w organizacjach, tak aby](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) każdy _mógł_ pociągnąć za linkę Andon [i zgłosić wątpliwości etyczne na wczesnym etapie](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (procesu) oraz uznać _oceny etyczne_ (np. podczas rekrutacji) za podstawowe kryterium tworzenia zespołów w projektach AI.

---

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Powtórka i samodzielna nauka 

Kursy i książki pomagają zrozumieć podstawowe pojęcia i wyzwania etyczne, a studia przypadków i narzędzia — praktyczne zastosowanie etyki w realnym świecie. Oto kilka materiałów na początek.

* [Uczenie maszynowe dla początkujących](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) — lekcja o sprawiedliwości od Microsoftu.
* [Zasady odpowiedzialnej AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) — bezpłatna ścieżka edukacyjna w Microsoft Learn.
* [Etyka i nauka o danych](https://resources.oreilly.com/examples/0636920203964) — e-book O’Reilly’ego (M. Loukides, H. Mason i in.)
* [Etyka w nauce o danych](https://www.coursera.org/learn/data-science-ethics#syllabus) — kurs online Uniwersytetu Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) — studia przypadków Uniwersytetu Teksańskiego.

## Zadanie

[Napisz studium przypadku dotyczące etyki danych](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->