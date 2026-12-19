# Mendefinisikan Data

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Mendefinisikan Data - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Data terdiri dari fakta, pengamatan, dan pengukuran yang digunakan untuk mengeksplorasi pertanyaan dan mendukung pengambilan keputusan yang berlandaskan informasi. Sebuah **titik data** adalah satu pengamatan atau nilai dalam sebuah **kumpulan data**, , sekumpulan data terkait. Kumpulan data memiliki format dan struktur yang berbeda, bergantung pada sumber dan tujuannya. Misalnya, penghasilan bulanan mungkin tersimpan dalam spreadsheet, sementara jam tangan pintar mungkin merekam pengukuran detak jantung dalam JavaScript Object Notation (**JSON**), format teks untuk nilai bernama dan objek bertingkat. Satu kumpulan data dapat memuat beberapa jenis data.

Pelajaran ini berfokus pada mengidentifikasi dan mengklasifikasikan data berdasarkan karakteristik dan sumbernya.

## Tujuan pembelajaran dan prasyarat

Setelah pelajaran pengantar, Anda akan mengklasifikasikan representasi, membedakan besaran dari kode kategori, serta menjelaskan data primer dan sekunder dari sudut pandang peneliti. Tidak diperlukan pemrograman. Berlatihlah memberikan alasan atas suatu klasifikasi alih-alih menghafal ekstensi.

## [Kuis Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Bagaimana Data Dijelaskan

### Data Mentah

Data mentah adalah data yang disimpan dalam bentuk saat dikumpulkan, sebelum mengalami transformasi untuk analisis. Data tersebut mungkin sudah memiliki struktur: ekspor CSV asli dari sensor tetap merupakan data mentah. Periksa format sumber, satuan, dan nilai yang hilang sebelum mengubahnya, serta simpan salinan aslinya. Terstruktur, semi-terstruktur, dan tidak terstruktur menjelaskan pengorganisasian data, bukan apakah data telah dianalisis.

### Data Kuantitatif

Data kuantitatif adalah pengamatan numerik dalam sebuah dataset dan biasanya dapat dianalisis, diukur, dan digunakan secara matematis. Beberapa contoh data kuantitatif adalah: populasi sebuah negara, tinggi badan seseorang, atau pendapatan kuartalan sebuah perusahaan. Dengan analisis tambahan, data kuantitatif dapat digunakan untuk menemukan tren musiman Indeks Kualitas Udara (AQI) atau memperkirakan kemungkinan kemacetan pada jam sibuk di hari kerja biasa.

### Data Kualitatif

Data kualitatif menggambarkan kategori atau kualitas, bukan kuantitas. Kategori dapat dicatat secara objektif (model mobil) atau subjektif (pendapat seseorang). Nomor telepon adalah pengenal, bukan kuantitas: menghitung rata-rata nomor telepon tidak memiliki makna yang berguna. Simpan pengenal sebagai string untuk mempertahankan angka nol di awal dan awalan internasional. Timestamp adalah data temporal: selisih antara timestamp dapat digunakan untuk mengukur durasi. Komentar teks bebas merupakan konten kualitatif, tetapi belum tentu berupa kumpulan kategori yang tetap.

### Data Terstruktur

Data terstruktur mengikuti skema yang telah ditentukan, biasanya berupa baris dan kolom. Setiap kolom memiliki makna bernama dan tipe yang diharapkan. Aturan validasi membantu memastikan nilai yang berguna: kolom nomor telepon mungkin mengharuskan awalan internasional dan jumlah digit yang sesuai, sementara menyimpan nilainya sebagai teks untuk mempertahankan `+` dan angka nol di depan. Aturan harus sesuai dengan tujuan dan orang-orang yang direpresentasikan, bukan menganggap format setiap negara sama.

Keuntungan dari data terstruktur adalah dapat diatur sedemikian rupa sehingga dapat dihubungkan dengan data terstruktur lainnya. Namun, karena data dirancang untuk diatur dengan cara tertentu, membuat perubahan pada keseluruhan strukturnya bisa memerlukan banyak usaha. Contohnya, menambahkan kolom email pada spreadsheet pelanggan yang tidak boleh kosong berarti Anda harus mencari cara untuk menambahkan nilai-nilai ini ke baris pelanggan yang sudah ada di dataset.

Contoh data terstruktur: spreadsheet yang disusun secara konsisten dalam bentuk tabel, tabel relasional, atau transaksi bank yang diekspor dengan skema tetap. Nomor telepon adalah nilai suatu field, bukan struktur dataset; rekening koran hasil pemindaian adalah gambar, bukan tabel sampai isinya diekstrak.

### Data Tidak Terstruktur

