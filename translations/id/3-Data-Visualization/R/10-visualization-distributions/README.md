# Memvisualisasikan Distribusi

|![Sketchnote yang merangkum distribusi dan histogram](../../../../../translated_images/id/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Memvisualisasikan Distribusi - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Pada pelajaran sebelumnya, Anda menyelidiki nilai lebar sayap yang mencurigakan dan membandingkan kategori burung berdasarkan panjangnya. Di sini Anda akan menjelajahi distribusi pengukuran pada spesies yang tercantum. Nilai yang mencurigakan perlu diselidiki; pencilan tidak otomatis merupakan kesalahan.

## [Kuis pra-pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Jelajahi dataset burung

Cara lain untuk mendalami data adalah dengan melihat distribusinya, atau bagaimana data tersusun di sepanjang suatu sumbu. Misalnya, Anda mungkin ingin mengetahui distribusi umum lebar sayap maksimum atau massa tubuh maksimum burung-burung di Minnesota dalam dataset ini. 

Mulai R di direktori pelajaran ini dengan `ggplot2` sudah terpasang (lihat [panduan penyiapan dan validasi R](../README.md)). Sertakan semua burung untuk histogram massa tubuh: filter khusus lebar sayap pada pelajaran 09 tidak berlaku untuk massa tubuh.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Nama                         | NamaIlmiah         | Kategori              | Ordo        | Famili   | Genus       | StatusKonservasi | PanjangMinimum | PanjangMaksimum | MassaTubuhMinimum | MassaTubuhMaksimum | LebarSayapMinimum | LebarSayapMaksimum |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Secara umum, Anda dapat melihat dengan cepat bagaimana data terdistribusi menggunakan diagram pencar, seperti yang kita lakukan pada pelajaran sebelumnya:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![panjang maksimum per ordo](../../../../../translated_images/id/max-length-per-order.e5b283d952c78c12.webp)

Setiap titik mewakili panjang maksimum satu spesies dalam sentimeter, dikelompokkan berdasarkan ordo biologis. Untuk melihat berapa banyak spesies yang berada dalam setiap rentang pengukuran, gunakan histogram.

## Bekerja dengan histogram

Sebuah **histogram** membagi nilai numerik ke dalam interval yang disebut **bin**, lalu menghitung observasi di setiap interval. Berbeda dengan diagram batang untuk kategori bernama, sumbu horizontalnya mengikuti skala numerik. Dalam ggplot2, `geom_histogram()` menggambar batang-batang ini. Di sini, setiap baris menghitung satu spesies, bukan satu individu burung.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribusi seluruh dataset](../../../../../translated_images/id/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Sebagian besar spesies yang tercantum memiliki massa tubuh maksimum di bawah 2.000 g. Coba gunakan 30 bin, bukan 10, untuk melihat detail yang lebih halus. Pilihan bin mengubah tampilan, bukan observasi yang mendasarinya:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribusi-30bin](../../../../../translated_images/id/distribution-30bins.6a3921ea7a421bf7.webp)

Distribusi keseluruhan **miring ke kanan**: sebagian besar observasi berada di sisi nilai rendah, dengan ekor panjang menuju massa yang lebih besar. Untuk mempelajari spesies yang lebih kecil, pilih subset—tetapi jelaskan filternya dengan terang, karena grafik baru tidak lagi mewakili semua spesies.

