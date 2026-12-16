# Візуалізація пропорцій

|![ Ескіtchnote by [(@sketchthedoзи)](https://sketchthedocs.dev) ](../../../../translated_images/uk/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Візуалізація пропорцій — _скетчнот від [@nitya](https://twitter.com/nitya)_ |

У цьому уроці ви візуалізуєте **пропорції**: кількості категорій, поділені на загальну кількість спостережень. Набір даних про гриби Agaricus/Lepiota містить 8 124 гіпотетичні зразки з 23 стовпцями. Кількість рядків не є кількістю унікальних видів і не оцінює їхню чисельність у природі.

Ці зразки призначені для вивчення аналізу даних, а не для визначення того, чи безпечно їсти справжній гриб. Ви порівняєте три способи відображення частин цілого:

- Кругові діаграми 🥧
- Кільцеві діаграми 🍩
- Вафельні діаграми 🧇

> 💡 Скористайтеся прикладами Matplotlib і PyWaffle з цього уроку, щоб дослідити набір даних про гриби. Репозиторій Microsoft [Charticulator](https://github.com/microsoft/charticulator) архівовано; його навчальні матеріали застаріли й не є обов’язковою чи підтримуваною програмою навчання.

## [Тест перед лекцією](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Познайомтеся зі своїми грибами 🍄

Гриби дуже цікаві. Імпортуймо набір даних, щоб його дослідити:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Виводиться таблиця з чудовими даними для аналізу:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Стовпці містять назви категорій у текстовому вигляді. Щоб побудувати діаграму пропорцій, підрахуйте рядки в кожній категорії; не потрібно присвоювати назвам категорій довільні числа. У навчальному середовищі курсу з pandas 2.3 для цих текстових стовпців використовується тип `object` dtype (тип даних):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Результат:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

У новіших версіях pandas замість цього може визначатися спеціальний тип string, тому наведений вище список може відрізнятися. Наведене нижче необов’язкове перетворення змінює визначений тип текстових стовпців на `category` dtype; кроки підрахунку працюють як із текстовими, так і з категоріальними стовпцями.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` це нове зведення, згруповане за категорією їстівності/та отруйності; початкові рядки в `mushrooms` залишаються доступними. `count()` підраховує непорожні значення в кожному стовпці. У цьому випадку ці підрахунки збігаються, оскільки в стовпцях, використаних для цих діаграм, немає пропущених значень.


| Клас | Кількість зразків | Частка від 8 124 зразків |
| --- | ---: | ---: |
| Їстівні | 4,208 | 51.8% |
| Отруйні | 3,916 | 48.2% |

У цій компактній таблиці наведено підрахунки, використані нижче. У вихідному `population` стовпці містяться назви категорій, наприклад «Scattered»; `edibleclass['population']` містить **кількість непорожніх значень**, а не виміряну чисельність грибів у природі.

Якщо створити мітки категорій класу в порядку, наведеному в цій таблиці, можна побудувати кругову діаграму:

## Кругові діаграми!

К **ругова діаграма** розділяє коло на сектори, пропорційні підрахованим значенням. Використовуйте взаємовиключні категорії, які разом становлять указане ціле. Залиште поруч із діаграмою таблицю підрахунків, щоб читачам не доводилося оцінювати значення за кутами секторів.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Вуаля, кругова діаграма, що показує пропорції цих даних для двох класів грибів. Дуже важливо правильно впорядкувати мітки, особливо тут, тому обов’язково перевірте порядок створення масиву міток!

![кругова діаграма](../../../../translated_images/uk/pie1-wb.e201f2fcc3354131.webp)

## Кільцеві діаграми!

Кільцева діаграма — це дещо цікавіший візуально різновид кругової діаграми з отвором посередині. Розгляньмо наші дані за допомогою цього способу.

Погляньте на різні середовища, у яких ростуть гриби:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Тут дані групуються за середовищем існування. У списку є 7 категорій, тож використайте їх як мітки кільцевої діаграми:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![кільцева діаграма](../../../../translated_images/uk/donut-wb.be3c12a22712302b.webp)

Цей код накладає біле коло на центр кругової діаграми. Змініть `0.40` щоб налаштувати радіус отвору, а не самі пропорції. Для семи категорій підписана горизонтальна стовпчикова діаграма часто полегшує порівняння краще, ніж сектори.

Кільцеві діаграми можна налаштовувати різними способами, зокрема змінювати мітки. Мітки, зокрема, можна виділити, щоб їх було легше читати. Докладніше дивіться в [документації](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Тепер ви знаєте, як групувати дані й відображати їх круговою або кільцевою діаграмою. Можна дослідити й інші типи діаграм. Спробуйте вафельну діаграму — це ще один спосіб дослідження кількості.

## Вафельні діаграми!

«Вафельна» діаграма відображає пропорції у вигляді сітки з квадратів. Скористайтеся [PyWaffle](https://pywaffle.readthedocs.io/) зі [спільного середовища курсу](../../INSTALLATION.md); підготуйте його до відкриття ноутбука, а не встановлюйте пакети в комірках аналізу.

Виберіть сегмент даних для групування:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Створіть вафельну діаграму: визначте мітки, а потім згрупуйте дані:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Кожна з 1 000 плиток відповідає приблизно 0,1% спостережень. Округлення точних квот униз і розподіл решти плиток за найбільшими дробовими залишками дають рівно 1 000 плиток; частка кожної категорії відрізняється від точного значення менш ніж на одну плитку. Мітки й кольори відповідають однаковому індексу категорії, тому вони не можуть непомітно розійтися. Ці гіпотетичні зразки призначені для аналізу, а не для визначення їстівності грибів.

![вафельна діаграма](../../../../translated_images/uk/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle також підтримує піктограми з вбудованих ресурсів Font Awesome; доступні піктограми залежать від установленої версії. Якщо використовуєте піктограми, зберігайте їхній розмір однаковим і наводьте кількості або відсотки текстом, а не покладайтеся лише на колір.

Ви спробували три способи відображення частин цілого. Перш ніж вибрати один із них, переконайтеся, що категорії не перетинаються, а їхні кількості в сумі дорівнюють указаному підсумку. Наводьте точні кількості й використовуйте стовпчикову діаграму, коли точне порівняння важливіше за відображення частин цілого.

## 🚀 Завдання

За допомогою Matplotlib порівняйте ті самі кількості категорій на круговій і стовпчиковій діаграмах. Зберігайте однакові мітки й кольори категорій та поясніть, на якій діаграмі легше порівнювати невеликі відмінності.

## [Тест після лекції](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Повторення та самостійне навчання

Іноді неочевидно, коли використовувати кругову, кільцеву чи вафельну діаграму. Ось кілька статей на цю тему:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Пошукайте додаткову інформацію, щоб ухвалити це непросте рішення.

## Завдання

[Спробуйте в Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->