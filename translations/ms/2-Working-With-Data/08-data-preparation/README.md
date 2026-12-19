# Bekerja dengan Data: Penyediaan Data

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Penyediaan Data - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuiz Sebelum Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Bergantung pada sumbernya, data mentah mungkin mengandungi ketidakselarasan yang akan menimbulkan cabaran dalam analisis dan pemodelan. Dengan kata lain, data ini boleh dikategorikan sebagai “kotor” dan perlu dibersihkan. Pelajaran ini memfokuskan teknik untuk membersihkan dan mengubah data bagi menangani cabaran seperti data yang hilang, tidak tepat atau tidak lengkap. Topik yang dibincangkan dalam pelajaran ini akan menggunakan Python dan pustaka Pandas dan akan [ditunjukkan dalam buku nota](notebook.ipynb) dalam direktori ini.

Gunakan keperluan Python pada akar projek dan jalankan dari direktori pelajaran ini. Buku nota ini sengaja mencetuskan `TypeError` semasa menjumlahkan tatasusunan yang mengandungi `None`; baca penjelasannya, kemudian teruskan ke sel seterusnya. Sel tunggal ini ditandakan `raises-exception` untuk pengesahan terhad. Sel latihan yang hanya mengandungi komen dan TODO terakhir ialah tugasan pelajar, bukannya penyelesaian yang telah siap.

Tetapkan lajur yang telah diisi secara eksplisit, contohnya `df['age'] = df['age'].fillna(df['age'].median())`. Jangan gunakan `df['age'].fillna(..., inplace=True)`: mengubah suai Series yang dipilih tidak mengemas kini induknya dengan boleh dipercayai, khususnya dengan Copy-on-Write pandas. Isi ke hadapan/dan isi ke belakang menggunakan `.ffill()` dan `.bfill()`; gunakan hanya apabila susunan baris mempunyai hubungan yang bermakna.

Bagi pendua hampir serupa, `.str.strip()` hanya memangkas bahagian hujung; `.str.replace(r'\s+', ' ', regex=True).str.strip()` juga meruntuhkan ruang putih dalaman. Nama yang sepadan ialah calon untuk disemak, **bukannya ID orang yang unik**. Buku nota ini menandakan calon dan mengekalkan ID serta rekod pembelian yang berbeza, bukannya memadam orang secara senyap.

## Objektif pembelajaran dan prasyarat

Selepas pelajaran 07, anda akan memeriksa nilai yang hilang, memilih dan memberikan justifikasi bagi strategi pembersihan, serta membezakan rekod pendua daripada kemungkinan nama yang dikongsi. Persekitaran Python akar projek menyediakan pustaka yang diperlukan; akaun perkhidmatan tidak diperlukan. Kekalkan nilai asal dan terangkan setiap transformasi supaya orang lain boleh menyemak keputusan anda.

## Kepentingan membersihkan data

- **Mudah digunakan dan digunakan semula**: Apabila data disusun dan dinormalkan dengan betul, data lebih mudah dicari, digunakan dan dikongsi dengan orang lain.

- **Ketekalan**: Sains data sering memerlukan kita bekerja dengan lebih daripada satu set data, yang mungkin perlu digabungkan walaupun berasal daripada sumber yang berbeza. Memastikan setiap set data mempunyai penyeragaman yang sama akan memastikan data itu kekal berguna apabila semuanya digabungkan menjadi satu set data.

- **Kualiti model**: Pembersihan yang sesuai boleh meningkatkan kualiti model; imputasi atau pemadaman yang tidak berasas juga boleh menimbulkan bias. Sesuaikan prapemprosesan yang dipelajari menggunakan data latihan sahaja, dan nilai kesannya, bukannya menganggap setiap langkah pembersihan pasti membantu.

## Matlamat dan strategi pembersihan yang lazim

- **Meneroka set data**: Penerokaan data, yang dibincangkan dalam [pelajaran kemudian](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) boleh membantu anda menemukan data yang perlu dibersihkan. Memerhatikan nilai dalam set data secara visual boleh membentuk jangkaan tentang rupa bahagian selebihnya, atau memberikan gambaran tentang masalah yang boleh diselesaikan. Penerokaan boleh melibatkan pertanyaan asas, visualisasi dan pensampelan.

