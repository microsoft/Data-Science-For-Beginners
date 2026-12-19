# En kort introduksjon til statistikk og sannsynlighet

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistikk og sannsynlighet – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Sannsynlighetsteori og statistikk er to nært beslektede områder innen matematikk som er svært relevante for datavitenskap. Det er mulig å arbeide med data uten inngående kjennskap til matematikk, men det er likevel best å kjenne til i det minste noen grunnleggende begreper. Her gir vi en kort introduksjon som hjelper deg med å komme i gang.

[![Introduksjonsvideo](../../../../translated_images/no/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Læringsmål og forkunnskaper

Bruk gjennomsnitt og diagrammer til å oppsummere data, tolk konfidensintervaller og p-verdier med omhu, og skill mellom lineær korrelasjon og årsakssammenheng. Det holder å kjenne til leksjon 03 og grunnleggende regning for å lese teksten. For å øve med Python følger du rotens [installasjonsveiledning](../../INSTALLATION.md) og kjører hovednotatboken fra denne katalogen (referanseoppgaven fra `solution`).

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Sannsynlighet og stokastiske variabler

**Sannsynlighet** er et tall mellom 0 og 1 som uttrykker hvor sannsynlig en **hendelse** er. Den defineres som antallet gunstige utfall (som fører til hendelsen), delt på det totale antallet utfall, gitt at alle utfall er like sannsynlige. Når vi for eksempel kaster en terning, er sannsynligheten for å få et partall 3/6 = 0.5.

Når vi snakker om hendelser, bruker vi **stokastiske variabler**. Den stokastiske variabelen som representerer tallet vi får når vi kaster en terning, kan for eksempel ha verdier fra 1 til 6. Mengden av tall fra 1 til 6 kalles **utfallsrom**. Vi kan snakke om sannsynligheten for at en stokastisk variabel får en bestemt verdi, for eksempel P(X=3)=1/6.

Den stokastiske variabelen i det forrige eksempelet kalles **diskret**, fordi den har et tellbart utfallsrom, det vil si at det finnes separate verdier som kan telles opp. I noen tilfeller er utfallsrommet et intervall av reelle tall eller hele mengden av reelle tall. Slike variabler kalles **kontinuerlige**. Et godt eksempel er tidspunktet bussen kommer.

## Sannsynlighetsfordeling

For diskrete stokastiske variabler er det enkelt å beskrive sannsynligheten for hver hendelse ved hjelp av en funksjon P(X). For hver verdi *s* fra utfallsrommet *S* gir den et tall fra 0 til 1, slik at summen av alle verdiene til P(X=s) for alle hendelser er 1.

Den mest kjente diskrete fordelingen er **uniform fordeling**, der utfallsrommet har N elementer, og hvert av dem har samme sannsynlighet, 1/N. 

Det er vanskeligere å beskrive sannsynlighetsfordelingen til en kontinuerlig variabel, der verdiene hentes fra et intervall [a,b], eller fra hele mengden av reelle tall &Ropf;. Tenk på tidspunktet bussen kommer. For hvert nøyaktig ankomsttidspunkt *t*, er sannsynligheten for at bussen kommer akkurat da, lik 0!

> Nå vet du at hendelser med sannsynlighet 0 inntreffer, og det skjer ganske ofte! I hvert fall hver gang bussen kommer!

Vi kan bare snakke om sannsynligheten for at en variabel faller innenfor et gitt verdiintervall, for eksempel P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). I dette tilfellet beskrives sannsynlighetsfordelingen av en **sannsynlighetstetthetsfunksjon** p(x), slik at

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/no/probability-density.a8aad29f17a14afb.webp)
  
En kontinuerlig analog til uniform fordeling kalles **kontinuerlig uniform fordeling**, og er definert på et begrenset intervall. Sannsynligheten for at verdien X faller innenfor et intervall med lengde l, er proporsjonal med l og øker opp til 1.

En annen viktig fordeling er **normalfordelingen**, som vi skal snakke mer inngående om nedenfor.

