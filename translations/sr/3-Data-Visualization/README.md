# Визуелизације

![пчела на цвету лаванде](../../../translated_images/sr/bee.0aa1d91132b12e3a.webp)
> Фотографија: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Џена Ли</a> на <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Визуелизација података један је од најважнијих задатака научника који се баве подацима. Слика вреди хиљаду речи, а визуелизација вам може помоћи да уочите разне занимљиве појаве у подацима, као што су скокови, издвојене вредности, груписања, тенденције и још много тога, што вам може помоћи да разумете причу коју ваши подаци покушавају да испричају.

У ових пет лекција истражићете податке из природе и креирати занимљиве и лепе визуелизације користећи различите технике.

Припремите [заједничко Python окружење](../INSTALLATION.md) пре отварања бележница (pandas, NumPy, Matplotlib, Seaborn и PyWaffle). Покрените сваку бележницу тако да њен директоријум буде радни директоријум: примери у README датотекама лекција користе `../../data`, док референтне бележнице у `solution` користе `../../../data`. Почетне бележнице које садрже само наслове намерно препуштају анализу вама. За R пакете, радне директоријуме и провере извршавања пратите [упутство за подешавање R-а](R/README.md).

Покрените циљане Python провере из корена репозиторијума помоћу `python -m unittest discover -s 3-Data-Visualization/tests -v`. Оне покрећу четири референтне бележнице, бележницу корелације и блокове кода за Python лекције на енглеском, чувају приказане графиконе у занемареном директоријуму `artifacts`, и проверавају нумеричке резултате. За додатну вежбу из класичног предвиђања, Microsoft-ов курс [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) надовезује се на ове вештине истраживања података.

| Број теме | Тема | Повезана лекција | Аутор |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Визуелизација количина | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Џен Лупер](https://twitter.com/jenlooper)</li><li> [Видуши Гупта](https://github.com/Vidushi-Gupta)</li> <li>[Џаслин Сонди](https://github.com/jasleen101010)</li></ul> |
| 2. | Визуелизација расподеле | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Џен Лупер](https://twitter.com/jenlooper)</li><li> [Видуши Гупта](https://github.com/Vidushi-Gupta)</li> <li>[Џаслин Сонди](https://github.com/jasleen101010)</li></ul> |
| 3. | Визуелизација пропорција | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Џен Лупер](https://twitter.com/jenlooper)</li><li> [Видуши Гупта](https://github.com/Vidushi-Gupta)</li> <li>[Џаслин Сонди](https://github.com/jasleen101010)</li></ul> |
| 4. | Визуелизација односа | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Џен Лупер](https://twitter.com/jenlooper)</li><li> [Видуши Гупта](https://github.com/Vidushi-Gupta)</li> <li>[Џаслин Сонди](https://github.com/jasleen101010)</li></ul> |
| 5. | Креирање смислених визуелизација | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Џен Лупер](https://twitter.com/jenlooper)</li><li> [Видуши Гупта](https://github.com/Vidushi-Gupta)</li> <li>[Џаслин Сонди](https://github.com/jasleen101010)</li></ul> |

## Заслуге

Ове лекције о визуелизацији написане су уз 🌸 захваљујући [Џен Лупер](https://twitter.com/jenlooper), [Џаслин Сонди](https://github.com/jasleen101010) и [Видуши Гупта](https://github.com/Vidushi-Gupta).

🍯 Подаци о производњи меда у САД преузети су из пројекта Џесике Ли на сајту [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Подаци](https://usda.library.cornell.edu/concern/publications/rn301137d) потичу од [Министарства пољопривреде Сједињених Америчких Држава](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Подаци о печуркама Agaricus/и Lepiota преузети су са сајта [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), а изменио их је Хатерас Дантон. Описују хипотетичке узорке који одговарају 23 врсте печурака са листићима, засноване на делу *Водич кроз печурке Северне Америке удружења Audubon* (1981). Оригинални скуп података поклоњен је репозиторијуму UCI Machine Learning Repository 1987. године. Ово је вежба из анализе података, а не водич за препознавање јестивих печурака.

🦆 Подаци о птицама Минесоте преузети су са сајта [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) и прикупљени са [Википедије](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) захваљујући Хани Колинс.

Сви ови скупови података лиценцирани су као [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->