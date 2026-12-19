# Visualisasi

![seekor lebah pada bunga lavender](../../../translated_images/ms/bee.0aa1d91132b12e3a.webp)
> Foto oleh <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> di <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Memvisualisasikan data ialah salah satu tugas paling penting bagi seorang saintis data. Imej bernilai seribu perkataan, dan visualisasi dapat membantu anda mengenal pasti pelbagai aspek menarik dalam data anda seperti lonjakan, pencilan, pengelompokan, kecenderungan dan banyak lagi, yang boleh membantu anda memahami kisah yang ingin disampaikan oleh data anda.

Dalam lima pelajaran ini, anda akan meneroka data yang diperoleh daripada alam semula jadi dan menghasilkan visualisasi yang menarik dan indah menggunakan pelbagai teknik.

Sediakan [persekitaran Python kongsi](../INSTALLATION.md) sebelum membuka buku nota (pandas, NumPy, Matplotlib, Seaborn dan PyWaffle). Jalankan setiap buku nota dengan direktorinya sendiri sebagai direktori kerja: contoh README pelajaran menggunakan `../../data`, manakala buku nota rujukan dalam `solution` menggunakan `../../../data`. Buku nota permulaan yang hanya mengandungi tajuk sengaja membiarkan analisis untuk anda lakukan. Untuk pakej R, direktori kerja dan semakan pelaksanaan, ikuti [panduan persediaan R](R/README.md).

Jalankan semakan Python yang disasarkan dari akar repositori dengan `python -m unittest discover -s 3-Data-Visualization/tests -v`. Semakan ini menjalankan empat buku nota rujukan, buku nota korelasi dan blok kod pelajaran Python dalam bahasa Inggeris, menyimpan plot yang dijana dalam `artifacts`, serta menyemak hasil berangka. Untuk latihan lanjut tentang ramalan klasik, [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) daripada Microsoft membina kemahiran penerokaan data ini.

| Nombor Topik | Topik | Pelajaran Berkaitan | Pengarang |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Memvisualisasikan kuantiti | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Memvisualisasikan taburan | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Memvisualisasikan perkadaran | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Memvisualisasikan hubungan | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Menghasilkan Visualisasi yang Bermakna | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Penghargaan

Pelajaran visualisasi ini ditulis dengan 🌸 oleh [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) dan [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Data tentang Pengeluaran Madu AS diperoleh daripada projek Jessica Li di [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Data](https://usda.library.cornell.edu/concern/publications/rn301137d) diperoleh daripada [Jabatan Pertanian Amerika Syarikat](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Data cendawan Agaricus/Lepiota diperoleh daripada [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), disemak oleh Hatteras Dunton. Data ini menerangkan sampel hipotesis yang mewakili 23 spesies cendawan berinsang, berdasarkan *The Audubon Society Field Guide to North American Mushrooms* (1981). Set data asal disumbangkan kepada UCI Machine Learning Repository pada tahun 1987. Ini ialah latihan analisis, bukannya panduan untuk mengenal pasti cendawan yang boleh dimakan.

🦆 Data tentang Burung Minnesota diperoleh daripada [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) yang dikikis daripada [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) oleh Hannah Collins.

Semua set data ini dilesenkan di bawah [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->