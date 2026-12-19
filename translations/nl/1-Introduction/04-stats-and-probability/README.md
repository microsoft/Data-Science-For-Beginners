# Een korte introductie tot statistiek en kansrekening

|![ Schetsnotitie door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistiek en kansrekening - _Schetsnotitie door [@nitya](https://twitter.com/nitya)_ |

Statistiek en kansrekening zijn twee nauw verwante deelgebieden van de wiskunde die zeer relevant zijn voor datawetenschap. Je kunt met gegevens werken zonder diepgaande wiskundige kennis, maar het is toch beter om op zijn minst enkele basisconcepten te kennen. Hier geven we een korte introductie die je op weg helpt.

[![Introductievideo](../../../../translated_images/nl/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Leerdoelen en voorkennis

Gebruik gemiddelden en grafieken om gegevens samen te vatten, interpreteer betrouwbaarheidsintervallen en p-waarden zorgvuldig en maak onderscheid tussen lineaire correlatie en causaliteit. Kennis van les 03 en basisrekenvaardigheden volstaan om de tekst te lezen. Volg voor Python-oefeningen de hoofd- [installatiehandleiding](../../INSTALLATION.md) en voer het hoofdnotebook vanuit deze map uit (de referentieopdracht van `solution`).

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Kansrekening en toevalsvariabelen

**Kans** is een getal tussen 0 en 1 dat aangeeft hoe waarschijnlijk een **gebeurtenis** is. Deze wordt gedefinieerd als het aantal gunstige uitkomsten (die tot de gebeurtenis leiden), gedeeld door het totale aantal uitkomsten, als alle uitkomsten even waarschijnlijk zijn. Als we bijvoorbeeld met een dobbelsteen gooien, is de kans op een even getal 3/6 = 0.5.

Als we het over gebeurtenissen hebben, gebruiken we **toevalsvariabelen**. De toevalsvariabele die het resultaat van een worp met een dobbelsteen weergeeft, kan bijvoorbeeld waarden van 1 tot en met 6 aannemen. De verzameling getallen van 1 tot en met 6 wordt de **uitkomstenruimte**. We kunnen het hebben over de kans dat een toevalsvariabele een bepaalde waarde aanneemt, bijvoorbeeld P(X=3)=1/6.

De toevalsvariabele uit het vorige voorbeeld heet **discreet**, omdat deze een telbare uitkomstenruimte heeft, dat wil zeggen dat er afzonderlijke waarden zijn die kunnen worden opgesomd. Soms bestaat de uitkomstenruimte uit een bereik van reële getallen, of uit de volledige verzameling reële getallen. Zulke variabelen heten **continu**. Een goed voorbeeld is het tijdstip waarop de bus aankomt.

## Kansverdeling

Bij discrete toevalsvariabelen is het eenvoudig om de kans op elke gebeurtenis te beschrijven met een functie P(X). Voor elke waarde *s* uit de uitkomstenruimte *S* geeft deze een getal tussen 0 en 1, zodat de som van alle waarden van P(X=s) voor alle gebeurtenissen gelijk is aan 1.

De bekendste discrete verdeling is de **uniforme verdeling**, met een uitkomstenruimte van N elementen, die elk een gelijke kans van 1/N hebben. 

Het is moeilijker om de kansverdeling van een continue variabele te beschrijven, waarvan de waarden afkomstig zijn uit een interval [a,b], of uit de volledige verzameling reële getallen &Ropf;. Neem het tijdstip waarop de bus aankomt. Voor elk exact aankomsttijdstip *t*, is de kans dat de bus precies op dat tijdstip aankomt gelijk aan 0!

> Nu weet je dat gebeurtenissen met kans 0 toch plaatsvinden, en zelfs heel vaak! in elk geval telkens wanneer de bus aankomt!

We kunnen alleen spreken over de kans dat een variabele binnen een bepaald waardeninterval valt, bijvoorbeeld P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). In dit geval wordt de kansverdeling beschreven door een **kansdichtheidsfunctie** p(x), zodat

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/nl/probability-density.a8aad29f17a14afb.webp)
  
Een continu equivalent van de uniforme verdeling heet de **continue uniforme verdeling**, die gedefinieerd is op een eindig interval. De kans dat de waarde X in een interval met lengte l valt, is evenredig met l en loopt op tot 1.

Een andere belangrijke verdeling is de **normale verdeling**, waar we hieronder uitgebreider op ingaan.

## Gemiddelde, variantie en standaardafwijking

Stel dat we n waarden van een toevalsvariabele X waarnemen: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Hun **gemiddelde** (of **rekenkundig gemiddelde**) is (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Het populatiegemiddelde wordt ook de **verwachtingswaarde**, genoemd en aangeduid met **E**(X). Onder geschikte aannames over de steekproef nadert het steekproefgemiddelde deze verwachtingswaarde naarmate de steekproef groter wordt; op die aannames komen we terug bij de wet van de grote aantallen.

> We kunnen aantonen dat voor elke discrete verdeling met waarden {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} en bijbehorende kansen p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>de verwachtingswaarde gelijk is aan E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Om te bepalen hoe verspreid de waarden zijn, kunnen we de variantie berekenen &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, waarbij &mu; het gemiddelde van de reeks is. De waarde &sigma; heet **standaardafwijking**, en &sigma;<sup>2</sup> heet **variantie**.

Die formule beschrijft de variantie van de waargenomen waarden (de standaardinstelling van NumPy). Gebruik bij het schatten van de populatievariantie op basis van een steekproef de steekproefvariantie met als noemer `n - 1`; pandas `var()` en `std()` gebruiken deze conventie standaard. Variantie heeft gekwadrateerde eenheden; standaardafwijking heeft de oorspronkelijke eenheden.

## Modus, mediaan en kwartielen

Soms geeft het gemiddelde geen goede weergave van een 'typische' waarde: enkele extreme waarnemingen kunnen het aanzienlijk beïnvloeden. De **mediaan** is de middelste waarde nadat de gegevens zijn gesorteerd; bij een even aantal waarnemingen nemen we meestal het gemiddelde van de twee middelste waarden. Ten minste de helft van de waarnemingen is kleiner dan of gelijk aan de mediaan en ten minste de helft is groter dan of gelijk aan de mediaan, inclusief gelijke waarden.

Om de verdeling van gegevens beter te begrijpen, is het handig om over **kwartielen**:

* Het eerste kwartiel, of Q1, is een waarde waar 25% van de gegevens onder valt
* Het derde kwartiel, of Q3, is een waarde waar 75% van de gegevens onder valt

We kunnen de relatie tussen mediaan en kwartielen grafisch weergeven in een diagram dat een **boxplot**:

<img src="../../../../translated_images/nl/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Hier berekenen we ook de **interkwartielafstand** IQR=Q3-Q1, en de zogenaamde **uitschieters** - waarden die buiten de grenzen liggen [Q1-1.5*IQR,Q3+1.5*IQR].

De **modus** is de meest voorkomende waarde en is nuttig voor categorische gegevens, zoals favoriete kleuren. Als rood de code 1 krijgt en blauw de code 2, geeft het gemiddelde van die codes geen betekenisvolle favoriete kleur weer; de codes zijn willekeurige labels. De modus is de populairste kleur. Als twee of meer kleuren even vaak voorkomen, zijn er meerdere modi.

## Gegevens uit de echte wereld

Wanneer we gegevens uit de echte wereld analyseren, zijn dit vaak niet zonder meer toevalsvariabelen, in die zin dat we geen experimenten uitvoeren met een onbekende uitkomst. Neem bijvoorbeeld een honkbalteam en de lichaamsgegevens van de spelers, zoals lengte, gewicht en leeftijd. Die getallen zijn niet precies willekeurig, maar we kunnen nog steeds dezelfde wiskundige concepten toepassen. Zo kunnen we een reeks gewichten van mensen beschouwen als een reeks waarden die afkomstig zijn van een toevalsvariabele. Hieronder staat de reeks gewichten van echte honkbalspelers uit [Major League Baseball](http://mlb.mlb.com/index.jsp), afkomstig uit [deze dataset](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (voor het gemak zijn alleen de eerste 20 waarden weergegeven):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Opmerking**: Bekijk voor een voorbeeld van het werken met deze dataset het [bijbehorende notebook](notebook.ipynb). Verder zijn er in deze les verschillende opdrachten die je kunt maken door wat code aan dat notebook toe te voegen. Maak je geen zorgen als je niet zeker weet hoe je met gegevens moet werken: later komen we terug op het werken met gegevens in Python. Bekijk dit artikel als je niet weet hoe je code in Jupyter Notebook uitvoert [dit artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Hier is de boxplot met het gemiddelde, de mediaan en de kwartielen van onze gegevens:

![Boxplot van gewicht](../../../../translated_images/nl/weight-boxplot.1dbab1c03af26f8a.webp)

Omdat onze gegevens informatie bevatten over de verschillende **posities**, van spelers, kunnen we ook per positie een boxplot maken. Zo krijgen we een idee van hoe de waarden van de kenmerken per positie verschillen. Deze keer bekijken we de lengte:

![Boxplot per positie](../../../../translated_images/nl/boxplot_byrole.036b27a1c3f52d42.webp)

Dit diagram suggereert dat de eerste honkmannen in deze steekproef gemiddeld langer zijn dan de tweede honkmannen. Later toetsen we het verschil formeler, waarbij we de aannames en beperkingen van die vergelijking benoemen.

> Een kansmodel kan ons helpen waarnemingen te begrijpen, maar we moeten nagaan hoe de gegevens zijn verzameld. Waarnemingen kunnen afhankelijk of niet-representatief zijn. Het toepassen van een statistische methode maakt een voorspelling op zichzelf niet betrouwbaar.

Om te zien hoe onze gegevens verdeeld zijn, kunnen we een grafiek maken die een **histogram**. De x-as bevat verschillende gewichtsintervallen (de zogenaamde **klassen**), en de verticale as geeft aan hoe vaak onze steekproef van de toevalsvariabele binnen een bepaald interval viel. 

![Histogram van gegevens uit de echte wereld](../../../../translated_images/nl/weight-histogram.bfd00caf7fc30b14.webp)

In dit histogram zie je dat alle waarden rond een bepaald gemiddeld gewicht liggen en dat we steeds minder gewichten van die waarde tegenkomen naarmate we verder van dat gewicht af gaan. Met andere woorden: het is zeer onwaarschijnlijk dat het gewicht van een honkbalspeler sterk afwijkt van het gemiddelde gewicht. De variantie van de gewichten geeft aan in hoeverre de gewichten waarschijnlijk van het gemiddelde afwijken.

> Een andere populatie, zoals universiteitsstudenten, kan een ander gemiddelde, een andere variantie **en een andere vorm hebben**. Een model dat is getraind op honkbalspelers is niet automatisch geschikt voor die populatie. Dit is een van de redenen om te onderzoeken wie in een dataset vertegenwoordigd is.
>
## Normale verdeling

De verdeling van de gewichten die we hierboven hebben gezien is heel gebruikelijk, en veel metingen uit de echte wereld volgen hetzelfde type verdeling, maar met een ander gemiddelde en een andere variantie. Deze verdeling heet de **normale verdeling**, en speelt een zeer belangrijke rol in de statistiek.

De normale verdeling is een bruikbare benadering voor sommige metingen, maar niet een regel die voor alle metingen geldt. Nadat we hebben gecontroleerd of die benadering geschikt is, kunnen we gewichten simuleren met behulp van het waargenomen gemiddelde en de standaardafwijking:

```python
samples = np.random.normal(mean,std,1000)
``` 

Als we het histogram van de gegenereerde steekproeven tekenen, zien we een afbeelding die sterk lijkt op de afbeelding hierboven. Als we het aantal steekproeven en het aantal klassen vergroten, kunnen we een afbeelding maken van een normale verdeling die dichter bij de ideale vorm ligt:

![Normale verdeling met gemiddelde=0 en standaardafwijking=1](../../../../translated_images/nl/normal-histogram.dfae0d67c202137d.webp)

*Normale verdeling met gemiddelde=0 en standaardafwijking=1*

## Betrouwbaarheidsintervallen

Als we het over de gewichten van honkbalspelers hebben, gaan we ervan uit dat er een bepaalde **toevalsvariabele W** is die overeenkomt met de ideale kansverdeling van de gewichten van alle honkbalspelers (de zogenaamde **populatie**). Onze reeks gewichten hoort bij een deel van alle honkbalspelers, dat we de **steekproef**. noemen. Een interessante vraag is: kunnen we de parameters van de verdeling van W kennen, oftewel het gemiddelde en de variantie van de populatie?

Het eenvoudigste antwoord is om het gemiddelde en de variantie van onze steekproef te berekenen. Het kan echter gebeuren dat onze willekeurige steekproef de volledige populatie niet nauwkeurig vertegenwoordigt. Daarom is het zinvol om te spreken over een **betrouwbaarheidsinterval**.

> Een **95%-betrouwbaarheidsinterval** wordt verkregen met een procedure die, onder de bijbehorende aannames, in ongeveer 95% van herhaalde onafhankelijke steekproeven het vaste populatiegemiddelde omvat. Dit betekent niet dat 95% van de spelers binnen het interval valt, noch dat een al berekend interval 95% kans heeft om het gemiddelde te bevatten.

Bij herhaalde steekproeven variëren het steekproefgemiddelde en de intervalgrenzen; het populatiegemiddelde &mu; niet. We hebben een representatieve steekproefmethode en geschikte aannames over onafhankelijkheid nodig. Een smal interval kan een vertekende steekproef niet corrigeren.

Het notebook gebruikt een **t-interval van Student**. Bij onafhankelijke, normaal verdeelde waarnemingen volgt het gestandaardiseerde steekproefgemiddelde, berekend met de geschatte standaardafwijking, een t-verdeling van Student. Voor andere populaties kan dit een benadering zijn; let op de steekproefomvang, scheefheid en afhankelijkheid.

> **Interessant weetje**: De Student-verdeling is genoemd naar de wiskundige William Sealy Gosset, die zijn artikel publiceerde onder het pseudoniem 'Student'. Hij werkte bij de Guinness-brouwerij en volgens een van de verhalen wilde zijn werkgever niet dat het grote publiek wist dat ze statistische toetsen gebruikten om de kwaliteit van grondstoffen te bepalen.

Neem voor een betrouwbaarheidsniveau p het positieve `(1+p)/2` kwantiel A van de Student-t-verdeling met `n-1` vrijheidsgraden. Het interval is X&pm;A*D/&radic;n, waarbij X het steekproefgemiddelde is en D de standaarddeviatie van de steekproef.

> **Opmerking**: We laten ook de bespreking van een belangrijk begrip achterwege: [vrijheidsgraden](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), die belangrijk zijn in verband met de Student-verdeling. Raadpleeg uitgebreidere statistiekboeken om dit begrip beter te begrijpen.

Een voorbeeld van het berekenen van betrouwbaarheidsintervallen voor gewichten en lengtes staat in de [bijbehorende notebooks](notebook.ipynb).

| p | Gemiddeld gewicht |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Gewichten zijn uitgedrukt in ponden en lengtes in inches. Het meegeleverde TSV-bestand slaat **eerst de lengte en dan het gewicht op**. We laten het ene ontbrekende gewicht buiten beschouwing in plaats van een waarde af te leiden van de voorgaande speler; 1.033 waargenomen gewichten worden meegenomen in deze intervallen.

Merk op dat het betrouwbaarheidsinterval breder wordt naarmate het betrouwbaarheidsniveau hoger is. 

## Hypothesetoetsing 

In onze dataset met honkbalspelers zijn er verschillende spelersposities, die hieronder worden samengevat (bekijk het [bijbehorende notebook](notebook.ipynb) om te zien hoe deze tabel kan worden berekend):

| Positie | Lengte | Gewicht | Aantal |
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

We kunnen zien dat de gemiddelde lengte van eerste honkmannen groter is dan die van tweede honkmannen. Daarom zouden we geneigd kunnen zijn te concluderen dat **eerste honkmannen langer zijn dan tweede honkmannen**.

> Deze uitspraak wordt **een hypothese**, genoemd, omdat we niet weten of dit daadwerkelijk waar is.

Het is echter niet altijd duidelijk of we deze conclusie kunnen trekken. Uit de bovenstaande bespreking weten we dat bij elk gemiddelde een betrouwbaarheidsinterval hoort, en dat dit verschil dus op een statistische fout kan berusten. We hebben een formelere manier nodig om onze hypothese te toetsen.

Laten we afzonderlijk betrouwbaarheidsintervallen berekenen voor de lengtes van eerste en tweede honkmannen:

| Betrouwbaarheid | Eerste honkmannen | Tweede honkmannen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

De weergegeven intervallen overlappen niet, wat op een verschil wijst. Afzonderlijke intervallen vergelijken is niet hetzelfde als een verschil toetsen, en geen van beide methoden bewijst een bewering over alle spelers of de volledige populatie.

Formeler geformuleerd willen we nagaan of **twee kansverdelingen hetzelfde zijn**, of op zijn minst dezelfde parameters hebben. Afhankelijk van de verdeling moeten we hiervoor verschillende toetsen gebruiken. Als we weten dat onze verdelingen normaal zijn, kunnen we de **[Student-t-toets](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Hier gebruiken we de **Welch-toets voor twee steekproeven**, die niet veronderstelt dat de populatievarianties gelijk zijn. De nulhypothese is dat de gemiddelde lengtes van de twee populaties gelijk zijn. De t-statistiek drukt het waargenomen verschil tussen de gemiddelden uit ten opzichte van de geschatte standaardfout.

De functie van SciPy `ttest_ind(..., equal_var=False)` retourneert een t-statistiek en een tweezijdige p-waarde. De p-waarde is de kans op een resultaat dat minstens zo extreem is als het waargenomene, **als de nulhypothese en de aannames van de toets gelden**, . Het is niet de kans dat de nulhypothese waar is. Kies vóór het toetsen een significantieniveau en rapporteer naast de p-waarde ook het verschil in inches.

Onze vergelijking van de lengtes van eerste en tweede honkmannen levert bijvoorbeeld de volgende resultaten op: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

De kleine p-waarde vormt, onder de aannames van de toets, bewijs tegen gelijke gemiddelde lengtes. De eerste honkmannen in deze steekproef zijn gemiddeld ongeveer 2,64 inches langer. Deze observationele vergelijking toont niet aan dat het spelen op een bepaalde positie een lengteverschil veroorzaakt.

Er zijn ook verschillende andere hypothesen die we zouden kunnen willen toetsen, bijvoorbeeld:

* Beoordelen of waargenomen gegevens verenigbaar zijn met een bepaalde verdeling; het niet verwerpen van de hypothese bewijst niet dat die verdeling geldt.
* Een populatiegemiddelde toetsen aan een opgegeven waarde
* De gemiddelden van een aantal steekproeven vergelijken (bijvoorbeeld: wat is het verschil in geluksniveau tussen verschillende leeftijdsgroepen?)

## Wet van de grote aantallen en centrale limietstelling

De **centrale limietstelling** verklaart waarom bij benaderingen voor gemiddelden de normale verdeling voorkomt. Voor onafhankelijke, identiek verdeelde waarnemingen met een eindig gemiddelde &mu; en een eindige positieve variantie &sigma;<sup>2</sup>, nadert de gestandaardiseerde steekproefgemiddelde een normale verdeling naarmate N groter wordt. Bij een voldoende grote N `(X₁ + ... + Xₙ)/N` is het steekproefgemiddelde bij benadering normaal verdeeld met gemiddelde &mu; en variantie &sigma;<sup>2</sup>/N.

> Dit betreft de verdeling van herhaalde steekproefgemiddelden, niet de verdeling van de oorspronkelijke waarnemingen. Zonder aanvullende voorwaarden geldt dit niet voor willekeurige afhankelijke waarnemingen of verdelingen met oneindige variantie.

De **wet van de grote aantallen** is een afzonderlijk resultaat: onder geschikte aannames komt het steekproefgemiddelde willekeurig dicht bij &mu; naarmate de steekproefomvang toeneemt. Dit garandeert geen exacte gelijkheid bij een eindige steekproef.

## Covariantie en correlatie

Een van de dingen die datawetenschap doet, is verbanden tussen gegevens vinden. We zeggen dat twee reeksen **gecorreleerd zijn** wanneer ze op hetzelfde moment vergelijkbaar gedrag vertonen, d.w.z. ze stijgen/of dalen gelijktijdig, of de ene reeks stijgt wanneer de andere daalt, en omgekeerd. Met andere woorden: er lijkt een verband te bestaan tussen de twee reeksen.

> Correlatie alleen toont geen oorzakelijk verband aan. Verstorende variabelen, selectie-effecten en toeval kunnen een verband veroorzaken. Breng de gegevens in een grafiek in kaart en onderzoek hoe ze zijn verzameld voordat je een correlatie interpreteert.

 Wiskundig gezien is het belangrijkste begrip dat het verband tussen twee toevalsvariabelen weergeeft de **covariantie**, die als volgt wordt berekend: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. We berekenen de afwijking van beide variabelen ten opzichte van hun gemiddelde en vermenigvuldigen die afwijkingen vervolgens met elkaar. Als beide variabelen samen afwijken, is het product altijd positief en telt dit op tot een positieve covariantie. Als de afwijkingen van beide variabelen niet synchroon lopen (d.w.z. de ene ligt onder het gemiddelde wanneer de andere erboven ligt), krijgen we altijd negatieve getallen, die samen een negatieve covariantie opleveren. Als de afwijkingen niet van elkaar afhangen, tellen ze samen op tot ongeveer nul.

Covariantie is afhankelijk van de meeteenheden. Delen door beide standaarddeviaties geeft de **Pearson-correlatie**, tussen -1 en 1, als beide variabelen een variantie groter dan nul hebben. De waarden 1 en -1 duiden op perfecte positieve en negatieve lineaire verbanden; 0 betekent geen lineair verband, **maar niet dat de variabelen onafhankelijk zijn**. Zo kunnen X en X² bij een symmetrische verdeling van X een correlatie van nul hebben, terwijl ze wel afhankelijk zijn.

**Voorbeeld**: We kunnen de correlatie tussen de gewichten en lengtes van de honkbalspelers uit de hierboven genoemde dataset berekenen:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Het resultaat is **een correlatiematrix** zoals deze:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> In een correlatiematrix C is C<sub>ij</sub> de correlatie tussen variabelen S<sub>i</sub> en S<sub>j</sub>. De diagonaalelementen zijn 1 als de variabele een variantie groter dan nul heeft en er voldoende geldige waarnemingen zijn. Kolommen die constant zijn of onvoldoende waarnemingen bevatten, kunnen in plaats daarvan (`NaN`) ongedefinieerde waarden opleveren.

In ons geval duidt de waarde 0,53 op een zekere correlatie tussen het gewicht en de lengte van een persoon. We kunnen ook een spreidingsdiagram maken van de ene waarde tegenover de andere om het verband visueel te bekijken:

![Verband tussen gewicht en lengte](../../../../translated_images/nl/weight-height-relationship.3f06bde4ca2aba99.webp)

> Meer voorbeelden van correlatie en covariantie zijn te vinden in het [bijbehorende notebook](notebook.ipynb).

## Conclusie

In dit onderdeel hebben we geleerd:

* basisstatistische eigenschappen van gegevens, zoals gemiddelde, variantie, modus en kwartielen
* verschillende verdelingen van toevalsvariabelen, waaronder de normale verdeling
* hoe je de correlatie tussen verschillende eigenschappen bepaalt
* hoe je statistische toetsen gebruikt om bewijs voor hypothesen te beoordelen, zonder te beweren dat ze bewezen zijn
* hoe je betrouwbaarheidsintervallen voor een toevalsvariabele berekent op basis van een steekproef

Hoewel dit zeker geen volledige lijst is van de onderwerpen binnen de kansrekening en statistiek, zou dit voldoende moeten zijn om je goed op weg te helpen met deze cursus.

## 🚀 Uitdaging

Gebruik de voorbeeldcode in het notebook om andere hypothesen te toetsen: 

1. Eerste honkmannen zijn ouder dan tweede honkmannen
2. Eerste honkmannen zijn langer dan derde honkmannen
3. Shortstops zijn langer dan tweede honkmannen

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Herhaling en zelfstudie

Kansrekening en statistiek vormen zo'n breed onderwerp dat het een eigen cursus verdient. Als je je verder in de theorie wilt verdiepen, kun je bijvoorbeeld de volgende boeken lezen:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) van de New York University heeft uitstekende collegedictaten [Kansrekening en statistiek voor datawetenschap](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (online beschikbaar)
1. [Peter en Andrew Bruce. Praktische statistiek voor datawetenschappers.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[voorbeeldcode in R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistiek voor datawetenschap](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[voorbeeldcode in R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Opdracht

[Klein diabetesonderzoek](assignment.md)

## Dankbetuigingen

Deze les is met ♥️ geschreven door [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->