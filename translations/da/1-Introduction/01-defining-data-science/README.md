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
En vigtig overvejelse er <b>hvordan man lagrer</b> dataene, dvs. hvordan de struktureres på en måde, der muliggør hurtigere behandling. Der findes forskellige typer databaser, som lagrer strukturerede og ustrukturerede data, som <a href="../../2-Working-With-Data/README.md">vi vil se nærmere på i løbet af kurset</a>.
</dd>
<dt>Big Data</dt>
<dd>
Ofte har vi brug for at lagre og behandle meget store datamængder med en forholdsvis enkel struktur. Der findes særlige metoder og værktøjer til at lagre disse data distribueret på en computerklynge og behandle dem effektivt.
</dd>
<dt>Maskinlæring</dt>
<dd>
En måde at forstå data på er at <b>opbygge en model</b> der kan forudsige et ønsket resultat. Udvikling af modeller ud fra data kaldes <b>maskinlæring</b>. Du kan eventuelt se nærmere på vores <a href="https://aka.ms/ml-beginners">Maskinlæring for begyndere</a> læreplan for at lære mere om det.
</dd>
<dt>Kunstig intelligens</dt>
<dd>
Kunstig intelligens (AI) udvikler systemer, der udfører opgaver såsom ræsonnering, perception og sprogbehandling. Nogle tilgange bruger indlærte modeller; andre bruger eksplicitte regler. Maskinlæring er et område inden for AI. Disse systemer kan hjælpe med at udtrække struktureret information fra tekst eller billeder, men deres forudsigelser viser ikke menneskelignende forståelse.
</dd>
<dt>Visualisering</dt>
<dd>
Store datamængder er ubegribelige for et menneske, men når vi skaber nyttige visualiseringer ved hjælp af disse data, kan vi bedre forstå dataene og drage nogle konklusioner. Derfor er det vigtigt at kende mange måder at visualisere information på – noget, vi vil gennemgå i <a href="../../3-Data-Visualization/README.md">Afsnit 3</a> af kurset. Beslægtede fagområder omfatter også <b>infografik</b>, og <b>menneske-computer-interaktion</b> generelt. 
</dd>
</dl>

## Datatyper

Som vi allerede har nævnt, findes data overalt. Det er nyttigt at skelne mellem **strukturerede** og **ustrukturerede** repræsentationer. Strukturerede data følger et defineret skema, ofte som en tabel eller en samling af tabeller. Ustruktureret indhold, såsom prosa eller et billede, følger ikke direkte et tabulært skema. **Semistrukturerede** data bruger egenskaber som navngivne felter eller tags uden nødvendigvis at følge ét fast tabellayout. En fil kan indeholde enhver af disse repræsentationer.

| Struktureret                                                                   | Semistruktureret                                                                                | Ustruktureret                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste over personer med deres telefonnumre                                      | Wikipedia-sider med links                                                                     | Tekst fra Encyclopedia Britannica        |
| Temperatur i alle rum i en bygning hvert minut gennem de seneste 20 år | Samling af videnskabelige artikler i JSON-format med forfattere, udgivelsesdato og resumé | Fildeling med virksomhedsdokumenter     |
| Antal besøgende, der går ind i en bygning, pr. time                              | Internetsider                                                                                 | Billeder brugt med tilladelse             |

## Hvor kan man finde data?

Der findes mange mulige datakilder, og det er umuligt at nævne dem alle! Lad os dog nævne nogle af de typiske steder, hvor du kan få data:

* **Strukturerede**
  - **Tingenes internet** (IoT), herunder data fra forskellige sensorer, såsom temperatur- eller tryksensorer, leverer en masse nyttige data. For eksempel kan vi automatisk styre opvarmning og belysning i en kontorbygning, der er udstyret med IoT-sensorer, for at minimere omkostningerne. 
  - **Undersøgelser** som vi beder brugerne om at udfylde efter et køb eller efter et besøg på et websted.
  - **Analyse af adfærd** kan for eksempel hjælpe os med at forstå, hvor dybt en bruger bevæger sig ind på et websted, og hvad der typisk får vedkommende til at forlade webstedet.
