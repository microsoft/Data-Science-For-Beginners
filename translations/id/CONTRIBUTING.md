# Berkontribusi pada Data Science untuk Pemula

Terima kasih atas minat Anda untuk berkontribusi pada kurikulum Data Science untuk Pemula! Kami menyambut kontribusi dari komunitas.

## Daftar Isi

- [Kode Etik](#code-of-conduct)
- [Bagaimana Cara Berkontribusi?](#how-can-i-contribute)
- [Memulai](#getting-started)
- [Panduan Kontribusi](#contribution-guidelines)
- [Proses Pull Request](#pull-request-process)
- [Panduan Gaya](#style-guidelines)
- [Perjanjian Lisensi Kontributor](#contributor-license-agreement)

## Kode Etik

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/).
Untuk informasi lebih lanjut, lihat [FAQ Kode Etik](https://opensource.microsoft.com/codeofconduct/faq/)
atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika memiliki pertanyaan atau komentar tambahan.

## Bagaimana Cara Berkontribusi?

### Melaporkan Bug

Untuk pertanyaan tentang kursus atau penyiapan, tanyakan di
[kanal Discord khusus](https://aka.ms/foundry/discord).
Untuk bug pada pelajaran atau contoh yang dapat direproduksi, periksa
[daftar issue](https://github.com/microsoft/Data-Science-For-Beginners/issues) yang sudah ada untuk menghindari duplikat.
Jika tidak yakin apakah masalah tersebut merupakan bug, tanyakan di Discord dan ceritakan hal yang sudah Anda coba.
Saat membuat laporan bug, sertakan detail sebanyak mungkin:

- **Gunakan judul yang jelas dan deskriptif**
- **Jelaskan langkah-langkah persis untuk mereproduksi masalah**
- **Berikan contoh spesifik** (cuplikan kode, tangkapan layar)
- **Jelaskan perilaku yang Anda amati dan perilaku yang diharapkan**
- **Sertakan detail lingkungan Anda** (OS, versi Python, browser)

Jangan sertakan kredensial atau data pribadi dalam laporan atau tangkapan layar. Laporkan dugaan
kerentanan keamanan secara pribadi seperti yang dijelaskan dalam [SECURITY.md](SECURITY.md).

### Mengusulkan Penyempurnaan

Kami menyambut usulan penyempurnaan! Saat mengusulkan penyempurnaan:

- **Gunakan judul yang jelas dan deskriptif**
- **Berikan deskripsi terperinci tentang penyempurnaan yang diusulkan**
- **Jelaskan alasan penyempurnaan ini akan bermanfaat**
- **Cantumkan fitur serupa di proyek lain, jika ada**

### Berkontribusi pada Dokumentasi

Penyempurnaan dokumentasi selalu kami hargai:

- **Perbaiki salah ketik dan kesalahan tata bahasa**
- **Perjelas penjelasan**
- **Tambahkan dokumentasi yang belum tersedia**
- **Perbarui informasi yang sudah usang**
- **Tambahkan contoh atau kasus penggunaan**

### Berkontribusi pada Kode

Kami menyambut kontribusi kode, termasuk:

- **Pelajaran atau latihan baru**
- **Perbaikan bug**
- **Penyempurnaan notebook yang sudah ada**
- **Dataset atau contoh baru**
- **Penyempurnaan aplikasi kuis**

## Memulai

### Prasyarat

Sebelum berkontribusi, pastikan Anda memiliki:

1. Akun GitHub
2. Git yang terpasang di sistem Anda
3. Python 3.12 atau 3.13 dan lingkungan root `requirements.txt` untuk pelajaran Python lokal
4. Node.js dan npm (untuk kontribusi pada aplikasi kuis)
5. Pemahaman tentang struktur kurikulum

Lihat [INSTALLATION.md](INSTALLATION.md) untuk petunjuk penyiapan terperinci.

### Fork dan Kloning

1. **Fork repositori** di GitHub
2. **Kloning fork Anda** secara lokal:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Tambahkan remote upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Buat Branch

Buat branch baru untuk pekerjaan Anda:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Konvensi penamaan branch:

- `feature/` - Fitur atau pelajaran baru
- `fix/` - Perbaikan bug
- `docs/` - Perubahan dokumentasi
- `refactor/` - Refaktor kode

## Panduan Kontribusi

### Untuk Konten Pelajaran

Saat berkontribusi pada pelajaran atau mengubah pelajaran yang sudah ada:

1. **Ikuti struktur yang sudah ada**:
   - README.md dengan konten pelajaran
   - Notebook Jupyter dengan latihan
   - Tugas (jika berlaku)
   - Tautan ke kuis sebelum dan sesudah

2. **Sertakan elemen-elemen berikut**:
   - Tujuan pembelajaran yang jelas
   - Penjelasan langkah demi langkah
   - Contoh kode dengan komentar
   - Latihan untuk praktik
   - Tautan ke sumber daya tambahan

3. **Pastikan aksesibilitas**:
   - Gunakan bahasa yang jelas dan sederhana
   - Sertakan teks alternatif untuk gambar
   - Sertakan komentar kode
   - Pertimbangkan beragam gaya belajar

### Untuk Notebook Jupyter

1. **Hapus semua output** sebelum melakukan commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Sertakan sel Markdown** dengan penjelasan

3. **Gunakan pemformatan yang konsisten**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Uji notebook Anda** secara menyeluruh sebelum mengirimkannya

### Untuk Kode Python

Ikuti panduan gaya [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Untuk Kontribusi Aplikasi Kuis

Saat mengubah aplikasi kuis:

1. **Uji secara lokal**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Jalankan linter**:
   ```bash
   npm run lint
   ```

3. **Pastikan build berhasil**:
   ```bash
   npm run build
   ```

4. **Ikuti panduan gaya Vue.js** dan pola yang sudah ada

### Untuk Terjemahan

Saat menambahkan atau memperbarui terjemahan:

1. Ikuti struktur di folder `translations/` folder
2. Gunakan kode bahasa sebagai nama folder (misalnya, `fr` untuk bahasa Prancis)
3. Pertahankan struktur file yang sama seperti versi bahasa Inggris
4. Perbarui tautan kuis agar menyertakan parameter bahasa: `?loc=fr`
5. Uji semua tautan dan pemformatan

## Proses Pull Request

### Sebelum Mengirimkan

1. **Perbarui branch Anda** dengan perubahan terbaru:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Uji perubahan Anda**:
   - Jalankan semua notebook yang diubah
   - Uji aplikasi kuis jika diubah
   - Pastikan semua tautan berfungsi
   - Periksa kesalahan ejaan dan tata bahasa

3. **Lakukan commit atas perubahan Anda**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Tulis pesan commit yang jelas:
   - Gunakan bentuk waktu kini ("Add feature", bukan "Added feature")
   - Gunakan kalimat perintah ("Move cursor to...", bukan "Moves cursor to...")
   - Batasi baris pertama hingga 72 karakter
   - Cantumkan referensi issue dan pull request jika relevan

4. **Push ke fork Anda**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Membuat Pull Request

1. Buka [repositori](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik "Pull requests" → "New pull request"
3. Klik "compare across forks"
4. Pilih fork dan branch Anda
5. Klik "Create pull request"

### Format Judul PR

Gunakan judul yang jelas dan deskriptif dengan format berikut:

```text
[Component] Brief description
```

Contoh:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Deskripsi PR

Sertakan hal-hal berikut dalam deskripsi PR Anda:

- **Apa**: Perubahan apa yang Anda buat?
- **Mengapa**: Mengapa perubahan ini diperlukan?
- **Bagaimana**: Bagaimana Anda menerapkan perubahan tersebut?
- **Pengujian**: Bagaimana Anda menguji perubahan tersebut?
- **Tangkapan layar**: Sertakan tangkapan layar untuk perubahan visual
- **Issue Terkait**: Tautkan ke issue terkait (misalnya, "Memperbaiki #123")

### Proses Tinjauan

1. **Pemeriksaan otomatis** akan dijalankan pada PR Anda
2. **Para pemelihara akan meninjau** kontribusi Anda
3. **Tanggapi masukan** dengan membuat commit tambahan
4. Setelah disetujui, seorang **pemelihara akan menggabungkan** PR Anda

### Setelah PR Anda Digabungkan

1. Hapus branch Anda:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Perbarui fork Anda:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Panduan Gaya

### Markdown

- Gunakan tingkat heading secara konsisten
- Sertakan baris kosong di antara bagian
- Gunakan blok kode dengan penanda bahasa:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Tambahkan teks alternatif pada gambar: `![Alt text](image.png)`
- Jaga panjang baris agar tetap wajar (sekitar 80-100 karakter)

### Python

- Ikuti panduan gaya PEP 8
- Gunakan nama variabel yang bermakna
- Tambahkan docstring ke fungsi
- Sertakan petunjuk tipe jika sesuai:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Ikuti pola komponen Vue.js 3 yang sudah ada
- Gunakan konfigurasi ESLint yang disediakan
- Tulis komponen modular yang dapat digunakan ulang
- Tambahkan komentar untuk logika yang rumit

### Pengaturan File

- Simpan file terkait secara berdekatan
- Gunakan nama file yang deskriptif
- Ikuti struktur direktori yang sudah ada
- Jangan commit file yang tidak diperlukan (.DS_Store, .pyc, node_modules, dan sebagainya.)

## Perjanjian Lisensi Kontributor

Proyek ini menyambut kontribusi dan saran. Sebagian besar kontribusi mengharuskan Anda
menyetujui Perjanjian Lisensi Kontributor (CLA) yang menyatakan bahwa Anda berhak untuk,
dan benar-benar memberikan kepada kami hak untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi
https://cla.microsoft.com.

Saat mengirimkan pull request, CLA-bot akan secara otomatis menentukan apakah Anda perlu
memberikan CLA dan menambahkan keterangan yang sesuai pada PR (misalnya, label, komentar). Cukup ikuti
petunjuk yang diberikan oleh bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

## Ada Pertanyaan?

Untuk bantuan terkait kursus atau penyiapan, tanyakan di
[kanal Discord khusus](https://aka.ms/foundry/discord).
Lihat [SUPPORT.md](SUPPORT.md) untuk panduan penyiapan dan
petunjuk untuk melaporkan bug yang dapat direproduksi atau meminta fitur.

## Terima Kasih!

Kontribusi Anda membuat kurikulum ini lebih baik bagi semua orang. Terima kasih telah meluangkan waktu untuk berkontribusi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->