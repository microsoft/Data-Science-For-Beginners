# Membuat Visualisasi yang Bermakna

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/id/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualisasi yang Bermakna - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

> "Jika Anda menyiksa data cukup lama, data itu akan mengakui apa saja" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Salah satu keterampilan dasar seorang ilmuwan data adalah kemampuan membuat visualisasi data yang bermakna dan membantu menjawab pertanyaan yang mungkin Anda miliki. Sebelum memvisualisasikan data, Anda perlu memastikan bahwa data tersebut sudah dibersihkan dan disiapkan, seperti yang telah Anda lakukan pada pelajaran sebelumnya. Setelah itu, Anda dapat mulai menentukan cara terbaik untuk menyajikan data.

Dalam pelajaran ini, Anda akan meninjau:

1. Cara memilih jenis bagan yang tepat
2. Cara menghindari bagan yang menyesatkan
3. Cara menggunakan warna
4. Cara menata bagan agar mudah dibaca
5. Kapan animasi atau 3D membantu, dan kapan hal itu mengaburkan data
6. Cara membuat visualisasi kreatif

## [Kuis Sebelum Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pilih jenis bagan yang tepat

Pada pelajaran sebelumnya, Anda menggunakan ggplot2 dan base R untuk membuat bagan. Pilih [jenis bagan yang tepat](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) untuk pertanyaan yang Anda ajukan dengan menggunakan tabel ini:

| Anda perlu:               | Sebaiknya gunakan:                 |
| -------------------------- | ------------------------------- |
| Menampilkan tren data dari waktu ke waktu | Garis                            |
| Membandingkan kategori         | Batang dengan garis dasar nol        |
| Membandingkan total dan bagian   | Batang, Batang Bertumpuk                |
| Menampilkan hubungan         | Sebar; gunakan facet untuk membandingkan kelompok |
| Menampilkan distribusi         | Histogram, Kotak, Biola          |
| Menampilkan proporsi           | Batang; Pai, Donat, atau Wafel untuk beberapa bagian dari satu keseluruhan |

> ✅ Ubah teks numerik menjadi angka sebelum membuat plot, lalu periksa satuan dan nilai yang hilang. Gunakan garis hanya jika menghubungkan pengamatan memiliki makna, misalnya urutan waktu; nama kategori tidak otomatis membentuk skala kontinu.

## Hindari penyesatan

Meskipun seorang ilmuwan data berhati-hati memilih bagan yang tepat untuk data yang tepat, ada banyak cara untuk menampilkan data demi membuktikan suatu pendapat, sering kali dengan mengorbankan keutuhan data itu sendiri. Ada banyak contoh bagan dan infografik yang menyesatkan!

