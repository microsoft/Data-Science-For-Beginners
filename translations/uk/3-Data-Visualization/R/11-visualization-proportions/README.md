# Візуалізація пропорцій

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/uk/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Візуалізація пропорцій — _Скетчнот від [@nitya](https://twitter.com/nitya)_ |

У цьому уроці ви візуалізуєте **пропорції**: кількість категорій, поділену на загальну кількість спостережень. Набір даних про гриби Agaricus/Lepiota містить 8 124 гіпотетичні зразки з 23 стовпцями. Кількість рядків не є кількістю окремих видів і не слугує оцінкою їхньої поширеності в природі.

Ці зразки призначені для вивчення аналізу даних, а не для визначення того, чи безпечно їсти справжній гриб. Ви порівняєте три способи відображення частин цілого:

- Кругові діаграми 🥧
- Кільцеві діаграми 🍩
- Вафельні діаграми 🧇

> 💡 Використайте приклади ggplot2 з цього уроку, щоб дослідити набір даних про гриби. Репозиторій Microsoft [Charticulator](https://github.com/microsoft/charticulator) архівовано; його навчальні матеріали є історичними й не є обов’язковою або підтримуваною програмою навчання.

## [Тест перед лекцією](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Познайомтеся з грибами 🍄

Запустіть R у каталозі цього уроку за допомогою `ggplot2` і `dplyr` який уже встановлено; див. посібник із [налаштування та перевірки R](../README.md). Ці гіпотетичні зразки грибів призначені для навчання аналізу, а не безпечного визначення грибів чи їхньої їстівності. Імпортуймо їх:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Виводиться таблиця з чудовими даними для аналізу:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Стовпці містять текстові назви категорій. Щоб побудувати діаграму пропорцій, підрахуйте кількість рядків у кожній категорії; не потрібно призначати довільні числа назвам категорій. `names()` перелічує назви стовпців, а не їхні типи даних. За замовчуванням `read.csv()` замінює дефіси в назвах стовпців крапками, тому в коді використовується `cap.color` замість `cap-color`:

```r
names(mushrooms)
```

Результат:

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

Згрупуйте рядки за стовпцем `class` , а потім скористайтеся `n()` для підрахунку зразків у кожній групі:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Виведіть нове зведення `grouped`; початкові рядки в `mushrooms` залишаються доступними:

```r
print(grouped)
```


| клас | кількість |
| --------- | --------- |
| Їстівні | 4208 |
| Отруйні| 3916 |



Якщо створити мітки категорій класу в порядку, наведеному в цій таблиці, можна побудувати кругову діаграму. 

## Кругові діаграми!

Кругова діаграма **ділить коло на сектори, пропорційні кількості. Два класи разом становлять 8 124 зразки: 51,8% їстівних і 48,2% отруйних. Залиште таблицю поруч із діаграмою, щоб читачам не доводилося оцінювати значення за кутами секторів.** Вуаля — кругова діаграма показує пропорції цих даних для двох класів грибів. Тут особливо важливо правильно впорядкувати мітки, тож обов’язково перевірте порядок, у якому створено масив міток

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Вуаля — кругова діаграма, що показує пропорції цих даних для двох класів грибів. Тут особливо важливо правильно впорядкувати мітки, тож обов’язково перевірте порядок, у якому створено масив міток!

![кругова діаграма](../../../../../translated_images/uk/pie1-wb.685df063673751f4.webp)

## Кільцеві діаграми!

Кільцева діаграма — це дещо цікавіший візуально різновид кругової діаграми з отвором посередині. Розгляньмо наші дані за допомогою цього способу.

Подивіться на різні середовища, у яких ростуть гриби:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Результат:

| середовище| кількість |
| --------- | --------- |
| Трави    | 2148 |
| Листя| 832 |
| Луки    | 292 |
| Стежки| 1144 |
| Міські території    | 368 |
| Відходи| 192 |
| Деревина| 3148 |


Тут дані згруповано за середовищем існування. У списку є 7 категорій — використайте їх як мітки для кільцевої діаграми:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![кільцева діаграма](../../../../../translated_images/uk/donut-wb.34e6fb275da9d834.webp)

У цьому коді використовується лише ggplot2: стовпчик із накопиченням перетворюється на кільце в полярних координатах. Мітки беруться з того самого стовпця середовища, що й кількості.

Для семи категорій горизонтальна стовпчикова діаграма з мітками часто дає змогу легше порівнювати значення, ніж сектори. Залиште таблицю кількості грибів за середовищем поруч із будь-якою з діаграм, щоб значення були доступні без орієнтації на колір.

Тепер, коли ви знаєте, як групувати дані та відображати їх за допомогою кругової чи кільцевої діаграми, можна дослідити інші типи діаграм. Спробуйте вафельну діаграму — це ще один спосіб дослідження кількості.

## Вафельні діаграми!

Вафельна діаграма показує пропорції у вигляді сітки з квадратів. Її можна створити за допомогою вже завантаженого ggplot2, не встановлюючи під час аналізу додаткових пакунків.

Виберіть сегмент даних для групування:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Створіть вафельну діаграму: сформуйте мітки, а потім згрупуйте дані:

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

Метод найбільших остач спочатку розподіляє цілі плитки, а потім віддає решту плиток категоріям із найбільшими дробовими частками. Усі 1 000 плиток разом становлять 100%; відхилення частки кожної категорії від точного значення менше за одну плитку. Назви кольорів прив’язані до категорій, а не до припущеного порядку сортування.

![вафельна діаграма](../../../../../translated_images/uk/waffle.aaa75c5337735a6e.webp)

Ви спробували три способи відображення частин цілого. Перш ніж обрати один із них, переконайтеся, що категорії не перетинаються, а їхні кількості в сумі дорівнюють зазначеному підсумку. Зберігайте доступ до точних кількостей і використовуйте стовпчикову діаграму, якщо точне порівняння важливіше за відображення частин цілого.

## 🚀 Завдання

За допомогою ggplot2 порівняйте ті самі кількості за категоріями на круговій і стовпчиковій діаграмах. Використовуйте однакові мітки й кольори для категорій та поясніть, на якій діаграмі легше порівнювати невеликі відмінності.

## [Тест після лекції](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Повторення та самостійне навчання

Іноді неочевидно, коли варто використовувати кругову, кільцеву чи вафельну діаграму. Ось кілька статей на цю тему:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Пошукайте додаткову інформацію, щоб краще розібратися в цьому непростому виборі.

## Завдання

[Спробуйте в Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->