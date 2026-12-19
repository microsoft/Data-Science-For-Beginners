# AGENTS.md

## Gambaran Keseluruhan Projek

Data Science for Beginners ialah kurikulum komprehensif selama 10 minggu dengan 20 pelajaran yang dicipta oleh Microsoft Azure Cloud Advocates. Repositori ini ialah sumber pembelajaran yang mengajar konsep asas sains data melalui pelajaran berasaskan projek, termasuk buku nota Jupyter, kuiz interaktif dan tugasan amali.

Gunakan [study_guide.md](study_guide.md) untuk perjalanan pembelajaran,
[INSTALLATION.md](INSTALLATION.md) untuk persekitaran yang disokong,
[VALIDATION.md](VALIDATION.md) untuk pemeriksaan penerimaan, dan
[CHANGELOG.md](CHANGELOG.md) untuk sejarah kemas kini bahasa Inggeris.

**Teknologi Utama:**

- **Buku Nota Jupyter**: Medium pembelajaran utama menggunakan Python 3
- **Pustaka Python**: pandas, numpy, matplotlib untuk analisis dan visualisasi data
- **Vue.js 3 dan Vite**: Aplikasi kuiz (folder quiz-app)
- **Docsify**: Pengehosan dokumentasi setempat; aset CDN masih memerlukan akses rangkaian
- **Node.js/npm**: Pengurusan pakej untuk komponen JavaScript
- **Markdown**: Semua kandungan pelajaran dan dokumentasi
- **R dan SQL**: Contoh R berasingan dan latihan data hubungan setempat
- **Azure Machine Learning SDK v2**: Pembelajaran mesin klasik berjadual; persekitaran Python berasingan dan pengesahan perkhidmatan langsung diperlukan

**Seni Bina:**

- Repositori pendidikan berbilang bahasa dengan terjemahan yang meluas
- Disusun dalam modul pelajaran (1-Introduction hingga 6-Data-Science-In-Wild)
- Setiap pelajaran merangkumi README, buku nota, tugasan dan kuiz
- Aplikasi kuiz Vue.js kendiri untuk penilaian sebelum/dan selepas pelajaran
- GitHub Codespaces boleh digunakan selepas persediaan yang didokumenkan; tiada konfigurasi Dev Container yang disertakan dalam repositori

## Skop dan Keselamatan

Untuk kerja kurikulum bahasa Inggeris, ubah sumber yang dikarang, bukan
terjemahan yang dijana. `scripts/english-manifest.json` mentakrifkan inventori sumber.
Ia merangkumi `quiz-app/src/assets/translations/en` sebagai pengecualian yang jelas kepada
pengecualian direktori terjemahan.

- Kekalkan semua pepohon terjemahan lain, buku nota setempat dan blok
  CO-OP TRANSLATOR yang dijana dalam dokumen akar.
- Kekalkan susunan 20 pelajaran, pengecam kuiz dan TODO pelajar yang disengajakan.
  Jangan tukar latihan menjadi penyelesaian lengkap semata-mata untuk mendapatkan ujian yang lulus.
- Kekalkan Azure Machine Learning klasik dalam pelajaran 18-19. Kurikulum Foundry atau
  AI generatif yang berkaitan ialah sambungan pilihan, bukan platform pengganti.
- Jangan sertakan kelayakan, persediaan khusus akaun, set data yang dijana oleh ujian,
  muat turun model dan output buku nota yang telah dijalankan dalam komit.
- Gunakan hanya sumber Azure yang dibenarkan secara jelas. Tentukan akaun,
  langganan, rantau dan pemilikan sumber sebelum ujian langsung; jangan
  melonggarkan pengesahan, dasar atau tetapan sumber kongsi untuk meluluskan ujian.

## Arahan Persediaan

### Persediaan Repositori

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Persediaan Persekitaran Python

Profil pengajaran setempat menyokong Python 3.12 dan 3.13. CI juga menguji
garis asas CPython 3.13.5 yang tepat; ini sasaran kebolehulangan yang lebih lama, bukannya
saranan untuk mengelakkan tampalan keselamatan yang lebih baharu. Jangan gabungkan profil kebergantungan setempat dan Azure
ML.

Untuk PowerShell, persekitaran boleh digunakan tanpa mengubah dasar pengaktifan:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Untuk shell lain, ikut arahan pengaktifan dalam `INSTALLATION.md`.
Arahan di bawah mengandaikan persekitaran yang dimaksudkan telah diaktifkan; jika tidak, gunakan laluan penuh penterjemahnya. Anggap
sebagai spesifikasi kebergantungan langsung `requirements.in` dan
sebagai profil yang diselesaikan. Uji perubahan kebergantungan `requirements.txt` dan bukannya menggantikan versi yang dipinkan dengan pemasangan
tanpa had `latest` .

