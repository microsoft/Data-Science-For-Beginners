# Definition af datavidenskab

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definition af datavidenskab - _Sketchnote af [@nitya](https://twitter.com/nitya)_               |

---

[![Video om definitionen af datavidenskab](../../../../translated_images/da/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Hvad er data?
I vores dagligdag er vi konstant omgivet af data. Den tekst, du læser nu, er data. Listen over dine venners telefonnumre på din smartphone er data, ligesom det aktuelle klokkeslæt på dit ur. Som mennesker arbejder vi naturligt med data, når vi tæller vores penge eller skriver breve til vores venner.

Data blev dog langt vigtigere med computerens fremkomst. Computerens primære rolle er at udføre beregninger, men den har brug for data at arbejde med. Derfor er vi nødt til at forstå, hvordan computere lagrer og behandler data.

Med internettets fremkomst voksede computerens rolle som redskab til datahåndtering. Hvis du tænker over det, bruger vi i dag computere mere og mere til databehandling og kommunikation frem for egentlige beregninger. Når vi skriver en e-mail til en ven eller søger efter information på internettet, skaber, lagrer, overfører og bearbejder vi i bund og grund data.
> Kan du huske, hvornår du sidst brugte en computer til faktisk at beregne noget? 

## Hvad er datavidenskab?

På [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **datavidenskab** som *et videnskabeligt felt, der bruger videnskabelige metoder til at udlede viden og indsigt fra strukturerede og ustrukturerede data og anvender viden og handlingsorienteret indsigt fra data inden for en lang række anvendelsesområder*. 

Denne definition fremhæver følgende vigtige aspekter af datavidenskab:

* Det primære mål med datavidenskab er at **udlede viden** fra data, med andre ord at **forstå** data, finde skjulte sammenhænge og bygge en **model**.
* Datavidenskab bruger **videnskabelige metoder**, såsom sandsynlighedsregning og statistik. Da begrebet *datavidenskab* først blev introduceret, hævdede nogle faktisk, at datavidenskab blot var et nyt, smart navn for statistik. I dag er det blevet tydeligt, at feltet er langt bredere.    
* Den opnåede viden bør anvendes til at skabe **handlingsorienteret indsigt**, det vil sige praktisk indsigt, som du kan bruge i virkelige forretningssituationer.
* Vi bør kunne arbejde med både **strukturerede** og **ustrukturerede** data. Vi vender tilbage til forskellige typer data senere i kurset.
* **Anvendelsesområde** er et vigtigt begreb, og dataforskere har ofte brug for i det mindste en vis ekspertise inden for problemområdet, for eksempel finans, medicin eller markedsføring.

> Et andet vigtigt aspekt af datavidenskab er, at feltet undersøger, hvordan data kan indsamles, lagres og bearbejdes ved hjælp af computere. Mens statistik giver os et matematisk fundament, anvender datavidenskab matematiske begreber til faktisk at udlede indsigt fra data.

En af måderne (tilskrevet [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) at betragte datavidenskab på er at se det som et selvstændigt videnskabeligt paradigme:
* **Empirisk**, hvor vi hovedsageligt baserer os på observationer og resultater af eksperimenter
* **Teoretisk**, hvor nye begreber opstår ud fra eksisterende videnskabelig viden
* **Beregningsbaseret**, hvor vi opdager nye principper baseret på beregningsmæssige eksperimenter
* **Datadrevet**, baseret på at opdage sammenhænge og mønstre i data  

## Andre relaterede felter

Da data findes overalt, er datavidenskab også et bredt felt, der berører mange andre discipliner.

<dl>
<dt>Databaser</dt>
<dd>
En afgørende overvejelse er, <b>hvordan data skal lagres</b> det vil sige, hvordan de struktureres, så de kan behandles hurtigere. Der findes forskellige typer databaser, som lagrer strukturerede og ustrukturerede data, og <a href="../../2-Working-With-Data/README.md">som vi vil se på i kurset</a>.
</dd>
<dt>Big Data</dt>
<dd>
Ofte har vi brug for at lagre og behandle meget store datamængder med en forholdsvis enkel struktur. Der findes særlige metoder og værktøjer til at lagre disse data fordelt på en computerklynge og behandle dem effektivt.
</dd>
<dt>Maskinlæring</dt>
<dd>
En måde at forstå data på er at <b>bygge en model</b> som kan forudsige et ønsket resultat. Udvikling af modeller ud fra data kaldes <b>maskinlæring</b>. Du kan se nærmere på vores <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> kursus for at lære mere om emnet.
</dd>
<dt>Kunstig intelligens</dt>
<dd>
Kunstig intelligens (AI) bygger også på data og indebærer opbygning af meget komplekse modeller, der efterligner menneskelige tankeprocesser. Maskinlæring er et område inden for AI. AI-metoder gør det ofte muligt at omdanne ustrukturerede data (f.eks. naturligt sprog) til struktureret indsigt.
</dd>
<dt>Visualisering</dt>
<dd>
Store datamængder kan være uoverskuelige for et menneske, men når vi skaber nyttige visualiseringer ud fra dataene, kan vi bedre forstå dem og drage konklusioner. Derfor er det vigtigt at kende mange måder at visualisere information på. Det vil vi gennemgå i <a href="../../3-Data-Visualization/README.md">afsnit 3</a> af vores kursus. Relaterede felter omfatter også <b>infografik</b>og <b>menneske-computer-interaktion</b> generelt. 
</dd>
</dl>

## Datatyper

Som vi allerede har nævnt, findes data overalt. Vi skal blot indsamle dem på den rigtige måde!  Det er nyttigt at skelne mellem **strukturerede** og **ustrukturerede** data. Førstnævnte er typisk repræsenteret i en velstruktureret form, ofte som en tabel eller flere tabeller, mens sidstnævnte blot er en samling filer. Nogle gange kan vi også tale om **semistrukturerede** data, som har en form for struktur, der kan variere meget.

| Strukturerede                                                                   | Semistrukturerede                                                                                | Ustrukturerede                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste over personer med deres telefonnumre                                      | Wikipedia-sider med links                                                                     | Tekst fra Encyclopedia Britannica        |
| Temperaturen i alle rum i en bygning hvert minut i de seneste 20 år | Samling af videnskabelige artikler i JSON-format med forfattere, udgivelsesdato og resumé | Fælles filområde med virksomhedsdokumenter     |
| Data om alder og køn for alle personer, der går ind i bygningen                  | Internetsider                                                                                 | Råt videofeed fra overvågningskamera |

## Hvor kan man finde data?

Der findes mange mulige datakilder, og det er umuligt at nævne dem alle! Lad os dog nævne nogle af de typiske steder, hvor du kan få data:

* **Strukturerede**
  - **Internet of Things** (IoT), herunder data fra forskellige sensorer såsom temperatur- eller tryksensorer, leverer mange nyttige data. Hvis en kontorbygning for eksempel er udstyret med IoT-sensorer, kan vi automatisk styre opvarmning og belysning for at minimere omkostningerne. 
  - **Spørgeskemaundersøgelser** som vi beder brugere udfylde efter et køb eller efter at have besøgt et websted.
  - **Adfærdsanalyse** kan for eksempel hjælpe os med at forstå, hvor langt en bruger bevæger sig ind på et websted, og hvad den typiske grund til at forlade webstedet er.
* **Ustrukturerede**
  - **Tekster** kan være en rig kilde til indsigt, såsom en samlet **sentimentscore**, eller udtræk af nøgleord og semantisk betydning.
  - **Billeder** eller **video**. En video fra et overvågningskamera kan bruges til at anslå trafikken på vejen og informere folk om mulige trafikpropper.
  - Webserverens **logfiler** kan bruges til at forstå, hvilke sider på vores websted der besøges oftest, og hvor længe.
* Semistrukturerede
  - **Sociale netværks** grafer kan være gode datakilder til oplysninger om brugernes personligheder og den potentielle effektivitet af informationsspredning.
  - Når vi har en samling fotografier fra en fest, kan vi forsøge at udtrække **gruppedynamiske** data ved at opbygge en graf over personer, der tager billeder sammen.

Når du kender forskellige mulige datakilder, kan du overveje forskellige scenarier, hvor datavidenskabelige metoder kan bruges til at forstå situationen bedre og forbedre forretningsprocesser. 

## Hvad du kan gøre med data

Inden for datavidenskab fokuserer vi på følgende trin i dataenes rejse:

<dl>
<dt>1) Dataindsamling</dt>
<dd>
Det første trin er at indsamle data. I mange tilfælde kan det være en enkel proces, hvor data eksempelvis kommer til en database fra en webapplikation, men nogle gange skal vi bruge særlige teknikker. Data fra IoT-sensorer kan for eksempel være overvældende, og det er god praksis at bruge endepunkter med buffering såsom IoT Hub til at indsamle alle data før den videre behandling.
</dd>
<dt>2) Datalagring</dt>
<dd>
Det kan være udfordrende at lagre data, især når vi taler om big data. Når man beslutter, hvordan data skal lagres, giver det mening at overveje, hvordan man vil forespørge på dem i fremtiden. Data kan lagres på flere måder:
<ul>
<li>En relationsdatabase lagrer en samling tabeller og bruger et særligt sprog kaldet SQL til at forespørge på dem. Tabeller er typisk organiseret i forskellige grupper kaldet skemaer. I mange tilfælde er vi nødt til at konvertere data fra deres oprindelige form, så de passer til skemaet.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">En NoSQL</a> database, såsom <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, påtvinger ikke data et skema og giver mulighed for at lagre mere komplekse data, for eksempel hierarkiske JSON-dokumenter eller grafer. NoSQL-databaser har dog ikke SQL's omfattende forespørgselsmuligheder og kan ikke håndhæve referentiel integritet, dvs. regler for, hvordan data struktureres i tabeller, og hvordan relationerne mellem tabeller styres.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> lagring bruges til store samlinger af data i rå, ustruktureret form. Data lakes bruges ofte til big data, hvor alle data ikke kan være på én maskine og derfor skal lagres og behandles af en klynge af servere. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> er det dataformat, der ofte bruges i forbindelse med big data.</li> 
</ul>
</dd>
<dt>3) Databehandling</dt>
<dd>
Dette er den mest spændende del af dataenes rejse, hvor data konverteres fra deres oprindelige form til en form, der kan bruges til visualisering/modeltræning. Når vi arbejder med ustrukturerede data såsom tekst eller billeder, kan det være nødvendigt at bruge AI-teknikker til at udtrække <b>egenskaber</b> fra dataene og dermed omdanne dem til struktureret form.
</dd>
<dt>4) Visualisering / Menneskelig indsigt</dt>
<dd>
For at forstå data er vi ofte nødt til at visualisere dem. Med mange forskellige visualiseringsteknikker i værktøjskassen kan vi finde den rette visning til at opnå indsigt. En dataforsker skal ofte "lege med data" ved at visualisere dem flere gange og lede efter sammenhænge. Vi kan også bruge statistiske metoder til at teste en hypotese eller påvise en korrelation mellem forskellige dele af dataene.   
</dd>
<dt>5) Træning af en prædiktiv model</dt>
<dd>
Da det ultimative mål med datavidenskab er at kunne træffe beslutninger baseret på data, kan vi bruge teknikker fra <a href="http://github.com/microsoft/ml-for-beginners">maskinlæring</a> til at bygge en prædiktiv model. Den kan vi derefter bruge til at lave forudsigelser med nye datasæt med lignende strukturer.
</dd>
</dl>

