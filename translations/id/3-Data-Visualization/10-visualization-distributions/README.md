# Memvisualisasikan Distribusi

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Memvisualisasikan Distribusi - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Pada pelajaran sebelumnya, Anda menyelidiki nilai rentang sayap yang mencurigakan dan membandingkan kategori burung berdasarkan panjangnya. Di sini Anda akan menjelajahi distribusi pengukuran pada spesies yang tercantum. Nilai yang mencurigakan perlu diselidiki; pencilan tidak otomatis merupakan kesalahan.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Jelajahi dataset burung

Cara lain untuk menggali data adalah dengan melihat distribusinya, atau bagaimana data tersusun sepanjang suatu sumbu. Misalnya, mungkin Anda ingin mengetahui distribusi umum rentang sayap maksimum atau massa tubuh maksimum burung di Minnesota dalam dataset ini. 

Mari temukan beberapa fakta tentang distribusi data dalam dataset ini. Di _notebook.ipynb_ file di direktori akar folder pelajaran ini, impor Pandas, Matplotlib, dan data Anda:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Secara umum, Anda dapat melihat dengan cepat bagaimana data terdistribusi menggunakan diagram pencar seperti pada pelajaran sebelumnya:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![panjang maksimum per ordo](../../../../translated_images/id/scatter-wb.9d98b0ed7f0388af.webp)

Setiap titik mewakili panjang maksimum satu spesies dalam sentimeter, dikelompokkan berdasarkan ordo biologis. Untuk melihat berapa banyak spesies yang masuk ke setiap rentang pengukuran, gunakan histogram.

## Menggunakan histogram

Sebuah **histogram** membagi nilai numerik ke dalam interval yang disebut **bin**, lalu menghitung jumlah pengamatan di setiap interval. Tidak seperti diagram batang untuk kategori bernama, sumbu horizontalnya mengikuti skala numerik. Di sini, `kind='hist'` membuat histogram massa tubuh maksimum; setiap baris menghitung satu spesies, bukan satu individu burung.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribusi seluruh dataset](../../../../translated_images/id/dist1-wb.0d0cac82e2974fbb.webp)

Sebagian besar spesies yang tercantum memiliki massa tubuh maksimum di bawah 2.000 g. Coba gunakan 30 bin, bukan 10, untuk melihat detail yang lebih halus. Pilihan bin mengubah tampilan, bukan pengamatan yang mendasarinya:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribusi seluruh dataset dengan parameter bin yang lebih besar](../../../../translated_images/id/dist2-wb.2c0a7a3499b2fbf5.webp)

Distribusi lengkapnya **miring ke kanan**: sebagian besar pengamatan berada di sisi nilai rendah, dengan ekor panjang menuju massa yang lebih besar. Untuk mempelajari spesies yang lebih kecil, pilih subset—tetapi jelaskan filternya dengan gamblang, karena grafik baru tidak lagi mewakili semua spesies.

Pilih spesies dengan massa tubuh maksimum lebih dari 1 g dan kurang dari 60 g, lalu gunakan 40 bin:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histogram yang difilter](../../../../translated_images/id/dist3-wb.64b88db7f9780200.webp)

✅ Untuk kembali ke distribusi lengkap, buat plot `birds['MaxBodyMass']` alih-alih `filteredBirds['MaxBodyMass']`. Memilih kolom dan memfilter baris adalah operasi yang berbeda.

Histogram juga menawarkan beberapa penyempurnaan warna dan label yang menarik untuk dicoba:

Sebuah **histogram 2D** membagi dua sumbu numerik menjadi bin berbentuk persegi panjang. Warna setiap persegi panjang menunjukkan jumlah pengamatan yang berada dalam pasangan rentang tersebut. Bandingkan massa tubuh maksimum dalam gram dengan panjang maksimum dalam sentimeter:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Bilah warna menunjukkan jumlah spesies, bukan kekuatan korelasi. Periksa lokasi pengelompokan pengamatan, lalu pastikan apakah hubungan yang tampak tetap ada dengan pilihan bin yang berbeda.

![plot 2D](../../../../translated_images/id/2D-wb.ae22fdd33936507a.webp)

Histogram biasanya cocok untuk data numerik. Bagaimana jika Anda perlu melihat distribusi berdasarkan data teks? 

## Jelajahi distribusi dalam dataset menggunakan data teks 

Dataset ini juga memuat informasi yang baik tentang kategori burung, genus, spesies, dan familinya, serta status konservasinya. Mari telusuri informasi konservasi ini. Bagaimana distribusi burung berdasarkan status konservasinya?

