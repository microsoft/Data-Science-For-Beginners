# Panduan Pemasangan

Panduan ini akan membantu anda menyediakan persekitaran untuk menggunakan kurikulum Sains Data untuk Pemula.

## Kandungan

- [Prasyarat](#prerequisites)
- [Pilihan Mula Pantas](#quick-start-options)
- [Pemasangan Setempat](#local-installation)
- [Sahkan Pemasangan Anda](#verify-your-installation)

## Prasyarat

Sebelum bermula, anda perlu mempunyai:

- Pengetahuan asas tentang baris perintah/terminal
- Akaun GitHub (percuma)
- Sambungan internet yang stabil untuk persediaan awal

## Pilihan Mula Pantas

### Pilihan 1: GitHub Codespaces

GitHub Codespaces menyediakan mesin pembangunan dalam pelayar anda. Repositori ini tidak menyediakan konfigurasi Dev Container tersuai, jadi membuka Codespace tidak **akan** memasang kebergantungan kursus.

1. Pergi ke [repositori](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik menu juntai bawah **Code** (
3. Pilih tab **Codespaces** )
4. Klik **Create codespace on main**
5. Tunggu sehingga persekitaran dimulakan, kemudian ikuti langkah 3–5 di bawah dalam terminalnya.

Semak kuota Codespaces akaun anda dan hentikan Codespace apabila selesai. Pembangunan berasaskan pelayar memang mudah, tetapi penggunaan pengkomputeran melebihi kuota anda mungkin dikenakan bayaran.

### Pilihan 2: Pembangunan Setempat

Untuk bekerja pada komputer sendiri, ikuti arahan terperinci di bawah.

## Pemasangan Setempat

### Langkah 1: Pasang Git

Git diperlukan untuk mengklon repositori dan menjejaki perubahan anda.

**Windows:**

- Muat turun daripada [git-scm.com](https://git-scm.com/download/win)
- Jalankan pemasang dengan tetapan lalai

**macOS:**

- Pasang menggunakan Homebrew: `brew install git`
- Atau muat turun daripada [git-scm.com](https://git-scm.com/download/mac)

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

### Langkah 2: Klon Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Langkah 3: Pasang Python dan Jupyter

Asas pengajaran yang boleh dihasilkan semula ialah **CPython 3.13.5**. Profil kebergantungan kursus
juga menyokong Python 3.12 dan keluaran penyelenggaraan Python 3.13 semasa;
CI menyemak versi ini bersama-sama versi asas yang tepat pada Linux dan Windows.

**Nota keselamatan:** 3.13.5 ialah keluaran tampalan yang lebih lama, bukannya keluaran keselamatan
terkini. Jangan turunkan taraf persekitaran sedia ada yang diselenggara hanya untuk mengikuti
pelajaran. Untuk kegunaan harian baharu, utamakan tampalan 3.13 yang disokong dan terkini; gunakan persekitaran 3.13.5
yang terpencil apabila menghasilkan semula asas pengajaran yang tepat itu.
Halaman keluaran [3.13.5](https://www.python.org/downloads/release/python-3135/)
menyediakan pemasang rasminya.

Jangan gabungkan kebergantungan kursus dengan persekitaran Python global yang lama.
Pelajaran Azure Machine Learning mempunyai persekitaran dan senarai semak
semakan kebenaran yang berasingan dalam [pelajaran 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Muat turun pemasang Python 3.13 yang disokong daripada [python.org](https://www.python.org/downloads/), atau gunakan keluaran asas tepat yang dipautkan di atas.
2. Semasa pemasangan, tandakan "Add Python to PATH"
3. Sahkan pemasangan:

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

Jika versinya di luar julat 3.12/hingga 3.13 yang disokong, pasang penterjemah yang disokong
mengikut arahan pengedaran anda atau melalui pengurus versi yang diluluskan.
Jangan gantikan Python yang digunakan oleh sistem pengendalian. Pada macOS/dan Linux, gunakan
arahan bagi penterjemah yang telah disahkan (sebagai contoh `python3.13`) dan bukannya `python`
untuk mencipta persekitaran maya di bawah.

### Langkah 4: Sediakan Persekitaran Python

Anda disyorkan menggunakan persekitaran maya supaya kebergantungan kekal terasing.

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

Jika organisasi anda mengehadkan pengaktifan PowerShell, jangan ubah dasarnya: gunakan `.\venv\Scripts\python.exe` dan bukannya `python` dalam arahan seterusnya.

### Langkah 5: Pasang Pakej Python

Pasang profil kebergantungan yang disertakan dalam repositori ke dalam persekitaran maya anda:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` menyenaraikan kebergantungan langsung; `requirements.txt` merekodkan versi yang telah ditentukan. Pastikan konfigurasi pakej organisasi anda berada di luar repositori ini. Jangan salin token atau alamat pendaftaran peribadi ke dalam fail projek. Pelajaran R memerlukan pemasangan R yang berasingan serta pakej yang disenaraikan dalam [panduan persediaannya](3-Data-Visualization/R/README.md); memasang pakej Python tidak memasang R.

### Langkah 6: Pasang Node.js dan npm (Untuk Aplikasi Kuiz)

Gunakan **Node.js 22.24 atau keluaran LTS lebih baharu yang disokong dan memenuhi `engines` keperluan**, setiap aplikasi, bersama npm. Node diperlukan untuk kuiz, projek web visualisasi dan eksport PDF, bukan skrip Python pengenalan.

**Windows/macOS:**

- Muat turun daripada [nodejs.org](https://nodejs.org/) (Versi LTS disyorkan)
- Jalankan pemasang

**Linux:**
Ikuti [arahan pemasangan rasmi Node.js](https://nodejs.org/en/download)
untuk pengedaran anda atau gunakan pengurus versi yang diluluskan. Pastikan
versi yang dipilih memenuhi `engines` keperluan projek; pakej lalai bagi sesuatu pengedaran
mungkin lebih lama. Jangan salurkan muat turun yang belum disemak ke dalam shell dengan keistimewaan tinggi.

```bash
# Verify installation
node --version
npm --version
```

### Langkah 7: Pasang Kebergantungan Aplikasi Kuiz

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Langkah 8: Pasang Docsify (Pilihan)

Untuk menyediakan dokumentasi secara setempat:

```bash
npm install -g docsify-cli
```

Pengehosan setempat tidak sama dengan operasi luar talian: aset CDN Docsify, video, pautan luaran dan perkhidmatan awan masih memerlukan akses rangkaian.

## Sahkan Pemasangan Anda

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

Pelayar anda sepatutnya dibuka dengan antara muka Jupyter. Buka `.ipynb` fail bagi sesuatu pelajaran dan pilih kernel Python daripada persekitaran maya. Mulakan semula kernel sebelum memilih **Run All**. Ikuti arahan direktori kerja pelajaran: banyak buku nota memuatkan data berasaskan direktori masing-masing.

Dari direktori akar repositori, sahkan contoh pengenalan:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Rujuk [VALIDATION.md](VALIDATION.md) untuk sempadan pengesahan buku nota bahasa Inggeris, R, web dan awan. Semakan setempat yang berjaya tidak mengesahkan operasi Azure berbayar.

### Uji Aplikasi Kuiz

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Buka alamat yang dipaparkan oleh Vite, biasanya `http://localhost:5173`. Jika port itu sedang digunakan, Vite mungkin memilih port lain.

### Uji Pelayan Dokumentasi

```bash
# From the root directory of the repository
docsify serve
```

Dokumentasi sepatutnya tersedia di `http://localhost:3000`.

## Menggunakan VS Code

Pasang sambungan Python dan Jupyter untuk VS Code, buka repositori, kemudian pilih penterjemah di dalam `venv`. Anda boleh menggunakan arahan yang sama seperti pemasangan setempat di atas.

Tiada konfigurasi `.devcontainer` yang disertakan dalam repositori. Jika anda memilih untuk menciptanya, pasang profil kebergantungan yang sama dan sahkannya sebelum berkongsi dengan kelas; “Reopen in Container” sahaja bukan persediaan kursus yang lengkap.

## Langkah Seterusnya

- Terokai [README.md](README.md) untuk gambaran keseluruhan kurikulum
- Baca [USAGE.md](USAGE.md) untuk aliran kerja dan contoh yang lazim
- Semak [TROUBLESHOOTING.md](TROUBLESHOOTING.md) jika anda menghadapi masalah
- Rujuk [CONTRIBUTING.md](CONTRIBUTING.md) jika anda ingin menyumbang

## Mendapatkan Bantuan

Jika anda menghadapi masalah:

1. Semak [TROUBLESHOOTING.md](TROUBLESHOOTING.md) panduan
2. Cari dalam [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Sertai [komuniti Discord kami](https://aka.ms/ds4beginners/discord)
4. Buat isu baharu dengan maklumat terperinci tentang masalah anda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->