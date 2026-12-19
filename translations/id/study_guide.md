# Panduan belajar: bangun kepercayaan diri dengan data

Selamat datang! Anda tidak perlu memahami seluruh bidang ilmu data sebelum
memulai. Mulailah dengan pertanyaan yang Anda pedulikan, kerjakan satu contoh kecil,
dan gunakan hal yang Anda pelajari untuk mengajukan pertanyaan yang lebih baik.

Panduan ini membantu Anda menavigasi [kurikulum 20 pelajaran](README.md#lessons).
Panduan ini melengkapi pelajaran, bukan menggantikan penjelasannya,
dataset, kuis, atau tugas. Buat catatan Anda sendiri sambil belajar.

## Pendahuluan

Ilmu data menggunakan pengamatan untuk menyelidiki pertanyaan. Misalnya, daftar
suhu harian dapat membantu Anda menggambarkan keadaan selama seminggu, tetapi tidak dapat menjelaskan semua
alasan perubahan cuaca. Belajar membedakan hal yang ditunjukkan data dari hal yang
tidak dapat dipastikannya sama pentingnya dengan belajar menulis kode.

Anda akan beralih dari pertanyaan dan penggunaan data secara bertanggung jawab ke penyiapan, bagan
dan komunikasi. Pelajaran selanjutnya memperkenalkan layanan cloud dan pembelajaran
mesin, yaitu saat program mempelajari pola dari contoh. Kerjakan aktivitas lokal
terlebih dahulu; Anda tidak memerlukan akun Azure untuk memulai.

## Tujuan pembelajaran

Tujuannya adalah menjelaskan pilihan Anda, bukan sekadar menghasilkan keluaran yang sama. Hasil yang bermanfaat
mencakup pertanyaan, data yang digunakan, langkah-langkah yang Anda ambil, dan batasan
kesimpulan Anda.

Gunakan sasaran berikut untuk memeriksa kemajuan Anda. Jika ada yang masih terasa asing,
kembali ke pelajarannya dan coba contoh yang lebih kecil sebelum melanjutkan.

- **Ajukan pertanyaan yang bermanfaat**: Tentukan hal yang ingin Anda pelajari dan apakah
  pengamatan yang tersedia dapat membantu menjawabnya.
- **Gunakan data secara bertanggung jawab**: Periksa izin, privasi, dan kemungkinan bias,
  yaitu penyimpangan sistematis dalam data atau cara Anda menafsirkannya.
- **Siapkan dan jelajahi pengamatan**: Temukan nilai yang hilang, bandingkan kelompok, dan
  pilih perhitungan yang sesuai dengan pertanyaannya.
- **Jelaskan hasil dengan jelas**: Pilih bagan yang sesuai, jelaskan satuannya,
  dan jangan menyatakan bahwa suatu hubungan membuktikan sebab-akibat.
- **Buat pekerjaan Anda dapat direproduksi**: Catat informasi yang cukup agar orang lain
  dapat mengulangi langkah-langkah Anda dengan data dan perangkat lunak yang sama.

## Pengetahuan dasar penting

Mulailah dengan [panduan instalasi](INSTALLATION.md), lalu jalankan salah satu
[contoh pengantar](examples/README.md). Program kecil ini memberi Anda
kesempatan untuk memeriksa penyiapan sebelum membuka notebook yang lebih panjang.

Notebook menggabungkan penjelasan dengan sel kode yang dapat dieksekusi. *Kernel* adalah
proses yang menjalankan kode dan mengingat nilai di antara sel. Memulai ulang
kernel dan menjalankan sel secara berurutan membantu mengungkap langkah-langkah yang tanpa sengaja
bergantung pada eksperimen sebelumnya.

- **Dasar-dasar Python**: Berlatihlah menyimpan nilai, menggunakan daftar item, dan memanggil
  fungsi, yaitu operasi bernama yang dapat menerima masukan dan menghasilkan
  keluaran. Pelajaran 07 menggunakan gagasan ini sebagai dasar, bukan mengajarkan seluruh Python.
- **Lingkungan terpisah**: Gunakan lingkungan Python yang didokumentasikan untuk kursus ini,
  yaitu kumpulan paket yang dipisahkan dari proyek Anda yang lain. Ikuti
  versi yang didukung dan catatan keamanan dalam panduan instalasi, bukan
  memasang versi apa pun yang kebetulan tersedia.
- **Tempat untuk pekerjaan Anda**: Simpan catatan dan salinan latihan secara terpisah dari
  solusi referensi. Jangan sertakan kredensial, catatan pribadi, atau keluaran yang dihasilkan
  saat membagikan fork.

## Rencanakan rute Anda

Kursus ini menyarankan sepuluh minggu, dengan dua pelajaran setiap minggu. Anggap ini sebagai
alat bantu perencanaan, bukan tenggat: statistika atau alat pemrograman baru mungkin
memerlukan satu sesi belajar tambahan.

Tabel ini memberikan sasaran kecil yang dapat dicapai pada setiap tahap. Selesaikan juga
aktivitas dalam pelajarannya; pos pemeriksaan singkat ini tidak menggantikan
petunjuk tugas atau penilaian.

| Minggu | Pelajaran | Pos pemeriksaan yang bermanfaat |
| --- | --- | --- |
| 1 | [01: Mendefinisikan ilmu data](1-Introduction/01-defining-data-science/README.md) dan [02: Etika](1-Introduction/02-ethics/README.md) | Tuliskan sebuah pertanyaan dan tentukan siapa yang dapat terdampak oleh penggunaan data tersebut. |
| 2 | [03: Mendefinisikan data](1-Introduction/03-defining-data/README.md) dan [04: Statistika dan probabilitas](1-Introduction/04-stats-and-probability/README.md) | Jelaskan jenis nilai dalam sebuah dataset dan uraikan satu ringkasan tanpa membuat klaim sebab-akibat. |
| 3 | [05: Data relasional](2-Working-With-Data/05-relational-databases/README.md) dan [06: Data nonrelasional](2-Working-With-Data/06-non-relational/README.md) | Jelaskan kapan tabel yang saling berhubungan atau catatan berbentuk dokumen sesuai untuk suatu pertanyaan. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) dan [08: Penyiapan](2-Working-With-Data/08-data-preparation/README.md) | Muat tabel, periksa nilai yang hilang, dan jelaskan keputusan pembersihan data. |
| 5 | [09: Kuantitas](3-Data-Visualization/09-visualization-quantities/README.md) dan [10: Distribusi](3-Data-Visualization/10-visualization-distributions/README.md) | Bandingkan kelompok dan tunjukkan penyebaran pengukuran. |
| 6 | [11: Proporsi](3-Data-Visualization/11-visualization-proportions/README.md) dan [12: Hubungan](3-Data-Visualization/12-visualization-relationships/README.md) | Beri label pada perbandingan bagian terhadap keseluruhan dan jelaskan mengapa korelasi bukan bukti sebab-akibat. |
| 7 | [13: Visualisasi yang bermakna](3-Data-Visualization/13-meaningful-visualizations/README.md) dan [14: Siklus ilmu data](4-Data-Science-Lifecycle/14-Introduction/README.md) | Pilih bagan untuk audiens dan catat asal data. |
| 8 | [15: Analisis](4-Data-Science-Lifecycle/15-analyzing/README.md) dan [16: Komunikasi](4-Data-Science-Lifecycle/16-communication/README.md) | Sajikan satu temuan beserta bukti pendukung dan keterbatasannya. |
| 9 | [17: Konsep cloud](5-Data-Science-In-Cloud/17-Introduction/README.md) dan [18: Pembelajaran mesin tanpa kode](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Jelaskan kapan sumber daya cloud bermanfaat dan identifikasi izin, biaya, serta kebutuhan pembersihannya. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) dan [20: Contoh dunia nyata](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Bedakan pelatihan (mempelajari pola) dari inferensi (menggunakan model terlatih untuk membuat prediksi), dan evaluasi klaim dunia nyata. |

Untuk bahasa alternatif dalam membuat plot,
[jalur visualisasi R](3-Data-Visualization/R/README.md) mencakup pelajaran 09-12.
Gunakan petunjuk penyiapannya sendiri; lingkungan Python yang berfungsi tidak memasang R.

## Bangun rutinitas belajar

Kini Anda memiliki rute untuk mengikuti kursus. Rutinitas yang dapat diulang memudahkan
Anda mengetahui apakah kesulitan berasal dari gagasan baru, data, atau penyiapan Anda.

Coba urutan yang sama untuk setiap pelajaran. Kuis adalah kesempatan untuk mengetahui
hal yang perlu ditinjau kembali, bukan alasan untuk terburu-buru atau membandingkan kecepatan Anda dengan
kecepatan orang lain.

1. **Coba kuis sebelum pelajaran** dan catat istilah yang belum Anda kenal.
2. **Baca pelajaran dalam bagian-bagian kecil**, dengan menjelaskan setiap gagasan baru menggunakan
   kata-kata Anda sendiri sebelum menyalin kodenya.
3. **Jalankan contoh di lingkungan dan direktori kerja yang didokumentasikan**.
   Direktori kerja adalah folder yang digunakan untuk menentukan lokasi file relatif.
4. **Ubah satu masukan dan prediksi hasilnya**. Bandingkan prediksi Anda dengan
   yang benar-benar terjadi, lalu coba kerjakan tugas sebelum membuka solusinya.
5. **Ikuti kuis setelah pelajaran dan catat refleksi singkat**: apa yang berhasil,
   apa yang mengejutkan Anda, dan apa yang ingin Anda tinjau kembali.

Sel yang belum selesai dalam latihan terkadang memang disengaja. Gunakan
petunjuk pelajaran dan [panduan validasi](VALIDATION.md) untuk membedakan TODO bagi pelajar
dari contoh referensi yang seharusnya dapat dijalankan tanpa perubahan.

## Latih perhitungan sederhana

Sebelum mengerjakan dataset yang lebih besar, coba perhitungan yang dapat Anda periksa secara manual.
Tiga massa burung di bawah ini adalah **nilai latihan rekaan dalam gram**, bukan
pengamatan dari dataset burung kursus ini atau sampel populasi nyata.

Jalankan setiap contoh di sel Python tersendiri. Setiap blok menyertakan masukan yang
diperlukannya, jadi Anda juga dapat menjalankannya secara terpisah. Pertama, kita akan menghitung jumlah pengamatan,
lalu menghitung rata-ratanya, dan terakhir membuat perhitungan tersebut dapat digunakan kembali.

### Langkah 1: hitung jumlah pengamatan

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Tanda kurung siku membuat sebuah *daftar*, kumpulan nilai yang berurutan.
`len` menghitung itemnya, dan `print` menampilkan hasilnya: `3`. Anggap ini sebagai
memeriksa jumlah pengukuran pada lembar pencatatan sebelum merangkumnya.

### Langkah 2: hitung rata-rata

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Nilai *rata-rata* adalah jumlah pengukuran dibagi banyaknya pengukuran.
Di sini, `20 + 35 + 45` adalah `100`, dan `100 / 3` nilainya sekitar `33.3` gram.
Anda juga dapat membayangkan membagi total massa secara merata di antara tiga pengamatan.

Program mencetak `Mean mass: 33.3 g`. Bagian `f` sebelum tanda kutip
memungkinkan nilai di dalam kurung kurawal ditampilkan dalam teks; `:.1f` menampilkan satu angka di belakang koma
. Pembulatan tampilan tidak mengubah perhitungan yang tersimpan.

### Langkah 3: gunakan kembali perhitungannya

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` mendefinisikan fungsi, dan `masses` menamai daftar yang diberikan saat fungsi
dipanggil. `return` mengembalikan nilai rata-rata yang dihitung kepada pemanggil. Hasilnya
tetap `Mean mass: 33.3 g`, tetapi kini Anda dapat menggunakan kembali operasi yang sama dengan daftar
pengukuran numerik dalam gram yang lain.

`if not masses` memeriksa apakah daftar tersebut kosong. Jika demikian,
`raise ValueError(...)` berhenti dengan pesan yang jelas alih-alih membagi dengan nol.
Daftar kosong bukan berarti rata-ratanya nol; artinya rata-rata tidak dapat dihitung
dari pengamatan yang diberikan.

## Menyatukan semuanya

Contoh kecil ini mengikuti pola yang sama dengan analisis yang lebih besar: ajukan
pertanyaan, periksa pengamatan, lakukan perhitungan yang sesuai, dan jelaskan
arti hasilnya. Bagan atau model terlatih menambahkan alat ke proses ini;
tetapi tidak menghilangkan perlunya pertimbangan.

Gunakan siklus ini untuk menghubungkan bagian-bagian kursus. Izin, privasi, dan kemungkinan
bias perlu diperhatikan sepanjang proses, dan hasil yang tidak terduga mungkin membuat Anda kembali ke
pertanyaan awal.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagram ini menggunakan Mermaid, format diagram berbasis teks yang didukung GitHub.
Jika pembaca Anda menampilkan kode sumber alih-alih gambar, baca langkah-langkahnya sebagai berikut:
pertanyaan, data, penyiapan, analisis, komunikasi, lalu pertanyaan lain.

## Latihan terpandu

Anda telah menghitung pengamatan dan nilai rata-rata. Sekarang ubah masukan
untuk mengetahui bagian mana dari hasil yang bergantung pada data dan bagian mana yang bergantung pada
urutannya.

Buat prediksi sebelum setiap perubahan, lalu jalankan kembali contoh ketiga.
Simpan nilai aslinya dalam catatan agar Anda dapat membandingkan hasil, bukan
mencoba mengingatnya.

1. Tambahkan `100` ke daftar latihan. Prediksi apakah rata-ratanya akan naik atau turun.
2. Kembalikan nilai semula dan susun ulang menjadi `[45, 20, 35]`. Prediksi
   apakah pengurutan ulang mengubah rata-rata.
3. Coba `mean_mass([])` setelah mendefinisikan fungsi. Baca pesan kesalahannya
   dan jelaskan mengapa mengembalikan nol akan menyesatkan.
4. Tuliskan dua kalimat: satu untuk menjelaskan rata-rata yang dihitung dan satu lagi
   untuk menjelaskan mengapa pengamatan rekaan ini tidak dapat menggambarkan semua burung.

Untuk langkah selanjutnya dengan data kursus yang sebenarnya, coba
[contoh pemuatan dan analisis](examples/README.md). Periksa sumber data,
deskripsi kolom, dan satuannya sebelum menafsirkan suatu nilai.

## Panduan solusi

Setelah mencoba latihan, bandingkan penalaran Anda dengan penjelasan berikut.
Hasil yang tidak terduga merupakan bukti yang berguna: periksa nilai masukan dan
operasinya sebelum berasumsi bahwa Anda memerlukan metode yang lebih rumit.

Fungsi yang sama menangani dua perubahan pertama karena menerima daftar sebagai
masukan. Perubahan ketiga sengaja menguji pemeriksaan masukan kosong;
kesalahan itu memang diharapkan, bukan tanda bahwa instalasi Anda rusak.

- **Menambahkan pengamatan yang lebih besar**: Totalnya menjadi `200` dan jumlahnya
  menjadi `4`, sehingga rata-ratanya adalah `50.0 g`. Nilai yang lebih besar dapat menggeser rata-rata
  secara signifikan, itulah salah satu alasan untuk memeriksa distribusinya juga.
- **Mengubah urutan**: Total dan jumlahnya tetap `100` dan `3`, sehingga rata-rata yang
  ditampilkan tetap `33.3 g`.
- **Menghapus semua pengamatan**: Fungsi menghasilkan `ValueError` dengan pesan
  `Provide at least one mass in grams.` Kumpulkan atau berikan pengamatan yang valid
  sebelum menghitung rata-rata.
- **Menjelaskan batasannya**: Anda dapat menulis, "Rata-rata dari tiga nilai latihan ini
  sekitar 33,3 g. Nilai-nilai tersebut dibuat untuk latihan ini, jadi tidak
  membuktikan massa rata-rata populasi burung mana pun."

## Uji pemahaman

Berhentilah sejenak untuk menjelaskan gagasan-gagasan ini tanpa melihat kode. Kemampuan memberikan
penjelasan dengan bahasa sederhana merupakan cara yang berguna untuk memastikan bahwa perhitungan ini
masuk akal bagi Anda.

Jika suatu jawaban belum jelas, kembali ke contoh kecil alih-alih menambahkan lebih banyak
alat. Anda dapat membandingkan penalaran Anda dengan jawaban yang disarankan di bawah ini.

1. Mengapa daftar kosong tidak seharusnya menghasilkan rata-rata nol?
2. Jika dua pengukuran cenderung meningkat bersama, apakah itu membuktikan bahwa salah satunya menyebabkan
   perubahan pada yang lain?

<details>
<summary>Bandingkan penalaran Anda</summary>

Daftar kosong tidak berisi pengamatan. Nol adalah hasil pengukuran yang mungkin,
bukan pengganti bukti yang tidak tersedia.

Tidak. Hubungan tersebut mungkin mencerminkan pengaruh lain, cara pengamatan
dipilih, atau kebetulan. Menetapkan hubungan sebab-akibat memerlukan bukti tambahan dan
rancangan studi yang sesuai.

</details>

## Rayakan kemajuan Anda dan pilih langkah berikutnya

Anda memiliki jalur belajar, rutinitas pelajaran yang dapat diulang, dan perhitungan sederhana
yang dapat Anda jelaskan dan sesuaikan. Pertahankan kebiasaan itu saat kumpulan data semakin besar:
periksa masukan, cek operasinya, dan nyatakan batasan hasilnya.

Lanjutkan pelajaran kurikulum berikutnya sebelum menambahkan platform lain.
Aktivitas cloud memerlukan izin dan pembersihannya sendiri, dan pemeriksaan
lokal atau otomatis yang berhasil tidak membuktikan bahwa setiap layanan yang dihosting
tersedia untuk akun Anda.

- **Perdalam pembelajaran mesin klasik**: Lanjutkan dengan
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  jika Anda ingin lebih banyak berlatih memilih dan mengevaluasi model.
- **Jelajahi konsep AI yang lebih luas**: Gunakan
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) untuk mempelajari
  pendekatan di luar kursus ilmu data ini.
- **Jelajahi AI generatif secara terpisah**: Gunakan
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  untuk sistem yang menghasilkan konten. Materi tambahan opsional ini tidak menggantikan
  jalur Azure Machine Learning klasik dalam kursus.

Jika suatu langkah tidak berhasil, lihat [pemecahan masalah](TROUBLESHOOTING.md) dan
[dukungan](SUPPORT.md), atau tanyakan di
[kanal Discord khusus](https://aka.ms/foundry/discord).
Saat meminta bantuan, sertakan pelajaran, perintah,
versi perangkat lunak, dan pesan kesalahan, tetapi hapus kredensial dan data pribadi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->