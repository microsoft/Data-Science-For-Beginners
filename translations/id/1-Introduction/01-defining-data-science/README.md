# Mendefinisikan Ilmu Data

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Mendefinisikan Ilmu Data - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_               |

---

[![Video Mendefinisikan Ilmu Data](../../../../translated_images/id/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Apa itu Data?

Dalam kehidupan sehari-hari, kita selalu dikelilingi oleh data. Teks yang sedang Anda baca adalah data. Daftar nomor telepon teman-teman di ponsel pintar Anda adalah data, begitu pula waktu yang ditampilkan di jam tangan Anda. Sebagai manusia, kita secara alami menggunakan data saat menghitung uang yang kita miliki atau menulis surat kepada teman.

Namun, data menjadi jauh lebih penting sejak terciptanya komputer. Peran utama komputer adalah melakukan komputasi, tetapi komputer membutuhkan data untuk diolah. Oleh karena itu, kita perlu memahami cara komputer menyimpan dan memproses data.

Dengan munculnya Internet, peran komputer sebagai perangkat pengolah data meningkat. Jika dipikirkan, sekarang kita semakin sering menggunakan komputer untuk memproses data dan berkomunikasi, bukan untuk melakukan perhitungan. Saat kita menulis e-mail kepada teman atau mencari informasi di Internet, pada dasarnya kita sedang membuat, menyimpan, mengirimkan, dan memanipulasi data.
> Bisakah Anda mengingat kapan terakhir kali Anda menggunakan komputer untuk benar-benar menghitung sesuatu? 

## Apa itu Ilmu Data?

Di [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **Ilmu Data** didefinisikan sebagai *bidang ilmiah yang menggunakan metode ilmiah untuk mengekstrak pengetahuan dan wawasan dari data terstruktur dan tidak terstruktur, serta menerapkan pengetahuan dan wawasan yang dapat ditindaklanjuti dari data di berbagai domain aplikasi*. 

Definisi ini menyoroti aspek-aspek penting ilmu data berikut:

* Tujuan utama ilmu data adalah **mengekstrak pengetahuan** dari data, dengan kata lain **memahami** data, menemukan hubungan tersembunyi, dan membangun **model**.
* Ilmu data menggunakan **metode ilmiah**, seperti probabilitas dan statistik. Bahkan, ketika istilah *ilmu data* pertama kali diperkenalkan, sebagian orang berpendapat bahwa ilmu data hanyalah nama baru yang terdengar menarik untuk statistik. Kini jelas bahwa bidang ini jauh lebih luas.    
* Pengetahuan yang diperoleh harus diterapkan untuk menghasilkan **wawasan yang dapat ditindaklanjuti**, yaitu wawasan praktis yang dapat Anda terapkan dalam situasi bisnis nyata.
* Kita harus mampu mengolah data **terstruktur** maupun **tidak terstruktur** . Kita akan membahas berbagai jenis data nanti dalam kursus ini.
* **Domain aplikasi** adalah konsep penting, dan ilmuwan data sering kali memerlukan setidaknya sedikit keahlian dalam domain masalah, misalnya keuangan, kedokteran, pemasaran, dan sebagainya.

> Aspek penting lain dari Ilmu Data adalah bahwa bidang ini mempelajari cara mengumpulkan, menyimpan, dan mengolah data menggunakan komputer. Statistik memberikan landasan matematika, sedangkan ilmu data menerapkan konsep matematika untuk memperoleh wawasan dari data.

Salah satu cara (yang dikaitkan dengan [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) untuk memandang ilmu data adalah dengan menganggapnya sebagai paradigma ilmu pengetahuan tersendiri:

* **Empiris**, yang terutama mengandalkan pengamatan dan hasil eksperimen
* **Teoretis**, yang menghasilkan konsep baru dari pengetahuan ilmiah yang ada
* **Komputasional**, yang menemukan prinsip baru berdasarkan eksperimen komputasi
* **Berbasis Data**, yang didasarkan pada penemuan hubungan dan pola dalam data  

## Bidang Terkait Lainnya

Karena data ada di mana-mana, ilmu data sendiri juga merupakan bidang yang luas dan bersinggungan dengan banyak disiplin lain.

<dl>
<dt>Basis Data</dt>
<dd>
Pertimbangan penting adalah <b>bagaimana menyimpan</b> data, yaitu bagaimana menyusunnya agar pemrosesan lebih cepat. Ada berbagai jenis basis data yang menyimpan data terstruktur dan tidak terstruktur, yang <a href="../../2-Working-With-Data/README.md">akan kita bahas dalam kursus ini</a>.
</dd>
<dt>Big Data</dt>
<dd>
Sering kali kita perlu menyimpan dan memproses data dalam jumlah sangat besar dengan struktur yang relatif sederhana. Ada pendekatan dan alat khusus untuk menyimpan data tersebut secara terdistribusi di klaster komputer dan memprosesnya secara efisien.
</dd>
<dt>Pembelajaran Mesin</dt>
<dd>
Salah satu cara untuk memahami data adalah dengan <b>membangun model</b> yang dapat memprediksi hasil yang diinginkan. Pengembangan model dari data disebut <b>pembelajaran mesin</b>. Anda dapat melihat <a href="https://aka.ms/ml-beginners">Kurikulum Pembelajaran Mesin untuk Pemula</a> kami untuk mempelajarinya lebih lanjut.
</dd>
<dt>Kecerdasan Buatan</dt>
<dd>
Kecerdasan buatan (AI) mengembangkan sistem yang menjalankan tugas seperti penalaran, persepsi, dan pemrosesan bahasa. Beberapa pendekatan menggunakan model yang dipelajari; pendekatan lainnya menggunakan aturan eksplisit. Pembelajaran mesin adalah salah satu bidang AI. Sistem ini dapat membantu mengekstrak informasi terstruktur dari teks atau gambar, tetapi prediksinya tidak menunjukkan pemahaman seperti manusia.
</dd>
<dt>Visualisasi</dt>
<dd>
Data dalam jumlah sangat besar sulit dipahami manusia, tetapi setelah kita membuat visualisasi yang bermanfaat menggunakan data tersebut, kita dapat lebih memahaminya dan menarik kesimpulan. Oleh karena itu, penting untuk mengetahui berbagai cara memvisualisasikan informasi—hal yang akan kita bahas di <a href="../../3-Data-Visualization/README.md">Bagian 3</a> dalam kursus kita. Bidang terkait juga mencakup <b>Infografis</b>, dan <b>Interaksi Manusia-Komputer</b> secara umum. 
</dd>
</dl>

## Jenis Data

Seperti yang telah disebutkan, data ada di mana-mana. Penting untuk membedakan antara **terstruktur** dan **tidak terstruktur** representasi. Data terstruktur mengikuti skema yang telah ditentukan, sering kali berupa tabel atau kumpulan tabel. Konten tidak terstruktur, seperti prosa atau gambar, tidak secara langsung mengikuti skema tabular. **Semiterstruktur** data menggunakan fitur seperti bidang bernama atau tag tanpa harus memiliki satu tata letak tabel tetap yang sama. Sebuah file dapat berisi salah satu dari representasi ini.

| Terstruktur                                                                   | Semi-terstruktur                                                                                | Tidak terstruktur                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Daftar orang beserta nomor telepon mereka                                      | Halaman Wikipedia dengan tautan                                                                     | Teks Encyclopaedia Britannica        |
| Suhu di semua ruangan sebuah gedung setiap menit selama 20 tahun terakhir | Kumpulan makalah ilmiah dalam format JSON yang berisi penulis, tanggal publikasi, dan abstrak | Folder bersama berisi dokumen perusahaan     |
| Jumlah pengunjung yang memasuki gedung per jam                              | Halaman web                                                                                 | Gambar yang digunakan dengan izin             |

## Di Mana Mendapatkan Data

Ada banyak sumber data dan mustahil untuk mencantumkan semuanya! Namun, mari kita sebutkan beberapa sumber umum tempat Anda dapat memperoleh data:

* **Terstruktur**
  - **Internet of Things** (IoT), termasuk data dari berbagai sensor, seperti sensor suhu atau tekanan, menyediakan banyak data yang berguna. Misalnya, jika gedung perkantoran dilengkapi sensor IoT, kita dapat mengontrol pemanas dan pencahayaan secara otomatis untuk meminimalkan biaya. 
  - **Survei** yang kami minta untuk diisi pengguna setelah pembelian atau setelah mengunjungi situs web.
  - **Analisis perilaku** dapat, misalnya, membantu kita memahami seberapa jauh pengguna menjelajahi sebuah situs dan apa alasan umum mereka meninggalkan situs tersebut.
* **Tidak terstruktur**
  - **Teks** dapat menjadi sumber wawasan yang kaya, seperti skor **sentimen keseluruhan**, atau mengekstrak kata kunci dan makna semantik.
  - **Gambar** atau **Video**. Video dari kamera pengawas dapat digunakan untuk memperkirakan lalu lintas di jalan dan memberi tahu orang-orang tentang potensi kemacetan.
* **Semi-terstruktur**
  - Server web **log**, seperti catatan JSON, dapat membantu menghitung permintaan ke berbagai halaman. Cap waktu permintaan saja tidak memberi tahu kita berapa lama seseorang membaca sebuah halaman.
  - **Catatan jejaring sosial** dapat menggambarkan koneksi dan interaksi. Catatan tersebut tidak menetapkan kepribadian atau niat seseorang. Kumpulkan dan analisis data pribadi hanya untuk tujuan yang sesuai dan dengan izin.

Dengan mengetahui berbagai kemungkinan sumber data, Anda dapat memikirkan berbagai skenario penerapan teknik ilmu data untuk lebih memahami situasi dan meningkatkan proses bisnis. 

## Apa yang Dapat Anda Lakukan dengan Data

Dalam Ilmu Data, kita berfokus pada tahapan perjalanan data berikut:

<dl>
<dt>1) Akuisisi Data</dt>
<dd>
Langkah pertama adalah mengumpulkan data. Dalam banyak kasus, proses ini bisa berlangsung secara langsung, misalnya data dari aplikasi web masuk ke basis data. Namun, terkadang kita perlu menggunakan teknik khusus. Misalnya, data dari sensor IoT bisa sangat banyak, dan sebaiknya kita menggunakan endpoint penyangga seperti IoT Hub untuk mengumpulkan semua data sebelum diproses lebih lanjut.
</dd>
<dt>2) Penyimpanan Data</dt>
<dd>
Menyimpan data bisa menjadi tantangan, terutama jika kita membahas data besar. Saat memutuskan cara menyimpan data, sebaiknya kita memperkirakan cara kita ingin mengkueri data tersebut nantinya. Data dapat disimpan dengan beberapa cara:
<ul>
<li>Basis data relasional menyimpan kumpulan tabel dan menggunakan bahasa khusus bernama SQL untuk menguerinya. Biasanya, tabel diatur ke dalam kelompok berbeda yang disebut skema. Dalam banyak kasus, kita perlu mengonversi data dari bentuk aslinya agar sesuai dengan skema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> dapat menyimpan dokumen, pasangan kunci-nilai, graf, atau model lainnya. Misalnya, Azure Cosmos DB for NoSQL menyimpan dokumen JSON dan mendukung kueri mirip SQL. Validasi skema, penggabungan, dan batasan relasi berbeda-beda menurut produk; skema yang fleksibel tidak menghilangkan kebutuhan untuk memvalidasi data.</li>
<li>Sebuah <a href="https://en.wikipedia.org/wiki/Data_lake">danau data</a> dapat menampung data terstruktur, semi-terstruktur, dan tidak terstruktur dalam bentuk aslinya atau yang telah diproses. Kumpulan data berukuran besar mungkin memerlukan pemrosesan terdistribusi. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, misalnya, adalah format berorientasi kolom untuk data tabular terstruktur yang sering disimpan di danau data.</li>
</ul>
</dd>
<dt>3) Pemrosesan Data</dt>
<dd>
Inilah bagian paling menarik dalam perjalanan data, yang melibatkan konversi data dari bentuk aslinya menjadi bentuk yang dapat digunakan untuk visualisasi/pelatihan model. Saat menangani data tidak terstruktur seperti teks atau gambar, kita mungkin perlu menggunakan teknik AI untuk mengekstrak <b>fitur</b> dari data, sehingga mengubahnya menjadi bentuk terstruktur.
</dd>
<dt>4) Visualisasi / Wawasan Manusia</dt>
<dd>
Sering kali, untuk memahami data, kita perlu memvisualisasikannya. Visualisasi yang berbeda dapat mengungkap pola, kesenjangan, atau nilai yang mengejutkan. Teknik statistik membantu menilai hipotesis dan mengukur keterkaitan, tetapi korelasi yang teramati tidak membuktikan sebab-akibat.
</dd>
<dt>5) Melatih model prediktif</dt>
<dd>
Karena tujuan akhir ilmu data adalah memungkinkan pengambilan keputusan berdasarkan data, kita mungkin ingin menggunakan teknik <a href="http://github.com/microsoft/ml-for-beginners">Pembelajaran Mesin</a> untuk membangun model prediktif. Kita kemudian dapat menggunakannya untuk membuat prediksi dengan kumpulan data baru yang memiliki struktur serupa.
</dd>
</dl>

