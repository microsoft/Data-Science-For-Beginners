# Visualisera fördelningar

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisera fördelningar – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I föregående lektion undersökte du misstänkta värden för vingbredd och jämförde fågelkategorier utifrån längd. Här undersöker du hur måtten är fördelade bland de listade arterna. Ett misstänkt värde bör undersökas; ett extremvärde är inte automatiskt ett fel.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Utforska fågeldatasetet

Ett annat sätt att gräva i data är att titta på dess fördelning, det vill säga hur data är ordnade längs en axel. Du kanske till exempel vill ta reda på den allmänna fördelningen av den maximala vingbredden eller maximala kroppsmassan för fåglarna i Minnesota i det här datasetet. 

Låt oss ta reda på några saker om datafördelningarna i det här datasetet. I filen _notebook.ipynb_ i roten av den här lektionsmappen importerar du Pandas, Matplotlib och dina data:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


I allmänhet kan du snabbt få en uppfattning om hur data är fördelade genom att använda ett spridningsdiagram, som vi gjorde i föregående lektion:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maxlängd per ordning](../../../../translated_images/sv/scatter-wb.9d98b0ed7f0388af.webp)

Varje punkt representerar en arts maximala längd i centimeter, grupperad efter biologisk ordning. Använd ett histogram för att se hur många arter som faller inom varje intervall av ett mått.

## Arbeta med histogram

Ett **histogram** delar upp numeriska värden i intervall som kallas **staplar**, och räknar sedan observationerna i varje intervall. Till skillnad från ett stapeldiagram med namngivna kategorier följer den horisontella axeln en numerisk skala. Här `kind='hist'` ritar ett histogram över maximal kroppsmassa; varje rad räknar en art, inte en enskild fågel.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![fördelning över hela datasetet](../../../../translated_images/sv/dist1-wb.0d0cac82e2974fbb.webp)

De flesta listade arter har en maximal kroppsmassa under 2 000 g. Prova 30 staplar i stället för 10 för att se fler detaljer. Valet av staplar ändrar visningen, inte de underliggande observationerna:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![fördelning över hela datasetet med större parametervärde för staplar](../../../../translated_images/sv/dist2-wb.2c0a7a3499b2fbf5.webp)

Hela fördelningen är **högerskev**: de flesta observationerna ligger i den nedre delen, med en lång svans mot högre massor. Om du vill studera mindre arter väljer du en delmängd – men beskriv filtret tydligt, eftersom det nya diagrammet inte längre representerar alla arter.

Välj arter vars maximala kroppsmassa är större än 1 g och mindre än 60 g, och använd 40 staplar:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrerat histogram](../../../../translated_images/sv/dist3-wb.64b88db7f9780200.webp)

✅ Återgå till hela fördelningen genom att rita `birds['MaxBodyMass']` i stället för `filteredBirds['MaxBodyMass']`. Att välja en kolumn och filtrera rader är två olika åtgärder.

Histogrammet kan också förbättras med färg och etiketter. Prova gärna:

Ett **2D-histogram** delar upp två numeriska axlar i rektangulära staplar. Färgen på varje rektangel visar hur många observationer som faller inom just det paret av intervall. Jämför maximal kroppsmassa i gram med maximal längd i centimeter:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Färgskalan visar antalet arter, inte styrkan på en korrelation. Undersök var observationerna samlas och kontrollera sedan om ett skenbart samband kvarstår när du väljer andra staplar.

![2D-diagram](../../../../translated_images/sv/2D-wb.ae22fdd33936507a.webp)

Histogram fungerar som standard bra för numeriska data. Men tänk om du behöver se fördelningar utifrån textdata? 

## Utforska fördelningar i datasetet med hjälp av textdata 

Datasetet innehåller också bra information om fåglarnas kategori, släkte, art och familj samt deras bevarandestatus. Låt oss undersöka informationen om bevarandestatus. Hur är fåglarna fördelade utifrån sin bevarandestatus?

