# Визуализиране на пропорции

|![ Скетч-илюстрация от [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/bg/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Визуализиране на пропорции – _Скетч-илюстрация от [@nitya](https://twitter.com/nitya)_ |

В този урок ще визуализирате **пропорции**: броя на категориите, разделен на общия брой наблюдения. Наборът от данни за гъбите Agaricus/Lepiota съдържа 8 124 хипотетични проби с 23 колони. Броят на редовете не е брой на различните видове и не представлява оценка за числеността им в природата.

Тези проби са предназначени за изучаване на анализа на данни, а не за решаване дали дадена истинска гъба е безопасна за ядене. Ще сравните три начина за представяне на части от едно цяло:

- Кръгови диаграми 🥧
- Пръстеновидни диаграми 🍩
- Вафлени диаграми 🧇

> 💡 Използвайте примерите с ggplot2 в този урок, за да разгледате набора от данни за гъбите. Хранилището на Microsoft [на Charticulator](https://github.com/microsoft/charticulator) е архивирано; историческите му ръководства не са задължителен или поддържан учебен материал.

## [Тест преди урока](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Запознайте се с гъбите си 🍄

Стартирайте R в директорията на този урок с `ggplot2` и `dplyr` вече инсталирани; вижте [ръководството за настройка и проверка на R](../README.md). Тези хипотетични проби от гъби са за изучаване на анализа, а не за безопасното им разпознаване или определяне дали стават за ядене. Нека ги импортираме:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Отпечатва се таблица с чудесни данни за анализ:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Колоните описват категориите с текст. За да начертаете пропорциите, пребройте редовете във всяка категория; не е нужно да присвоявате произволни числа на имената на категориите. `names()` показва имената на колоните, а не типовете им данни. По подразбиране `read.csv()` заменя тиретата в имената на колоните с точки, затова кодът използва `cap.color` вместо `cap-color`:

```r
names(mushrooms)
```

Резултатът е:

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

Групирайте редовете по колоната `class` и след това използвайте `n()` за да преброите пробите във всяка група:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Отпечатайте новата обобщена таблица `grouped`; първоначалните редове в `mushrooms` остават достъпни:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Ако следвате реда, представен в тази таблица, за да създадете етикетите на категориите клас, можете да направите кръгова диаграма. 

## Кръгова диаграма!

Една **кръгова диаграма** разделя кръга на сектори, пропорционални на броя на наблюденията. Двата класа образуват едно цяло от 8 124 проби: 51,8% са годни за консумация, а 48,2% са отровни. Поставете таблицата до диаграмата, за да не се налага читателите да преценяват стойностите по ъглите на секторите.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Ето кръгова диаграма, показваща пропорциите в тези данни за двата класа гъби. Особено важно е етикетите да са в правилния ред; затова проверете реда, в който е създаден масивът с етикети!

![кръгова диаграма](../../../../../translated_images/bg/pie1-wb.685df063673751f4.webp)

## Пръстеновидни диаграми!

По-интересен визуално вариант на кръговата диаграма е пръстеновидната диаграма — кръгова диаграма с отвор в средата. Нека разгледаме данните си по този начин.

Разгледайте различните местообитания, в които растат гъбите:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Резултатът е:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Тук групирате данните си по местообитание. Посочени са 7 категории, така че използвайте тях като етикети за пръстеновидната си диаграма:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![пръстеновидна диаграма](../../../../../translated_images/bg/donut-wb.34e6fb275da9d834.webp)

Този код използва само ggplot2: стълбовидната диаграма с натрупване се превръща в пръстен при използване на полярни координати. Етикетите и броевете се вземат от една и съща колона за местообитанията.

При седем категории означена хоризонтална стълбовидна диаграма често улеснява сравняването повече от секторите. Поставете таблицата с броя по местообитания до която и да е от диаграмите, за да се виждат стойностите и без да се разчита на цветовете.

След като вече знаете как да групирате данните и да ги представяте като кръгова или пръстеновидна диаграма, можете да разгледате и други видове диаграми. Опитайте вафлена диаграма — друг начин за изследване на количествата.

## Вафлени диаграми!

Вафлената диаграма представя пропорциите като мрежа от квадратчета. Можем да я създадем с вече заредения ggplot2, без да инсталираме друг пакет по време на анализа.

Изберете сегмент от данните си, който да групирате:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Създайте вафлена диаграма, като създадете етикети и след това групирате данните си:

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

Методът на най-големия остатък започва с цели плочки, след което разпределя останалите плочки към най-големите дробни части. Общо 1 000 плочки представляват 100%; отклонението на всяка категория от точния ѝ дял е по-малко от една плочка. Имената на цветовете са свързани с категориите, а не с предполагаем ред на сортиране.

![вафлена диаграма](../../../../../translated_images/bg/waffle.aaa75c5337735a6e.webp)

Упражнихте три начина за представяне на части от едно цяло. Преди да изберете един от тях, проверете дали категориите не се припокриват и дали сборът на броевете им е равен на посочения общ брой. Запазете достъпа до точните стойности и използвайте стълбовидна диаграма, когато прецизното сравнение е по-важно от представянето на частите като цяло.

## 🚀 Предизвикателство

Използвайте ggplot2, за да сравните броя на еднакви категории в кръгова и стълбовидна диаграма. Запазете еднакви етикетите и цветовете на категориите и обяснете коя диаграма улеснява сравняването на малки разлики.

## [Тест след урока](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Преговор и самостоятелно учене

Понякога не е очевидно кога да използвате кръгова, пръстеновидна или вафлена диаграма. Ето няколко статии по темата:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Проучете темата, за да намерите още информация за този труден избор.

## Задание

[Опитайте в Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->