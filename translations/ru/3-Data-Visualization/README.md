# Визуализация данных

![пчела на цветке лаванды](../../../translated_images/ru/bee.0aa1d91132b12e3a.webp)
> Фото: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> на <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Визуализация данных — одна из важнейших задач специалиста по данным. Изображение стоит тысячи слов, а визуализация помогает выявить самые разные интересные особенности данных: всплески, выбросы, группы, тенденции и многое другое. Это позволяет понять, какую историю рассказывают ваши данные.

В этих пяти уроках вы изучите данные о природе и создадите интересные и красивые визуализации с помощью различных методов.

Настройте [общую среду Python](../INSTALLATION.md) перед открытием блокнотов (pandas, NumPy, Matplotlib, Seaborn и PyWaffle). Запускайте каждый блокнот, указав его собственную директорию в качестве рабочей: в примерах README к урокам используется `../../data`, а в справочных блокнотах из `solution` используется `../../../data`. Стартовые блокноты, содержащие только заголовки, намеренно оставляют анализ на ваше усмотрение. Сведения о пакетах R, рабочих директориях и проверках выполнения см. в [руководстве по настройке R](R/README.md).

Запустите выборочные проверки Python из корневой директории репозитория с помощью `python -m unittest discover -s 3-Data-Visualization/tests -v`. Они выполняют четыре справочных блокнота, блокнот с корреляциями и блоки кода Python из уроков на английском языке, сохраняют построенные графики в игнорируемую Git директорию `artifacts`и проверяют численные результаты. Чтобы попрактиковаться в классическом прогнозировании, изучите курс Microsoft [«Машинное обучение для начинающих»](https://github.com/microsoft/ML-For-Beginners) , развивающий навыки исследования данных.

| Номер темы | Тема | Урок | Автор |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Визуализация величин | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Визуализация распределения | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Визуализация долей | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Визуализация взаимосвязей | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Создание содержательных визуализаций | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Благодарности

Эти уроки по визуализации подготовили с 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) и [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Данные о производстве мёда в США взяты из проекта Jessica Li на сайте [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [данные](https://usda.library.cornell.edu/concern/publications/rn301137d) получены от [Министерства сельского хозяйства США](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Грибы Agaricus/и Lepiota: данные взяты с сайта [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), их пересмотрел Hatteras Dunton. В них описаны гипотетические образцы, соответствующие 23 видам пластинчатых грибов, на основе книги *«Полевой справочник Одюбона по грибам Северной Америки»* (1981). Исходный набор данных был передан в репозиторий машинного обучения UCI в 1987 году. Это упражнение по анализу данных, а не руководство по определению съедобных грибов.

🦆 Данные о птицах Миннесоты взяты с сайта [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) и собраны с сайта [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) Hannah Collins.

Все эти наборы данных распространяются по лицензии [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->