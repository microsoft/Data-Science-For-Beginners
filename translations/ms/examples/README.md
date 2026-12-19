# Contoh Sains Data Mesra Pemula

Selamat datang ke direktori contoh! Koleksi contoh yang ringkas dan disertakan komen yang jelas ini direka untuk membantu anda memulakan pembelajaran sains data, walaupun anda benar-benar pemula.

## 📚 Perkara yang Akan Anda Temui

Setiap contoh boleh digunakan secara berasingan dan merangkumi:

- **Komen yang jelas** yang menerangkan setiap langkah
- **Kod yang ringkas dan mudah dibaca** yang menunjukkan satu konsep pada satu-satu masa
- **Konteks dunia sebenar** untuk membantu anda memahami masa dan sebab teknik ini patut digunakan
- **Output yang dijangkakan** supaya anda tahu perkara yang perlu diperhatikan

## 🚀 Bermula

### Prasyarat

Sebelum menjalankan contoh ini, pastikan anda mempunyai:

- Persekitaran daripada [Panduan Pemasangan](../INSTALLATION.md): CPython 3.13.5 ialah garis dasar pengajaran yang boleh dihasilkan semula, dan Python 3.12 serta tampalan 3.13 yang diselenggarakan turut disokong. Baca amaran keselamatan dalam panduan itu sebelum memilih tampalan lama yang khusus.
- Pemahaman asas tentang cara menjalankan skrip Python

### Memasang Pustaka yang Diperlukan

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Jalankan contoh

Skrip mencari set data yang disertakan berdasarkan lokasi failnya sendiri, jadi ia boleh dijalankan dari akar repositori mahupun dari `examples`. Contohnya:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Contoh 05 berhenti seketika selepas memperkenalkan soalannya. Gunakan `--no-pause` untuk menjalankan tanpa pengawasan. Contoh 04 dan 05 masing-masing menulis empat carta madu dan dua carta burung; tanpa `--output-dir`, imej disimpan dalam direktori semasa anda. Jangan komit carta yang dijana. Pada mesin tanpa paparan, tetapkan `MPLBACKEND=Agg` dalam shell anda sebelum menjalankannya.

Titik semakan yang dijangkakan: contoh 01 melaporkan purata sebanyak **87.60** dan markah tertinggi Diana sebanyak **95**; contoh 02 memuatkan **443 baris dan 13 lajur**; contoh 03 mengenal pasti **ND** dengan **33,120,000 paun** pada tahun 2012. Contoh 05 mengenal pasti angsa putih sebagai burung paling berat dan helang botak sebagai burung dengan rentang sayap terlebar dalam data yang disertakan. Ini ialah hasil daripada set data sejarah, bukannya anggaran populasi atau pengeluaran semasa.

Jalankan `python -m unittest discover -s scripts -p "test_examples.py"` dari akar repositori untuk menyemak skrip, direktori kerja, output yang diubah hala dan fail PNG yang dijana.

## 📖 Gambaran Keseluruhan Contoh

### 1. Helo Dunia - Gaya Sains Data

**Fail:** `01_hello_world_data_science.py`

Program sains data pertama anda! Ketahui cara untuk:

- Memuatkan set data ringkas
- Memaparkan maklumat asas tentang data anda
- Mencetak output sains data pertama anda

Sesuai untuk pemula sepenuhnya yang ingin melihat program sains data pertama mereka beraksi.

---

### 2. Memuatkan dan Meneroka Data

**Fail:** `02_loading_data.py`

Pelajari asas bekerja dengan data:

- Membaca data daripada fail CSV
- Melihat beberapa baris pertama set data anda
- Mendapatkan statistik asas tentang data anda
- Memahami jenis data

Ini selalunya langkah pertama dalam mana-mana projek sains data!

---

### 3. Analisis Data Ringkas

**Fail:** `03_simple_analysis.py`

Lakukan analisis data pertama anda:

