# Водич за употребу

Овај водич садржи примере и уобичајене токове рада за коришћење наставног плана „Наука о подацима за почетнике“.

## Садржај

- [Како користити овај наставни план](#how-to-use-this-curriculum)
- [Рад са лекцијама](#working-with-lessons)
- [Рад са Jupyter бележницама](#working-with-jupyter-notebooks)
- [Коришћење апликације за квизове](#using-the-quiz-application)
- [Уобичајени токови рада](#common-workflows)
- [Савети за самостално учење](#tips-for-self-learners)
- [Савети за наставнике](#tips-for-teachers)

## Како користити овај наставни план

Овај наставни план је осмишљен тако да буде флексибилан и може се користити на више начина:

- **Самостално учење**: Самостално обрађујте лекције сопственим темпом
- **Настава у учионици**: Користите га као структуриран курс уз вођену наставу
- **Групе за учење**: Учите заједно са вршњацима
- **Формат радионице**: Интензивне краткорочне сесије учења

## Рад са лекцијама

Свака лекција има доследну структуру која омогућава максимално учење:

### Структура лекције

1. **Квиз пре лекције**: Проверите своје постојеће знање
2. **Скетчнотација** (Опционо): визуелни сажетак кључних појмова
3. **Видео** (Опционо): додатни видео-садржај
4. **Писана лекција**: Кључни појмови и објашњења
5. **Jupyter бележница**: Практичне вежбе програмирања
6. **Задатак**: Примените научено
7. **Квиз после лекције**: Учврстите своје разумевање

### Пример тока рада за лекцију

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

## Рад са Jupyter бележницама

### Покретање Jupyter-а

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Покретање ћелија бележнице

1. **Извршите ћелију**: Притисните `Shift + Enter` или кликните на дугме „Run“
2. **Извршите све ћелије**: У JupyterLab-у изаберите „Run“ → „Run All Cells“
3. **Поново покрените језгро**: Изаберите „Kernel“ → „Restart“ ако наиђете на проблеме

### Пример: рад са подацима у бележници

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

### Чување рада

- Jupyter аутоматски чува у редовним интервалима
- Ручно сачувајте: притисните `Ctrl + S` (или `Cmd + S` на macOS-у)
- Ваш напредак се чува у датотеци `.ipynb` датотека

## Коришћење апликације за квизове

### Локално покретање апликације за квизове

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Решавање квизова

1. Квизови пре лекције налазе се на врху сваке лекције
2. Квизови после лекције налазе се на дну сваке лекције
3. Сваки квиз има 3 питања
4. Квизови су осмишљени да учврсте знање, а не да га исцрпно провере

### Нумерисање квизова

- Квизови су нумерисани од 0 до 39 (Укупно 40 квизова)
- Свака лекција обично има квиз пре и после лекције
- URL адресе квизова садрже број квиза: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Уобичајени токови рада

### Ток рада 1: пут за потпуне почетнике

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

### Ток рада 2: учење о одређеној теми

Ако вас занима одређена тема:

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

### Ток рада 3: учење засновано на пројектима

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Ток рада 4: наука о подацима у облаку

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Овај пут користи класично машинско учење у Azure ML Studio-у и Azure ML
SDK v2. Генеративна вештачка интелигенција је засебна, опциона тема: користите ресурс
[Генеративна ВИ за почетнике](https://github.com/microsoft/generative-ai-for-beginners)
за увод у генеративну ВИ и Microsoft Foundry. То није
предуслов за завршетак ових лекција.

## Савети за самостално учење

### Будите организовани

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Редовно вежбајте

- Одвојите време за учење сваког дана или недеље
- Завршите најмање једну лекцију недељно
- Повремено поновите претходне лекције

### Укључите се у заједницу

- Придружите се [наменском Discord каналу](https://aka.ms/foundry/discord)
- Поделите свој напредак и постављајте питања

### Направите сопствене пројекте

Када завршите лекције, примените научено у личним пројектима:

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

## Савети за наставнике

### Припрема учионице

1. Прегледајте [for-teachers.md](for-teachers.md) за детаљна упутства
2. Изаберите заједничко окружење, као што је Codespaces, и подржани алат за управљање задацима. GitHub Classroom је повучен из употребе у августу 2026; погледајте [for-teachers.md](for-teachers.md).
3. Успоставите канал за комуникацију (Discord, Slack или Teams)

### Планирање лекција

**Предложени распоред за 10 недеља:**

- **1–2. недеља**: Увод (Лекције 1–4)
- **3–4. недеља**: Рад са подацима (Лекције 5–8)
- **5–6. недеља**: Визуелизација података (Лекције 9–13)
- **7–8. недеља**: Животни циклус науке о подацима (Лекције 14–16)
- **9. недеља**: Наука о подацима у облаку (Лекције 17–19)
- **10. недеља**: Примене у стварном свету и завршни пројекти (Лекција 20)

### Покретање Docsify-ја за приступ ван мреже

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Оцењивање задатака

- Прегледајте студентске бележнице и проверите да ли су вежбе завршене
- Проверите разумевање на основу резултата квизова
- Оцените завршне пројекте користећи принципе животног циклуса науке о подацима

### Креирање задатака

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

## Рад ван мреже

### Преузимање ресурса

Пакет локалних скупова података и инсталиране Python библиотеке могу се користити без мрежне везе. Веб-сајт документације и даље учитава ресурсе са CDN-а, а удаљене бележнице, видео-снимци, квизови смештени на другим местима и вежбе за Azure имају засебне захтеве за мрежну везу. Претходно испробајте планиране активности у учионици ван мреже, уместо да претпостављате да копија спремишта садржи све ресурсе.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Локално покретање документације

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Локално покретање апликације за квизове

```bash
cd quiz-app
npm run serve
```

## Приступ преведеном садржају

Преводи су доступни на више од 40 језика:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Сваки превод има исту структуру као верзија на енглеском.

## Додатни ресурси

### Наставите са наставним плановима компаније Microsoft

- [Машинско учење за почетнике](https://github.com/microsoft/ML-For-Beginners): продубите знање о класичној регресији, класификацији, груписању и процени модела након лекција о припреми података.
- [Вештачка интелигенција за почетнике](https://github.com/microsoft/AI-For-Beginners): истражите неуронске мреже, рачунарски вид и обраду језика након што усвојите основе рада са подацима.
- [Веб-развој за почетнике](https://github.com/microsoft/Web-Dev-For-Beginners): стекните вештине из HTML-а, CSS-а и JavaScript-а пре него што проширите интерактивну визуелизацију из 13. лекције.

Ово су опциони наредни кораци, а не предуслови за сваку лекцију. Пут кроз облак у овом курсу и даље користи **Azure Machine Learning** за класично машинско учење са табеларним подацима, уз актуелне токове рада у Studio-у и SDK v2; не прелази на другу платформу за ВИ.

### Наставите са учењем

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Додатни образовни путеви
- [Центар за студенте](https://docs.microsoft.com/learn/student-hub) - Ресурси за студенте
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Опциони форум за заједницу ВИ, одвојен од класичног Azure ML пута овог курса

### Повезани наставни планови

- [Вештачка интелигенција за почетнике](https://aka.ms/ai-beginners)
- [Машинско учење за почетнике](https://aka.ms/ml-beginners)
- [Веб-развој за почетнике](https://aka.ms/webdev-beginners)
- [Генеративна ВИ за почетнике](https://aka.ms/genai-beginners)

## Потражите помоћ

- Погледајте [TROUBLESHOOTING.md](TROUBLESHOOTING.md) за решења уобичајених проблема
- Претражите [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Придружите се нашем [Discord-у](https://aka.ms/ds4beginners/discord)
- Погледајте [CONTRIBUTING.md](CONTRIBUTING.md) да бисте пријавили проблеме или дали допринос

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->