### Persediaan Aplikasi Kuiz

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

Gunakan keluaran Node.js yang memenuhi medan `engines` projek. Vite
URL pembangunan biasanya `http://localhost:5173`; gunakan alamat yang dipaparkan
oleh pelayan jika port sedang digunakan.

### Pelayan Dokumentasi Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Persediaan Projek Visualisasi

Untuk projek visualisasi seperti meaningful-visualizations (pelajaran 13):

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

Pelajaran 13 sengaja menggunakan binaan keserasian Vue untuk komponen graf sedia ada. Kekalkan
dan `vue` versi sepadan dan jalankan ujian `@vue/compat` tingkah laku graf selepas perubahan kebergantungan atau komponen.
Ujian

## Aliran Kerja Pembangunan

### Menggunakan Buku Nota Jupyter

1. Mulakan Jupyter dari akar repositori: `jupyter notebook`
2. Pergi ke folder pelajaran yang dikehendaki
3. Buka `.ipynb` fail untuk mengerjakan latihan
4. Ikut direktori kerja dan laluan data sokongan yang diisytiharkan oleh buku nota
5. Kebanyakan buku nota menggunakan pandas, numpy dan matplotlib - pastikan semuanya dipasang

### Struktur Pelajaran

Setiap pelajaran biasanya mengandungi:

- `README.md` - Kandungan pelajaran utama dengan teori dan contoh
- `notebook.ipynb` - Latihan buku nota Jupyter amali
- `assignment.ipynb` atau `assignment.md` - Tugasan latihan
- `solution/` folder - Buku nota penyelesaian dan kod
- `images/` folder - Bahan visual sokongan

### Pembangunan Aplikasi Kuiz

- Aplikasi Vue.js 3 dengan muat semula panas Vite semasa pembangunan
- Kuiz disimpan dalam `quiz-app/src/assets/translations/`
- Setiap bahasa mempunyai folder terjemahannya sendiri (en, fr, es, dll.)
- Penomboran kuiz bermula pada 0 dan meningkat hingga 39 (40 kuiz kesemuanya)

### Menambah Terjemahan

- Terjemahan diletakkan dalam `translations/` folder di akar repositori
- Struktur pelajaran lengkap bagi setiap bahasa mencerminkan struktur bahasa Inggeris
- Konfigurasi Co-op Translator yang disertakan dalam repositori berada di bawah
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, bukan aliran kerja aktif.
  Sahkan proses terjemahan penyelenggara sebelum menjana semula kandungan.
- Perubahan terjemahan ialah tugasan berasingan: baca `AGENTS.md`
  bahasa itu dan kekalkan struktur yang dijana. Jangan sertakannya dalam kemas kini
  khusus bahasa Inggeris.

## Arahan Pengujian

### Pengujian Aplikasi Kuiz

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

### Pengujian Buku Nota

- Jalankan `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` dari akar repositori; direktori output mestilah di luar salinan kerja
- Pastikan inventori aset bahasa Inggeris dalam `scripts/python-assets.json` kekal semasa
- Kekalkan TODO pelajar yang disengajakan dan pengecualian pengajaran yang dinyatakan secara khusus
- Sahkan fail data boleh diakses dan output dijana dengan betul
- Pastikan visualisasi dipaparkan dengan betul
- Jalankan `python -m unittest discover -s scripts -p "test_*.py"` untuk contoh pengenalan dan perlindungan runner
- Sahkan laluan R, hamparan, pelayar dan Azure langsung secara berasingan; lihat `VALIDATION.md`
- Runner buku nota setempat melaporkan aset profil berasingan sebagai disekat, bukannya
  menjalankan perkhidmatan berbayar. Kejayaan skop setempat biasa bukan
  lulus untuk keseluruhan kursus. Gunakan `--require-all` hanya apabila semua profil yang diperlukan
  tersedia.

### Pengujian Hamparan dan Pangkalan Data

Jalankan regresi pembantu pangkalan data dan hamparan setempat dari akar repositori:
‌

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Arahan kedua memerlukan LibreOffice Calc dan Poppler. Arahan ini mengira semula
salinan buku kerja sementara dan memaparkan carta; enjin yang tiada akan disekat,
bukannya dianggap lulus. Aliran kerja bahasa Inggeris menjalankan pintu semakan ini dalam satu profil Linux dan
menyimpan bukti. Panduan penggunaan UI Excel ialah pemeriksaan berasingan.

