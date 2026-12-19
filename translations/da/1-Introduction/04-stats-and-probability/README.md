# En kort introduktion til statistik og sandsynlighed

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistik og sandsynlighed – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

Sandsynlighedsteori og statistik er to nært beslægtede områder inden for matematik, som er meget relevante for datavidenskab. Det er muligt at arbejde med data uden indgående matematisk viden, men det er stadig bedst at kende i det mindste nogle grundlæggende begreber. Her giver vi en kort introduktion, som hjælper dig med at komme i gang.

[![Introduktionsvideo](../../../../translated_images/da/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Læringsmål og forudsætninger

Brug gennemsnit og diagrammer til at opsummere data, fortolk konfidensintervaller og p-værdier med omhu, og skeln mellem lineær korrelation og årsagssammenhæng. Kendskab til lektion 03 og grundlæggende regning er tilstrækkeligt til læsningen. Hvis du vil øve dig i Python, kan du følge rodmappens [installationsvejledning](../../INSTALLATION.md) og køre den primære notesbog fra denne mappe (referenceopgaven fra `solution`).

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Sandsynlighed og stokastiske variable

**Sandsynlighed** er et tal mellem 0 og 1, der udtrykker, hvor sandsynlig en **hændelse** er. Den defineres som antallet af gunstige udfald (der fører til hændelsen), divideret med det samlede antal udfald, når alle udfald er lige sandsynlige. Når vi for eksempel kaster en terning, er sandsynligheden for at få et lige tal 3/6 = 0.5.

Når vi taler om hændelser, bruger vi **stokastiske variable**. Den stokastiske variabel, der repræsenterer det tal, man får ved at kaste en terning, kan for eksempel antage værdier fra 1 til 6. Mængden af tal fra 1 til 6 kaldes **udfaldsrummet**. Vi kan tale om sandsynligheden for, at en stokastisk variabel antager en bestemt værdi, for eksempel P(X=3)=1/6.

Den stokastiske variabel i det foregående eksempel kaldes **diskret**, fordi den har et tælleligt udfaldsrum, dvs. der er særskilte værdier, som kan opregnes. I nogle tilfælde er udfaldsrummet et interval af reelle tal eller hele mængden af reelle tal. Sådanne variable kaldes **kontinuerte**. Et godt eksempel er tidspunktet, hvor bussen ankommer.

## Sandsynlighedsfordeling

For diskrete stokastiske variable er det let at beskrive sandsynligheden for hver hændelse ved hjælp af en funktion P(X). For hver værdi *s* fra udfaldsrummet *S* giver den et tal mellem 0 og 1, således at summen af alle værdier af P(X=s) for alle hændelser er 1.

Den mest kendte diskrete fordeling er **den uniforme fordeling**, hvor udfaldsrummet består af N elementer, og sandsynligheden for hvert af dem er 1/N. 

Det er vanskeligere at beskrive sandsynlighedsfordelingen for en kontinuert variabel med værdier fra et interval [a,b]eller hele mængden af reelle tal &Ropf;. Betragt tidspunktet for bussens ankomst. Faktisk er sandsynligheden for, at bussen ankommer på et helt bestemt tidspunkt *t*, lig med 0!

> Nu ved du, at hændelser med sandsynlighed 0 forekommer, og det sker ofte! i hvert fald hver gang bussen ankommer!

Vi kan kun tale om sandsynligheden for, at en variabel falder inden for et givet værdiinterval, f.eks. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). I dette tilfælde beskrives sandsynlighedsfordelingen af en **sandsynlighedstæthedsfunktion** p(x), således at

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/da/probability-density.a8aad29f17a14afb.webp)
  
En kontinuert analog til den uniforme fordeling kaldes **kontinuert uniform fordeling**, som er defineret på et endeligt interval. Sandsynligheden for, at værdien X falder inden for et interval med længden l, er proportional med l og vokser op til 1.

