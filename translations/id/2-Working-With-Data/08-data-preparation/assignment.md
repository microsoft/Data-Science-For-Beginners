# Mengevaluasi Data dari Formulir

Seorang klien telah menguji [formulir kecil](../../../../2-Working-With-Data/08-data-preparation/index.html) untuk mengumpulkan beberapa data dasar tentang basis klien mereka. Mereka membawa temuan mereka kepada Anda untuk memvalidasi data yang telah dikumpulkan. Anda dapat membuka `index.html` halaman di browser untuk melihat formulir tersebut.

Anda telah diberikan sebuah [kumpulan data berisi catatan CSV](../../../../data/form.csv) yang berisi entri dari formulir serta beberapa visualisasi dasar. Klien menunjukkan bahwa beberapa visualisasi tampak keliru, tetapi mereka tidak yakin cara memperbaikinya. Anda dapat menjelajahinya di [notebook tugas](assignment.ipynb).

## Instruksi

Gunakan teknik dalam pelajaran ini untuk memberikan rekomendasi tentang formulir agar formulir tersebut menangkap informasi yang akurat dan konsisten. 

## Rubrik

Sangat baik | Memadai | Perlu perbaikan
--- | --- | -- |
Mengidentifikasi status yang tidak konsisten/bulan dan masalah validasi formulir, mengusulkan perbaikan yang aksesibel, mempertahankan nilai mentah, dan menjelaskan entri yang hilang/entri ambigu | Menemukan setidaknya dua masalah dan menyarankan perbaikan yang masuk akal, tetapi kurang bukti atau penanganan ambiguitas | Menganggap setiap ejaan berbeda sebagai kategori baru atau diam-diam menghapus/nilai yang ditebak |

## Pendekatan acuan

HTML tersebut adalah sebuah **contoh yang sengaja dibuat cacat**, bukan formulir produksi untuk digunakan. Jalankan notebook tugas dari direktori ini menggunakan lingkungan Python root; notebook tersebut memuat 10 baris dan 3 kolom dari `data/form.csv`.

Periksa nilai unik `state` dan `birth_month` nilai sebelum dibersihkan. Petakan singkatan yang telah diverifikasi dan nama negara bagian lengkap ke satu nilai kanonis, normalkan spasi/kapitalisasi, dan validasi bulan berdasarkan daftar yang diketahui. Pertahankan kolom mentah, tandai nilai yang belum terselesaikan, dan bandingkan jumlah sebelum/jumlah sesudahnya; total kategori ditambah entri yang hilang harus tetap mencakup kesepuluh baris. Jangan mengarang negara bagian atau bulan lahir seseorang.

Rekomendasikan label bidang yang eksplisit, format yang jelas, kontrol pilihan yang sesuai, akses melalui papan ketik, dan pesan kesalahan yang berguna. Validasi browser meningkatkan umpan balik, tetapi dalam aplikasi nyata validasi harus diulangi di server. Kumpulkan hanya informasi yang diperlukan untuk tujuan yang dinyatakan. Serahkan pemetaan, bagan yang telah direvisi, dan tiga rekomendasi formulir beserta alasannya; jangan serahkan data pelanggan sungguhan.

## Acuan tantangan notebook utama

Untuk TODO terakhir yang terpisah di `notebook.ipynb`, baris 13 harus mempertahankan `customer_id=13` dan `purchase_amount=150.00`, normalkan nama menjadi `Diana Prince`petakan `U.S.A.` menjadi `USA`, dan tandai usia 250 sebagai data hilang sambil menunggu klarifikasi. Tambahkan baris tersebut dengan `pd.concat` dan tandai kedua kecocokan nama yang telah dinormalkan untuk ditinjau; jangan membuang pembelian baru atau menganggap kedua catatan tersebut merujuk pada orang yang sama. Jawaban lengkap menjelaskan setiap transformasi dan mempertahankan semua 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->