Tentu saja, bergantung pada data yang digunakan, beberapa langkah mungkin tidak diperlukan (misalnya, ketika kita sudah memiliki data dalam basis data atau tidak memerlukan pelatihan model), atau beberapa langkah mungkin diulang beberapa kali (seperti pemrosesan data).

## Digitalisasi dan Transformasi Digital

Dalam satu dekade terakhir, banyak bisnis mulai memahami pentingnya data dalam pengambilan keputusan bisnis. Untuk menerapkan prinsip ilmu data dalam menjalankan bisnis, pertama-tama kita perlu mengumpulkan data, yaitu mengubah proses bisnis menjadi bentuk digital. Ini dikenal sebagai **digitalisasi**.  Penerapan teknik ilmu data pada data ini untuk memandu keputusan dapat meningkatkan produktivitas secara signifikan (atau bahkan menyebabkan perubahan arah bisnis), yang disebut **transformasi digital**.

Mari kita lihat sebuah contoh. Misalkan kita memiliki kursus ilmu data (seperti kursus ini) yang kita sampaikan secara daring kepada siswa, dan kita ingin menggunakan ilmu data untuk meningkatkannya. Bagaimana caranya?

Kita dapat mulai dengan bertanya "Apa yang dapat didigitalisasi?" Cara paling sederhana adalah mengukur waktu yang dibutuhkan setiap siswa untuk menyelesaikan setiap modul, serta mengukur pengetahuan yang diperoleh dengan memberikan tes pilihan ganda di akhir setiap modul. Dengan menghitung rata-rata waktu penyelesaian seluruh siswa, kita dapat mengetahui modul mana yang paling menyulitkan siswa dan berupaya menyederhanakannya.