En anden vigtig fordeling er **normalfordelingen**, som vi ser nærmere på nedenfor.

## Middelværdi, varians og standardafvigelse

Antag, at vi observerer n værdier af en stokastisk variabel X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Deres **middelværdi** (eller **aritmetiske gennemsnit**) er (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Populationsmiddelværdien kaldes også **forventningsværdien**, betegnet **E**(X). Under passende antagelser om stikprøven nærmer stikprøvegennemsnittet sig denne forventningsværdi, efterhånden som stikprøven vokser. Vi vender tilbage til disse antagelser i loven om store tals.

> Det kan vises, at for enhver diskret fordeling med værdierne {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} og de tilsvarende sandsynligheder p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>er forventningsværdien lig med E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

For at finde ud af, hvor meget værdierne er spredt, kan vi beregne variansen &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, hvor &mu; er sekvensens middelværdi. Værdien &sigma; kaldes **standardafvigelse**, og &sigma;<sup>2</sup> kaldes **varians**.

Denne formel beskriver variansen for de observerede værdier (NumPys standardindstilling). Når populationsvariansen estimeres ud fra en stikprøve, skal du bruge stikprøvevariansen med nævneren `n - 1`; pandas `var()` og `std()` bruger som standard denne konvention. Variansen har kvadrerede enheder; standardafvigelsen har de oprindelige enheder.

## Typetal, median og kvartiler

Nogle gange beskriver middelværdien ikke en »typisk« værdi tilstrækkeligt godt: nogle få ekstreme observationer kan flytte den betydeligt. **Medianen** er den midterste værdi efter sortering; hvis der er et lige antal observationer, beregner vi normalt gennemsnittet af de to midterste værdier. Mindst halvdelen af observationerne ligger på eller under den, og mindst halvdelen ligger på eller over den, inklusive gentagne værdier.

For bedre at forstå datafordelingen er det nyttigt at tale om **kvartiler**:

* Første kvartil, eller Q1, er en værdi, hvorunder 25 % af dataene ligger
* Tredje kvartil, eller Q3, er en værdi, hvorunder 75 % af dataene ligger

Grafisk kan vi vise forholdet mellem medianen og kvartilerne i et diagram, der kaldes et **boksplot**:

<img src="../../../../translated_images/da/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Her beregner vi også **interkvartilafstanden** IQR=Q3-Q1 og de såkaldte **afvigende værdier** – værdier, der ligger uden for grænserne [Q1-1.5*IQR,Q3+1.5*IQR].

Det **typetal** er den værdi, der forekommer hyppigst, og det er nyttigt for kategoriske data som yndlingsfarver. Hvis rød kodes som 1 og blå som 2, beskriver gennemsnittet af disse koder ikke en meningsfuld yndlingsfarve; koderne er vilkårlige etiketter. Typetallet er den mest populære farve. Hvis to eller flere farver har samme højeste antal, er der flere typetal.

## Data fra den virkelige verden

Når vi analyserer data fra virkeligheden, er de ofte ikke stokastiske variable i egentlig forstand, fordi vi ikke udfører eksperimenter med ukendte resultater. Betragt for eksempel et hold baseballspillere og deres kropsmål, såsom højde, vægt og alder. Disse tal er ikke ligefrem tilfældige, men vi kan stadig anvende de samme matematiske begreber. En sekvens af personers vægte kan for eksempel betragtes som en sekvens af værdier trukket fra en stokastisk variabel. Nedenfor vises vægtsekvensen for faktiske baseballspillere fra [Major League Baseball](http://mlb.mlb.com/index.jsp), hentet fra [dette datasæt](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (for nemheds skyld vises kun de første 20 værdier):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Bemærk**: Hvis du vil se et eksempel på, hvordan datasættet bruges, kan du kigge på den [tilhørende notesbog](notebook.ipynb). Der er også en række udfordringer undervejs i denne lektion, som du kan løse ved at tilføje kode i notesbogen. Hvis du er usikker på, hvordan du arbejder med data, skal du ikke bekymre dig – senere vender vi tilbage til at arbejde med data i Python. Hvis du ikke ved, hvordan du kører kode i Jupyter Notebook, kan du læse [denne artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Her er boksplottet, der viser middelværdi, median og kvartiler for vores data:

![Boksplot over vægt](../../../../translated_images/da/weight-boxplot.1dbab1c03af26f8a.webp)

Da vores data indeholder oplysninger om spillernes forskellige **positioner**, kan vi også lave et boksplot for hver position – det giver os en idé om, hvordan værdierne for parametrene varierer mellem positionerne. Denne gang ser vi på højden:

![Boksplot efter position](../../../../translated_images/da/boxplot_byrole.036b27a1c3f52d42.webp)

Diagrammet tyder på, at første basemænd i denne stikprøve i gennemsnit er højere end anden basemænd. Senere undersøger vi forskellen mere formelt og redegør for sammenligningens antagelser og begrænsninger.

> En sandsynlighedsmodel kan hjælpe os med at ræsonnere om observationer, men vi skal tage højde for, hvordan dataene blev indsamlet. Registreringer kan være afhængige eller ikke-repræsentative. At anvende en statistisk metode gør ikke i sig selv en forudsigelse pålidelig.

For at se, hvordan vores data er fordelt, kan vi tegne en graf, der kaldes et **histogram**. X-aksen indeholder forskellige vægtintervaller (såkaldte **intervaller**), og den lodrette akse viser, hvor mange gange stikprøvens værdier af den stokastiske variabel lå inden for et givet interval. 

![Histogram over data fra den virkelige verden](../../../../translated_images/da/weight-histogram.bfd00caf7fc30b14.webp)

Af dette histogram kan du se, at alle værdierne ligger omkring en bestemt middelvægt, og at jo længere vi bevæger os væk fra denne vægt, desto færre vægte af den pågældende størrelse forekommer. Det er altså meget usandsynligt, at en baseballspillers vægt afviger meget fra middelvægten. Vægtenes varians viser, hvor meget vægtene forventes at afvige fra middelværdien.

> En anden population, såsom universitetsstuderende, kan have en anden middelværdi, varians **og form**. En model, der er trænet på baseballspillere, er ikke automatisk egnet til den population. Det er en af grundene til at undersøge, hvem der er repræsenteret i et datasæt.
>
## Normalfordeling

Vægtfordelingen, som vi så ovenfor, er meget typisk, og mange målinger fra den virkelige verden følger samme type fordeling, men med en anden middelværdi og varians. Denne fordeling kaldes **normalfordelingen**, og spiller en meget vigtig rolle i statistik.

Normalfordelingen er en nyttig tilnærmelse for nogle målinger, men det er ikke en regel om, at alle målinger følger den. Når vi har kontrolleret denne tilnærmelse, kan vi simulere vægte ved hjælp af den observerede middelværdi og standardafvigelse:

```python
samples = np.random.normal(mean,std,1000)
``` 

Hvis vi tegner et histogram over de genererede stikprøver, får vi et billede, der ligner det ovenfor. Hvis vi øger antallet af stikprøver og antallet af intervaller, kan vi skabe et billede af en normalfordeling, der ligger tættere på den ideelle:

![Normalfordeling med middelværdi=0 og standardafvigelse=1](../../../../translated_images/da/normal-histogram.dfae0d67c202137d.webp)

*Normalfordeling med middelværdi=0 og standardafvigelse=1*

## Konfidensintervaller

Når vi taler om baseballspillernes vægt, antager vi, at der findes en bestemt **stokastisk variabel W** der svarer til den ideelle sandsynlighedsfordeling for alle baseballspilleres vægt (såkaldte **population**). Vægtsekvensen vores data udgør, svarer til en delmængde af alle baseballspillere, som vi kalder en **stikprøve**. Et interessant spørgsmål er, om vi kan kende fordelingsparametrene for W, dvs. populationens middelværdi og varians.

Det enkleste svar ville være at beregne middelværdi og varians for vores stikprøve. Det kan dog ske, at vores tilfældige stikprøve ikke repræsenterer hele populationen nøjagtigt. Derfor giver det mening at tale om et **konfidensinterval**.

> Et **95 %-konfidensinterval** fremkommer ved en metode, som under sine antagelser vil indeholde den faste populationsmiddelværdi i omkring 95 % af gentagne, uafhængige stikprøver. Det betyder ikke, at 95 % af spillerne ligger inden for intervallet, eller at et allerede beregnet interval har 95 % sandsynlighed for at indeholde middelværdien.

På tværs af gentagne stikprøver varierer stikprøvegennemsnittet og intervallets endepunkter; populationsmiddelværdien &mu; gør ikke. Vi har brug for en repræsentativ stikprøveudtagning og passende antagelser om uafhængighed. Et snævert interval kan ikke rette op på skæv stikprøveudtagning.

Notesbogen bruger et **t-interval baseret på Student's t-fordeling**. For uafhængige, normalfordelte observationer følger det standardiserede stikprøvegennemsnit, beregnet med den estimerede standardafvigelse, Student's t-fordeling. For andre populationer kan dette være en tilnærmelse; undersøg stikprøvestørrelse, skævhed og afhængighed.

> **Interessant faktum**: Student's t-fordeling er opkaldt efter matematikeren William Sealy Gosset, der udgav sin artikel under pseudonymet »Student«. Han arbejdede på Guinness-bryggeriet, og ifølge en af versionerne ønskede hans arbejdsgiver ikke, at offentligheden skulle vide, at de brugte statistiske test til at vurdere kvaliteten af råmaterialerne.

For konfidenssandsynligheden p skal du tage den positive `(1+p)/2` kvantil A af Students t-fordeling med `n-1` frihedsgrader. Intervallet er X&pm;A*D/&radic;n, hvor X er stikprøvegennemsnittet, og D er stikprøvens standardafvigelse.

> **Bemærk**: Vi udelader også diskussionen af et vigtigt begreb, nemlig [frihedsgrader](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), som er vigtigt i forbindelse med Student-fordelingen. Du kan læse mere om begrebet i mere omfattende statistikbøger.

Et eksempel på beregning af konfidensintervaller for vægt og højde findes i de [tilhørende notebooks](notebook.ipynb).

| p | Gennemsnitsvægt |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Vægte er angivet i pund, og højder i tommer. Den medfølgende TSV-fil gemmer **højden før vægten**. Vi udelader den ene manglende vægt i stedet for at opfinde en værdi ud fra den foregående spiller; 1.033 observerede vægte indgår i disse intervaller.

Bemærk, at jo højere konfidenssandsynligheden er, desto bredere er konfidensintervallet. 

## Hypotesetestning 

I vores datasæt over baseballspillere er der forskellige spillerroller, som kan opsummeres nedenfor (se i den [tilhørende notebook](notebook.ipynb) for at se, hvordan denne tabel kan beregnes):

| Rolle | Højde | Vægt | Antal |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Vi kan se, at gennemsnitshøjden for første basemen er større end for anden basemen. Derfor kunne vi blive fristet til at konkludere, at **første basemen er højere end anden basemen**.

> Denne påstand kaldes **en hypotese**, fordi vi ikke ved, om det faktisk er sandt eller ej.

Det er dog ikke altid indlysende, om vi kan drage denne konklusion. Ud fra diskussionen ovenfor ved vi, at hvert gennemsnit har et tilhørende konfidensinterval, og at denne forskel derfor blot kan skyldes en statistisk fejl. Vi har brug for en mere formel måde at teste vores hypotese på.

Lad os beregne konfidensintervaller separat for højden af første og anden basemen:

| Konfidensniveau | Første basemen | Anden basemen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

De viste intervaller overlapper ikke, hvilket tyder på en forskel. At sammenligne separate intervaller er ikke det samme som at teste en forskel, og ingen af metoderne beviser en påstand om alle spillere eller hele populationen.

Mere formelt skal vi undersøge, om **to sandsynlighedsfordelinger er ens**, eller i det mindste har de samme parametre. Afhængigt af fordelingen skal vi bruge forskellige test. Hvis vi ved, at vores fordelinger er normalfordelte, kan vi anvende en **[Student t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Her bruger vi **Welchs t-test for to stikprøver**, som ikke forudsætter ens populationsvarianser. Nulhypotesen er, at de to populationsgennemsnit for højde er ens. t-statistikken udtrykker den observerede forskel mellem gennemsnittene i forhold til dens estimerede standardfejl.

SciPys `ttest_ind(..., equal_var=False)` returnerer en t-statistik og en tosidet p-værdi. p-værdien er sandsynligheden for, **under antagelse af nulhypotesen og testens forudsætninger,**, at få et resultat, der er mindst lige så ekstremt som det observerede. Det er ikke sandsynligheden for, at nulhypotesen er sand. Vælg et signifikansniveau før testen, og rapportér forskellen i tommer såvel som p-værdien.

For eksempel giver vores sammenligning af højden på første og anden basemen følgende resultater: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Den lave p-værdi er evidens imod ens gennemsnitshøjder under testens forudsætninger. Første basemen i dette stikprøveudvalg er i gennemsnit omkring 2,64 tommer højere. Denne observationelle sammenligning fastslår ikke, at det at spille en bestemt position forårsager en højdeforskel.

Der er også andre typer hypoteser, vi måske vil teste, for eksempel:

* At vurdere, om observerede data er forenelige med en bestemt fordeling; at undlade at forkaste hypotesen beviser ikke, at fordelingen er korrekt.
* At teste et populationsgennemsnit i forhold til en bestemt værdi
* At sammenligne gennemsnit for flere stikprøver (f.eks. hvad forskellen er i lykkeniveauer blandt forskellige aldersgrupper)

## De store tals lov og den centrale grænseværdisætning

Den **centrale grænseværdisætning** forklarer, hvorfor normaltilnærmelser opstår for gennemsnit. For uafhængige, identisk fordelte observationer med endeligt gennemsnit &mu; og endelig positiv varians &sigma;<sup>2</sup>, nærmer det standardiserede stikprøvegennemsnit sig en normalfordeling, når N vokser. For tilstrækkeligt store N er stikprøvegennemsnittet `(X₁ + ... + Xₙ)/N` tilnærmelsesvis normalfordelt med gennemsnittet &mu; og variansen &sigma;<sup>2</sup>/N.

> Dette handler om fordelingen af gentagne stikprøvegennemsnit, ikke fordelingen af de oprindelige observationer. Det gælder ikke vilkårligt afhængige observationer eller fordelinger med uendelig varians uden yderligere betingelser.

De **store tals lov** er et særskilt resultat: under passende forudsætninger kommer stikprøvegennemsnittet vilkårligt tæt på &mu; i takt med at stikprøvestørrelsen vokser. Den lover ikke præcis lighed for en endelig stikprøve.

## Kovarians og korrelation

En af de ting, datavidenskab beskæftiger sig med, er at finde relationer mellem data. Vi siger, at to sekvenser **korrelerer** når de udviser lignende adfærd på samme tid, dvs. de enten stiger/eller falder samtidigt, eller den ene sekvens stiger, når den anden falder, og omvendt. Med andre ord ser der ud til at være en relation mellem de to sekvenser.

> Korrelation alene påviser ikke en årsagssammenhæng. Forvekslingsfaktorer, selektionseffekter og tilfældigheder kan skabe en sammenhæng. Afbild dataene, og undersøg, hvordan de blev indsamlet, før du fortolker en korrelation.

 Matematisk er det centrale begreb, der viser relationen mellem to stokastiske variable, **kovarians**, som beregnes således: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Vi beregner begge variables afvigelse fra deres middelværdier og multiplicerer derefter afvigelserne. Hvis begge variable afviger i samme retning, vil produktet altid være positivt, hvilket giver en positiv kovarians. Hvis variablerne afviger ude af takt (dvs. den ene ligger under gennemsnittet, når den anden ligger over gennemsnittet), får vi altid negative tal, som tilsammen giver en negativ kovarians. Hvis afvigelserne er uafhængige, vil summen være omtrent nul.

Kovarians afhænger af måleenhederne. Hvis vi dividerer med begge standardafvigelser, får vi **Pearsons korrelation**, mellem -1 og 1, når begge variable har en varians, der ikke er nul. Værdierne 1 og -1 angiver perfekte positive og negative lineære relationer; 0 betyder ingen lineær relation, **ikke uafhængighed**. For eksempel kan X og X² have en korrelation på nul for en symmetrisk fordeling af X, selvom de er afhængige.

**Eksempel**: Vi kan beregne korrelationen mellem baseballspillernes vægt og højde ud fra datasættet nævnt ovenfor:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Resultatet er en **korrelationsmatrix** som denne:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> I en korrelationsmatrix C er C<sub>ij</sub> korrelationen mellem variablerne S<sub>i</sub> og S<sub>j</sub>. Diagonalelementerne er 1, når variablen har en varians, der ikke er nul, og der er tilstrækkeligt med gyldige observationer. Konstante kolonner eller kolonner med for få observationer kan i stedet give udefinerede (`NaN`) værdier.

I vores tilfælde angiver værdien 0,53, at der er en vis korrelation mellem en persons vægt og højde. Vi kan også lave et spredningsdiagram med den ene værdi mod den anden for at se relationen visuelt:

![Sammenhæng mellem vægt og højde](../../../../translated_images/da/weight-height-relationship.3f06bde4ca2aba99.webp)

> Flere eksempler på korrelation og kovarians findes i den [tilhørende notebook](notebook.ipynb).

## Konklusion

I dette afsnit har vi lært:

* grundlæggende statistiske egenskaber ved data, såsom gennemsnit, varians, typetal og kvartiler
* forskellige fordelinger for stokastiske variable, herunder normalfordelingen
* hvordan man finder korrelation mellem forskellige egenskaber
* hvordan man bruger statistiske test til at vurdere evidens for hypoteser uden at hævde, at de er bevist
* hvordan man beregner konfidensintervaller for en stokastisk variabel ud fra en stikprøve

Dette er bestemt ikke en udtømmende liste over emner inden for sandsynlighedsregning og statistik, men den burde være nok til at give dig en god start på dette kursus.

## 🚀 Udfordring

Brug eksempelkoden i notebooken til at teste andre hypoteser: 

1. Første basemen er ældre end anden basemen
2. Første basemen er højere end tredje basemen
3. Shortstops er højere end anden basemen

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Gennemgang og selvstudium

Sandsynlighedsregning og statistik er så omfattende et emne, at det fortjener sit eget kursus. Hvis du er interesseret i at gå mere i dybden med teorien, kan du læse nogle af følgende bøger:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) fra New York University har nogle fremragende forelæsningsnoter [Sandsynlighedsregning og statistik for datavidenskab](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (tilgængelig online)
1. [Peter og Andrew Bruce. Praktisk statistik for dataforskere.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[eksempelkode i R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistik for datavidenskab](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[eksempelkode i R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Opgave

[Lille diabetesundersøgelse](assignment.md)

## Bidragydere

Denne lektion er skrevet med ♥️ af [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->