* **Ustrukturerede**
  - **Tekster** kan være en rig kilde til indsigt, såsom en samlet **stemningsscore**, eller udtrækning af nøgleord og semantisk betydning.
  - **Billeder** eller **Video**. En video fra et overvågningskamera kan bruges til at anslå trafikken på vejen og informere folk om potentielle trafikpropper.
* **Semistrukturerede**
  - Webserver- **logfiler**, såsom JSON-poster kan hjælpe med at tælle anmodninger til forskellige sider. Et anmodningstidspunkt alene fortæller os ikke, hvor længe nogen har læst en side.
  - **Optegnelser fra sociale netværk** kan beskrive forbindelser og interaktioner. De fastslår ikke en persons personlighed eller hensigter. Indsaml og analysér kun personoplysninger med et passende formål og tilladelse.

Når du kender forskellige mulige datakilder, kan du overveje forskellige scenarier, hvor datavidenskabelige metoder kan bruges til at forstå situationen bedre og forbedre forretningsprocesser. 

## Hvad du kan gøre med data

Inden for datavidenskab fokuserer vi på følgende trin i dataenes rejse:

<dl>
<dt>1) Dataindsamling</dt>
<dd>
Det første trin er at indsamle dataene. I mange tilfælde kan det være en enkel proces, f.eks. når data sendes fra en webapplikation til en database, men nogle gange er vi nødt til at bruge særlige teknikker. Data fra IoT-sensorer kan f.eks. være overvældende, og det er en god idé at bruge bufferingsendepunkter som IoT Hub til at indsamle alle dataene, før de behandles yderligere.
</dd>
<dt>2) Datalagring</dt>
<dd>
Det kan være udfordrende at lagre data, især når der er tale om big data. Når man beslutter, hvordan data skal lagres, er det en god idé at overveje, hvordan man gerne vil kunne forespørge på dataene i fremtiden. Data kan lagres på flere måder:
<ul>
<li>En relationsdatabase lagrer en samling tabeller og bruger et særligt sprog kaldet SQL til at forespørge på dem. Tabeller organiseres typisk i forskellige grupper, der kaldes skemaer. I mange tilfælde er vi nødt til at konvertere dataene fra deres oprindelige form, så de passer til skemaet.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> systemer kan lagre dokumenter, nøgleværdipar, grafer eller andre modeller. Azure Cosmos DB for NoSQL lagrer f.eks. JSON-dokumenter og understøtter forespørgsler, der minder om SQL. Skemavalidering, joins og begrænsninger for relationer varierer fra produkt til produkt; et fleksibelt skema fjerner ikke behovet for at validere data.</li>
<li>En <a href="https://en.wikipedia.org/wiki/Data_lake">datasø</a> kan indeholde strukturerede, semistrukturerede og ustrukturerede data i deres oprindelige eller behandlede form. Store datasamlinger kan kræve distribueret behandling. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, for eksempel, er et kolonneorienteret format til strukturerede tabeldata, som ofte lagres i en datasø.</li>
</ul>
</dd>
<dt>3) Databehandling</dt>
<dd>
Dette er den mest spændende del af datarejsen, som indebærer at konvertere dataene fra deres oprindelige form til en form, der kan bruges til visualisering//modeltræning. Når vi arbejder med ustrukturerede data som tekst eller billeder, kan det være nødvendigt at bruge AI-teknikker til at udtrække <b>egenskaber</b> fra dataene og dermed konvertere dem til en struktureret form.
</dd>
<dt>4) Visualisering / Menneskelig indsigt</dt>
<dd>
Ofte er vi nødt til at visualisere dataene for at forstå dem. Forskellige visualiseringer kan afsløre mønstre, mangler eller overraskende værdier. Statistiske teknikker hjælper med at vurdere hypoteser og kvantificere sammenhænge, men en observeret korrelation påviser ikke årsagssammenhæng.
</dd>
<dt>5) Træning af en prædiktiv model</dt>
<dd>
Da datavidenskabens ultimative mål er at kunne træffe beslutninger baseret på data, kan vi ønske at bruge teknikkerne inden for <a href="http://github.com/microsoft/ml-for-beginners">maskinlæring</a> til at bygge en prædiktiv model. Vi kan derefter bruge den til at lave forudsigelser med nye datasæt, der har lignende strukturer.
</dd>
</dl>