- Mengira statistik asas (min, median, mod)
- Mencari nilai maksimum dan minimum
- Mengira kekerapan nilai
- Menapis data berdasarkan syarat

Lihat cara menjawab soalan ringkas tentang data anda.

---

### 4. Asas Visualisasi Data

**Fail:** `04_basic_visualization.py`

Cipta visualisasi pertama anda:

- Menghasilkan carta bar ringkas
- Mencipta plot garis
- Menghasilkan carta pai
- Menyimpan visualisasi anda sebagai imej

Belajar menyampaikan dapatan anda secara visual!

---

### 5. Bekerja dengan Data Sebenar

**Fail:** `05_real_world_example.py`

Satukan semuanya dengan contoh yang lengkap:

- Memuatkan data sebenar daripada repositori
- Memeriksa data yang hilang dan menerangkan pilihan pembersihan yang sesuai
- Melakukan analisis
- Mencipta visualisasi yang bermakna
- Membuat kesimpulan

Contoh ini menunjukkan kepada anda aliran kerja lengkap dari awal hingga akhir.

---

## 🎯 Cara Menggunakan Contoh Ini

1. **Mulakan dari awal**: Contoh disusun mengikut tahap kesukaran. Mulakan dengan `01_hello_world_data_science.py` dan teruskan langkah demi langkah.

2. **Baca komen**: Setiap fail mempunyai komen terperinci yang menerangkan perkara yang dilakukan oleh kod dan sebabnya. Baca komen tersebut dengan teliti!

3. **Bereksperimen**: Cuba ubah suai kod. Apa yang berlaku jika anda menukar sesuatu nilai? Rosakkan sesuatu dan baikinya - begitulah cara anda belajar!

4. **Jalankan kod**: Jalankan setiap contoh dan perhatikan outputnya. Bandingkan dengan jangkaan anda.

5. **Kembangkan**: Setelah memahami sesuatu contoh, cuba kembangkannya dengan idea anda sendiri.

## 💡 Petua untuk Pemula

- **Jangan tergesa-gesa**: Luangkan masa untuk memahami setiap contoh sebelum beralih ke contoh seterusnya
- **Taip kod itu sendiri**: Jangan sekadar salin dan tampal. Menaip membantu anda belajar dan mengingati
- **Cari maklumat tentang konsep yang tidak dikenali**: Jika anda menemui sesuatu yang tidak difahami, carilah maklumat tentangnya dalam talian atau dalam pelajaran utama
- **Ajukan soalan**: Sertai [saluran Discord khusus](https://aka.ms/foundry/discord) jika anda memerlukan bantuan
- **Berlatih secara berkala**: Cuba menulis sedikit kod setiap hari berbanding belajar lama-lama sekali seminggu

## 🔗 Langkah Seterusnya

Selepas melengkapkan contoh ini, anda bersedia untuk:

- Mengikuti pelajaran dalam kurikulum utama
- Mencuba tugasan dalam setiap folder pelajaran
- Meneroka buku nota Jupyter untuk pembelajaran yang lebih mendalam
- Mencipta projek sains data anda sendiri

## 📚 Sumber Tambahan

- [Kurikulum Utama](../README.md) - Kursus lengkap 20 pelajaran
- [Untuk Guru](../for-teachers.md) - Menggunakan kurikulum ini di dalam kelas anda
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Sumber pembelajaran dalam talian percuma
- [Dokumentasi Python](https://docs.python.org/3/) - Rujukan rasmi Python

## 🤝 Menyumbang

Menemui pepijat atau mempunyai idea untuk contoh baharu? Kami mengalu-alukan sumbangan! Sila rujuk [Panduan Sumbangan](../CONTRIBUTING.md).

---

**Selamat Belajar! 🎉**

Ingat: Setiap pakar pernah menjadi pemula. Ambil satu langkah pada satu-satu masa dan jangan takut untuk melakukan kesilapan - kesilapan ialah sebahagian daripada proses pembelajaran!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->