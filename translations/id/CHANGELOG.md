# Catatan perubahan

Catatan perubahan ini mencatat perubahan yang ditujukan kepada peserta didik pada kurikulum bahasa Inggris dan
pemeriksaan yang digunakan untuk memeliharanya. Mulailah dari entri terbaru jika Anda
kembali mengikuti kursus ini.

Untuk panduan menelusuri pelajaran, gunakan [panduan belajar](study_guide.md).
Untuk perintah yang dapat direproduksi dan batasan setiap pemeriksaan, gunakan
[VALIDATION.md](VALIDATION.md). Entri yang belum dirilis bukan pernyataan bahwa
perubahan tersebut sudah digabungkan atau diterapkan.

## Belum dirilis

Pertanyaan tentang kursus dan penyiapan kini menggunakan
[kanal Discord khusus](https://aka.ms/foundry/discord).
Bug yang dapat direproduksi dan permintaan fitur tetap disampaikan melalui GitHub Issues, sedangkan laporan keamanan
tetap bersifat privat seperti dijelaskan di `SECURITY.md`.

Koreksi lanjutan Studio dan catatan validasi ini tidak disertakan dalam
penyegaran yang digabungkan di bawah ini.

### Tindak lanjut Studio

- **Tata letak PDF**: Menambahkan margin samping dan memastikan judul tetap bersama
  konten setelahnya agar kursus yang diekspor lebih mudah dibaca.
- **Panduan masuk Studio**: Menambahkan panduan masuk melalui browser penuh dan pemeriksaan
  bahwa Studio menggunakan akun yang disetujui, alih-alih menganggapnya berbagi identitas
  dengan CLI.
- **Bukti validasi penyajian**: Tindak lanjut langsung yang telah diperbaiki mengonfirmasi permintaan yang valid
  dan tidak valid melalui SDK maupun HTTPS terautentikasi, dengan
  pembersihan terbatas cakupan yang telah diverifikasi. Bukti UI Studio tetap terpisah dari pemeriksaan
  penyajian langsung ini dan regresi penanganan kesalahan luring.
- **Unggahan data Studio**: Memperbaiki instruksi khusus CSV untuk wizard
  Table (mltable) . Unggah hanya folder pelatihan yang telah disiapkan, yang berisi
  CSV dan `MLTable` petunjuk membacanya; simpan data holdout secara lokal.
- **Skema target klasifikasi**: Helper persiapan kini secara eksplisit
  mengonversi `DEATH_EVENT` menjadi integer dalam instruksi MLTable. Studio
  menolak label desimal hasil inferensi meskipun nilainya 0 dan 1.
  Perbaikan ini mempertahankan byte CSV dan pembagian data holdout; aset yang ada
  memerlukan versi baru, bukan penimpaan file pendukung. Studio mengonfirmasi
  target Integer yang telah diperbaiki. Panduan langkah demi langkah juga memilih ulang aset yang diperbarui
  dan memeriksa kembali fold validasi setelah mengubah pilihan data.
- **Batas pekerjaan Studio**: Mendokumentasikan batas waktu percobaan minimum 15 menit pada antarmuka
  dan kontrol stacking yang terpisah. Percobaan lima menit pada SDK dan
  penonaktifan eksplisit kedua metode ensemble merupakan konfigurasi berbeda;
  batas waktu pencarian maupun klaster dengan minimum nol tidak menjamin batas pengeluaran.
- **Pemeriksaan hasil Studio**: Mengganti bukti yang hanya menunjukkan navigasi dengan
  eksperimen yang dikirim melalui browser dan telah diselesaikan, interpretasi matriks kebingungan,
  pemeriksaan runtime MLflow, dan pendaftaran model. Instruksi penerapan
  lanjutan kini membedakan dukungan penilaian kustom/Entra dari ketersediaan
  versi lingkungan terkurasi yang persis; versi yang tidak tercantum memerlukan
  fallback SDK yang eksplisit, bukan runtime lebih baru yang belum ditinjau.
- **Bukti penyajian Studio**: Memverifikasi model yang dilatih di Studio melalui SDK
  dan HTTPS terautentikasi dengan permintaan valid dan tidak valid. Panel
  Test di browser justru menampilkan kesalahan jaringan; panduan mencatat jalur UI yang belum
  terselesaikan ini tanpa menyatakan bahwa pemeriksaan layanan membuktikan inferensi di browser
  atau menyarankan autentikasi yang lebih lemah.

## 2026-12-11

Penyegaran bahasa Inggris digabungkan pada
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Penyegaran ini mempertahankan struktur 20 pelajaran yang sudah ada dan jalur klasik Azure Machine Learning
sambil memperbarui contoh, penjelasan, dan validasi.

Terjemahan dan bagian terjemahan yang dihasilkan berada di luar cakupan penyegaran ini.
Latihan peserta didik yang sudah ada tetap menjadi latihan: TODO yang memang disengaja tidak diisi
hanya demi meloloskan pemeriksaan otomatis.

### Ditambahkan

- **Panduan belajar untuk pemula**: Rencana sepuluh minggu, titik pemeriksaan pelajaran, contoh Python
  bertahap, penjelasan latihan, dan kursus Microsoft tingkat pemula lanjutan yang bersifat opsional
  .
- **Cakupan validasi yang eksplisit**: Inventaris membedakan referensi yang dapat dijalankan
  penyiapan latihan, kerangka awal kosong, serta jalur cloud/R yang terpisah.
  Eksekusi notebook menggunakan kernel baru dan menulis hasil di luar
  checkout.
- **Pemeriksaan regresi**: Pengujian mencakup skrip pengantar, fixture SQL lokal,
  statistik, persiapan pandas, kalkulasi R, grafik, kuis, rute browser,
  perilaku grafik, penyajian PDF, dan kontrak SDK Azure luring.
- **Gerbang kualitas Markdown dan alur kerja**: Pemeriksaan khusus bahasa Inggris mencakup struktur dokumen
  dan referensi lokal. Pemeriksaan PR juga memverifikasi kontrak alur kerja,
  sintaks alur kerja, dan pembersihan browser saat terjadi kegagalan.
- **Pemeriksaan dengan mesin spreadsheet sungguhan**: Salinan buku kerja sementara
  dihitung ulang dan grafiknya dirender dalam profil CI Linux; kasus dengan input yang diubah
  mendeteksi hasil rumus dan seri grafik yang sudah usang.
- **Validasi NoSQL yang diaktifkan secara opsional**: Profil SDK Cosmos dan runner terpisah memeriksa
  impor, kueri, dan kasus penolakan pada pelajaran. PR hanya menjalankan pemeriksaan isolasi
  fixture/luring; pengujian langsung memerlukan target khusus yang diotorisasi
  dan kepemilikan pembersihan yang dinyatakan secara eksplisit.
- **Profil yang dapat direproduksi**: Pemeriksaan Linux dan Windows mencakup Python 3.12, 3.13
  dan baseline pengajaran 3.13.5 yang persis, dengan pemeriksaan kompatibilitas pandas 3
  yang terpisah. Baseline lama yang persis bukan rekomendasi untuk
  menghindari patch keamanan terkini.

### Diubah

- **Pelajaran Azure ML klasik**: Mengganti alur kerja SDK v1 yang usang dengan
  klien SDK v2, input data berversi, pekerjaan AutoML dengan batasan, dan kontrak endpoint
  terautentikasi. Izin cloud, kuota, batas runtime, dan
  pembersihan tetap dijelaskan secara eksplisit.
- **Panduan pembelajaran**: Memperbarui instruksi penyiapan, pemecahan masalah, dan
  guru, termasuk ketiadaan Dev Container yang tersimpan di repositori,
  perilaku pengembangan kuis saat ini, dan kebutuhan jaringan Docsify.
- **Konteks alat dan layanan**: Membedakan sumber daya historis dan
  layanan yang dihentikan dari jalur pembelajaran yang didukung. Materi AI generatif terkait
  merupakan kelanjutan opsional, bukan pengganti ML klasik.
- **Panduan pemelihara**: Diperbarui `AGENTS.md` untuk menjelaskan
  lingkungan, batas khusus bahasa Inggris, inventaris sumber, dan tanggung jawab
  validasi yang sebenarnya.

### Diperbaiki

- **Analisis dan persiapan**: Memperbaiki penjelasan statistik, contoh SQL,
  agregasi pandas, perilaku imputasi/tanggal, penanganan kalender, dan
  jalur yang bergantung pada direktori kerja awal terminal. Imputasi mean
  kini menjelaskan dengan benar mean per kolom dan kolom yang seluruh nilainya hilang.
- **Interpretasi data**: Membedakan jumlah spesies dari kepadatan
  populasi, kategori Hampir Terancam dari kategori terancam, asosiasi dari
  kausalitas, serta sentimen teks dari bukti tentang kondisi mental seseorang.
- **Visualisasi dan kuis**: Memperbaiki koneksi grafik referensi,
  interpretasi grafik, serta kunci jawaban bahasa Inggris yang ambigu atau keliru sambil
  mempertahankan pengenal kuis dan kondisi awal yang memang disengaja.
- **Penyajian**: Mengganti konfigurasi perutean Static Web Apps yang sudah usang,
  membangun ulang keluaran kuis yang dilacak dan memperkuat pemeriksaan tautan/PDF.
- **Inventaris sumber**: Mengecualikan direktori `artifacts` yang dihasilkan agar keluaran
  validasi lokal tidak disalahartikan sebagai sumber kurikulum.
- **Kontrak penyajian**: Menambahkan adaptor penilaian yang memahami tanda tangan model,
  respons terstruktur untuk permintaan tidak valid, metadata artefak model yang telah diverifikasi,
  serta waktu tunggu operasi Azure yang dibatasi. Bukti langsung tetap terpisah dari
  regresi penanganan kesalahan luring.

### Baseline keamanan dan konsolidasi

- **Prasyarat keamanan**: Pekerjaan ini mencakup pembaruan keamanan sebelumnya
  di [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  termasuk `css-what` override. Pembaruan tersebut adalah prasyarat, bukan perbaikan
  keamanan baru yang diperkenalkan oleh catatan perubahan ini.
- **Keamanan dependensi Markdown**: Membatasi dependensi matematika validator pada
  KaTeX 0.18.2 yang telah ditambal dan menambahkan pemeriksaan regresi untuk pengaturan trust
  yang diwariskan, tanpa mengubah profil kompatibilitas frontend yang sudah ada.
- **Satu PR penyegaran**: Memilih penyempurnaan yang saling melengkapi dari
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  untuk dimasukkan ke dalam #. Duplikat ditutup dan cabang serta
  riwayatnya tetap dipertahankan.
- **Perbaikan kontributor dipertahankan**: Tujuan yang bermanfaat dari
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  oleh @kmsudhir dan
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  oleh @aman7052 tercakup dalam penyegaran terkonsolidasi, termasuk
  penjelasan mean per kolom. PR ini ditutup sebagai telah digantikan setelah
  ditinjau dan dikonfirmasi, dengan cabangnya tetap dipertahankan.

### Batasan validasi

- **Pemeriksaan lokal dan layanan langsung berbeda**: Build atau pengujian SDK
  luring yang lolos tidak membuktikan adanya izin Azure, pendaftaran model,
  inferensi yang telah diterapkan, ataupun antarmuka Studio terkini.
- **Perilaku spreadsheet dan browser memerlukan eksekusi**: Struktur buku kerja
  bukan bukti bahwa penghitungan ulang dilakukan, dan halaman browser kosong yang berhasil dibuka bukan
  bukti bahwa rute dan interaksi kursus berfungsi.
- **Bukti terkait dengan revisi**: Catat perintah yang persis, versi perangkat lunak,
  hasil, dan pemeriksaan yang belum terselesaikan untuk commit yang diuji. Gunakan
  bukti PR terkini, bukan menganggap hasil hijau yang lama sebagai bukti
  untuk perubahan berikutnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->