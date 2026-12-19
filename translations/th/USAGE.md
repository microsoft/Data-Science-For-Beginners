# คู่มือการใช้งาน

คู่มือนี้ให้ตัวอย่างและเวิร์กโฟลว์ที่ใช้กันทั่วไปสำหรับหลักสูตร Data Science for Beginners

## สารบัญ

- [วิธีใช้หลักสูตรนี้](#how-to-use-this-curriculum)
- [การเรียนกับบทเรียน](#working-with-lessons)
- [การใช้งาน Jupyter Notebooks](#working-with-jupyter-notebooks)
- [การใช้แอปแบบทดสอบ](#using-the-quiz-application)
- [เวิร์กโฟลว์ที่ใช้กันทั่วไป](#common-workflows)
- [เคล็ดลับสำหรับผู้เรียนด้วยตนเอง](#tips-for-self-learners)
- [เคล็ดลับสำหรับครู](#tips-for-teachers)

## วิธีใช้หลักสูตรนี้

หลักสูตรนี้ออกแบบมาให้ยืดหยุ่นและนำไปใช้ได้หลายรูปแบบ:

- **การเรียนรู้ด้วยตนเองตามจังหวะของคุณ**: เรียนแต่ละบทด้วยตนเองตามความเร็วที่เหมาะกับคุณ
- **การสอนในชั้นเรียน**: ใช้เป็นหลักสูตรที่มีโครงสร้างพร้อมคำแนะนำในการเรียน
- **กลุ่มศึกษา**: เรียนรู้ร่วมกันกับเพื่อน
- **รูปแบบเวิร์กช็อป**: การเรียนรู้แบบเข้มข้นในช่วงเวลาสั้น ๆ

## การเรียนกับบทเรียน

แต่ละบทเรียนมีโครงสร้างที่สม่ำเสมอเพื่อเพิ่มประสิทธิภาพการเรียนรู้:

### โครงสร้างของบทเรียน

1. **แบบทดสอบก่อนเรียน**: ทดสอบความรู้เดิมของคุณ
2. **สเก็ตช์โน้ต** (ไม่บังคับ): สรุปแนวคิดสำคัญด้วยภาพ
3. **วิดีโอ** (ไม่บังคับ): เนื้อหาวิดีโอเสริม
4. **บทเรียนแบบอ่าน**: แนวคิดหลักและคำอธิบาย
5. **Jupyter Notebook**: แบบฝึกหัดเขียนโค้ดภาคปฏิบัติ
6. **งานที่มอบหมาย**: ฝึกฝนสิ่งที่คุณได้เรียนรู้
7. **แบบทดสอบหลังเรียน**: ทบทวนความเข้าใจของคุณ

### ตัวอย่างเวิร์กโฟลว์สำหรับบทเรียน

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

## การใช้งาน Jupyter Notebooks

### เริ่มใช้งาน Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### เรียกใช้เซลล์ใน Notebook

1. **เรียกใช้เซลล์**: กด `Shift + Enter` หรือคลิกปุ่ม "Run"
2. **เรียกใช้ทุกเซลล์**: ใน JupyterLab ให้เลือก "Run" → "Run All Cells"
3. **เริ่มเคอร์เนลใหม่**: เลือก "Kernel" → "Restart" หากพบปัญหา

### ตัวอย่าง: การทำงานกับข้อมูลใน Notebook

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

### บันทึกงานของคุณ

- Jupyter จะบันทึกอัตโนมัติเป็นระยะ
- บันทึกด้วยตนเอง: กด `Ctrl + S` (หรือ `Cmd + S` บน macOS)
- ความคืบหน้าของคุณจะบันทึกไว้ในไฟล์ `.ipynb` ไฟล์

## การใช้แอปแบบทดสอบ

### เรียกใช้แอปแบบทดสอบในเครื่อง

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### ทำแบบทดสอบ

1. ลิงก์แบบทดสอบก่อนเรียนอยู่ด้านบนของแต่ละบทเรียน
2. ลิงก์แบบทดสอบหลังเรียนอยู่ด้านล่างของแต่ละบทเรียน
3. แบบทดสอบแต่ละชุดมี 3 คำถาม
4. แบบทดสอบออกแบบมาเพื่อช่วยทบทวนการเรียนรู้ ไม่ใช่เพื่อทดสอบความรู้ทุกด้านอย่างละเอียด

### หมายเลขแบบทดสอบ

- แบบทดสอบมีหมายเลขตั้งแต่ 0-39 (มีแบบทดสอบทั้งหมด 40 ชุด)
- โดยทั่วไปแต่ละบทเรียนจะมีแบบทดสอบก่อนเรียนและหลังเรียน
- URL ของแบบทดสอบจะมีหมายเลขแบบทดสอบอยู่ด้วย: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## เวิร์กโฟลว์ที่ใช้กันทั่วไป

### เวิร์กโฟลว์ 1: เส้นทางสำหรับผู้เริ่มต้นโดยสมบูรณ์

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

### เวิร์กโฟลว์ 2: เรียนรู้เฉพาะหัวข้อ

หากคุณสนใจหัวข้อใดหัวข้อหนึ่งโดยเฉพาะ:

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

### เวิร์กโฟลว์ 3: เรียนรู้ผ่านการทำโปรเจกต์

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### เวิร์กโฟลว์ 4: วิทยาการข้อมูลบนคลาวด์

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

เส้นทางนี้ใช้แมชชีนเลิร์นนิงแบบดั้งเดิมใน Azure ML Studio และ Azure ML
SDK v2 ส่วน Generative AI เป็นหัวข้อแยกต่างหากและไม่บังคับ: ใช้
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
เพื่อเรียนรู้เบื้องต้นเกี่ยวกับ generative AI และ Microsoft Foundry ซึ่งไม่ใช่
ข้อกำหนดเบื้องต้นสำหรับการเรียนบทเรียนเหล่านี้ให้ครบ

## เคล็ดลับสำหรับผู้เรียนด้วยตนเอง

### จัดระเบียบให้ดี

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### ฝึกฝนอย่างสม่ำเสมอ

- จัดสรรเวลาเฉพาะสำหรับการเรียนในแต่ละวันหรือแต่ละสัปดาห์
- เรียนให้จบอย่างน้อยหนึ่งบทต่อสัปดาห์
- ทบทวนบทเรียนที่ผ่านมาเป็นระยะ

### มีส่วนร่วมกับชุมชน

- เข้าร่วม [ช่อง Discord เฉพาะ](https://aka.ms/foundry/discord)
- แบ่งปันความคืบหน้าและถามคำถาม

### สร้างโปรเจกต์ของคุณเอง

หลังจากเรียนจบบทต่าง ๆ แล้ว ให้นำแนวคิดไปใช้กับโปรเจกต์ส่วนตัว:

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

## เคล็ดลับสำหรับครู

### การเตรียมชั้นเรียน

1. ดู [for-teachers.md](for-teachers.md) เพื่ออ่านคำแนะนำโดยละเอียด
2. เลือกสภาพแวดล้อมที่ใช้ร่วมกัน เช่น Codespaces และเครื่องมือจัดการงานที่รองรับ GitHub Classroom ยุติการให้บริการในเดือนสิงหาคม 2026 ดูข้อมูลเพิ่มเติมได้ที่ [for-teachers.md](for-teachers.md).
3. กำหนดช่องทางการสื่อสาร (Discord, Slack หรือ Teams)

### การวางแผนบทเรียน

**ตารางเรียนที่แนะนำสำหรับ 10 สัปดาห์:**

- **สัปดาห์ที่ 1-2**: บทนำ (บทเรียน 1-4)
- **สัปดาห์ที่ 3-4**: การทำงานกับข้อมูล (บทเรียน 5-8)
- **สัปดาห์ที่ 5-6**: การแสดงภาพข้อมูล (บทเรียน 9-13)
- **สัปดาห์ที่ 7-8**: วงจรชีวิตวิทยาการข้อมูล (บทเรียน 14-16)
- **สัปดาห์ที่ 9**: วิทยาการข้อมูลบนคลาวด์ (บทเรียน 17-19)
- **สัปดาห์ที่ 10**: การประยุกต์ใช้ในโลกจริงและโปรเจกต์สุดท้าย (บทเรียน 20)

### เรียกใช้ Docsify เพื่อใช้งานแบบออฟไลน์

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### การให้คะแนนงานที่มอบหมาย

- ตรวจสอบ Notebook ของนักเรียนว่าทำแบบฝึกหัดครบแล้ว
- ตรวจสอบความเข้าใจจากคะแนนแบบทดสอบ
- ประเมินโปรเจกต์สุดท้ายโดยใช้หลักการวงจรชีวิตวิทยาการข้อมูล

### การสร้างงานที่มอบหมาย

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

## ใช้งานแบบออฟไลน์

### ดาวน์โหลดทรัพยากร

สามารถใช้ชุดข้อมูลในเครื่องที่รวมมาให้และไลบรารี Python ที่ติดตั้งไว้แล้วโดยไม่ต้องเชื่อมต่อเครือข่าย เว็บไซต์เอกสารยังคงโหลดทรัพยากรจาก CDN และ Notebook ระยะไกล วิดีโอ แบบทดสอบที่โฮสต์ไว้ที่อื่น และแบบฝึกหัด Azure ต่างก็มีข้อกำหนดด้านเครือข่ายแยกต่างหาก โปรดทดสอบกิจกรรมในชั้นเรียนที่วางแผนไว้แบบออฟไลน์ล่วงหน้า อย่าคิดไปเองว่าการโคลนคลังข้อมูลจะมีทรัพยากรครบทุกอย่าง

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### เรียกใช้เอกสารในเครื่อง

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### เรียกใช้แอปแบบทดสอบในเครื่อง

```bash
cd quiz-app
npm run serve
```

## เข้าถึงเนื้อหาที่แปลแล้ว

มีคำแปลให้เลือกมากกว่า 40 ภาษา:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

คำแปลแต่ละภาษามีโครงสร้างเหมือนกับฉบับภาษาอังกฤษ

## แหล่งข้อมูลเพิ่มเติม

### เรียนต่อด้วยหลักสูตรของ Microsoft

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): เรียนรู้เพิ่มเติมเกี่ยวกับการถดถอย การจำแนกประเภท การจัดกลุ่ม และการประเมินโมเดลแบบดั้งเดิม หลังจากเรียนบทเรียนการเตรียมข้อมูลแล้ว
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): สำรวจโครงข่ายประสาทเทียม คอมพิวเตอร์วิทัศน์ และการประมวลผลภาษา หลังจากเข้าใจเวิร์กโฟลว์พื้นฐานด้านข้อมูลแล้ว
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): พัฒนาทักษะ HTML, CSS และ JavaScript ก่อนต่อยอดภาพข้อมูลแบบโต้ตอบในบทเรียนที่ 13

ขั้นตอนถัดไปเหล่านี้เป็นทางเลือก ไม่ใช่ข้อกำหนดเบื้องต้นสำหรับทุกบทเรียน ส่วนเส้นทางคลาวด์ในหลักสูตรนี้ยังคงใช้ **Azure Machine Learning** สำหรับแมชชีนเลิร์นนิงแบบดั้งเดิมกับข้อมูลแบบตาราง โดยใช้เวิร์กโฟลว์ปัจจุบันของ Studio และ SDK v2 ไม่ได้เปลี่ยนไปใช้แพลตฟอร์ม AI อื่น

### เรียนรู้ต่อ

- [Microsoft Learn](https://docs.microsoft.com/learn/) - เส้นทางการเรียนรู้เพิ่มเติม
- [Student Hub](https://docs.microsoft.com/learn/student-hub) - แหล่งข้อมูลสำหรับนักเรียน
- [Microsoft Foundry](https://aka.ms/foundry/forum) - ฟอรัมชุมชน AI ทางเลือก ซึ่งแยกจากเส้นทาง Azure ML แบบดั้งเดิมของหลักสูตรนี้

### หลักสูตรที่เกี่ยวข้อง

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## ขอความช่วยเหลือ

- ดู [TROUBLESHOOTING.md](TROUBLESHOOTING.md) เพื่อค้นหาวิธีแก้ปัญหาที่พบบ่อย
- ค้นหา [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- เข้าร่วม [Discord](https://aka.ms/ds4beginners/discord)
- ดู [CONTRIBUTING.md](CONTRIBUTING.md) เพื่อรายงานปัญหาหรือมีส่วนร่วม

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->