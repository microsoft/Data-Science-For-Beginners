# Memvisualisasikan Perkadaran

|![ Nota lakaran oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ms/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Memvisualisasikan Perkadaran - _Nota lakaran oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, anda akan memvisualisasikan **perkadaran**: bilangan kategori dibahagikan dengan jumlah pemerhatian. Set data cendawan Agaricus/Lepiota mengandungi 8,124 sampel hipotesis dengan 23 lajur. Bilangan baris bukanlah bilangan spesies yang berbeza atau anggaran kelimpahannya di alam semula jadi.

Sampel ini digunakan untuk mempelajari analisis data, bukan untuk menentukan sama ada cendawan sebenar selamat dimakan. Anda akan membandingkan tiga cara untuk memaparkan bahagian daripada keseluruhan:

- Carta pai 🥧
- Carta donat 🍩
- Carta waffle 🧇

> 💡 Gunakan contoh ggplot2 dalam pelajaran ini untuk meneroka set data cendawan. Repositori [Charticulator](https://github.com/microsoft/charticulator) Microsoft telah diarkibkan; tutorial lamanya bukan laluan pembelajaran yang diwajibkan atau diselenggarakan.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Kenali cendawan anda 🍄

Mulakan R dalam direktori pelajaran ini dengan `ggplot2` dan `dplyr` yang telah dipasang; lihat [panduan persediaan dan pengesahan R](../README.md). Sampel cendawan hipotesis ini mengajar analisis, bukannya cara mengenal pasti cendawan dengan selamat atau menentukan kebolehmakannya. Mari import sampel ini:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Satu jadual dipaparkan dengan data yang menarik untuk dianalisis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Lajur-lajur menerangkan kategori menggunakan teks. Untuk memplotkan perkadaran, kira baris dalam setiap kategori; anda tidak perlu memberikan nombor sembarangan kepada nama kategori. `names()` menyenaraikan nama lajur, bukan jenis datanya. Secara lalai, `read.csv()` menukar tanda sempang dalam nama lajur kepada titik, sebab itulah kod menggunakan `cap.color` dan bukannya `cap-color`:

```r
names(mushrooms)
```

Outputnya ialah:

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

Kumpulkan baris mengikut lajur `class` , kemudian gunakan `n()` untuk mengira sampel dalam setiap kumpulan:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Cetak ringkasan baharu `grouped`; baris asal dalam `mushrooms` masih tersedia:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Jika anda mengikut susunan dalam jadual ini untuk membuat label kategori kelas, anda boleh membina carta pai. 

## Pai!

Carta **pai** membahagikan bulatan kepada sektor yang berkadaran dengan bilangan. Kedua-dua kelas membentuk satu keseluruhan yang terdiri daripada 8,124 sampel: 51.8% boleh dimakan dan 48.2% beracun. Letakkan jadual bersebelahan carta supaya pembaca tidak perlu menganggarkan nilai berdasarkan sudut sektor.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, carta pai yang menunjukkan perkadaran data ini mengikut dua kelas cendawan tersebut. Sangat penting untuk menetapkan susunan label dengan betul, terutamanya dalam kes ini, jadi pastikan anda mengesahkan susunan yang digunakan semasa membina tatasusunan label!

![carta pai](../../../../../translated_images/ms/pie1-wb.685df063673751f4.webp)

## Donat!

Carta pai yang agak lebih menarik dari segi visual ialah carta donat, iaitu carta pai yang mempunyai lubang di tengah. Mari lihat data kita menggunakan kaedah ini.

Lihat pelbagai habitat tempat cendawan tumbuh:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Outputnya ialah:

| habitat| bilangan |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Di sini, anda mengumpulkan data mengikut habitat. Terdapat 7 habitat yang disenaraikan, jadi gunakan semua itu sebagai label untuk carta donat anda:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![carta donat](../../../../../translated_images/ms/donut-wb.34e6fb275da9d834.webp)

Kod ini hanya menggunakan ggplot2: lajur bertindan menjadi gelang dalam koordinat kutub. Label diambil daripada lajur habitat yang sama dengan bilangan.

Bagi tujuh kategori, carta bar mendatar berlabel selalunya lebih mudah digunakan untuk membuat perbandingan berbanding sektor. Sertakan jadual bilangan habitat bersama salah satu carta supaya nilainya boleh dirujuk tanpa bergantung pada warna.

Kini setelah anda tahu cara mengumpulkan data dan memaparkannya sebagai carta pai atau donat, anda boleh meneroka jenis carta lain. Cuba carta waffle, iaitu satu lagi cara untuk meneroka kuantiti.

## Waffle!

Carta waffle memaparkan perkadaran sebagai grid petak. Kita boleh membinanya dengan ggplot2 yang telah dimuatkan, tanpa memasang pakej lain semasa analisis.

Pilih segmen data untuk dikumpulkan:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Cipta carta waffle dengan membina label, kemudian mengumpulkan data anda:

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

Kaedah baki terbesar bermula dengan jubin penuh, kemudian memperuntukkan jubin yang berbaki kepada pecahan terbesar. Kesemua 1,000 jubin berjumlah 100%; setiap kategori berbeza kurang daripada satu jubin daripada bahagiannya yang tepat. Nama warna dipadankan dengan kategori, bukannya dengan susunan yang diandaikan.

![carta waffle](../../../../../translated_images/ms/waffle.aaa75c5337735a6e.webp)

Anda telah mencuba tiga cara untuk memaparkan bahagian daripada keseluruhan. Sebelum memilih satu, pastikan kategori tidak bertindih dan jumlah bilangannya sama dengan jumlah yang dinyatakan. Pastikan bilangan tepat boleh dirujuk dan gunakan carta bar apabila perbandingan yang tepat lebih penting daripada paparan bahagian-keseluruhan.

## 🚀 Cabaran

Gunakan ggplot2 untuk membandingkan bilangan kategori yang sama dalam carta pai dan carta bar. Pastikan label dan warna kategori konsisten, kemudian terangkan carta yang memudahkan perbandingan perbezaan kecil.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ulasan & Pembelajaran Kendiri

Kadangkala, tidak jelas bila hendak menggunakan carta pai, donat atau waffle. Berikut ialah beberapa artikel untuk dibaca tentang topik ini:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Buat kajian untuk mendapatkan lebih banyak maklumat tentang pilihan yang sukar ini.

## Tugasan

[Cuba dalam Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->