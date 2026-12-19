# Definering af Data

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definering af Data - _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

Data består af fakta, observationer og målinger, der bruges til at undersøge spørgsmål og understøtte velinformerede beslutninger. Et **datapunkt** er en enkelt observation eller værdi i et **datasæt**, en samling relaterede data. Datasæt har forskellige formater og strukturer afhængigt af deres kilde og formål. For eksempel kan månedlig indtjening være i et regneark, mens et smartur kan registrere pulsmålinger i JavaScript Object Notation (**JSON**), et tekstformat for navngivne værdier og indlejrede objekter. Ét datasæt kan indeholde flere typer data.

Denne lektion fokuserer på at identificere og klassificere data efter deres karakteristika og deres kilder.

## Læringsmål og forudsætninger

Efter introduktionslektionerne vil du klassificere repræsentationsformer, skelne mellem numeriske størrelser og kategorikoder og forklare primære og sekundære data fra en undersøgers perspektiv. Der kræves ingen programmering. Øv dig i at begrunde en klassifikation i stedet for at memorere filendelser.

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Hvordan Data Beskrives

### Rå Data

Rådata er data, der bevares i den form, de blev indsamlet i, før de transformationer, der bruges til en analyse, foretages. De kan allerede have en struktur: En sensors oprindelige CSV-eksport er stadig rådata. Undersøg kildeformatet, måleenhederne og manglende værdier, før du ændrer dataene, og bevar en original kopi. Strukturerede, semistrukturerede og ustrukturerede beskriver organiseringen, ikke om dataene er blevet analyseret.

### Kvantitativ Data

Kvantitativ data er numeriske observationer inden for et datasæt og kan typisk analyseres, måles og bruges matematisk. Nogle eksempler på kvantitativ data er: et lands befolkning, en persons højde eller en virksomheds kvartalsvise indtjening. Med yderligere analyse kunne kvantitativ data bruges til at opdage sæsonbestemte tendenser i Air Quality Index (AQI) eller estimere sandsynligheden for myldretidstrafik på en typisk arbejdsdag.

### Kvalitativ Data

Kvalitative data beskriver kategorier eller egenskaber snarere end mængder. Kategorier kan enten registreres objektivt (en bils model) eller være subjektive (en persons mening). Et telefonnummer er en identifikator, ikke en mængde: Det giver ingen nyttig mening at beregne gennemsnittet af telefonnumre. Gem identifikatorer som strenge for at bevare foranstillede nuller og internationale præfikser. Tidsstempler er tidsdata: Forskellen mellem tidsstempler kan måle varigheder. Kommentarer i fritekst er kvalitativt indhold, men ikke nødvendigvis et fast sæt kategorier.

### Struktureret Data

Strukturerede data følger et defineret skema, typisk med rækker og kolonner. Hver kolonne har en navngiven betydning og en forventet type. Valideringsregler hjælper med at sikre brugbare værdier: Et telefonnummerfelt kan kræve et internationalt præfiks og et passende antal cifre, mens værdien gemmes som tekst for at bevare `+` og foranstillede nuller. En regel bør passe til formålet og de personer, oplysningerne repræsenterer, frem for at antage, at alle landes formater er ens.

En fordel ved struktureret data er, at det kan organiseres på en måde, så det kan relateres til andre strukturerede data. Men fordi dataene er designet til at blive organiseret på en bestemt måde, kan det kræve meget arbejde at ændre dens overordnede struktur. For eksempel betyder det, at hvis man tilføjer en e-mail-kolonne til kunderegnearket, der ikke må være tom, skal du finde ud af, hvordan du tilføjer disse værdier til de eksisterende rækker af kunder i datasættet.

Eksempler på strukturerede data: et konsekvent tabellarisk regneark, en relationel tabel eller eksporterede banktransaktioner med et fast skema. Et telefonnummer er en feltværdi, ikke en datasætstruktur; et scannet kontoudtog er et billede snarere end en tabel, indtil indholdet er udtrukket.

### Ustruktureret Data

