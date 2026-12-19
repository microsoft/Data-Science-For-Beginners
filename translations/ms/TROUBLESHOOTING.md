# Panduan Penyelesaian Masalah

Panduan ini menyediakan penyelesaian kepada isu lazim yang mungkin anda hadapi semasa menggunakan kurikulum Sains Data untuk Pemula.

## Isi Kandungan

- [Isu Python dan Jupyter](#python-and-jupyter-issues)
- [Isu Pakej dan Kebergantungan](#package-and-dependency-issues)
- [Isu Buku Nota Jupyter](#jupyter-notebook-issues)
- [Isu Aplikasi Kuiz](#quiz-application-issues)
- [Isu Git dan GitHub](#git-and-github-issues)
- [Isu Dokumentasi Docsify](#docsify-documentation-issues)
- [Isu Data dan Fail](#data-and-file-issues)
- [Isu Prestasi](#performance-issues)
- [Mendapatkan Bantuan Tambahan](#getting-additional-help)

## Isu Python dan Jupyter

### Python Tidak Ditemui atau Versi yang Salah

**Masalah:** `python: command not found` atau versi Python yang salah

**Penyelesaian:**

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

**Penyelesaian untuk Windows:**

1. Pasang semula Python daripada [python.org](https://www.python.org/)
2. Semasa pemasangan, tandakan "Add Python to PATH"
3. Mulakan semula terminal anda/baris perintah

### Isu Pengaktifan Persekitaran Maya

**Masalah:** Persekitaran maya tidak dapat diaktifkan

**Penyelesaian:**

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

**Sahkan pengaktifan:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Isu Kernel Jupyter

**Masalah:** "Kernel tidak ditemui" atau "Kernel kerap terhenti"

**Penyelesaian:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Masalah:** Versi Python yang salah dalam Jupyter

**Penyelesaian:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Isu Pakej dan Kebergantungan

### Ralat Import

**Masalah:** `ModuleNotFoundError: No module named 'pandas'` (atau pakej lain)

**Penyelesaian:**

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

### Kegagalan Pemasangan Pip

**Masalah:** `pip install` gagal dengan ralat keizinan

**Penyelesaian:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Masalah:** `pip install` gagal dengan ralat sijil SSL

**Penyelesaian:**

Periksa jam sistem, tetapan proksi dan rantaian sijil. Pada rangkaian yang diuruskan, minta pentadbir anda mendapatkan konfigurasi pakej dan sijil CA yang diluluskan. Pastikan pengesahan sijil diaktifkan; jangan gunakan `--trusted-host` untuk memintas semakan kepercayaan yang gagal. Jangan salin alamat suapan peribadi atau kelayakan ke dalam fail kursus.

### Konflik Versi Pakej

**Masalah:** Versi pakej yang tidak serasi

**Penyelesaian:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Isu Buku Nota Jupyter

### Jupyter Tidak Dapat Dimulakan

**Masalah:** `jupyter lab` arahan tidak ditemui

**Penyelesaian:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Buku Nota Tidak Dapat Dimuatkan atau Disimpan

**Masalah:** "Buku nota gagal dimuatkan" atau ralat semasa menyimpan

**Penyelesaian:**

1. Periksa keizinan fail

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Periksa sama ada fail rosak

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Simpan salinan kerja anda, kemudian tutup dan buka semula JupyterLab. Jika fail itu sendiri bukan JSON yang sah, mengosongkan cache pelayar tidak akan membaikinya; bandingkan dengan versi asal dalam repositori tanpa menulis ganti kerja yang belum disimpan.

### Sel Tidak Dapat Dilaksanakan

**Masalah:** Sel tersekat pada "In [*]" atau mengambil masa yang sangat lama

**Penyelesaian:**

1. **Hentikan kernel**: Klik butang "Interrupt" atau tekan `I, I`
2. **Mulakan semula kernel**: Menu Kernel → Restart
3. **Periksa gelung tidak berkesudahan** dalam kod anda
4. **Kosongkan output**: Cell → All Output → Clear

### Plot Tidak Dipaparkan

**Masalah:** `matplotlib` plot tidak dipaparkan dalam buku nota

**Penyelesaian:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Plot interaktif pilihan:** pasang yang serasi `ipympl` backend dalam persekitaran anda sebelum menggunakan arahan ajaib khusus buku nota berikut. Pemeriksaan kursus standard menggunakan plot statik dan tidak memerlukannya.

```python
%matplotlib widget
```

## Isu Aplikasi Kuiz

### npm ci Gagal

**Masalah:** Ralat semasa `npm ci`

**Penyelesaian:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Kekalkan fail kunci yang disertakan dalam repositori. Jangan padamkannya atau gunakan `--legacy-peer-deps` untuk menyembunyikan konflik kebergantungan. Jika ralat berkaitan pengesahan atau rangkaian, gunakan persediaan pakej yang diluluskan oleh organisasi anda. Sertakan ralat tepat dan versi masa jalan dalam permintaan sokongan, tetapi buang token dan butiran hos peribadi.

### Aplikasi Kuiz Tidak Dapat Dimulakan

**Masalah:** `npm run serve` gagal

**Penyelesaian:**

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

**Masalah:** Port lalai aplikasi kuiz, 5173, sudah digunakan.

**Penyelesaian:** Gunakan alamat yang dipaparkan oleh Vite, yang mungkin memilih port lain, atau pilih port yang tidak digunakan secara khusus. Jangan hentikan aplikasi lain yang tiada kaitan semata-mata untuk mengosongkan port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Kuiz Tidak Dimuatkan atau Halaman Kosong

**Masalah:** Aplikasi kuiz dimuatkan tetapi memaparkan halaman kosong

**Penyelesaian:**

1. Periksa ralat dalam konsol pelayar (F12)
2. Kosongkan cache dan kuki pelayar
3. Cuba pelayar lain
4. Pastikan JavaScript diaktifkan
5. Periksa sama ada penyekat iklan mengganggu

```bash
# Rebuild the app
npm run build
npm run serve
```

## Isu Git dan GitHub

### Git Tidak Dikenali

**Masalah:** `git: command not found`

**Penyelesaian:**

**Windows:**

- Pasang Git daripada [git-scm.com](https://git-scm.com/)
- Mulakan semula terminal selepas pemasangan

**macOS:**

> **Nota:** Jika anda belum memasang Homebrew, ikuti arahan di [https://brew.sh/](https://brew.sh/) untuk memasangnya dahulu.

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

### Pengklonan Gagal

**Masalah:** `git clone` gagal dengan ralat pengesahan

**Penyelesaian:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Kebenaran Ditolak (publickey)

**Masalah:** Pengesahan kunci SSH gagal

**Penyelesaian:**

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

## Isu Dokumentasi Docsify

### Arahan Docsify Tidak Ditemui

**Masalah:** `docsify: command not found`

**Penyelesaian:**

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

### Dokumentasi Tidak Dimuatkan

**Masalah:** Docsify berjalan tetapi kandungan tidak dimuatkan

**Penyelesaian:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Imej Tidak Dipaparkan

**Masalah:** Imej memaparkan ikon pautan rosak

**Penyelesaian:**

1. Pastikan laluan imej adalah relatif
2. Pastikan fail imej wujud dalam repositori
3. Kosongkan cache pelayar
4. Pastikan sambungan fail sepadan (peka huruf besar dan kecil pada sesetengah sistem)

## Isu Data dan Fail

### Ralat Fail Tidak Ditemui

**Masalah:** `FileNotFoundError` semasa memuatkan data

**Penyelesaian:**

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

### Ralat Pembacaan CSV

**Masalah:** Ralat semasa membaca fail CSV

**Penyelesaian:**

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

### Ralat Memori dengan Set Data Besar

**Masalah:** `MemoryError` semasa memuatkan fail besar

**Penyelesaian:**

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

## Isu Prestasi

### Prestasi Buku Nota Perlahan

**Masalah:** Buku nota berjalan dengan sangat perlahan

**Penyelesaian:**

1. **Mulakan semula kernel dan kosongkan output**
   - Kernel → Restart & Clear Output

2. **Tutup buku nota yang tidak digunakan**

3. **Optimumkan kod:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Ambil sampel set data besar:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Pelayar Ranap

**Masalah:** Pelayar ranap atau tidak memberi tindak balas

**Penyelesaian:**

1. Tutup tab yang tidak digunakan
2. Kosongkan cache pelayar
3. Tingkatkan memori pelayar (Chrome: `chrome://settings/system`)
4. Gunakan JupyterLab sebagai ganti:

```bash
pip install jupyterlab
jupyter lab
```

## Mendapatkan Bantuan Tambahan

### Sebelum Meminta Bantuan

1. Semak panduan penyelesaian masalah ini
2. Cari [Isu GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Semak [INSTALLATION.md](INSTALLATION.md) dan [USAGE.md](USAGE.md)
4. Cuba cari mesej ralat dalam talian

### Cara Meminta Bantuan

Apabila membuat isu atau meminta bantuan, sertakan:

1. **Sistem Pengendalian**: Windows, macOS atau Linux (edaran yang mana)
2. **Versi Python**: Jalankan `python --version`
3. **Mesej Ralat**: Salin mesej ralat yang lengkap
4. **Langkah untuk Menghasilkan Semula**: Perkara yang anda lakukan sebelum ralat berlaku
5. **Perkara yang Telah Anda Cuba**: Penyelesaian yang telah anda cuba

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

### Sumber Komuniti

- **Isu GitHub**: [Laporkan pepijat pelajaran atau sampel yang boleh dihasilkan semula](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Ajukan soalan tentang kursus atau persediaan dalam saluran khusus](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forum Soal Jawab](https://docs.microsoft.com/answers/)

### Dokumentasi Berkaitan

- [INSTALLATION.md](INSTALLATION.md) - Arahan persediaan
- [USAGE.md](USAGE.md) - Cara menggunakan kurikulum
- [CONTRIBUTING.md](CONTRIBUTING.md) - Cara menyumbang
- [README.md](README.md) - Gambaran keseluruhan projek

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->