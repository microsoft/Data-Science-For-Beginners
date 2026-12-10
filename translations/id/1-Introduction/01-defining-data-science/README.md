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
Pertimbangan yang penting adalah <b>cara menyimpan</b> data, yaitu cara menyusunnya agar dapat diproses lebih cepat. Ada berbagai jenis basis data yang menyimpan data terstruktur dan tidak terstruktur, yang <a href="../../2-Working-With-Data/README.md">akan kita bahas dalam kursus ini</a>.
</dd>
<dt>Big Data</dt>
<dd>
Kita sering kali perlu menyimpan dan memproses data dalam jumlah sangat besar dengan struktur yang relatif sederhana. Ada pendekatan dan alat khusus untuk menyimpan data tersebut secara terdistribusi pada klaster komputer dan memprosesnya secara efisien.
</dd>
<dt>Pembelajaran Mesin</dt>
<dd>
Salah satu cara memahami data adalah dengan <b>membangun model</b> yang mampu memprediksi hasil yang diinginkan. Pengembangan model dari data disebut <b>pembelajaran mesin</b>. Anda dapat melihat kurikulum <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> kami untuk mempelajarinya lebih lanjut.
</dd>
<dt>Kecerdasan Buatan</dt>
<dd>
Kecerdasan buatan (AI) juga mengandalkan data dan melibatkan pembangunan model yang sangat kompleks untuk meniru proses berpikir manusia. Pembelajaran mesin adalah salah satu bidang AI. Metode AI sering kali memungkinkan kita mengubah data tidak terstruktur (misalnya bahasa alami) menjadi wawasan yang terstruktur.
</dd>
<dt>Visualisasi</dt>
<dd>
Data dalam jumlah besar sulit dipahami manusia, tetapi setelah membuat visualisasi yang berguna dari data tersebut, kita dapat lebih memahami data dan menarik kesimpulan. Oleh karena itu, penting untuk mengetahui berbagai cara memvisualisasikan informasi, yang akan kita bahas di <a href="../../3-Data-Visualization/README.md">Bagian 3</a> dari kursus ini. Bidang terkait juga mencakup <b>Infografik</b>, dan <b>Interaksi Manusia-Komputer</b> secara umum. 
</dd>
</dl>

## Jenis Data

Seperti yang telah disebutkan, data ada di mana-mana. Kita hanya perlu menangkapnya dengan cara yang tepat!  Kita perlu membedakan antara data **terstruktur** dan **tidak terstruktur** . Data terstruktur biasanya direpresentasikan dalam bentuk yang tertata dengan baik, sering kali sebagai satu atau beberapa tabel, sedangkan data tidak terstruktur hanyalah kumpulan file. Terkadang kita juga membahas data **semi-terstruktur** yang memiliki suatu struktur yang dapat sangat bervariasi.

| Terstruktur                                                                   | Semi-terstruktur                                                                                | Tidak terstruktur                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Daftar orang beserta nomor teleponnya                                      | Halaman Wikipedia dengan tautan                                                                     | Teks Encyclopedia Britannica        |
| Suhu di semua ruangan dalam gedung setiap menit selama 20 tahun terakhir | Kumpulan makalah ilmiah dalam format JSON beserta penulis, tanggal publikasi, dan abstraknya | Penyimpanan file bersama yang berisi dokumen perusahaan     |
| Data usia dan jenis kelamin semua orang yang memasuki gedung                  | Halaman Internet                                                                                 | Rekaman video mentah dari kamera pengawas |

## Di Mana Mendapatkan Data

Ada banyak sumber data dan mustahil untuk mencantumkan semuanya! Namun, mari kita sebutkan beberapa sumber umum tempat Anda dapat memperoleh data:

* **Terstruktur**
  - **Internet of Things** (IoT), termasuk data dari berbagai sensor seperti sensor suhu atau tekanan, menyediakan banyak data yang berguna. Misalnya, jika sebuah gedung perkantoran dilengkapi dengan sensor IoT, kita dapat mengontrol pemanas dan pencahayaan secara otomatis untuk meminimalkan biaya. 
  - **Survei** yang kita minta pengguna isi setelah melakukan pembelian atau mengunjungi situs web.
  - **Analisis perilaku** dapat, misalnya, membantu kita memahami seberapa jauh pengguna menjelajahi situs dan apa alasan umum mereka meninggalkan situs tersebut.
