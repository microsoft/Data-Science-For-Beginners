# Panduan Penggunaan

Panduan ini menyediakan contoh dan aliran kerja lazim untuk menggunakan kurikulum Sains Data untuk Pemula.

## Kandungan

- [Cara Menggunakan Kurikulum Ini](#how-to-use-this-curriculum)
- [Mempelajari Pelajaran](#working-with-lessons)
- [Menggunakan Buku Nota Jupyter](#working-with-jupyter-notebooks)
- [Menggunakan Aplikasi Kuiz](#using-the-quiz-application)
- [Aliran Kerja Lazim](#common-workflows)
- [Petua untuk Pembelajaran Kendiri](#tips-for-self-learners)
- [Petua untuk Guru](#tips-for-teachers)

## Cara Menggunakan Kurikulum Ini

Kurikulum ini direka bentuk supaya fleksibel dan boleh digunakan dalam pelbagai cara:

- **Pembelajaran mengikut kadar sendiri**: Ikuti pelajaran secara kendiri mengikut kelajuan anda sendiri
- **Pengajaran di bilik darjah**: Gunakan sebagai kursus berstruktur dengan pengajaran berpandu
- **Kumpulan belajar**: Belajar secara kolaboratif bersama rakan sebaya
- **Format bengkel**: Sesi pembelajaran intensif jangka pendek

## Mempelajari Pelajaran

Setiap pelajaran mengikut struktur yang konsisten untuk memaksimumkan pembelajaran:

### Struktur Pelajaran

1. **Kuiz sebelum pelajaran**: Uji pengetahuan sedia ada anda
2. **Nota lakaran** (Pilihan): Ringkasan visual konsep utama
3. **Video** (Pilihan): Kandungan video tambahan
4. **Pelajaran bertulis**: Konsep dan penerangan teras
5. **Buku Nota Jupyter**: Latihan pengekodan amali
6. **Tugasan**: Amalkan perkara yang telah anda pelajari
7. **Kuiz selepas pelajaran**: Kukuhkan pemahaman anda

### Contoh Aliran Kerja untuk Satu Pelajaran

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

## Menggunakan Buku Nota Jupyter

### Memulakan Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Menjalankan Sel Buku Nota

1. **Jalankan sel**: Tekan `Shift + Enter` atau klik butang "Run"
2. **Jalankan semua sel**: Dalam JupyterLab, pilih "Run" → "Run All Cells"
3. **Mulakan semula kernel**: Pilih "Kernel" → "Restart" jika anda menghadapi masalah

### Contoh: Bekerja dengan Data dalam Buku Nota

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

### Menyimpan Hasil Kerja Anda

- Jupyter menyimpan secara automatik dari semasa ke semasa
- Simpan secara manual: Tekan `Ctrl + S` (atau `Cmd + S` pada macOS)
- Kemajuan anda disimpan dalam `.ipynb` fail

## Menggunakan Aplikasi Kuiz

### Menjalankan Aplikasi Kuiz Secara Setempat

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Menjawab Kuiz

1. Pautan ke kuiz sebelum pelajaran terdapat di bahagian atas setiap pelajaran
2. Pautan ke kuiz selepas pelajaran terdapat di bahagian bawah setiap pelajaran
3. Setiap kuiz mempunyai 3 soalan
4. Kuiz direka untuk mengukuhkan pembelajaran, bukan untuk menguji secara menyeluruh

### Penomboran Kuiz

- Kuiz bernombor 0-39 (Jumlah 40 kuiz)
- Biasanya setiap pelajaran mempunyai kuiz sebelum dan selepas pelajaran
- URL kuiz menyertakan nombor kuiz: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Aliran Kerja Lazim

### Aliran Kerja 1: Laluan untuk Pemula Sepenuhnya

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

### Aliran Kerja 2: Pembelajaran Mengikut Topik

Jika anda berminat dengan topik tertentu:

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

### Aliran Kerja 3: Pembelajaran Berasaskan Projek

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Aliran Kerja 4: Sains Data Berasaskan Awan

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Laluan ini menggunakan pembelajaran mesin klasik dalam Azure ML Studio dan Azure ML
SDK v2. AI Generatif ialah topik berasingan yang pilihan: gunakan
[AI Generatif untuk Pemula](https://github.com/microsoft/generative-ai-for-beginners)
untuk pengenalan kepada AI generatif dan Microsoft Foundry. Ia bukan
prasyarat untuk menyelesaikan pelajaran ini.

## Petua untuk Pembelajaran Kendiri

### Kekal Teratur

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Berlatih Secara Berkala

- Luangkan masa khusus setiap hari atau minggu
- Selesaikan sekurang-kurangnya satu pelajaran setiap minggu
- Semak semula pelajaran terdahulu dari semasa ke semasa

### Libatkan Diri dengan Komuniti

- Sertai [saluran Discord khusus](https://aka.ms/foundry/discord)
- Kongsi kemajuan anda dan ajukan soalan

### Bina Projek Anda Sendiri

Selepas menyelesaikan pelajaran, gunakan konsep yang dipelajari dalam projek peribadi:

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

## Petua untuk Guru

### Persediaan Bilik Darjah

1. Semak [for-teachers.md](for-teachers.md) untuk panduan terperinci
2. Pilih persekitaran kongsi, seperti Codespaces, dan alat pengurusan tugasan yang disokong. GitHub Classroom ditamatkan pada Ogos 2026; lihat [for-teachers.md](for-teachers.md).
3. Wujudkan saluran komunikasi (Discord, Slack atau Teams)

### Perancangan Pelajaran

**Jadual 10 Minggu yang Dicadangkan:**

- **Minggu 1-2**: Pengenalan (Pelajaran 1-4)
- **Minggu 3-4**: Bekerja dengan Data (Pelajaran 5-8)
- **Minggu 5-6**: Visualisasi Data (Pelajaran 9-13)
- **Minggu 7-8**: Kitar Hayat Sains Data (Pelajaran 14-16)
- **Minggu 9**: Sains Data Awan (Pelajaran 17-19)
- **Minggu 10**: Aplikasi Dunia Sebenar & Projek Akhir (Pelajaran 20)

### Menjalankan Docsify untuk Akses Luar Talian

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Pemarkahan Tugasan

- Semak buku nota pelajar untuk latihan yang telah diselesaikan
- Semak tahap pemahaman melalui markah kuiz
- Nilai projek akhir menggunakan prinsip kitar hayat sains data

### Mencipta Tugasan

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

## Bekerja di Luar Talian

### Muat Turun Sumber

Set data tempatan yang disertakan dan pustaka Python yang dipasang boleh digunakan tanpa sambungan rangkaian. Laman web dokumentasi masih memuatkan aset CDN, manakala buku nota jauh, video, kuiz yang dihoskan di tempat lain dan latihan Azure mempunyai keperluan rangkaian tersendiri. Uji aktiviti bilik darjah yang dirancang terlebih dahulu dalam keadaan luar talian dan jangan anggap salinan repositori mengandungi setiap sumber.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Jalankan Dokumentasi Secara Setempat

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Jalankan Aplikasi Kuiz Secara Setempat

```bash
cd quiz-app
npm run serve
```

## Mengakses Kandungan Terjemahan

Terjemahan tersedia dalam lebih daripada 40 bahasa:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Setiap terjemahan mengekalkan struktur yang sama seperti versi bahasa Inggeris.

## Sumber Tambahan

### Teruskan dengan kurikulum Microsoft

- [Pembelajaran Mesin untuk Pemula](https://github.com/microsoft/ML-For-Beginners): mendalami regresi klasik, pengelasan, pengelompokan dan penilaian model selepas pelajaran penyediaan data.
- [AI untuk Pemula](https://github.com/microsoft/AI-For-Beginners): terokai rangkaian neural, penglihatan komputer dan pemprosesan bahasa selepas anda memahami aliran kerja asas data.
- [Pembangunan Web untuk Pemula](https://github.com/microsoft/Web-Dev-For-Beginners): bina kemahiran HTML, CSS dan JavaScript sebelum mengembangkan visualisasi interaktif dalam pelajaran 13.

Ini ialah langkah seterusnya yang pilihan, bukan prasyarat untuk setiap pelajaran. Laluan awan dalam kursus ini kekal menggunakan **Azure Machine Learning** untuk ML jadual klasik, dengan aliran kerja Studio semasa dan SDK v2; laluan ini tidak beralih kepada platform AI lain.

### Teruskan Pembelajaran

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Laluan pembelajaran tambahan
- [Hab Pelajar](https://docs.microsoft.com/learn/student-hub) - Sumber untuk pelajar
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Forum komuniti AI pilihan, berasingan daripada laluan Azure ML klasik dalam kursus ini

### Kurikulum Berkaitan

- [AI untuk Pemula](https://aka.ms/ai-beginners)
- [ML untuk Pemula](https://aka.ms/ml-beginners)
- [Pembangunan Web untuk Pemula](https://aka.ms/webdev-beginners)
- [AI Generatif untuk Pemula](https://aka.ms/genai-beginners)

## Dapatkan Bantuan

- Semak [TROUBLESHOOTING.md](TROUBLESHOOTING.md) untuk masalah lazim
- Cari [Isu GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Sertai [Discord](https://aka.ms/ds4beginners/discord)
- Semak [CONTRIBUTING.md](CONTRIBUTING.md) untuk melaporkan masalah atau menyumbang

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->