[![How Charts Lie karya Alberto Cairo](../../../../../translated_images/id/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik gambar di atas untuk menonton presentasi konferensi tentang bagan yang menyesatkan

Bagan ini membalik sumbu X untuk menunjukkan kebalikan dari kenyataan berdasarkan tanggal:

![bagan buruk 1](../../../../../translated_images/id/bad-chart-1.596bc93425a8ac30.webp)

[Bagan ini](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) bahkan lebih menyesatkan, karena mata tertarik ke kanan dan menyimpulkan bahwa kasus COVID di berbagai daerah menurun seiring waktu. Padahal, jika Anda mencermati tanggalnya, Anda akan menemukan bahwa tanggal-tanggal tersebut telah diubah urutannya sehingga menghasilkan tren menurun yang menyesatkan itu.

![bagan buruk 2](../../../../../translated_images/id/bad-chart-2.62edf4d2f30f4e51.webp)

Contoh ini menggunakan warna dan sumbu vertikal yang dibalik: jumlah kematian yang lebih besar tampak lebih rendah di halaman. Hal itu dapat membuat kenaikan terlihat seperti penurunan. Waktu pemberlakuan suatu undang-undang pada bagan tidak dengan sendirinya membuktikan bahwa undang-undang tersebut menyebabkan perubahan:

![bagan buruk 3](../../../../../translated_images/id/bad-chart-3.e201e2e915a230bc.webp)

Bagan aneh ini menunjukkan bagaimana proporsi dapat dimanipulasi, dengan hasil yang menggelikan:

![bagan buruk 4](../../../../../translated_images/id/bad-chart-4.8872b2b881ffa96c.webp)

Sebuah **korelasi semu** adalah hubungan statistik yang tampak ada, tetapi tidak membuktikan adanya hubungan sebab-akibat yang bermakna. [Spurious Correlations](https://tylervigen.com/spurious-correlations) menunjukkan hal ini melalui deret waktu yang tidak berkaitan, seperti tingkat perceraian dan konsumsi margarin. Sebuah grup Reddit juga mengumpulkan [bagan yang menyesatkan atau membingungkan](https://www.reddit.com/r/dataisugly/top/?t=all).

Penting untuk memahami betapa mudahnya mata tertipu oleh bagan yang menyesatkan. Meskipun niat ilmuwan data itu baik, pilihan jenis bagan yang buruk, seperti bagan pai yang menampilkan terlalu banyak kategori, dapat menyesatkan.

## Warna

Pada bagan 'kekerasan bersenjata di Florida' di atas, Anda telah melihat bagaimana warna dapat memberikan lapisan makna tambahan pada bagan, terutama bagan yang tidak dibuat menggunakan pustaka seperti ggplot2 dan RColorBrewer, yang dilengkapi beragam pustaka dan palet warna yang telah diuji. Jika Anda membuat bagan secara manual, pelajari sedikit tentang [teori warna](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Jangan hanya mengandalkan warna. Tambahkan label langsung, bentuk penanda atau gaya garis yang mudah dibedakan, kontras yang memadai, serta ringkasan teks atau tabel data. Tooltip sebaiknya melengkapi, bukan menggantikan, informasi yang tersedia tanpa perlu mengarahkan kursor.

Makna warna berbeda-beda menurut budaya dan konteks; merah tidak selalu berarti bahaya, begitu pula hijau tidak selalu berarti keberhasilan. Jelaskan pemetaannya dengan label alih-alih mengharapkan pembaca menyimpulkannya sendiri.

Pilih palet sesuai jenis variabel yang Anda miliki:

| Variabel | Palet | Contoh |
| --- | --- | --- |
| Kategori tak berurutan | Warna berbeda tanpa menyiratkan peringkat | Spesies burung |
| Nilai numerik berurutan | Berurutan: gradasi jelas dari terang ke gelap | Produksi dari rendah ke tinggi |
| Nilai di sekitar titik tengah yang bermakna | Divergen: dua arah menjauhi titik tengah netral | Perubahan di bawah atau di atas nol |

## Menata bagan agar mudah dibaca

Bagan tidak bermakna jika tidak dapat dibaca. Pilih ukuran yang membuat label tetap mudah dibaca. Jika variabel kategoris memiliki banyak label panjang, seperti nama negara bagian, gunakan batang horizontal atau bagi bagan menjadi beberapa panel yang lebih kecil.

Beri label pada sumbu, sertakan legenda jika perlu, dan sediakan tooltip agar data lebih mudah dipahami.

Jika labelnya panjang, coba bungkus teksnya sebelum memutarnya. Paket opsional [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) dapat membuat plot data tiga dimensi, tetapi perspektif dapat menyembunyikan titik dan mendistorsi perbandingan. Utamakan tampilan dua dimensi atau panel-panel kecil, kecuali dimensi ketiga memang menjawab pertanyaan Anda. Pelajaran ini tidak mengharuskan Anda memasang plot3D.

![plot 3D](../../../../../translated_images/id/3d.db1734c151eee87d.webp)

## Tampilan bagan animasi dan 3D

Animasi dapat membantu pembaca mengikuti perubahan, tetapi juga dapat mengalihkan perhatian atau membuat perbandingan lebih sulit diingat. Sediakan kontrol jeda, hormati preferensi untuk mengurangi gerakan, dan berikan ringkasan statis saat merancang bagan animasi.

Contoh historisnya adalah proyek Guardian *Bussed Out*, yang memadukan peta dan bagan interaktif dengan artikel gulir untuk menyelidiki program yang memindahkan orang-orang yang mengalami tunawisma ke berbagai wilayah di Amerika Serikat. Anggap ini sebagai contoh penceritaan, bukan panduan penyiapan pustaka terkini.

![pemindahan dengan bus](../../../../../translated_images/id/busing.8157cf1bc89a3f65.webp)

> "Bussed Out: How America Moves its Homeless" dari [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisasi oleh Nadieh Bremer & Shirley Wu

Pelajaran ini tidak cukup mendalam untuk mengajarkan pustaka visualisasi canggih tersebut, tetapi cobalah D3 dalam aplikasi Vue.js menggunakan pustaka untuk menampilkan visualisasi buku "Dangerous Liaisons" sebagai jejaring sosial animasi.

> *Les Liaisons Dangereuses* (1782), karya Choderlos de Laclos, adalah sebuah **novel epistoler**: yaitu cerita yang disampaikan melalui surat. Tokohnya mencakup Vicomte de Valmont dan Marquise de Merteuil. Memetakan pengirim dan penerima memungkinkan Anda menjelajahi siapa berkomunikasi dengan siapa tanpa menganggap graf tersebut sebagai gambaran lengkap cerita.

Anda akan menyelesaikan aplikasi web menggunakan [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, dan build kompatibilitas Vue. Sebuah **simpul** mewakili seorang tokoh; sebuah **tautan**, atau sisi, mewakili sebuah surat. Simulasi gaya menggerakkan simpul untuk menghasilkan tata letak yang mudah dibaca. Menyeret simpul mengubah posisinya, bukan data korespondensi yang mendasarinya. Jarak merupakan pilihan tata letak, bukan ukuran persahabatan atau kepentingan.

Komponen graf lama tetap digunakan untuk latihan ini, bukan disajikan sebagai implementasi asli Vue 3. Gunakan dependensi proyek yang sudah disertakan, alih-alih menggantinya dengan versi dari tutorial eksternal. Tampilan animasi ini tidak menyediakan alternatif aksesibel yang lengkap: sertakan tabel pengirim–penerima dan ringkasan teks saat mengadaptasinya untuk orang lain.

![liaisons](../../../../../translated_images/id/liaisons.90ce7360bcf84765.webp)

## Proyek: Buat bagan untuk menampilkan jejaring menggunakan D3.js

> Jalur R ini menggunakan [starter](../../13-meaningful-visualizations/starter/README.md) dan [solusi](../../13-meaningful-visualizations/solution/README.md) yang sama dengan jalur Python; tidak ada aplikasi web lokal terpisah.

1. Ikuti petunjuk di README starter bersama yang ditautkan di atas. Pastikan Anda memiliki npm dan versi Node.js yang didukung sebelum memasang dependensi proyek.

2. Buka `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Di dalamnya `assets` terdapat folder berisi surat-surat bernomor dengan anotasi 'kepada' dan 'dari'.

3. Lengkapi `createLinks()` di `components/Nodes.vue` dengan menggunakan pencarian di bawah ini. Nama harus sama persis; kedua dataset secara konsisten menggunakan `Cécile Volanges` (termasuk surat 1, yang ejaan aslinya adalah `Cécile de Volanges`).

Buat pencarian dari nama tokoh ke ID simpul, lalu buat satu entri dalam larik `links` untuk setiap surat. Tolak nama yang tidak dikenali, alih-alih diam-diam menghubungkan surat ke tokoh yang salah:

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

Periksa keanggotaan dengan `Map.has`: ID simpul `0` yang valid, tetapi nama yang tidak dikenal harus menyebabkan kegagalan, bukan menggunakan ulang titik akhir surat sebelumnya. Membangun ulang akan mengganti larik, bukan menggandakan sisi. Lihat [pelajaran bersama](../../13-meaningful-visualizations/README.md) untuk perintah regresi graf dan jumlah yang diharapkan: 176 tautan di antara 15 simpul.

Jalankan `npm run serve` dari direktori starter bersama dan periksa grafnya. Bandingkan beberapa tautan dengan catatan surat sebelum menafsirkan jejaring tersebut.

## 🚀 Tantangan

Jelajahi internet untuk menemukan visualisasi yang menyesatkan. Bagaimana penulis menipu pengguna, dan apakah itu disengaja? Cobalah memperbaiki visualisasi tersebut agar tampil sebagaimana mestinya.

## [Kuis Setelah Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Tinjauan & Belajar Mandiri

Berikut beberapa artikel untuk dibaca tentang visualisasi data yang menyesatkan:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Jelajahi visualisasi aset dan artefak bersejarah berikut:

https://handbook.pubpub.org/

Baca artikel ini tentang bagaimana animasi dapat menyempurnakan visualisasi Anda:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tugas

[Buat visualisasi khusus Anda sendiri](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->