-  **Pemformatan**: Bergantung pada sumbernya, cara data dipersembahkan mungkin tidak konsisten. Hal ini boleh menimbulkan masalah ketika mencari dan mewakilkan nilai, kerana nilai itu kelihatan dalam set data tetapi tidak diwakilkan dengan betul dalam visualisasi atau hasil pertanyaan. Masalah pemformatan yang lazim melibatkan ruang putih, tarikh dan jenis data. Penyelesaian masalah pemformatan biasanya terpulang kepada orang yang menggunakan data tersebut. Contohnya, piawaian bagi cara tarikh dan nombor dipersembahkan mungkin berbeza mengikut negara. 

- **Penduaan**: Baris berulang boleh terjadi akibat import berulang yang tidak disengajakan, peristiwa berulang yang sah atau cantuman satu-ke-banyak. Tentukan maksud satu rekod sebelum memadam apa-apa. Semak pengecam dan jumlah untuk membezakan rekod pendua daripada nilai berulang.

- **Data yang Hilang**: Data yang hilang boleh menyebabkan ketidaktepatan serta hasil yang lemah atau berat sebelah. Kadangkala masalah ini boleh diselesaikan dengan "memuat semula" data, mengisi nilai yang hilang menggunakan pengiraan dan kod seperti Python, atau sekadar memadam nilai serta data yang berkaitan. Terdapat banyak sebab data mungkin hilang, dan tindakan yang diambil untuk menangani nilai yang hilang ini mungkin bergantung pada cara dan sebab data itu hilang pada mulanya. 

## Meneroka maklumat DataFrame
>
> **Matlamat pembelajaran:** Pada akhir subseksyen ini, anda sepatutnya selesa mencari maklumat umum tentang data yang disimpan dalam DataFrame pandas.

