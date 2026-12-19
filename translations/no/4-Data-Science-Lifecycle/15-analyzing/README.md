# Livssyklusen for datavitenskap: Analyse

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Livssyklusen for datavitenskap: Analyse – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Læringsmål og forkunnskaper

Bruk kursets Python-miljø og start notatboken i denne leksjonens
mappe. Med utgangspunkt i leksjon 7 og leksjon 14 skal du oppsummere, trekke ut utvalg fra og
spørre data; identifisere avvik; og forklare hvorfor mønstre ikke i seg
selv fastslår årsakssammenheng eller representativitet.

Analysefasen i datalivssyklusen undersøker om de tilgjengelige dataene kan bidra til å besvare et spørsmål. Den kan avdekke at det trengs mer eller annen dokumentasjon. Dette trinnet kan også vurdere om en modell løser det tiltenkte problemet. Denne leksjonen fokuserer på utforskende dataanalyse (EDA): teknikker for å avdekke egenskaper, sammenhenger og begrensninger før modellering.

 Vi bruker et eksempel på et datasett fra [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) for å vise hvordan dette kan gjøres med Python og biblioteket Pandas. Dette datasettet inneholder en opptelling av noen vanlige ord i e-poster, og kildene til disse e-postene er anonyme. Bruk [notatboken](notebook.ipynb) i denne mappen for å følge med.

## Utforskende dataanalyse

I innsamlingsfasen av livssyklusen hentes dataene inn, samtidig som man tar for seg problemene og spørsmålene. Men hvordan vet vi om dataene kan bidra til det ønskede resultatet? 
Husk at en dataforsker kan stille følgende spørsmål når dataene samles inn:

-   Har jeg nok data til å løse dette problemet?
-   Har dataene akseptabel kvalitet for dette problemet?
-   Hvis jeg oppdager mer informasjon gjennom disse dataene, bør vi vurdere å endre eller omdefinere målene?
Utforskende dataanalyse er prosessen med å bli kjent med dataene. Den kan brukes til å besvare disse spørsmålene og til å identifisere utfordringene ved å arbeide med datasettet. La oss se nærmere på noen av teknikkene som brukes til dette.

## Dataprofilering, deskriptiv statistikk og Pandas

Hvordan vurderer vi om vi har nok data til å løse dette problemet? Dataprofilering kan oppsummere og samle inn generell informasjon om datasettet vårt ved hjelp av teknikker innen deskriptiv statistikk. Dataprofilering hjelper oss med å forstå hva som er tilgjengelig, og deskriptiv statistikk hjelper oss med å forstå hvor mye som er tilgjengelig. 

I tidligere leksjoner brukte vi pandas sin [`describe()` metode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) til å oppsummere numeriske kolonner. Den viser antall verdier som ikke mangler, minste og største verdi, gjennomsnitt, standardavvik og kvantiler. Disse oppsummeringene hjelper deg med å undersøke dekning og uvanlige verdier, men fastslår ikke i seg selv at dataene er tilstrekkelige eller representative.

## Utvalg og spørringer

Det kan være tidkrevende å utforske alt i et stort datasett. Et utvalg er et mindre delutvalg som hjelper oss med å undersøke dataene. Et større, godt utformet utvalg kan redusere tilfeldig usikkerhet, men størrelsen alene kan ikke rette opp skjevheter i utvalget. For å kunne generalisere til en populasjon må man forstå hvordan observasjonene ble valgt. Notatboken bruker `random_state=42` slik at gjennomgangen av ti rader kan gjentas; dette gjør ikke den underliggende e-postkilden representativ.
Pandas har funksjonen [`sample()` i biblioteket](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) der du kan angi hvor mange tilfeldige utvalg du ønsker å hente ut og bruke. 

Generelle spørringer mot dataene kan hjelpe deg med å besvare generelle spørsmål og undersøke teorier du måtte ha. I motsetning til utvalg gir spørringer deg kontroll over og mulighet til å fokusere på bestemte deler av dataene du har spørsmål om. 
Metoden [`query()` filtrerer](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) rader **ved hjelp av en betingelse. I notatboken** velger e-poster som inneholder flere forekomster av «to» enn av «the». Å velge kolonner er en separat operasjon, for eksempel `email_df.query("the < to")` Utforsking med visualiseringer `email_df[["the", "to"]]`.

## Du trenger ikke vente til dataene er grundig renset og analysert før du begynner å lage visualiseringer. Det kan faktisk hjelpe deg med å identifisere mønstre, sammenhenger og problemer i dataene å ha en visuell framstilling mens du utforsker dem. Visualiseringer gjør det dessuten mulig å kommunisere med personer som ikke er involvert i dataforvaltningen, og kan gi anledning til å dele og avklare flere spørsmål som ikke ble tatt opp i innsamlingsfasen. Se

delen om visualiseringer [for å lære mer om noen populære måter å utforske data visuelt på.](../../3-Data-Visualization/README.md) Utforsking for å identifisere avvik

## Alle temaene i denne leksjonen kan bidra til å identifisere manglende eller inkonsistente verdier, men Pandas har funksjoner som kan kontrollere noen av disse.

isna [eller isnull() kan brukes til å kontrollere om verdier mangler. Når du undersøker slike verdier i dataene dine, er det viktig å finne ut hvorfor de mangler. Dette kan hjelpe deg med å avgjøre hvilke()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) tiltak du skal iverksette for å løse dem [Quiz etter forelesningen](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Oppgave](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Utforsking etter svar

[Utforsking etter svar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->