> Anda mungkin berpendapat bahwa pendekatan ini tidak ideal karena panjang modul dapat berbeda-beda. Mungkin lebih adil untuk membagi waktu dengan panjang modul (dalam jumlah karakter), lalu membandingkan nilai-nilai tersebut.

Saat mulai menganalisis hasil tes pilihan ganda, kita dapat mencoba menentukan konsep mana yang sulit dipahami siswa, lalu menggunakan informasi tersebut untuk meningkatkan konten. Untuk itu, kita perlu merancang tes sedemikian rupa sehingga setiap pertanyaan memetakan konsep atau bagian pengetahuan tertentu.

Kita juga dapat membandingkan pola penyelesaian di berbagai kondisi belajar, seperti jenis perangkat atau akses ke ruang belajar yang tenang, jika informasi tersebut dapat dikumpulkan secara tepat. Waktu penyelesaian saja tidak mengukur kemampuan: pengalaman sebelumnya, aksesibilitas, gangguan, dan konektivitas semuanya dapat memengaruhinya. Gabungkan pengukuran tersebut dengan masukan sukarela dari peserta didik sebelum mengubah kursus, alih-alih mengecualikan peserta didik berdasarkan usia atau kategori demografis lainnya.

## Tujuan pembelajaran dan prasyarat

