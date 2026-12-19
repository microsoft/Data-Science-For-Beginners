# Візуалізації

![бджола на квітці лаванди](../../../translated_images/uk/bee.0aa1d91132b12e3a.webp)
> Фото: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> на <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Візуалізація даних — одне з найважливіших завдань фахівця з аналізу даних. Зображення варті тисячі слів, а візуалізація може допомогти виявити всілякі цікаві особливості ваших даних, як-от сплески, викиди, групування, тенденції тощо, і зрозуміти, яку історію розповідають ваші дані.

У цих п’яти уроках ви дослідите дані, отримані з природи, і створите цікаві та красиві візуалізації за допомогою різних методів.

Підготуйте [спільне середовище Python](../INSTALLATION.md) перед відкриттям ноутбуків (pandas, NumPy, Matplotlib, Seaborn і PyWaffle). Запускайте кожен ноутбук, використовуючи його власну директорію як робочу: у прикладах README до уроків використовується `../../data`, тоді як у довідкових ноутбуках у `solution` використовується `../../../data`. У стартових ноутбуках, що містять лише заголовки, аналіз навмисно залишено вам. Щоб дізнатися про пакети R, робочі директорії та перевірки виконання, дотримуйтеся [посібника з налаштування R](R/README.md).

Запускайте цільові перевірки Python з кореневої директорії репозиторію за допомогою `python -m unittest discover -s 3-Data-Visualization/tests -v`. Вони виконують чотири довідкові ноутбуки, ноутбук про кореляцію та фрагменти коду Python з англомовних уроків, зберігають відтворені графіки в ігнорованій `artifacts`, а також перевіряють числові результати. Щоб додатково попрактикуватися з класичним прогнозуванням, ознайомтеся з курсом Microsoft [«Машинне навчання для початківців»](https://github.com/microsoft/ML-For-Beginners) , який розвиває навички дослідження даних.

| Номер теми | Тема | Пов’язаний урок | Автор |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Візуалізація кількісних значень | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Візуалізація розподілу | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Візуалізація пропорцій | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Візуалізація взаємозв’язків | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Створення змістовних візуалізацій | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Подяки

Ці уроки з візуалізації написали 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) і [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Дані про виробництво меду у США взято з проєкту Джессіки Лі на [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Ці [дані](https://usda.library.cornell.edu/concern/publications/rn301137d) походять від [Міністерства сільського господарства США](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Дані про гриби Agaricus/і Lepiota взято з [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), їх переглянув Hatteras Dunton. Вони описують гіпотетичні зразки 23 видів пластинчастих грибів на основі книги *«Польовий довідник Товариства Одюбона з грибів Північної Америки»* (1981). Початковий набір даних передали до Репозиторію машинного навчання UCI у 1987 році. Це вправа з аналізу, а не посібник із визначення їстівних грибів.

🦆 Дані про птахів Міннесоти взято з [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) зібрано зі [Вікіпедії](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) Ганною Коллінз.

Усі ці набори даних ліцензовано за умовами [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->