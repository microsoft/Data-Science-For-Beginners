# Ръководство за употреба

Това ръководство съдържа примери и често срещани работни процеси за използване на учебната програма „Наука за данните за начинаещи“.

## Съдържание

- [Как да използвате тази учебна програма](#how-to-use-this-curriculum)
- [Работа с уроците](#working-with-lessons)
- [Работа с бележници Jupyter](#working-with-jupyter-notebooks)
- [Използване на приложението за тестове](#using-the-quiz-application)
- [Често срещани работни процеси](#common-workflows)
- [Съвети за самостоятелно обучение](#tips-for-self-learners)
- [Съвети за преподаватели](#tips-for-teachers)

## Как да използвате тази учебна програма

Тази учебна програма е гъвкава и може да се използва по няколко начина:

- **Самостоятелно обучение**: Преминавайте през уроците самостоятелно със собствено темпо
- **Обучение в клас**: Използвайте я като структуриран курс с насочвано обучение
- **Учебни групи**: Учете съвместно с други участници
- **Формат на семинар**: Интензивни краткосрочни учебни занимания

## Работа с уроците

Всеки урок следва последователна структура, за да осигури максимално ефективно обучение:

### Структура на урока

1. **Тест преди урока**: Проверете какво вече знаете
2. **Визуална бележка** (Незадължително): визуално обобщение на основните понятия
3. **Видео** (Незадължително): допълнително видео съдържание
4. **Писмен урок**: Основни понятия и обяснения
5. **Бележник Jupyter**: Практически упражнения по програмиране
6. **Задача**: Упражнете наученото
7. **Тест след урока**: Затвърдете знанията си

### Примерен работен процес за урок

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Работа с бележници Jupyter

### Стартиране на Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Изпълнение на клетки в бележника

1. **Изпълнение на клетка**: Натиснете `Shift + Enter` или щракнете върху бутона „Run“
2. **Изпълнение на всички клетки**: В JupyterLab изберете „Run“ → „Run All Cells“
3. **Рестартиране на ядрото**: Ако срещнете проблеми, изберете „Kernel“ → „Restart“

### Пример: работа с данни в бележник

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Запазване на работата ви

- Jupyter запазва автоматично през определени интервали
- За ръчно запазване натиснете `Ctrl + S` (или `Cmd + S` в macOS)
- Напредъкът ви се запазва във файла `.ipynb` файл

## Използване на приложението за тестове

### Стартиране на приложението за тестове локално

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Попълване на тестове

1. Връзките към тестовете преди урока се намират в началото на всеки урок
2. Връзките към тестовете след урока се намират в края на всеки урок
3. Всеки тест съдържа 3 въпроса
4. Тестовете са предназначени да затвърдят наученото, а не да проверят знанията ви изчерпателно

### Номерация на тестовете

- Тестовете са номерирани от 0 до 39 (Общо 40 теста)
- Обикновено всеки урок има тест преди и след него
- URL адресите на тестовете съдържат номера на теста: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Често срещани работни процеси

### Работен процес 1: път за напълно начинаещи

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### Работен процес 2: обучение по конкретна тема

Ако се интересувате от конкретна тема:

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### Работен процес 3: обучение, базирано на проекти

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Работен процес 4: наука за данните в облака

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Тази учебна пътека използва класическо машинно обучение в Azure ML Studio и Azure ML
SDK v2. Генеративният ИИ е отделна незадължителна тема: използвайте
[Генеративен ИИ за начинаещи](https://github.com/microsoft/generative-ai-for-beginners)
за въведение в генеративния ИИ и Microsoft Foundry. Това не е
предварително условие за преминаване на тези уроци.

## Съвети за самостоятелно обучение

### Организирайте се

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Упражнявайте се редовно

- Отделяйте специално време всеки ден или седмица
- Преминавайте поне по един урок седмично
- Периодично преглеждайте предишните уроци

### Общувайте с общността

- Присъединете се към [специалния канал в Discord](https://aka.ms/foundry/discord)
- Споделяйте напредъка си и задавайте въпроси

### Създавайте свои проекти

След като преминете уроците, приложете наученото в лични проекти:

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Съвети за преподаватели

### Подготовка на класната стая

1. Прегледайте [for-teachers.md](for-teachers.md) за подробни указания
2. Изберете споделена среда, например Codespaces, и поддържан инструмент за управление на заданията. Поддръжката на GitHub Classroom беше прекратена през август 2026 г.; вижте [for-teachers.md](for-teachers.md).
3. Създайте канал за комуникация (Discord, Slack или Teams)

### Планиране на уроците

**Примерен график за 10 седмици:**

- **Седмици 1–2**: Въведение (Уроци 1–4)
- **Седмици 3–4**: Работа с данни (Уроци 5–8)
- **Седмици 5–6**: Визуализация на данни (Уроци 9–13)
- **Седмици 7–8**: Жизнен цикъл на науката за данните (Уроци 14–16)
- **Седмица 9**: Наука за данните в облака (Уроци 17–19)
- **Седмица 10**: Приложения от реалния свят и финални проекти (Урок 20)

### Стартиране на Docsify за офлайн достъп

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Оценяване на заданията

- Прегледайте бележниците на учениците и проверете дали упражненията са изпълнени
- Проверете разбирането чрез резултатите от тестовете
- Оценете финалните проекти, като използвате принципите на жизнения цикъл на науката за данните

### Създаване на задания

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Работа офлайн

### Изтегляне на ресурсите

Пакетните локални набори от данни и инсталираните библиотеки на Python могат да се използват без мрежова връзка. Документационният сайт все така зарежда ресурси от CDN, а отдалечените бележници, видеоклиповете, тестовете, хоствани на други места, и упражненията за Azure имат отделни изисквания за мрежова връзка. Предварително проверете планираните за класната стая дейности офлайн, вместо да приемате, че клонираното хранилище съдържа всички ресурси.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Стартиране на документацията локално

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Стартиране на приложението за тестове локално

```bash
cd quiz-app
npm run serve
```

## Достъп до преведено съдържание

Преводи се предлагат на над 40 езика:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Всеки превод запазва същата структура като английската версия.

## Допълнителни ресурси

### Продължете с учебните програми на Microsoft

- [Машинно обучение за начинаещи](https://github.com/microsoft/ML-For-Beginners): задълбочете знанията си за класическата регресия, класификация, клъстеризация и оценяване на модели след уроците за подготовка на данни.
- [ИИ за начинаещи](https://github.com/microsoft/AI-For-Beginners): разгледайте невронните мрежи, компютърното зрение и обработката на език, след като усвоите основния работен процес с данни.
- [Уеб разработка за начинаещи](https://github.com/microsoft/Web-Dev-For-Beginners): придобийте умения по HTML, CSS и JavaScript, преди да надграждате интерактивната визуализация от урок 13.

Това са незадължителни следващи стъпки, а не предварителни условия за всеки урок. Облачната пътека в този курс продължава да използва **Azure Machine Learning** за класическо машинно обучение с таблични данни, като използва актуалните работни процеси в Studio и SDK v2; тя не преминава към друга платформа за ИИ.

### Продължете обучението

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Допълнителни учебни пътеки
- [Център за ученици](https://docs.microsoft.com/learn/student-hub) - Ресурси за ученици
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Незадължителен форум на общността за ИИ, отделен от курса по класическото машинно обучение в Azure

### Свързани учебни програми

- [ИИ за начинаещи](https://aka.ms/ai-beginners)
- [Машинно обучение за начинаещи](https://aka.ms/ml-beginners)
- [Уеб разработка за начинаещи](https://aka.ms/webdev-beginners)
- [Генеративен ИИ за начинаещи](https://aka.ms/genai-beginners)

## Получаване на помощ

- Вижте [TROUBLESHOOTING.md](TROUBLESHOOTING.md) за често срещани проблеми
- Потърсете в [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Присъединете се към нашия [Discord](https://aka.ms/ds4beginners/discord)
- Прегледайте [CONTRIBUTING.md](CONTRIBUTING.md) за да съобщите за проблеми или да допринесете

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->