Anda akan menjelaskan proses sains data, membedakan observasi dari kesimpulan yang beralasan, dan menelusuri contoh teks dari akuisisi hingga visualisasi. Statistik sebelumnya tidak diperlukan; Python dasar membantu untuk notebook opsional. Gunakan panduan [instalasi utama](../../INSTALLATION.md).

Sebelum mengumpulkan data, tentukan tujuan, izin, dan periode penyimpanan. Analisis yang bermanfaat mungkin cukup berhenti pada visualisasi yang jelas atau pengambilan keputusan; melatih model prediktif tidak selalu diperlukan.

## 🚀 Tantangan

### Penyiapan dan hasil yang diharapkan

Ikuti panduan [instalasi root](../../INSTALLATION.md) dan instal persyaratannya sebelum memilih kernel notebook Anda. Jalankan setiap notebook dari direktorinya sendiri. Akses Wikipedia langsung diperlukan secara default; notebook menjelaskan cara menyediakan artikel HTML yang disimpan dengan `WIKIPEDIA_HTML` saat offline. Artikel yang tidak tersedia berarti langkah pengambilan data terhambat, bukan analisis berhasil dengan hasil kosong.

Notebook ini menghasilkan teks artikel yang tidak kosong, skor kata kunci, diagram batang, dan awan kata di `outputs` (atau `COURSE_OUTPUT_DIR`). Notebook ini tidak pernah menimpa ilustrasi yang dilacak. Buku catatan [referensi](solution/notebook.ipynb) menganalisis Machine Learning; peringkat bergantung pada artikel yang diambil. Bandingkan setidaknya tiga frasa dan jelaskan mengapa skor kata kunci bukanlah kesimpulan ilmiah.

Dalam tantangan ini, kita akan mencoba menemukan konsep yang relevan dengan bidang Ilmu Data dengan menelaah teks. Kita akan mengambil artikel Wikipedia tentang Ilmu Data, mengunduh dan memproses teksnya, lalu membuat awan kata seperti ini:

![Awan Kata untuk Ilmu Data](../../../../translated_images/id/ds_wordcloud.664a7c07dca57de0.webp)

Kunjungi [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') untuk membaca kodenya. Kamu juga dapat menjalankan kode tersebut dan melihat cara kode ini melakukan semua transformasi data secara real-time. 

> Jika kamu tidak tahu cara menjalankan kode di Jupyter Notebook, lihat [artikel ini](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Kuis pascakuliahan](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Tugas

* **Tugas 1**: Ubah kode di atas untuk menemukan konsep terkait bidang **Big Data** dan **Machine Learning**
* **Tugas 2**: [Pikirkan Skenario Ilmu Data](assignment.md)

## Kredit

Pelajaran ini ditulis dengan ♥️ oleh [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->