* **Tidak terstruktur**
  - **Teks** dapat menjadi sumber wawasan yang kaya, seperti **skor sentimen**, secara keseluruhan, atau untuk mengekstrak kata kunci dan makna semantik.
  - **Gambar** atau **Video**. Video dari kamera pengawas dapat digunakan untuk memperkirakan kondisi lalu lintas di jalan dan memberi tahu orang tentang potensi kemacetan.
  - Server web **Log** dapat digunakan untuk memahami halaman mana di situs kita yang paling sering dikunjungi dan berapa lama kunjungan berlangsung.
* Semi-terstruktur
  - **Jejaring Sosial** dalam bentuk graf dapat menjadi sumber data yang sangat baik tentang kepribadian pengguna dan potensi efektivitas penyebaran informasi.
  - Ketika kita memiliki sekumpulan foto dari sebuah pesta, kita dapat mencoba mengekstrak data **Dinamika Kelompok** dengan membangun graf orang-orang yang berfoto bersama.

Dengan mengetahui berbagai kemungkinan sumber data, Anda dapat memikirkan berbagai skenario penerapan teknik ilmu data untuk lebih memahami situasi dan meningkatkan proses bisnis. 

## Apa yang Dapat Anda Lakukan dengan Data

Dalam Ilmu Data, kita berfokus pada tahapan perjalanan data berikut:

<dl>
<dt>1) Akuisisi Data</dt>
<dd>
Langkah pertama adalah mengumpulkan data. Dalam banyak kasus, proses ini dapat berlangsung sederhana, seperti data yang masuk ke basis data dari aplikasi web, tetapi terkadang kita perlu menggunakan teknik khusus. Misalnya, data dari sensor IoT dapat berjumlah sangat besar, sehingga sebaiknya menggunakan titik akhir penyangga seperti IoT Hub untuk mengumpulkan semua data sebelum diproses lebih lanjut.
</dd>
<dt>2) Penyimpanan Data</dt>
<dd>
Menyimpan data dapat menjadi tantangan, terutama jika kita membahas big data. Saat memutuskan cara menyimpan data, sebaiknya kita mengantisipasi cara melakukan kueri terhadap data tersebut di masa depan. Ada beberapa cara untuk menyimpan data:
<ul>
<li>Basis data relasional menyimpan kumpulan tabel dan menggunakan bahasa khusus yang disebut SQL untuk melakukan kueri terhadapnya. Biasanya, tabel disusun dalam berbagai kelompok yang disebut skema. Dalam banyak kasus, kita perlu mengubah data dari bentuk aslinya agar sesuai dengan skema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Basis data NoSQL</a> seperti <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, tidak memberlakukan skema pada data dan memungkinkan penyimpanan data yang lebih kompleks, misalnya dokumen JSON hierarkis atau graf. Namun, basis data NoSQL tidak memiliki kemampuan kueri selengkap SQL dan tidak dapat menegakkan integritas referensial, yaitu aturan tentang struktur data dalam tabel dan hubungan antar tabel.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> digunakan untuk menyimpan kumpulan data besar dalam bentuk mentah dan tidak terstruktur. Data lake sering digunakan untuk big data, ketika semua data tidak dapat dimuat dalam satu mesin dan harus disimpan serta diproses oleh klaster server. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> adalah format data yang sering digunakan bersama big data.</li> 
</ul>
</dd>
<dt>3) Pemrosesan Data</dt>
<dd>
Ini adalah bagian paling menarik dari perjalanan data, yang melibatkan pengubahan data dari bentuk aslinya menjadi bentuk yang dapat digunakan untuk visualisasi/pelatihan model. Saat menangani data tidak terstruktur seperti teks atau gambar, kita mungkin perlu menggunakan teknik AI untuk mengekstrak <b>fitur</b> dari data, sehingga mengubahnya menjadi bentuk terstruktur.
</dd>
<dt>4) Visualisasi / Wawasan Manusia</dt>
<dd>
Sering kali, untuk memahami data, kita perlu memvisualisasikannya. Dengan memiliki berbagai teknik visualisasi, kita dapat menemukan tampilan yang tepat untuk memperoleh wawasan. Ilmuwan data sering kali perlu "bermain dengan data", memvisualisasikannya berkali-kali dan mencari hubungan. Kita juga dapat menggunakan teknik statistik untuk menguji hipotesis atau membuktikan korelasi antara bagian-bagian data yang berbeda.   
</dd>
<dt>5) Melatih model prediktif</dt>
<dd>
Karena tujuan akhir ilmu data adalah untuk dapat membuat keputusan berdasarkan data, kita dapat menggunakan teknik <a href="http://github.com/microsoft/ml-for-beginners">Pembelajaran Mesin</a> untuk membangun model prediktif. Kita kemudian dapat menggunakannya untuk membuat prediksi menggunakan kumpulan data baru dengan struktur yang serupa.
</dd>
</dl>

