# Membuat Visualisasi yang Bermakna

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualisasi yang Bermakna - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

> "Jika Anda menyiksa data cukup lama, data itu akan mengakui apa pun" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Salah satu keterampilan dasar seorang ilmuwan data adalah kemampuan membuat visualisasi data yang bermakna untuk membantu menjawab pertanyaan yang mungkin Anda miliki. Sebelum memvisualisasikan data, Anda perlu memastikan bahwa data tersebut telah dibersihkan dan disiapkan, seperti yang telah Anda lakukan pada pelajaran sebelumnya. Setelah itu, Anda dapat mulai menentukan cara terbaik untuk menyajikan data.

Dalam pelajaran ini, Anda akan mempelajari kembali:

1. Cara memilih jenis grafik yang tepat
2. Cara menghindari grafik yang menyesatkan
3. Cara menggunakan warna
4. Cara menata grafik agar mudah dibaca
5. Kapan animasi atau 3D membantu, dan kapan justru mengaburkan data
6. Cara membuat visualisasi yang kreatif

## [Kuis Sebelum Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pilih jenis grafik yang tepat

Dalam pelajaran sebelumnya, Anda telah bereksperimen membuat berbagai visualisasi data yang menarik menggunakan Matplotlib dan Seaborn untuk membuat grafik. Secara umum, Anda dapat memilih [jenis grafik yang tepat](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) untuk pertanyaan yang Anda ajukan dengan menggunakan tabel ini:

| Yang ingin Anda lakukan:               | Sebaiknya gunakan:                 |
| -------------------------- | ------------------------------- |
| Menampilkan tren data dari waktu ke waktu | Garis                            |
| Membandingkan kategori         | Batang dengan garis dasar nol        |
| Membandingkan total dan bagian-bagiannya   | Batang, Batang Bertumpuk                |
| Menampilkan hubungan         | Sebar; gunakan facet untuk membandingkan kelompok |
| Menampilkan distribusi         | Histogram, Kotak, Biola          |
| Menampilkan proporsi           | Batang; Pie, Donat, atau Wafel untuk beberapa bagian dari satu keseluruhan |

> ✅ Ubah teks numerik menjadi angka sebelum membuat plot, lalu periksa satuan dan nilai yang hilang. Gunakan garis hanya jika menghubungkan observasi memiliki makna, seperti pada urutan waktu; nama kategori tidak otomatis membentuk skala kontinu.

## Hindari penyesatan

Sekalipun seorang ilmuwan data berhati-hati dalam memilih grafik yang tepat untuk data yang tepat, ada banyak cara untuk menampilkan data demi membuktikan suatu pendapat, sering kali dengan mengorbankan keutuhan data itu sendiri. Ada banyak contoh grafik dan infografik yang menyesatkan!

