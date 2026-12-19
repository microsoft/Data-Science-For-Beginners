# Bekerja dengan Data: Python dan Perpustakaan Pandas

| ![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Bekerja Dengan Python - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_                 |

[![Intro Video](../../../../translated_images/ms/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Walaupun pangkalan data menawarkan cara yang sangat cekap untuk menyimpan data dan membuat pertanyaan menggunakan bahasa pertanyaan, cara paling fleksibel untuk pemprosesan data adalah menulis program anda sendiri untuk memanipulasi data. Dalam banyak kes, melakukan pertanyaan pangkalan data adalah cara yang lebih berkesan. Namun dalam beberapa kes apabila pemprosesan data yang lebih kompleks diperlukan, ia tidak boleh dilakukan dengan mudah menggunakan SQL.
Pemprosesan data boleh diprogram dalam mana-mana bahasa pengaturcaraan, tetapi terdapat bahasa tertentu yang lebih tinggi tahapnya dalam hal bekerja dengan data. Ahli sains data biasanya memilih salah satu daripada bahasa berikut:

* **[Python](https://www.python.org/)**, ialah bahasa pengaturcaraan tujuan umum yang sering dianggap sebagai salah satu pilihan terbaik untuk pemula kerana kesederhanaannya. Python mempunyai banyak pustaka tambahan yang boleh membantu anda menyelesaikan pelbagai masalah praktikal, seperti mengekstrak data daripada arkib ZIP atau menukar gambar kepada skala kelabu. Selain sains data, Python juga sering digunakan untuk pembangunan web. 
* **[R](https://www.r-project.org/)** ialah bahasa dan persekitaran pengaturcaraan yang direka untuk pengkomputeran statistik dan grafik. Repositori pakej CRAN menyediakan banyak alat untuk analisis.
* **[Julia](https://julialang.org/)** ialah bahasa tujuan umum yang direka untuk pengkomputeran berangka berprestasi tinggi. Prestasi bergantung pada pelaksanaan dan beban kerja, bukan pada bahasa semata-mata.

Dalam pelajaran ini, kita akan fokus menggunakan Python untuk pemprosesan data yang mudah. Kami akan menganggap anda mempunyai kefahaman asas tentang bahasa ini. Jika anda mahukan pengenalan lebih mendalam tentang Python, anda boleh merujuk salah satu daripada sumber berikut:

* [Belajar Python dengan Cara yang Menyeronokkan menggunakan Grafik Turtle dan Fraktal](https://github.com/shwars/pycourse) - Kursus pengenalan pantas berbasis GitHub ke Pengaturcaraan Python
* [Ambil Langkah Pertama Anda dengan Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Laluan Pembelajaran di [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Data boleh datang dalam pelbagai bentuk. Dalam pelajaran ini, kita akan membincangkan tiga bentuk data - **data tabular**, **teks** dan **imej**.

Kita akan fokus pada beberapa contoh pemprosesan data, daripada memberikan gambaran penuh tentang semua perpustakaan berkaitan. Ini membolehkan anda memahami idea utama tentang apa yang mungkin dilakukan, dan memberikan kefahaman tentang di mana mencari penyelesaian untuk masalah anda apabila diperlukan.

> **Nasihat yang paling berguna**. Apabila anda perlu melakukan operasi tertentu pada data yang anda tidak tahu caranya, cuba cari di internet. [Stackoverflow](https://stackoverflow.com/) biasanya mengandungi banyak contoh kod berguna dalam Python untuk banyak tugas tipikal.



## [Kuiz Pra-ceramah](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Objektif pembelajaran dan prasyarat

Anda akan menjajarkan Series mengikut indeks, menapis dan mengumpulkan DataFrames, mengendalikan kiraan berindeks masa, dan mengekstrak kemunculan bersama istilah yang mudah. Python asas dan keperluan di direktori akar ialah prasyarat. Jalankan notebook dari direktori pelajaran ini; gunakan input sintetik sejarah setempat/sebelum mencuba data luaran pilihan.

## Data Tabular dan Dataframe

Anda sudah pernah bertemu data tabular apabila kita membincangkan pangkalan data berhubung. Apabila anda mempunyai banyak data, dan ia terkandung dalam banyak jadual berhubung yang berbeza, memang masuk akal menggunakan SQL untuk bekerja dengannya. Namun, terdapat banyak kes apabila kita mempunyai jadual data, dan kita perlu mendapatkan **pemahaman** atau **insight** tentang data ini, seperti taburan, korelasi antara nilai, dan sebagainya. Dalam sains data, terdapat banyak kes apabila kita perlu melakukan beberapa transformasi data asal, diikuti dengan visualisasi. Kedua-dua langkah ini boleh dilakukan dengan mudah menggunakan Python.

Terdapat dua perpustakaan yang paling berguna dalam Python yang boleh membantu anda mengendalikan data tabular:

* **[Pandas](https://pandas.pydata.org/)** membolehkan anda memanipulasi yang dikenali sebagai **Dataframes**, yang serupa dengan jadual berhubung. Anda boleh mempunyai lajur bernama, dan melakukan operasi berbeza ke atas baris, lajur dan dataframe secara umum.
* **[Numpy](https://numpy.org/)** adalah perpustakaan untuk bekerja dengan **tensor**, iaitu **array** berbilang dimensi. Array mempunyai nilai jenis asas yang sama, dan ia lebih mudah daripada dataframe, tetapi menawarkan lebih banyak operasi matematik, dan menghasilkan overhead yang lebih rendah.

Terdapat juga beberapa perpustakaan lain yang anda perlu tahu:

* **[Matplotlib](https://matplotlib.org/)** adalah perpustakaan yang digunakan untuk visualisasi data dan melukis graf
* **[SciPy](https://www.scipy.org/)** adalah perpustakaan dengan beberapa fungsi saintifik tambahan. Kami sudah pernah bertemu perpustakaan ini ketika membincangkan kebarangkalian dan statistik

Berikut adalah sebahagian kod yang biasanya anda gunakan untuk mengimport perpustakaan tersebut pada awal program Python anda:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas tertumpu pada beberapa konsep asas.

### Siri

**Siri** adalah deretan nilai, serupa dengan senarai atau array numpy. Perbezaan utama ialah siri juga mempunyai **indeks**, dan apabila kita melakukan operasi ke atas siri (contohnya, menambahnya), indeks diambil kira. Indeks boleh sesederhana nombor baris integer (ia adalah indeks yang digunakan secara lalai ketika membuat siri dari senarai atau array), atau boleh mempunyai struktur kompleks, seperti julat tarikh.

> **Nota**: Terdapat beberapa kod pengenalan Pandas dalam buku nota yang disertakan [`notebook.ipynb`](notebook.ipynb). Kami hanya menggariskan beberapa contoh di sini, dan anda tentunya dialu-alukan untuk melihat buku nota penuh.

Pertimbangkan contoh: kami mahu menganalisis jualan kedai aiskrim kami. Mari kita jana siri nombor jualan (bilangan item yang dijual setiap hari) untuk suatu tempoh masa:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Plot Siri Masa](../../../../translated_images/ms/timeseries-1.80de678ab1cf727e.webp)

Sekarang anggap bahawa setiap minggu kami mengadakan pesta untuk rakan-rakan, dan kami mengambil tambahan 10 pek aiskrim untuk pesta tersebut. Kita boleh buat seri lain, yang diindekskan mengikut minggu, untuk menunjukkan itu:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Apabila kita tambah dua siri bersama, kita dapat jumlah keseluruhan:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Plot Siri Masa](../../../../translated_images/ms/timeseries-2.aae51d575c55181c.webp)

> **Perhatikan** bahawa `items_sold + additional_items` akan menghasilkan `NaN` (*Bukan Nombor*) pada tarikh yang tiada daripada `additional_items`. pandas menjajarkan kedua-dua Series mengikut label tarikhnya. Di sini `fill_value=0` sesuai kerana tiada entri mingguan bermaksud sifar pek tambahan, bukannya bilangan jualan yang tidak diketahui.

Dengan siri masa, kita juga boleh **resample** siri itu dengan selang masa yang berbeza. Contohnya, andaikan kita mahu mengira purata volum jualan bulanan. Kita boleh menggunakan kod berikut:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Purata Siri Masa Bulanan](../../../../translated_images/ms/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame pada asasnya adalah koleksi siri dengan indeks yang sama. Kita boleh menggabungkan beberapa siri menjadi DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Ini akan menghasilkan jadual mendatar seperti ini:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | suka | untuk | guna | Python | dan | Pandas | sangat | banyak |

Kita juga boleh menggunakan Siri sebagai lajur, dan menentukan nama lajur menggunakan kamus:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Ini akan memberikan kita jadual seperti ini:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | Saya   |
| 1   | 2   | suka   |
| 2   | 3   | untuk  |
| 3   | 4   | guna   |
| 4   | 5   | Python |
| 5   | 6   | dan    |
| 6   | 7   | Pandas |
| 7   | 8   | sangat |
| 8   | 9   | banyak |

**Nota** bahawa kita juga boleh mendapatkan susun atur jadual ini dengan transposisi jadual sebelumnya, contohnya dengan menulis 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Di sini `.T` bermaksud operasi transpose DataFrame, iaitu menukar baris dan lajur, dan operasi `rename` membolehkan kita menamakan semula lajur untuk memadankan contoh sebelumnya.

Berikut adalah beberapa operasi paling penting yang boleh kita lakukan pada DataFrames:

**Pemilihan lajur**. Kita boleh memilih lajur individu dengan menulis `df['A']` - operasi ini mengembalikan Siri. Kita juga boleh memilih subset lajur ke DataFrame lain dengan menulis `df[['B','A']]` - ini mengembalikan DataFrame lain.

**Penapisan** hanya baris tertentu melalui kriteria. Contohnya, untuk meninggalkan hanya baris dengan lajur `A` lebih besar dari 5, kita boleh menulis `df[df['A']>5]`.

> **Nota**: Cara penapisan berfungsi adalah seperti berikut. Ekspresi `df['A']<5` mengembalikan siri boolean, yang menunjukkan sama ada ekspresi adalah `True` atau `False` untuk setiap elemen siri asal `df['A']`. Apabila siri boolean digunakan sebagai indeks, ia mengembalikan subset baris dalam DataFrame. Oleh itu, tidak boleh menggunakan ekspresi boolean Python sewenang-wenangnya, contohnya, menulis `df[df['A']>5 and df['A']<7]` adalah salah. Sebaliknya, anda harus menggunakan operasi khas `&` pada siri boolean, menulis `df[(df['A']>5) & (df['A']<7)]` (*kurungan penting di sini*).

**Mencipta lajur baru yang boleh dikira**. Kita boleh dengan mudah mencipta lajur baru yang boleh dikira bagi DataFrame kita dengan menggunakan ekspresi intuitif seperti ini:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Contoh ini mengira divergence A dari nilai puratanya. Apa yang sebenarnya berlaku ialah kita mengira siri, dan kemudian menetapkan siri ini ke sebelah kiri, mewujudkan lajur lain. Oleh itu, kita tidak boleh menggunakan operasi yang tidak serasi dengan siri, contohnya, kod di bawah adalah salah:

```python
# Kod salah -> df['ADescr'] = "Low" jika df['A'] < 5 jika tidak "Hi"
df['LenB'] = len(df['B']) # <- Keputusan salah
``` 

Contoh terakhir, walaupun secara sintaksis betul, memberikan hasil salah, kerana ia menetapkan panjang siri `B` ke semua nilai dalam lajur, dan bukan panjang elemen individu seperti yang dimaksudkan.

Jika kita perlu mengira ekspresi yang kompleks seperti ini, kita boleh menggunakan fungsi `apply`. Contoh terakhir boleh ditulis seperti berikut:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# atau
df['LenB'] = df['B'].apply(len)
```

Selepas operasi di atas, kita akan mendapat DataFrame berikut:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | Saya   | -4.0 | 1    |
| 1   | 2   | suka   | -3.0 | 4    |
| 2   | 3   | untuk  | -2.0 | 2    |
| 3   | 4   | guna   | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | dan    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | sangat | 3.0  | 4    |
| 8   | 9   | banyak | 4.0  | 4    |

**Memilih baris berdasarkan nombor** boleh dilakukan menggunakan konstruk `iloc`. Contohnya, untuk memilih 5 baris pertama dari DataFrame:

```python
df.iloc[:5]
```

**Pengelompokan** sering digunakan untuk mendapatkan hasil yang serupa dengan *pivot tables* dalam Excel. Andaikan kita mahu mengira nilai purata lajur `A` untuk setiap bilangan tertentu `LenB`. Kemudian kita boleh mengelompokkan DataFrame kita berdasarkan `LenB`, dan memanggil `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Jika kita perlu mengira purata dan bilangan elemen dalam kumpulan, maka kita boleh menggunakan fungsi `aggregate` yang lebih kompleks:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Ini memberikan kita jadual berikut:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Mendapatkan Data

Kita telah melihat cara membina Series dan DataFrames daripada objek Python. Data juga boleh diperoleh daripada fail CSV. Dari direktori pelajaran ini, muatkan set data madu yang disertakan dengan:

```python
df = pd.read_csv('../../data/honey.csv')
```

Kita akan melihat lebih banyak contoh pemuatan data, termasuk pengambilan daripada laman web luaran, dalam bahagian "Cabaran"


### Mencetak dan Melukis

Seorang Saintis Data selalunya perlu meneroka data, jadi adalah penting untuk dapat memvisualisasikannya. Apabila DataFrame besar, sering kali kita hanya mahu memastikan segala-galanya dilakukan dengan betul dengan mencetak beberapa baris pertama. Ini boleh dilakukan dengan memanggil `df.head()`. Jika anda menjalankannya dari Jupyter Notebook, ia akan mencetak DataFrame dalam bentuk jadual yang kemas.

Kita juga telah melihat penggunaan fungsi `plot` untuk memvisualisasikan beberapa lajur. Walaupun `plot` sangat berguna untuk banyak tugas, dan menyokong banyak jenis graf yang berbeza melalui parameter `kind=`, anda sentiasa boleh menggunakan perpustakaan `matplotlib` mentah untuk melukis sesuatu yang lebih kompleks. Kita akan membincangkan visualisasi data dengan lebih terperinci dalam pelajaran kursus yang berasingan.

Gambaran keseluruhan ini merangkumi konsep paling penting Pandas, tetapi, perpustakaan ini sangat kaya, dan tiada had untuk apa yang anda boleh lakukan dengannya! Mari kita gunakan pengetahuan ini untuk menyelesaikan masalah tertentu.

## 🚀 Cabaran 1: Menganalisis Penyebaran COVID

Mula-mula, terokai **kes COVID-19 bersejarah yang dilaporkan**, menggunakan snapshot Johns Hopkins CSSE yang disertakan, yang meliputi **22 Januari–15 Jun 2020**. Pihak [repositori huluan](https://github.com/CSSEGISandData/COVID-19) telah menghentikan kemas kini harian pada 10 Mac 2023. Ini ialah bilangan yang dilaporkan, bukan semua jangkitan atau pemantauan semasa. Buku nota memaparkan julat tarikhnya dan membaca carian populasi setempat, jadi analisis lalai berfungsi tanpa sambungan internet.

Oleh kerana kita mahu demonstrasi cara mengendalikan data, kami menjemput anda untuk membuka [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) dan membacanya dari atas ke bawah. Anda juga boleh menjalankan sel, dan melakukan beberapa cabaran yang kami tinggalkan untuk anda di akhir.

![COVID Spread](../../../../translated_images/ms/covidspread.f3d131c4f1d260ab.webp)

> Jika anda tidak tahu cara menjalankan kod dalam Jupyter Notebook, lihat [artikel ini](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Bekerja dengan Data Tidak Berstruktur

Walaupun data sangat kerap datang dalam bentuk jadual, dalam beberapa kes kita perlu menangani data kurang terstruktur, contohnya, teks atau imej. Dalam kes ini, untuk menggunakan teknik pemprosesan data yang telah kita lihat di atas, kita perlu **mengeluarkan** data berstruktur. Berikut adalah beberapa contoh:

* Mengekstrak kata kunci daripada teks dan melihat kekerapan kata kunci tersebut muncul
* Menggunakan rangkaian neural untuk mengekstrak maklumat tentang objek dalam gambar
* Mengekstrak dimensi imej atau label objek sambil menyemak kebenaran dan ketidakpastian

## 🚀 Cabaran 2: Menganalisis Kertas COVID

Latih pemprosesan teks menggunakan lapan **abstrak rekaan** yang disertakan dalam buku nota. Set data ujian kecil berlesen repositori ini menjadikan latihan lalai boleh diulang tanpa muat turun yang besar. Ini bukan korpus bioperubatan sebenar dan tidak boleh digunakan untuk menyokong saranan rawatan.

Laluan data sebenar pilihan menggunakan set data bersejarah [set data CORD-19](https://github.com/allenai/cord19). Keluaran terakhirnya ialah **2 Jun 2022**, dengan lebih satu juta kertas yang diindeks menurut pengelolanya. Dapatkan `metadata.csv` daripada arahan keluaran rasmi atau Kaggle (pendaftaran mungkin diperlukan), semak lesen set data dan setiap kertas, serta tetapkan `CORD19_METADATA` kepada laluan CSV setempat. Catat URL sumber, tarikh keluaran, saiz bait dan nilai cincangan SHA-256. Arkib lengkap terakhir disenaraikan sebagai **18.7 GB**; elakkan memuat turun teks penuh hanya untuk mendapatkan metadata. Tiada muat turun luaran berlaku secara automatik.

Kedua-dua laluan memerlukan `abstract` dan `publish_time` lajur. Abstrak yang tiada dijadikan teks kosong; tarikh yang tidak dapat dihuraikan dilaporkan dan digugurkan daripada analisis bertarikh, bukan daripada semua kiraan istilah. Buku nota mengira sebutan perkataan penuh dan menghasilkan satu **matriks kemunculan bersama 11 × 7 bernilai bukan negatif**. Penyebutan bersama bukan bukti bahawa ubat merawat sesuatu keadaan; penafian, bias penerbitan dan perubahan jumlah penerbitan penting. Kiraan Januari tidak dipadamkan untuk menjadikan graf lebih licin.

Buka [`notebook-papers.ipynb`](notebook-papers.ipynb) dan bacalah dari atas ke bawah. Anda juga boleh menjalankan sel, dan melakukan beberapa cabaran yang kami tinggalkan untuk anda di akhir.

![Covid Medical Treatment](../../../../translated_images/ms/covidtreat.b2ba59f57ca45fbc.webp)

## Memproses Data Imej

Baru-baru ini, model AI yang sangat berkuasa telah dibangunkan yang membolehkan kita memahami imej. Terdapat banyak tugas yang boleh diselesaikan menggunakan rangkaian neural yang telah dilatih, atau perkhidmatan awan. Beberapa contoh termasuk:

* **Pengelasan imej** mengelaskan imej kepada kategori yang telah ditetapkan.
* **Pengesanan objek** mengesan lokasi objek dan meramalkan kategorinya.
* **Pengesanan wajah** mengesan lokasi wajah; ini berbeza daripada mengenal pasti seseorang dan tidak menentukan emosi, identiti gender atau umur mereka.

Ini ialah konsep pilihan, bukannya syarat untuk menyediakan perkhidmatan awan. [pelajaran penglihatan komputer AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) menyediakan laluan konseptual tambahan. Kursus ini mengekalkan sains data klasik dan Azure Machine Learning untuk latihan awan pada bahagian seterusnya.

**Nota perkhidmatan (disemak pada Disember 2026):** Face API [dokumentasi atribut](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) menyatakan bahawa keupayaan emosi dan jantina telah dihentikan, manakala keupayaan berkaitan umur adalah terhad. Jangan ikuti bengkel lama yang menjanjikan inferens tanpa sekatan. Semak [gambaran keseluruhan semasa](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) dan [dasar akses terhad](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) sebelum mempertimbangkan perkhidmatan biometrik. Ciri pengecaman mempunyai syarat kelayakan dan kelulusan. Dapatkan persetujuan yang sewajarnya, minimumkan tempoh penyimpanan dan elakkan membuat inferens tentang keadaan dalaman seseorang berdasarkan penampilan.

## Kesimpulan

Sama ada anda sudah mempunyai data berstruktur atau tidak berstruktur, menggunakan Python anda boleh melakukan semua langkah yang berkaitan dengan pemprosesan dan pemahaman data. Ia mungkin cara paling fleksibel untuk pemprosesan data, dan itulah sebab mengapa majoriti saintis data menggunakan Python sebagai alat utama mereka. Mempelajari Python dengan mendalam adalah idea yang baik jika anda serius dengan perjalanan sains data anda!

## [Kuiz pasca kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Ulasan & Belajar Sendiri

**Buku**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Sumber Dalam Talian**

* Rasmi [10 minit untuk Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Dokumentasi tentang Visualisasi Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Pembelajaran Mesin untuk Pemula: menyediakan data untuk regresi](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) menghubungkan jadual dan plot ini dengan ramalan klasik; ini bahan tambahan, bukan pengganti pelajaran ini.

### Persediaan dan hasil rujukan

Gunakan panduan di root untuk [pemasangan](../../INSTALLATION.md) serta keperluan, kemudian jalankan notebook Python daripada direktori pelajaran ini. Tiada notebook memasang pakej. Contoh pengumpulan asas memilih lajur numerik `A` dan `DivA` secara jelas; jumlah kiraan kumpulan ialah sembilan. `ME` ialah frekuensi pensampelan semula hujung bulan. Laluan COVID dan synthetic-papers tidak memerlukan rangkaian.

Sebagai pilihan, [buku nota R](R/notebook.ipynb) menggunakan kernel R dan `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, serta `repr` pakej. Jalankannya dari `R`; ia menggunakan data yang dijana dan tidak disahkan melalui pelaksanaan Python. Pasang kebergantungan R di luar buku nota mengikut arahan untuk persekitaran R anda.

Dengan `Rscript` dan keenam-enam pakej tersebut sudah tersedia, jalankan gerbang pengesahan tanpa pemasangan dari direktori akar repositori:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Pelaksana hanya menggunakan pustaka standard Python untuk mengekstrak setiap sel kod R tanpa perubahan, kemudian memanggil `Rscript --vanilla` dengan direktori notebook ini `R` sebagai direktori kerjanya. Pelaksana menyemak tarikh tahun lompat, 52 penambahan hari Ahad, pengendalian nilai yang hilang, min bulanan, min kumpulan/bilangan, dan lima plot PDF satu halaman. Ungkapan ggplot yang kelihatan dicetak secara eksplisit, sepadan dengan tingkah laku paparan notebook. Pelaksana tidak pernah melengkapkan latihan, memasang pakej atau mengedit notebook.

Artifak disimpan dalam direktori unik di bawah `2-Working-With-Data/tests/artifacts`; gunakan `--output-dir <directory>` untuk memilih direktori akar artifak yang lain. Ketiadaan R atau pakej dilaporkan sebagai **DISEKAT** dengan status bukan sifar, bukannya lulus. Pelaksanaan mempunyai had masa 180 saat. Ujian struktur boleh dijalankan tanpa R menggunakan `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, tetapi ujian itu **tidak** membuktikan bahawa contoh R dapat dijalankan.

**Belajar Python**

* [Belajar Python dengan cara yang menyeronokkan menggunakan Grafik Turtle dan Fraktal](https://github.com/shwars/pycourse)
* [Ambil Langkah Pertama Anda dengan Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Laluan Pembelajaran di [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Tugasan

[Lakukan kajian data yang lebih terperinci untuk cabaran di atas](assignment.md)

## Kredit

Pelajaran ini telah ditulis dengan ♥️ oleh [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->