Konten tidak terstruktur tidak cocok secara langsung dengan tabel berisi kolom tetap. Contohnya mencakup prosa dalam komentar pelanggan, rekaman audio, atau foto. File-file ini tetap memiliki format teknis dan aturan pengodean; "tidak terstruktur" bukan berarti "tanpa struktur apa pun."

Untuk menganalisis konten ini sebagai tabel, Anda dapat terlebih dahulu mengekstrak fitur seperti jumlah kata atau dimensi gambar. Pertahankan konten asli dan dokumentasikan cara fitur tersebut diperoleh. Catatan sensor dengan bidang suhu dan tekanan yang memiliki nama biasanya terstruktur atau semi-terstruktur, meskipun beberapa nilainya hilang atau tidak valid.

Contoh data tidak terstruktur: berkas teks, pesan teks, berkas video

### Semi-terstruktur

Data semi-terstruktur memiliki fitur yang menjadikannya kombinasi antara data terstruktur dan tidak terstruktur. Data ini biasanya tidak mengikuti format baris dan kolom tetapi diatur dengan cara yang dianggap terstruktur dan mungkin mengikuti format atau aturan tetap. Struktur akan bervariasi antara sumber, seperti hierarki yang terdefinisi dengan baik hingga sesuatu yang lebih fleksibel yang memungkinkan integrasi informasi baru dengan mudah. Metadata adalah indikator yang membantu menentukan bagaimana data diorganisasi dan disimpan dan akan memiliki berbagai nama, berdasarkan tipe data. Beberapa nama umum untuk metadata adalah tag, elemen, entitas, dan atribut. Contohnya, sebuah pesan email biasanya memiliki subjek, isi, dan daftar penerima dan dapat diorganisasi berdasarkan pengirim atau waktu pengiriman.

Contoh data semi-terstruktur: HTML dan JavaScript Object Notation bersarang (JSON). CSV dengan kolom yang konsisten biasanya merupakan data tabular terstruktur; dokumen JSON juga dapat mengikuti skema yang ketat. Klasifikasikan representasi dan kolom yang sebenarnya, bukan hanya ekstensi nama file. Satu set data dapat memuat jumlah kuantitatif, pengenal kategoris, dan komentar tidak terstruktur sekaligus.

## Sumber Data

Sumber data adalah tempat data dihasilkan atau diperoleh. **Data primer** dikumpulkan secara langsung untuk penelitian yang sedang dilakukan oleh peneliti; **data sekunder** dikumpulkan sebelumnya atau oleh orang lain dan digunakan kembali. Perbedaan ini bergantung pada siapa yang mengajukan pertanyaan dan alasan data tersebut dikumpulkan, bukan pada apakah data itu diterima melalui API atau file. Pengamatan hutan hujan dapat menjadi data primer bagi tim penelitian lapangan dan data sekunder bagi tim lain yang menggunakannya kembali.

Basis data adalah sumber umum dan mengandalkan sistem manajemen basis data untuk meng-host dan memelihara data di mana pengguna menggunakan perintah yang disebut kueri untuk menjelajahi data. Berkas sebagai sumber data bisa berupa berkas audio, gambar, dan video serta spreadsheet seperti Excel. Sumber internet adalah lokasi umum untuk men-host data, di mana basis data maupun berkas dapat ditemukan. Antarmuka pemrograman aplikasi, yang dikenal sebagai API, memungkinkan programmer membuat cara untuk berbagi data dengan pengguna eksternal melalui internet, sementara proses web scraping mengekstrak data dari halaman web. [Pelajaran di Bekerja dengan Data](../../../../../../../../../2-Working-With-Data) berfokus pada bagaimana menggunakan berbagai sumber data.

## Kesimpulan

Dalam pelajaran ini kita telah mempelajari:

- Apa itu data
- Bagaimana data dijelaskan
- Bagaimana data diklasifikasikan dan dikategorikan
- Di mana data dapat ditemukan

## 🚀 Tantangan

Gunakan [alat pencarian dataset](https://www.kaggle.com/datasets) Kaggle untuk menemukan 3–5 dataset. Periksa lisensi dan persyaratan akses setiap dataset, lalu klasifikasikan isi sebenarnya:

- Bidang mana yang bersifat kuantitatif, kualitatif, atau temporal? Sebuah kumpulan data dapat mencakup ketiganya.
- Apakah data tersebut terstruktur, tidak terstruktur, atau semi-terstruktur?

## [Kuis Pasca-kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Tinjauan & Belajar Mandiri

- Unit Microsoft Learn ini, berjudul [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) memiliki penjelasan rinci tentang data terstruktur, semi-terstruktur, dan tidak terstruktur.

## Tugas

[Mengklasifikasikan Dataset](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->