# Memvisualisasikan Proporsi

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/id/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Memvisualisasikan Proporsi - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, Anda akan memvisualisasikan **proporsi**: jumlah kategori yang dibagi dengan jumlah seluruh observasi. Dataset jamur Agaricus/Lepiota berisi 8.124 sampel hipotetis dengan 23 kolom. Jumlah baris bukanlah jumlah spesies yang berbeda atau perkiraan kelimpahannya di alam.

Sampel ini digunakan untuk belajar analisis data, bukan untuk menentukan apakah jamur sungguhan aman dimakan. Anda akan membandingkan tiga cara menampilkan bagian dari keseluruhan:

- Diagram lingkaran 🥧
- Diagram donat 🍩
- Diagram waffle 🧇

> 💡 Gunakan contoh ggplot2 dalam pelajaran ini untuk menjelajahi dataset jamur. Repositori [Charticulator milik Microsoft](https://github.com/microsoft/charticulator) telah diarsipkan; tutorial historisnya bukan jalur belajar yang wajib atau masih dipelihara.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Kenali jamur Anda 🍄

Mulai R di direktori pelajaran ini dengan `ggplot2` dan `dplyr` yang sudah terpasang; lihat [panduan penyiapan dan validasi R](../README.md). Sampel jamur hipotetis ini digunakan untuk belajar analisis, bukan untuk mengidentifikasi jamur dengan aman atau menentukan apakah jamur dapat dimakan. Mari impor datanya:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Sebuah tabel ditampilkan dengan data yang bagus untuk dianalisis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Kolom-kolom tersebut menggambarkan kategori dalam bentuk teks. Untuk membuat plot proporsi, hitung baris dalam setiap kategori; Anda tidak perlu memberikan angka sembarang pada nama kategori. `names()` menampilkan nama kolom, bukan tipe datanya. Secara default, `read.csv()` mengubah tanda hubung pada nama kolom menjadi titik, itulah sebabnya kode menggunakan `cap.color` alih-alih `cap-color`:

```r
names(mushrooms)
```

Hasilnya:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Kelompokkan baris berdasarkan kolom `class` , lalu gunakan `n()` untuk menghitung sampel dalam setiap kelompok:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Cetak ringkasan baru `grouped`; baris asli di `mushrooms` tetap tersedia:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Jika Anda mengikuti urutan yang ditampilkan dalam tabel ini untuk membuat label kategori kelas, Anda dapat membuat diagram lingkaran. 

## Diagram lingkaran!

Sebuah **diagram lingkaran** membagi lingkaran menjadi irisan yang sebanding dengan jumlah. Kedua kelas membentuk keseluruhan yang terdiri dari 8.124 sampel: 51,8% dapat dimakan dan 48,2% beracun. Letakkan tabel di samping diagram agar pembaca tidak perlu memperkirakan nilai dari sudut irisan.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, diagram lingkaran yang menunjukkan proporsi data ini berdasarkan dua kelas jamur tersebut. Urutan label sangat penting, terutama di sini, jadi pastikan untuk memeriksa urutan saat larik label dibuat!

![diagram lingkaran](../../../../../translated_images/id/pie1-wb.685df063673751f4.webp)

## Diagram donat!

Diagram lingkaran yang sedikit lebih menarik secara visual adalah diagram donat, yaitu diagram lingkaran dengan lubang di tengahnya. Mari kita lihat data menggunakan metode ini.

Perhatikan berbagai habitat tempat jamur tumbuh:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Hasilnya:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Di sini, Anda mengelompokkan data berdasarkan habitat. Ada 7 habitat yang tercantum, jadi gunakan semuanya sebagai label untuk diagram donat:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![diagram donat](../../../../../translated_images/id/donut-wb.34e6fb275da9d834.webp)

Kode ini hanya menggunakan ggplot2: kolom bertumpuk menjadi cincin dalam koordinat polar. Label diambil dari kolom habitat yang sama dengan jumlahnya.

Untuk tujuh kategori, diagram batang horizontal berlabel sering kali lebih mudah digunakan untuk membandingkan daripada irisan. Sertakan tabel jumlah habitat di samping diagram mana pun agar nilainya tetap tersedia tanpa bergantung pada warna.

Setelah mengetahui cara mengelompokkan data dan menampilkannya sebagai diagram lingkaran atau donat, Anda dapat menjelajahi jenis diagram lainnya. Cobalah diagram waffle, cara lain untuk menjelajahi kuantitas.

## Diagram waffle!

Diagram waffle menampilkan proporsi sebagai kisi persegi. Kita dapat membuatnya menggunakan ggplot2 yang sudah dimuat, tanpa memasang paket lain saat menganalisis.

Pilih segmen data untuk dikelompokkan:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Buat diagram waffle dengan membuat label, lalu mengelompokkan data:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Metode sisa terbesar dimulai dengan petak bilangan bulat, lalu membagikan petak yang tersisa kepada pecahan terbesar. Jumlah 1.000 petak adalah 100%; proporsi tiap kategori berbeda kurang dari satu petak dari nilai tepatnya. Nama warna dipasangkan dengan kategori, bukan berdasarkan urutan pengurutan tertentu.

![diagram waffle](../../../../../translated_images/id/waffle.aaa75c5337735a6e.webp)

Anda telah mencoba tiga cara untuk menampilkan bagian dari keseluruhan. Sebelum memilih salah satunya, pastikan kategori tidak saling tumpang tindih dan jumlahnya sama dengan total yang dinyatakan. Sediakan jumlah yang tepat dan gunakan diagram batang jika perbandingan presisi lebih penting daripada tampilan bagian terhadap keseluruhan.

## 🚀 Tantangan

Gunakan ggplot2 untuk membandingkan jumlah kategori yang sama dalam diagram lingkaran dan diagram batang. Pertahankan konsistensi label dan warna kategori, lalu jelaskan diagram mana yang memudahkan perbandingan selisih kecil.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Tinjauan & Belajar Mandiri

Terkadang tidak jelas kapan sebaiknya menggunakan diagram lingkaran, donat, atau waffle. Berikut beberapa artikel untuk dibaca tentang topik ini:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Lakukan riset untuk mencari informasi lebih lanjut tentang keputusan yang sulit ini.

## Tugas

[Coba di Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->