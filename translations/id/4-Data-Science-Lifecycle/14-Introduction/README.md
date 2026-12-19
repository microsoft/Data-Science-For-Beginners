# Pengantar Siklus Hidup Ilmu Data

|![ Catatan sketsa oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Pengantar Siklus Hidup Ilmu Data - _Catatan sketsa oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuis Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Tujuan pembelajaran dan prasyarat

Didasarkan pada pelajaran 1–8: membedakan keputusan tentang pengumpulan, pemrosesan, dan pemeliharaan;
mengajukan pertanyaan pemangku kepentingan yang terukur; serta menilai apakah suatu set data mendukung
pertanyaan tersebut. Tugas ini menggunakan berkas CSV taksi yang disertakan dan pandas dasar dari pelajaran 7
(atau aplikasi penampil spreadsheet). Anda tidak memerlukan akun cloud.

Pada tahap ini, Anda mungkin sudah menyadari bahwa ilmu data adalah sebuah proses. Proses ini dapat dibagi menjadi 5 tahap:

- Pengumpulan
- Pemrosesan
- Analisis
- Komunikasi
- Pemeliharaan


Pelajaran ini berfokus pada 3 bagian siklus hidup: pengumpulan, pemrosesan, dan pemeliharaan.

![Diagram siklus hidup ilmu data](../../../../translated_images/id/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto oleh [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Pengumpulan

Sebelum memulai tugas, gunakan lingkungan Python kursus dan buka
`notebook.ipynb` dengan direktori pelajaran ini sebagai direktori kerja. Tidak diperlukan akun Azure
: sampel taksi sudah disertakan dalam repositori.

Tahap pertama siklus hidup sangat penting karena tahap-tahap berikutnya bergantung padanya. Tahap ini pada dasarnya menggabungkan dua tahap: memperoleh data serta menentukan tujuan dan masalah yang perlu ditangani. 
Menentukan sasaran proyek memerlukan pemahaman yang lebih mendalam tentang masalah atau pertanyaannya. Pertama, kita perlu mengidentifikasi dan menghubungi pihak-pihak yang masalahnya perlu diselesaikan. Mereka bisa berupa pemangku kepentingan bisnis atau sponsor proyek, yang dapat membantu mengidentifikasi siapa atau apa yang akan mendapat manfaat dari proyek ini, serta apa yang mereka perlukan dan alasannya. Sasaran yang didefinisikan dengan baik harus terukur dan dapat dikuantifikasi agar hasil yang dapat diterima bisa ditentukan. 

Pertanyaan yang mungkin diajukan seorang ilmuwan data:

-	Apakah masalah ini pernah ditangani sebelumnya? Apa yang ditemukan?
-	Apakah tujuan dan sasarannya dipahami oleh semua pihak yang terlibat?
-	Apakah ada ambiguitas, dan bagaimana cara menguranginya?
-	Apa saja batasannya?
-	Seperti apa kemungkinan hasil akhirnya?
-	Berapa banyak sumber daya ((waktu, orang, komputasi)) yang tersedia?

Selanjutnya, kita mengidentifikasi, mengumpulkan, lalu mengeksplorasi data yang diperlukan untuk mencapai sasaran yang telah ditentukan. Pada tahap akuisisi ini, ilmuwan data juga harus mengevaluasi kuantitas dan kualitas data. Hal ini memerlukan eksplorasi data untuk memastikan bahwa data yang diperoleh dapat mendukung pencapaian hasil yang diinginkan.  

Pertanyaan yang mungkin diajukan seorang ilmuwan data tentang data:

-	Data apa yang sudah tersedia bagi saya?
-	Siapa pemilik data ini?
-	Apa saja masalah privasinya? 
-	Apakah data yang saya miliki cukup untuk menyelesaikan masalah ini?
-	Apakah kualitas data ini memadai untuk masalah ini?
-	Jika saya menemukan informasi tambahan melalui data ini, perlukah kita mempertimbangkan untuk mengubah atau mendefinisikan ulang sasaran?

## Pemrosesan

Tahap pemrosesan dalam siklus hidup berfokus pada penemuan pola dalam data serta pemodelan. Beberapa teknik yang digunakan pada tahap pemrosesan memerlukan metode statistik untuk mengungkap pola. Biasanya, tugas ini akan membosankan bagi manusia jika dilakukan pada set data berukuran besar, sehingga komputer akan diandalkan untuk menangani pekerjaan berat agar prosesnya lebih cepat. Pada tahap ini pula ilmu data dan pembelajaran mesin saling beririsan. Seperti yang telah Anda pelajari pada pelajaran pertama, pembelajaran mesin adalah proses membangun model untuk memahami data. Model merupakan representasi hubungan antarvariabel dalam data yang membantu memprediksi hasil.

Teknik umum yang digunakan pada tahap ini dibahas dalam kurikulum ML for Beginners. Ikuti tautan berikut untuk mempelajarinya lebih lanjut:

- [Klasifikasi](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Mengatur data ke dalam kategori agar lebih efisien digunakan.
- [Pengelompokan](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Mengelompokkan data ke dalam kelompok-kelompok yang serupa.
- [Regresi](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Menentukan hubungan antarvariabel untuk memprediksi atau memperkirakan nilai.

## Pemeliharaan

Pada diagram siklus hidup, Anda mungkin memperhatikan bahwa pemeliharaan berada di antara pengumpulan dan pemrosesan. Pemeliharaan merupakan proses berkelanjutan untuk mengelola, menyimpan, dan mengamankan data sepanjang proyek, dan perlu dipertimbangkan selama keseluruhan proyek. 

### Penyimpanan Data

Pertimbangan tentang bagaimana dan di mana data disimpan dapat memengaruhi biaya penyimpanan serta kecepatan akses data. Keputusan semacam ini kemungkinan tidak dibuat oleh ilmuwan data seorang diri, tetapi mereka mungkin harus menentukan cara bekerja dengan data berdasarkan cara penyimpanannya.

Berikut beberapa aspek sistem penyimpanan data modern yang dapat memengaruhi pilihan tersebut: 

**Di lokasi sendiri vs di luar lokasi sendiri vs cloud publik atau privat**

**Di lokasi sendiri** berarti menghosting dan mengelola data di infrastruktur yang berada di lokasi organisasi Anda; **di luar lokasi sendiri** berarti menghostingnya di tempat lain. Penyedia cloud publik berbagi infrastruktur dasar di antara para pelanggan, sambil memisahkan sumber daya mereka secara logis. Anda tetap perlu memilih wilayah, kontrol akses, pengaturan retensi, dan langkah-langkah perlindungan data yang sesuai; penggunaan cloud tidak menghapus tanggung jawab tersebut. Cloud privat melayani satu organisasi dan dapat dihosting di lokasi sendiri maupun di luar lokasi sendiri. Anda akan mempelajari pilihan-pilihan ini dalam [pelajaran cloud](../../5-Data-Science-In-Cloud/README.md).

**Data dingin vs data panas**

Saat melatih model, Anda mungkin memerlukan lebih banyak data pelatihan. Jika Anda puas dengan model Anda, lebih banyak data akan tersedia untuk mendukung fungsinya. Bagaimanapun, biaya penyimpanan dan akses data akan meningkat seiring bertambahnya data yang Anda kumpulkan. Memisahkan data yang jarang digunakan, yang dikenal sebagai data dingin, dari data panas yang sering diakses dapat menjadi pilihan penyimpanan data yang lebih murah melalui layanan perangkat keras atau perangkat lunak. Jika data dingin perlu diakses, pengambilannya mungkin memerlukan waktu sedikit lebih lama dibandingkan data panas.

### Mengelola Data

Saat bekerja dengan data, Anda mungkin mendapati bahwa sebagian data perlu dibersihkan menggunakan beberapa teknik yang dibahas dalam pelajaran tentang [persiapan data](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) untuk membangun model yang akurat. Saat data baru tiba, beberapa penerapan yang sama akan diperlukan untuk menjaga konsistensi kualitas. Beberapa proyek akan menggunakan alat otomatis untuk pembersihan, agregasi, dan kompresi sebelum data dipindahkan ke lokasi akhirnya. Azure Data Factory adalah salah satu contoh alat tersebut.

### Mengamankan Data

Salah satu tujuan utama pengamanan data adalah memastikan bahwa pihak yang mengolahnya memiliki kendali atas data yang dikumpulkan dan konteks penggunaannya. Menjaga keamanan data mencakup pembatasan akses hanya kepada pihak yang memerlukannya, mematuhi undang-undang dan peraturan setempat, serta mempertahankan standar etika, sebagaimana dibahas dalam [pelajaran etika](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Berikut beberapa hal yang dapat dilakukan tim dengan mempertimbangkan keamanan:

- Pastikan semua data dienkripsi
- Berikan informasi kepada pelanggan tentang cara data mereka digunakan
- Cabut akses data dari mereka yang telah meninggalkan proyek 
- Izinkan hanya anggota proyek tertentu untuk mengubah data


## 🚀 Tantangan

Ada banyak versi Siklus Hidup Ilmu Data. Setiap versi mungkin memiliki nama dan jumlah tahap yang berbeda, tetapi tetap mencakup proses-proses yang disebutkan dalam pelajaran ini.

Jelajahi [siklus hidup Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) dan [proses standar lintas industri untuk penambangan data](https://www.datascience-pm.com/crisp-dm-2/). Sebutkan 3 persamaan dan perbedaan di antara keduanya.

|Team Data Science Process (TDSP)|Proses standar lintas industri untuk penambangan data (CRISP-DM)|
|--|--|
|![Siklus Hidup Team Data Science](../../../../translated_images/id/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Gambar Data Science Process Alliance](../../../../translated_images/id/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Gambar oleh [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Gambar oleh [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Kuis Pasca-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Tinjauan & Belajar Mandiri

Penerapan Siklus Hidup Ilmu Data melibatkan berbagai peran dan tugas, beberapa di antaranya mungkin berfokus pada bagian tertentu dari setiap tahap. Team Data Science Process menyediakan beberapa sumber yang menjelaskan jenis peran dan tugas yang mungkin dimiliki seseorang dalam sebuah proyek.

* [Peran dan tugas Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Melaksanakan tugas ilmu data: eksplorasi, pemodelan, dan penerapan](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Tugas

[Menilai Set Data](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->