Pengesahan Cosmos ialah pilihan dan berasingan daripada profil Python setempat. Pembantunya
tidak menyediakan akaun Azure. Sahkan identiti yang dipilih dan
sasaran ujian khusus terlebih dahulu, gunakan akses minimum yang terhad, dan tetapkan
pemilikan pembersihan secara jelas. Jangan jalankan ujian awan berbayar atau aliran log masuk portal daripada
tugas permintaan tarik biasa.

Tugas SDK luar talian memasang dan menyemak kedua-dua profil ML dan Cosmos, kemudian
menjalankan ujian kontrak dan pengasingannya tanpa pengesahan. Penyajian ML langsung
menggunakan penyesuai pemarkahan pelajaran dalam persekitaran jauh berversi yang telah disemak;
profil SDK setempat bukan persekitaran jalanan penyajian itu. Catat respons HTTP sebenar yang sah dan
cacat sebelum pembersihan, bukan sekadar pengecualian pada bahagian klien.

### Pengujian Dokumentasi

Dari akar repositori:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Semakan ini menggunakan inventori bahasa Inggeris, mengekalkan blok terjemahan yang dijana
serta menyemak sasaran dan sauh setempat. Semakan Markdown turut merangkumi
`AGENTS.md`. Semakan ini tidak membuktikan bahawa setiap URL luaran atau perkhidmatan yang dihoskan
tersedia. Periksa dokumen yang dipaparkan kepada pelajar selepas perubahan susun atur atau kandungan yang besar.
‌

