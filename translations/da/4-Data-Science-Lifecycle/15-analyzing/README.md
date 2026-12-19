# Datavidenskabens livscyklus: analyse

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Datavidenskabens livscyklus: analyse – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

## [Quiz før undervisningen](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Læringsmål og forudsætninger

Brug kursets Python-miljø, og start notesbogen i denne lektion
mappen. Med udgangspunkt i lektion 7 og lektion 14 vil du opsummere, udtage stikprøver af og
forespørge på data; identificere uoverensstemmelser; og forklare, hvorfor mønstre ikke i sig selv
fastslår årsagssammenhæng eller repræsentativitet.

Analysefasen i datalivscyklussen undersøger, om de tilgængelige data kan bruges til at besvare et spørgsmål. Den kan afsløre, at der er brug for flere eller andre typer evidens. Dette trin kan også evaluere, om en model løser det tilsigtede problem. Denne lektion fokuserer på eksplorativ dataanalyse (EDA): teknikker til at finde egenskaber, sammenhænge og begrænsninger før modellering.

 Vi bruger et eksempeldatasæt fra [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) for at vise, hvordan dette kan anvendes med Python og Pandas-biblioteket. Dette datasæt indeholder antal forekomster af nogle almindelige ord i e-mails; kilderne til disse e-mails er anonyme. Brug [notesbogen](notebook.ipynb) i denne mappe til at følge med.

## Eksplorativ dataanalyse

I livscyklusfasen for dataindsamling indsamles dataene, og de aktuelle problemer og spørgsmål fastlægges, men hvordan ved vi, om dataene kan hjælpe med at nå det ønskede resultat? 
Husk, at en dataforsker kan stille følgende spørgsmål, når dataene indsamles:

-   Har jeg nok data til at løse dette problem?
-   Er dataene af tilstrækkelig kvalitet til dette problem?
-   Hvis jeg opdager yderligere oplysninger gennem disse data, bør vi så overveje at ændre eller omdefinere målene?
Eksplorativ dataanalyse er processen med at lære dataene at kende. Den kan bruges til at besvare disse spørgsmål og til at identificere udfordringerne ved at arbejde med datasættet. Lad os se på nogle af de teknikker, der bruges til dette.

## Dataprofilering, deskriptiv statistik og Pandas

Hvordan vurderer vi, om vi har nok data til at løse dette problem? Dataprofilering kan opsummere og indsamle generelle oplysninger om vores datasæt ved hjælp af deskriptive statistiske teknikker. Dataprofilering hjælper os med at forstå, hvad der er tilgængeligt, og deskriptiv statistik hjælper os med at forstå, hvor mange elementer der er tilgængelige. 

I tidligere lektioner brugte vi pandas' [`describe()` metode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) til at opsummere numeriske kolonner. Den angiver antallet af værdier, der ikke mangler, minimums- og maksimumværdier, gennemsnit, standardafvigelser og fraktiler. Disse opsummeringer hjælper dig med at undersøge datadækningen og usædvanlige værdier, men fastslår ikke i sig selv, at dataene er tilstrækkelige eller repræsentative.

## Stikprøver og forespørgsler

Det kan være tidskrævende at undersøge alle data i et stort datasæt. En stikprøve er et mindre udvalg, der hjælper os med at undersøge dataene. En større, veltilrettelagt stikprøve kan mindske tilfældig usikkerhed, men størrelsen alene kan ikke rette op på skævhed i udvælgelsen. For at kunne generalisere til en population skal man forstå, hvordan observationerne blev udvalgt. Notesbogen bruger `random_state=42` således, at undersøgelsen af ti rækker kan gentages; det gør ikke den underliggende e-mailkilde repræsentativ.
Pandas har funktionen [`sample()` i sit bibliotek](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) hvor du kan angive, hvor mange tilfældige stikprøver du vil have, og bruge dem. 

Generelle forespørgsler til dataene kan hjælpe dig med at besvare nogle generelle spørgsmål og undersøge teorier, du måtte have. I modsætning til stikprøveudtagning giver forespørgsler dig mulighed for at styre og fokusere på bestemte dele af dataene, som du har spørgsmål til. 
Metoden [`query()` metoden](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtrerer **rækker** ved hjælp af en betingelse. I notesbogen `email_df.query("the < to")` vælger e-mails, der indeholder flere forekomster af “to” end af “the”. Valg af kolonner er en separat handling, f.eks. `email_df[["the", "to"]]`.

## Udforskning med visualiseringer

Du behøver ikke vente, til dataene er grundigt renset og analyseret, før du begynder at lave visualiseringer. Faktisk kan en visuel fremstilling under udforskningen hjælpe med at identificere mønstre, sammenhænge og problemer i dataene. Visualiseringer gør det desuden muligt at kommunikere med dem, der ikke er involveret i håndteringen af dataene, og giver mulighed for at dele og afklare yderligere spørgsmål, som ikke blev behandlet i indsamlingstrinnet. Se [afsnittet om visualiseringer](../../3-Data-Visualization/README.md) for at lære mere om nogle populære måder at udforske data visuelt på.

## Udforskning for at finde uoverensstemmelser

Alle emnerne i denne lektion kan hjælpe med at identificere manglende eller inkonsistente værdier, men pandas indeholder funktioner, der kan kontrollere nogle af disse. [isna() eller isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) kan kontrollere, om der mangler værdier. Når du undersøger sådanne værdier i dine data, er det vigtigt også at undersøge, hvorfor de i første omgang endte med at være sådan. Det kan hjælpe dig med at beslutte, hvilke [handlinger du skal foretage for at løse problemet](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz efter undervisningen](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Opgave

[Udforskning efter svar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->