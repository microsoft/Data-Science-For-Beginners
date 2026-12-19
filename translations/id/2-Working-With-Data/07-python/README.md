# Bekerja dengan Data: Python dan Perpustakaan Pandas

| ![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                Bekerja Dengan Python - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_                |

[![Video Pengantar](../../../../translated_images/id/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Sementara basis data menawarkan cara yang sangat efisien untuk menyimpan data dan mengkueri mereka menggunakan bahasa kueri, cara pengolahan data yang paling fleksibel adalah menulis program Anda sendiri untuk memanipulasi data. Dalam banyak kasus, melakukan kueri basis data akan menjadi cara yang lebih efektif. Namun dalam beberapa kasus ketika pengolahan data yang lebih kompleks diperlukan, hal itu tidak dapat dilakukan dengan mudah menggunakan SQL. 
Pengolahan data dapat diprogram dalam bahasa pemrograman apa pun, tetapi ada bahasa tertentu yang lebih tinggi tingkatnya dengan respect terhadap bekerja dengan data. Ilmuwan data biasanya lebih menyukai salah satu dari bahasa berikut:

* **[Python](https://www.python.org/)**, bahasa pemrograman serbaguna yang sering dianggap sebagai salah satu pilihan terbaik bagi pemula karena kesederhanaannya. Python memiliki banyak pustaka tambahan yang dapat membantu Anda menyelesaikan berbagai masalah praktis, seperti mengekstrak data dari arsip ZIP atau mengubah gambar menjadi skala abu-abu. Selain untuk ilmu data, Python juga sering digunakan untuk pengembangan web. 
* **[R](https://www.r-project.org/)** adalah bahasa dan lingkungan pemrograman yang dirancang untuk komputasi statistik dan grafika. Repositori paket CRAN menyediakan banyak alat untuk analisis.
* **[Julia](https://julialang.org/)** adalah bahasa serbaguna yang dirancang untuk komputasi numerik berkinerja tinggi. Kinerja bergantung pada implementasi dan beban kerja, bukan hanya pada bahasanya.

Dalam pelajaran ini, kita akan fokus menggunakan Python untuk pengolahan data sederhana. Kita akan mengasumsikan pemahaman dasar terhadap bahasa tersebut. Jika Anda ingin tur yang lebih mendalam tentang Python, Anda dapat merujuk pada salah satu sumber berikut:

* [Belajar Python dengan Cara Menyenangkan menggunakan Grafis Turtle dan Fraktal](https://github.com/shwars/pycourse) - Kursus pengantar cepat berbasis GitHub ke Pemrograman Python
* [Mulailah Langkah Pertama Anda dengan Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Jalur Pembelajaran di [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Data dapat datang dalam berbagai bentuk. Dalam pelajaran ini, kita akan mempertimbangkan tiga bentuk data - **data tabular**, **teks** dan **gambar**.

Kita akan fokus pada beberapa contoh pengolahan data, daripada memberi Anda gambaran lengkap dari semua perpustakaan terkait. Ini memungkinkan Anda mendapatkan ide utama tentang apa yang mungkin dilakukan, dan memberi Anda pemahaman tentang di mana menemukan solusi untuk masalah Anda kapan pun Anda membutuhkannya.

> **Nasihat yang paling berguna**. Ketika Anda perlu melakukan operasi tertentu pada data yang tidak Anda ketahui caranya, coba cari di internet. [Stackoverflow](https://stackoverflow.com/) biasanya berisi banyak contoh kode berguna dalam Python untuk banyak tugas tipikal. 



## [Kuis pra-ceramah](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Tujuan pembelajaran dan prasyarat

Anda akan menyelaraskan Series berdasarkan indeks, memfilter dan mengelompokkan DataFrames, menangani hitungan berindeks waktu, serta mengekstrak ko-kemunculan istilah sederhana. Dasar-dasar Python dan persyaratan di root merupakan prasyarat. Jalankan notebook dari direktori pelajaran ini; gunakan input sintetis historis lokal/sebelum mencoba data eksternal opsional.

## Data Tabular dan Dataframes

Anda sudah pernah bertemu data tabular ketika kita berbicara tentang basis data relasional. Ketika Anda memiliki banyak data, dan data tersebut terkandung dalam banyak tabel berbeda yang terhubung, memang sangat masuk akal untuk menggunakan SQL untuk bekerja dengan data tersebut. Namun, ada banyak kasus ketika kita memiliki tabel data, dan kita perlu mendapatkan **pemahaman** atau **wawasan** tentang data ini, seperti distribusi, korelasi antara nilai, dll. Dalam ilmu data, ada banyak kasus ketika kita perlu melakukan beberapa transformasi data asli, diikuti dengan visualisasi. Kedua langkah tersebut dapat dilakukan dengan mudah menggunakan Python.

Ada dua perpustakaan paling berguna di Python yang dapat membantu Anda menangani data tabular:

* **[Pandas](https://pandas.pydata.org/)** memungkinkan Anda memanipulasi yang disebut **Dataframes**, yang serupa dengan tabel relasional. Anda dapat memiliki kolom bernama, dan melakukan berbagai operasi pada baris, kolom dan dataframe secara umum. 
* **[Numpy](https://numpy.org/)** adalah perpustakaan untuk bekerja dengan **tensor**, yaitu **array** multi-dimensi. Array memiliki nilai tipe yang sama di bawahnya, dan lebih sederhana daripada dataframe, namun menawarkan operasi matematika lebih banyak, dan menghasilkan overhead lebih sedikit.

Ada juga beberapa perpustakaan lain yang harus Anda ketahui:

* **[Matplotlib](https://matplotlib.org/)** adalah perpustakaan yang digunakan untuk visualisasi data dan menggambar grafik
* **[SciPy](https://www.scipy.org/)** adalah perpustakaan dengan beberapa fungsi ilmiah tambahan. Kita sudah pernah bertemu dengan perpustakaan ini ketika membahas probabilitas dan statistik

Berikut adalah potongan kode yang biasanya Anda gunakan untuk mengimpor perpustakaan tersebut pada awal program Python Anda:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas berpusat pada beberapa konsep dasar.

### Series 

**Series** adalah urutan nilai, mirip dengan list atau array numpy. Perbedaan utama adalah series juga memiliki **indeks**, dan saat kita melakukan operasi pada series (misalnya, menambahkan mereka), indeks diperhitungkan. Indeks bisa sesederhana nomor baris integer (indeks ini digunakan secara default saat membuat series dari list atau array), atau bisa memiliki struktur kompleks, seperti interval tanggal.

> **Catatan**: Ada beberapa kode pengantar Pandas dalam notebook yang menyertainya [`notebook.ipynb`](notebook.ipynb). Kita hanya menguraikan sebagian contoh di sini, dan Anda tentu dipersilakan untuk memeriksa notebook lengkapnya.

Pertimbangkan contoh: kita ingin menganalisis penjualan tempat es krim kita. Mari kita buat series angka penjualan (jumlah barang terjual setiap hari) untuk periode waktu tertentu:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Plot Deret Waktu](../../../../translated_images/id/timeseries-1.80de678ab1cf727e.webp)

Sekarang misalkan setiap minggu kami mengadakan pesta untuk teman-teman, dan kami membawa tambahan 10 paket es krim untuk pesta. Kita bisa membuat series lain, diindeks berdasarkan minggu, untuk menunjukkan hal tersebut:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Ketika kita menambahkan dua series bersama-sama, kita mendapatkan total jumlah:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Plot Deret Waktu](../../../../translated_images/id/timeseries-2.aae51d575c55181c.webp)

> **Catatan** bahwa `items_sold + additional_items` akan menghasilkan `NaN` (*Bukan Angka*) pada tanggal yang tidak ada dalam `additional_items`. pandas menyelaraskan kedua Series berdasarkan label tanggalnya. Di sini `fill_value=0` tepat karena tidak adanya entri mingguan berarti nol paket tambahan, bukan jumlah penjualan yang tidak diketahui.

Dengan deret waktu, kita juga dapat **mengambil sampel ulang** series dengan interval waktu berbeda. Misalnya, misalkan kita ingin menghitung volume penjualan rata-rata bulanan. Kita dapat menggunakan kode berikut:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Rata-Rata Deret Waktu Bulanan](../../../../translated_images/id/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame pada dasarnya adalah kumpulan series dengan indeks yang sama. Kita dapat menggabungkan beberapa series menjadi satu DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Ini akan membuat tabel horizontal seperti ini:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Kita juga dapat menggunakan Series sebagai kolom, dan menentukan nama kolom menggunakan kamus:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Ini akan memberi kita tabel seperti ini:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Catatan** bahwa kita juga dapat memperoleh layout tabel ini dengan mentransposisikan tabel sebelumnya, misalnya dengan menulis 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Di sini `.T` berarti operasi mentransposisikan DataFrame, yaitu menukar baris dan kolom, dan operasi `rename` memungkinkan kita mengganti nama kolom agar sesuai dengan contoh sebelumnya.

Berikut adalah beberapa operasi terpenting yang dapat kita lakukan pada DataFrame:

**Seleksi kolom**. Kita dapat memilih kolom individual dengan menulis `df['A']` - operasi ini mengembalikan sebuah Series. Kita juga dapat memilih subset kolom ke DataFrame lain dengan menulis `df[['B','A']]` - ini mengembalikan DataFrame lain.

**Menyaring** hanya baris tertentu berdasarkan kriteria. Misalnya, untuk meninggalkan hanya baris dengan kolom `A` lebih besar dari 5, kita dapat menulis `df[df['A']>5]`.

> **Catatan**: Cara kerja penyaringan adalah sebagai berikut. Ekspresi `df['A']<5` mengembalikan series boolean, yang menunjukkan apakah ekspresi bernilai `True` atau `False` untuk setiap elemen series asli `df['A']`. Ketika series boolean digunakan sebagai indeks, ia mengembalikan subset baris dalam DataFrame. Jadi tidak memungkinkan menggunakan ekspresi boolean Python sembarangan, misalnya menulis `df[df['A']>5 and df['A']<7]` akan salah. Sebagai gantinya, Anda harus menggunakan operasi khusus `&` pada series boolean, menulis `df[(df['A']>5) & (df['A']<7)]` (*tanda kurung sangat penting di sini*).

**Membuat kolom baru yang dapat dihitung**. Kita dapat dengan mudah membuat kolom baru yang dapat dihitung pada DataFrame kita dengan menggunakan ekspresi intuitif seperti ini:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Contoh ini menghitung divergensi A dari nilai rata-ratanya. Sebenarnya yang terjadi di sini adalah kita menghitung sebuah series, lalu menetapkan series ini ke sisi kiri, membuat kolom lain. Oleh karena itu, kita tidak dapat menggunakan operasi apa pun yang tidak kompatibel dengan series, misalnya kode di bawah ini salah:

```python
# Kode salah -> df['ADescr'] = "Low" jika df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- Hasil salah
``` 

Contoh terakhir, walaupun secara sintaksis benar, memberikan hasil yang salah, karena menetapkan panjang series `B` ke semua nilai dalam kolom, bukan panjang dari elemen individual seperti yang kita maksud.

Jika kita perlu menghitung ekspresi kompleks seperti ini, kita dapat menggunakan fungsi `apply`. Contoh terakhir dapat ditulis seperti berikut:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# atau
df['LenB'] = df['B'].apply(len)
```

Setelah operasi di atas, kita akan berakhir dengan DataFrame berikut:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Memilih baris berdasarkan nomor** dapat dilakukan menggunakan konstruk `iloc`. Misalnya, untuk memilih 5 baris pertama dari DataFrame:

```python
df.iloc[:5]
```

**Pengelompokan** sering digunakan untuk mendapatkan hasil mirip dengan *pivot table* di Excel. Misalkan kita ingin menghitung nilai rata-rata kolom `A` untuk setiap nilai `LenB` tertentu. Lalu kita dapat mengelompokkan DataFrame kita berdasarkan `LenB`, dan memanggil `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Jika kita perlu menghitung rata-rata dan jumlah elemen dalam grup, maka kita dapat menggunakan fungsi `aggregate` yang lebih kompleks:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Ini memberi kita tabel berikut:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Mendapatkan Data

Kita telah melihat cara membuat Series dan DataFrame dari objek Python. Data juga dapat berasal dari file CSV. Dari direktori pelajaran ini, muat dataset madu yang disertakan dengan:

```python
df = pd.read_csv('../../data/honey.csv')
```

Kita akan melihat lebih banyak contoh pemuatan data, termasuk mengambil dari situs web eksternal, di bagian "Challenge"


### Mencetak dan Membuat Grafik

Seorang Data Scientist sering harus mengeksplorasi data, oleh karena itu penting untuk dapat memvisualisasikannya. Ketika DataFrame besar, seringkali kita hanya ingin memastikan bahwa kita melakukan semuanya dengan benar dengan mencetak beberapa baris pertama. Ini dapat dilakukan dengan memanggil `df.head()`. Jika Anda menjalankannya dari Jupyter Notebook, itu akan mencetak DataFrame dalam bentuk tabel yang rapi.

Kita juga telah melihat penggunaan fungsi `plot` untuk memvisualisasikan beberapa kolom. Meskipun `plot` sangat berguna untuk banyak tugas, dan mendukung banyak jenis grafik yang berbeda melalui parameter `kind=`, Anda selalu dapat menggunakan pustaka `matplotlib` mentah untuk membuat grafik yang lebih kompleks. Kita akan membahas visualisasi data secara detail dalam pelajaran kursus terpisah.

Ikhtisar ini mencakup konsep paling penting dari Pandas, namun perpustakaannya sangat kaya, dan tidak ada batasan untuk apa yang dapat Anda lakukan dengannya! Sekarang mari kita terapkan pengetahuan ini untuk memecahkan masalah spesifik.

## 🚀 Tantangan 1: Menganalisis Penyebaran COVID

Pertama, telusuri **kasus COVID-19 historis yang dilaporkan**, dengan menggunakan cuplikan data Johns Hopkins CSSE yang disertakan untuk periode **22 Januari–15 Juni 2020**. Repositori [sumber](https://github.com/CSSEGISandData/COVID-19) berhenti memperbarui setiap hari pada 10 Maret 2023. Ini adalah jumlah yang dilaporkan, bukan jumlah seluruh infeksi atau data pemantauan terkini. Notebook mencetak rentang tanggalnya dan membaca data referensi populasi lokal, sehingga analisis bawaan dapat dijalankan tanpa koneksi internet.

Karena kita ingin menunjukkan cara menangani data, kami mengundang Anda untuk membuka [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) dan membacanya dari atas ke bawah. Anda juga dapat menjalankan sel-sel, dan melakukan beberapa tantangan yang kami tinggalkan untuk Anda di akhir.

![Penyebaran COVID](../../../../translated_images/id/covidspread.f3d131c4f1d260ab.webp)

> Jika Anda tidak tahu cara menjalankan kode di Jupyter Notebook, lihat [artikel ini](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Bekerja dengan Data Tidak Terstruktur

Meskipun data seringkali datang dalam bentuk tabel, dalam beberapa kasus kita perlu menangani data yang kurang terstruktur, misalnya, teks atau gambar. Dalam kasus ini, untuk menerapkan teknik pemrosesan data yang telah kita lihat di atas, kita perlu **mengekstrak** data terstruktur. Berikut beberapa contohnya:

* Mengekstrak kata kunci dari teks dan melihat seberapa sering kata kunci tersebut muncul
* Menggunakan jaringan saraf untuk mengekstrak informasi tentang objek dalam gambar
* Mengekstrak dimensi gambar atau label objek, sambil memeriksa izin dan ketidakpastian

## 🚀 Tantangan 2: Menganalisis Makalah COVID

Latih pemrosesan teks menggunakan delapan **abstrak rekaan** yang disematkan dalam notebook. Kumpulan data uji kecil berlisensi repositori ini membuat latihan bawaan dapat direproduksi tanpa unduhan besar. Ini bukan korpus biomedis sungguhan dan tidak dapat digunakan untuk mendukung rekomendasi pengobatan.

Jalur data nyata opsional menggunakan versi historis dari [dataset CORD-19](https://github.com/allenai/cord19). Rilis terakhirnya adalah **2 Juni 2022**, dengan lebih dari satu juta makalah terindeks menurut pengelolanya. Dapatkan `metadata.csv` dari petunjuk rilis resmi atau Kaggle (pendaftaran mungkin diperlukan), tinjau lisensi dataset dan masing-masing makalah, lalu atur `CORD19_METADATA` ke jalur file CSV lokal. Catat URL sumber, tanggal rilis, ukuran dalam byte, dan digest SHA-256. Arsip lengkap terakhir tercantum sebesar **18,7 GB**; hindari mengunduh teks lengkap hanya untuk mendapatkan metadata. Tidak ada unduhan eksternal yang dilakukan secara otomatis.

Kedua jalur memerlukan `abstract` dan `publish_time` kolom. Abstrak yang hilang menjadi teks kosong; tanggal yang tidak dapat diurai dilaporkan dan dikecualikan dari analisis berdasarkan tanggal, bukan dari semua hitungan istilah. Notebook menghitung penyebutan kata utuh dan menghasilkan matriks **ko-kemunculan nonnegatif 11 × 7**. Ko-penyebutan bukan bukti bahwa suatu obat mengobati kondisi; negasi, bias publikasi, dan perubahan volume publikasi juga penting. Hitungan bulan Januari tidak dihapus agar grafik tampak lebih mulus.

Buka [`notebook-papers.ipynb`](notebook-papers.ipynb) dan baca dari atas ke bawah. Anda juga dapat menjalankan sel-sel, dan melakukan beberapa tantangan yang kami tinggalkan untuk Anda di akhir.

![Perawatan Medis COVID](../../../../translated_images/id/covidtreat.b2ba59f57ca45fbc.webp)

## Memproses Data Gambar

Baru-baru ini, model AI yang sangat kuat telah dikembangkan yang memungkinkan kita memahami gambar. Ada banyak tugas yang dapat diselesaikan menggunakan jaringan neural yang telah dilatih sebelumnya, atau layanan cloud. Beberapa contohnya termasuk:

* **Klasifikasi gambar** menetapkan gambar ke kategori yang telah ditentukan.
* **Deteksi objek** menemukan objek dan memprediksi kategorinya.
* **Deteksi wajah** menemukan wajah; hal ini berbeda dengan mengidentifikasi seseorang dan tidak menentukan emosi, identitas gender, atau usianya.

Ini adalah konsep opsional, bukan keharusan untuk menyediakan layanan cloud. [pelajaran visi komputer AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) menyediakan jalur konseptual tambahan. Kursus ini tetap menggunakan ilmu data klasik dan Azure Machine Learning untuk latihan cloud pada bagian selanjutnya.

**Catatan layanan (ditinjau Desember 2026):** Face API memiliki [dokumentasi atribut](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) yang menyatakan bahwa kemampuan emosi dan gender telah dihentikan, sedangkan kemampuan terkait usia dibatasi. Jangan mengikuti lokakarya lama yang menjanjikan inferensi tanpa batas. Periksa [ikhtisar terkini](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) serta [kebijakan akses terbatas](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) sebelum mempertimbangkan layanan biometrik. Fitur pengenalan memiliki persyaratan kelayakan dan persetujuan. Dapatkan persetujuan yang sesuai, minimalkan masa penyimpanan, dan hindari menyimpulkan keadaan internal seseorang dari penampilannya.

## Kesimpulan

Baik Anda sudah memiliki data terstruktur atau tidak terstruktur, menggunakan Python Anda dapat melakukan semua langkah yang terkait dengan pemrosesan dan pemahaman data. Ini mungkin cara paling fleksibel dalam pemrosesan data, dan itulah alasan mengapa sebagian besar data scientist menggunakan Python sebagai alat utama mereka. Mempelajari Python secara mendalam mungkin ide yang baik jika Anda serius dalam perjalanan data science Anda!

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Ulasan & Belajar Mandiri

**Buku**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Sumber Daya Online**

* Resmi [10 menit mengenal Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Dokumentasi tentang Visualisasi Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Pembelajaran Mesin untuk Pemula: menyiapkan data untuk regresi](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) menghubungkan tabel dan plot ini dengan prediksi klasik; ini bersifat pelengkap, bukan pengganti pelajaran ini.

### Hasil Penyiapan dan Referensi

Gunakan bagian root [panduan instalasi](../../INSTALLATION.md) dan persyaratan, lalu jalankan notebook Python dari direktori pelajaran ini. Tidak ada notebook yang menginstal paket. Contoh pengelompokan dasar memilih kolom numerik `A` dan `DivA` secara eksplisit; jumlah grup adalah sembilan. `ME` adalah frekuensi resampling akhir bulan. Jalur COVID dan synthetic-papers tidak memerlukan jaringan.

Opsional [notebook R](R/notebook.ipynb) menggunakan kernel R dan `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, serta `repr` paket. Jalankan dari `R`; notebook ini menggunakan data yang dihasilkan dan tidak divalidasi melalui eksekusi Python. Instal dependensi R di luar notebook dengan mengikuti petunjuk lingkungan R Anda.

Dengan `Rscript` dan keenam paket tersebut sudah tersedia, jalankan gerbang validasi tanpa instalasi dari root repositori:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Runner hanya menggunakan pustaka standar Python untuk mengekstrak setiap sel kode R tanpa perubahan, lalu memanggil `Rscript --vanilla` dengan notebook ini `R` direktori sebagai direktori kerjanya. Runner memeriksa tanggal tahun kabisat, 52 penambahan hari Minggu, penanganan nilai yang hilang, rata-rata bulanan, rata-rata grup/jumlah, dan lima plot PDF satu halaman. Ekspresi ggplot yang terlihat dicetak secara eksplisit, sesuai dengan perilaku tampilan notebook. Runner tidak pernah mengerjakan latihan, memasang paket, atau mengedit notebook.

Artefak disimpan dalam direktori unik di bawah `2-Working-With-Data/tests/artifacts`; gunakan `--output-dir <directory>` untuk memilih root artefak lain. Jika R atau paket tidak tersedia, sistem melaporkan **BLOCKED** dengan status bukan nol, bukan sebagai keberhasilan. Eksekusi memiliki batas waktu 180 detik. Pengujian struktural dapat dijalankan tanpa R menggunakan `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, tetapi pengujian tersebut **tidak** membuktikan bahwa contoh R dapat dijalankan.

**Belajar Python**

* [Belajar Python dengan Cara Menyenangkan menggunakan Turtle Graphics dan Fraktal](https://github.com/shwars/pycourse)
* [Ambil Langkah Pertama Anda dengan Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Jalur Pembelajaran di [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Tugas

[Lakukan studi data yang lebih rinci untuk tantangan di atas](assignment.md)

## Kredit

Pelajaran ini ditulis dengan ♥️ oleh [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->