# Memvisualisasikan Kuantiti

|![Sketchnote yang merumuskan cara untuk memvisualisasikan kuantiti](../../../../../translated_images/ms/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Memvisualisasikan Kuantiti - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, anda akan menggunakan R untuk membandingkan ukuran dan mengira kategori dalam set data spesies burung Minnesota. Setiap daripada 443 baris menerangkan satu spesies, bukannya seekor burung atau tinjauan populasi. Anda juga akan menyiasat ukuran yang mencurigakan dan bukannya menganggap set data yang disediakan bebas daripada ralat.

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Perhatikan rentang sayap menggunakan ggplot2

Pustaka yang sangat baik untuk menghasilkan pelbagai jenis plot dan carta, daripada yang ringkas hingga yang canggih, ialah [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Secara umum, proses memplot data menggunakan pustaka ini merangkumi mengenal pasti bahagian bingkai data yang ingin anda sasarkan, melakukan sebarang transformasi yang diperlukan pada data tersebut, menetapkan nilai paksi x dan y, menentukan jenis plot yang hendak dipaparkan, kemudian memaparkan plot itu.

`ggplot2` mengikuti [Tatabahasa Grafik](https://en.wikipedia.org/wiki/Ggplot2): cara untuk menerangkan carta sebagai data, pemetaan visual dan lapisan. Satu **pemetaan estetik** menghubungkan lajur dengan sifat visual, seperti kedudukan mendatar atau warna. Satu **geometri** menentukan tanda yang hendak dilukis, seperti titik, garis atau bar.

> ✅ Plot = Data + Estetik + Geometri
>
> - Data merujuk kepada set data
> - Estetik menunjukkan pemboleh ubah yang hendak dikaji (pemboleh ubah x dan y)
> - Geometri merujuk kepada jenis plot (plot garis, plot bar dan sebagainya.)

Pilih geometri yang paling sesuai (jenis plot) berdasarkan data anda dan cerita yang ingin anda sampaikan melalui plot tersebut. 

> - Untuk menganalisis trend dari semasa ke semasa: garis
> - Untuk membandingkan nilai kategori: bar atau lajur
> - Untuk menunjukkan hubungan bahagian dengan keseluruhan: pai
> - Untuk menunjukkan taburan angka: histogram atau plot kotak
> - Untuk menunjukkan hubungan antara dua ukuran: plot serakan

✅ Anda juga boleh melihat [helaian rujukan](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) deskriptif ini untuk ggplot2.

## Bina plot garis tentang nilai rentang sayap burung

Buka konsol R dengan direktori pelajaran ini sebagai direktori kerja anda, kemudian import set data. Sebelum bermula, sediakan R dengan `ggplot2` dan `dplyr` menggunakan sumber pakej yang diluluskan oleh institusi anda. Tiada contoh yang memasang pakej; lihat [arahan pengesahan R](../README.md).
> Nota: Set data disimpan dalam akar repositori ini, dalam folder `/data` .

Mari import set data dan periksa baris-baris pertamanya. Fungsi R `head()` memaparkan enam baris secara lalai; jadual di bawah ialah petikan lima baris.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Bahagian awal data mengandungi gabungan teks dan nombor:

|      | Nama                         | Nama saintifik         | Kategori              | Order        | Famili   | Genus       | Status pemuliharaan | Panjang minimum | Panjang maksimum | Jisim badan minimum | Jisim badan maksimum | Rentang sayap minimum | Rentang sayap maksimum |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Itik bersiul perut hitam | Dendrocygna autumnalis | Itik/Angsa/Burung air | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Itik bersiul perang       | Dendrocygna bicolor    | Itik/Angsa/Burung air | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Angsa salji                   | Anser caerulescens     | Itik/Angsa/Burung air | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Angsa Ross                 | Anser rossii           | Itik/Angsa/Burung air | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Angsa muka putih besar  | Anser albifrons        | Itik/Angsa/Burung air | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Mari plot nilai rentang sayap maksimum. Panjang dan rentang sayap dianggap dalam sentimeter (cm), manakala jisim badan dalam gram (g), dan nilai yang mencurigakan akan disiasat di bawah.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Di sini, anda memuatkan pakej yang telah dipasang `ggplot2` dengan `library("ggplot2")`. `ggplot()` menentukan set data dan pemboleh ubah paksi; `geom_line()` menambahkan garis. Nama burung bukan siri masa, jadi garis pertama ini meneroka nilai dan bukannya menunjukkan bukti trend.

![Plot garis rentang sayap maksimum](../../../../../translated_images/ms/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Apakah yang anda perhatikan serta-merta? Nampaknya terdapat sekurang-kurangnya satu nilai luar biasa — rentang sayap itu memang sangat besar! Rentang sayap lebih daripada 2,000 sentimeter bersamaan lebih 20 meter — adakah Pterodactylus berkeliaran di Minnesota? Mari kita siasat.

Anda boleh mengisih ukuran dalam Excel untuk mencari nilai luar biasa ini. Di sini, teruskan penyiasatan dalam plot; jangan betulkannya tanpa menyemak sumber dan unit.

Tambahkan label pada paksi x untuk menunjukkan jenis burung yang dimaksudkan:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kami menentukan sudut dalam `theme` dan menentukan label paksi x dan y dalam `xlab()` dan `ylab()` masing-masing. Fungsi `ggtitle()` memberikan nama kepada graf/plot.

![Plot garis rentang sayap maksimum yang dipertingkat](../../../../../translated_images/ms/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Walaupun label diputarkan sebanyak 45 darjah, terlalu banyak label untuk dibaca. Mari cuba strategi lain: labelkan hanya nilai luar biasa itu dan letakkan label di dalam carta. Anda boleh menggunakan carta serakan untuk menyediakan lebih banyak ruang bagi label:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Apa yang berlaku di sini? Anda menggunakan fungsi `geom_point()` untuk memplot titik serakan. Dengan ini, anda menambahkan label bagi burung yang mempunyai `MaxWingspan > 500` dan turut menyembunyikan label pada paksi x supaya plot tidak berserabut. 

Apakah yang anda temui?

![Plot serakan rentang sayap maksimum](../../../../../translated_images/ms/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Tapis data anda

Helang botak dan falcon prairie mempunyai rekod rentang sayap yang luar biasa besar. Satu **nilai luar biasa** ialah nilai yang jauh berbeza daripada kebanyakan nilai lain; hal ini mungkin disebabkan ketidakpadanan unit, ralat catatan atau pemerhatian sebenar. Carta sahaja tidak dapat memberitahu kita yang mana satu. Cipta bingkai data berasingan dengan rentang sayap di bawah 500 cm untuk membandingkan nilai yang selebihnya:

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

Kami membuat bingkai data berasingan `birds_filtered` untuk ilustrasi rentang sayap ini. Kekalkan data asal `birds` untuk kiraan dan ukuran lain: rentang sayap yang mencurigakan tidak membatalkan kategori atau jisim burung itu. Siasat unit berdasarkan sumber sebelum membetulkan atau membuang pemerhatian.

![Plot serakan rentang sayap maksimum yang dipertingkat](../../../../../translated_images/ms/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Kini, setelah rentang sayap yang selebihnya lebih mudah dibandingkan, kembali kepada set data lengkap untuk soalan lain.

Walaupun plot garis dan serakan boleh memaparkan maklumat tentang nilai data dan taburannya, kita ingin meneliti nilai yang terkandung dalam set data ini. Anda boleh menghasilkan visualisasi untuk menjawab soalan kuantiti berikut:

> - Berapa banyak spesies yang disenaraikan dalam setiap kategori burung?
> - Berapa banyak spesies yang disenaraikan bagi setiap status pemuliharaan yang direkodkan?
> - Berapa banyak spesies yang disenaraikan dalam setiap genus atau order (kumpulan pengelasan biologi)?

## Terokai carta bar

Carta bar berguna apabila anda perlu menunjukkan pengelompokan data. Mari terokai kategori burung dalam set data ini untuk mengetahui kategori yang paling lazim berdasarkan bilangannya.
Mari kira spesies dalam set data asal. Jangan tindankan panjang, jisim dan rentang sayap bersama-sama: unitnya berbeza dan tidak boleh dijumlahkan dengan bermakna.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Fungsi [dplyr `count()` itu](https://dplyr.tidyverse.org/reference/count.html) mengembalikan satu baris bagi setiap kategori. `geom_col()` menggunakan kiraan ini sebagai ketinggian bar. Jumlahnya ialah kesemua 443 spesies.

Nama kategori memenuhi paksi mendatar. Kita boleh menjadikannya lebih mudah dibaca tanpa mengubah kiraan.

Oleh sebab terdapat banyak kategori, letakkan label pada paksi menegak dan gunakan bar mendatar:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` mengira baris bagi setiap kategori, manakala `sort = TRUE` menyusun kiraan daripada terbesar kepada terkecil. Menetapkan aras faktor mengekalkan susunan kategori ini dalam carta. `coord_flip()` menukar paksi untuk menghasilkan bar mendatar.

![panjang kategori](../../../../../translated_images/ms/category-length.7e34c296690e85d6.webp)

Kategori Itik,/Angsa dan/Burung air mempunyai spesies tersenarai terbanyak: 45. Ini tidak bermakna kategori tersebut mempunyai burung individu paling banyak di Minnesota; set data ini tidak mengukur kelimpahan. Sertakan `birds_count` sebagai jadual bersama carta supaya pembaca dapat melihat nilai tepat tanpa bergantung pada imej.

✅ Cuba kiraan lain menggunakan set data ini. Adakah apa-apa yang mengejutkan anda?

## Membandingkan data

Anda boleh mencuba perbandingan berbeza bagi data yang dikelompokkan dengan membina paksi baharu. Cuba bandingkan MaxLength burung berdasarkan kategorinya:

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

Kami merumuskan data asal `birds` mengikut `Category`: panjang maksimum terpanjang dan panjang minimum terpendek bagi setiap kategori, dalam sentimeter. Kedua-dua nilai ekstrem ini mungkin milik spesies yang berlainan; nilai ini bukan julat seekor burung.

![membandingkan data](../../../../../translated_images/ms/comparingdata.f486a450d61c7ca5.webp)

Bandingkan nilai dengan jangkaan anda tentang burung ini, tetapi semak jadual sebelum menerima hasilnya. Carta yang kelihatan munasabah bukan bukti bahawa ukuran asasnya betul.

Anda boleh menghasilkan visualisasi carta bar yang lebih menarik dengan menindihkan data. Mari tindihkan Panjang Minimum dan Maksimum bagi kategori burung tertentu:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![nilai yang ditindihkan](../../../../../translated_images/ms/superimposed-values.5363f0705a1da416.webp)

Bar biru menunjukkan panjang maksimum paling besar yang direkodkan bagi kategori itu; warna jingga menunjukkan panjang minimum paling kecil yang direkodkan. Nilai ini ditindihkan, bukan dijumlahkan. Paparkan nilai ini dalam jadual dan terangkan warna-warnanya supaya pembaca tidak perlu meneka maksud kedua-dua bar tersebut.

## 🚀 Cabaran

Set data burung ini menawarkan banyak maklumat tentang pelbagai jenis burung dalam ekosistem tertentu. Cari di internet untuk melihat sama ada anda dapat menemukan set data lain yang berkaitan dengan burung. Berlatihlah membina carta dan graf menggunakan data burung ini untuk menemukan fakta yang belum pernah anda ketahui.

## [Kuiz pascakulia​​h](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ulang Kaji dan Pembelajaran Kendiri

Anda telah menggunakan `ggplot2` untuk memvisualisasikan kuantiti. Untuk latihan pilihan, terokai pustaka visualisasi lain seperti [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) atau [Plotly](https://github.com/plotly/plotly.R#readme), dan bandingkan cara pustaka itu memaparkan data yang sama.

## Tugasan

[Garis, Serakan dan Bar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->