> ✅ I datasetet används flera förkortningar för att beskriva bevarandestatus. Förkortningarna kommer från [IUCN:s röda lista över hotade arter](https://www.iucnredlist.org/), en organisation som katalogiserar arternas status.
> 
> - CR: Akut hotad
> - EN: Starkt hotad
> - EX: Utdöd
> - LC: Livskraftig
> - NT: Nära hotad
> - VU: Sårbar

Gruppera de numeriska minimivärdena för vingbredd efter bevarandestatus. Använd samma intervallgränser för varje grupp så att antalen går att jämföra. Här **staplar vi** antalen ovanpå varandra: den totala höjden visar antalet arter i stapeln. En **överlappning**, ritar däremot genomskinliga staplar ovanpå varandra utan att summera deras höjder. Y-axeln visar ett antal, inte vingbredd eller massa.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![vingbredd och bevarandestatus, sammanställt](../../../../translated_images/sv/histogram-conservation-wb.3c40450eb072c14d.webp)

Det filtrerade urvalet innehåller 179 LC-, 10 NT-, 3 VU- och 1 EN-art; det finns inga observationer för EX och CR. De råa antalen återspeglar därför främst LC-gruppen, vilket inte är ett bevis för att vingbredd förutsäger bevarandestatus. Jämför andelar eller använd andra filter innan du drar en slutsats. Den historiska illustrationen ovan är äldre än versionen med gemensamma intervall och staplade staplar. Ditt aktuella diagram ska ha de etiketter och antal som anges i koden.

## Täthetsdiagram

En **kärntäthetsestimator (KDE)** ritar en utjämnad uppskattning av en numerisk fördelning. Den vertikala axeln visar sannolikhetstäthet, inte ett antal: arean under en normaliserad kurva är 1. Detta har inget samband med fåglarnas populationstäthet, som skulle kräva antal enskilda fåglar per ytenhet.

Om du vill arbeta med täthetsdiagram bör du bekanta dig med ett nytt diagrambibliotek, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Ladda in Seaborn och prova ett enkelt täthetsdiagram:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Täthetsdiagram](../../../../translated_images/sv/density1.8801043bd4af2567.webp)

Kurvan sammanfattar samma minimivärden för vingbredd som histogrammet, men dess höjd går inte att jämföra direkt med stapelns antal. Som [Seaborns dokumentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) förklarar kan utjämning dölja struktur eller sträcka sig utanför giltiga gränser. Ovanliga observationer är en anledning att undersöka data, inte att automatiskt ta bort dem.

Uppskatta nu fördelningen av maximal kroppsmassa. Tätheten uppskattas från de ursprungliga observationerna; det är inte höjderna i ett befintligt histogram som jämnas ut:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![utjämnad linje för kroppsmassa](../../../../translated_images/sv/density2.8e7647257060ff54.webp)

Den **bandbredd** styr utjämningen. En mindre `bw_adjust` visar mer lokal variation; ett större värde ger mer utjämning. Ingen av inställningarna är automatiskt mer korrekt:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![mindre utjämnad linje för kroppsmassa](../../../../translated_images/sv/density3.84ae27da82f31e6b.webp)

✅ Läs om de tillgängliga parametrarna för den här typen av diagram och experimentera!

Jämför fördelningen av kroppsmassa mellan biologiska ordningar. Med `common_norm=False`, har varje grupps kurva en area på 1, så du jämför former snarare än gruppstorlekar. Visa en antaltabell bredvid diagrammet för att ange hur mycket data som ligger till grund för varje kurva:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![kroppsmassa per ordning](../../../../translated_images/sv/density4.e9d6c033f15c500f.webp)

Du kan också jämföra två variabler. En kärntäthetsestimator (KDE) kräver tillräckligt många varierande observationer. Behåll alla arter som punkter, men uppskatta täthet endast för grupper med minst fem observationer och icke-singulär kovarians (variation i båda riktningarna). Den här pedagogiska kontrollen garanterar inte statistisk tillförlitlighet.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![flera täthetskurvor, överlagrade](../../../../translated_images/sv/multi.56548caa9eae8d0f.webp)

De tre observationerna för sårbara arter och den enda observationen för en starkt hotad art visas fortfarande som punkter, inte som opålitliga täthetskonturer. Undersök om ett större urval skulle stödja den skenbara grupperingen innan du tolkar den.

## 🚀 Utmaning

Hitta exempel på histogram som används inom ett annat område. Vilket mått visas, vad räknar varje stapel och hur påverkar stapelbredden berättelsen? Ett mer komplicerat diagram är inte automatiskt mer användbart.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Repetition och självstudier

I den här lektionen använde du Matplotlib och började arbeta med Seaborn för att skapa mer avancerade diagram. Ta reda på mer om `kdeplot` i Seaborn, en ”kontinuerlig sannolikhetstäthetskurva i en eller flera dimensioner”. Läs igenom [dokumentationen](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) för att förstå hur det fungerar.

## Uppgift

[Tillämpa dina färdigheter](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->