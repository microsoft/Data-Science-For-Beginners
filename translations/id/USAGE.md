# Panduan Penggunaan

Panduan ini memberikan contoh dan alur kerja umum untuk menggunakan kurikulum Data Science for Beginners.

## Daftar Isi

- [Cara Menggunakan Kurikulum Ini](#how-to-use-this-curriculum)
- [Mempelajari Pelajaran](#working-with-lessons)
- [Menggunakan Notebook Jupyter](#working-with-jupyter-notebooks)
- [Menggunakan Aplikasi Kuis](#using-the-quiz-application)
- [Alur Kerja Umum](#common-workflows)
- [Tips untuk Pembelajar Mandiri](#tips-for-self-learners)
- [Tips untuk Pengajar](#tips-for-teachers)

## Cara Menggunakan Kurikulum Ini

Kurikulum ini dirancang agar fleksibel dan dapat digunakan dengan berbagai cara:

- **Belajar mandiri**: Pelajari materi secara mandiri dengan kecepatan Anda sendiri
- **Pengajaran di kelas**: Gunakan sebagai kursus terstruktur dengan bimbingan pengajar
- **Kelompok belajar**: Belajar secara kolaboratif dengan teman sebaya
- **Format lokakarya**: Sesi belajar intensif jangka pendek

## Mempelajari Pelajaran

Setiap pelajaran mengikuti struktur yang konsisten untuk memaksimalkan pembelajaran:

### Struktur Pelajaran

1. **Kuis Sebelum Pelajaran**: Uji pengetahuan yang sudah Anda miliki
2. **Sketchnote** (Opsional): Ringkasan visual konsep-konsep utama
3. **Video** (Opsional): Konten video tambahan
4. **Pelajaran Tertulis**: Konsep inti dan penjelasannya
5. **Notebook Jupyter**: Latihan coding langsung
6. **Tugas**: Latih apa yang telah Anda pelajari
7. **Kuis Setelah Pelajaran**: Perkuat pemahaman Anda

### Contoh Alur Kerja untuk Sebuah Pelajaran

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

## Menggunakan Notebook Jupyter

### Memulai Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Menjalankan Sel Notebook

1. **Jalankan sebuah sel**: Tekan `Shift + Enter` atau klik tombol "Run"
2. **Jalankan semua sel**: Di JupyterLab, pilih "Run" → "Run All Cells"
3. **Mulai ulang kernel**: Pilih "Kernel" → "Restart" jika Anda mengalami masalah

### Contoh: Bekerja dengan Data di Notebook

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

### Menyimpan Pekerjaan Anda

- Jupyter menyimpan secara otomatis secara berkala
- Simpan secara manual: Tekan `Ctrl + S` (atau `Cmd + S` di macOS)
- Progres Anda disimpan dalam `.ipynb` file

## Menggunakan Aplikasi Kuis

### Menjalankan Aplikasi Kuis Secara Lokal

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Mengerjakan Kuis

1. Kuis sebelum pelajaran ditautkan di bagian atas setiap pelajaran
2. Kuis setelah pelajaran ditautkan di bagian bawah setiap pelajaran
3. Setiap kuis memiliki 3 pertanyaan
4. Kuis dirancang untuk memperkuat pembelajaran, bukan untuk menguji secara menyeluruh

### Penomoran Kuis

- Kuis diberi nomor 0-39 (total 40 kuis)
- Setiap pelajaran biasanya memiliki kuis sebelum dan sesudah pelajaran
- URL kuis menyertakan nomor kuis: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Alur Kerja Umum

### Alur Kerja 1: Jalur untuk Pemula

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

### Alur Kerja 2: Belajar Berdasarkan Topik

Jika Anda tertarik pada topik tertentu:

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

### Alur Kerja 3: Belajar Berbasis Proyek

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Alur Kerja 4: Ilmu Data Berbasis Cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Jalur ini menggunakan pembelajaran mesin klasik di Azure ML Studio dan Azure ML
SDK v2. AI Generatif merupakan topik opsional yang terpisah: gunakan
[AI Generatif untuk Pemula](https://github.com/microsoft/generative-ai-for-beginners)
sebagai pengantar AI generatif dan Microsoft Foundry. Materi ini bukan
prasyarat untuk menyelesaikan pelajaran-pelajaran ini.

## Tips untuk Pembelajar Mandiri

### Tetap Teratur

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Berlatih Secara Teratur

- Luangkan waktu khusus setiap hari atau setiap minggu
- Selesaikan setidaknya satu pelajaran setiap minggu
- Tinjau pelajaran sebelumnya secara berkala

### Berinteraksi dengan Komunitas

- Bergabunglah dengan [kanal Discord khusus](https://aka.ms/foundry/discord)
- Bagikan progres Anda dan ajukan pertanyaan

### Buat Proyek Anda Sendiri

Setelah menyelesaikan pelajaran, terapkan konsep-konsepnya pada proyek pribadi:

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

## Tips untuk Pengajar

### Persiapan Kelas

1. Tinjau [for-teachers.md](for-teachers.md) untuk panduan terperinci
2. Pilih lingkungan bersama, seperti Codespaces, dan alat pengelolaan tugas yang didukung. GitHub Classroom dihentikan pada Agustus 2026; lihat [for-teachers.md](for-teachers.md).
3. Siapkan saluran komunikasi (Discord, Slack, atau Teams)

### Perencanaan Pelajaran

**Jadwal 10 Minggu yang Disarankan:**

- **Minggu 1-2**: Pengantar (Pelajaran 1-4)
- **Minggu 3-4**: Bekerja dengan Data (Pelajaran 5-8)
- **Minggu 5-6**: Visualisasi Data (Pelajaran 9-13)
- **Minggu 7-8**: Siklus Hidup Ilmu Data (Pelajaran 14-16)
- **Minggu 9**: Ilmu Data Cloud (Pelajaran 17-19)
- **Minggu 10**: Penerapan di Dunia Nyata & Proyek Akhir (Pelajaran 20)

### Menjalankan Docsify untuk Akses Offline

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Penilaian Tugas

- Tinjau notebook siswa untuk memastikan latihan telah diselesaikan
- Periksa pemahaman melalui nilai kuis
- Nilai proyek akhir menggunakan prinsip siklus hidup ilmu data

### Membuat Tugas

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

## Bekerja Offline

### Mengunduh Sumber Daya

Dataset lokal yang disertakan dan pustaka Python yang telah diinstal dapat digunakan tanpa koneksi jaringan. Situs dokumentasi tetap memuat aset CDN, sedangkan notebook jarak jauh, video, kuis yang dihosting di tempat lain, dan latihan Azure memiliki kebutuhan jaringan tersendiri. Uji kegiatan kelas yang direncanakan dalam keadaan offline terlebih dahulu, alih-alih berasumsi bahwa hasil kloning mencakup semua sumber daya.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Menjalankan Dokumentasi Secara Lokal

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Menjalankan Aplikasi Kuis Secara Lokal

```bash
cd quiz-app
npm run serve
```

## Mengakses Konten Terjemahan

Terjemahan tersedia dalam lebih dari 40 bahasa:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Setiap terjemahan mempertahankan struktur yang sama dengan versi bahasa Inggris.

## Sumber Daya Tambahan

### Lanjutkan dengan kurikulum Microsoft

- [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners): pelajari lebih dalam regresi klasik, klasifikasi, klasterisasi, dan evaluasi model setelah pelajaran persiapan data.
- [AI for Beginners](https://github.com/microsoft/AI-For-Beginners): pelajari jaringan saraf, visi komputer, dan pemrosesan bahasa setelah memahami alur kerja dasar data.
- [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners): pelajari HTML, CSS, dan JavaScript sebelum mengembangkan visualisasi interaktif pada pelajaran 13.

Ini adalah langkah lanjutan opsional, bukan prasyarat untuk setiap pelajaran. Jalur cloud dalam kursus ini tetap menggunakan **Azure Machine Learning** untuk ML tabular klasik, dengan alur kerja Studio terkini dan SDK v2; jalur ini tidak beralih ke platform AI lain.

### Lanjutkan Belajar

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Jalur pembelajaran tambahan
- [Pusat Siswa](https://docs.microsoft.com/learn/student-hub) - Sumber daya untuk siswa
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Forum komunitas AI opsional, terpisah dari jalur Azure ML klasik dalam kursus ini

### Kurikulum Terkait

- [AI for Beginners](https://aka.ms/ai-beginners)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [Generative AI for Beginners](https://aka.ms/genai-beginners)

## Mendapatkan Bantuan

- Lihat [TROUBLESHOOTING.md](TROUBLESHOOTING.md) untuk mengetahui masalah umum
- Cari [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Bergabunglah dengan [Discord](https://aka.ms/ds4beginners/discord)
- Tinjau [CONTRIBUTING.md](CONTRIBUTING.md) untuk melaporkan masalah atau berkontribusi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->