Ustruktureret indhold passer ikke direkte ind i en fast tabel med felter. Eksempler omfatter teksten i en kundekommentar, en lydoptagelse eller et fotografi. Disse filer har stadig tekniske formater og kodningsregler; »ustruktureret« betyder ikke »uden nogen struktur«.

For at analysere dette indhold som en tabel kan du først udtrække egenskaber som ordantal eller billeddimensioner. Behold det oprindelige indhold, og dokumentér, hvordan disse egenskaber blev udledt. En sensorpost med navngivne felter for temperatur og tryk er normalt struktureret eller semistruktureret, selv hvis nogle værdier mangler eller er ugyldige.

Eksempler på ustruktureret data: tekstfiler, tekstbeskeder, videofiler

### Semi-struktureret

Semi-struktureret data har træk, der gør det til en kombination af struktureret og ustruktureret data. Det tilpasser sig typisk ikke et format med rækker og kolonner, men er organiseret på en måde, der betragtes som struktureret og kan følge et fast format eller et sæt regler. Strukturen vil variere mellem kilder, såsom en veldefineret hierarki til noget mere fleksibelt, der tillader nem integration af ny information. Metadata er indikatorer, der hjælper med at afgøre, hvordan dataene er organiseret og gemt og vil have forskellige navne, baseret på typen af data. Nogle almindelige navne til metadata er tags, elementer, enheder og attributter. For eksempel vil en typisk e-mail besked have et emne, brødtekst og et sæt modtagere og kan organiseres efter hvem eller hvornår den blev sendt.

Eksempler på semistrukturerede data: HTML og indlejret JavaScript Object Notation (JSON). En CSV med ensartede kolonner er normalt strukturerede tabeldata; et JSON-dokument kan også overholde et strengt skema. Klassificér den faktiske repræsentation og felterne, ikke blot filtypenavnet. Et datasæt kan indeholde kvantitative mængder, kategoriske identifikatorer og ustrukturerede kommentarer på samme tid.

## Kilder til Data

En datakilde er det sted, hvor data blev genereret eller indhentet. **Primære data** indsamles direkte til forskerens aktuelle undersøgelse; **sekundære data** blev indsamlet tidligere eller af en anden og genbruges. Skellet afhænger af, hvem der stiller spørgsmålet, og hvorfor dataene blev indsamlet, ikke af, om de kom via et API eller en fil. Observationer af regnskov kan være primære for feltforskerholdet og sekundære for et andet hold, der genbruger dem.

Databaser er en almindelig kilde og er afhængige af et databasehåndteringssystem til hosting og vedligeholdelse af data, hvor brugere bruger kommandoer kaldet forespørgsler til at udforske dataene. Filer som datakilder kan være lyd-, billed- og videofiler samt regneark som Excel. Internettets kilder er et almindeligt sted for hosting af data, hvor både databaser og filer kan findes. Application programming interfaces, også kendt som APIs, tillader programmører at skabe måder at dele data med eksterne brugere via internettet, mens processen med web scraping udtrækker data fra en webside. [Lektionen i Arbejde med Data](../../../../../../../../../2-Working-With-Data) fokuserer på, hvordan man bruger forskellige datakilder.

## Konklusion

I denne lektion har vi lært:

- Hvad data er
- Hvordan data beskrives
- Hvordan data klassificeres og kategoriseres
- Hvor data kan findes

## 🚀 Udfordring

Brug Kaggles [værktøj til datasøgning](https://www.kaggle.com/datasets) til at finde 3–5 datasæt. Tjek hvert datasæts licens og adgangskrav, og klassificér derefter dets faktiske indhold:

- Hvilke felter er kvantitative, kvalitative eller tidsmæssige? Et datasæt kan omfatte alle tre.
- Er dataene strukturerede, ustrukturerede eller semistrukturerede?

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Gennemgang & Selvstudium

- Denne Microsoft Learn enhed med titlen [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) har en detaljeret gennemgang af struktureret, semi-struktureret og ustruktureret data.

## Opgave

[Klassificering af Datasæt](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->