# Bekerja dengan Data: Persiapan Data

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Persiapan Data - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuis Pra-Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Bergantung pada sumbernya, data mentah mungkin mengandung ketidakkonsistenan yang akan menimbulkan tantangan dalam analisis dan pemodelan. Dengan kata lain, data ini dapat dikategorikan sebagai “kotor” dan perlu dibersihkan. Pelajaran ini berfokus pada teknik untuk membersihkan dan mengubah data guna menangani masalah data yang hilang, tidak akurat, atau tidak lengkap. Topik dalam pelajaran ini akan menggunakan Python dan pustaka Pandas, serta akan [diperagakan di notebook](notebook.ipynb) dalam direktori ini.

Gunakan persyaratan Python di root dan jalankan dari direktori pelajaran ini. Notebook ini sengaja memunculkan `TypeError` saat menjumlahkan array yang berisi `None`; baca penjelasannya, lalu lanjutkan ke sel berikutnya. Sel tunggal ini diberi tag `raises-exception` untuk validasi terbatas. Sel latihan yang hanya berisi komentar dan TODO terakhir tetap menjadi tugas siswa, bukan solusi yang sudah diselesaikan.

Tetapkan kolom yang sudah terisi secara eksplisit, misalnya `df['age'] = df['age'].fillna(df['age'].median())`. Jangan gunakan `df['age'].fillna(..., inplace=True)`: mengubah Series yang dipilih tidak selalu memperbarui induknya dengan andal, terutama dengan pandas Copy-on-Write. Pengisian ke depan/dan pengisian ke belakang menggunakan `.ffill()` dan `.bfill()`; gunakan hanya jika urutan baris memiliki hubungan yang bermakna.

Untuk data yang hampir duplikat, `.str.strip()` hanya memangkas bagian ujung; `.str.replace(r'\s+', ' ', regex=True).str.strip()` juga merapatkan spasi internal. Nama yang cocok merupakan kandidat untuk ditinjau, **bukan ID orang yang unik**. Notebook menandai kandidat dan mempertahankan ID serta catatan pembelian yang berbeda, alih-alih menghapus orang secara diam-diam.

## Tujuan pembelajaran dan prasyarat

Setelah pelajaran 07, Anda akan memeriksa nilai yang hilang, memilih dan menjelaskan strategi pembersihan, serta membedakan catatan duplikat dari kemungkinan nama yang sama. Lingkungan Python di root menyediakan pustaka yang diperlukan; akun layanan tidak dibutuhkan. Pertahankan nilai asli dan jelaskan setiap transformasi agar orang lain dapat meninjau keputusan Anda.

## Pentingnya membersihkan data

- **Kemudahan penggunaan dan penggunaan ulang**: Jika data diatur dan dinormalisasi dengan benar, data akan lebih mudah dicari, digunakan, dan dibagikan kepada orang lain.

- **Konsistensi**: Ilmu data sering kali mengharuskan kita bekerja dengan lebih dari satu kumpulan data, yang perlu digabungkan meskipun berasal dari sumber yang berbeda. Memastikan setiap kumpulan data memiliki standardisasi yang sama akan menjaga kegunaannya saat semuanya digabungkan menjadi satu kumpulan data.

- **Kualitas model**: Pembersihan yang tepat dapat meningkatkan kualitas model; imputasi atau penghapusan yang tidak beralasan juga dapat menimbulkan bias. Lakukan pemrosesan awal yang dipelajari hanya pada data pelatihan, lalu evaluasi dampaknya alih-alih berasumsi bahwa setiap langkah pembersihan selalu membantu.

## Tujuan dan strategi umum pembersihan

- **Menjelajahi kumpulan data**: Eksplorasi data, yang dibahas dalam [pelajaran selanjutnya](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) dapat membantu Anda menemukan data yang perlu dibersihkan. Mengamati nilai dalam kumpulan data secara visual dapat membentuk ekspektasi tentang seperti apa bagian lainnya, atau memberikan gambaran mengenai masalah yang dapat diatasi. Eksplorasi dapat mencakup kueri dasar, visualisasi, dan pengambilan sampel.

