# Memvisualisasikan Hubungan: Semua tentang Madu 🍯

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/id/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Memvisualisasikan Hubungan - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Melanjutkan contoh-contoh kita yang berfokus pada alam, jelajahi hubungan antara produksi madu, jumlah koloni, hasil, dan harga menggunakan kumpulan data yang berasal dari [Departemen Pertanian Amerika Serikat](https://www.nass.usda.gov/About_NASS/index.php). Baris-barisnya menggambarkan negara bagian dan tahun, bukan varietas madu.

Kumpulan data ini berisi 626 pengamatan/negara bagian pelapor-tahun dari 1998–2012. Kolom-kolomnya mencatat jumlah koloni, hasil per koloni, total produksi, stok, harga per pon, dan nilai produksi. Tidak semua negara bagian tercakup di setiap tahun.

Anda dapat menanyakan bagaimana produksi dan harga bervariasi di suatu negara bagian, atau membandingkan hasil per koloni antarnegara bagian. Periode ini beririsan dengan laporan tentang [gangguan keruntuhan koloni](https://npic.orst.edu/envir/ccd.html), tetapi kumpulan data ini tidak memuat pengukuran langsung gangguan tersebut, penyakit, atau kesehatan lebah secara individual.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Gunakan `geom_point()` dan `geom_line()` milik ggplot2 untuk menjelajahi [hubungan statistik](https://ggplot2.tidyverse.org/). Mulailah dengan pengamatan individual, lalu rangkum secara eksplisit nilai-nilai yang diperlukan untuk membuat garis tahunan.

## Diagram pencar

Gunakan diagram pencar untuk menunjukkan perubahan harga madu dari tahun ke tahun di setiap negara bagian. Dengan menggunakan `ggplot` dan `geom_point`ggplot2 mengelompokkan data negara bagian dan menampilkan titik data untuk data kategoris maupun numerik. 

Mari mulai dengan mengimpor data:

Mulai R di direktori pelajaran ini dengan `ggplot2` yang sudah terpasang; lihat [panduan penyiapan dan validasi R](../README.md). Sebanyak 626 pengamatan mencakup 44 negara bagian pelapor pada 1998–2012, dengan cakupan yang bervariasi tiap tahun. Produksi diukur dalam pon, hasil dalam pon per koloni, dan harga dalam USD nominal per pon (belum disesuaikan dengan inflasi). Kumpulan data historis ini tidak dapat menetapkan penyebab perubahan kesehatan lebah ataupun menggambarkan kondisi saat ini.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Anda melihat bahwa data madu memiliki beberapa kolom menarik, termasuk tahun dan harga per pon. Mari jelajahi data ini, yang dikelompokkan berdasarkan negara bagian di AS:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Buat diagram pencar sederhana untuk menunjukkan hubungan antara harga madu per pon dan negara bagian AS asalnya. Buat `y` sumbu cukup tinggi untuk menampilkan semua negara bagian:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![diagram pencar 1](../../../../../translated_images/id/scatter1.86b8900674d88b26.webp)

Sekarang petakan tahun ke skala warna kontinu untuk menunjukkan kapan setiap pengamatan dicatat:

> ✅ Pelajari skala [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), yang dirancang agar tetap mudah digunakan pada berbagai bentuk gangguan penglihatan warna yang umum.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![diagram pencar 2](../../../../../translated_images/id/scatter2.4d1cbc693bad20e2.webp)

Periksa nilai aktual suatu negara bagian, jangan hanya mengandalkan warna. Harga nominal Arizona lebih tinggi pada akhir periode daripada di awal, tetapi tidak naik setiap tahun. Sertakan tabel di samping diagram sebagai cara yang mudah diakses untuk melihat kembali nilai-nilai pastinya:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Cara lain untuk mengodekan tahun adalah dengan ukuran titik. Titik yang lebih besar menunjukkan tahun yang lebih akhir, bukan harga yang lebih tinggi; posisi horizontal tetap menunjukkan harga. Sertakan legenda ukuran agar kedua pengodean ini dapat dibedakan.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Anda dapat melihat ukuran titik bertambah secara bertahap.

![diagram pencar 3](../../../../../translated_images/id/scatter3.722d21e6f20b3ea2.webp)

Mungkinkah perubahan produksi membantu menjelaskan pola harga? Ini adalah pertanyaan untuk diselidiki, bukan kesimpulan. Catatan ini saja tidak dapat memisahkan pengaruh pasokan, permintaan, inflasi, perubahan pelaporan, atau lingkungan. Mulailah dengan membandingkan ringkasan tahunan.

## Diagram garis

Pertanyaan: Apakah harga madu per pon meningkat dengan jelas dari tahun ke tahun? Cara termudah untuk mengetahuinya adalah dengan membuat satu diagram garis:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` adalah rerata harga di negara bagian pelapor tanpa pembobotan, bukan harga nasional berbobot. `totalprod` dan `numcol` adalah total dari negara bagian pelapor; `yieldpercol` adalah total produksi dibagi total koloni. `geom_line()` menghubungkan ringkasan tahunan eksplisit ini tanpa penghalusan atau pita kepercayaan. Interval di sekitar rerata negara bagian tidak mengukur ketidakpastian tentang total nasional.

Secara umum, rerata harga di negara bagian meningkat selama keseluruhan periode, tetapi tidak setiap tahun. Misalnya, harganya naik dari sekitar $1.37/per lb pada 2002 menjadi $1.49/per lb pada 2003, lalu turun menjadi $1.28/per lb pada 2004. Jumlah negara bagian pelapor juga berubah dari 44 menjadi 41 pada 2004.

![diagram garis 1](../../../../../translated_images/id/line1.299b576fbb2a59e6.webp)

Apakah produksi madu di negara bagian pelapor meningkat atau menurun dari 2002 ke 2003? Bandingkan total tahunannya:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![diagram garis 2](../../../../../translated_images/id/line2.3b18fcda7176ceba.webp)

Produksi meningkat dari 171.265.000 lb pada 2002 menjadi 181.372.000 lb pada 2003, dengan 44 negara bagian pelapor pada kedua tahun. Produksi dan rerata harga di negara bagian sama-sama meningkat selama rentang tersebut; penjelasan sederhana “produksi lebih rendah berarti harga lebih tinggi” tidak menggambarkan perbandingan ini.

Perbandingan ini tidak mengidentifikasi penyebab perubahan harga. Selanjutnya, amati pengamatan tingkat negara bagian untuk melihat pola yang tersembunyi oleh total tahunan.

## Kisi faset

Sebuah **kisi faset** mengulang diagram yang sama dalam panel-panel terpisah untuk kelompok pengamatan (di sini, satu tahun per panel). Gunakan variabel dan skala sumbu yang sama agar perbandingan lebih mudah. ggplot2 memplot setiap pengamatan/negara bagian-tahun sebagai titik; jangan hubungkan negara bagian yang berbeda dengan garis karena tidak ada urutan alami di sepanjang sumbu ini.

Buat kisi faset dengan menggunakan `facet_wrap` seperti yang disarankan oleh [dokumentasi ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Dalam visualisasi ini, Anda dapat membandingkan hasil per koloni dan jumlah koloni dari tahun ke tahun secara berdampingan, dengan pengaturan wrap sebesar 3 untuk kolom:

![kisi faset](../../../../../translated_images/id/facet.491ad90d61c2a7cc.webp)

Cari negara bagian dengan jumlah koloni atau hasil yang luar biasa tinggi, lalu cocokkan titik yang menarik dengan tabel. Panel yang tampak serupa tidak membuktikan bahwa kondisinya tidak berubah.

## Diagram Garis dengan Dua Sumbu

Sebuah **diagram garis bersumbu ganda** menggunakan satu sumbu horizontal, tetapi memberikan skala vertikal terpisah untuk setiap seri. Fungsi R `par()` dan `plot()` memungkinkan Anda membandingkan total jumlah koloni dengan hasil per koloni, yang memiliki satuan berbeda. Baca setiap garis menggunakan sumbunya sendiri yang berlabel:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![diagram yang ditumpangtindihkan](../../../../../translated_images/id/dual-line.fc4665f360a54018.webp)

Sumbu ganda menggunakan skala yang dipilih secara terpisah; perpotongan garis tidak menunjukkan nilai yang sama ataupun hubungan sebab-akibat. Sebagai alternatif, cobalah diagram terpisah yang disejajarkan secara vertikal. Gambar historis di atas dibuat sebelum adanya total eksplisit dan faset pencar: tafsirkan kode saat ini, periode 1998–2012, dan cakupan negara bagian pelapor yang berubah, bukan kondisi lebah saat ini.

Ayo, lebah, ayo!

🐝❤️

## 🚀 Tantangan

Dalam pelajaran ini, Anda mempelajari lebih banyak kegunaan diagram pencar dan kisi garis, termasuk kisi faset. Tantang diri Anda untuk membuat kisi faset menggunakan kumpulan data lain, mungkin salah satu yang Anda gunakan sebelum pelajaran ini. Perhatikan berapa lama waktu yang dibutuhkan untuk membuatnya dan mengapa Anda perlu berhati-hati menentukan berapa banyak kisi yang harus digambar dengan teknik ini.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Tinjauan & Belajar Mandiri

Diagram garis dapat dibuat sederhana atau cukup kompleks. Bacalah sedikit [dokumentasi ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) tentang berbagai cara untuk membuatnya. Cobalah menyempurnakan diagram garis yang Anda buat dalam pelajaran ini dengan metode lain yang tercantum di dokumentasi.

## Tugas

[Jelajahi sarang lebah](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->