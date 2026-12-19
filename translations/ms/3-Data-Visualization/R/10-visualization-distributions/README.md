# Memvisualisasikan Taburan

|![Sketchnote yang merumuskan taburan dan histogram](../../../../../translated_images/ms/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Memvisualisasikan Taburan - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran sebelumnya, anda menyiasat nilai rentang sayap yang mencurigakan dan membandingkan kategori burung mengikut panjang. Di sini, anda akan meneroka taburan ukuran bagi spesies yang disenaraikan. Nilai yang mencurigakan wajar disiasat; nilai terpencil tidak semestinya ralat.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Terokai set data burung

Satu lagi cara untuk menyelami data adalah dengan melihat taburannya, atau cara data disusun sepanjang suatu paksi. Contohnya, mungkin anda ingin mengetahui taburan umum rentang sayap maksimum atau jisim badan maksimum burung di Minnesota dalam set data ini. 

Mulakan R dalam direktori pelajaran ini dengan `ggplot2` telah dipasang (lihat [panduan persediaan dan pengesahan R](../README.md)). Kekalkan semua burung untuk histogram jisim badan: penapis yang hanya memilih rentang sayap dalam pelajaran 09 tidak terpakai pada jisim.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Secara umum, anda boleh melihat dengan cepat cara data tersebar menggunakan plot serakan seperti yang kita lakukan dalam pelajaran sebelumnya:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![panjang maksimum mengikut order](../../../../../translated_images/ms/max-length-per-order.e5b283d952c78c12.webp)

Setiap titik mewakili panjang maksimum satu spesies dalam sentimeter, dikelompokkan mengikut order biologi. Untuk melihat bilangan spesies dalam setiap julat ukuran, gunakan histogram.

## Bekerja dengan histogram

Sebuah **histogram** membahagikan nilai berangka kepada selang yang dipanggil **bin**, kemudian mengira pemerhatian dalam setiap selang. Berbeza daripada carta bar bagi kategori bernama, paksi mengufuknya menggunakan skala berangka. Dalam ggplot2, `geom_histogram()` melukis bar ini. Di sini, setiap baris mengira satu spesies, bukan seekor burung.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![taburan seluruh set data](../../../../../translated_images/ms/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Kebanyakan spesies yang disenaraikan mempunyai jisim badan maksimum di bawah 2,000 g. Cuba 30 bin dan bukannya 10 untuk melihat perincian yang lebih halus. Pilihan bin mengubah paparan, bukan pemerhatian asas:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![taburan-30bin](../../../../../translated_images/ms/distribution-30bins.6a3921ea7a421bf7.webp)

Taburan penuh ini **condong ke kanan**: kebanyakan pemerhatian berada berhampiran nilai rendah, dengan ekor panjang ke arah jisim yang lebih besar. Untuk mengkaji spesies yang lebih kecil, pilih subset—tetapi terangkan penapis dengan jelas kerana carta baharu itu tidak lagi mewakili semua spesies.

Tapis data anda untuk memilih burung yang jisim badan maksimumnya lebih daripada 1 dan kurang daripada 60 gram sahaja, kemudian paparkan 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histogram yang ditapis](../../../../../translated_images/ms/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Untuk kembali kepada semua 443 spesies, gunakan `data=birds` dan bukannya `data=birds_filtered_1`. Kekalkan `aes(x=MaxBodyMass)` untuk memilih ukuran yang sama.

Histogram juga menawarkan beberapa penambahbaikan warna dan pelabelan yang menarik untuk dicuba:

Histogram **2D** membahagikan dua paksi berangka kepada bin segi empat tepat. Warna setiap segi empat tepat menunjukkan bilangan pemerhatian dalam pasangan julat itu. Bandingkan jisim badan maksimum dalam gram dengan panjang maksimum dalam sentimeter:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Skala warna menunjukkan bilangan spesies, bukan kekuatan korelasi. Periksa tempat pemerhatian berkumpul, kemudian semak sama ada hubungan yang kelihatan itu kekal apabila pilihan bin diubah.

![plot 2d](../../../../../translated_images/ms/2d-plot.c504786f439bd7eb.webp)

Histogram berfungsi dengan baik secara lalai untuk data berangka. Bagaimana pula jika anda perlu melihat taburan berdasarkan data teks? 

## Terokai taburan dalam set data menggunakan data teks 

Set data ini juga mengandungi maklumat yang baik tentang kategori burung serta genus, spesies dan familinya, selain status pemuliharaannya. Mari kita teliti maklumat pemuliharaan ini. Bagaimanakah taburan burung mengikut status pemuliharaan?

> ✅ Dalam set data ini, beberapa akronim digunakan untuk menerangkan status pemuliharaan. Akronim ini berasal daripada [Kategori Senarai Merah IUCN](https://www.iucnredlist.org/), sebuah organisasi yang mengkatalogkan status spesies.
> 
> - CR: Sangat Terancam
> - EN: Terancam
> - EX: Pupus
> - LC: Kurang Membimbangkan
> - NT: Hampir Terancam
> - VU: Rentan

Kelompokkan rentang sayap minimum mengikut status pemuliharaan menggunakan sempadan bin yang sama. Histogram bertindan menambah kiraan secara menegak; tindanan melukis bar lutsinar di atas satu sama lain tanpa menambah ketinggian. Kekalkan kod status asal dan petakan label mengikut nama, bukan mengikut susunan kebetulan.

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

![penggabungan rentang sayap dan status pemuliharaan](../../../../../translated_images/ms/wingspan-conservation-collation.4024e9aa6910866a.webp)

Subset 193 spesies mengandungi LC=179, NT=10, VU=3 dan EN=1. Kiraan mentah kebanyakannya mencerminkan kumpulan LC; kiraan ini tidak membuktikan bahawa rentang sayap meramalkan status pemuliharaan. Imej terdahulu menunjukkan versi lama; gunakan label dan jumlah bin yang dikongsi dalam kod semasa.

## Plot ketumpatan

Anggaran ketumpatan **kernel (KDE)** melukis anggaran licin bagi taburan berangka. Paksi menegaknya ialah ketumpatan kebarangkalian, bukannya kiraan: luas di bawah lengkung ternormal ialah 1. Ini tidak berkaitan dengan kepadatan populasi burung, yang memerlukan kiraan burung individu bagi setiap unit luas.

Gunakan `geom_density()` untuk menganggarkan taburan rentang sayap minimum:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![plot ketumpatan](../../../../../translated_images/ms/density-plot.675ccf865b76c690.webp)

Lengkung ini merumuskan pemerhatian rentang sayap minimum yang sama seperti histogram, tetapi ketinggiannya tidak boleh dibandingkan secara langsung dengan bar kiraan. Pelicinan boleh menyembunyikan struktur atau melangkaui had ukuran yang sah. Sekarang anggarkan taburan jisim badan maksimum daripada pemerhatiannya:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![ketumpatan jisim badan](../../../../../translated_images/ms/bodymass-smooth.d31ce526d82b0a1f.webp)

Lebar jalur **lebar jalur** mengawal pelicinan. Nilai `adjust` yang lebih kecil menunjukkan lebih banyak variasi setempat; nilai yang lebih besar melicinkan dengan lebih ketara. Tiada satu tetapan pun yang semestinya lebih tepat:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![jisim badan yang kurang licin](../../../../../translated_images/ms/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Baca tentang parameter yang tersedia untuk jenis plot ini dan lakukan percubaan!

Bandingkan taburan jisim badan mengikut order biologi. Lengkung setiap kumpulan mempunyai luas 1, jadi anda membandingkan bentuk dan bukannya saiz kumpulan. Letakkan jadual kiraan di sebelah plot untuk menunjukkan jumlah data yang menyokong setiap lengkung:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Hanya kumpulan dengan sekurang-kurangnya lima pemerhatian yang berbeza menerima lengkung ketumpatan. Langkah berjaga-jaga untuk pengajaran ini mengelakkan pemadanan lengkung licin pada satu pemerhatian sahaja; ini bukan jaminan statistik. Periksa kumpulan kecil menggunakan titik.
![jisim badan mengikut order](../../../../../translated_images/ms/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Cabaran

Cari contoh histogram yang digunakan dalam bidang lain. Apakah ukuran yang diplotkan, apakah yang dikira oleh setiap bin, dan bagaimana lebar bin mempengaruhi ceritanya? Carta yang lebih rumit tidak semestinya lebih berguna.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ulasan & Kajian Kendiri

Anda menggunakan `ggplot2` untuk membandingkan taburan berangka. Untuk latihan lanjut, terokai `geom_density_2d()`, yang melukis garis kontur bagi anggaran ketumpatan dua pemboleh ubah berangka. Baca [dokumentasi](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) dan bandingkan kontur itu dengan plot serakan bagi pemerhatian yang sama.

## Tugasan

[Gunakan kemahiran anda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->