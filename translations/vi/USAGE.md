# Hướng dẫn sử dụng

Hướng dẫn này cung cấp các ví dụ và quy trình làm việc phổ biến để sử dụng chương trình học Data Science for Beginners.

## Mục lục

- [Cách sử dụng chương trình học này](#how-to-use-this-curriculum)
- [Làm việc với các bài học](#working-with-lessons)
- [Làm việc với Jupyter Notebook](#working-with-jupyter-notebooks)
- [Sử dụng ứng dụng câu đố](#using-the-quiz-application)
- [Các quy trình làm việc phổ biến](#common-workflows)
- [Mẹo dành cho người tự học](#tips-for-self-learners)
- [Mẹo dành cho giáo viên](#tips-for-teachers)

## Cách sử dụng chương trình học này

Chương trình học này được thiết kế linh hoạt và có thể được sử dụng theo nhiều cách:

- **Tự học theo tiến độ cá nhân**: Tự học các bài học theo tốc độ của riêng bạn
- **Giảng dạy trên lớp**: Sử dụng như một khóa học có cấu trúc với sự hướng dẫn của giáo viên
- **Nhóm học tập**: Cùng học với bạn bè
- **Hình thức hội thảo**: Các buổi học tập chuyên sâu trong thời gian ngắn

## Làm việc với các bài học

Mỗi bài học tuân theo một cấu trúc nhất quán nhằm tối đa hóa hiệu quả học tập:

### Cấu trúc bài học

1. **Câu đố trước bài học**: Kiểm tra kiến thức hiện có của bạn
2. **Sketchnote** (Tùy chọn): Tóm tắt trực quan các khái niệm chính
3. **Video** (Tùy chọn): Nội dung video bổ trợ
4. **Bài học dạng văn bản**: Các khái niệm cốt lõi và phần giải thích
5. **Jupyter Notebook**: Bài tập lập trình thực hành
6. **Bài tập**: Thực hành những gì bạn đã học
7. **Câu đố sau bài học**: Củng cố kiến thức của bạn

### Quy trình làm việc mẫu cho một bài học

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

## Làm việc với Jupyter Notebook

### Khởi chạy Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Chạy các ô trong Notebook

1. **Thực thi một ô**: Nhấn `Shift + Enter` hoặc nhấp vào nút "Run"
2. **Thực thi tất cả các ô**: Trong JupyterLab, chọn "Run" → "Run All Cells"
3. **Khởi động lại kernel**: Chọn "Kernel" → "Restart" nếu gặp sự cố

### Ví dụ: Làm việc với dữ liệu trong Notebook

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

### Lưu bài làm

- Jupyter tự động lưu định kỳ
- Lưu thủ công: Nhấn `Ctrl + S` (hoặc `Cmd + S` trên macOS)
- Tiến độ của bạn được lưu trong tệp `.ipynb` tệp

## Sử dụng ứng dụng câu đố

### Chạy ứng dụng câu đố trên máy cục bộ

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Làm câu đố

1. Liên kết đến câu đố trước bài học nằm ở đầu mỗi bài học
2. Liên kết đến câu đố sau bài học nằm ở cuối mỗi bài học
3. Mỗi câu đố có 3 câu hỏi
4. Các câu đố được thiết kế để củng cố kiến thức, không phải để kiểm tra toàn diện

### Đánh số câu đố

- Các câu đố được đánh số từ 0 đến 39 (Tổng cộng 40 câu đố)
- Mỗi bài học thường có một câu đố trước và một câu đố sau bài học
- URL của câu đố bao gồm số thứ tự câu đố: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Các quy trình làm việc phổ biến

### Quy trình 1: Lộ trình dành cho người mới bắt đầu hoàn toàn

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

### Quy trình 2: Học theo chủ đề cụ thể

Nếu bạn quan tâm đến một chủ đề cụ thể:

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

### Quy trình 3: Học tập dựa trên dự án

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Quy trình 4: Khoa học dữ liệu trên nền tảng đám mây

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Lộ trình này sử dụng học máy cổ điển trong Azure ML Studio và Azure ML
SDK v2. AI tạo sinh là một chủ đề riêng biệt, không bắt buộc: hãy sử dụng
[AI tạo sinh cho người mới bắt đầu](https://github.com/microsoft/generative-ai-for-beginners)
để tìm hiểu khái quát về AI tạo sinh và Microsoft Foundry. Đây không phải là
điều kiện tiên quyết để hoàn thành các bài học này.

## Mẹo dành cho người tự học

### Sắp xếp việc học

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Thực hành thường xuyên

- Dành thời gian cố định mỗi ngày hoặc mỗi tuần
- Hoàn thành ít nhất một bài học mỗi tuần
- Định kỳ ôn lại các bài học trước

### Tham gia cộng đồng

- Tham gia [kênh Discord dành riêng](https://aka.ms/foundry/discord)
- Chia sẻ tiến độ học tập và đặt câu hỏi

### Tự xây dựng dự án

Sau khi hoàn thành các bài học, hãy áp dụng các khái niệm vào dự án cá nhân:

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

## Mẹo dành cho giáo viên

### Chuẩn bị lớp học

1. Xem lại [for-teachers.md](for-teachers.md) để biết hướng dẫn chi tiết
2. Chọn một môi trường dùng chung, chẳng hạn như Codespaces, và một công cụ quản lý bài tập được hỗ trợ. GitHub Classroom đã ngừng hoạt động vào tháng 8 năm 2026; xem [for-teachers.md](for-teachers.md).
3. Thiết lập một kênh liên lạc (Discord, Slack hoặc Teams)

### Lập kế hoạch bài học

**Lịch trình 10 tuần đề xuất:**

- **Tuần 1–2**: Giới thiệu (Bài học 1–4)
- **Tuần 3–4**: Làm việc với dữ liệu (Bài học 5–8)
- **Tuần 5–6**: Trực quan hóa dữ liệu (Bài học 9–13)
- **Tuần 7–8**: Vòng đời khoa học dữ liệu (Bài học 14–16)
- **Tuần 9**: Khoa học dữ liệu trên đám mây (Bài học 17–19)
- **Tuần 10**: Ứng dụng thực tế và dự án cuối khóa (Bài học 20)

### Chạy Docsify để truy cập ngoại tuyến

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Chấm điểm bài tập

- Xem lại notebook của học sinh để kiểm tra các bài tập đã hoàn thành
- Kiểm tra mức độ hiểu bài thông qua điểm câu đố
- Đánh giá dự án cuối khóa dựa trên các nguyên tắc vòng đời khoa học dữ liệu

### Tạo bài tập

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

## Làm việc ngoại tuyến

### Tải xuống tài nguyên

Có thể sử dụng các bộ dữ liệu cục bộ đi kèm và thư viện Python đã cài đặt mà không cần kết nối mạng. Trang web tài liệu vẫn tải các tài nguyên CDN; notebook từ xa, video, câu đố được lưu trữ ở nơi khác và bài tập Azure có yêu cầu mạng riêng. Hãy thử nghiệm trước các hoạt động trên lớp dự định thực hiện khi ngoại tuyến thay vì cho rằng bản sao kho lưu trữ có đủ mọi tài nguyên.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Chạy tài liệu trên máy cục bộ

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Chạy ứng dụng câu đố trên máy cục bộ

```bash
cd quiz-app
npm run serve
```

## Truy cập nội dung đã dịch

Bản dịch có sẵn bằng hơn 40 ngôn ngữ:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Mỗi bản dịch giữ nguyên cấu trúc của phiên bản tiếng Anh.

## Tài nguyên bổ sung

### Tiếp tục với các chương trình học của Microsoft

- [Học máy cho người mới bắt đầu](https://github.com/microsoft/ML-For-Beginners): đào sâu kiến thức về hồi quy, phân loại, phân cụm cổ điển và đánh giá mô hình sau các bài học về chuẩn bị dữ liệu.
- [AI cho người mới bắt đầu](https://github.com/microsoft/AI-For-Beginners): tìm hiểu mạng nơ-ron, thị giác máy tính và xử lý ngôn ngữ sau khi bạn nắm được quy trình làm việc nền tảng với dữ liệu.
- [Phát triển web cho người mới bắt đầu](https://github.com/microsoft/Web-Dev-For-Beginners): trau dồi kỹ năng HTML, CSS và JavaScript trước khi mở rộng phần trực quan hóa tương tác của bài học 13.

Đây là các bước học tiếp theo không bắt buộc, không phải điều kiện tiên quyết cho mọi bài học. Lộ trình đám mây trong khóa học này vẫn sử dụng **Azure Machine Learning** cho ML dạng bảng cổ điển, với quy trình làm việc Studio hiện hành và SDK v2; lộ trình này không chuyển sang một nền tảng AI khác.

### Tiếp tục học tập

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Các lộ trình học tập bổ sung
- [Trung tâm học sinh](https://docs.microsoft.com/learn/student-hub) - Tài nguyên dành cho học sinh
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Diễn đàn cộng đồng AI tùy chọn, tách biệt với lộ trình Azure ML cổ điển của khóa học này

### Các chương trình học liên quan

- [AI cho người mới bắt đầu](https://aka.ms/ai-beginners)
- [ML cho người mới bắt đầu](https://aka.ms/ml-beginners)
- [Phát triển web cho người mới bắt đầu](https://aka.ms/webdev-beginners)
- [AI tạo sinh cho người mới bắt đầu](https://aka.ms/genai-beginners)

## Nhận trợ giúp

- Xem [TROUBLESHOOTING.md](TROUBLESHOOTING.md) để tìm các sự cố thường gặp
- Tìm kiếm [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Tham gia [Discord](https://aka.ms/ds4beginners/discord)
- Xem [CONTRIBUTING.md](CONTRIBUTING.md) để báo cáo sự cố hoặc đóng góp

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->