Afhængigt af de konkrete data kan nogle trin naturligvis være udeladt (f.eks. når vi allerede har dataene i databasen, eller når vi ikke har brug for modeltræning), eller nogle trin kan blive gentaget flere gange (såsom databehandling).

## Digitalisering og digital transformation

I det seneste årti er mange virksomheder begyndt at forstå betydningen af data, når de træffer forretningsbeslutninger. For at anvende datavidenskabelige principper i driften af en virksomhed skal man først indsamle data, dvs. omsætte forretningsprocesser til digital form. Dette kaldes **digitalisering**.  Anvendelse af datavidenskabelige metoder på disse data til at understøtte beslutninger kan føre til betydelige produktivitetsstigninger (eller endda en ændring af virksomhedens forretningsmodel), hvilket kaldes **digital transformation**.

Lad os se på et eksempel. Antag, at vi har et kursus i datavidenskab (som dette) som vi udbyder online til studerende, og at vi vil bruge datavidenskab til at forbedre det. Hvordan kan vi gøre det?

Vi kan starte med at spørge: "Hvad kan digitaliseres?" Den enkleste måde ville være at måle, hvor lang tid hver studerende bruger på at gennemføre hvert modul, og måle den opnåede viden ved hjælp af en multiple choice-test i slutningen af hvert modul. Ved at beregne den gennemsnitlige gennemførelsestid for alle studerende kan vi finde ud af, hvilke moduler der giver dem flest vanskeligheder, og arbejde på at gøre dem enklere.

