# Руководство по использованию

В этом руководстве приведены примеры и распространённые сценарии использования учебной программы Data Science for Beginners.

## Содержание

- [Как пользоваться этой учебной программой](#how-to-use-this-curriculum)
- [Работа с уроками](#working-with-lessons)
- [Работа с блокнотами Jupyter](#working-with-jupyter-notebooks)
- [Использование приложения для викторин](#using-the-quiz-application)
- [Распространённые сценарии работы](#common-workflows)
- [Советы для самостоятельного обучения](#tips-for-self-learners)
- [Советы для преподавателей](#tips-for-teachers)

## Как пользоваться этой учебной программой

Эта учебная программа рассчитана на гибкое использование и подходит для разных форматов обучения:

- **Самостоятельное обучение**: Изучайте уроки самостоятельно, в удобном для вас темпе
- **Занятия в классе**: Используйте программу как структурированный курс с преподавателем
- **Учебные группы**: Учитесь вместе с другими
- **Формат семинара**: Интенсивные краткосрочные занятия

## Работа с уроками

Структура каждого урока единообразна и помогает добиться наилучших результатов:

### Структура урока

1. **Викторина перед уроком**: Проверьте свои знания
2. **Скетчноут** (Необязательно): наглядное изложение основных понятий
3. **Видео** (Необязательно): дополнительные видеоматериалы
4. **Текст урока**: Основные понятия и пояснения
5. **Блокнот Jupyter**: Практические упражнения по программированию
6. **Задание**: Примените полученные знания на практике
7. **Викторина после урока**: Закрепите полученные знания

### Пример прохождения урока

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

## Работа с блокнотами Jupyter

### Запуск Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Выполнение ячеек блокнота

1. **Выполнить ячейку**: Нажмите `Shift + Enter` или нажмите кнопку «Run»
2. **Выполнить все ячейки**: В JupyterLab выберите «Run» → «Run All Cells»
3. **Перезапустить ядро**: Если возникли проблемы, выберите «Kernel» → «Restart»

### Пример: работа с данными в блокноте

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

### Сохранение работы

- Jupyter автоматически сохраняет изменения через определённые промежутки времени
- Сохранить вручную: нажмите `Ctrl + S` (или `Cmd + S` в macOS)
- Ваши результаты сохраняются в файле `.ipynb` файл

## Использование приложения для викторин

### Запуск приложения для викторин локально

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Прохождение викторин

1. Ссылки на викторины перед уроком находятся в начале каждого урока
2. Ссылки на викторины после урока находятся в конце каждого урока
3. В каждой викторине 3 вопроса
4. Викторины предназначены для закрепления знаний, а не для исчерпывающей проверки

### Нумерация викторин

- Викторины имеют номера от 0 до 39 (Всего 40 викторин)
- Обычно к каждому уроку прилагаются викторины до и после урока
- В URL-адресах викторин указан их номер: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Распространённые сценарии работы

### Сценарий 1: путь для начинающих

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

### Сценарий 2: изучение отдельных тем

Если вас интересует конкретная тема:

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

### Сценарий 3: обучение на проектах

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Сценарий 4: Data Science в облаке

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

В этом учебном треке используется классическое машинное обучение в Azure ML Studio и Azure ML
SDK v2. Генеративный ИИ — отдельная необязательная тема: используйте
[Генеративный ИИ для начинающих](https://github.com/microsoft/generative-ai-for-beginners)
для знакомства с генеративным ИИ и Microsoft Foundry. Это не
обязательное условие для прохождения этих уроков.

## Советы для самостоятельного обучения

### Планируйте обучение

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Практикуйтесь регулярно

- Выделяйте на занятия определённое время каждый день или неделю
- Проходите не менее одного урока в неделю
- Периодически повторяйте предыдущие уроки

### Участвуйте в жизни сообщества

- Присоединитесь к [специальному каналу в Discord](https://aka.ms/foundry/discord)
- Рассказывайте о своих успехах и задавайте вопросы

### Создавайте собственные проекты

После прохождения уроков применяйте полученные знания в личных проектах:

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

## Советы для преподавателей

### Подготовка занятий

1. Ознакомьтесь с файлом [for-teachers.md](for-teachers.md) с подробными рекомендациями
2. Выберите общую среду, например Codespaces, и поддерживаемый инструмент для управления заданиями. Поддержка GitHub Classroom прекращена в августе 2026 года; см. [for-teachers.md](for-teachers.md).
3. Организуйте канал для общения (Discord, Slack или Teams)

### Планирование уроков

**Рекомендуемый план на 10 недель:**

- **Недели 1–2**: Введение (Уроки 1–4)
- **Недели 3–4**: Работа с данными (Уроки 5–8)
- **Недели 5–6**: Визуализация данных (Уроки 9–13)
- **Недели 7–8**: Жизненный цикл Data Science (Уроки 14–16)
- **Неделя 9**: Data Science в облаке (Уроки 17–19)
- **Неделя 10**: Практические приложения и итоговые проекты (Урок 20)

### Запуск Docsify для автономной работы

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Оценивание заданий

- Проверяйте, выполнены ли упражнения в блокнотах студентов
- Проверяйте понимание материала по результатам викторин
- Оценивайте итоговые проекты, опираясь на принципы жизненного цикла Data Science

### Создание заданий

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

## Работа без подключения к сети

### Загрузка ресурсов

Входящие в комплект локальные наборы данных и установленные библиотеки Python можно использовать без подключения к сети. Для работы сайта с документацией по-прежнему требуются ресурсы CDN, а для удалённых блокнотов, видео, викторин на сторонних ресурсах и упражнений Azure нужны отдельные сетевые подключения. Заранее проверьте, как будут работать запланированные занятия без подключения к сети, а не предполагайте, что в клоне есть все необходимые ресурсы.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Локальный запуск документации

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Локальный запуск приложения для викторин

```bash
cd quiz-app
npm run serve
```

## Доступ к переведённым материалам

Материалы доступны более чем на 40 языках:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Структура каждого перевода соответствует структуре английской версии.

## Дополнительные ресурсы

### Продолжите обучение по программам Microsoft

- [Машинное обучение для начинающих](https://github.com/microsoft/ML-For-Beginners): углубите знания о классической регрессии, классификации, кластеризации и оценке моделей после уроков по подготовке данных.
- [ИИ для начинающих](https://github.com/microsoft/AI-For-Beginners): изучите нейронные сети, компьютерное зрение и обработку языка после знакомства с основами работы с данными.
- [Веб-разработка для начинающих](https://github.com/microsoft/Web-Dev-For-Beginners): освойте HTML, CSS и JavaScript, прежде чем расширять интерактивную визуализацию из урока 13.

Это необязательные следующие шаги, а не обязательные условия для прохождения каждого урока. В облачном треке этого курса используется **Azure Machine Learning** для классического машинного обучения на табличных данных, с актуальными рабочими процессами Studio и SDK v2; перехода на другую платформу ИИ не предусмотрено.

### Продолжите обучение

- [Microsoft Learn](https://docs.microsoft.com/learn/) - дополнительные учебные программы
- [Центр для студентов](https://docs.microsoft.com/learn/student-hub) - ресурсы для студентов
- [Microsoft Foundry](https://aka.ms/foundry/forum) - необязательный форум сообщества по ИИ, отдельный от классического учебного трека по Azure ML

### Связанные учебные программы

- [ИИ для начинающих](https://aka.ms/ai-beginners)
- [Машинное обучение для начинающих](https://aka.ms/ml-beginners)
- [Веб-разработка для начинающих](https://aka.ms/webdev-beginners)
- [Генеративный ИИ для начинающих](https://aka.ms/genai-beginners)

## Получение помощи

- Ознакомьтесь с файлом [TROUBLESHOOTING.md](TROUBLESHOOTING.md) с описанием распространённых проблем
- Поиск по [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Присоединитесь к нашему сообществу в [Discord](https://aka.ms/ds4beginners/discord)
- Ознакомьтесь с файлом [CONTRIBUTING.md](CONTRIBUTING.md) чтобы сообщить о проблемах или внести свой вклад

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->