# Panduan Pemecahan Masalah

Panduan ini menyediakan solusi untuk masalah umum yang mungkin Anda temui saat menggunakan kurikulum Data Science for Beginners.

## Daftar Isi

- [Masalah Python dan Jupyter](#python-and-jupyter-issues)
- [Masalah Paket dan Dependensi](#package-and-dependency-issues)
- [Masalah Jupyter Notebook](#jupyter-notebook-issues)
- [Masalah Aplikasi Kuis](#quiz-application-issues)
- [Masalah Git dan GitHub](#git-and-github-issues)
- [Masalah Dokumentasi Docsify](#docsify-documentation-issues)
- [Masalah Data dan File](#data-and-file-issues)
- [Masalah Kinerja](#performance-issues)
- [Mendapatkan Bantuan Tambahan](#getting-additional-help)

## Masalah Python dan Jupyter

### Python Tidak Ditemukan atau Versinya Salah

**Masalah:** `python: command not found` atau versi Python yang salah

**Solusi:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Solusi untuk Windows:**

1. Instal ulang Python dari [python.org](https://www.python.org/)
2. Saat instalasi, centang "Add Python to PATH"
3. Mulai ulang terminal/prompt perintah

### Masalah Aktivasi Lingkungan Virtual

**Masalah:** Lingkungan virtual tidak dapat diaktifkan

**Solusi:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Verifikasi aktivasi:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Masalah Kernel Jupyter

**Masalah:** "Kernel tidak ditemukan" atau "Kernel terus berhenti"

**Solusi:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Masalah:** Versi Python yang salah di Jupyter

**Solusi:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Masalah Paket dan Dependensi

### Kesalahan Impor

**Masalah:** `ModuleNotFoundError: No module named 'pandas'` (atau paket lainnya)

**Solusi:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Kegagalan Instalasi Pip

**Masalah:** `pip install` gagal dengan kesalahan izin

**Solusi:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Masalah:** `pip install` gagal dengan kesalahan sertifikat SSL

**Solusi:**

Periksa jam sistem, pengaturan proksi, dan rantai sertifikat. Pada jaringan yang dikelola, mintalah administrator Anda memberikan konfigurasi paket dan sertifikat CA yang disetujui. Biarkan verifikasi sertifikat tetap aktif; jangan gunakan `--trusted-host` untuk melewati pemeriksaan kepercayaan yang gagal. Jangan salin alamat umpan privat atau kredensial ke dalam file kursus.

### Konflik Versi Paket

**Masalah:** Versi paket tidak kompatibel

**Solusi:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Masalah Jupyter Notebook

### Jupyter Tidak Dapat Dimulai

**Masalah:** `jupyter lab` perintah tidak ditemukan

**Solusi:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook Tidak Dapat Dimuat atau Disimpan

**Masalah:** "Notebook gagal dimuat" atau kesalahan saat menyimpan

**Solusi:**

1. Periksa izin file

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Periksa apakah file rusak

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Tutup dan buka kembali JupyterLab setelah menyimpan salinan pekerjaan Anda. Jika file itu sendiri bukan JSON yang valid, menghapus cache browser tidak akan memperbaikinya; bandingkan dengan versi asli di repositori tanpa menimpa pekerjaan yang belum disimpan.

### Sel Tidak Dapat Dieksekusi

**Masalah:** Sel macet pada "In [*]" atau memerlukan waktu sangat lama

**Solusi:**

1. **Hentikan kernel**: Klik tombol "Interrupt" atau tekan `I, I`
2. **Mulai ulang kernel**: Menu Kernel → Restart
3. **Periksa apakah ada loop tak terbatas** dalam kode Anda
4. **Hapus keluaran**: Cell → All Output → Clear

### Plot Tidak Ditampilkan

**Masalah:** `matplotlib` plot tidak muncul di notebook

**Solusi:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Plot interaktif opsional:** instal `ipympl` backend yang kompatibel di lingkungan Anda sebelum menggunakan magic khusus notebook berikut. Pemeriksaan kursus standar menggunakan plot statis dan tidak memerlukannya.

```python
%matplotlib widget
```

## Masalah Aplikasi Kuis

### npm ci Gagal

**Masalah:** Kesalahan selama `npm ci`

**Solusi:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Pertahankan lockfile yang disertakan di repositori. Jangan hapus atau gunakan `--legacy-peer-deps` untuk menyembunyikan konflik dependensi. Jika kesalahan berkaitan dengan autentikasi atau jaringan, gunakan konfigurasi paket yang disetujui organisasi Anda. Sertakan kesalahan persis dan versi runtime dalam permintaan dukungan, tetapi hapus token dan detail host privat.

### Aplikasi Kuis Tidak Dapat Dimulai

**Masalah:** `npm run serve` gagal

**Solusi:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port Sudah Digunakan

**Masalah:** Port default aplikasi kuis, 5173, sudah digunakan.

**Solusi:** Gunakan alamat yang ditampilkan oleh Vite, yang mungkin memilih port lain, atau pilih port yang belum digunakan secara eksplisit. Jangan hentikan aplikasi lain yang tidak terkait hanya untuk membebaskan port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Kuis Tidak Dimuat atau Halaman Kosong

**Masalah:** Aplikasi kuis dimuat tetapi menampilkan halaman kosong

**Solusi:**

1. Periksa kesalahan di konsol browser (F12)
2. Hapus cache dan cookie browser
3. Coba browser lain
4. Pastikan JavaScript diaktifkan
5. Periksa apakah pemblokir iklan mengganggu

```bash
# Rebuild the app
npm run build
npm run serve
```

## Masalah Git dan GitHub

### Git Tidak Dikenali

**Masalah:** `git: command not found`

**Solusi:**

**Windows:**

- Instal Git dari [git-scm.com](https://git-scm.com/)
- Mulai ulang terminal setelah instalasi

**macOS:**

> **Catatan:** Jika Homebrew belum terinstal, ikuti petunjuk di [https://brew.sh/](https://brew.sh/) untuk menginstalnya terlebih dahulu.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### Kloning Gagal

**Masalah:** `git clone` gagal dengan kesalahan autentikasi

**Solusi:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Izin Ditolak (publickey)

**Masalah:** Autentikasi kunci SSH gagal

**Solusi:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Masalah Dokumentasi Docsify

### Perintah Docsify Tidak Ditemukan

**Masalah:** `docsify: command not found`

**Solusi:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### Dokumentasi Tidak Dimuat

**Masalah:** Docsify berjalan tetapi konten tidak dimuat

**Solusi:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Gambar Tidak Ditampilkan

**Masalah:** Gambar menampilkan ikon tautan rusak

**Solusi:**

1. Pastikan jalur gambar bersifat relatif
2. Pastikan file gambar ada di repositori
3. Hapus cache browser
4. Pastikan ekstensi file cocok (peka huruf besar-kecil di beberapa sistem)

## Masalah Data dan File

### Kesalahan File Tidak Ditemukan

**Masalah:** `FileNotFoundError` saat memuat data

**Solusi:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### Kesalahan Pembacaan CSV

**Masalah:** Kesalahan saat membaca file CSV

**Solusi:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Kesalahan Memori pada Kumpulan Data Besar

**Masalah:** `MemoryError` saat memuat file besar

**Solusi:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Masalah Kinerja

### Kinerja Notebook Lambat

**Masalah:** Notebook berjalan sangat lambat

**Solusi:**

1. **Mulai ulang kernel dan hapus keluaran**
   - Kernel → Restart & Clear Output

2. **Tutup notebook yang tidak digunakan**

3. **Optimalkan kode:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Ambil sampel dari kumpulan data besar:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Browser Terhenti

**Masalah:** Browser terhenti atau tidak merespons

**Solusi:**

1. Tutup tab yang tidak digunakan
2. Hapus cache browser
3. Tambah memori browser (Chrome: `chrome://settings/system`)
4. Gunakan JupyterLab sebagai gantinya:

```bash
pip install jupyterlab
jupyter lab
```

## Mendapatkan Bantuan Tambahan

### Sebelum Meminta Bantuan

1. Periksa panduan pemecahan masalah ini
2. Telusuri [Masalah GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Tinjau [INSTALLATION.md](INSTALLATION.md) dan [USAGE.md](USAGE.md)
4. Coba telusuri pesan kesalahan secara online

### Cara Meminta Bantuan

Saat membuat issue atau meminta bantuan, sertakan:

1. **Sistem Operasi**: Windows, macOS, atau Linux (distribusi yang digunakan)
2. **Versi Python**: Jalankan `python --version`
3. **Pesan Kesalahan**: Salin pesan kesalahan lengkap
4. **Langkah untuk Mereproduksi**: Apa yang Anda lakukan sebelum kesalahan terjadi
5. **Yang Sudah Anda Coba**: Solusi yang sudah Anda coba

**Contoh:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Sumber Daya Komunitas

- **Masalah GitHub**: [Laporkan bug pelajaran atau contoh yang dapat direproduksi](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Ajukan pertanyaan tentang kursus atau penyiapan di kanal khusus](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forum Tanya Jawab](https://docs.microsoft.com/answers/)

### Dokumentasi Terkait

- [INSTALLATION.md](INSTALLATION.md) - Petunjuk penyiapan
- [USAGE.md](USAGE.md) - Cara menggunakan kurikulum
- [CONTRIBUTING.md](CONTRIBUTING.md) - Cara berkontribusi
- [README.md](README.md) - Ikhtisar proyek

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->