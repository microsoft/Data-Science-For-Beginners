# En kort introduktion till statistikcs and Probability

|![ Sskissanteckning av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistik och sannolikhet – _Skissanteckning av [@nitya](https://twitter.com/nitya)_ |

Sannolikhetsteori och statistik är två nära besläktade matematikområden som är mycket relevanta inom datavetenskap. Det går att arbeta med data utan djupa matematikkunskaper, men det är ändå bra att känna till åtminstone några grundläggande begrepp. Här ger vi en kort introduktion som hjälper dig att komma igång.

[![Introduktionsvideo](../../../../translated_images/sv/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Lärandemål och förkunskaper

Använd medelvärden och diagram för att sammanfatta data, tolka konfidensintervall och p-värden omsorgsfullt och skilja mellan linjär korrelation och orsakssamband. Det räcker att ha gått igenom lektion 03 och kunna grundläggande aritmetik för att läsa texten. För övningar i Python följer du rotens [installationsguide](../../INSTALLATION.md) och kör den huvudsakliga notebook-filen från den här katalogen (referensuppgiften från `solution`).

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Sannolikhet och stokastiska variabler

**Sannolikhet** är ett tal mellan 0 och 1 som anger hur sannolik en **händelse** är. Den definieras som antalet gynnsamma utfall (som leder till händelsen), dividerat med det totala antalet utfall, under antagandet att alla utfall är lika sannolika. Om vi till exempel kastar en tärning är sannolikheten att få ett jämnt tal 3/6 = 0.5.

När vi talar om händelser använder vi **stokastiska variabler**. Den stokastiska variabel som representerar talet vi får när vi kastar en tärning kan till exempel anta värdena 1 till 6. Mängden tal från 1 till 6 kallas **utfallsrum**. Vi kan tala om sannolikheten för att en stokastisk variabel antar ett visst värde, till exempel P(X=3)=1/6.

Den stokastiska variabeln i föregående exempel kallas **diskret**, eftersom den har ett uppräkneligt utfallsrum, det vill säga separata värden som kan räknas upp. Ibland består utfallsrummet av ett intervall av reella tal eller av alla reella tal. Sådana variabler kallas **kontinuerliga**. Ett bra exempel är tidpunkten då bussen kommer.

## Sannolikhetsfördelning

För diskreta stokastiska variabler är det enkelt att beskriva sannolikheten för varje händelse med en funktion P(X). För varje värde *s* i utfallsrummet *S* ger den ett tal mellan 0 och 1, så att summan av alla värden för P(X=s) för alla händelser blir 1.

Den mest välkända diskreta fördelningen är **likformig fördelning**, där utfallsrummet består av N element, alla med sannolikheten 1/N var. 

Det är svårare att beskriva sannolikhetsfördelningen för en kontinuerlig variabel, vars värden hämtas från ett intervall [a,b], eller från mängden av alla reella tal &Ropf;. Betrakta tidpunkten då bussen kommer. Sannolikheten att bussen kommer vid en exakt viss tidpunkt *t*, är faktiskt 0!

> Nu vet du att händelser med sannolikheten 0 inträffar, och det händer ofta! åtminstone varje gång bussen kommer!

Vi kan bara tala om sannolikheten för att en variabel hamnar inom ett visst värdeintervall, till exempel P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). I så fall beskrivs sannolikhetsfördelningen med en **sannolikhetstäthetsfunktion** p(x), sådan att

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/sv/probability-density.a8aad29f17a14afb.webp)
  
En kontinuerlig motsvarighet till den likformiga fördelningen kallas **kontinuerlig likformig fördelning**, och definieras på ett ändligt intervall. Sannolikheten att värdet X hamnar i ett intervall med längden l är proportionell mot l och ökar upp till 1.

En annan viktig fördelning är **normalfördelningen**, som vi går igenom mer ingående längre fram.

## Medelvärde, varians och standardavvikelse

Anta att vi observerar n värden på en stokastisk variabel X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Deras **medelvärde** (eller **aritmetiska medelvärde**) är (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Populationens medelvärde kallas också **väntevärde**, och betecknas **E**(X). Under lämpliga antaganden om urvalet närmar sig stickprovsmedelvärdet detta väntevärde när stickprovet växer; vi återkommer till antagandena i lagen om stora tal.

> Det går att visa att för varje diskret fördelning med värdena {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} och motsvarande sannolikheter p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>är väntevärdet lika med E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

För att ta reda på hur utspridda värdena är kan vi beräkna variansen &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, där &mu; är sekvensens medelvärde. Värdet &sigma; kallas **standardavvikelse**, och &sigma;<sup>2</sup> kallas **varians**.

Formeln beskriver variansen för de observerade värdena (NumPys standardinställning). När du skattar populationens varians utifrån ett stickprov använder du stickprovsvariansen med nämnaren `n - 1`; pandas `var()` och `std()` använder den här konventionen som standard. Variansen har kvadrerade enheter; standardavvikelsen har samma enhet som ursprungsvärdena.

## Typvärde, median och kvartiler

Ibland beskriver medelvärdet inte ett ”typiskt” värde särskilt väl: några få extrema observationer kan påverka det rejält. **Medianen** är det mittersta värdet när värdena sorterats; om antalet observationer är jämnt beräknar vi oftast medelvärdet av de två mittersta värdena. Minst hälften av observationerna är lika med eller mindre än medianen och minst hälften är lika med eller större, medräknat lika värden.

För att förstå datafördelningen är det användbart att tala om **kvartiler**:

* Första kvartilen, eller Q1, är ett värde som 25 % av data ligger under
* Tredje kvartilen, eller Q3, är ett värde som 75 % av data ligger under

Sambandet mellan medianen och kvartilerna kan visas grafiskt i ett diagram som kallas **låddiagram**:

<img src="../../../../translated_images/sv/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Här beräknar vi också **kvartilavståndet** IQR=Q3-Q1, och de så kallade **avvikande värdena** – värden som ligger utanför gränserna [Q1-1.5*IQR,Q3+1.5*IQR].

Det **vanligaste värdet** är det värde som förekommer oftast och är användbart för kategoriska data, till exempel favoritfärger. Om röd kodas som 1 och blå som 2 säger medelvärdet av koderna inget meningsfullt om favoritfärgen; koderna är godtyckliga etiketter. Typvärdet är den populäraste färgen. Om två eller fler färger har samma högsta antal förekomster finns det flera typvärden.

## Data från verkligheten

När vi analyserar data från verkligheten är de ofta inte stokastiska variabler i egentlig mening, eftersom vi inte utför experiment med okänt resultat. Tänk till exempel på ett baseballag och spelarnas kroppsmått, som längd, vikt och ålder. Dessa tal är inte direkt slumpmässiga, men vi kan ändå använda samma matematiska begrepp. En följd av personers vikter kan till exempel betraktas som en följd värden från en stokastisk variabel. Nedan visas vikterna för faktiska baseballspelare från [Major League Baseball](http://mlb.mlb.com/index.jsp), hämtade från [den här datamängden](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (för enkelhetens skull visas bara de första 20 värdena):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Obs**: Se [den tillhörande notebook-filen](notebook.ipynb)för ett exempel på hur man arbetar med den här datamängden. Under lektionen finns också flera utmaningar som du kan lösa genom att lägga till kod i notebook-filen. Oroa dig inte om du är osäker på hur du arbetar med data – senare återkommer vi till datahantering med Python. Om du inte vet hur du kör kod i Jupyter Notebook kan du läsa [den här artikeln](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Här är låddiagrammet som visar medelvärde, median och kvartiler för våra data:

![Låddiagram över vikter](../../../../translated_images/sv/weight-boxplot.1dbab1c03af26f8a.webp)

Eftersom våra data innehåller information om spelarnas olika **positioner**, kan vi också skapa ett låddiagram per position. Det hjälper oss att se hur parametrarnas värden skiljer sig åt mellan positionerna. Den här gången tittar vi på längd:

![Låddiagram per position](../../../../translated_images/sv/boxplot_byrole.036b27a1c3f52d42.webp)

Diagrammet antyder att första basmän i det här stickprovet i genomsnitt är längre än andra basmän. Senare undersöker vi skillnaden mer formellt och redogör för jämförelsens antaganden och begränsningar.

> En sannolikhetsmodell kan hjälpa oss att resonera om observationer, men vi måste ta hänsyn till hur data samlades in. Observationerna kan vara beroende av varandra eller inte vara representativa. Att tillämpa en statistisk metod gör inte i sig en förutsägelse tillförlitlig.

För att se hur våra data är fördelade kan vi rita ett diagram som kallas **histogram**. På x-axeln visas olika viktintervall (så kallade **intervallklasser**), och den vertikala axeln visar hur många gånger stickprovsvariabeln hamnade inom ett visst intervall. 

![Histogram över verkliga data](../../../../translated_images/sv/weight-histogram.bfd00caf7fc30b14.webp)

Av histogrammet ser du att alla värden är centrerade kring en viss medelvikt, och ju längre bort från den vikten vi kommer, desto färre vikter av det värdet förekommer. Det vill säga, det är mycket osannolikt att en baseballspelares vikt skiljer sig mycket från medelvikten. Viktvariansen visar i vilken utsträckning vikterna sannolikt avviker från medelvärdet.

> En annan population, till exempel universitetsstudenter, kan ha ett annat medelvärde, en annan varians **och en annan form**. En modell som tränats på baseballspelare passar inte automatiskt för den populationen. Det är en av anledningarna till att undersöka vilka som finns representerade i en datamängd.
>
## Normalfördelning

Viktfördelningen vi såg ovan är mycket typisk, och många mätvärden från verkligheten följer samma typ av fördelning, men med olika medelvärden och varianser. Den här fördelningen kallas **normalfördelning**, och spelar en mycket viktig roll inom statistik.

Normalfördelningen är en användbar approximation för vissa mätvärden, inte en regel som alla mätvärden följer. När vi har kontrollerat att approximationen är rimlig kan vi simulera vikter med hjälp av det observerade medelvärdet och standardavvikelsen:

```python
samples = np.random.normal(mean,std,1000)
``` 

Om vi ritar ett histogram över de genererade stickproven får vi en bild som liknar den ovan. Om vi ökar antalet stickprov och antalet intervallklasser kan vi skapa en bild av en normalfördelning som ligger närmare den ideala:

![Normalfördelning med medelvärde=0 och standardavvikelse=1](../../../../translated_images/sv/normal-histogram.dfae0d67c202137d.webp)

*Normalfördelning med medelvärde=0 och standardavvikelse=1*

## Konfidensintervall

När vi talar om baseballspelares vikter antar vi att det finns en viss **stokastisk variabel W** som motsvarar den ideala sannolikhetsfördelningen för alla baseballspelares vikter (så kallade **population**). Vår viktsekvens motsvarar en delmängd av alla baseballspelare som vi kallar **stickprov**. En intressant fråga är om vi kan känna till parametrarna för W:s fördelning, det vill säga populationens medelvärde och varians.

Det enklaste svaret är att beräkna medelvärdet och variansen för vårt stickprov. Men det kan hända att vårt slumpmässiga stickprov inte återger hela populationen på ett korrekt sätt. Därför är det rimligt att tala om **konfidensintervall**.

> Ett **95-procentigt konfidensintervall** skapas med en metod som, under metodens antaganden, omfattar det fasta populationsmedelvärdet i ungefär 95 % av upprepade oberoende stickprov. Det betyder inte att 95 % av spelarna ligger inom intervallet eller att ett redan beräknat intervall har 95 % sannolikhet att innehålla medelvärdet.

Mellan upprepade stickprov varierar stickprovsmedelvärdet och intervallgränserna; populationsmedelvärdet &mu; gör det inte. Vi behöver en representativ urvalsprocess och lämpliga antaganden om oberoende. Ett smalt intervall kan inte kompensera för ett snedvridet urval.

Notebook-filen använder ett **t-intervall enligt Student**. För oberoende normalfördelade observationer följer det standardiserade stickprovsmedelvärdet, beräknat med den skattade standardavvikelsen, Students t-fördelning. För andra populationer kan detta vara en approximation; undersök stickprovsstorlek, snedhet och beroenden.

> **Intressant fakta**: Studentfördelningen är uppkallad efter matematikern William Sealy Gosset, som publicerade sin artikel under pseudonymen ”Student”. Han arbetade på Guinness-bryggeriet och enligt en version ville hans arbetsgivare inte att allmänheten skulle veta att de använde statistiska test för att kontrollera råvarornas kvalitet.

För konfidensgraden p tar man den positiva `(1+p)/2` kvantilen A i Students t-fördelning med `n-1` frihetsgrader. Intervallet är X&pm;A*D/&radic;n, där X är stickprovsmedelvärdet och D är stickprovsstandardavvikelsen.

> **Obs**: Vi utelämnar också diskussionen om det viktiga begreppet [frihetsgrader](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), som är viktigt i samband med Students t-fördelning. Läs gärna mer utförliga statistikböcker för att få en djupare förståelse av begreppet.

Ett exempel på hur man beräknar konfidensintervall för vikter och längder finns i de [tillhörande anteckningsböckerna](notebook.ipynb).

| p | Medelvikt |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Vikter anges i pund och längder i tum. Den medföljande TSV-filen lagrar **längd före vikt**. Vi utelämnar den enda saknade vikten i stället för att hitta på ett värde utifrån den föregående spelaren; 1 033 observerade vikter bidrar till dessa intervall.

Observera att ju högre konfidensgrad, desto bredare blir konfidensintervallet. 

## Hypotesprövning 

I vårt dataset med basebollspelare finns det olika spelarroller, som sammanfattas nedan (titta i den [tillhörande anteckningsboken](notebook.ipynb) för att se hur den här tabellen kan beräknas):

| Roll | Längd | Vikt | Antal |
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

Vi kan se att medellängden hos förstabasemen är högre än hos andrabasemen. Därför kan vi frestas att dra slutsatsen att **förstabasemen är längre än andrabasemen**.

> Detta påstående kallas **en hypotes**, eftersom vi inte vet om det faktiskt stämmer eller inte.

Det är dock inte alltid uppenbart om vi kan dra den här slutsatsen. Av diskussionen ovan vet vi att varje medelvärde har ett tillhörande konfidensintervall, så skillnaden kan bero på ett statistiskt fel. Vi behöver ett mer formellt sätt att pröva hypotesen.

Låt oss beräkna separata konfidensintervall för längderna hos första- och andrabasemen:

| Konfidensgrad | Förstabasemen | Andrabasemen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

De visade intervallen överlappar inte, vilket tyder på en skillnad. Att jämföra separata intervall är inte detsamma som att pröva en skillnad, och inget av tillvägagångssätten bevisar ett påstående om varje spelare eller population.

Mer formellt är problemet vi försöker lösa att undersöka om **två sannolikhetsfördelningar är identiska**, eller åtminstone har samma parametrar. Beroende på fördelningen behöver vi använda olika test. Om vi vet att våra fördelningar är normalfördelade kan vi använda ett **[Students t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Här använder vi **Welchs t-test för två stickprov**, som inte förutsätter lika populationsvarianser. Nollhypotesen är att de två populationernas medellängder är lika. t-statistikan uttrycker den observerade skillnaden mellan medelvärdena i förhållande till dess skattade standardfel.

SciPy `ttest_ind(..., equal_var=False)` returnerar en t-statistika och ett tvåsidigt p-värde. p-värdet är sannolikheten, **givet nollhypotesen och testets antaganden,**, för ett resultat som är minst lika extremt som det observerade. Det är inte sannolikheten att nollhypotesen är sann. Välj en signifikansnivå före testet och redovisa skillnaden i tum tillsammans med p-värdet.

Vår jämförelse av längderna hos första- och andrabasemen ger till exempel följande resultat: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Det låga p-värdet är ett tecken på att medellängderna inte är lika, givet testets antaganden. Förstabasemen i det här stickprovet är i genomsnitt ungefär 2,64 tum längre. Denna observationsbaserade jämförelse visar inte att spelpositionen orsakar en längdskillnad.

Det finns också flera andra typer av hypoteser som vi kan vilja pröva, till exempel:

* Att bedöma om observerade data är förenliga med en specificerad fördelning; att inte förkasta hypotesen bevisar inte att fördelningen gäller.
* Att pröva ett populationsmedelvärde mot ett angivet värde
* Att jämföra medelvärden för flera stickprov (t.ex. hur skiljer sig lyckonivåerna mellan olika åldersgrupper)

## Lagen om stora tal och centrala gränsvärdessatsen

Den **centrala gränsvärdessatsen** förklarar varför normalapproximationer uppstår för medelvärden. För oberoende, likafördelade observationer med ändligt väntevärde &mu; och ändlig positiv varians &sigma;<sup>2</sup>, närmar sig det standardiserade stickprovsmedelvärdet en normalfördelning när N växer. För tillräckligt stort N är stickprovsmedelvärdet `(X₁ + ... + Xₙ)/N` ungefär normalfördelat med medelvärdet &mu; och variansen &sigma;<sup>2</sup>/N.

> Detta gäller fördelningen hos upprepade stickprovsmedelvärden, inte fördelningen hos de ursprungliga observationerna. Det gäller inte godtyckligt beroende observationer eller fördelningar med oändlig varians utan ytterligare villkor.

Lagen om **stora tal** är ett separat resultat: under lämpliga antaganden kommer stickprovsmedelvärdet godtyckligt nära &mu; när stickprovsstorleken ökar. Den lovar inte exakt likhet för ett ändligt stickprov.

## Kovarians och korrelation

En av sakerna datavetenskap gör är att hitta samband mellan data. Vi säger att två sekvenser **korrelerar** när de uppvisar liknande beteende samtidigt, det vill säga att de antingen ökar/eller minskar samtidigt, eller att den ena sekvensen ökar när den andra minskar och vice versa. Med andra ord verkar det finnas ett samband mellan sekvenserna.

> Korrelation i sig visar inte att det finns ett orsakssamband. Störfaktorer, urvalseffekter och slumpen kan ge upphov till ett samband. Rita ett diagram över data och undersök hur de samlades in innan du tolkar en korrelation.

 Matematiskt är det centrala begreppet som visar sambandet mellan två stokastiska variabler **kovarians**, som beräknas så här: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Vi beräknar avvikelsen för båda variablerna från deras medelvärden och multiplicerar sedan avvikelserna. Om båda variablerna avviker åt samma håll blir produkten alltid positiv, vilket ger en positiv kovarians. Om variablerna avviker i otakt (det vill säga att den ena ligger under genomsnittet medan den andra ligger över genomsnittet), får vi alltid negativa tal, vilket ger en negativ kovarians. Om avvikelserna är oberoende av varandra summerar de till ungefär noll.

Kovariansen beror på måttenheterna. Om man dividerar med båda standardavvikelserna får man **Pearsons korrelation**, mellan -1 och 1 när båda variablerna har varians skild från noll. Värdena 1 och -1 anger perfekta positiva respektive negativa linjära samband; 0 betyder inget linjärt samband, **inte oberoende**. Till exempel kan X och X² ha nollkorrelation för en symmetrisk fördelning av X, trots att de är beroende.

**Exempel**: Vi kan beräkna korrelationen mellan vikter och längder hos basebollspelarna i datasetet som nämndes ovan:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Resultatet blir **en korrelationsmatris** som den här:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> I en korrelationsmatris C är C<sub>ij</sub> korrelationen mellan variablerna S<sub>i</sub> och S<sub>j</sub>. Diagonalelementen är 1 när variabeln har varians skild från noll och det finns tillräckligt många giltiga observationer. Kolumner som är konstanta eller har för få observationer kan i stället ge odefinierade (`NaN`) värden.

I vårt fall visar värdet 0,53 att det finns en viss korrelation mellan en persons vikt och längd. Vi kan också göra ett spridningsdiagram med det ena värdet mot det andra för att se sambandet visuellt:

![Samband mellan vikt och längd](../../../../translated_images/sv/weight-height-relationship.3f06bde4ca2aba99.webp)

> Fler exempel på korrelation och kovarians finns i den [tillhörande anteckningsboken](notebook.ipynb).

## Sammanfattning

I det här avsnittet har vi lärt oss:

* grundläggande statistiska egenskaper hos data, såsom medelvärde, varians, typvärde och kvartiler
* olika fördelningar för stokastiska variabler, däribland normalfördelningen
* hur man hittar korrelation mellan olika egenskaper
* hur man använder statistiska test för att bedöma stöd för hypoteser utan att hävda att de är bevisade,
* hur man beräknar konfidensintervall för en stokastisk variabel utifrån ett stickprov

Det här är definitivt inte en fullständig lista över ämnen inom sannolikhetslära och statistik, men den bör räcka för att ge dig en bra start på kursen.

## 🚀 Utmaning

Använd exempelkoden i anteckningsboken för att pröva andra hypoteser: 

1. Förstabasemen är äldre än andrabasemen
2. Förstabasemen är längre än tredjebasemen
3. Shortstopspelare är längre än andrabasemen

## [Kunskapskontroll efter föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Repetition och självstudier

Sannolikhetslära och statistik är ett så brett ämne att det förtjänar en egen kurs. Om du vill fördjupa dig i teorin kan du läsa några av följande böcker:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) vid New York University har utmärkta föreläsningsanteckningar [Sannolikhet och statistik för datavetenskap](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (tillgänglig online)
1. [Peter och Andrew Bruce. Praktisk statistik för dataforskare.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[exempelkod i R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistik för datavetenskap](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[exempelkod i R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Uppgift

[Liten diabetesstudie](assignment.md)

## Tack

Den här lektionen har skapats med ♥️ av [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->