> Man kan indvende, at denne tilgang ikke er ideel, fordi modulerne kan have forskellig længde. Det er sandsynligvis mere retfærdigt at dividere tiden med modulets længde (målt i antal tegn), og sammenligne disse værdier i stedet.

Når vi begynder at analysere resultaterne af multiple choice-test, kan vi forsøge at afgøre, hvilke begreber de studerende har svært ved at forstå, og bruge den information til at forbedre indholdet. For at gøre det skal vi designe testene på en sådan måde, at hvert spørgsmål knytter sig til et bestemt begreb eller en vidensblok.

Hvis vi vil gøre det endnu mere avanceret, kan vi afbilde den tid, der bruges på hvert modul, i forhold til de studerendes aldersgruppe. Vi finder måske ud af, at det for nogle aldersgrupper tager urimeligt lang tid at gennemføre modulet, eller at de studerende falder fra, før de gennemfører det. Det kan hjælpe os med at give aldersanbefalinger for modulet og mindske folks utilfredshed på grund af forkerte forventninger.

## 🚀 Udfordring

I denne udfordring vil vi forsøge at finde begreber, der er relevante for Data Science-feltet, ved at se på tekster. Vi tager en Wikipedia-artikel om Data Science, downloader og behandler teksten og opbygger derefter en ordsky som denne:

![Ordsky for Data Science](../../../../translated_images/da/ds_wordcloud.664a7c07dca57de0.webp)

Besøg [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') for at gennemgå koden. Du kan også køre koden og se, hvordan den udfører alle datatransformationerne i realtid. 

> Hvis du ikke ved, hvordan man kører kode i en Jupyter Notebook, kan du læse [denne artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Opgaver

* **Opgave 1**: Tilpas koden ovenfor for at finde relaterede begreber inden for **Big Data** og **maskinlæring**
* **Opgave 2**: [Tænk over Data Science-scenarier](assignment.md)

## Kreditering

Denne lektion er skrevet med ♥️ af [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->