-  **Pemformatan**: Bergantung pada sumbernya, penyajian data mungkin tidak konsisten. Hal ini dapat menimbulkan masalah saat mencari dan merepresentasikan nilai, yang terlihat dalam kumpulan data tetapi tidak direpresentasikan dengan benar dalam visualisasi atau hasil kueri. Masalah pemformatan yang umum mencakup penanganan spasi kosong, tanggal, dan tipe data. Penanganan masalah pemformatan biasanya menjadi tanggung jawab orang yang menggunakan data tersebut. Misalnya, standar penyajian tanggal dan angka dapat berbeda di setiap negara. 

- **Duplikasi**: Baris berulang dapat terjadi akibat impor berulang yang tidak disengaja, peristiwa berulang yang sah, atau penggabungan one-to-many. Tentukan terlebih dahulu apa yang direpresentasikan oleh satu catatan sebelum menghapus apa pun. Periksa pengenal dan jumlah total untuk membedakan catatan duplikat dari nilai yang berulang.

- **Data yang Hilang**: Data yang hilang dapat menyebabkan ketidakakuratan serta hasil yang lemah atau bias. Terkadang, masalah ini dapat diatasi dengan "memuat ulang" data, mengisi nilai yang hilang melalui komputasi dan kode seperti Python, atau cukup menghapus nilai beserta data terkait. Ada banyak alasan mengapa data bisa hilang, dan tindakan yang diambil untuk mengatasinya dapat bergantung pada bagaimana dan mengapa data tersebut hilang sejak awal. 

## Menjelajahi informasi DataFrame
>
> **Tujuan pembelajaran:** Di akhir subbagian ini, Anda diharapkan dapat menemukan informasi umum tentang data yang tersimpan dalam pandas DataFrame.