Sebaik sahaja anda memuatkan data ke dalam pandas, kemungkinan besar data itu akan berada dalam DataFrame(rujuk [pelajaran](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) terdahulu untuk gambaran keseluruhan yang terperinci). Namun, jika set data dalam DataFrame anda mempunyai 60,000 baris dan 400 lajur, bagaimana anda boleh mula memahami data yang sedang anda kendalikan? Mujurlah, [pandas](https://pandas.pydata.org/) menyediakan beberapa alat mudah untuk melihat maklumat keseluruhan tentang DataFrame dengan cepat, selain baris pertama dan terakhirnya.

Untuk meneroka fungsi ini, kita akan mengimport pustaka scikit-learn Python dan menggunakan set data ikonik: **set data Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |panjang sepal (sm)|lebar sepal (sm)|panjang petal (sm)|lebar petal (sm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Sebagai permulaan, kaedah `info()` digunakan untuk mencetak ringkasan kandungan yang terdapat dalam `DataFrame`. Mari kita lihat set data ini untuk mengetahui kandungannya:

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

Daripada sini, kita tahu bahawa set data *Iris* mempunyai 150 entri dalam empat lajur tanpa entri null. Semua data disimpan sebagai nombor titik apung 64-bit.

- **DataFrame.head()**: Seterusnya, untuk menyemak kandungan sebenar `DataFrame`, kita menggunakan kaedah `head()` . Mari lihat rupa beberapa baris pertama `iris_df` kita:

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

- **DataFrame.tail()**: Sebaliknya, untuk menyemak beberapa baris terakhir `DataFrame`, kita menggunakan kaedah `tail()` :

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

> **Kesimpulan:** Dengan melihat metadata tentang maklumat dalam DataFrame atau beberapa nilai pertama dan terakhirnya sahaja, anda boleh memperoleh gambaran segera tentang saiz, bentuk dan kandungan data yang sedang anda kendalikan.

## Mengendalikan Data yang Hilang
>
> **Matlamat pembelajaran:** Pada akhir subseksyen ini, anda sepatutnya tahu cara menggantikan atau membuang nilai null daripada DataFrame.

Banyak set data mengandungi nilai yang hilang. Cara anda mengendalikannya boleh menjejaskan analisis anda dan keputusan yang dibuat berdasarkannya.

Satu penanda yang telah anda lihat ialah `NaN`, atau Bukan Nombor. Ini ialah nilai titik apung khas yang lazim digunakan oleh pandas untuk mewakili pemerhatian berangka yang hilang.

Penanda nilai yang hilang bergantung pada dtype: lajur titik apung lazimnya menggunakan `NaN`, lajur datetime menggunakan `NaT`, dan jenis pandas yang membenarkan nilai null boleh menggunakan `pd.NA`. Python `None` juga boleh muncul dalam lajur object atau ditukar menjadi penanda nilai hilang bagi lajur itu. Gunakan `isna()`/`notna()` dan bukannya membandingkan nilai secara langsung dengan penanda ini, dan periksa dtype sebelum memilih operasi.

Terokai `NaN` dan `None` dalam buku nota [pelajaran ini](notebook.ipynb). Yang disengajakan `TypeError` menunjukkan tatasusunan objek NumPy, bukannya tingkah laku setiap operasi pengurangan pandas.

- **Mengesan nilai null**: Dalam `pandas`, kaedah `isnull()` dan `notnull()` ialah kaedah utama anda untuk mengesan data null. Kedua-duanya mengembalikan topeng Boolean bagi data anda. Kita akan menggunakan `numpy` untuk nilai `NaN` :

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

Perhatikan hasilnya dengan teliti. Sifar ialah nombor yang sah, bukannya nilai yang hilang. Rentetan kosong `''` juga dianggap sebagai nilai yang hadir di sini. Jika sumber anda menggunakan rentetan kosong untuk bermaksud "tidak diketahui", catatkan konvensyen itu dan tukarkannya secara eksplisit kepada penanda nilai hilang sebelum analisis.

Sekarang, mari kita terbalikkan pendekatan ini dan gunakan kaedah tersebut dengan cara yang lebih menyerupai penggunaannya dalam amalan. Anda boleh menggunakan topeng Boolean secara langsung sebagai ``Series`` atau ``DataFrame`` indeks, yang berguna apabila cuba bekerja dengan nilai (yang hilang atau hadir) .

> **Kesimpulan**: Kedua-dua kaedah `isnull()` dan `notnull()` menghasilkan keputusan yang serupa apabila digunakan dalam `DataFrame`s: kaedah ini memaparkan hasil dan indeks hasil tersebut, yang akan sangat membantu anda ketika mengendalikan data.

- **Menggugurkan nilai null**: pandas boleh membuang entri yang hilang daripada `Series` atau baris dan lajur daripada `DataFrame`. Saiz set data sahaja tidak cukup alasan untuk memadam data: pertimbangkan dahulu sebab nilai itu hilang dan sama ada pemadamannya akan memesongkan hasil anda. Untuk melihat operasi ini, kembali ke `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Sebelum menetapkan hasilnya semula, `example1.dropna()` memilih nilai yang sama seperti `example1[example1.notnull()]`. Menetapkan hasil itu menggantikan pemboleh ubah kita dengan Series yang telah ditapis; label indeks yang tinggal masih 0 dan 2.

Oleh sebab `DataFrame`mempunyai dua dimensi, terdapat lebih banyak pilihan untuk menggugurkan data.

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

(Adakah anda perasan bahawa pandas menaik taraf dua lajur kepada jenis apung untuk menampung `NaN`?)

Anda tidak boleh menggugurkan satu nilai daripada `DataFrame`, jadi anda perlu menggugurkan keseluruhan baris atau lajur. Bergantung pada perkara yang anda lakukan, anda mungkin mahu melakukan salah satu daripadanya, maka pandas menyediakan pilihan untuk kedua-duanya. Oleh sebab dalam sains data lajur biasanya mewakili pemboleh ubah dan baris mewakili pemerhatian, kemungkinan besar anda akan menggugurkan baris data; tetapan lalai bagi `dropna()` ialah menggugurkan semua baris yang mengandungi sebarang nilai null:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Jika perlu, anda boleh menggugurkan nilai NA daripada lajur. Gunakan `axis=1` untuk berbuat demikian:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Perhatikan bahawa tindakan ini boleh menggugurkan banyak data yang mungkin ingin anda simpan, khususnya dalam set data yang lebih kecil. Bagaimana jika anda hanya mahu menggugurkan baris atau lajur yang mengandungi beberapa nilai null atau bahkan semua nilai null? Anda menentukan tetapan itu dalam `dropna` dengan parameter `how` dan `thresh` .

Secara lalai, `how='any'`. Gunakan `help(example2.dropna)` untuk memeriksa pilihan yang tersedia. Menetapkan `how='all'` hanya menggugurkan baris atau lajur yang nilainya semuanya hilang. Mari tambahkan lajur yang keseluruhannya tiada nilai pada contoh kita:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parameter `thresh` memberikan kawalan yang lebih terperinci: anda menetapkan bilangan nilai *bukan null* yang perlu dimiliki oleh baris atau lajur untuk dikekalkan:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Di sini, baris pertama dan terakhir telah digugurkan kerana masing-masing hanya mengandungi dua nilai bukan null.

- **Mengisi nilai null**: Bergantung pada set data anda, kadangkala lebih masuk akal untuk mengisi nilai null dengan nilai yang sah daripada menggugurkannya. Anda boleh menggunakan `isnull` untuk melakukan perkara ini di tempat, tetapi tindakan itu boleh memakan masa, terutamanya jika terdapat banyak nilai yang perlu diisi. Memandangkan ini tugas yang lazim dalam sains data, pandas menyediakan `fillna`, yang mengembalikan salinan `Series` atau `DataFrame` dengan nilai yang hilang digantikan dengan nilai pilihan anda. Mari cipta satu lagi contoh `Series` untuk melihat cara ini berfungsi dalam amalan.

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

Anda boleh mengisi semua entri null dengan satu nilai, seperti `0`:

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

Anda boleh **mengisi ke hadapan** nilai null, iaitu menggunakan nilai sah terakhir untuk mengisi nilai null:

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

Anda juga boleh **mengisi ke belakang** untuk menyebarkan nilai sah seterusnya ke belakang bagi mengisi nilai null:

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

Bagi `DataFrame`, anda boleh menentukan `axis` yang akan digunakan untuk mengisi nilai yang hilang. Menggunakan `example2` sekali lagi:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Perhatikan bahawa apabila nilai sebelumnya tidak tersedia untuk pengisian ke hadapan, nilai null itu kekal.

Ini ialah demonstrasi mekanikal, bukannya saranan untuk menyalin nilai antara lajur yang tidak berkaitan. Mengisi suhu yang hilang daripada lajur populasi bersebelahan tidak membawa makna. Gunakan pengisian ke hadapan hanya apabila susunan dan makna pemerhatian menyokongnya.

> **Inti pati:** Terdapat pelbagai cara untuk menangani nilai yang hilang dalam set data anda. Strategi khusus yang anda gunakan (sama ada menghapuskannya, menggantikannya, atau cara anda menggantikannya) harus ditentukan oleh ciri khusus data tersebut. Anda akan semakin mahir menangani nilai yang hilang apabila semakin kerap mengendalikan dan menggunakan set data.

## Menghapuskan data pendua

> **Matlamat pembelajaran:** Pada akhir subseksyen ini, anda sepatutnya boleh mengenal pasti dan menghapuskan nilai pendua daripada DataFrame.

Selain data yang hilang, anda akan sering menemui data pendua dalam set data dunia sebenar. Mujurlah, `pandas` menyediakan cara mudah untuk mengesan dan menghapuskan entri pendua.

- **Mengenal pasti pendua: `duplicated`**: Anda boleh mengenal pasti nilai pendua dengan mudah menggunakan kaedah `duplicated` dalam pandas, yang mengembalikan topeng Boolean untuk menunjukkan sama ada entri dalam `DataFrame` merupakan pendua kepada entri terdahulu. Mari cipta satu lagi contoh `DataFrame` untuk melihat cara ini berfungsi.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |huruf|nombor|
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

- **Menggugurkan pendua: `drop_duplicates`:** hanya mengembalikan salinan data yang semua nilai `duplicated` nya ialah `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Kedua-dua `duplicated` dan `drop_duplicates` secara lalai menganggap semua lajur, tetapi anda boleh menentukan supaya kedua-duanya hanya memeriksa subset lajur dalam `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Inti pati:** Siasat rekod pendua sebelum menghapuskannya. Transaksi, ukuran atau nama yang berulang mungkin sah. Tentukan kunci rekod dan semak kesannya terhadap jumlah; dokumentasikan sebarang baris yang dihapuskan.


## 🚀 Cabaran

Semua bahan yang dibincangkan disediakan sebagai [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Selain itu, terdapat latihan selepas setiap bahagian; cubalah!

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Ulasan & Pembelajaran Kendiri

Terdapat banyak cara untuk meneroka dan mendekati penyediaan data bagi analisis dan pemodelan, dan pembersihan data ialah langkah penting yang memerlukan pengalaman amali. Cuba cabaran daripada Kaggle ini untuk meneroka teknik yang tidak dibincangkan dalam pelajaran ini.

- [Cabaran Pembersihan Data: Menghuraikan Tarikh](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Cabaran Pembersihan Data: Menskala dan Menormalkan Data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Tugasan

[Menilai Data daripada Borang](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->