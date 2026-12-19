# Memvisualisasikan Kuantitas

|![Sketchnote yang merangkum cara memvisualisasikan kuantitas](../../../../../translated_images/id/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Memvisualisasikan Kuantitas - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, Anda akan menggunakan R untuk membandingkan pengukuran dan menghitung kategori dalam kumpulan data spesies burung Minnesota. Masing-masing dari 443 baris menjelaskan satu spesies, bukan burung individual atau survei populasi. Anda juga akan menyelidiki pengukuran yang mencurigakan, alih-alih menganggap bahwa kumpulan data yang telah disiapkan bebas dari kesalahan.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Amati rentang sayap menggunakan ggplot2

Pustaka yang sangat bagus untuk membuat berbagai jenis plot dan bagan, baik yang sederhana maupun canggih, adalah [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Secara umum, proses memplot data menggunakan pustaka ini mencakup mengidentifikasi bagian dataframe yang ingin Anda gunakan, melakukan transformasi yang diperlukan pada data tersebut, menetapkan nilai sumbu x dan y, menentukan jenis plot yang akan ditampilkan, lalu menampilkan plot tersebut.

`ggplot2` mengikuti [Tata Bahasa Grafis](https://en.wikipedia.org/wiki/Ggplot2): cara untuk menjelaskan bagan sebagai data, pemetaan visual, dan lapisan. Sebuah **pemetaan estetika** menghubungkan kolom dengan properti visual, seperti posisi horizontal atau warna. Sebuah **geometri** menentukan tanda yang akan digambar, seperti titik, garis, atau batang.

> ✅ Plot = Data + Estetika + Geometri
>
> - Data mengacu pada kumpulan data
> - Estetika menunjukkan variabel yang akan dikaji (variabel x dan y)
> - Geometri mengacu pada jenis plot (plot garis, plot batang, dan sebagainya.)

Pilih geometri terbaik (jenis plot) sesuai dengan data dan cerita yang ingin Anda sampaikan melalui plot tersebut. 

> - Untuk menganalisis tren dari waktu ke waktu: garis
> - Untuk membandingkan nilai kategori: batang atau kolom
> - Untuk menunjukkan hubungan bagian dengan keseluruhan: diagram lingkaran
> - Untuk menunjukkan distribusi numerik: histogram atau plot kotak
> - Untuk menunjukkan hubungan antara dua pengukuran: diagram pencar

✅ Anda juga dapat melihat [lembar contekan](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) deskriptif ini untuk ggplot2.

## Buat plot garis untuk nilai rentang sayap burung

Buka konsol R dengan direktori pelajaran ini sebagai direktori kerja, lalu impor kumpulan datanya. Sebelum memulai, siapkan R dengan `ggplot2` dan `dplyr` menggunakan sumber paket yang disetujui institusi Anda. Tidak ada contoh yang memasang paket; lihat [petunjuk validasi R](../README.md).
> Catatan: Kumpulan data disimpan di root repositori ini dalam `/data` folder.

Mari impor kumpulan data dan periksa baris-baris pertamanya. Fungsi R `head()` menampilkan enam baris secara default; tabel di bawah ini adalah cuplikan lima baris.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Bagian awal data berisi campuran teks dan angka:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Bebek siulan perut hitam | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Bebek siulan fulvous       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Angsa salju                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Angsa Ross                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Angsa dahi putih besar  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Mari plot nilai rentang sayap maksimum. Panjang dan rentang sayap dianggap dalam satuan sentimeter (cm), dan massa tubuh dalam gram (g), dengan nilai yang mencurigakan akan diselidiki di bawah ini.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Di sini, Anda memuat paket `ggplot2` yang sudah terpasang dengan `library("ggplot2")`. `ggplot()` menentukan kumpulan data dan variabel sumbu; `geom_line()` menambahkan garis. Nama burung bukanlah deret waktu, jadi garis pertama ini merupakan penelusuran nilai, bukan bukti tren.

![Plot garis MaxWingspan](../../../../../translated_images/id/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Apa yang langsung Anda perhatikan? Tampaknya ada setidaknya satu pencilan—rentang sayap itu cukup besar! Rentang sayap lebih dari 2.000 sentimeter sama dengan lebih dari 20 meter—apakah Pterodactylus berkeliaran di Minnesota? Mari kita selidiki.

Anda dapat mengurutkan pengukuran di Excel untuk menemukan nilai-nilai yang tidak biasa ini. Di sini, lanjutkan penyelidikan langsung pada plot; jangan mengoreksinya tanpa memeriksa sumber dan satuannya.

Tambahkan label pada sumbu x untuk menunjukkan jenis burung yang dimaksud:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kami menentukan sudutnya di `theme` dan menentukan label sumbu x dan y di `xlab()` dan `ylab()` secara berurutan. Fungsi `ggtitle()` memberi nama pada grafik/plot.

![Plot garis MaxWingspan yang disempurnakan](../../../../../translated_images/id/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Bahkan setelah rotasi label diatur ke 45 derajat, jumlahnya terlalu banyak untuk dibaca. Mari coba strategi lain: beri label hanya pada pencilan dan letakkan label di dalam bagan. Anda dapat menggunakan diagram pencar agar tersedia lebih banyak ruang untuk label:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Apa yang terjadi di sini? Anda menggunakan fungsi `geom_point()` untuk memplot titik-titik pencar. Dengan ini, Anda menambahkan label untuk burung yang memiliki nilai `MaxWingspan > 500` dan juga menyembunyikan label pada sumbu x agar plot lebih mudah dibaca. 

Apa yang Anda temukan?

![Plot pencar MaxWingspan](../../../../../translated_images/id/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Saring data Anda

Elang botak dan elang prairie memiliki catatan rentang sayap yang sangat besar. Sebuah **pencilan** adalah nilai yang jauh berbeda dari sebagian besar nilai lainnya; hal ini mungkin menunjukkan ketidakcocokan satuan, kesalahan pencatatan, atau pengamatan yang benar-benar terjadi. Bagan saja tidak dapat memberi tahu kita yang mana. Buat dataframe terpisah dengan rentang sayap di bawah 500 cm untuk membandingkan nilai-nilai lainnya:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Kami membuat dataframe terpisah `birds_filtered` untuk ilustrasi rentang sayap ini. Pertahankan data `birds` asli untuk penghitungan dan pengukuran lainnya: rentang sayap yang mencurigakan tidak membuat kategori atau massa burung menjadi tidak valid. Selidiki satuan dengan membandingkannya terhadap sumber sebelum mengoreksi atau menghapus pengamatan.

![Plot pencar MaxWingspan yang disempurnakan](../../../../../translated_images/id/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Setelah rentang sayap lainnya lebih mudah dibandingkan, kembali ke kumpulan data lengkap untuk pertanyaan lain.

Meskipun plot garis dan pencar dapat menampilkan informasi tentang nilai data dan distribusinya, kita ingin memikirkan nilai-nilai yang melekat pada kumpulan data ini. Anda dapat membuat visualisasi untuk menjawab pertanyaan kuantitas berikut:

> - Berapa banyak spesies yang tercantum dalam setiap kategori burung?
> - Berapa banyak spesies yang tercantum untuk setiap status konservasi yang tercatat?
> - Berapa banyak spesies yang tercantum dalam setiap genus atau ordo (kelompok klasifikasi biologis)?

## Jelajahi diagram batang

Diagram batang praktis digunakan saat Anda perlu menampilkan pengelompokan data. Mari jelajahi kategori burung yang ada dalam kumpulan data ini untuk mengetahui kategori yang paling umum berdasarkan jumlahnya.
Mari hitung spesies dalam kumpulan data asli. Jangan menumpuk panjang, massa, dan rentang sayap: satuannya berbeda sehingga tidak dapat dijumlahkan secara bermakna.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Fungsi [dplyr `count()` mengembalikan](https://dplyr.tidyverse.org/reference/count.html) satu baris untuk setiap kategori. `geom_col()` menggunakan jumlah ini sebagai tinggi batang. Jumlahnya mencakup seluruh 443 spesies.

Nama kategori berdesakan pada sumbu horizontal. Kita dapat membuatnya lebih mudah dibaca tanpa mengubah jumlahnya.

Karena kategorinya banyak, letakkan labelnya pada sumbu vertikal dan gunakan batang horizontal:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` menghitung baris untuk setiap kategori, dan `sort = TRUE` mengurutkan jumlah dari terbesar ke terkecil. Pengaturan level faktor mempertahankan urutan kategori ini dalam bagan. `coord_flip()` menukar sumbu untuk menghasilkan batang horizontal.

![Panjang kategori](../../../../../translated_images/id/category-length.7e34c296690e85d6.webp)

Kategori Bebek/Angsa/dan Unggas air memiliki spesies tercatat terbanyak: 45. Ini bukan berarti kategori tersebut mencakup burung individual terbanyak di Minnesota; kumpulan data ini tidak mengukur kelimpahan. Sertakan `birds_count` sebagai tabel di samping bagan agar pembaca dapat melihat nilai persis tanpa hanya mengandalkan gambar.

✅ Coba hitung hal lain dari kumpulan data ini. Adakah yang mengejutkan Anda?

## Membandingkan data

Anda dapat mencoba berbagai perbandingan data yang dikelompokkan dengan membuat sumbu baru. Cobalah membandingkan MaxLength burung berdasarkan kategorinya:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Kami merangkum data `birds` asli berdasarkan `Category`: panjang maksimum terpanjang dan minimum terpendek dalam setiap kategori, dalam sentimeter. Kedua nilai ekstrem ini dapat berasal dari spesies yang berbeda; keduanya bukan rentang panjang seekor burung.

![Membandingkan data](../../../../../translated_images/id/comparingdata.f486a450d61c7ca5.webp)

Bandingkan nilainya dengan perkiraan Anda tentang burung-burung ini, tetapi periksa tabel sebelum menerima hasilnya. Bagan yang tampak masuk akal bukanlah bukti bahwa pengukuran yang mendasarinya benar.

Anda dapat membuat visualisasi diagram batang yang lebih menarik dengan menumpangtindihkan data. Mari tumpangtindihkan Panjang Minimum dan Maksimum untuk kategori burung tertentu:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![Nilai yang ditumpangtindihkan](../../../../../translated_images/id/superimposed-values.5363f0705a1da416.webp)

Batang biru menunjukkan panjang maksimum tercatat terpanjang dalam kategori tersebut; warna oranye menunjukkan panjang minimum tercatat terpendek. Keduanya ditumpangtindihkan, bukan dijumlahkan. Sajikan nilai-nilai ini dalam tabel dan jelaskan warnanya agar pembaca tidak perlu menebak makna kedua batang tersebut.

## 🚀 Tantangan

Kumpulan data burung ini menyediakan banyak informasi tentang berbagai jenis burung dalam ekosistem tertentu. Cari di internet untuk menemukan kumpulan data lain yang berfokus pada burung. Berlatihlah membuat bagan dan grafik tentang burung-burung ini untuk menemukan fakta yang belum Anda ketahui.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Tinjauan & Belajar Mandiri

Anda telah menggunakan `ggplot2` untuk memvisualisasikan kuantitas. Untuk latihan opsional, jelajahi pustaka visualisasi lain, seperti [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) atau [Plotly](https://github.com/plotly/plotly.R#readme), lalu bandingkan cara pustaka tersebut menyajikan data yang sama.

## Tugas

[Garis, Pencar, dan Batang](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->