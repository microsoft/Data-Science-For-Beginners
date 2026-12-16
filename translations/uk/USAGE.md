# Посібник користувача

У цьому посібнику наведено приклади та типові сценарії використання навчальної програми Data Science for Beginners.

## Зміст

- [Як користуватися цією навчальною програмою](#how-to-use-this-curriculum)
- [Робота з уроками](#working-with-lessons)
- [Робота з блокнотами Jupyter](#working-with-jupyter-notebooks)
- [Використання застосунку для тестів](#using-the-quiz-application)
- [Типові сценарії роботи](#common-workflows)
- [Поради для самостійного навчання](#tips-for-self-learners)
- [Поради для викладачів](#tips-for-teachers)

## Як користуватися цією навчальною програмою

Ця навчальна програма гнучка й може використовуватися в різний спосіб:

- **Самостійне навчання у власному темпі**: Опрацьовуйте уроки самостійно, у зручному для вас темпі
- **Навчання в класі**: Використовуйте як структурований курс із викладачем
- **Навчальні групи**: Навчайтеся разом з іншими
- **Формат інтенсиву**: Інтенсивне навчання протягом короткого періоду

## Робота з уроками

Кожен урок має однакову структуру, що сприяє ефективному навчанню:

### Структура уроку

1. **Тест перед уроком**: Перевірте свої наявні знання
2. **Скетчнот** (Необов’язково): візуальний огляд основних понять
3. **Відео** (Необов’язково): додаткові відеоматеріали
4. **Текст уроку**: Основні поняття та пояснення
5. **Блокнот Jupyter**: Практичні вправи з програмування
6. **Завдання**: Закріпіть вивчене на практиці
7. **Тест після уроку**: Закріпіть свої знання

### Приклад роботи з уроком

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

## Робота з блокнотами Jupyter

### Запуск Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Виконання комірок блокнота

1. **Виконати комірку**: Натисніть `Shift + Enter` або натисніть кнопку «Run»
2. **Виконати всі комірки**: У JupyterLab виберіть «Run» → «Run All Cells»
3. **Перезапустити ядро**: Якщо виникли проблеми, виберіть «Kernel» → «Restart»

### Приклад: робота з даними в блокноті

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

### Збереження роботи

- Jupyter періодично зберігає зміни автоматично
- Зберегти вручну: натисніть `Ctrl + S` (або `Cmd + S` у macOS)
- Ваші результати зберігаються у `.ipynb` файлі

## Використання застосунку для тестів

### Запуск застосунку для тестів локально

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Проходження тестів

1. Посилання на тести перед уроком розміщено на початку кожного уроку
2. Посилання на тести після уроку розміщено в кінці кожного уроку
3. У кожному тесті 3 запитання
4. Тести призначені для закріплення знань, а не для їх вичерпної перевірки

### Нумерація тестів

- Тести пронумеровано від 0 до 39 (Усього 40 тестів)
- Зазвичай до кожного уроку є тест перед уроком і після нього
- URL-адреси тестів містять їхні номери: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Типові сценарії роботи

### Сценарій 1: шлях для абсолютних початківців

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

### Сценарій 2: навчання за окремими темами

Якщо вас цікавить певна тема:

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

### Сценарій 3: навчання на основі проєктів

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Сценарій 4: хмарна наука про дані

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

У цьому навчальному напрямі використовуються класичне машинне навчання в Azure ML Studio та Azure ML
SDK v2. Генеративний ШІ — це окрема необов’язкова тема: скористайтеся матеріалом
[Генеративний ШІ для початківців](https://github.com/microsoft/generative-ai-for-beginners)
для ознайомлення з генеративним ШІ та Microsoft Foundry. Це не є
обов’язковою умовою для проходження цих уроків.

## Поради для самостійного навчання

### Організуйте навчання

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Практикуйтеся регулярно

- Виділіть певний час для навчання щодня або щотижня
- Проходьте щонайменше один урок на тиждень
- Час від часу повторюйте попередні уроки

### Долучайтеся до спільноти

- Приєднуйтеся до [окремого каналу Discord](https://aka.ms/foundry/discord)
- Діліться своїми успіхами та ставте запитання

### Створюйте власні проєкти

Після проходження уроків застосовуйте вивчене у власних проєктах:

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

## Поради для викладачів

### Підготовка класу

1. Перегляньте [for-teachers.md](for-teachers.md) щоб отримати докладні рекомендації
2. Виберіть спільне середовище, наприклад Codespaces, і підтримуваний засіб керування завданнями. Підтримку GitHub Classroom припинено в серпні 2026 року; див. [for-teachers.md](for-teachers.md).
3. Створіть канал для спілкування (Discord, Slack або Teams)

### Планування уроків

**Рекомендований розклад на 10 тижнів:**

- **Тижні 1–2**: Вступ (Уроки 1–4)
- **Тижні 3–4**: Робота з даними (Уроки 5–8)
- **Тижні 5–6**: Візуалізація даних (Уроки 9–13)
- **Тижні 7–8**: Життєвий цикл науки про дані (Уроки 14–16)
- **Тиждень 9**: Хмарна наука про дані (Уроки 17–19)
- **Тиждень 10**: Застосування в реальному світі та підсумкові проєкти (Урок 20)

### Запуск Docsify для роботи офлайн

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Оцінювання завдань

- Перевіряйте, чи виконали учні вправи у своїх блокнотах
- Перевіряйте розуміння матеріалу за результатами тестів
- Оцінюйте підсумкові проєкти, застосовуючи принципи життєвого циклу науки про дані

### Створення завдань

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

## Робота офлайн

### Завантаження ресурсів

Вбудовані локальні набори даних і встановлені бібліотеки Python можна використовувати без підключення до мережі. Вебсайт документації й надалі завантажує ресурси з CDN, а для віддалених блокнотів, відео, тестів на сторонніх сайтах і вправ Azure потрібне окреме підключення до мережі. Заздалегідь перевірте заплановані заняття в офлайн-режимі, а не припускайте, що клон репозиторію містить усі ресурси.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Запуск документації локально

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Запуск застосунку для тестів локально

```bash
cd quiz-app
npm run serve
```

## Доступ до перекладених матеріалів

Переклади доступні понад 40 мовами:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Структура кожного перекладу відповідає англомовній версії.

## Додаткові ресурси

### Продовжуйте навчання за програмами Microsoft

- [Машинне навчання для початківців](https://github.com/microsoft/ML-For-Beginners): поглибте знання класичної регресії, класифікації, кластеризації та оцінювання моделей після уроків про підготовку даних.
- [ШІ для початківців](https://github.com/microsoft/AI-For-Beginners): вивчайте нейронні мережі, комп’ютерний зір і обробку мови після ознайомлення з основами робочого процесу обробки даних.
- [Веброзробка для початківців](https://github.com/microsoft/Web-Dev-For-Beginners): опануйте HTML, CSS і JavaScript, перш ніж розширювати інтерактивну візуалізацію з уроку 13.

Це необов’язкові наступні кроки, а не обов’язкові умови для кожного уроку. У хмарному напрямі цього курсу й надалі використовується **Azure Machine Learning** для класичного машинного навчання на табличних даних із сучасними сценаріями роботи в Studio та SDK v2; перехід на іншу платформу ШІ не передбачається.

### Продовжуйте навчання

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Додаткові навчальні траєкторії
- [Центр для учнів і студентів](https://docs.microsoft.com/learn/student-hub) - Ресурси для учнів і студентів
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Необов’язковий форум спільноти зі ШІ, окремий від присвяченого класичному Azure ML напряму цього курсу

### Пов’язані навчальні програми

- [ШІ для початківців](https://aka.ms/ai-beginners)
- [Машинне навчання для початківців](https://aka.ms/ml-beginners)
- [Веброзробка для початківців](https://aka.ms/webdev-beginners)
- [Генеративний ШІ для початківців](https://aka.ms/genai-beginners)

## Отримання допомоги

- Перегляньте файл [TROUBLESHOOTING.md](TROUBLESHOOTING.md) щоб знайти рішення поширених проблем
- Шукайте в [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Приєднуйтеся до нашого [Discord](https://aka.ms/ds4beginners/discord)
- Перегляньте файл [CONTRIBUTING.md](CONTRIBUTING.md) щоб повідомити про проблеми або зробити внесок

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->