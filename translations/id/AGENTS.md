# AGENTS.md

## Ikhtisar Proyek

Data Science for Beginners adalah kurikulum komprehensif selama 10 minggu dengan 20 pelajaran, yang dibuat oleh Microsoft Azure Cloud Advocates. Repositori ini merupakan sumber belajar yang mengajarkan konsep dasar ilmu data melalui pelajaran berbasis proyek, termasuk notebook Jupyter, kuis interaktif, dan tugas praktik.

Gunakan [study_guide.md](study_guide.md) untuk panduan belajar,
[INSTALLATION.md](INSTALLATION.md) untuk lingkungan yang didukung,
[VALIDATION.md](VALIDATION.md) untuk pemeriksaan penerimaan, dan
[CHANGELOG.md](CHANGELOG.md) untuk riwayat pembaruan versi bahasa Inggris.

**Teknologi Utama:**

- **Notebook Jupyter**: Media pembelajaran utama yang menggunakan Python 3
- **Pustaka Python**: pandas, numpy, matplotlib untuk analisis dan visualisasi data
- **Vue.js 3 dan Vite**: Aplikasi kuis (folder quiz-app)
- **Docsify**: Hosting dokumentasi lokal; aset CDN tetap memerlukan akses jaringan
- **Node.js/npm**: Manajemen paket untuk komponen JavaScript
- **Markdown**: Semua konten dan dokumentasi pelajaran
- **R dan SQL**: Contoh R terpisah dan latihan data relasional lokal
- **Azure Machine Learning SDK v2**: Pembelajaran mesin klasik untuk data tabular; memerlukan lingkungan Python terpisah dan validasi layanan aktif

**Arsitektur:**

- Repositori pendidikan multibahasa dengan terjemahan yang ekstensif
- Disusun ke dalam modul pelajaran (1-Introduction hingga 6-Data-Science-In-Wild)
- Setiap pelajaran mencakup README, notebook, tugas, dan kuis
- Aplikasi kuis Vue.js mandiri untuk penilaian sebelum/dan sesudah pelajaran
- GitHub Codespaces dapat digunakan setelah penyiapan yang didokumentasikan; tidak ada konfigurasi Dev Container yang disertakan dalam repositori

## Cakupan dan Keamanan

Untuk pekerjaan kurikulum berbahasa Inggris, ubah sumber yang ditulis, bukan terjemahan yang dihasilkan
. `scripts/english-manifest.json` menentukan inventaris sumber.
Ini mencakup `quiz-app/src/assets/translations/en` sebagai pengecualian eksplisit terhadap
pengecualian direktori terjemahan.

- Pertahankan semua pohon terjemahan lainnya, notebook terlokalisasi, dan
  blok CO-OP TRANSLATOR dalam dokumen root.
- Pertahankan urutan 20 pelajaran, pengenal kuis, dan TODO pelajar yang disengaja.
  Jangan mengubah latihan menjadi solusi lengkap hanya untuk mendapatkan hasil pengujian yang lulus.
- Pertahankan Azure Machine Learning klasik di pelajaran 18-19. Kurikulum Foundry atau
  AI generatif terkait merupakan ekstensi opsional, bukan platform pengganti.
- Jangan sertakan kredensial, penyiapan khusus akun, set data yang dibuat oleh pengujian,
  unduhan model, dan keluaran notebook yang telah dijalankan dalam commit.
- Gunakan hanya sumber daya Azure yang secara eksplisit diizinkan. Tentukan akun,
  langganan, wilayah, dan kepemilikan sumber daya sebelum pengujian langsung; jangan
  melonggarkan autentikasi, kebijakan, atau pengaturan sumber daya bersama agar pengujian berhasil.

## Perintah Penyiapan

### Penyiapan Repositori

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Penyiapan Lingkungan Python

Profil pengajaran lokal mendukung Python 3.12 dan 3.13. CI juga memeriksa
baseline CPython 3.13.5 yang spesifik; ini merupakan target reproduksibilitas yang lebih lama, bukan
rekomendasi untuk menghindari patch keamanan yang lebih baru. Jangan mencampur profil dependensi lokal dan Azure
ML.

