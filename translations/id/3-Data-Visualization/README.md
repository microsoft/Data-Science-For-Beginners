# Visualisasi

![seekor lebah di bunga lavender](../../../translated_images/id/bee.0aa1d91132b12e3a.webp)
> Foto oleh <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> di <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Memvisualisasikan data adalah salah satu tugas terpenting seorang ilmuwan data. Gambar bernilai seribu kata, dan visualisasi dapat membantu Anda mengidentifikasi berbagai hal menarik dalam data, seperti lonjakan, pencilan, pengelompokan, kecenderungan, dan lainnya, yang dapat membantu Anda memahami kisah yang ingin disampaikan oleh data Anda.

Dalam lima pelajaran ini, Anda akan menjelajahi data yang bersumber dari alam dan membuat visualisasi yang menarik dan indah menggunakan berbagai teknik.

Siapkan [lingkungan Python bersama](../INSTALLATION.md) sebelum membuka notebook (pandas, NumPy, Matplotlib, Seaborn, dan PyWaffle). Jalankan setiap notebook dengan direktorinya sendiri sebagai direktori kerja: contoh di README pelajaran menggunakan `../../data`, sedangkan notebook referensi di `solution` menggunakan `../../../data`. Notebook awal yang hanya berisi judul sengaja membiarkan analisisnya untuk Anda. Untuk paket R, direktori kerja, dan pemeriksaan eksekusi, ikuti [panduan penyiapan R](R/README.md).

Jalankan pemeriksaan Python terarah dari direktori root repositori dengan `python -m unittest discover -s 3-Data-Visualization/tests -v`. Pemeriksaan tersebut menjalankan empat notebook referensi, notebook korelasi, serta blok kode pelajaran Python berbahasa Inggris, menyimpan plot hasil render di `artifacts`, dan memeriksa hasil numeriknya. Untuk latihan lebih lanjut tentang prediksi klasik, [Pembelajaran Mesin untuk Pemula](https://github.com/microsoft/ML-For-Beginners) dari Microsoft mengembangkan keterampilan eksplorasi data ini.

| Nomor Topik | Topik | Pelajaran Tertaut | Penulis |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Memvisualisasikan kuantitas | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Memvisualisasikan distribusi | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Memvisualisasikan proporsi | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Memvisualisasikan hubungan | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Membuat Visualisasi yang Bermakna | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Kredit

Pelajaran visualisasi ini ditulis dengan 🌸 oleh [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) dan [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Data Produksi Madu AS bersumber dari proyek Jessica Li di [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Data](https://usda.library.cornell.edu/concern/publications/rn301137d) tersebut berasal dari [Departemen Pertanian Amerika Serikat](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Data jamur Agaricus/Lepiota bersumber dari [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), direvisi oleh Hatteras Dunton. Data ini menggambarkan sampel hipotetis yang mencakup 23 spesies jamur berinsang, berdasarkan *The Audubon Society Field Guide to North American Mushrooms* (1981). Dataset aslinya disumbangkan ke UCI Machine Learning Repository pada 1987. Ini adalah latihan analisis, bukan panduan untuk mengidentifikasi jamur yang dapat dimakan.

🦆 Data Burung Minnesota berasal dari [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) yang diambil dari [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) oleh Hannah Collins.

Semua dataset ini dilisensikan sebagai [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->