[![How Charts Lie karya Alberto Cairo](../../../../translated_images/id/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik gambar di atas untuk menonton ceramah konferensi tentang grafik yang menyesatkan

Grafik ini membalik sumbu X untuk menunjukkan kebalikan dari kenyataan berdasarkan tanggal:

![grafik buruk 1](../../../../translated_images/id/bad-chart-1.93130f495b748bed.webp)

[Grafik ini](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) bahkan lebih menyesatkan karena mata tertarik ke kanan dan menyimpulkan bahwa, seiring waktu, kasus COVID menurun di berbagai daerah. Padahal, jika Anda memperhatikan tanggalnya, tanggal-tanggal itu telah diatur ulang untuk menghasilkan tren penurunan yang menyesatkan tersebut.

![grafik buruk 2](../../../../translated_images/id/bad-chart-2.c20e36dd4e6f617c.webp)

Contoh ini menggunakan warna dan sumbu vertikal terbalik: jumlah kematian yang lebih besar tampak lebih rendah pada halaman. Hal ini dapat membuat kenaikan terlihat seperti penurunan. Waktu penerapan suatu undang-undang pada grafik tidak dengan sendirinya membuktikan bahwa undang-undang tersebut menyebabkan perubahan:

![grafik buruk 3](../../../../translated_images/id/bad-chart-3.6865d0afac4108d7.webp)

Grafik aneh ini menunjukkan bagaimana proporsi dapat dimanipulasi hingga menghasilkan efek yang menggelikan:

![grafik buruk 4](../../../../translated_images/id/bad-chart-4.68cfdf4011b45447.webp)

Sebuah **korelasi semu** adalah hubungan statistik yang tampak nyata, tetapi tidak membuktikan adanya hubungan sebab-akibat yang bermakna. [Spurious Correlations](https://tylervigen.com/spurious-correlations) menunjukkan hal ini dengan deret waktu yang tidak berkaitan, seperti tingkat perceraian dan konsumsi margarin. Sebuah grup Reddit juga mengumpulkan [grafik yang menyesatkan atau membingungkan](https://www.reddit.com/r/dataisugly/top/?t=all).

Penting untuk memahami betapa mudahnya mata tertipu oleh grafik yang menyesatkan. Sekalipun niat ilmuwan datanya baik, memilih jenis grafik yang buruk, seperti diagram lingkaran yang menampilkan terlalu banyak kategori, dapat menyesatkan.

## Warna

Pada grafik 'kekerasan senjata di Florida' di atas, Anda melihat bagaimana warna dapat memberikan lapisan makna tambahan pada grafik, terutama grafik yang tidak dibuat dengan pustaka seperti Matplotlib dan Seaborn, yang dilengkapi berbagai pustaka dan palet warna yang telah diperiksa. Jika Anda membuat grafik secara manual, pelajari sedikit tentang [teori warna](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Jangan hanya mengandalkan warna. Tambahkan label langsung, bentuk penanda atau gaya garis yang mudah dibedakan, kontras yang memadai, serta ringkasan teks atau tabel data. Tooltip sebaiknya melengkapi, bukan menggantikan, informasi yang tersedia tanpa mengarahkan kursor.

Makna warna berbeda-beda menurut budaya dan konteks; merah tidak selalu berarti bahaya, dan hijau tidak selalu berarti keberhasilan. Jelaskan pemetaan warna dengan label, alih-alih mengharapkan pembaca menebaknya.

Pilih palet sesuai jenis variabel yang Anda miliki:

| Variabel | Palet | Contoh |
| --- | --- | --- |
| Kategori tak berurutan | Warna berbeda tanpa urutan tersirat | Spesies burung |
| Nilai numerik berurutan | Berurutan: gradasi jelas dari terang ke gelap | Produksi dari rendah ke tinggi |
| Nilai di sekitar titik tengah yang bermakna | Divergen: dua arah yang menjauh dari titik tengah netral | Perubahan di bawah atau di atas nol |

## Menata grafik agar mudah dibaca

Grafik tidak bermakna jika tidak dapat dibaca. Pilih ukuran yang membuat label mudah dibaca. Jika variabel kategoris memiliki banyak label panjang, seperti nama negara bagian, gunakan diagram batang horizontal atau bagi grafik menjadi beberapa panel yang lebih kecil.

Beri label pada sumbu, sertakan legenda jika perlu, dan sediakan tooltip agar data lebih mudah dipahami.

Jika labelnya panjang, coba bungkus teksnya sebelum memutarnya. [Perangkat 3D Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) dapat memplot data tiga dimensi, tetapi perspektif dapat menyembunyikan titik dan mendistorsi perbandingan. Utamakan tampilan dua dimensi atau panel-panel kecil, kecuali dimensi ketiga diperlukan untuk menjawab pertanyaan Anda.

![plot 3d](../../../../translated_images/id/3d.0cec12bcc60f0ce7.webp)

## Tampilan grafik animasi dan 3D

Animasi dapat membantu pembaca mengikuti suatu perubahan, tetapi juga dapat mengalihkan perhatian atau membuat perbandingan lebih sulit diingat. Sediakan kontrol jeda, hormati preferensi gerakan yang dikurangi, dan berikan ringkasan statis saat merancang grafik animasi.

Contoh bersejarahnya adalah *Bussed Out*, milik Guardian, yang memadukan peta dan grafik interaktif dengan artikel yang dapat digulir untuk menyelidiki program pemindahan orang-orang yang mengalami tunawisma ke berbagai tempat di seluruh Amerika Serikat. Anggap ini sebagai contoh penceritaan, bukan panduan penyiapan pustaka terkini.

![pemindahan dengan bus](../../../../translated_images/id/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: How America Moves its Homeless" dari [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisasi oleh Nadieh Bremer & Shirley Wu

Meskipun cakupan pelajaran ini tidak cukup untuk mengajarkan pustaka visualisasi yang canggih tersebut secara mendalam, cobalah D3 dalam aplikasi Vue.js menggunakan pustaka untuk menampilkan visualisasi buku "Dangerous Liaisons" sebagai jejaring sosial animasi.

> *Les Liaisons Dangereuses* (1782), karya Choderlos de Laclos, adalah sebuah **novel epistoler**: cerita yang disampaikan melalui surat. Tokohnya mencakup Vicomte de Valmont dan Marquise de Merteuil. Memetakan pengirim dan penerima memungkinkan Anda menjelajahi siapa berkomunikasi dengan siapa tanpa menganggap grafik tersebut sebagai gambaran lengkap cerita.

Anda akan menyelesaikan aplikasi web menggunakan [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, dan build kompatibilitas Vue. Sebuah **simpul** merepresentasikan tokoh; sebuah **tautan**, atau sisi, merepresentasikan sebuah surat. Simulasi gaya menggerakkan simpul untuk menghasilkan tata letak yang mudah dibaca. Menyeret simpul mengubah posisinya, bukan data korespondensi yang mendasarinya. Jarak merupakan pilihan tata letak, bukan ukuran persahabatan atau kepentingan.

Komponen grafik lama tetap digunakan untuk latihan ini, bukan disajikan sebagai implementasi Vue 3 native. Gunakan dependensi proyek yang sudah disertakan, alih-alih menggantinya dengan versi dari tutorial eksternal. Tampilan animasi tidak menyediakan alternatif aksesibel yang lengkap: sertakan tabel pengirim–penerima dan ringkasan teks saat mengadaptasinya untuk orang lain.

![liaisons](../../../../translated_images/id/liaisons.7b440b28f6d07ea4.webp)

## Proyek: Membuat grafik untuk menampilkan jejaring menggunakan D3.js

> Folder pelajaran ini menyertakan sebuah `solution` folder tempat Anda dapat menemukan proyek yang sudah selesai sebagai referensi.

1. Ikuti petunjuk dalam file README.md di direktori root folder starter. Pastikan NPM dan Node.js sudah tersedia di komputer Anda sebelum memasang dependensi proyek.

2. Buka `starter/src` folder tersebut. Anda akan menemukan sebuah `assets` folder berisi file .json dengan semua surat dari novel, yang diberi nomor serta anotasi 'to' dan 'from'.

3. Lengkapi kode di `components/Nodes.vue` untuk mengaktifkan visualisasi. Cari metode bernama `createLinks()` dan tambahkan kode berikut.

Buat pemetaan dari nama setiap tokoh ke ID simpulnya, lalu buat satu tautan untuk setiap surat. Nama harus sama persis: set data secara konsisten menggunakan `Cécile Volanges`, termasuk surat 1 (yang ejaan sumbernya adalah `Cécile de Volanges`). Periksa kedua titik ujung sebelum membuat sisi; jangan pernah mengganti nama yang tidak dikenal dengan simpul nol atau menggunakan kembali titik ujung surat sebelumnya.

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

`Map.has` membedakan nama yang tidak dikenal dari ID yang valid `0`. Mengganti `this.links` juga mencegah sisi duplikat jika Anda membangun ulang grafik. Solusi referensi memisahkan algoritma ini ke dalam `src/graph.mjs` agar dapat diuji tanpa peramban. Jalankan perintah ini dari direktori pelajaran: `node --test tests/graph.test.mjs`: kedua set data harus menghasilkan 176 tautan yang teridentifikasi dengan benar untuk 15 tokoh. Surat berulang antara tokoh yang sama tetap menjadi sisi terpisah.

Untuk materi pengantar opsional tentang array JavaScript dan peristiwa peramban, lihat [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Materi ini melengkapi, bukan menggantikan, latihan visualisasi.

Jalankan `npm run serve` dari direktori starter dan periksa grafiknya. Bandingkan beberapa tautan dengan catatan surat sebelum menafsirkan jejaring tersebut.

## 🚀 Tantangan

Jelajahi internet untuk menemukan visualisasi yang menyesatkan. Bagaimana penulis mengelabui pengguna, dan apakah hal itu disengaja? Cobalah memperbaiki visualisasi tersebut agar tampil sebagaimana mestinya.

## [Kuis Setelah Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Tinjauan & Belajar Mandiri

Berikut beberapa artikel untuk dibaca tentang visualisasi data yang menyesatkan:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Jelajahi visualisasi aset dan artefak bersejarah berikut:

https://handbook.pubpub.org/

Baca artikel ini tentang bagaimana animasi dapat meningkatkan kualitas visualisasi Anda:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tugas

[Buat visualisasi kustom Anda sendiri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->