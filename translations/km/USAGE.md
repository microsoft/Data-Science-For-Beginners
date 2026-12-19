# Usage Guide

This guide provides examples and common workflows for using the Data Science for Beginners curriculum.

## Table of Contents

- [How to Use This Curriculum](#how-to-use-this-curriculum)
- [Working with Lessons](#working-with-lessons)
- [Working with Jupyter Notebooks](#working-with-jupyter-notebooks)
- [Using the Quiz Application](#using-the-quiz-application)
- [Common Workflows](#common-workflows)
- [Tips for Self-Learners](#tips-for-self-learners)
- [Tips for Teachers](#tips-for-teachers)

## How to Use This Curriculum

This curriculum is designed to be flexible and can be used in multiple ways:

- **Self-paced learning**: Work through lessons independently at your own speed
- **Classroom instruction**: Use as a structured course with guided instruction
- **Study groups**: Learn collaboratively with peers
- **Workshop format**: Intensive short-term learning sessions

## Working with Lessons

Each lesson follows a consistent structure to maximize learning:

### Lesson Structure

1. **Pre-lesson Quiz**: Test your existing knowledge
2. **Sketchnote** (Optional): Visual summary of key concepts
3. **Video** (Optional): Supplemental video content
4. **Written Lesson**: Core concepts and explanations
5. **Jupyter Notebook**: Hands-on coding exercises
6. **Assignment**: Practice what you've learned
7. **Post-lesson Quiz**: Reinforce your understanding

### Example Workflow for a Lesson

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

## Working with Jupyter Notebooks

### Starting Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Running Notebook Cells

1. **ប្រតិបត្តិក្រឡាមួយ**: ចុច `Shift + Enter` ឬចុចប៊ូតុង "Run"
2. **ប្រតិបត្តិក្រឡាទាំងអស់**: នៅក្នុង JupyterLab សូមជ្រើស "Run" → "Run All Cells"
3. **ចាប់ផ្ដើមខឺណែលឡើងវិញ**: សូមជ្រើស "Kernel" → "Restart" ប្រសិនបើអ្នកជួបបញ្ហា

### Example: Working with Data in a Notebook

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

### Saving Your Work

- Jupyter auto-saves periodically
- Manually save: Press `Ctrl + S` (or `Cmd + S` on macOS)
- Your progress is saved in the `.ipynb` file

## Using the Quiz Application

### Running the Quiz App Locally

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Taking Quizzes

1. Pre-lesson quizzes are linked at the top of each lesson
2. Post-lesson quizzes are linked at the bottom of each lesson
3. Each quiz has 3 questions
4. Quizzes are designed to reinforce learning, not to test exhaustively

### Quiz Numbering

- Quizzes are numbered 0-39 (40 total quizzes)
- Each lesson typically has a pre and post quiz
- Quiz URLs include the quiz number: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Common Workflows

### Workflow 1: Complete Beginner Path

```bash
# 1. កំណត់បរិយាកាសរបស់អ្នក (មើល INSTALLATION.md)

# 2. ចាប់ផ្តើមជាមួយមេរៀនទី 1
cd 1-Introduction/01-defining-data-science

# 3. សម្រាប់មេរៀននីមួយៗ:
#    - ធ្វើការប្រលងមុនមេរៀន
#    - អានមាតិការបង្រៀន
#    - ធ្វើការលើសៀវភៅកំណត់ត្រា
#    - បញ្ចប់ការផ្តល់អនុសាសន៍
#    - ធ្វើការប្រលងបន្ទាប់មេរៀន

# 4. ចំណូវតាមរយៈមេរៀនទាំង 20 ដោយលំដាប់លំដោយ
```

### Workflow 2: Topic-Specific Learning

If you're interested in a specific topic:

```bash
# ឧទាហរណ៍៖ ផ្ដោតលើការមើលឃើញទិន្នន័យ
cd 3-Data-Visualization

# សូមស្វែងយល់មេរៀន 9-13៖
# - មេរៀន 9៖ ការមើលឃើញបរិមាណ
# - មេរៀន 10៖ ការមើលឃើញការបែងចែក
# - មេរៀន 11៖ ការមើលឃើញអត្រា
# - មេរៀន 12៖ ការមើលឃើញទំនាក់ទំនង
# - មេរៀន 13៖ ការមើលឃើញមានអត្ថន័យ
```

### Workflow 3: Project-Based Learning

```bash
# ១. ពិនិត្យមើលមេរៀន វដ្ដជីវិតវិទ្យាសាស្ត្រទិន្នន័យ (១៤-១៦)
cd 4-Data-Science-Lifecycle

# ២. ធ្វើការជាមួយឧទាហរណ៍ពិតប្រាកដ (មេរៀន ២០)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# ៣. អនុវត្តគំនិតទៅលើគម្រោងផ្ទាល់ខ្លួនរបស់អ្នក
```

### Workflow 4: Cloud-Based Data Science

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

មេរៀនជាស៊េរីនេះប្រើការរៀនម៉ាស៊ីនបែបបុរាណនៅក្នុង Azure ML Studio និង Azure ML
SDK v2។ បញ្ញាសិប្បនិម្មិតបង្កើតមាតិកាគឺជាប្រធានបទដាច់ដោយឡែក និងជាជម្រើស៖ សូមប្រើ
[បញ្ញាសិប្បនិម្មិតបង្កើតមាតិកាសម្រាប់អ្នកចាប់ផ្តើម](https://github.com/microsoft/generative-ai-for-beginners)
សម្រាប់សេចក្តីណែនាំអំពីបញ្ញាសិប្បនិម្មិតបង្កើតមាតិកា និង Microsoft Foundry។ វាមិនមែនជា
តម្រូវការជាមុនសម្រាប់ការបញ្ចប់មេរៀនទាំងនេះទេ។

## Tips for Self-Learners

### Stay Organized

```bash
# បង្កើតសៀវភៅកំណត់ហេតុការសិក្សា
mkdir my-learning-journal

# សម្រាប់មេរៀននីមួយៗ បង្កើតកំណត់សម្គាល់
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Practice Regularly

- Set aside dedicated time each day or week
- Complete at least one lesson per week
- Review previous lessons periodically

### Engage with the Community

- ចូលរួមក្នុង [ឆានែល Discord ផ្តាច់មុខ](https://aka.ms/foundry/discord)
- ចែករំលែកវឌ្ឍនភាពរបស់អ្នក និងសួរសំណួរ

### Build Your Own Projects

After completing lessons, apply concepts to personal projects:

```python
# ឧទាហរណ៍៖ វិភាគទិន្នន័យរបស់អ្នកផ្ទាល់
import pandas as pd

# បញ្ចូលទិន្នន័យរបស់អ្នកផ្ទាល់
my_data = pd.read_csv('my-project/data.csv')

# អនុវត្តបច្ចេកទេសដែលបានរៀន
# - សម្អាតទិន្នន័យ (មេរៀនទី ៨)
# - វិភាគទិន្នន័យស្រាវជ្រាវ (មេរៀនទី ៧)
# - ការបង្ហាញតាមរូបភាព (មេរៀនទី ៩-១៣)
# - ការវិភាគ (មេរៀនទី ១៥)
```

## Tips for Teachers

### Classroom Setup

1. ពិនិត្យមើល [for-teachers.md](for-teachers.md) សម្រាប់ការណែនាំលម្អិត
2. ជ្រើសរើសបរិស្ថានរួមមួយ ដូចជា Codespaces និងឧបករណ៍គ្រប់គ្រងកិច្ចការដែលគាំទ្រ។ GitHub Classroom ត្រូវបានបញ្ឈប់ការប្រើប្រាស់នៅខែសីហា ឆ្នាំ ២០២៦; សូមមើល [for-teachers.md](for-teachers.md).
3. បង្កើតបណ្តាញទំនាក់ទំនងមួយ (Discord, Slack ឬ Teams)

### Lesson Planning

**Suggested 10-Week Schedule:**

- **Week 1-2**: Introduction (Lessons 1-4)
- **Week 3-4**: Working with Data (Lessons 5-8)
- **Week 5-6**: Data Visualization (Lessons 9-13)
- **Week 7-8**: Data Science Lifecycle (Lessons 14-16)
- **Week 9**: Cloud Data Science (Lessons 17-19)
- **Week 10**: Real-World Applications & Final Projects (Lesson 20)

### Running Docsify for Offline Access

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Assignment Grading

- Review student notebooks for completed exercises
- Check for understanding through quiz scores
- Evaluate final projects using data science lifecycle principles

### Creating Assignments

```python
# គំរូភារកិច្ចផ្ទាល់ខ្លួនឧទាហរណ៍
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

## Working Offline

### Download Resources

សំណុំទិន្នន័យមូលដ្ឋានដែលបានដាក់បញ្ចូល និងបណ្ណាល័យ Python ដែលបានដំឡើង អាចប្រើបានដោយមិនចាំបាច់ភ្ជាប់បណ្តាញ។ គេហទំព័រឯកសារនៅតែផ្ទុកធនធាន CDN ហើយសៀវភៅកត់ត្រាពីចម្ងាយ វីដេអូ កម្រងសំណួរដែលបង្ហោះនៅកន្លែងផ្សេង និងលំហាត់ Azure មានតម្រូវការបណ្តាញដាច់ដោយឡែកពីគ្នា។ សាកល្បងសកម្មភាពក្នុងថ្នាក់ដែលអ្នកបានគ្រោងទុកដោយគ្មានបណ្តាញជាមុន ជាជាងសន្មតថា clone មានធនធានទាំងអស់។

```bash
# អំពីចម្លងគ្រប់ផ្នែកទាំងអស់នៃឃ្លាំងទិន្នន័យ
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# ទាញយកសំណុំនៃទិន្នន័យជាមុន
# សំណុំនៃទិន្នន័យភាគច្រើនត្រូវបានបញ្ចូលក្នុងឃ្លាំងទិន្នន័យ
```

### Run Documentation Locally

```bash
# បម្រុងជាមួយ Docsify
docsify serve

# ចូលប្រើនៅ localhost:3000
```

### Run Quiz App Locally

```bash
cd quiz-app
npm run serve
```

## Accessing Translated Content

Translations are available in 40+ languages:

```bash
# ចូលទៅកាន់មេរៀនបានបកប្រែ
cd translations/fr  # ភាសាបារាំង
cd translations/es  # ភាសាអេស្ប៉ាញ
cd translations/de  # ភាសាអាល្លឺម៉ង់
# ... និងច្រើនទៀត
```

Each translation maintains the same structure as the English version.

## Additional Resources

### បន្តជាមួយកម្មវិធីសិក្សារបស់ Microsoft

- [ការរៀនម៉ាស៊ីនសម្រាប់អ្នកចាប់ផ្តើម](https://github.com/microsoft/ML-For-Beginners): ស្វែងយល់ឱ្យស៊ីជម្រៅអំពីការតំរែតំរង់បែបបុរាណ ការចាត់ថ្នាក់ ការដាក់ជាក្រុម និងការវាយតម្លៃម៉ូដែល បន្ទាប់ពីមេរៀនរៀបចំទិន្នន័យ។
- [បញ្ញាសិប្បនិម្មិតសម្រាប់អ្នកចាប់ផ្តើម](https://github.com/microsoft/AI-For-Beginners): ស្វែងយល់អំពីបណ្ដាញសរសៃប្រសាទ ចក្ខុវិស័យកុំព្យូទ័រ និងការដំណើរការភាសា បន្ទាប់ពីអ្នកយល់ពីលំហូរការងារទិន្នន័យជាមូលដ្ឋាន។
- [ការអភិវឌ្ឍគេហទំព័រសម្រាប់អ្នកចាប់ផ្តើម](https://github.com/microsoft/Web-Dev-For-Beginners): បង្កើនជំនាញ HTML, CSS និង JavaScript មុននឹងពង្រីកការបង្ហាញទិន្នន័យអន្តរកម្មក្នុងមេរៀនទី 13។

ទាំងនេះជាជំហានបន្ទាប់ដែលអាចជ្រើសរើសបាន មិនមែនជាតម្រូវការចាំបាច់សម្រាប់មេរៀនទាំងអស់នោះទេ។ ផ្នែក Cloud ក្នុងវគ្គសិក្សានេះនៅតែជា **Azure Machine Learning** សម្រាប់ ML ទិន្នន័យតារាងបែបបុរាណ ដោយប្រើលំហូរការងារ Studio និង SDK v2 បច្ចុប្បន្ន; វាមិនប្ដូរទៅប្រើវេទិកា AI ផ្សេងទេ។

### Continue Learning

- [Microsoft Learn](https://docs.microsoft.com/learn/) - ផ្លូវសិក្សាបន្ថែម
- [មជ្ឈមណ្ឌលសិស្ស](https://docs.microsoft.com/learn/student-hub) - ធនធានសម្រាប់សិស្ស
- [Microsoft Foundry](https://aka.ms/foundry/forum) - វេទិកាសហគមន៍ AI ជាជម្រើស ដាច់ដោយឡែកពីផ្លូវសិក្សា Azure ML បែបប្រពៃណីរបស់វគ្គសិក្សានេះ

### Related Curricula

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## Getting Help

- Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues
- Search [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Join our [Discord](https://aka.ms/ds4beginners/discord)
- Review [CONTRIBUTING.md](CONTRIBUTING.md) to report issues or contribute

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->