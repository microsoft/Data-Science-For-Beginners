# Визуализации

![пчела върху цвят от лавандула](../../../translated_images/bg/bee.0aa1d91132b12e3a.webp)
> Снимка от <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> на <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Визуализирането на данни е една от най-важните задачи на специалиста по данни. Едно изображение може да каже повече от хиляда думи, а визуализацията може да ви помогне да откриете най-различни интересни особености в данните си, като пикове, отклонения, групирания, тенденции и други, които да ви помогнат да разберете историята, която данните ви разказват.

В тези пет урока ще разгледате данни от природата и ще създадете интересни и красиви визуализации с помощта на различни техники.

Подгответе [споделената среда на Python](../INSTALLATION.md) преди да отворите тетрадките (pandas, NumPy, Matplotlib, Seaborn и PyWaffle). Стартирайте всяка тетрадка, като зададете нейната директория за работна директория: примерите в README файловете на уроците използват `../../data`, докато справочните тетрадки в `solution` използват `../../../data`. Стартовите тетрадки, съдържащи само заглавия, умишлено оставят анализа на вас. За пакетите на R, работните директории и проверките на изпълнението следвайте [ръководството за настройка на R](R/README.md).

Стартирайте целевите проверки на Python от основната директория на хранилището с `python -m unittest discover -s 3-Data-Visualization/tests -v`. Те изпълняват четирите справочни тетрадки, тетрадката за корелация и кодовите блокове на уроците по Python на английски, записват генерираните графики в папката, изключена от контрола на версиите `artifacts`на Microsoft [Машинно обучение за начинаещи](https://github.com/microsoft/ML-For-Beginners) надгражда тези умения за изследване на данни.

| Номер на тема | Тема | Свързан урок | Автор |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Визуализиране на величини | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Визуализиране на разпределения | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Визуализиране на пропорции | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Визуализиране на зависимости | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Създаване на смислени визуализации | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Благодарности

Тези уроци за визуализация са написани с 🌸 от [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) и [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Данните за производството на мед в САЩ са взети от проекта на Jessica Li в [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Данните [са](https://usda.library.cornell.edu/concern/publications/rn301137d) извлечени от [Министерството на земеделието на Съединените щати](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Гъбите Agaricus/и Lepiota в набора от данни са взети от [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), преработен от Hatteras Dunton. Той описва хипотетични образци, съответстващи на 23 вида ламеларни гъби, въз основа на *Полевия справочник на Audubon Society за гъбите в Северна Америка* (1981). Първоначалният набор от данни е дарен на хранилището UCI Machine Learning Repository през 1987 г. Това е упражнение за анализ, а не ръководство за разпознаване на ядливи гъби.

🦆 Данните за птиците в Минесота са от [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) извлечени от [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) от Hannah Collins.

Всички тези набори от данни са лицензирани под [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->