Gunakan `npm run test:browser` untuk laman web sebenar/dan aliran kuiz, bukan sekadar halaman pelayar kosong
. Pelajaran 13 mempunyai ujian pelayar graf yang berasingan. Jika sesuai,
gunakan `PUPPETEER_EXECUTABLE_PATH` atau
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` untuk memilih pelayar disokong yang telah dipasang.
Pastikan kotak pasirnya diaktifkan dan hentikan hanya proses yang dicipta oleh ujian.

### Automasi Permintaan Tarik

`.github/workflows/english-curriculum-validation.yml` ialah aliran kerja penerimaan
utama merentas masa jalan. `.github/workflows/curriculum-build-validation.yml`
dan `.github/workflows/codeql.yml` menyediakan semakan binaan/keselamatan pelengkap.
Jika boleh, lanjutkan tugas sedia ada dan bukannya menduplikasi semakan yang mahal.

- Pastikan semakan permintaan tarik biasa boleh dihasilkan semula, tidak mempunyai keistimewaan dan bebas daripada
  kelayakan Azure atau penyediaan berbayar.
- Pin tindakan pihak ketiga mengikut amalan sedia ada repositori.
  Jangan jalankan kod permintaan tarik dengan token `pull_request_target`
  berkeistimewaan.
- Muat naik diagnostik kegagalan yang berguna tanpa kelayakan atau butiran persediaan peribadi. Masa jalan yang dilangkau atau disekat bukanlah masa jalan yang lulus.
  ‌
- Tambahkan ujian regresi yang berkaitan secara langsung apabila membetulkan tingkah laku. Laporkan
  semakan, persekitaran dan hasil arahan yang benar-benar diuji.

### Semakan Kualiti Kod

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Garis Panduan Gaya Kod

### Python (Buku Nota Jupyter)

- Ikut garis panduan gaya PEP 8 untuk kod Python
- Gunakan nama pemboleh ubah yang jelas untuk menerangkan data yang dianalisis
- Sertakan sel Markdown dengan penerangan sebelum sel kod
- Pastikan sel kod tertumpu pada satu konsep atau operasi
- Gunakan pandas untuk manipulasi data dan matplotlib untuk visualisasi
- Corak import biasa:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Ikut corak dan amalan terbaik komponen Vue.js 3 sedia ada
- Konfigurasi ESLint dalam `quiz-app/eslint.config.js`
- Gunakan komponen fail tunggal Vue (.vue files)
- Kekalkan seni bina berasaskan komponen
- Jalankan `npm run lint` sebelum membuat komit perubahan

### Dokumentasi Markdown

- Gunakan hierarki tajuk yang jelas (# ## ### dan sebagainya.)
- Sertakan blok kod dengan penentu bahasa
- Tambahkan teks alternatif pada imej
- Pautkan kepada pelajaran dan sumber yang berkaitan
- Pastikan panjang baris munasabah agar mudah dibaca
- Takrifkan istilah teknikal baharu, terangkan kepentingan contoh dan hubungkannya
  dengan konsep sebelumnya. Utamakan bahasa yang jelas dan menggalakkan berbanding janji
  ketepatan atau hasil yang terjamin.
- Dalam panduan pembelajaran baharu, perkenalkan bahagian sebelum senarai atau kod. Kembangkan contoh kod
  daripada asas kecil kepada satu idea tambahan, kemudian kepada
  operasi yang boleh digunakan semula; terangkan output dan kesilapan yang mungkin berlaku.
- Kekalkan sauh tajuk yang berguna. Labelkan pseudokod dan bahan sejarah
  dengan jelas, dan pastikan baris jadual sepadan dengan takrif lajur.
- Kemas kini `study_guide.md` dan `CHANGELOG.md` apabila perubahan menjejaskan laluan pelajar
  atau pengalaman pembelajaran yang disokong.

### Organisasi Fail

- Kandungan pelajaran dalam folder bernombor (01-defining-data-science, dll.)
- Penyelesaian dalam `solution/` subfolder khusus
- Terjemahan mencerminkan struktur bahasa Inggeris dalam `translations/` folder
- Simpan fail data dalam `data/` atau folder khusus pelajaran

## Binaan dan Penggunaan

### Penggunaan Aplikasi Kuiz

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Penggunaan Azure Static Web Apps

quiz-app boleh digunakan pada Azure Static Web Apps:

1. Cipta sumber Azure Static Web App
2. Sambungkan ke repositori GitHub
3. Konfigurasikan tetapan binaan:
   - Lokasi aplikasi: `quiz-app`
   - Lokasi output: `dist`
4. Konfigurasikan aliran kerja pengehosan secara berasingan dan sahkan pautan mendalam yang telah digunakan

Aliran kerja pengesahan tidak mengkonfigurasikan pengehosan produksi dengan sendirinya.
Gunakan `public/staticwebapp.config.json`; yang telah ditamatkan `routes.json` bukan konfigurasi yang
disokong. Fail terlacak sedia ada `quiz-app/dist` ialah pengecualian yang disengajakan
kepada peraturan output yang dijana: bina semula daripada perubahan sumber akhir,
jangan sekali-kali menyalin himpunan berhash daripada cabang lain.

### Tapak Dokumentasi

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Repositori ini tidak menyertakan konfigurasi kontena pembangunan
- Ikut `INSTALLATION.md` dalam persekitaran Codespaces yang tersedia
- Buka repositori dalam Codespace melalui UI GitHub
- Pasang kebergantungan Python dan JavaScript yang dipinkan secara jelas

## Garis Panduan Permintaan Tarik

### Sebelum Menghantar

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format Tajuk PR

- Gunakan tajuk yang jelas dan deskriptif
- Format: `[Component] Brief description`
- Contoh:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Semakan Wajib

- Pastikan semua kod berjalan tanpa ralat
- Sahkan buku nota rujukan dan sel persediaan latihan yang diisytiharkan dapat dijalankan;
  kekalkan latihan yang disengajakan dan pengecualian pengajaran yang dinyatakan secara khusus
- Pastikan aplikasi Vue.js berjaya dibina
- Pastikan pautan dokumentasi berfungsi
- Uji aplikasi kuiz jika diubah suai
- Pastikan/terjemahan terjana yang tidak berkaitan kekal tidak berubah
- Semak pintu semakan R, pangkalan data, hamparan, pelayar dan awan yang berkaitan secara berasingan;
  dokumentasikan semakan yang tidak tersedia dan bukannya mendakwa bahawa ujian setempat yang lulus
  membuktikan keseluruhan kursus berfungsi

### Garis Panduan Sumbangan

- Ikut gaya dan corak kod sedia ada
- Tambahkan ulasan penerangan untuk logik yang rumit
- Kemas kini dokumentasi yang berkaitan
- Uji perubahan merentas modul pelajaran yang berbeza jika berkenaan
- Semak fail CONTRIBUTING.md

## Nota Tambahan

### Pustaka Lazim Digunakan

- **pandas**: Manipulasi dan analisis data
- **numpy**: Pengkomputeran berangka
- **matplotlib**: Visualisasi dan pemplotan data
- **seaborn**: Visualisasi data statistik (sesetengah pelajaran)
- **scikit-learn**: Pembelajaran mesin (pelajaran lanjutan)

### Bekerja dengan Fail Data

- Fail data yang terletak dalam `data/` folder atau direktori khusus pelajaran
- Kebanyakan buku nota menjangkakan fail data berada di laluan relatif
- Fail CSV ialah format data utama
- Sesetengah pelajaran menggunakan JSON untuk contoh data bukan hubungan

### Sokongan Berbilang Bahasa

- Terjemahan dalam lebih 40 bahasa dengan panduan Co-op Translator dalam repositori
- YAML Co-op Translator ialah templat/rujukan di bawah
  `.github/PULL_REQUEST_TEMPLATE/`; ia tidak berjalan dari direktori tersebut
- Terjemahan dalam folder `translations/` dengan kod bahasa
- Terjemahan kuiz dalam folder `quiz-app/src/assets/translations/`

### Pilihan Persekitaran Pembangunan

1. **Pembangunan Setempat**: Pasang Python, Jupyter dan Node.js secara setempat
2. **GitHub Codespaces**: Pembangunan yang dihoskan dalam pelayar dengan persediaan kursus yang dinyatakan secara jelas
3. **Bekas tersuai**: Persekitaran yang diurus oleh penyumbang; tiada konfigurasi Dev Container disediakan
4. **Hos buku nota lain**: Persekitaran pilihan yang memerlukan semakan kebergantungan dan pelaksanaan masing-masing

### Garis Panduan Kandungan Pelajaran

- Setiap pelajaran berdiri sendiri tetapi dibina berdasarkan konsep terdahulu
- Kuiz sebelum pelajaran menguji pengetahuan sedia ada
- Kuiz selepas pelajaran mengukuhkan pembelajaran
- Tugasan menyediakan latihan amali
- Nota lakaran memberikan ringkasan visual

### Penyelesaian Masalah Lazim

**Masalah Kernel Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Kegagalan Pemasangan npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Ralat Import dalam Buku Nota:**

- Sahkan bahawa semua pustaka yang diperlukan telah dipasang
- Gunakan Python 3.12 atau 3.13 untuk profil kursus setempat; Azure ML mempunyai profil kebergantungan yang berasingan
- Pastikan persekitaran maya diaktifkan

**Docsify Tidak Dimuatkan:**

- Sahkan bahawa anda menyediakan kandungan dari akar repositori
- Semak bahawa `index.html` wujud
- Pastikan akses rangkaian yang betul (port 3000)

### Pertimbangan Prestasi

- Set data yang besar mungkin mengambil masa untuk dimuatkan dalam buku nota
- Pemaparan visualisasi boleh menjadi perlahan bagi plot yang kompleks
- Pelayan pembangunan Vue.js membolehkan muat semula langsung untuk pengulangan pantas
- Binaan produksi dioptimumkan dan diminimumkan

### Nota Keselamatan

- Data sensitif atau bukti kelayakan tidak boleh dimasukkan ke dalam komit
- Utamakan kaedah pengesahan Azure tanpa kunci yang didokumenkan. Jangan letakkan
  identiti akaun, bukti kelayakan, sumber pakej persendirian atau rentetan
  sambungan dalam contoh, tangkapan skrin, output buku nota atau laporan awam.
- Pelajaran berkaitan Azure mungkin memerlukan bukti kelayakan akaun Azure
- Pastikan kebergantungan dikemas kini untuk mendapatkan tampalan keselamatan

## Menyumbang kepada Terjemahan

- Ikuti proses terjemahan penyelenggara; jangan aktifkan atau ubah
  automasi terjemahan sebagai sebahagian daripada penyegaran kandungan bahasa Inggeris sahaja
- Pembetulan manual dialu-alukan untuk meningkatkan ketepatan terjemahan
- Ikuti struktur folder terjemahan sedia ada
- Kemas kini pautan kuiz supaya menyertakan parameter bahasa: `?loc=fr`
- Uji pelajaran terjemahan untuk memastikan pemaparan yang betul

## Sumber Berkaitan

- Kurikulum utama: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Hab Pelajar: https://learn.microsoft.com/training/student-hub/
- Saluran Discord khusus: https://aka.ms/foundry/discord
- Kurikulum Microsoft yang lain: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Penyelenggaraan Projek

- Kemas kini berkala untuk memastikan kandungan sentiasa terkini
- Sumbangan komuniti dialu-alukan
- Isu dijejak di GitHub
- PR disemak oleh penyelenggara kurikulum
- Semakan dan kemas kini kandungan bulanan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->