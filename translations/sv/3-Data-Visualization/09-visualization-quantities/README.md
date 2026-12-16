# Visualisera kvantiteter

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisera kvantiteter – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I den här lektionen använder du Python för att jämföra mått och räkna kategorier i en datamängd med fågelarter i Minnesota. Var och en av de 443 raderna beskriver en art, inte en enskild fågel eller en populationsundersökning. Du undersöker också misstänkta mått i stället för att anta att en förberedd datamängd är felfri.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observera vingbredd med Matplotlib

Ett utmärkt bibliotek för att skapa både enkla och avancerade diagram av olika slag är [Matplotlib](https://matplotlib.org/stable/index.html). I allmänna ordalag omfattar processen att plotta data med hjälp av dessa bibliotek att identifiera de delar av din dataframe som du vill fokusera på, utföra eventuella nödvändiga omvandlingar av dessa data, tilldela värden till x- och y-axlarna, bestämma vilken typ av diagram som ska visas och sedan visa diagrammet. Matplotlib erbjuder ett stort utbud av visualiseringar, men i den här lektionen fokuserar vi på de som passar bäst för att visualisera kvantiteter: linjediagram, spridningsdiagram och stapeldiagram.

> ✅ Välj det diagram som bäst passar datastrukturen och berättelsen du vill förmedla. 
>
> - För att analysera trender över tid: linje
> - För att jämföra kategorivärden: stapel eller kolumn
> - För att visa hur delar förhåller sig till en helhet: cirkel
> - För att visa en numerisk fördelning: histogram eller låddiagram
> - För att visa samband mellan två mått: spridningsdiagram

Om du har en datamängd och behöver ta reda på hur mycket av en viss sak som ingår, är en av de första uppgifterna att granska dess värden. 

✅ Det finns mycket bra fusklappar för Matplotlib [här](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Skapa ett linjediagram över fåglarnas vingbredd

Öppna `notebook.ipynb` filen i roten av den här lektionsmappen och lägg till en cell.

> Obs! Data lagras i roten av det här arkivet i mappen `/data` mappen.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Dessa data består av en blandning av text och tal:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Svartbukig visseland | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Brun visseland       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snögås                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossgås                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Större bläsgås  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Låt oss plotta värdena för maximal vingbredd. Den första linjen kopplar samman raderna i den ordning de förekommer i datamängden, inte i tidsordning: linjesegmenten är en demonstration av plottning, inte belägg för en trend. Längder och vingbredder behandlas som centimeter (cm), och kroppsmassa som gram (g), och misstänkta värden undersöks nedan.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maximal vingbredd](../../../../translated_images/sv/max-wingspan-02.e79fd847b2640b89.webp)

Vad lägger du märke till direkt? Det verkar finnas minst ett extremvärde – det är en rejäl vingbredd! En vingbredd på 2 300 centimeter motsvarar 23 meter – strövar pterodaktyler omkring i Minnesota? Låt oss undersöka saken.

Du kan sortera måtten i Excel för att hitta dessa ovanliga värden. Här fortsätter du att undersöka dem direkt i diagrammet; korrigera dem inte utan att kontrollera källan och enheterna.

Lägg till etiketter på x-axeln för att visa vilken sorts fåglar det handlar om:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![vingbredd med etiketter](../../../../translated_images/sv/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Även med etiketterna roterade 45 grader är de för många för att kunna läsas. Låt oss prova en annan strategi: märk bara ut extremvärdena och placera etiketterna i diagrammet. Du kan använda ett spridningsdiagram för att få mer plats för etiketterna:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Vad händer här? Du använde `tick_params` för att dölja etiketterna längst ned och skapade sedan en loop över din fågeldatamängd. Genom att plotta diagrammet med små, runda blå punkter med hjälp av `bo`, kontrollerade du om någon fågel hade en maximal vingbredd över 500 och visade i så fall dess etikett intill punkten. Du försköt etiketterna något längs y-axeln (`y * (1 - 0.05)`) och använde fågelns namn som etikett.

Vad upptäckte du?

![extremvärden](../../../../translated_images/sv/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrera dina data

Vithövdad havsörn och präriefalk har ovanligt stora registrerade vingbredder. Ett **extremvärde** är ett värde som ligger långt från de flesta andra värden; det kan bero på en felaktig enhet, ett registreringsfel eller en verklig observation. Diagrammet i sig kan inte tala om vilket. Som jämförelse kan du rita ett diagram där dessa två arter tillfälligt utelämnas:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Det här diagrammet utesluter tillfälligt två misstänkta vingbredder; det ändrar inte `birds`. Kontrollera enheterna mot källan innan du korrigerar måtten. Ta med alla fåglar när du räknar eller jämför längder, eftersom dessa inte beror på vingbredderna.

![spridningsdiagram över vingbredder](../../../../translated_images/sv/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Nu när det är enklare att jämföra de återstående vingbredderna går du tillbaka till hela datamängden för att undersöka andra frågor.

Även om linje- och spridningsdiagram kan visa information om datavärden och deras fördelningar, vill vi tänka på de värden som finns i den här datamängden. Du kan skapa visualiseringar för att besvara följande frågor om kvantiteter:

> - Hur många listade arter tillhör varje fågelkategori?
> - Hur många listade arter har varje registrerad bevarandestatus?
> - Hur många listade arter tillhör varje släkte eller ordning (biologiska klassificeringsgrupper)?

## Utforska stapeldiagram

Stapeldiagram är praktiska när du vill visa grupperingar av data. Låt oss utforska fågelkategorierna i den här datamängden för att se vilken som är vanligast räknat i antal.

Skapa ett enkelt stapeldiagram i notebook-filen.

✅ Använd alla 443 artposter när du räknar kategorier. En misstänkt vingbredd gör inte artens kategori ogiltig.

Välj en kvantitet med en tydlig enhet. Räkna arterna i varje kategori i stället för att stapla längder och massor, som inte kan summeras på ett meningsfullt sätt:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Många kategorinamn trängs längs den vågräta axeln. Vänd staplarna vågrätt så att etiketterna blir lättare att läsa, utan att ändra antalen.

✅ Lägg märke till att du använder Pandas för att hantera data och sedan låter Matplotlib skapa diagrammet.

Eftersom det finns många kategorier placerar du etiketterna på den lodräta axeln och använder vågräta staplar:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategori och längd](../../../../translated_images/sv/category-counts-02.0b9a0a4de42275ae.webp)

Ankor/Gäss/Kategorin Waterfowl har flest listade arter: 45. Det betyder inte att den omfattar flest enskilda fåglar i Minnesota; datamängden mäter inte förekomst. Lägg till kategoriernas antal som en tabell bredvid diagrammet så att läsarna kan se exakta värden utan att förlita sig på bilden.

✅ Prova att räkna andra saker i den här datamängden. Är det något som överraskar dig?

## Jämföra data

Du kan prova olika jämförelser av grupperade data genom att skapa nya axlar. Prova att jämföra MaxLength för en fågel utifrån dess kategori:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![jämföra data](../../../../translated_images/sv/category-length-02.7304bf519375c980.webp)

Jämför värdena med dina förväntningar på dessa fåglar, men kontrollera tabellen innan du godtar resultatet. Ett diagram som ser rimligt ut bevisar inte att de underliggande måtten är korrekta.

Du kan skapa mer intressanta stapeldiagram genom att lägga data ovanpå varandra. Lägg samman minsta och största längd för en viss fågelkategori:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Varje kategori har en stapel för den största maxlängden och en annan för den minsta minimilängden. Dessa ytterligheter kan komma från olika arter, så skillnaden är inte en enskild fågels tillväxtspann. Historiska bilder visar tidigare versioner; använd den uttryckliga aggregeringen och förklaringen i den aktuella koden.

![överlappande värden](../../../../translated_images/sv/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Utmaning

Den här fågeldatamängden innehåller mängder av information om olika fågeltyper i ett visst ekosystem. Leta på internet efter andra fågelrelaterade datamängder. Öva på att skapa diagram över fåglarna för att upptäcka fakta som du inte kände till.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Repetition och självstudier

Den här första lektionen har gett dig information om hur du använder Matplotlib för att visualisera kvantiteter. Undersök andra sätt att arbeta med datamängder för visualisering. [Plotly](https://github.com/plotly/plotly.py) är ett bibliotek som vi inte går igenom i de här lektionerna, så ta en titt på vad det har att erbjuda.

## Uppgift

[Linjer, spridningsdiagram och staplar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->