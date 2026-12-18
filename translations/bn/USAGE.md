# ব্যবহার নির্দেশিকা

এই নির্দেশিকায় নতুনদের জন্য ডেটা সায়েন্স পাঠ্যক্রম ব্যবহারের উদাহরণ ও সাধারণ কর্মপ্রবাহ দেওয়া হয়েছে।

## সূচিপত্র

- [এই পাঠ্যক্রম কীভাবে ব্যবহার করবেন](#how-to-use-this-curriculum)
- [পাঠগুলোর সঙ্গে কাজ করা](#working-with-lessons)
- [Jupyter Notebook নিয়ে কাজ করা](#working-with-jupyter-notebooks)
- [কুইজ অ্যাপ্লিকেশন ব্যবহার করা](#using-the-quiz-application)
- [সাধারণ কর্মপ্রবাহ](#common-workflows)
- [স্বশিক্ষার্থীদের জন্য পরামর্শ](#tips-for-self-learners)
- [শিক্ষকদের জন্য পরামর্শ](#tips-for-teachers)

## এই পাঠ্যক্রম কীভাবে ব্যবহার করবেন

এই পাঠ্যক্রমটি নমনীয়ভাবে তৈরি করা হয়েছে এবং এটি বিভিন্ন উপায়ে ব্যবহার করা যায়:

- **নিজের গতিতে শেখা**: নিজের গতিতে স্বাধীনভাবে পাঠগুলো সম্পন্ন করুন
- **শ্রেণিকক্ষের পাঠদান**: নির্দেশনাসহ একটি কাঠামোবদ্ধ কোর্স হিসেবে ব্যবহার করুন
- **অধ্যয়নদল**: সহপাঠীদের সঙ্গে মিলিতভাবে শিখুন
- **কর্মশালার ধরন**: স্বল্পমেয়াদি নিবিড় শেখার সেশন

## পাঠগুলোর সঙ্গে কাজ করা

শেখা সর্বোচ্চ করতে প্রতিটি পাঠের কাঠামো একই রকম:

### পাঠের কাঠামো

1. **পাঠ-পূর্ব কুইজ**: আপনার বিদ্যমান জ্ঞান যাচাই করুন
2. **স্কেচনোট** (ঐচ্ছিক): মূল ধারণাগুলোর দৃশ্যমান সারাংশ
3. **ভিডিও** (ঐচ্ছিক): অতিরিক্ত ভিডিও কনটেন্ট
4. **লিখিত পাঠ**: মূল ধারণা ও ব্যাখ্যা
5. **Jupyter Notebook**: হাতে-কলমে কোডিং অনুশীলন
6. **অ্যাসাইনমেন্ট**: আপনি যা শিখেছেন তা অনুশীলন করুন
7. **পাঠ-পরবর্তী কুইজ**: আপনার উপলব্ধি আরও দৃঢ় করুন

### একটি পাঠের উদাহরণ কর্মপ্রবাহ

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

## Jupyter Notebook নিয়ে কাজ করা

### Jupyter চালু করা

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### নোটবুকের সেল চালানো

1. **একটি সেল চালান**: চাপুন `Shift + Enter` অথবা "Run" বোতামে ক্লিক করুন
2. **সব সেল চালান**: JupyterLab-এ "Run" → "Run All Cells" নির্বাচন করুন
3. **কার্নেল পুনরায় চালু করুন**: সমস্যা হলে "Kernel" → "Restart" নির্বাচন করুন

### উদাহরণ: নোটবুকে ডেটা নিয়ে কাজ করা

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

### আপনার কাজ সংরক্ষণ করা

- Jupyter নির্দিষ্ট সময় পরপর স্বয়ংক্রিয়ভাবে সংরক্ষণ করে
- নিজে সংরক্ষণ করতে চাপুন: `Ctrl + S` (অথবা `Cmd + S` macOS-এ)
- আপনার অগ্রগতি সংরক্ষিত হয় `.ipynb` ফাইলে

## কুইজ অ্যাপ্লিকেশন ব্যবহার করা

### স্থানীয়ভাবে কুইজ অ্যাপ চালানো

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### কুইজ দেওয়া

1. পাঠ-পূর্ব কুইজের লিংক প্রতিটি পাঠের শুরুতে থাকে
2. পাঠ-পরবর্তী কুইজের লিংক প্রতিটি পাঠের শেষে থাকে
3. প্রতিটি কুইজে ৩টি প্রশ্ন থাকে
4. কুইজগুলো শেখাকে দৃঢ় করার জন্য তৈরি, সবকিছু পুঙ্খানুপুঙ্খভাবে যাচাই করার জন্য নয়

### কুইজের নম্বরবিন্যাস

- কুইজগুলোর নম্বর ০–৩৯ (মোট ৪০টি কুইজ)
- সাধারণত প্রতিটি পাঠে একটি পাঠ-পূর্ব ও একটি পাঠ-পরবর্তী কুইজ থাকে
- কুইজের URL-এ কুইজের নম্বর থাকে: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## সাধারণ কর্মপ্রবাহ

### কর্মপ্রবাহ ১: একেবারে নতুনদের জন্য পথ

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

### কর্মপ্রবাহ ২: নির্দিষ্ট বিষয়ভিত্তিক শেখা

আপনি যদি কোনো নির্দিষ্ট বিষয়ে আগ্রহী হন:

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

### কর্মপ্রবাহ ৩: প্রকল্পভিত্তিক শেখা

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### কর্মপ্রবাহ ৪: ক্লাউডভিত্তিক ডেটা সায়েন্স

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

এই ধারায় Azure ML Studio এবং Azure ML-এ প্রচলিত মেশিন লার্নিং ব্যবহার করা হয়
SDK v2। জেনারেটিভ AI একটি পৃথক ঐচ্ছিক বিষয়: ব্যবহার করুন
[নতুনদের জন্য জেনারেটিভ AI](https://github.com/microsoft/generative-ai-for-beginners)
জেনারেটিভ AI এবং Microsoft Foundry-র পরিচিতির জন্য। এটি
এই পাঠগুলো সম্পন্ন করার পূর্বশর্ত নয়।

## স্বশিক্ষার্থীদের জন্য পরামর্শ

### গোছানো থাকুন

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### নিয়মিত অনুশীলন করুন

- প্রতিদিন বা প্রতি সপ্তাহে নির্দিষ্ট সময় বরাদ্দ করুন
- প্রতি সপ্তাহে অন্তত একটি পাঠ সম্পন্ন করুন
- মাঝেমধ্যে আগের পাঠগুলো পর্যালোচনা করুন

### কমিউনিটির সঙ্গে যুক্ত থাকুন

- যোগ দিন [নির্দিষ্ট Discord চ্যানেলে](https://aka.ms/foundry/discord)
- আপনার অগ্রগতি জানান এবং প্রশ্ন করুন

### নিজস্ব প্রকল্প তৈরি করুন

পাঠগুলো সম্পন্ন করার পর ব্যক্তিগত প্রকল্পে ধারণাগুলো প্রয়োগ করুন:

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

## শিক্ষকদের জন্য পরামর্শ

### শ্রেণিকক্ষ প্রস্তুতি

1. দেখুন [for-teachers.md](for-teachers.md) বিস্তারিত নির্দেশনার জন্য
2. Codespaces-এর মতো একটি যৌথ পরিবেশ এবং সমর্থিত অ্যাসাইনমেন্ট ব্যবস্থাপনার টুল বেছে নিন। GitHub Classroom ২০২৬ সালের আগস্টে বন্ধ হয়েছে; দেখুন [for-teachers.md](for-teachers.md).
3. যোগাযোগের একটি চ্যানেল স্থাপন করুন (Discord, Slack বা Teams)

### পাঠ পরিকল্পনা

**প্রস্তাবিত ১০-সপ্তাহের সময়সূচি:**

- **সপ্তাহ ১–২**: ভূমিকা (পাঠ ১–৪)
- **সপ্তাহ ৩–৪**: ডেটা নিয়ে কাজ করা (পাঠ ৫–৮)
- **সপ্তাহ ৫–৬**: ডেটা ভিজ্যুয়ালাইজেশন (পাঠ ৯–১৩)
- **সপ্তাহ ৭–৮**: ডেটা সায়েন্সের জীবনচক্র (পাঠ ১৪–১৬)
- **সপ্তাহ ৯**: ক্লাউড ডেটা সায়েন্স (পাঠ ১৭–১৯)
- **সপ্তাহ ১০**: বাস্তব জগতের প্রয়োগ ও চূড়ান্ত প্রকল্প (পাঠ ২০)

### অফলাইনে ব্যবহারের জন্য Docsify চালানো

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### অ্যাসাইনমেন্ট মূল্যায়ন

- সম্পন্ন করা অনুশীলনের জন্য শিক্ষার্থীদের নোটবুক পর্যালোচনা করুন
- কুইজের স্কোরের মাধ্যমে উপলব্ধি যাচাই করুন
- ডেটা সায়েন্সের জীবনচক্রের নীতি ব্যবহার করে চূড়ান্ত প্রকল্প মূল্যায়ন করুন

### অ্যাসাইনমেন্ট তৈরি করা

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

## অফলাইনে কাজ করা

### রিসোর্স ডাউনলোড করা

সঙ্গে থাকা স্থানীয় ডেটাসেট ও ইনস্টল করা Python লাইব্রেরিগুলো নেটওয়ার্ক সংযোগ ছাড়াই ব্যবহার করা যায়। তবে ডকুমেন্টেশন ওয়েবসাইটটি CDN থেকে অ্যাসেট লোড করে, আর দূরবর্তী নোটবুক, ভিডিও, অন্যত্র হোস্ট করা কুইজ এবং Azure অনুশীলনের জন্য আলাদা নেটওয়ার্ক সংযোগের প্রয়োজন হয়। ক্লোনে সব রিসোর্স আছে ধরে না নিয়ে, আগে থেকেই পরিকল্পিত শ্রেণিকক্ষের কার্যক্রমগুলো অফলাইনে পরীক্ষা করে নিন।

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### ডকুমেন্টেশন স্থানীয়ভাবে চালানো

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### কুইজ অ্যাপ স্থানীয়ভাবে চালানো

```bash
cd quiz-app
npm run serve
```

## অনূদিত কনটেন্টে প্রবেশ করা

৪০টিরও বেশি ভাষায় অনুবাদ পাওয়া যায়:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

প্রতিটি অনুবাদে ইংরেজি সংস্করণের একই কাঠামো বজায় রাখা হয়েছে।

## অতিরিক্ত রিসোর্স

### Microsoft-এর পাঠ্যক্রম দিয়ে শেখা চালিয়ে যান

- [নতুনদের জন্য মেশিন লার্নিং](https://github.com/microsoft/ML-For-Beginners): ডেটা প্রস্তুতির পাঠগুলোর পর প্রচলিত রিগ্রেশন, শ্রেণিবিন্যাস, ক্লাস্টারিং এবং মডেল মূল্যায়ন আরও গভীরভাবে শিখুন।
- [নতুনদের জন্য AI](https://github.com/microsoft/AI-For-Beginners): ডেটা নিয়ে কাজের মৌলিক কর্মপ্রবাহ বোঝার পর নিউরাল নেটওয়ার্ক, কম্পিউটার ভিশন এবং ভাষা প্রক্রিয়াকরণ সম্পর্কে জানুন।
- [নতুনদের জন্য ওয়েব ডেভেলপমেন্ট](https://github.com/microsoft/Web-Dev-For-Beginners): পাঠ ১৩-এর ইন্টারঅ্যাকটিভ ভিজ্যুয়ালাইজেশন সম্প্রসারণের আগে HTML, CSS এবং JavaScript-এর দক্ষতা গড়ে তুলুন।

এগুলো ঐচ্ছিক পরবর্তী ধাপ, প্রতিটি পাঠের পূর্বশর্ত নয়। এই কোর্সের ক্লাউড ধারায় **Azure Machine Learning** প্রচলিত ট্যাবুলার ML-এর জন্য ব্যবহৃত হয়, যেখানে বর্তমান Studio কর্মপ্রবাহ ও SDK v2 রয়েছে; এটি অন্য কোনো AI প্ল্যাটফর্মে স্থানান্তরিত হয় না।

### শেখা চালিয়ে যান

- [Microsoft Learn](https://docs.microsoft.com/learn/) - অতিরিক্ত শেখার পথ
- [শিক্ষার্থী হাব](https://docs.microsoft.com/learn/student-hub) - শিক্ষার্থীদের জন্য রিসোর্স
- [Microsoft Foundry](https://aka.ms/foundry/forum) - ঐচ্ছিক AI কমিউনিটি ফোরাম; এই কোর্সের প্রচলিত Azure ML ধারার থেকে পৃথক

### সম্পর্কিত পাঠ্যক্রম

- [নতুনদের জন্য AI](https://aka.ms/ai-beginners)
- [নতুনদের জন্য ML](https://aka.ms/ml-beginners)
- [নতুনদের জন্য ওয়েব ডেভ](https://aka.ms/webdev-beginners)
- [নতুনদের জন্য জেনারেটিভ AI](https://aka.ms/genai-beginners)

## সহায়তা নিন

- দেখুন [TROUBLESHOOTING.md](TROUBLESHOOTING.md) সাধারণ সমস্যাগুলোর জন্য
- খুঁজুন [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- যোগ দিন [Discord-এ](https://aka.ms/ds4beginners/discord)
- দেখুন [CONTRIBUTING.md](CONTRIBUTING.md) সমস্যা জানাতে বা অবদান রাখতে

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->