Tentu saja, bergantung pada data yang digunakan, beberapa langkah mungkin tidak diperlukan (misalnya, ketika kita sudah memiliki data dalam basis data atau tidak memerlukan pelatihan model), atau beberapa langkah mungkin diulang beberapa kali (seperti pemrosesan data).

## Digitalisasi dan Transformasi Digital

Dalam satu dekade terakhir, banyak bisnis mulai memahami pentingnya data dalam pengambilan keputusan bisnis. Untuk menerapkan prinsip ilmu data dalam menjalankan bisnis, pertama-tama kita perlu mengumpulkan data, yaitu mengubah proses bisnis menjadi bentuk digital. Ini dikenal sebagai **digitalisasi**.  Penerapan teknik ilmu data pada data ini untuk memandu keputusan dapat meningkatkan produktivitas secara signifikan (atau bahkan menyebabkan perubahan arah bisnis), yang disebut **transformasi digital**.

Mari kita lihat sebuah contoh. Misalkan kita memiliki kursus ilmu data (seperti kursus ini) yang kita sampaikan secara daring kepada siswa, dan kita ingin menggunakan ilmu data untuk meningkatkannya. Bagaimana caranya?

Kita dapat mulai dengan bertanya "Apa yang dapat didigitalisasi?" Cara paling sederhana adalah mengukur waktu yang dibutuhkan setiap siswa untuk menyelesaikan setiap modul, serta mengukur pengetahuan yang diperoleh dengan memberikan tes pilihan ganda di akhir setiap modul. Dengan menghitung rata-rata waktu penyelesaian seluruh siswa, kita dapat mengetahui modul mana yang paling menyulitkan siswa dan berupaya menyederhanakannya.

> Anda mungkin berpendapat bahwa pendekatan ini tidak ideal karena panjang modul dapat berbeda-beda. Mungkin lebih adil untuk membagi waktu dengan panjang modul (dalam jumlah karakter), lalu membandingkan nilai-nilai tersebut.

Saat mulai menganalisis hasil tes pilihan ganda, kita dapat mencoba menentukan konsep mana yang sulit dipahami siswa, lalu menggunakan informasi tersebut untuk meningkatkan konten. Untuk itu, kita perlu merancang tes sedemikian rupa sehingga setiap pertanyaan memetakan konsep atau bagian pengetahuan tertentu.

Jika ingin membuat analisis yang lebih rumit lagi, kita dapat memplot waktu yang dibutuhkan untuk setiap modul berdasarkan kategori usia siswa. Kita mungkin menemukan bahwa untuk beberapa kategori usia, waktu yang dibutuhkan untuk menyelesaikan modul terlalu lama, atau siswa berhenti sebelum menyelesaikannya. Ini dapat membantu kita memberikan rekomendasi usia untuk modul tersebut dan meminimalkan ketidakpuasan orang akibat ekspektasi yang keliru.

## 🚀 Tantangan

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