Afhængigt af de konkrete data kan nogle trin naturligvis være udeladt (f.eks. når vi allerede har dataene i databasen, eller når vi ikke har brug for modeltræning), eller nogle trin kan blive gentaget flere gange (såsom databehandling).

## Digitalisering og digital transformation

I det seneste årti er mange virksomheder begyndt at forstå betydningen af data, når de træffer forretningsbeslutninger. For at anvende datavidenskabelige principper i driften af en virksomhed skal man først indsamle data, dvs. omsætte forretningsprocesser til digital form. Dette kaldes **digitalisering**.  Anvendelse af datavidenskabelige metoder på disse data til at understøtte beslutninger kan føre til betydelige produktivitetsstigninger (eller endda en ændring af virksomhedens forretningsmodel), hvilket kaldes **digital transformation**.

Lad os se på et eksempel. Antag, at vi har et kursus i datavidenskab (som dette) som vi udbyder online til studerende, og at vi vil bruge datavidenskab til at forbedre det. Hvordan kan vi gøre det?

Vi kan starte med at spørge: "Hvad kan digitaliseres?" Den enkleste måde ville være at måle, hvor lang tid hver studerende bruger på at gennemføre hvert modul, og måle den opnåede viden ved hjælp af en multiple choice-test i slutningen af hvert modul. Ved at beregne den gennemsnitlige gennemførelsestid for alle studerende kan vi finde ud af, hvilke moduler der giver dem flest vanskeligheder, og arbejde på at gøre dem enklere.

> Man kan indvende, at denne tilgang ikke er ideel, fordi modulerne kan have forskellig længde. Det er sandsynligvis mere retfærdigt at dividere tiden med modulets længde (målt i antal tegn), og sammenligne disse værdier i stedet.

Når vi begynder at analysere resultaterne af multiple choice-test, kan vi forsøge at afgøre, hvilke begreber de studerende har svært ved at forstå, og bruge den information til at forbedre indholdet. For at gøre det skal vi designe testene på en sådan måde, at hvert spørgsmål knytter sig til et bestemt begreb eller en vidensblok.

Vi kunne også sammenligne gennemførelsesmønstre på tværs af læringsforhold, såsom enhedstype eller adgang til et roligt sted at studere, når disse oplysninger kan indsamles på passende vis. Gennemførelsestiden alene måler ikke evner: tidligere erfaring, tilgængelighed, afbrydelser og internetforbindelse kan alle påvirke den. Kombinér målingerne med frivillig feedback fra de lærende, før kurset ændres, i stedet for at udelukke lærende på grundlag af alder eller en anden demografisk kategori.

## Læringsmål og forudsætninger

Du vil beskrive datavidenskabsprocessen, skelne mellem en observation og en velbegrundet konklusion og følge et teksteksempel fra indsamling til visualisering. Der kræves ikke kendskab til statistik på forhånd; grundlæggende Python er en hjælp til den valgfrie notebook. Brug rodens [installationsvejledning](../../INSTALLATION.md).

Inden dataindsamlingen påbegyndes, skal du fastlægge et formål, tilladelser og en opbevaringsperiode. En nyttig analyse kan slutte med en tydelig visualisering eller en beslutning; det er ikke altid nødvendigt at træne en prædiktiv model.

## 🚀 Udfordring

### Opsætning og forventet resultat

Følg rodens [installationsvejledning](../../INSTALLATION.md) og installér dens afhængigheder, før du vælger kernen til din notesbog. Kør hver notesbog fra dens egen mappe. Adgang til Wikipedia i realtid er påkrævet som standard; notesbogen forklarer, hvordan du angiver en gemt HTML-artikel med `WIKIPEDIA_HTML` når du er offline. En artikel, der ikke er tilgængelig, er et blokeret hentningstrin, ikke en tom, vellykket analyse.

Notesbogen producerer ikke-tom artikeltekst, søgeordsscorer, et søjlediagram og en ordsky under `outputs` (eller `COURSE_OUTPUT_DIR`). Den overskriver aldrig den versionsstyrede illustration. Den [referencenotesbog](solution/notebook.ipynb) analyserer maskinlæring; rangeringerne afhænger af den hentede artikel. Sammenlign mindst tre udtryk, og forklar, hvorfor en søgeordsscore ikke er en videnskabelig konklusion.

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