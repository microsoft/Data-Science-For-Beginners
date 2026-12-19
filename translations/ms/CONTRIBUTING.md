# Menyumbang kepada Sains Data untuk Pemula

Terima kasih atas minat anda untuk menyumbang kepada kurikulum Sains Data untuk Pemula ini! Kami mengalu-alukan sumbangan daripada komuniti.

## Isi Kandungan

- [Tata Kelakuan](#code-of-conduct)
- [Bagaimanakah Saya Boleh Menyumbang?](#how-can-i-contribute)
- [Bermula](#getting-started)
- [Garis Panduan Sumbangan](#contribution-guidelines)
- [Proses Permintaan Tarik](#pull-request-process)
- [Garis Panduan Gaya](#style-guidelines)
- [Perjanjian Lesen Penyumbang](#contributor-license-agreement)

## Tata Kelakuan

Projek ini telah menerima pakai [Tata Kelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/).
Untuk maklumat lanjut, lihat [Soalan Lazim Tata Kelakuan](https://opensource.microsoft.com/codeofconduct/faq/)
atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika ada soalan atau ulasan tambahan.

## Bagaimanakah Saya Boleh Menyumbang?

### Melaporkan Pepijat

Untuk soalan tentang kursus atau persediaan, tanya di
[saluran Discord khusus](https://aka.ms/foundry/discord).
Untuk pepijat pelajaran atau sampel yang boleh dihasilkan semula, semak
[isu](https://github.com/microsoft/Data-Science-For-Beginners/issues) sedia ada untuk mengelakkan pendua.
Jika anda tidak pasti sama ada masalah itu pepijat, tanya di Discord dan kongsikan perkara yang telah anda cuba.
Apabila membuat laporan pepijat, sertakan seberapa banyak butiran yang boleh:

- **Gunakan tajuk yang jelas dan deskriptif**
- **Terangkan langkah tepat untuk menghasilkan semula masalah**
- **Berikan contoh khusus** (petikan kod, tangkapan skrin)
- **Terangkan tingkah laku yang anda perhatikan dan perkara yang anda jangkakan**
- **Sertakan butiran persekitaran anda** (OS, versi Python, pelayar)

Jangan sertakan kelayakan log masuk atau data peribadi dalam laporan atau tangkapan skrin. Laporkan kemungkinan
kelemahan keselamatan secara peribadi seperti yang diterangkan dalam [SECURITY.md](SECURITY.md).

### Mencadangkan Penambahbaikan

Cadangan penambahbaikan dialu-alukan! Apabila mencadangkan penambahbaikan:

- **Gunakan tajuk yang jelas dan deskriptif**
- **Berikan penerangan terperinci tentang penambahbaikan yang dicadangkan**
- **Terangkan sebab penambahbaikan ini berguna**
- **Senaraikan ciri serupa dalam projek lain, jika berkenaan**

### Menyumbang kepada Dokumentasi

Penambahbaikan dokumentasi sentiasa dihargai:

- **Betulkan kesilapan ejaan dan tatabahasa**
- **Jadikan penerangan lebih jelas**
- **Tambahkan dokumentasi yang tiada**
- **Kemas kini maklumat yang lapuk**
- **Tambahkan contoh atau kes penggunaan**

### Menyumbang Kod

Kami mengalu-alukan sumbangan kod, termasuk:

- **Pelajaran atau latihan baharu**
- **Pembetulan pepijat**
- **Penambahbaikan pada buku nota sedia ada**
- **Set data atau contoh baharu**
- **Penambahbaikan aplikasi kuiz**

## Bermula

### Prasyarat

Sebelum menyumbang, pastikan anda mempunyai:

1. Akaun GitHub
2. Git yang dipasang pada sistem anda
3. Python 3.12 atau 3.13 dan `requirements.txt` persekitaran root untuk pelajaran Python setempat
4. Node.js dan npm (untuk sumbangan aplikasi kuiz)
5. Pengetahuan tentang struktur kurikulum

Lihat [INSTALLATION.md](INSTALLATION.md) untuk arahan persediaan terperinci.

### Fork dan Klon

1. **Fork repositori** di GitHub
2. **Klon fork anda** secara setempat:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Tambah remote upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Cipta Cawangan

Cipta cawangan baharu untuk kerja anda:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Konvensyen penamaan cawangan:

- `feature/` - Ciri atau pelajaran baharu
- `fix/` - Pembetulan pepijat
- `docs/` - Perubahan dokumentasi
- `refactor/` - Pemfaktoran semula kod

## Garis Panduan Sumbangan

### Untuk Kandungan Pelajaran

Apabila menyumbang pelajaran atau mengubah suai pelajaran sedia ada:

1. **Ikuti struktur sedia ada**:
   - README.md dengan kandungan pelajaran
   - Buku nota Jupyter dengan latihan
   - Tugasan (jika berkenaan)
   - Pautan kepada kuiz sebelum dan selepas

2. **Sertakan unsur-unsur ini**:
   - Objektif pembelajaran yang jelas
   - Penerangan langkah demi langkah
   - Contoh kod dengan komen
   - Latihan untuk amalan
   - Pautan kepada sumber tambahan

3. **Pastikan kebolehcapaian**:
   - Gunakan bahasa yang jelas dan mudah
   - Sediakan teks alternatif untuk imej
   - Sertakan komen kod
   - Pertimbangkan gaya pembelajaran yang berbeza

### Untuk Buku Nota Jupyter

1. **Kosongkan semua output** sebelum membuat komit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Sertakan sel markdown** dengan penerangan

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

4. **Uji buku nota anda** sepenuhnya sebelum menghantarnya

### Untuk Kod Python

Ikuti garis panduan gaya [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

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

### Untuk Sumbangan Aplikasi Kuiz

Apabila mengubah suai aplikasi kuiz:

1. **Uji secara setempat**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Jalankan linter**:
   ```bash
   npm run lint
   ```

3. **Pastikan binaan berjaya**:
   ```bash
   npm run build
   ```

4. **Ikuti panduan gaya Vue.js** dan corak sedia ada

### Untuk Terjemahan

Apabila menambah atau mengemas kini terjemahan:

1. Ikuti struktur dalam folder `translations/` folder
2. Gunakan kod bahasa sebagai nama folder (contohnya, `fr` untuk bahasa Perancis)
3. Kekalkan struktur fail yang sama seperti versi bahasa Inggeris
4. Kemas kini pautan kuiz agar merangkumi parameter bahasa: `?loc=fr`
5. Uji semua pautan dan pemformatan

## Proses Permintaan Tarik

### Sebelum Menghantar

1. **Kemas kini cawangan anda** dengan perubahan terkini:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Uji perubahan anda**:
   - Jalankan semua buku nota yang diubah suai
   - Uji aplikasi kuiz jika diubah suai
   - Pastikan semua pautan berfungsi
   - Semak kesilapan ejaan dan tatabahasa

3. **Komit perubahan anda**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Tulis mesej komit yang jelas:
   - Gunakan kala kini ("Add feature" dan bukannya "Added feature")
   - Gunakan bentuk perintah ("Move cursor to..." dan bukannya "Moves cursor to...")
   - Hadkan baris pertama kepada 72 aksara
   - Rujuk isu dan permintaan tarik jika berkaitan

4. **Tolak ke fork anda**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Mencipta Permintaan Tarik

1. Pergi ke [repositori](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik "Pull requests" → "New pull request"
3. Klik "compare across forks"
4. Pilih fork dan cawangan anda
5. Klik "Create pull request"

### Format Tajuk PR

Gunakan tajuk yang jelas dan deskriptif mengikut format ini:

```text
[Component] Brief description
```

Contoh:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Penerangan PR

Sertakan dalam penerangan PR anda:

- **Apa**: Apakah perubahan yang anda buat?
- **Mengapa**: Mengapakah perubahan ini diperlukan?
- **Bagaimana**: Bagaimanakah anda melaksanakan perubahan tersebut?
- **Pengujian**: Bagaimanakah anda menguji perubahan tersebut?
- **Tangkapan skrin**: Sertakan tangkapan skrin untuk perubahan visual
- **Isu Berkaitan**: Pautkan kepada isu berkaitan (contohnya, "Membaiki #123")

### Proses Semakan

1. **Semakan automatik** akan dijalankan pada PR anda
2. **Penyelenggara akan menyemak** sumbangan anda
3. **Tangani maklum balas** dengan membuat komit tambahan
4. Selepas diluluskan, seorang **penyelenggara akan menggabungkan** PR anda

### Selepas PR Anda Digabungkan

1. Padam cawangan anda:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Kemas kini fork anda:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Garis Panduan Gaya

### Markdown

- Gunakan aras tajuk yang konsisten
- Sertakan baris kosong antara bahagian
- Gunakan blok kod dengan penentu bahasa:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Tambahkan teks alternatif pada imej: `![Alt text](image.png)`
- Pastikan panjang baris munasabah (sekitar 80–100 aksara)

### Python

- Ikuti panduan gaya PEP 8
- Gunakan nama pemboleh ubah yang bermakna
- Tambahkan docstring pada fungsi
- Sertakan petunjuk jenis jika sesuai:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Ikuti corak komponen Vue.js 3 sedia ada
- Gunakan konfigurasi ESLint yang disediakan
- Tulis komponen modular yang boleh digunakan semula
- Tambahkan komen untuk logik yang kompleks

### Pengaturan Fail

- Simpan fail berkaitan bersama-sama
- Gunakan nama fail yang deskriptif
- Ikuti struktur direktori sedia ada
- Jangan komit fail yang tidak diperlukan (.DS_Store, .pyc, node_modules, dan sebagainya.)

## Perjanjian Lesen Penyumbang

Projek ini mengalu-alukan sumbangan dan cadangan. Kebanyakan sumbangan memerlukan anda
bersetuju dengan Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak untuk,
dan benar-benar memberikan kepada kami, hak untuk menggunakan sumbangan anda. Untuk butiran, lawati
https://cla.microsoft.com.

Apabila anda menghantar permintaan tarik, bot CLA akan menentukan secara automatik sama ada anda perlu
memberikan CLA dan melabel PR dengan sewajarnya (contohnya, label, komen). Ikuti sahaja
arahan yang diberikan oleh bot. Anda hanya perlu melakukan ini sekali untuk semua repositori yang menggunakan CLA kami.

## Ada Soalan?

Untuk bantuan tentang kursus atau persediaan, tanya di
[saluran Discord khusus](https://aka.ms/foundry/discord).
Lihat [SUPPORT.md](SUPPORT.md) untuk panduan persediaan dan
arahan untuk melaporkan pepijat yang boleh dihasilkan semula atau meminta ciri.

## Terima Kasih!

Sumbangan anda menjadikan kurikulum ini lebih baik untuk semua orang. Terima kasih kerana meluangkan masa untuk menyumbang!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->