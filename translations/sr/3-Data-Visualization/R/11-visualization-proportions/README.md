# Визуелизација пропорција

|![ Скиц-белешка аутора [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Визуелизација пропорција — _Скиц-белешка аутора [@nitya](https://twitter.com/nitya)_ |

У овој лекцији ћете визуелизовати **пропорције**: бројеве категорија подељене укупним бројем посматрања. Скуп података о печуркама Agaricus/Lepiota садржи 8.124 хипотетичка узорка са 23 колоне. Број редова није број различитих врста нити процена њихове заступљености у природи.

Ови узорци служе за учење анализе података, а не за одлучивање о томе да ли је нека стварна печурка безбедна за јело. Упоредићете три начина приказивања делова целине:

- Кружни дијаграми 🥧
- Прстенасти дијаграми 🍩
- Вафл-дијаграми 🧇

> 💡 Користите примере са ggplot2 у овој лекцији да бисте истражили скуп података о печуркама. Microsoft-ов [репозиторијум Charticulator](https://github.com/microsoft/charticulator) је архивиран; његови стари туторијали нису обавезан нити одржаван пут учења.

## [Квиз пре предавања](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Упознајте своје печурке 🍄

Покрените R у директоријуму ове лекције помоћу `ggplot2` и `dplyr` који је већ инсталиран; погледајте [водич за подешавање и проверу R окружења](../README.md). Ови хипотетички узорци печурака служе за учење анализе, а не за безбедно препознавање печурака или утврђивање да ли су јестиве. Увезимо их:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Приказује се табела са одличним подацима за анализу:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Колоне описују категорије помоћу текста. Да бисте исцртали пропорције, пребројте редове у свакој категорији; није потребно додељивати произвољне бројеве називима категорија. `names()` наводи називе колона, а не њихове типове података. Подразумевано, `read.csv()` мења цртице у називима колона у тачке, због чега код користи `cap.color` уместо `cap-color`:

```r
names(mushrooms)
```

Резултат је:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Групишите редове према колони `class` а затим употребите `n()` да пребројите узорке у свакој групи:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Одштампајте нови збирни приказ `grouped`; оригинални редови у `mushrooms` и даље су доступни:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Ако пратите редослед приказан у овој табели да бисте направили ознаке категорија класе, можете направити кружни дијаграм. 

## Кружни дијаграми!

Један **кружни дијаграм** дели круг на исечке сразмерне броју ставки. Две класе чине целину од 8.124 узорка: 51,8% је јестиво, а 48,2% отровно. Држите табелу поред дијаграма како читаоци не би морали да процењују вредности на основу углова исечака.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Ето, кружног дијаграма који приказује пропорције ових података према две класе печурака. Веома је важно правилно поређати ознаке, нарочито у овом примеру, зато обавезно проверите редослед којим се прави низ ознака!

![кружни дијаграм](../../../../../translated_images/sr/pie1-wb.685df063673751f4.webp)

## Прстенасти дијаграми!

Нешто занимљивији кружни дијаграм је прстенасти дијаграм — кружни дијаграм са рупом у средини. Погледајмо наше податке на овај начин.

Погледајте различита станишта на којима расту печурке:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Резултат је:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Овде групишете податке према станишту. Приказано је 7 категорија, па њих употребите као ознаке за прстенасти дијаграм:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![прстенасти дијаграм](../../../../../translated_images/sr/donut-wb.34e6fb275da9d834.webp)

Овај код користи само ggplot2: наслагани стубац постаје прстен у поларним координатама. Ознаке потичу из исте колоне станишта као и бројеви.

За седам категорија, хоризонтални стубичасти дијаграм са ознакама често је лакши за поређење од исечака. Држите табелу са бројем печурака по станишту уз било који од ова два дијаграма како би вредности биле доступне и без ослањања на боје.

Сада када знате како да групишете податке и прикажете их кружним или прстенастим дијаграмом, можете истражити и друге врсте дијаграма. Испробајте вафл-дијаграм, који представља другачији начин истраживања количина.

## Вафл-дијаграми!

Вафл-дијаграм приказује пропорције као мрежу квадрата. Можемо га направити помоћу већ учитаног ggplot2, без инсталирања додатног пакета током анализе.

Изаберите сегмент података за груписање:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Направите вафл-дијаграм тако што ћете направити ознаке, а затим груписати податке:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Метода највећег остатка почиње целим плочицама, а затим додељује преостале плочице категоријама са највећим разломљеним деловима. Свих 1.000 плочица заједно чини 100%; удео сваке категорије разликује се од тачног удела за мање од једне плочице. Називи боја повезани су са категоријама, а не са претпостављеним редоследом.

![вафл-дијаграм](../../../../../translated_images/sr/waffle.aaa75c5337735a6e.webp)

Увежбали сте три начина приказивања делова целине. Пре него што изаберете један, проверите да се категорије не преклапају и да је збир њихових бројева једнак наведеном укупном броју. Нека тачни бројеви буду доступни и користите стубичасти дијаграм када су прецизна поређења важнија од приказа делова целине.

## 🚀 Изазов

Користите ggplot2 да упоредите бројеве истих категорија на кружном и стубичастом дијаграму. Ознаке категорија и боје нека буду доследне, па објасните на ком дијаграму се лакше пореде мале разлике.

## [Квиз после предавања](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Понављање и самостално учење

Понекад није очигледно када користити кружни, прстенасти или вафл-дијаграм. Ево неколико чланака о овој теми:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Истражите тему и пронађите још информација које ће вам помоћи при доношењу ове тешке одлуке.

## Задатак

[Испробајте у програму Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->