Setelah memuat data ke pandas, kemungkinan besar data tersebut akan berada dalam sebuah DataFrame(lihat [pelajaran sebelumnya](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) untuk tinjauan mendetail). Namun, jika kumpulan data dalam DataFrame Anda memiliki 60.000 baris dan 400 kolom, bagaimana Anda mulai memahami data yang sedang Anda kerjakan? Untungnya, [pandas](https://pandas.pydata.org/) menyediakan beberapa alat praktis untuk melihat informasi umum tentang DataFrame dengan cepat, selain melihat beberapa baris pertama dan terakhir.

Untuk menjelajahi fungsi ini, kita akan mengimpor pustaka Python scikit-learn dan menggunakan kumpulan data yang ikonis: **kumpulan data Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |panjang sepal (cm)|lebar sepal (cm)|panjang petal (cm)|lebar petal (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Sebagai langkah awal, `info()` metode digunakan untuk mencetak ringkasan isi yang terdapat dalam sebuah `DataFrame`. Mari kita lihat kumpulan data ini untuk mengetahui isinya:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Dari sini, kita mengetahui bahwa kumpulan data *Iris* memiliki 150 entri dalam empat kolom tanpa entri null. Semua data disimpan sebagai angka floating-point 64-bit.

- **DataFrame.head()**: Selanjutnya, untuk memeriksa isi aktual `DataFrame`tersebut, kita menggunakan `head()` metode. Mari kita lihat seperti apa beberapa baris pertama dari `iris_df` kumpulan data kita:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Sebaliknya, untuk memeriksa beberapa baris terakhir dari `DataFrame`tersebut, kita menggunakan `tail()` metode:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Intinya:** Hanya dengan melihat metadata informasi dalam DataFrame atau beberapa nilai pertama dan terakhirnya, Anda dapat langsung memperoleh gambaran tentang ukuran, bentuk, dan isi data yang sedang Anda tangani.

## Menangani Data yang Hilang
>
> **Tujuan pembelajaran:** Di akhir subbagian ini, Anda diharapkan mengetahui cara mengganti atau menghapus nilai null dari DataFrame.

Banyak kumpulan data mengandung nilai yang hilang. Cara Anda menanganinya dapat memengaruhi analisis sekaligus keputusan yang didasarkan padanya.

Salah satu penanda yang sudah Anda lihat adalah `NaN`, atau Not a Number. Ini adalah nilai floating-point khusus yang umum digunakan pandas untuk merepresentasikan pengamatan numerik yang hilang.

Penanda nilai yang hilang bergantung pada dtype: kolom floating-point biasanya menggunakan `NaN`, kolom tanggal-waktu menggunakan `NaT`, dan tipe pandas yang dapat bernilai null dapat menggunakan `pd.NA`. Python `None` juga dapat muncul dalam kolom object atau dikonversi menjadi penanda nilai hilang untuk kolom tersebut. Gunakan `isna()`/`notna()` alih-alih membandingkan nilai secara langsung dengan penanda ini, dan periksa dtype sebelum memilih operasi.

Jelajahi `NaN` dan `None` dalam [notebook](notebook.ipynb)pelajaran ini. Contoh yang sengaja dibuat `TypeError` menunjukkan array object NumPy, bukan perilaku setiap operasi reduksi pandas.

- **Mendeteksi nilai null**: Di `pandas`, metode `isnull()` dan `notnull()` merupakan metode utama Anda untuk mendeteksi data null. Keduanya menghasilkan mask Boolean atas data Anda. Kita akan menggunakan `numpy` untuk nilai `NaN` :

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Perhatikan hasilnya dengan saksama. Nol adalah angka yang valid, bukan nilai yang hilang. String kosong `''` juga dianggap sebagai nilai yang ada di sini. Jika sumber data Anda menggunakan string kosong untuk berarti "tidak diketahui", catat konvensi tersebut dan ubah secara eksplisit menjadi penanda nilai hilang sebelum analisis.

Sekarang, mari kita balik proses ini dan menggunakan metode tersebut dengan cara yang lebih mirip penerapan dalam praktik. Anda dapat menggunakan mask Boolean secara langsung sebagai ``Series`` atau ``DataFrame`` indeks, yang dapat berguna saat mencoba bekerja dengan nilai hilang (atau nilai yang ada) secara terpisah.

> **Intinya**: Metode `isnull()` dan `notnull()` menghasilkan hasil serupa saat digunakan dalam `DataFrame`s: metode tersebut menampilkan hasil dan indeks hasilnya, yang akan sangat membantu saat Anda mengolah data.

- **Menghapus nilai null**: pandas dapat menghapus entri yang hilang dari sebuah `Series` atau baris dan kolom dari sebuah `DataFrame`. Ukuran kumpulan data saja tidak cukup untuk membenarkan penghapusan: pertimbangkan terlebih dahulu alasan hilangnya nilai dan apakah penghapusan akan membuat hasil Anda bias. Untuk melihat operasinya, kembali ke `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Sebelum menetapkan kembali hasilnya, `example1.dropna()` memilih nilai yang sama dengan `example1[example1.notnull()]`. Menetapkan hasilnya akan mengganti variabel kita dengan Series yang sudah difilter; label indeks yang tersisa tetap 0 dan 2.

Karena `DataFrame`memiliki dua dimensi, lebih banyak opsi tersedia untuk menghapus data.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Apakah Anda melihat bahwa pandas menaikkan tipe dua kolom menjadi float agar dapat menampung `NaN`?)

Anda tidak dapat menghapus satu nilai dari sebuah `DataFrame`, jadi Anda harus menghapus seluruh baris atau kolom. Bergantung pada pekerjaan yang Anda lakukan, Anda mungkin ingin menghapus salah satunya, dan pandas menyediakan opsi untuk keduanya. Karena dalam ilmu data kolom umumnya merepresentasikan variabel dan baris merepresentasikan pengamatan, kemungkinan besar Anda akan menghapus baris data; pengaturan default untuk `dropna()` adalah menghapus semua baris yang berisi nilai null:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Jika perlu, Anda dapat menghapus nilai NA dari kolom. Gunakan `axis=1` untuk melakukannya:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Perhatikan bahwa cara ini dapat menghapus banyak data yang mungkin ingin Anda pertahankan, terutama dalam kumpulan data yang lebih kecil. Bagaimana jika Anda hanya ingin menghapus baris atau kolom yang berisi beberapa atau bahkan semua nilai null? Anda menentukan pengaturan tersebut dalam `dropna` dengan parameter `how` dan `thresh` .

Secara default, `how='any'`. Gunakan `help(example2.dropna)` untuk memeriksa opsi yang tersedia. Pengaturan `how='all'` hanya menghapus baris atau kolom yang semua nilainya hilang. Mari tambahkan kolom yang seluruh nilainya hilang ke contoh kita:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parameter `thresh` memberi Anda kendali yang lebih terperinci: Anda menetapkan jumlah nilai *yang tidak null* yang harus dimiliki baris atau kolom agar tetap dipertahankan:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Di sini, baris pertama dan terakhir telah dihapus karena masing-masing hanya berisi dua nilai yang tidak null.

- **Mengisi nilai null**: Bergantung pada dataset Anda, terkadang lebih masuk akal untuk mengisi nilai null dengan nilai yang valid daripada menghapusnya. Anda dapat menggunakan `isnull` untuk melakukannya langsung, tetapi itu bisa merepotkan, terutama jika ada banyak nilai yang harus diisi. Karena ini merupakan tugas yang sangat umum dalam ilmu data, pandas menyediakan `fillna`, yang mengembalikan salinan dari `Series` atau `DataFrame` dengan nilai yang hilang diganti dengan nilai pilihan Anda. Mari buat contoh lain `Series` untuk melihat cara kerjanya dalam praktik.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Anda dapat mengisi semua entri null dengan satu nilai, seperti `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Anda dapat **mengisi ke depan** nilai null, yaitu menggunakan nilai valid terakhir untuk mengisi nilai null:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Anda juga dapat **mengisi ke belakang** untuk meneruskan nilai valid berikutnya ke belakang guna mengisi nilai null:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Untuk sebuah `DataFrame`, Anda dapat menentukan `axis` yang digunakan untuk mengisi nilai yang hilang. Gunakan `example2` lagi:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Perhatikan bahwa jika tidak ada nilai sebelumnya untuk pengisian ke depan, nilai null tetap ada.

Ini adalah demonstrasi mekanis, bukan rekomendasi untuk menyalin nilai antar kolom yang tidak berkaitan. Mengisi suhu yang hilang dari kolom populasi di sebelahnya tidak akan bermakna. Lakukan pengisian ke depan hanya jika urutan dan makna pengamatan memang membenarkannya.

> **Intinya:** Ada beberapa cara untuk menangani nilai yang hilang dalam dataset Anda. Strategi khusus yang Anda gunakan (menghapusnya, menggantinya, atau bahkan cara menggantinya) harus ditentukan berdasarkan karakteristik data tersebut. Semakin sering Anda menangani dan berinteraksi dengan dataset, semakin baik pemahaman Anda tentang cara menangani nilai yang hilang.

## Menghapus data duplikat

> **Tujuan pembelajaran:** Di akhir subbagian ini, Anda diharapkan mampu mengidentifikasi dan menghapus nilai duplikat dari DataFrame.

Selain data yang hilang, Anda akan sering menjumpai data duplikat dalam dataset dunia nyata. Untungnya, `pandas` menyediakan cara mudah untuk mendeteksi dan menghapus entri duplikat.

- **Mengidentifikasi duplikat: `duplicated`**: Anda dapat dengan mudah menemukan nilai duplikat menggunakan metode `duplicated` di pandas, yang mengembalikan mask Boolean yang menunjukkan apakah suatu entri dalam `DataFrame` merupakan duplikat dari entri sebelumnya. Mari buat contoh lain `DataFrame` untuk melihat cara kerjanya.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |huruf|angka|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Menghapus duplikat: `drop_duplicates`:** cukup mengembalikan salinan data yang semua nilai `duplicated` -nya `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Keduanya, `duplicated` dan `drop_duplicates` secara default memeriksa semua kolom, tetapi Anda dapat menentukan agar keduanya hanya memeriksa sebagian kolom dalam `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Intinya:** Periksa catatan duplikat sebelum menghapusnya. Transaksi, pengukuran, atau nama yang berulang mungkin saja sah. Tentukan kunci catatan dan periksa dampaknya terhadap total; dokumentasikan setiap baris yang dihapus.


## 🚀 Tantangan

Semua materi yang dibahas tersedia sebagai [Notebook Jupyter](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Selain itu, terdapat latihan setelah setiap bagian; cobalah kerjakan!

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Tinjauan & Belajar Mandiri

Ada banyak cara untuk menemukan dan melakukan persiapan data untuk analisis dan pemodelan, dan membersihkan data merupakan langkah penting yang membutuhkan pengalaman langsung. Cobalah tantangan dari Kaggle berikut untuk mengeksplorasi teknik yang tidak dibahas dalam pelajaran ini.

- [Tantangan Pembersihan Data: Mengurai Tanggal](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Tantangan Pembersihan Data: Menskalakan dan Menormalkan Data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Tugas

[Mengevaluasi Data dari Formulir](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->