> ✅ Dalam dataset, beberapa akronim digunakan untuk menjelaskan status konservasi. Akronim ini berasal dari [Kategori Daftar Merah IUCN](https://www.iucnredlist.org/), organisasi yang mencatat status spesies.
> 
> - CR: Kritis
> - EN: Terancam Punah
> - EX: Punah
> - LC: Risiko Rendah
> - NT: Hampir Terancam
> - VU: Rentan

Kelompokkan rentang sayap minimum numerik berdasarkan status konservasi. Gunakan tepi bin yang sama untuk setiap kelompok agar jumlahnya dapat dibandingkan. Di sini kami **menumpuk** jumlahnya: tinggi total menunjukkan jumlah seluruh spesies dalam bin tersebut. Sebaliknya, **tumpang tindih**, menggambar batang transparan satu di atas yang lain tanpa menjumlahkan tingginya. Sumbu y menunjukkan jumlah, bukan rentang sayap atau massa.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![penggabungan rentang sayap dan konservasi](../../../../translated_images/id/histogram-conservation-wb.3c40450eb072c14d.webp)

Sampel yang difilter memiliki 179 spesies LC, 10 NT, 3 VU, dan 1 EN; EX dan CR tidak memiliki pengamatan. Karena itu, jumlah mentah sebagian besar mencerminkan kelompok LC, bukan bukti bahwa rentang sayap memprediksi status konservasi. Bandingkan proporsi atau gunakan filter lain sebelum membuat klaim. Ilustrasi historis di atas dibuat sebelum versi yang menggunakan bin bersama dan batang bertumpuk; grafik Anda saat ini seharusnya memiliki label dan jumlah yang ditentukan dalam kode.

## Plot kepadatan

Sebuah **estimasi kepadatan kernel (KDE)** menggambar perkiraan halus distribusi numerik. Sumbu vertikalnya menunjukkan kepadatan probabilitas, bukan jumlah: luas di bawah kurva yang dinormalisasi adalah 1. Ini tidak berkaitan dengan kepadatan populasi burung, yang memerlukan jumlah individu burung per satuan luas.

Untuk menggunakan plot kepadatan, kenali pustaka plotting baru, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Setelah memuat Seaborn, cobalah plot kepadatan dasar:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Plot kepadatan](../../../../translated_images/id/density1.8801043bd4af2567.webp)

Kurva ini merangkum nilai rentang sayap minimum yang sama seperti histogram, tetapi tingginya tidak dapat dibandingkan langsung dengan batang jumlah. Seperti yang [dijelaskan dokumentasi Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , penghalusan dapat menyembunyikan struktur atau meluas melewati batas yang valid. Pengamatan yang tidak biasa menjadi alasan untuk menyelidiki data, bukan alasan otomatis untuk menghapusnya.

Sekarang perkirakan distribusi massa tubuh maksimum. Ini memperkirakan kepadatan dari pengamatan asli; ini tidak menghaluskan tinggi histogram yang sudah ada:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![garis massa tubuh yang halus](../../../../translated_images/id/density2.8e7647257060ff54.webp)

Lebar **bandwidth** mengontrol penghalusan. Nilai yang lebih kecil `bw_adjust` menampilkan variasi lokal yang lebih banyak; nilai yang lebih besar menghasilkan penghalusan yang lebih kuat. Tidak ada pengaturan yang otomatis lebih akurat:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![garis massa tubuh yang kurang halus](../../../../translated_images/id/density3.84ae27da82f31e6b.webp)

✅ Baca tentang parameter yang tersedia untuk jenis plot ini dan bereksperimenlah!

Bandingkan distribusi massa tubuh berdasarkan ordo biologis. Dengan `common_norm=False`, kurva setiap kelompok memiliki luas 1, sehingga Anda membandingkan bentuk, bukan ukuran kelompok. Sertakan tabel jumlah di samping plot untuk menunjukkan banyaknya data yang mendukung setiap kurva:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![massa tubuh per ordo](../../../../translated_images/id/density4.e9d6c033f15c500f.webp)

Anda juga dapat membandingkan dua variabel. Estimasi kepadatan kernel (KDE) memerlukan cukup banyak pengamatan yang bervariasi. Tampilkan semua spesies sebagai titik, tetapi perkirakan kepadatan hanya untuk kelompok dengan setidaknya lima pengamatan dan kovarians nonsingular (variasi di kedua arah). Pengamanan untuk tujuan pembelajaran ini tidak menjamin keandalan statistik.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![beberapa kepadatan, ditumpangkan](../../../../translated_images/id/multi.56548caa9eae8d0f.webp)

Tiga pengamatan Rentan dan satu pengamatan Terancam Punah tetap terlihat sebagai titik, bukan kontur kepadatan yang tidak andal. Teliti apakah sampel yang lebih besar dapat mendukung pengelompokan yang tampak sebelum menafsirkannya.

## 🚀 Tantangan

Temukan contoh penggunaan histogram di bidang lain. Pengukuran apa yang ditampilkan, apa yang dihitung oleh setiap bin, dan bagaimana lebar bin memengaruhi cerita yang disampaikan? Grafik yang lebih rumit tidak otomatis lebih bermanfaat.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Tinjauan & Belajar Mandiri

Dalam pelajaran ini, Anda menggunakan Matplotlib dan mulai bekerja dengan Seaborn untuk membuat grafik yang lebih canggih. Cari tahu tentang `kdeplot` di Seaborn, yaitu "kurva kepadatan probabilitas kontinu dalam satu dimensi atau lebih". Bacalah [dokumentasi](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) untuk memahami cara kerjanya.

## Tugas

[Terapkan keterampilan Anda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->