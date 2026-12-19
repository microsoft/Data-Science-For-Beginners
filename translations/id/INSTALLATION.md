# Panduan Instalasi

Panduan ini akan membantu Anda menyiapkan lingkungan untuk menggunakan kurikulum Data Science for Beginners.

## Daftar Isi

- [Prasyarat](#prerequisites)
- [Opsi Memulai Cepat](#quick-start-options)
- [Instalasi Lokal](#local-installation)
- [Verifikasi Instalasi](#verify-your-installation)

## Prasyarat

Sebelum memulai, Anda harus memiliki:

- Pemahaman dasar tentang baris perintah/terminal
- Akun GitHub (gratis)
- Koneksi internet yang stabil untuk penyiapan awal

## Opsi Memulai Cepat

### Opsi 1: GitHub Codespaces

GitHub Codespaces menyediakan mesin pengembangan di browser Anda. Repositori ini tidak menyediakan konfigurasi Dev Container khusus, sehingga membuka Codespace **tidak** akan menginstal dependensi kursus.

1. Buka [repositori](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik menu tarik-turun **Code** tersebut
3. Pilih tab **Codespaces** tersebut
4. Klik **Create codespace on main**
5. Tunggu hingga lingkungan selesai diinisialisasi, lalu ikuti langkah 3–5 di bawah ini melalui terminalnya.

Periksa kuota Codespaces akun Anda dan hentikan Codespace setelah selesai. Pengembangan melalui browser memang praktis, tetapi penggunaan komputasi di luar kuota dapat dikenai biaya.

### Opsi 2: Pengembangan Lokal

Untuk bekerja di komputer sendiri, ikuti petunjuk terperinci di bawah ini.

## Instalasi Lokal

### Langkah 1: Instal Git

Git diperlukan untuk mengkloning repositori dan melacak perubahan Anda.

**Windows:**

- Unduh dari [git-scm.com](https://git-scm.com/download/win)
- Jalankan penginstal dengan pengaturan default

**macOS:**

- Instal melalui Homebrew: `brew install git`
- Atau unduh dari [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### Langkah 2: Kloning Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Langkah 3: Instal Python dan Jupyter

Versi dasar pengajaran yang dapat direproduksi adalah **CPython 3.13.5**. Profil dependensi kursus
juga mendukung Python 3.12 dan rilis pemeliharaan Python 3.13 terkini;
CI memeriksa versi-versi tersebut beserta versi dasar yang ditentukan pada Linux dan Windows.

**Catatan keamanan:** 3.13.5 adalah rilis patch lama, bukan rilis keamanan
terbaru. Jangan turunkan versi lingkungan yang masih dipelihara hanya untuk mengikuti
pelajaran. Untuk pekerjaan sehari-hari yang baru, utamakan patch 3.13 terkini yang didukung; gunakan
lingkungan 3.13.5 yang terisolasi saat mereproduksi versi dasar pengajaran tersebut secara tepat.
Halaman [rilis 3.13.5](https://www.python.org/downloads/release/python-3135/)
menyediakan penginstal resminya.

Jangan gabungkan dependensi kursus dengan lingkungan Python global yang lama.
Pelajaran Azure Machine Learning memiliki daftar periksa lingkungan dan izin
tersendiri di [pelajaran 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Unduh penginstal Python 3.13 yang didukung dari [python.org](https://www.python.org/downloads/), atau gunakan rilis versi dasar yang ditautkan di atas.
2. Saat instalasi, centang "Add Python to PATH"
3. Verifikasi instalasi:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Jika versinya berada di luar rentang 3.12/3.13 yang didukung, instal interpreter yang didukung
sesuai petunjuk distribusi Anda atau melalui pengelola versi yang disetujui.
Jangan mengganti Python bawaan sistem operasi. Di macOS/Linux, gunakan
perintah interpreter yang telah diverifikasi (misalnya `python3.13`) sebagai pengganti `python`
untuk membuat lingkungan virtual di bawah ini.

### Langkah 4: Siapkan Lingkungan Python

Sebaiknya gunakan lingkungan virtual untuk menjaga dependensi tetap terisolasi.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Jika aktivasi PowerShell dibatasi oleh organisasi Anda, jangan ubah kebijakannya: gunakan `.\venv\Scripts\python.exe` sebagai pengganti `python` dalam perintah berikutnya.

### Langkah 5: Instal Paket Python

Instal profil dependensi yang tersimpan di repositori ke dalam lingkungan virtual Anda:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` mencantumkan dependensi langsung; `requirements.txt` mencatat versi yang telah diselesaikan. Simpan konfigurasi paket organisasi Anda di luar repositori ini. Jangan salin token atau alamat registri privat ke dalam file proyek. Pelajaran R memerlukan instalasi R terpisah dan paket yang tercantum dalam [panduan penyiapannya](3-Data-Visualization/R/README.md); menginstal paket Python tidak menginstal R.

### Langkah 6: Instal Node.js dan npm (Untuk Aplikasi Kuis)

Gunakan **Node.js 22.24 atau LTS lebih baru yang didukung dan memenuhi persyaratan `engines` setiap aplikasi**, beserta npm. Node diperlukan untuk kuis, proyek web visualisasi, dan ekspor PDF, bukan untuk skrip Python pengantar.

**Windows/macOS:**

- Unduh dari [nodejs.org](https://nodejs.org/) (versi LTS direkomendasikan)
- Jalankan penginstal

**Linux:**
Ikuti [petunjuk instalasi resmi Node.js](https://nodejs.org/en/download)
untuk distribusi Anda atau pengelola versi yang disetujui. Pastikan
versi yang dipilih memenuhi persyaratan `engines` proyek; paket default
distribusi mungkin lebih lama. Jangan salurkan unduhan yang belum ditinjau ke shell dengan hak istimewa.

```bash
# Verify installation
node --version
npm --version
```

### Langkah 7: Instal Dependensi Aplikasi Kuis

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Langkah 8: Instal Docsify (Opsional)

Untuk menyajikan dokumentasi secara lokal:

```bash
npm install -g docsify-cli
```

Hosting lokal tidak sama dengan operasi luring: aset CDN Docsify, video, tautan eksternal, dan layanan cloud tetap memerlukan akses jaringan.

## Verifikasi Instalasi

### Uji Python dan Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Browser Anda seharusnya terbuka dengan antarmuka Jupyter. Buka file `.ipynb` milik pelajaran dan pilih kernel Python dari lingkungan virtual. Mulai ulang kernel sebelum **Run All**. Ikuti petunjuk direktori kerja pada pelajaran: banyak notebook memuat data relatif terhadap direktorinya sendiri.

Dari direktori root repositori, verifikasi contoh-contoh pengantar:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Lihat [VALIDATION.md](VALIDATION.md) untuk batasan validasi notebook berbahasa Inggris, R, web, dan cloud. Pemeriksaan lokal yang berhasil tidak memvalidasi operasi Azure berbayar.

### Uji Aplikasi Kuis

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Buka alamat yang ditampilkan oleh Vite, biasanya `http://localhost:5173`. Jika port tersebut sedang digunakan, Vite dapat memilih port lain.

### Uji Server Dokumentasi

```bash
# From the root directory of the repository
docsify serve
```

Dokumentasi seharusnya tersedia di `http://localhost:3000`.

## Menggunakan VS Code

Instal ekstensi Python dan Jupyter di VS Code, buka repositori, lalu pilih interpreter di dalam `venv`. Anda dapat menggunakan perintah yang sama seperti pada instalasi lokal di atas.

Tidak ada konfigurasi `.devcontainer` yang tersimpan di repositori. Jika Anda memilih untuk membuatnya, instal profil dependensi yang sama dan verifikasi sebelum membagikannya kepada kelas; “Reopen in Container” saja belum cukup untuk menyiapkan kursus secara lengkap.

## Langkah Selanjutnya

- Jelajahi [README.md](README.md) untuk melihat ikhtisar kurikulum
- Baca [USAGE.md](USAGE.md) untuk alur kerja umum dan contohnya
- Periksa [TROUBLESHOOTING.md](TROUBLESHOOTING.md) jika Anda mengalami masalah
- Tinjau [CONTRIBUTING.md](CONTRIBUTING.md) jika Anda ingin berkontribusi

## Mendapatkan Bantuan

Jika Anda mengalami masalah:

1. Periksa panduan [TROUBLESHOOTING.md](TROUBLESHOOTING.md) tersebut
2. Cari di [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Bergabunglah dengan [komunitas Discord kami](https://aka.ms/ds4beginners/discord)
4. Buat issue baru dengan informasi terperinci tentang masalah Anda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->