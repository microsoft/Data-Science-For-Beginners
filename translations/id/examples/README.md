# Contoh Ilmu Data yang Ramah bagi Pemula

Selamat datang di direktori contoh! Kumpulan contoh sederhana dengan komentar yang jelas ini dirancang untuk membantu Anda memulai ilmu data, bahkan jika Anda benar-benar pemula.

## 📚 Yang Akan Anda Temukan di Sini

Setiap contoh berdiri sendiri dan mencakup:

- **Komentar yang jelas** yang menjelaskan setiap langkah
- **Kode sederhana dan mudah dibaca** yang mendemonstrasikan satu konsep dalam satu waktu
- **Konteks dunia nyata** untuk membantu Anda memahami kapan dan mengapa teknik ini digunakan
- **Hasil yang diharapkan** agar Anda tahu apa yang perlu diperhatikan

## 🚀 Memulai

### Prasyarat

Sebelum menjalankan contoh-contoh ini, pastikan Anda memiliki:

- Lingkungan dari [Panduan Instalasi](../INSTALLATION.md): CPython 3.13.5 adalah standar dasar pengajaran yang dapat direproduksi, dengan Python 3.12 dan pembaruan patch 3.13 yang masih dipelihara juga didukung. Baca catatan keamanan dalam panduan sebelum memilih patch lama yang spesifik.
- Pemahaman dasar tentang cara menjalankan skrip Python

### Menginstal Pustaka yang Diperlukan

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Jalankan contoh-contohnya

Skrip menemukan dataset yang disertakan berdasarkan lokasi berkasnya sendiri, sehingga dapat dijalankan dari root repositori maupun dari `examples`. Sebagai contoh:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Contoh 05 berhenti sejenak setelah memperkenalkan pertanyaan-pertanyaannya. Gunakan `--no-pause` untuk menjalankannya tanpa pengawasan. Contoh 04 dan 05 masing-masing menulis empat grafik madu dan dua grafik burung; tanpa `--output-dir`, gambar akan disimpan di direktori saat ini. Jangan commit grafik yang dihasilkan. Pada mesin tanpa antarmuka grafis, atur `MPLBACKEND=Agg` di shell sebelum menjalankan.

Titik pemeriksaan yang diharapkan: contoh 01 melaporkan rata-rata sebesar **87.60** dan nilai tertinggi Diana sebesar **95**; contoh 02 memuat **443 baris dan 13 kolom**; contoh 03 mengidentifikasi **ND** dengan **33.120.000 pon** pada 2012. Contoh 05 mengidentifikasi angsa putih sebagai burung terberat dan elang botak sebagai burung dengan rentang sayap terbesar dalam data yang disertakan. Ini adalah hasil dataset historis, bukan perkiraan populasi atau produksi terkini.

Jalankan `python -m unittest discover -s scripts -p "test_examples.py"` dari root repositori untuk memeriksa skrip, direktori kerja, output yang dialihkan, dan berkas PNG yang dihasilkan.

## 📖 Ikhtisar Contoh

### 1. Halo Dunia - Gaya Ilmu Data

**Berkas:** `01_hello_world_data_science.py`

Program ilmu data pertama Anda! Pelajari cara:

- Memuat dataset sederhana
- Menampilkan informasi dasar tentang data Anda
- Mencetak output ilmu data pertama Anda

Sempurna bagi pemula sejati yang ingin melihat program ilmu data pertama mereka beraksi.

---

### 2. Memuat dan Menjelajahi Data

**Berkas:** `02_loading_data.py`

Pelajari dasar-dasar bekerja dengan data:

- Membaca data dari berkas CSV
- Melihat beberapa baris pertama dataset Anda
- Mendapatkan statistik dasar tentang data Anda
- Memahami tipe data

Ini sering kali merupakan langkah pertama dalam proyek ilmu data apa pun!

---

### 3. Analisis Data Sederhana

**Berkas:** `03_simple_analysis.py`

Lakukan analisis data pertama Anda:

- Menghitung statistik dasar (rata-rata, median, modus)
- Menemukan nilai maksimum dan minimum
- Menghitung kemunculan nilai
- Memfilter data berdasarkan kondisi

Lihat cara menjawab pertanyaan sederhana tentang data Anda.

---

### 4. Dasar-Dasar Visualisasi Data

**Berkas:** `04_basic_visualization.py`

Buat visualisasi pertama Anda:

- Membuat diagram batang sederhana
- Membuat grafik garis
- Membuat diagram lingkaran
- Menyimpan visualisasi sebagai gambar

Pelajari cara menyampaikan temuan Anda secara visual!

---

### 5. Bekerja dengan Data Nyata

**Berkas:** `05_real_world_example.py`

Satukan semuanya dengan contoh lengkap:

- Memuat data nyata dari repositori
- Memeriksa data yang hilang dan menjelaskan pilihan pembersihan yang sesuai
- Melakukan analisis
- Membuat visualisasi yang bermakna
- Menarik kesimpulan

Contoh ini menunjukkan alur kerja lengkap dari awal hingga akhir.

---

## 🎯 Cara Menggunakan Contoh-Contoh Ini

1. **Mulai dari awal**: Contoh-contoh ini diberi nomor berdasarkan tingkat kesulitan. Mulailah dengan `01_hello_world_data_science.py` lalu lanjutkan secara berurutan.

2. **Baca komentarnya**: Setiap berkas memiliki komentar terperinci yang menjelaskan fungsi kode dan alasannya. Bacalah dengan saksama!

3. **Bereksperimen**: Cobalah mengubah kode. Apa yang terjadi jika Anda mengubah suatu nilai? Buatlah kesalahan lalu perbaiki—begitulah cara Anda belajar!

4. **Jalankan kodenya**: Jalankan setiap contoh dan amati outputnya. Bandingkan dengan perkiraan Anda.

5. **Kembangkan lebih lanjut**: Setelah memahami sebuah contoh, cobalah mengembangkannya dengan ide Anda sendiri.

## 💡 Kiat untuk Pemula

- **Jangan terburu-buru**: Luangkan waktu untuk memahami setiap contoh sebelum beralih ke contoh berikutnya
- **Ketik sendiri kodenya**: Jangan hanya menyalin dan menempel. Mengetik membantu Anda belajar dan mengingat
- **Cari tahu konsep yang belum dikenal**: Jika menemukan sesuatu yang tidak Anda pahami, cari tahu di internet atau dalam pelajaran utama
- **Ajukan pertanyaan**: Bergabunglah dengan [kanal Discord khusus](https://aka.ms/foundry/discord) jika Anda membutuhkan bantuan
- **Berlatih secara rutin**: Cobalah menulis kode sedikit setiap hari daripada menjalani sesi panjang seminggu sekali

## 🔗 Langkah Berikutnya

Setelah menyelesaikan contoh-contoh ini, Anda siap untuk:

- Mempelajari pelajaran dalam kurikulum utama
- Mencoba tugas di setiap folder pelajaran
- Menjelajahi notebook Jupyter untuk pembelajaran yang lebih mendalam
- Membuat proyek ilmu data Anda sendiri

## 📚 Sumber Tambahan

- [Kurikulum Utama](../README.md) - Kursus lengkap 20 pelajaran
- [Untuk Pengajar](../for-teachers.md) - Menggunakan kurikulum ini di kelas Anda
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Sumber belajar online gratis
- [Dokumentasi Python](https://docs.python.org/3/) - Referensi resmi Python

## 🤝 Berkontribusi

Menemukan bug atau punya ide untuk contoh baru? Kami menyambut kontribusi! Silakan lihat [Panduan Kontribusi](../CONTRIBUTING.md).

---

**Selamat Belajar! 🎉**

Ingat: Setiap ahli pernah menjadi pemula. Jalani selangkah demi selangkah, dan jangan takut membuat kesalahan—kesalahan adalah bagian dari proses belajar!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->