Filter data Anda agar hanya menyertakan burung dengan massa tubuh maksimum lebih dari 1 dan kurang dari 60 gram, lalu tampilkan 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histogram terfilter](../../../../../translated_images/id/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Untuk kembali ke semua 443 spesies, gunakan `data=birds` alih-alih `data=birds_filtered_1`. Gunakan `aes(x=MaxBodyMass)` untuk memilih pengukuran yang sama.

Histogram juga dapat dipercantik dengan warna dan pelabelan; cobalah beberapa peningkatan berikut:

Sebuah **histogram 2D** membagi dua sumbu numerik menjadi bin persegi panjang. Warna setiap persegi panjang menunjukkan jumlah observasi yang berada dalam pasangan rentang tersebut. Bandingkan massa tubuh maksimum dalam gram dengan panjang maksimum dalam sentimeter:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Skala warna menunjukkan jumlah spesies, bukan kekuatan korelasi. Perhatikan lokasi pengelompokan observasi, lalu periksa apakah hubungan yang tampak tetap ada dengan pilihan bin yang berbeda.

![plot 2D](../../../../../translated_images/id/2d-plot.c504786f439bd7eb.webp)

Histogram biasanya cocok digunakan secara langsung untuk data numerik. Bagaimana jika Anda ingin melihat distribusi berdasarkan data teks? 

## Jelajahi distribusi dalam dataset menggunakan data teks 

Dataset ini juga memuat informasi berguna tentang kategori burung, genus, spesies, dan famili, serta status konservasinya. Mari kita dalami informasi konservasi ini. Bagaimana distribusi burung berdasarkan status konservasinya?

> ✅ Dalam dataset, beberapa akronim digunakan untuk menjelaskan status konservasi. Akronim ini berasal dari [Kategori Daftar Merah IUCN](https://www.iucnredlist.org/), sebuah organisasi yang mencatat status spesies.
> 
> - CR: Sangat Terancam Punah
> - EN: Terancam Punah
> - EX: Punah
> - LC: Risiko Rendah
> - NT: Hampir Terancam
> - VU: Rentan

Kelompokkan lebar sayap minimum berdasarkan status konservasi dengan menggunakan tepi bin yang sama. Histogram bertumpuk menambahkan jumlah secara vertikal; histogram tumpang tindih menggambar batang transparan satu di atas lainnya tanpa menjumlahkan tingginya. Pertahankan kode status asli dan petakan label berdasarkan nama, bukan berdasarkan urutannya secara kebetulan.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![lebar sayap dan penggabungan status konservasi](../../../../../translated_images/id/wingspan-conservation-collation.4024e9aa6910866a.webp)

Subset 193 spesies berisi LC=179, NT=10, VU=3, dan EN=1. Jumlah mentah terutama mencerminkan kelompok LC; jumlah ini tidak membuktikan bahwa lebar sayap memprediksi status konservasi. Gambar historis menampilkan versi sebelumnya; gunakan label bin bersama dan total dari kode terkini.

## Plot kepadatan

Sebuah **estimasi kepadatan kernel (KDE)** menggambar estimasi halus distribusi numerik. Sumbu vertikal menunjukkan kepadatan probabilitas, bukan jumlah: luas di bawah kurva yang dinormalisasi adalah 1. Ini tidak berkaitan dengan kepadatan populasi burung, yang memerlukan jumlah individu burung per satuan luas.

Gunakan `geom_density()` untuk mengestimasi distribusi lebar sayap minimum:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![plot kepadatan](../../../../../translated_images/id/density-plot.675ccf865b76c690.webp)

Kurva merangkum observasi lebar sayap minimum yang sama dengan histogram, tetapi tingginya tidak dapat dibandingkan langsung dengan batang jumlah. Penghalusan dapat menyembunyikan struktur atau meluas melampaui batas pengukuran yang valid. Sekarang estimasikan distribusi massa tubuh maksimum dari observasinya:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![kepadatan massa tubuh](../../../../../translated_images/id/bodymass-smooth.d31ce526d82b0a1f.webp)

Nilai **bandwidth** mengatur penghalusan. Nilai yang lebih kecil `adjust` menampilkan lebih banyak variasi lokal; nilai yang lebih besar menghasilkan penghalusan yang lebih kuat. Tidak ada pengaturan yang otomatis lebih akurat:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![massa tubuh dengan penghalusan lebih sedikit](../../../../../translated_images/id/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Pelajari parameter yang tersedia untuk jenis plot ini dan bereksperimenlah!

Bandingkan distribusi massa tubuh berdasarkan ordo biologis. Kurva tiap kelompok memiliki luas 1, sehingga yang dibandingkan adalah bentuknya, bukan ukuran kelompoknya. Sertakan tabel jumlah di samping plot untuk menunjukkan banyaknya data yang mendukung setiap kurva:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Hanya kelompok dengan setidaknya lima observasi yang bervariasi yang diberi kurva kepadatan. Panduan untuk pembelajaran ini menghindari pencocokan kurva halus pada satu observasi saja; ini bukan jaminan statistik. Periksa kelompok kecil menggunakan titik.
![massa tubuh per ordo](../../../../../translated_images/id/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Tantangan

Temukan contoh histogram yang digunakan di bidang lain. Pengukuran apa yang diplot, apa yang dihitung oleh setiap bin, dan bagaimana lebar bin memengaruhi ceritanya? Grafik yang lebih rumit tidak otomatis lebih berguna.

## [Kuis pasca-pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Tinjauan & Belajar Mandiri

Anda menggunakan `ggplot2` untuk membandingkan distribusi numerik. Untuk latihan lebih lanjut, jelajahi `geom_density_2d()`, yang menggambar garis kontur estimasi kepadatan untuk dua variabel numerik. Baca [dokumentasinya](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) dan bandingkan kontur tersebut dengan diagram pencar untuk observasi yang sama.

## Tugas

[Terapkan keterampilan Anda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->