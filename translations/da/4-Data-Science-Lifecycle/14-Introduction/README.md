# Introduktion til datavidenskabens livscyklus

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introduktion til datavidenskabens livscyklus – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Læringsmål og forudsætninger

Byg videre på lektion 1–8: Skeln mellem beslutninger om indsamling, behandling og vedligeholdelse;
stil målbare spørgsmål til interessenter, og vurder, om et datasæt understøtter
dem. Opgaven bruger den medfølgende CSV-fil med taxadata og grundlæggende pandas fra lektion 7
(eller et regnearksprogram). Du behøver ikke en cloudkonto.

På dette tidspunkt har du sikkert indset, at datavidenskab er en proces. Denne proces kan opdeles i 5 faser:

- Indsamling
- Behandling
- Analyse
- Kommunikation
- Vedligeholdelse


Denne lektion fokuserer på 3 dele af livscyklussen: indsamling, behandling og vedligeholdelse.

![Diagram over datavidenskabens livscyklus](../../../../translated_images/da/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto af [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Indsamling

Før du starter opgaven, skal du bruge kursets Python-miljø og åbne
`notebook.ipynb` med denne lektionsmappe som arbejdsmappe. Der kræves ingen Azure-
konto: taxieksemplet er allerede inkluderet i arkivet.

Den første fase af livscyklussen er meget vigtig, da de efterfølgende faser afhænger af den. Den består praktisk talt af to faser, der er slået sammen til én: at indhente dataene og fastlægge formålet samt de problemer, der skal løses. 
Det kræver en dybere forståelse af problemet eller spørgsmålet at definere projektets mål. Først skal vi identificere og inddrage dem, der har et problem, som skal løses. Det kan være interessenter i en virksomhed eller projektsponsorer, som kan hjælpe med at identificere, hvem eller hvad der får gavn af projektet, samt hvad de har brug for, og hvorfor. Et veldefineret mål bør kunne måles og kvantificeres, så et acceptabelt resultat kan fastlægges. 

Spørgsmål, en dataforsker kan stille:

-	Er dette problem blevet behandlet før? Hvad fandt man frem til?
-	Er formålet og målet forstået af alle involverede?
-	Er der uklarheder, og hvordan kan de reduceres?
-	Hvilke begrænsninger er der?
-	Hvordan kunne det endelige resultat se ud?
-	Hvor mange ressourcer ((tid, mennesker, computerkraft)) er til rådighed?

Dernæst skal man identificere og indsamle de data, der er nødvendige for at nå de fastlagte mål, og til sidst undersøge dem. I dette trin med indhentning skal dataforskere også vurdere dataenes mængde og kvalitet. Det kræver en vis udforskning af dataene for at bekræfte, at de indsamlede data kan bidrage til at nå det ønskede resultat.  

Spørgsmål, en dataforsker kan stille om dataene:

-	Hvilke data har jeg allerede adgang til?
-	Hvem ejer disse data?
-	Hvilke hensyn skal der tages til privatlivets fred? 
-	Har jeg nok til at løse dette problem?
-	Er dataene af en acceptabel kvalitet til dette problem?
-	Hvis jeg opdager yderligere oplysninger gennem disse data, bør vi så overveje at ændre eller omdefinere målene?

## Behandling

Behandlingsfasen i livscyklussen fokuserer på at finde mønstre i dataene og på modellering. Nogle af de teknikker, der bruges i behandlingsfasen, kræver statistiske metoder til at afdække mønstrene. Det ville typisk være en omstændelig opgave for et menneske at udføre på et stort datasæt, så man bruger computere til det tunge arbejde for at fremskynde processen. I denne fase mødes datavidenskab og maskinlæring også. Som du lærte i den første lektion, er maskinlæring processen med at opbygge modeller for at forstå dataene. Modeller er en repræsentation af forholdet mellem variabler i dataene, som hjælper med at forudsige resultater.

Almindelige teknikker, der bruges i denne fase, gennemgås i pensumforløbet ML for Beginners. Følg linkene for at få mere at vide om dem:

- [Klassifikation](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Organisering af data i kategorier for at gøre dem mere effektive at bruge.
- [Klyngedannelse](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Gruppering af data i lignende grupper.
- [Regression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Fastlæggelse af forholdet mellem variabler for at forudsige eller estimere værdier.

## Vedligeholdelse

I diagrammet over livscyklussen har du måske bemærket, at vedligeholdelse ligger mellem indsamling og behandling. Vedligeholdelse er en løbende proces, hvor data administreres, lagres og sikres gennem hele projektforløbet, og det bør tages i betragtning under hele projektet. 

### Lagring af data

Overvejelser om, hvordan og hvor dataene lagres, kan påvirke både lagringsomkostningerne og ydeevnen, herunder hvor hurtigt dataene kan tilgås. Det er ikke sandsynligt, at en dataforsker træffer den slags beslutninger alene, men vedkommende kan komme til at vælge, hvordan dataene skal håndteres, ud fra hvordan de er lagret.

Her er nogle aspekter ved moderne datalagringssystemer, som kan påvirke disse valg: 

**Lokalt kontra eksternt kontra offentlig eller privat cloud**

**Lokalt** betyder, at data hostes og administreres på infrastruktur på din organisations adresse; **eksternt** betyder, at de hostes et andet sted. Udbydere af offentlig cloud deler den underliggende infrastruktur mellem kunderne, samtidig med at deres ressourcer adskilles logisk. Du skal stadig vælge passende regioner, adgangskontroller, indstillinger for opbevaring og foranstaltninger til databeskyttelse; brug af cloud fjerner ikke dette ansvar. En privat cloud betjener én organisation og kan hostes lokalt eller eksternt. Du kommer til at udforske disse valg i [cloudlektionerne](../../5-Data-Science-In-Cloud/README.md).

**Kolde kontra varme data**

Når du træner dine modeller, kan du få brug for flere træningsdata. Hvis du er tilfreds med din model, vil der komme flere data, som modellen kan bruge til sit formål. Under alle omstændigheder stiger omkostningerne ved at lagre og tilgå data, efterhånden som du samler flere af dem. Det kan være billigere at adskille data, der sjældent bruges, og som kaldes kolde data, fra ofte tilgåede varme data ved hjælp af hardware- eller softwaretjenester. Hvis der bliver brug for at tilgå kolde data, kan det tage lidt længere tid at hente dem end varme data.

### Håndtering af data

Når du arbejder med data, kan du opdage, at nogle af dataene skal renses ved hjælp af teknikker, der gennemgås i lektionen om [dataklargøring](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) for at opbygge nøjagtige modeller. Når der kommer nye data, skal nogle af de samme metoder bruges for at opretholde en ensartet kvalitet. Nogle projekter involverer brug af et automatiseret værktøj til rensning, aggregering og komprimering, før dataene flyttes til deres endelige placering. Azure Data Factory er et eksempel på et sådant værktøj.

### Sikring af data

Et af hovedmålene med datasikkerhed er at sikre, at de personer, der arbejder med dataene, har kontrol over, hvad der indsamles, og i hvilken sammenhæng det bruges. At holde data sikre indebærer at begrænse adgangen til dem, der har brug for den, overholde lokale love og regler samt opretholde etiske standarder, som beskrevet i [etiklektionen](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Her er nogle ting, et team kan gøre af hensyn til sikkerheden:

- Bekræft, at alle data er krypterede
- Oplys kunderne om, hvordan deres data bruges
- Fjern dataadgangen for dem, der har forladt projektet 
- Lad kun bestemte projektmedlemmer ændre dataene


## 🚀 Udfordring

Der findes mange versioner af datavidenskabens livscyklus. De enkelte trin kan have forskellige navne, og antallet af faser kan variere, men de indeholder de samme processer, som er nævnt i denne lektion.

Undersøg [Team Data Science Process-livscyklussen](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) og [den tværindustrielle standardproces for dataudvinding](https://www.datascience-pm.com/crisp-dm-2/). Angiv 3 ligheder og forskelle mellem de to.

|Team Data Science Process (TDSP)|Den tværindustrielle standardproces for dataudvinding (CRISP-DM)|
|--|--|
|![Team Data Science-livscyklus](../../../../translated_images/da/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Billede fra Data Science Process Alliance](../../../../translated_images/da/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Billede af [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Billede af [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Gennemgang og selvstudium

Anvendelse af datavidenskabens livscyklus involverer flere roller og opgaver, og nogle kan fokusere på bestemte dele af hver fase. Team Data Science Process tilbyder nogle ressourcer, der forklarer, hvilke typer roller og opgaver man kan have i et projekt.

* [Roller og opgaver i Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Udfør datavidenskabelige opgaver: udforskning, modellering og implementering](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Opgave

[Vurdering af et datasæt](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->