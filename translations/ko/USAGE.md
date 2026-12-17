# 사용 안내

이 안내서에서는 초보자를 위한 데이터 과학(Data Science for Beginners) 교육과정을 사용하는 예시와 일반적인 학습 흐름을 제공합니다.

## 목차

- [이 교육과정 활용 방법](#how-to-use-this-curriculum)
- [강의 학습하기](#working-with-lessons)
- [Jupyter 노트북 사용하기](#working-with-jupyter-notebooks)
- [퀴즈 앱 사용하기](#using-the-quiz-application)
- [일반적인 학습 흐름](#common-workflows)
- [독학자를 위한 팁](#tips-for-self-learners)
- [교사를 위한 팁](#tips-for-teachers)

## 이 교육과정 활용 방법

이 교육과정은 유연하게 구성되어 있어 여러 방식으로 활용할 수 있습니다.

- **자기 주도 학습**: 자신의 속도에 맞춰 강의를 독립적으로 학습합니다
- **교실 수업**: 교사의 안내에 따라 체계적인 강좌로 활용합니다
- **스터디 그룹**: 동료와 함께 협력하며 학습합니다
- **워크숍 형식**: 단기간 집중 학습 세션

## 강의 학습하기

각 강의는 학습 효과를 극대화하기 위해 일관된 구조를 따릅니다.

### 강의 구성

1. **강의 전 퀴즈**: 현재 알고 있는 내용을 점검합니다
2. **스케치 노트** (선택 사항): 핵심 개념을 시각적으로 요약합니다
3. <strong>동영상</strong> (선택 사항): 보충 동영상 콘텐츠
4. **강의 본문**: 핵심 개념과 설명
5. **Jupyter 노트북**: 직접 코딩해 보는 연습
6. <strong>과제</strong>: 배운 내용을 연습합니다
7. **강의 후 퀴즈**: 이해도를 높입니다

### 강의 학습 예시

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

## Jupyter 노트북 사용하기

### Jupyter 시작하기

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### 노트북 셀 실행하기

1. **셀 실행**: 누릅니다 `Shift + Enter` 또는 "Run" 버튼을 클릭합니다
2. **모든 셀 실행**: JupyterLab에서 "Run" → "Run All Cells"를 선택합니다
3. **커널 다시 시작**: 문제가 발생하면 "Kernel" → "Restart"를 선택합니다

### 예시: 노트북에서 데이터 다루기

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

### 작업 저장하기

- Jupyter는 주기적으로 자동 저장합니다
- 수동 저장: 누릅니다 `Ctrl + S` (또는 `Cmd + S` macOS에서는)
- 진행 상황은 다음 파일에 저장됩니다 `.ipynb` 파일

## 퀴즈 앱 사용하기

### 퀴즈 앱을 로컬에서 실행하기

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### 퀴즈 풀기

1. 강의 전 퀴즈는 각 강의 상단에 연결되어 있습니다
2. 강의 후 퀴즈는 각 강의 하단에 연결되어 있습니다
3. 퀴즈마다 질문이 3개 있습니다
4. 퀴즈는 빠짐없는 시험이 아니라 학습 내용을 강화하도록 설계되었습니다

### 퀴즈 번호

- 퀴즈 번호는 0~39입니다 (퀴즈는 총 40개입니다)
- 일반적으로 각 강의에는 강의 전 퀴즈와 강의 후 퀴즈가 있습니다
- 퀴즈 URL에는 퀴즈 번호가 포함됩니다: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## 일반적인 학습 흐름

### 학습 흐름 1: 완전 초보자 경로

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

### 학습 흐름 2: 특정 주제 학습

특정 주제에 관심이 있다면:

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

### 학습 흐름 3: 프로젝트 기반 학습

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### 학습 흐름 4: 클라우드 기반 데이터 과학

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

이 트랙에서는 Azure ML Studio와 Azure ML을 사용한 전통적인 머신러닝을 다룹니다
SDK v2를 사용합니다. 생성형 AI는 별도의 선택 주제입니다. 다음 자료를 활용하세요:
[초보자를 위한 생성형 AI](https://github.com/microsoft/generative-ai-for-beginners)
생성형 AI와 Microsoft Foundry를 소개합니다. 이는
이 강의를 완료하기 위한 선수 요건이 아닙니다.

## 독학자를 위한 팁

### 체계적으로 학습하기

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### 규칙적으로 연습하기

- 매일 또는 매주 정해진 학습 시간을 확보합니다
- 매주 최소 한 개의 강의를 완료합니다
- 이전에 학습한 강의를 주기적으로 복습합니다

### 커뮤니티에 참여하기

- 다음 채널에 참여하세요: [전용 Discord 채널](https://aka.ms/foundry/discord)
- 학습 진행 상황을 공유하고 질문하세요

### 나만의 프로젝트 만들기

강의를 완료한 후, 배운 개념을 개인 프로젝트에 적용해 보세요:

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

## 교사를 위한 팁

### 수업 환경 설정

1. 검토 [for-teachers.md](for-teachers.md) 자세한 안내를 확인하세요
2. Codespaces와 같은 공유 환경과 지원되는 과제 관리 도구를 선택합니다. GitHub Classroom은 2026년 8월에 서비스가 종료되었습니다. 자세한 내용은 다음을 참조하세요: [for-teachers.md](for-teachers.md).
3. 커뮤니케이션 채널을 마련합니다 (Discord, Slack 또는 Teams)

### 강의 계획

**권장 10주 일정:**

- **1~2주 차**: 소개 (강의 1~4)
- **3~4주 차**: 데이터 다루기 (강의 5~8)
- **5~6주 차**: 데이터 시각화 (강의 9~13)
- **7~8주 차**: 데이터 과학 수명 주기 (강의 14~16)
- **9주 차**: 클라우드 데이터 과학 (강의 17~19)
- **10주 차**: 실제 응용 및 최종 프로젝트 (강의 20)

### 오프라인으로 이용할 수 있도록 Docsify 실행하기

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### 과제 채점

- 학생 노트북에서 연습을 완료했는지 검토합니다
- 퀴즈 점수로 이해도를 확인합니다
- 데이터 과학 수명 주기 원칙을 활용해 최종 프로젝트를 평가합니다

### 과제 만들기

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

## 오프라인 학습

### 자료 다운로드

함께 제공되는 로컬 데이터 세트와 설치된 Python 라이브러리는 네트워크 연결 없이 사용할 수 있습니다. 문서 웹사이트는 여전히 CDN 자산을 불러오며, 원격 노트북, 동영상, 외부에서 호스팅되는 퀴즈, Azure 연습에는 각각 별도의 네트워크 연결이 필요합니다. 복제본에 모든 자료가 포함되어 있다고 가정하지 말고, 계획한 교실 활동을 사전에 오프라인에서 테스트하세요.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### 문서 로컬에서 실행하기

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### 퀴즈 앱 로컬에서 실행하기

```bash
cd quiz-app
npm run serve
```

## 번역된 콘텐츠 이용하기

40개 이상의 언어로 번역본을 제공합니다:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

각 번역본은 영어 버전과 동일한 구조를 유지합니다.

## 추가 자료

### Microsoft 교육과정 이어서 학습하기

- [초보자를 위한 머신러닝](https://github.com/microsoft/ML-For-Beginners): 데이터 준비 강의를 마친 뒤 전통적인 회귀, 분류, 군집화 및 모델 평가를 더 깊이 있게 학습합니다.
- [초보자를 위한 AI](https://github.com/microsoft/AI-For-Beginners): 기초적인 데이터 작업 흐름을 이해한 다음 신경망, 컴퓨터 비전, 언어 처리를 살펴봅니다.
- [초보자를 위한 웹 개발](https://github.com/microsoft/Web-Dev-For-Beginners): 강의 13의 대화형 시각화를 확장하기 전에 HTML, CSS, JavaScript 기술을 익힙니다.

이는 선택적인 후속 학습 과정이며 모든 강의의 선수 요건은 아닙니다. 이 과정의 클라우드 트랙은 계속해서 **Azure Machine Learning** 을 사용해 표 형식 데이터의 전통적인 머신러닝을 다루며, 최신 Studio 작업 흐름과 SDK v2를 사용합니다. 다른 AI 플랫폼으로 전환하지 않습니다.

### 계속 학습하기

- [Microsoft Learn](https://docs.microsoft.com/learn/) - 추가 학습 경로
- [학생 허브](https://docs.microsoft.com/learn/student-hub) - 학생을 위한 자료
- [Microsoft Foundry](https://aka.ms/foundry/forum) - 선택 사항인 AI 커뮤니티 포럼으로, 이 과정의 전통적인 Azure ML 트랙과는 별개입니다

### 관련 교육과정

- [초보자를 위한 AI](https://aka.ms/ai-beginners)
- [초보자를 위한 머신러닝](https://aka.ms/ml-beginners)
- [초보자를 위한 웹 개발](https://aka.ms/webdev-beginners)
- [초보자를 위한 생성형 AI](https://aka.ms/genai-beginners)

## 도움 받기

- 확인 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 일반적인 문제에 대한 해결 방법을 확인하세요
- 검색 [GitHub 이슈](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- 참여하기 [Discord](https://aka.ms/ds4beginners/discord)
- 참고 [CONTRIBUTING.md](CONTRIBUTING.md) 에서 문제를 보고하거나 기여하는 방법을 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->