Di PowerShell, lingkungan dapat digunakan tanpa mengubah kebijakan aktivasi:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Untuk shell lain, ikuti petunjuk aktivasi di `INSTALLATION.md`.
Perintah di bawah mengasumsikan lingkungan yang dimaksud sedang aktif; jika tidak, gunakan
jalur lengkap interpreter-nya. Perlakukan `requirements.in` sebagai spesifikasi dependensi langsung dan
sebagai profil yang telah diselesaikan. Uji perubahan dependensi `requirements.txt` alih-alih mengganti versi yang dipatok dengan instalasi
yang tidak dibatasi `latest` .

### Penyiapan Aplikasi Kuis

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Gunakan rilis Node.js yang memenuhi kolom `engines` . URL pengembangan Vite
biasanya adalah `http://localhost:5173`; gunakan alamat yang ditampilkan
oleh server jika port sedang digunakan.

### Server Dokumentasi Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Penyiapan Proyek Visualisasi

Untuk proyek visualisasi seperti meaningful-visualizations (pelajaran 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

Pelajaran 13 sengaja menggunakan build kompatibilitas Vue untuk komponen grafik yang sudah ada
. Pertahankan `vue` dan `@vue/compat` versi tetap selaras dan jalankan pengujian perilaku grafik
setelah perubahan dependensi atau komponen.

## Alur Kerja Pengembangan

### Bekerja dengan Notebook Jupyter

1. Mulai Jupyter dari root repositori: `jupyter notebook`
2. Buka folder pelajaran yang diinginkan
3. Buka berkas `.ipynb` untuk mengerjakan latihan
4. Ikuti direktori kerja dan jalur data pendukung yang dinyatakan di notebook
5. Sebagian besar notebook menggunakan pandas, numpy, dan matplotlib - pastikan semua pustaka ini terpasang

### Struktur Pelajaran

Setiap pelajaran biasanya berisi:

- `README.md` - Konten pelajaran utama dengan teori dan contoh
- `notebook.ipynb` - Latihan notebook Jupyter langsung
- `assignment.ipynb` atau `assignment.md` - Tugas latihan
- `solution/` folder - Notebook solusi dan kode
- `images/` folder - Materi visual pendukung

### Pengembangan Aplikasi Kuis

- Aplikasi Vue.js 3 dengan hot-reload Vite selama pengembangan
- Kuis disimpan di `quiz-app/src/assets/translations/`
- Setiap bahasa memiliki folder terjemahannya sendiri (en, fr, es, dan sebagainya)
- Penomoran kuis dimulai dari 0 hingga 39 (total 40 kuis)

### Menambahkan Terjemahan

- Terjemahan disimpan di `translations/` folder di root repositori
- Struktur pelajaran lengkap setiap bahasa mencerminkan struktur bahasa Inggris
- Konfigurasi Co-op Translator yang disertakan ada di bawah
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, bukan alur kerja aktif.
  Pastikan proses penerjemahan dari para pemelihara sebelum membuat ulang konten.
- Perubahan terjemahan merupakan tugas terpisah: baca `AGENTS.md`
  bahasa tersebut dan pertahankan struktur yang dihasilkan. Jangan sertakan perubahan itu dalam pembaruan
  yang hanya berbahasa Inggris.

## Petunjuk Pengujian

### Pengujian Aplikasi Kuis

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Pengujian Notebook

- Jalankan `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` dari root repositori; direktori keluaran harus berada di luar checkout
- Pertahankan inventaris aset bahasa Inggris dalam `scripts/python-assets.json` keadaan terbaru
- Pertahankan TODO pelajar yang disengaja dan pengecualian pengajaran yang dinyatakan secara terbatas
- Pastikan berkas data dapat diakses dan keluaran dibuat dengan benar
- Pastikan visualisasi dirender dengan benar
- Jalankan `python -m unittest discover -s scripts -p "test_*.py"` untuk contoh pengantar dan perlindungan runner
- Validasi jalur R, spreadsheet, browser, dan Azure langsung secara terpisah; lihat `VALIDATION.md`
- Runner notebook lokal melaporkan aset profil terpisah sebagai terblokir, bukan
  menjalankan layanan berbayar. Keberhasilan cakupan lokal yang biasa bukanlah
  kelulusan seluruh kursus. Gunakan `--require-all` hanya jika semua profil yang diperlukan
  tersedia.

### Pengujian Spreadsheet dan Basis Data

Jalankan pengujian regresi helper basis data dan spreadsheet lokal dari root repositori
:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Perintah kedua memerlukan LibreOffice Calc dan Poppler. Perintah tersebut menghitung ulang
salinan buku kerja sementara dan merender grafik; mesin yang tidak tersedia berstatus terblokir,
bukan lulus. Alur kerja bahasa Inggris menjalankan gerbang ini dalam satu profil Linux dan
menyimpan buktinya. Panduan UI Excel merupakan pemeriksaan terpisah.

Validasi Cosmos bersifat opsional dan terpisah dari profil Python lokal. Helper-nya
tidak menyediakan akun Azure. Pastikan identitas yang dipilih dan target pengujian
khusus terlebih dahulu, gunakan akses dengan cakupan minimum, dan tetapkan penanggung jawab
pembersihan secara eksplisit. Jangan jalankan pengujian cloud berbayar atau alur masuk portal dari
job pull request biasa.

Job SDK offline menginstal dan memeriksa profil ML dan Cosmos, lalu
menjalankan pengujian kontrak dan isolasi tanpa autentikasi. Penyajian ML langsung
menggunakan adaptor penilaian pelajaran dalam lingkungan jarak jauh berversi yang telah ditinjau;
profil SDK lokal bukanlah runtime penyajian tersebut. Catat respons HTTP valid dan
tidak valid yang sebenarnya sebelum pembersihan, bukan hanya pengecualian sisi klien.

### Pengujian Dokumentasi

Dari root repositori:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Pemeriksaan ini menggunakan inventaris bahasa Inggris, mempertahankan blok terjemahan yang dihasilkan
serta memeriksa target dan anchor lokal. Pemeriksaan Markdown juga mencakup root
`AGENTS.md`. Pemeriksaan tersebut tidak membuktikan bahwa setiap URL eksternal atau layanan yang dihosting
tersedia. Periksa dokumen yang ditampilkan kepada pelajar setelah perubahan tata letak
atau konten yang signifikan.

Gunakan `npm run test:browser` untuk situs web sebenarnya/dalam alur kuis, bukan hanya halaman
browser kosong. Pelajaran 13 memiliki pengujian browser grafik tersendiri. Jika sesuai,
gunakan `PUPPETEER_EXECUTABLE_PATH` atau
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` untuk memilih browser yang didukung dan telah terpasang.
Biarkan sandbox-nya aktif dan hentikan hanya proses yang dibuat oleh pengujian.

### Otomatisasi Pull Request

`.github/workflows/english-curriculum-validation.yml` adalah alur kerja penerimaan lintas-runtime
utama. `.github/workflows/curriculum-build-validation.yml`
dan `.github/workflows/codeql.yml` menyediakan pemeriksaan build dan keamanan/pelengkap.
Jika memungkinkan, perluas job yang sudah ada alih-alih menggandakan pemeriksaan yang mahal.

- Pastikan pemeriksaan pull request biasa dapat direproduksi, tidak memiliki hak istimewa, dan bebas dari
  kredensial Azure atau penyediaan berbayar.
- Patok tindakan pihak ketiga sesuai praktik repositori yang sudah ada.
  Jangan jalankan kode pull request dengan `pull_request_target`
  token berhak istimewa.
- Unggah diagnostik kegagalan yang berguna tanpa kredensial atau detail penyiapan
  pribadi. Runtime yang dilewati atau terblokir bukanlah runtime yang lulus.
- Tambahkan pengujian regresi yang terkait langsung saat memperbaiki perilaku. Laporkan
  revisi, lingkungan, dan hasil perintah yang benar-benar diuji.

### Pemeriksaan Kualitas Kode

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Panduan Gaya Kode

### Python (Notebook Jupyter)

- Ikuti pedoman gaya PEP 8 untuk kode Python
- Gunakan nama variabel yang jelas dan menjelaskan data yang dianalisis
- Sertakan sel Markdown berisi penjelasan sebelum sel kode
- Batasi setiap sel kode pada satu konsep atau operasi
- Gunakan pandas untuk manipulasi data dan matplotlib untuk visualisasi
- Pola impor umum:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Ikuti pola komponen dan praktik terbaik Vue.js 3 yang sudah ada
- Konfigurasi ESLint di `quiz-app/eslint.config.js`
- Gunakan komponen berkas tunggal Vue (.vue files)
- Pertahankan arsitektur berbasis komponen
- Jalankan `npm run lint` sebelum melakukan commit perubahan

### Dokumentasi Markdown

- Gunakan hierarki judul yang jelas (# ## ### dan seterusnya.)
- Sertakan blok kode dengan penanda bahasa
- Tambahkan teks alternatif untuk gambar
- Tautkan ke pelajaran dan sumber daya terkait
- Jaga panjang baris agar mudah dibaca
- Definisikan istilah teknis baru, jelaskan alasan sebuah contoh penting, dan hubungkan dengan
  konsep sebelumnya. Utamakan bahasa yang jelas dan membangun daripada janji
  akurasi atau hasil yang terjamin.
- Dalam panduan belajar baru, perkenalkan bagian sebelum daftar atau kode. Kembangkan contoh kode
  dari dasar yang sederhana ke satu gagasan tambahan, lalu menjadi
  operasi yang dapat digunakan kembali; jelaskan keluaran dan kemungkinan kesalahan.
- Pertahankan anchor judul yang bermanfaat. Beri label yang jelas pada pseudocode dan materi historis,
  serta selaraskan baris tabel dengan definisi kolomnya.
- Perbarui `study_guide.md` dan `CHANGELOG.md` jika perubahan memengaruhi jalur belajar
  atau pengalaman belajar yang didukung.

### Organisasi Berkas

- Konten pelajaran berada dalam folder bernomor (01-defining-data-science, dan sebagainya.)
- Solusi berada dalam `solution/` subfolder khusus
- Terjemahan mencerminkan struktur bahasa Inggris dalam `translations/` folder
- Simpan berkas data di `data/` atau folder khusus pelajaran

## Build dan Deployment

### Deployment Aplikasi Kuis

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Deployment Azure Static Web Apps

quiz-app dapat di-deploy ke Azure Static Web Apps:

1. Buat sumber daya Azure Static Web App
2. Hubungkan ke repositori GitHub
3. Konfigurasikan pengaturan build:
   - Lokasi aplikasi: `quiz-app`
   - Lokasi keluaran: `dist`
4. Konfigurasikan alur kerja hosting secara terpisah dan verifikasi tautan dalam yang telah di-deploy

Alur kerja validasi tidak mengonfigurasi hosting produksi dengan sendirinya.
Gunakan `public/staticwebapp.config.json`; `routes.json` yang sudah tidak digunakan lagi bukan konfigurasi yang
didukung. Berkas `quiz-app/dist` yang sudah ada dan terlacak merupakan
pengecualian yang disengaja terhadap aturan keluaran yang dihasilkan: bangun ulang dari perubahan sumber final,
jangan pernah menyalin bundel hash dari cabang lain.

### Situs Dokumentasi

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Repositori ini tidak menyertakan konfigurasi kontainer pengembangan
- Ikuti `INSTALLATION.md` di lingkungan Codespaces yang tersedia
- Buka repositori di Codespace melalui UI GitHub
- Instal dependensi Python dan JavaScript yang dipatok secara eksplisit

## Panduan Pull Request

### Sebelum Mengirimkan

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format Judul PR

- Gunakan judul yang jelas dan deskriptif
- Format: `[Component] Brief description`
- Contoh:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Pemeriksaan Wajib

- Pastikan semua kode berjalan tanpa kesalahan
- Pastikan notebook referensi dan sel penyiapan latihan yang dinyatakan dapat dijalankan;
  pertahankan latihan yang disengaja dan pengecualian pengajaran yang dinyatakan secara terbatas
- Pastikan aplikasi Vue.js berhasil di-build
- Pastikan tautan dokumentasi berfungsi
- Uji aplikasi kuis jika ada perubahan
- Pastikan terjemahan yang dihasilkan dan tidak terkait/tetap tidak berubah
- Periksa gerbang R, basis data, spreadsheet, browser, dan cloud yang relevan secara terpisah;
  dokumentasikan pemeriksaan yang tidak tersedia, alih-alih mengklaim bahwa hasil lokal yang lulus
  membuktikan seluruh kursus berfungsi

### Panduan Kontribusi

- Ikuti gaya dan pola kode yang sudah ada
- Tambahkan komentar penjelas untuk logika yang rumit
- Perbarui dokumentasi yang relevan
- Uji perubahan di berbagai modul pelajaran jika sesuai
- Baca berkas CONTRIBUTING.md

## Catatan Tambahan

### Pustaka Umum yang Digunakan

- **pandas**: Manipulasi dan analisis data
- **numpy**: Komputasi numerik
- **matplotlib**: Visualisasi dan pembuatan plot data
- **seaborn**: Visualisasi data statistik (beberapa pelajaran)
- **scikit-learn**: Pembelajaran mesin (pelajaran tingkat lanjut)

### Bekerja dengan File Data

- File data yang berada di `data/` folder atau direktori khusus pelajaran
- Sebagian besar notebook mengharapkan file data berada di jalur relatif
- File CSV adalah format data utama
- Beberapa pelajaran menggunakan JSON untuk contoh data nonrelasional

### Dukungan Multibahasa

- Terjemahan dalam lebih dari 40 bahasa dengan panduan Co-op Translator di repositori
- YAML Co-op Translator adalah templat/referensi di
  `.github/PULL_REQUEST_TEMPLATE/`; templat tersebut tidak dijalankan dari direktori itu
- Terjemahan dalam `translations/` folder dengan kode bahasa
- Terjemahan kuis dalam `quiz-app/src/assets/translations/`

### Opsi Lingkungan Pengembangan

1. **Pengembangan Lokal**: Instal Python, Jupyter, dan Node.js secara lokal
2. **GitHub Codespaces**: Pengembangan yang dihosting di browser dengan penyiapan kursus khusus
3. **Kontainer khusus**: Lingkungan yang dikelola kontributor; tidak ada konfigurasi Dev Container yang disediakan
4. **Host notebook lainnya**: Lingkungan opsional yang memerlukan pemeriksaan dependensi dan eksekusinya sendiri

### Panduan Konten Pelajaran

- Setiap pelajaran dapat dipelajari secara mandiri, tetapi dibangun berdasarkan konsep sebelumnya
- Kuis sebelum pelajaran menguji pengetahuan sebelumnya
- Kuis setelah pelajaran memperkuat pembelajaran
- Tugas memberikan latihan langsung
- Catatan sketsa memberikan ringkasan visual

### Mengatasi Masalah Umum

**Masalah Kernel Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Kegagalan Instalasi npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Kesalahan Impor di Notebook:**

- Pastikan semua pustaka yang diperlukan sudah terinstal
- Gunakan Python 3.12 atau 3.13 untuk profil kursus lokal; Azure ML memiliki profil dependensi terpisah
- Pastikan lingkungan virtual telah diaktifkan

**Docsify Tidak Dapat Dimuat:**

- Pastikan Anda menjalankan server dari root repositori
- Periksa apakah `index.html` ada
- Pastikan akses jaringan tersedia (port 3000)

### Pertimbangan Performa

- Set data besar mungkin membutuhkan waktu untuk dimuat di notebook
- Perenderan visualisasi dapat berjalan lambat untuk plot yang kompleks
- Server pengembangan Vue.js memungkinkan pemuatan ulang langsung untuk iterasi cepat
- Build produksi dioptimalkan dan diperkecil

### Catatan Keamanan

- Data sensitif atau kredensial tidak boleh dimasukkan ke repositori
- Utamakan metode autentikasi Azure tanpa kunci yang didokumentasikan. Jangan cantumkan
  identitas akun, kredensial, sumber paket privat, atau string koneksi
  dalam contoh, tangkapan layar, keluaran notebook, atau laporan publik.
- Pelajaran terkait Azure mungkin memerlukan kredensial akun Azure
- Perbarui dependensi untuk mendapatkan patch keamanan

## Berkontribusi pada Terjemahan

- Ikuti proses penerjemahan para pengelola; jangan mengaktifkan atau mengubah
  otomatisasi penerjemahan sebagai bagian dari penyegaran yang hanya berbahasa Inggris
- Koreksi manual untuk meningkatkan keakuratan terjemahan sangat disambut
- Ikuti struktur folder terjemahan yang sudah ada
- Perbarui tautan kuis agar menyertakan parameter bahasa: `?loc=fr`
- Uji pelajaran terjemahan untuk memastikan tampil dengan benar

## Sumber Terkait

- Kurikulum utama: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Pusat Siswa: https://learn.microsoft.com/training/student-hub/
- Kanal Discord khusus: https://aka.ms/foundry/discord
- Kurikulum Microsoft lainnya: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Pemeliharaan Proyek

- Pembaruan berkala untuk menjaga konten tetap terkini
- Kontribusi komunitas sangat disambut
- Masalah dilacak di GitHub
- PR ditinjau oleh pengelola kurikulum
- Peninjauan dan pembaruan konten bulanan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->