## Gjennomsnitt, varians og standardavvik

Anta at vi observerer n verdier av en stokastisk variabel X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Deres **gjennomsnitt** (eller **aritmetiske gjennomsnitt**) er (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Gjennomsnittet i populasjonen kalles også **forventningsverdien**, og betegnes **E**(X). Under passende forutsetninger om utvalget nærmer utvalgsgjennomsnittet seg denne forventningsverdien når utvalget vokser. Vi kommer tilbake til disse forutsetningene i loven om store tall.

> Det kan vises at forventningsverdien for enhver diskret fordeling med verdiene {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} og de tilhørende sannsynlighetene p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>er lik E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

For å finne ut hvor spredte verdiene er, kan vi beregne variansen &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, der &mu; er gjennomsnittet av sekvensen. Verdien &sigma; kalles **standardavvik**, og &sigma;<sup>2</sup> kalles **varians**.

Denne formelen beskriver variansen til de observerte verdiene (NumPys standardinnstilling). Når du anslår populasjonsvariansen ut fra et utvalg, bruker du utvalgsvariansen med nevneren `n - 1`; pandas `var()` og `std()` bruker denne konvensjonen som standard. Varians har kvadrerte enheter, mens standardavvik har de opprinnelige enhetene.

## Typetall, median og kvartiler

Noen ganger gir gjennomsnittet ikke et godt nok bilde av en «typisk» verdi: noen få ekstreme observasjoner kan påvirke det betydelig. En **median** er den midterste verdien etter sortering. Hvis antallet observasjoner er partall, beregner vi vanligvis gjennomsnittet av de to midterste verdiene. Minst halvparten av observasjonene er mindre enn eller lik medianen, og minst halvparten er større enn eller lik den, inkludert eventuelle like verdier.

For å forstå datafordelingen er det nyttig å snakke om **kvartiler**:

* Første kvartil, eller Q1, er en verdi slik at 25 % av dataene ligger under den
* Tredje kvartil, eller Q3, er en verdi som 75 % av dataene ligger under

Vi kan vise forholdet mellom medianen og kvartilene grafisk i et diagram som kalles et **boksplott**:

<img src="../../../../translated_images/no/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Her beregner vi også **interkvartilbredden** IQR=Q3-Q1, og de såkalte **utliggerne** – verdier som ligger utenfor grensene [Q1-1.5*IQR,Q3+1.5*IQR].

Typetallet **er den verdien som forekommer oftest, og er nyttig for kategoriske data som favorittfarger. Hvis rødt kodes som 1 og blått som 2, beskriver ikke gjennomsnittet av disse kodene noen meningsfull favorittfarge; kodene er vilkårlige etiketter. Typetallet er den mest populære fargen. Hvis to eller flere farger har samme høyeste antall, finnes det flere typetall.** er den verdien som forekommer oftest, og er nyttig for kategoriske data som favorittfarger. Hvis rødt kodes som 1 og blått som 2, beskriver ikke gjennomsnittet av disse kodene noen meningsfull favorittfarge; kodene er vilkårlige etiketter. Typetallet er den mest populære fargen. Hvis to eller flere farger har samme høyeste antall, finnes det flere typetall.

## Data fra virkeligheten

Når vi analyserer data fra virkeligheten, er de ofte ikke stokastiske variabler i egentlig forstand, siden vi ikke utfører eksperimenter med ukjent resultat. Tenk for eksempel på et lag med baseballspillere og kroppsmålene deres, som høyde, vekt og alder. Tallene er ikke helt tilfeldige, men vi kan likevel bruke de samme matematiske begrepene. En sekvens av personers vekter kan for eksempel betraktes som en sekvens av verdier fra en stokastisk variabel. Nedenfor vises vektene til faktiske baseballspillere fra [Major League Baseball](http://mlb.mlb.com/index.jsp), hentet fra [dette datasettet](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (for enkelhets skyld vises bare de første 20 verdiene):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Merk**: Du finner et eksempel på hvordan du arbeider med dette datasettet i den [tilhørende notatboken](notebook.ipynb). Det finnes også flere oppgaver gjennom denne leksjonen, og du kan løse dem ved å legge til kode i den notatboken. Hvis du er usikker på hvordan du skal arbeide med data, trenger du ikke bekymre deg – senere kommer vi tilbake til hvordan vi arbeider med data ved hjelp av Python. Hvis du ikke vet hvordan du kjører kode i Jupyter Notebook, kan du lese [denne artikkelen](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Her er boksplottet som viser gjennomsnitt, median og kvartiler for dataene våre:

![Boksplott for vekt](../../../../translated_images/no/weight-boxplot.1dbab1c03af26f8a.webp)

Siden dataene våre inneholder informasjon om ulike spiller **posisjoner**, kan vi også lage et boksplott for hver posisjon. Det gir oss en idé om hvordan parameterverdiene varierer mellom posisjonene. Denne gangen ser vi på høyde:

![Boksplott etter posisjon](../../../../translated_images/no/boxplot_byrole.036b27a1c3f52d42.webp)

Diagrammet tyder på at førstebasemennene i dette utvalget i gjennomsnitt er høyere enn andrebasemennene. Senere skal vi undersøke forskjellen mer formelt, samtidig som vi gjør rede for forutsetningene og begrensningene ved sammenligningen.

> En sannsynlighetsmodell kan hjelpe oss med å resonnere om observasjoner, men vi må ta hensyn til hvordan dataene ble samlet inn. Registreringene kan være avhengige av hverandre eller ikke være representative. Det at vi bruker en statistisk metode, gjør ikke i seg selv en prediksjon pålitelig.

For å se hvordan dataene våre er fordelt, kan vi lage et diagram som kalles et **histogram**. X-aksen viser ulike vektintervaller (såkalte **klasser**), og den vertikale aksen viser hvor mange ganger utvalget av den stokastiske variabelen vår falt innenfor et gitt intervall. 

![Histogram over data fra virkeligheten](../../../../translated_images/no/weight-histogram.bfd00caf7fc30b14.webp)

Av dette histogrammet ser du at alle verdiene ligger rundt en viss gjennomsnittsvekt, og jo lenger vi kommer fra denne vekten, desto sjeldnere forekommer vekter med den verdien. Det er svært usannsynlig at en baseballspiller veier svært mye mer eller mindre enn gjennomsnittsvekten. Variansen i vektene viser hvor mye vektene sannsynligvis avviker fra gjennomsnittet.

> En annen populasjon, for eksempel universitetsstudenter, kan ha et annet gjennomsnitt, en annen varians **og en annen form**. En modell som er trent på baseballspillere, passer ikke automatisk for denne populasjonen. Dette er én grunn til å undersøke hvem som er representert i et datasett.
>
## Normalfordeling

Fordelingen av vektene vi har sett ovenfor, er svært typisk, og mange målinger fra virkeligheten følger samme type fordeling, men med et annet gjennomsnitt og en annen varians. Denne fordelingen kalles **normalfordeling**, og spiller en svært viktig rolle i statistikken.

Normalfordelingen er en nyttig tilnærming for enkelte målinger, ikke en regel om at alle målinger følger den. Etter at vi har undersøkt om tilnærmingen passer, kan vi simulere vekter ved hjelp av det observerte gjennomsnittet og standardavviket:

```python
samples = np.random.normal(mean,std,1000)
``` 

Hvis vi tegner et histogram over de genererte utvalgene, får vi et bilde som ligner svært på det som vises ovenfor. Hvis vi øker antallet utvalg og antallet klasser, kan vi lage et bilde av en normalfordeling som ligger nærmere idealet:

![Normalfordeling med gjennomsnitt=0 og standardavvik=1](../../../../translated_images/no/normal-histogram.dfae0d67c202137d.webp)

*Normalfordeling med gjennomsnitt=0 og standardavvik=1*

## Konfidensintervaller

Når vi snakker om vektene til baseballspillere, antar vi at det finnes en bestemt **stokastisk variabel W** som svarer til den ideelle sannsynlighetsfordelingen for vektene til alle baseballspillere (såkalte **populasjonen**). Vektsekvensen vår svarer til en delmengde av alle baseballspillere, som vi kaller et **utvalg**. Et interessant spørsmål er om vi kan kjenne fordelingsparametrene til W, det vil si populasjonens gjennomsnitt og varians.

Det enkleste svaret er å beregne gjennomsnittet og variansen for utvalget vårt. Det kan imidlertid hende at det tilfeldige utvalget ikke representerer hele populasjonen godt nok. Derfor er det nyttig å snakke om et **konfidensintervall**.

> Et **95 % konfidensintervall** lages ved hjelp av en framgangsmåte som, under forutsetningene sine, vil inneholde det faste populasjonsgjennomsnittet i omtrent 95 % av gjentatte, uavhengige utvalg. Det betyr ikke at 95 % av spillerne ligger innenfor intervallet, eller at et allerede beregnet intervall har 95 % sannsynlighet for å inneholde gjennomsnittet.

Fra ett utvalg til et annet varierer utvalgsgjennomsnittet og intervallgrensene, mens populasjonsgjennomsnittet &mu; ikke gjør det. Vi trenger en representativ utvalgsprosess og passende forutsetninger om uavhengighet. Et smalt intervall kan ikke rette opp et skjevt utvalg.

Notatboken bruker et **t-intervall fra Student**. For uavhengige, normalfordelte observasjoner følger det standardiserte utvalgsgjennomsnittet, beregnet med det estimerte standardavviket, en t-fordeling fra Student. For andre populasjoner kan dette være en tilnærming; undersøk utvalgsstørrelse, skjevhet og avhengighet.

> **Interessant fakta**: Studentfordelingen er oppkalt etter matematikeren William Sealy Gosset, som publiserte artikkelen sin under pseudonymet «Student». Han arbeidet ved Guinness-bryggeriet, og ifølge én versjon ønsket ikke arbeidsgiveren at allmennheten skulle vite at de brukte statistiske tester for å fastslå kvaliteten på råvarene.

For konfidensnivået p, ta den positive `(1+p)/2` kvantilen A i Students t-fordeling med `n-1` frihetsgrader. Intervallet er X&pm;A*D/&radic;n, der X er utvalgsgjennomsnittet og D er standardavviket i utvalget.

> **Merk**: Vi utelater også omtalen av et viktig begrep [frihetsgrader](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), som er viktig i forbindelse med Student-fordelingen. Du kan lese mer om dette begrepet i mer omfattende statistikkbøker.

Et eksempel på beregning av konfidensintervall for vekt og høyde er gitt i [tilhørende notatbøker](notebook.ipynb).

| p | Gjennomsnittsvekt |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Vekter er oppgitt i pund og høyder i tommer. Den medfølgende TSV-filen lagrer **høyde før vekt**. Vi utelater den ene manglende vekten i stedet for å finne på en verdi ut fra den foregående spilleren; 1 033 observerte vekter inngår i disse intervallene.

Merk at jo høyere konfidenssannsynligheten er, desto bredere er konfidensintervallet. 

## Hypotesetesting 

I datasettet vårt med baseballspillere finnes det ulike spillerroller, som kan oppsummeres nedenfor (se på [tilhørende notatbok](notebook.ipynb) for å se hvordan denne tabellen kan beregnes):

| Rolle | Høyde | Vekt | Antall |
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

Vi kan se at gjennomsnittshøyden til første basemen er større enn gjennomsnittshøyden til andre basemen. Derfor kan vi bli fristet til å konkludere med at **første basemen er høyere enn andre basemen**.

> Denne påstanden kalles **en hypotese**, fordi vi ikke vet om dette faktisk stemmer eller ikke.

Det er imidlertid ikke alltid opplagt om vi kan trekke denne konklusjonen. Av diskusjonen ovenfor vet vi at hvert gjennomsnitt har et tilhørende konfidensintervall, så denne forskjellen kan skyldes en statistisk feil. Vi trenger en mer formell metode for å teste hypotesen vår.

La oss beregne konfidensintervaller separat for høyden til første og andre basemen:

| Konfidensnivå | Første basemen | Andre basemen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Intervallene som vises, overlapper ikke, noe som tyder på en forskjell. Å sammenligne separate intervaller er ikke det samme som å teste en forskjell, og ingen av metodene beviser en påstand om hver enkelt spiller eller hele populasjonen.

Mer formelt er problemet vi prøver å løse, å finne ut om **to sannsynlighetsfordelinger er like**, eller i det minste har de samme parametrene. Hvilke tester vi må bruke, avhenger av fordelingen. Hvis vi vet at fordelingene våre er normalfordelte, kan vi bruke **[Students t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Her bruker vi **Welchs t-test for to utvalg**, som ikke forutsetter like populasjonsvarianser. Nullhypotesen er at de to populasjonenes gjennomsnittshøyder er like. t-statistikken uttrykker den observerte forskjellen mellom gjennomsnittene i forhold til det estimerte standardavviket til differansen.

SciPys `ttest_ind(..., equal_var=False)` returnerer en t-statistikk og en tosidig p-verdi. p-verdien er sannsynligheten, **forutsatt at nullhypotesen og testforutsetningene gjelder,**, for å få et resultat som er minst like ekstremt som det observerte. Den er ikke sannsynligheten for at nullhypotesen er sann. Velg et signifikansnivå før du tester, og rapporter forskjellen i tommer sammen med p-verdien.

For eksempel gir sammenligningen vår av høyden til første og andre basemen følgende resultater: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Den lave p-verdien er evidens mot like gjennomsnittshøyder gitt testforutsetningene. Første basemen i dette utvalget er i gjennomsnitt omtrent 2,64 tommer høyere. Denne observasjonelle sammenligningen viser ikke at det å spille en bestemt posisjon fører til en høydeforskjell.

Det finnes også flere andre typer hypoteser vi kan ønske å teste, for eksempel:

* Vurdere om observerte data er forenlige med en spesifisert fordeling; å ikke forkaste hypotesen beviser ikke at fordelingen gjelder.
* Teste en populasjonsmiddelverdi mot en spesifisert verdi
* Sammenligne gjennomsnittet i flere utvalg (f.eks. hva er forskjellen i lykkenivå mellom ulike aldersgrupper)

## Loven om store tall og sentralgrenseteoremet

Det **sentralgrenseteoremet** forklarer hvorfor normaltilnærminger oppstår for gjennomsnitt. For uavhengige, identisk fordelte observasjoner med endelig middelverdi &mu; og endelig positiv varians &sigma;<sup>2</sup>, nærmer det standardiserte utvalgsgjennomsnittet seg en normalfordeling når N øker. For tilstrekkelig stor N er utvalgsgjennomsnittet `(X₁ + ... + Xₙ)/N` tilnærmet normalfordelt med middelverdi &mu; og varians &sigma;<sup>2</sup>/N.

> Dette gjelder fordelingen av gjentatte utvalgsgjennomsnitt, ikke fordelingen til de opprinnelige observasjonene. Det gjelder ikke for vilkårlig avhengige observasjoner eller fordelinger med uendelig varians uten ytterligere forutsetninger.

Loven om **store tall** er et annet resultat: under passende forutsetninger kommer utvalgsgjennomsnittet vilkårlig nær &mu; når utvalgsstørrelsen øker. Den lover ikke eksakt likhet i et endelig utvalg.

## Kovarians og korrelasjon

Noe av det datavitenskap handler om, er å finne sammenhenger mellom data. Vi sier at to sekvenser **korrelerer** når de viser lignende atferd samtidig, dvs. at de enten stiger/faller samtidig, eller at den ene sekvensen stiger når den andre faller, og omvendt. Med andre ord ser det ut til å være en sammenheng mellom to sekvenser.

> Korrelasjon alene viser ikke at det finnes en årsakssammenheng. Forvekslingsfaktorer, seleksjonseffekter og tilfeldigheter kan føre til en sammenheng. Plott dataene og undersøk hvordan de ble samlet inn før du tolker en korrelasjon.

 Matematisk sett er hovedbegrepet som viser sammenhengen mellom to stokastiske variabler **kovarians**, som beregnes slik: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Vi beregner avviket til begge variablene fra middelverdiene deres, og multipliserer deretter disse avvikene. Hvis begge variablene avviker i samme retning, vil produktet alltid være positivt, og summen av produktene gir positiv kovarians. Hvis variablene avviker i motsatt retning (dvs. at den ene ligger under gjennomsnittet når den andre ligger over gjennomsnittet), får vi alltid negative tall, som gir negativ kovarians når de summeres. Hvis avvikene ikke er avhengige, vil summen være omtrent null.

Kovarians avhenger av måleenhetene. Når vi deler på begge standardavvikene, får vi **Pearson-korrelasjonen**, mellom -1 og 1 når begge variablene har varians ulik null. Verdiene 1 og -1 angir perfekte positive og negative lineære sammenhenger; 0 betyr ingen lineær sammenheng, **ikke uavhengighet**. For eksempel kan X og X² ha null korrelasjon for en symmetrisk fordeling av X, samtidig som de er avhengige.

**Eksempel**: Vi kan beregne korrelasjonen mellom vekten og høyden til baseballspillere fra datasettet nevnt ovenfor:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Resultatet blir **en korrelasjonsmatrise** som denne:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> I en korrelasjonsmatrise C er C<sub>ij</sub> korrelasjonen mellom variablene S<sub>i</sub> og S<sub>j</sub>. Diagonalelementene er 1 når variabelen har varians ulik null og nok gyldige observasjoner. Konstante kolonner eller kolonner med for få observasjoner kan i stedet gi udefinerte (`NaN`) verdier.

I vårt tilfelle viser verdien 0,53 at det er en viss korrelasjon mellom vekten og høyden til en person. Vi kan også lage et spredningsplott av den ene verdien mot den andre for å se sammenhengen visuelt:

![Sammenhengen mellom vekt og høyde](../../../../translated_images/no/weight-height-relationship.3f06bde4ca2aba99.webp)

> Flere eksempler på korrelasjon og kovarians finnes i [tilhørende notatbok](notebook.ipynb).

## Konklusjon

I denne delen har vi lært om:

* grunnleggende statistiske egenskaper ved data, som gjennomsnitt, varians, typetall og kvartiler
* ulike fordelinger for stokastiske variabler, inkludert normalfordelingen
* hvordan finne korrelasjon mellom ulike egenskaper
* hvordan bruke statistiske tester til å vurdere evidens for hypoteser uten å hevde at de er bevist
* hvordan beregne konfidensintervaller for en stokastisk variabel ut fra et datautvalg

Dette er definitivt ikke en uttømmende liste over emner innen sannsynlighet og statistikk, men den bør gi deg en god start på dette kurset.

## 🚀 Utfordring

Bruk eksempelkoden i notatboken til å teste andre hypoteser om at: 

1. Første basemen er eldre enn andre basemen
2. Første basemen er høyere enn tredje basemen
3. Shortstops er høyere enn andre basemen

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Repetisjon og selvstudium

Sannsynlighet og statistikk er et så bredt fagfelt at det fortjener et eget kurs. Hvis du vil gå dypere inn i teorien, kan du fortsette med å lese noen av følgende bøker:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) fra New York University har gode forelesningsnotater [Sannsynlighet og statistikk for datavitenskap](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (tilgjengelig på nettet)
1. [Peter og Andrew Bruce. Praktisk statistikk for dataforskere.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[eksempelkode i R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistikk for datavitenskap](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[eksempelkode i R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Oppgave

[Liten diabetesstudie](assignment.md)

## Bidragsytere

Denne leksjonen er skrevet med ♥️ av [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->