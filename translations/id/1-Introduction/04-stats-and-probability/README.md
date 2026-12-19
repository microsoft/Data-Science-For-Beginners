# Pengantar Singkat tentang Statistika dan Probabilitas

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistika dan Probabilitas - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Teori Statistika dan Probabilitas adalah dua bidang Matematika yang sangat berkaitan dan sangat relevan dengan Sains Data. Kita dapat mengolah data tanpa pengetahuan matematika yang mendalam, tetapi tetap lebih baik jika mengetahui setidaknya beberapa konsep dasar. Di sini kami akan menyajikan pengantar singkat untuk membantu Anda memulai.

[![Video Pengantar](../../../../translated_images/id/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Tujuan pembelajaran dan prasyarat

Gunakan nilai rata-rata dan grafik untuk merangkum data, tafsirkan interval kepercayaan dan nilai-p dengan cermat, serta bedakan korelasi linear dari sebab-akibat. Pemahaman tentang pelajaran 03 dan aritmetika dasar sudah cukup untuk membaca materi ini. Untuk latihan Python, ikuti [panduan instalasi](../../INSTALLATION.md) dan jalankan notebook utama dari direktori ini (tugas referensi dari `solution`).

## [Kuis prakuliah](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilitas dan Variabel Acak

**Probabilitas** adalah angka antara 0 dan 1 yang menyatakan seberapa mungkin suatu **peristiwa** terjadi. Probabilitas didefinisikan sebagai jumlah hasil yang mendukung (terjadinya peristiwa), dibagi jumlah seluruh hasil, dengan asumsi semua hasil sama mungkin. Misalnya, saat kita melempar dadu, probabilitas mendapatkan angka genap adalah 3/6 = 0.5.

Saat membahas peristiwa, kita menggunakan **variabel acak**. Sebagai contoh, variabel acak yang mewakili angka yang diperoleh saat melempar dadu dapat bernilai dari 1 sampai 6. Himpunan angka dari 1 sampai 6 disebut **ruang sampel**. Kita dapat membahas probabilitas suatu variabel acak bernilai tertentu, misalnya P(X=3)=1/6.

Variabel acak pada contoh sebelumnya disebut **diskret**, karena memiliki ruang sampel yang dapat dihitung, yaitu nilai-nilainya terpisah dan dapat didaftarkan. Ada kasus ketika ruang sampelnya berupa rentang bilangan riil, atau seluruh himpunan bilangan riil. Variabel seperti ini disebut **kontinu**. Contoh yang bagus adalah waktu kedatangan bus.

## Distribusi Probabilitas

Untuk variabel acak diskret, mudah untuk menjelaskan probabilitas setiap peristiwa dengan fungsi P(X). Untuk setiap nilai *s* dari ruang sampel *S* fungsi ini memberikan angka dari 0 sampai 1, sehingga jumlah semua nilai P(X=s) untuk semua peristiwa sama dengan 1.

Distribusi diskret yang paling dikenal adalah **distribusi seragam**, yang memiliki ruang sampel berisi N elemen, dengan probabilitas yang sama sebesar 1/N untuk setiap elemen. 

Distribusi probabilitas variabel kontinu lebih sulit dijelaskan, dengan nilai yang diambil dari suatu interval [a,b], atau seluruh himpunan bilangan riil &Ropf;. Perhatikan waktu kedatangan bus. Sebenarnya, untuk setiap waktu kedatangan yang persis *t*, probabilitas bus tiba tepat pada waktu tersebut adalah 0!

> Kini Anda tahu bahwa peristiwa dengan probabilitas 0 dapat terjadi, dan sering kali memang terjadi! Setidaknya setiap kali bus tiba!

Kita hanya dapat membahas probabilitas suatu variabel berada dalam interval nilai tertentu, misalnya P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Dalam hal ini, distribusi probabilitas dijelaskan oleh suatu **fungsi kepadatan probabilitas** p(x), sedemikian sehingga

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/id/probability-density.a8aad29f17a14afb.webp)
  
Padanan kontinu dari distribusi seragam disebut **seragam kontinu**, yang didefinisikan pada interval berhingga. Probabilitas nilai X berada dalam interval dengan panjang l sebanding dengan l, dan meningkat hingga mencapai 1.

Distribusi penting lainnya adalah **distribusi normal**, yang akan kita bahas lebih terperinci di bawah.

## Mean, Varians, dan Simpangan Baku

Misalkan kita mengamati n nilai variabel acak X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Nilai **rata-rata** (atau **rata-rata aritmetika**) adalah (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Mean populasi juga disebut **ekspektasi**, dan dilambangkan dengan **E**(X). Dengan asumsi pengambilan sampel yang sesuai, mean sampel mendekati ekspektasi ini seiring bertambahnya ukuran sampel; kita akan kembali membahas asumsi tersebut dalam hukum bilangan besar.

> Dapat ditunjukkan bahwa untuk distribusi diskret apa pun dengan nilai {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} dan probabilitas terkait p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, ekspektasinya sama dengan E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Untuk mengetahui seberapa tersebar nilai-nilainya, kita dapat menghitung varians &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, dengan &mu; sebagai mean dari rangkaian tersebut. Nilai &sigma; disebut **simpangan baku**, dan &sigma;<sup>2</sup> disebut **varians**.

Rumus tersebut menjelaskan varians dari nilai-nilai yang diamati (nilai default NumPy). Saat mengestimasi varians populasi dari sampel, gunakan varians sampel dengan penyebut `n - 1`; pandas `var()` dan `std()` menggunakan konvensi ini secara default. Varians memiliki satuan kuadrat; simpangan baku memiliki satuan yang sama dengan data aslinya.

## Modus, Median, dan Kuartil

Terkadang mean tidak cukup mewakili nilai yang "umum": beberapa pengamatan ekstrem dapat menggesernya secara signifikan. Nilai **median** adalah nilai tengah setelah data diurutkan; jika jumlah pengamatan genap, biasanya kita menghitung rata-rata dua nilai tengah. Setidaknya separuh pengamatan berada pada atau di bawahnya dan setidaknya separuh berada pada atau di atasnya, termasuk nilai yang sama.

Untuk membantu memahami distribusi data, kita perlu membahas **kuartil**:

* Kuartil pertama, atau Q1, adalah nilai yang membuat 25% data berada di bawahnya
* Kuartil ketiga, atau Q3, adalah nilai yang membuat 75% data berada di bawahnya

Secara grafis, hubungan antara median dan kuartil dapat direpresentasikan dalam diagram yang disebut **diagram kotak**:

<img src="../../../../translated_images/id/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Di sini kita juga menghitung **rentang antarkuartil** IQR=Q3-Q1, serta nilai yang disebut **pencilan** - nilai yang berada di luar batas [Q1-1.5*IQR,Q3+1.5*IQR].

Nilai **modus** adalah nilai yang paling sering diamati dan berguna untuk data kategoris seperti warna favorit. Jika merah diberi kode 1 dan biru diberi kode 2, mean kode-kode tersebut tidak mewakili warna favorit yang bermakna; kode itu hanyalah label sembarang. Modus adalah warna yang paling populer. Jika dua warna atau lebih memiliki frekuensi tertinggi yang sama, terdapat beberapa modus.

## Data Dunia Nyata

Saat menganalisis data dari kehidupan nyata, data tersebut sering kali bukan variabel acak dalam arti bahwa kita tidak melakukan eksperimen dengan hasil yang belum diketahui. Sebagai contoh, perhatikan tim pemain bisbol beserta data tubuh mereka, seperti tinggi, berat, dan usia. Angka-angka itu tidak sepenuhnya acak, tetapi kita tetap dapat menerapkan konsep matematika yang sama. Misalnya, rangkaian berat badan orang dapat dianggap sebagai rangkaian nilai yang diambil dari suatu variabel acak. Berikut rangkaian berat badan pemain bisbol sungguhan dari [Major League Baseball](http://mlb.mlb.com/index.jsp), diambil dari [kumpulan data ini](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (demi kemudahan, hanya 20 nilai pertama yang ditampilkan):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Catatan**: Untuk melihat contoh penggunaan kumpulan data ini, lihat [notebook pendamping](notebook.ipynb). Ada juga sejumlah tantangan di sepanjang pelajaran ini, dan Anda dapat mengerjakannya dengan menambahkan kode ke notebook tersebut. Jika Anda belum yakin cara mengolah data, jangan khawatir - nanti kita akan kembali membahas pengolahan data menggunakan Python. Jika Anda belum tahu cara menjalankan kode di Jupyter Notebook, lihat [artikel ini](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Berikut diagram kotak yang menunjukkan mean, median, dan kuartil untuk data kita:

![Diagram Kotak Berat Badan](../../../../translated_images/id/weight-boxplot.1dbab1c03af26f8a.webp)

Karena data kita memuat informasi tentang berbagai **posisi pemain**, kita juga dapat membuat diagram kotak berdasarkan posisi - ini akan membantu kita memahami perbedaan nilai parameter di antara posisi-posisi tersebut. Kali ini kita akan membahas tinggi badan:

![Diagram kotak berdasarkan posisi](../../../../translated_images/id/boxplot_byrole.036b27a1c3f52d42.webp)

Diagram ini menunjukkan bahwa dalam sampel ini, rata-rata pemain base pertama lebih tinggi daripada pemain base kedua. Nanti kita akan menguji perbedaan tersebut secara lebih formal, sambil menyatakan asumsi dan batasan perbandingan itu.

> Model probabilitas dapat membantu kita memahami pengamatan, tetapi kita harus mempertimbangkan cara data dikumpulkan. Catatan data mungkin saling bergantung atau tidak representatif. Penerapan metode statistik saja tidak serta-merta membuat prediksi menjadi andal.

Untuk melihat seperti apa distribusi data kita, kita dapat membuat grafik yang disebut **histogram**. Sumbu X akan memuat sejumlah interval berat badan yang berbeda (yang disebut **bin**), sedangkan sumbu vertikal menunjukkan berapa kali sampel variabel acak kita berada dalam interval tertentu. 

![Histogram data dunia nyata](../../../../translated_images/id/weight-histogram.bfd00caf7fc30b14.webp)

Dari histogram ini, Anda dapat melihat bahwa semua nilai berpusat di sekitar berat rata-rata tertentu, dan semakin jauh dari berat tersebut, semakin sedikit nilai berat seperti itu yang ditemukan. Dengan kata lain, sangat kecil kemungkinannya berat seorang pemain bisbol jauh berbeda dari berat rata-rata. Varians berat badan menunjukkan seberapa besar kemungkinan berat badan berbeda dari rata-rata.

> Populasi yang berbeda, seperti mahasiswa, dapat memiliki mean dan varians **serta bentuk distribusi yang berbeda**. Model yang dilatih menggunakan pemain bisbol tidak otomatis cocok untuk populasi tersebut. Inilah salah satu alasan untuk memeriksa siapa saja yang terwakili dalam suatu kumpulan data.
>
## Distribusi Normal

Distribusi berat badan yang kita lihat di atas sangat umum, dan banyak pengukuran di dunia nyata mengikuti jenis distribusi yang sama, tetapi dengan mean dan varians yang berbeda. Distribusi ini disebut **distribusi normal**, dan berperan sangat penting dalam statistika.

Distribusi normal adalah pendekatan yang berguna untuk sejumlah pengukuran, bukan aturan yang diikuti oleh semua pengukuran. Setelah memeriksa apakah pendekatan tersebut sesuai, kita dapat menyimulasikan berat badan menggunakan mean dan simpangan baku yang diamati:

```python
samples = np.random.normal(mean,std,1000)
``` 

Jika kita membuat histogram dari sampel yang dihasilkan, kita akan melihat gambar yang sangat mirip dengan yang ditampilkan di atas. Jika kita menambah jumlah sampel dan jumlah bin, kita dapat membuat gambar distribusi normal yang semakin mendekati bentuk ideal:

![Distribusi Normal dengan mean=0 dan std.dev=1](../../../../translated_images/id/normal-histogram.dfae0d67c202137d.webp)

*Distribusi Normal dengan mean=0 dan std.dev=1*

## Interval Kepercayaan

Saat membahas berat badan pemain bisbol, kita mengasumsikan adanya suatu **variabel acak W** yang mewakili distribusi probabilitas ideal berat badan semua pemain bisbol (yang disebut **populasi**). Rangkaian berat badan kita mewakili sebagian dari semua pemain bisbol, yang kita sebut **sampel**. Pertanyaan menariknya adalah, dapatkah kita mengetahui parameter distribusi W, yaitu mean dan varians populasi?

Jawaban paling mudah adalah menghitung mean dan varians sampel kita. Namun, sampel acak kita mungkin saja tidak mewakili keseluruhan populasi secara akurat. Karena itu, masuk akal untuk membahas **interval kepercayaan**.

> Interval **kepercayaan 95%** dihasilkan oleh prosedur yang, dengan asumsi-asumsinya terpenuhi, akan mencakup mean populasi tetap dalam sekitar 95% sampel independen berulang. Ini bukan pernyataan bahwa 95% pemain berada di dalam interval tersebut atau bahwa interval yang sudah dihitung memiliki probabilitas 95% untuk memuat mean.

Dalam pengambilan sampel berulang, mean sampel dan batas interval berubah-ubah; mean populasi &mu; tidak berubah. Kita memerlukan proses pengambilan sampel yang representatif dan asumsi independensi yang sesuai. Interval yang sempit tidak dapat memperbaiki sampel yang bias.

Notebook ini menggunakan interval **t Student**. Untuk pengamatan independen yang berdistribusi normal, mean sampel yang distandardisasi dengan menggunakan simpangan baku estimasi mengikuti distribusi t Student. Untuk populasi lain, ini dapat menjadi pendekatan; periksa ukuran sampel, kemencengan, dan ketergantungan.

> **Fakta menarik**: Distribusi Student dinamai menurut matematikawan William Sealy Gosset, yang menerbitkan makalahnya dengan nama samaran "Student". Ia bekerja di pabrik bir Guinness, dan menurut salah satu versi, perusahaannya tidak ingin masyarakat umum mengetahui bahwa mereka menggunakan uji statistik untuk menentukan kualitas bahan baku.

Untuk tingkat kepercayaan p, ambil kuantil positif `(1+p)/2` A dari distribusi t Student dengan `n-1` derajat kebebasan. Intervalnya adalah X&pm;A*D/&radic;n, dengan X adalah rata-rata sampel dan D adalah simpangan baku sampel.

> **Catatan**: Kami juga tidak membahas konsep penting [derajat kebebasan](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), yang penting dalam kaitannya dengan distribusi Student. Anda dapat merujuk ke buku statistik yang lebih lengkap untuk memahami konsep ini lebih dalam.

Contoh penghitungan interval kepercayaan untuk berat dan tinggi diberikan dalam [notebook pendamping](notebook.ipynb).

| p | Rata-rata berat |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Berat dinyatakan dalam pound dan tinggi dalam inci. Berkas TSV yang disertakan menyimpan **tinggi sebelum berat**. Kami mengabaikan satu data berat yang hilang alih-alih mengarang nilainya berdasarkan pemain sebelumnya; 1.033 data berat yang teramati digunakan untuk menghitung interval ini.

Perhatikan bahwa semakin tinggi probabilitas kepercayaan, semakin lebar interval kepercayaannya. 

## Pengujian Hipotesis 

Dalam kumpulan data pemain bisbol kita, terdapat berbagai posisi pemain yang dirangkum di bawah ini (lihat [notebook pendamping](notebook.ipynb) untuk mengetahui cara menghitung tabel ini):

| Posisi | Tinggi | Berat | Jumlah |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Kita dapat melihat bahwa rata-rata tinggi pemain First_Baseman lebih tinggi daripada pemain Second_Baseman. Karena itu, kita mungkin tergoda untuk menyimpulkan bahwa **pemain First_Baseman lebih tinggi daripada pemain Second_Baseman**.

> Pernyataan ini disebut **hipotesis**, karena kita tidak tahu apakah hal tersebut benar atau tidak.

Namun, tidak selalu jelas apakah kita dapat menarik kesimpulan ini. Dari pembahasan di atas, kita tahu bahwa setiap rata-rata memiliki interval kepercayaan terkait, sehingga perbedaan ini mungkin saja hanya kesalahan statistik. Kita memerlukan cara yang lebih formal untuk menguji hipotesis kita.

Mari hitung interval kepercayaan secara terpisah untuk tinggi pemain First_Baseman dan Second_Baseman:

| Tingkat kepercayaan | First_Baseman | Second_Baseman |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Interval yang ditampilkan tidak saling tumpang tindih, yang mengisyaratkan adanya perbedaan. Membandingkan interval secara terpisah tidak sama dengan menguji perbedaan, dan kedua pendekatan tersebut tidak membuktikan klaim tentang setiap pemain atau seluruh populasi.

Secara lebih formal, persoalan yang kita bahas adalah menentukan apakah **dua distribusi probabilitas sama**, atau setidaknya memiliki parameter yang sama. Kita perlu menggunakan uji yang berbeda, bergantung pada distribusinya. Jika kita tahu bahwa distribusi kita normal, kita dapat menerapkan **[uji t Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Di sini kita menggunakan **uji t dua sampel Welch**, yang tidak mengasumsikan varians populasi sama. Hipotesis nolnya menyatakan bahwa rata-rata tinggi kedua populasi sama. Statistik t menyatakan selisih rata-rata yang teramati relatif terhadap galat baku taksirannya.

Fungsi `ttest_ind(..., equal_var=False)` SciPy mengembalikan statistik t dan nilai p dua sisi. Nilai p adalah probabilitas, **dengan mengasumsikan hipotesis nol dan asumsi uji berlaku,**, untuk memperoleh hasil yang setidaknya sama ekstremnya dengan hasil yang teramati. Nilai p bukan probabilitas bahwa hipotesis nol benar. Tentukan tingkat signifikansi sebelum melakukan pengujian dan laporkan selisih dalam inci serta nilai p.

Sebagai contoh, perbandingan tinggi pemain First_Baseman dan Second_Baseman menghasilkan nilai berikut: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Nilai p yang kecil merupakan bukti yang menentang kesamaan rata-rata tinggi dengan asumsi uji berlaku. Rata-rata tinggi pemain First_Baseman dalam sampel ini sekitar 2,64 inci lebih tinggi. Perbandingan observasional ini tidak membuktikan bahwa posisi bermain menyebabkan perbedaan tinggi.

Ada juga berbagai jenis hipotesis lain yang mungkin ingin kita uji, misalnya:

* Menilai apakah data yang teramati sesuai dengan distribusi tertentu; gagal menolak hipotesis tidak membuktikan bahwa distribusi tersebut benar.
* Menguji rata-rata populasi terhadap nilai tertentu
* Membandingkan rata-rata beberapa sampel (misalnya, berapa perbedaan tingkat kebahagiaan di antara kelompok usia yang berbeda)

## Hukum Bilangan Besar dan Teorema Limit Pusat

Teorema **limit pusat** menjelaskan mengapa pendekatan normal muncul untuk nilai rata-rata. Untuk pengamatan independen dan identik distribusinya dengan rata-rata terbatas &mu; serta varians positif yang terbatas &sigma;<sup>2</sup>, rata-rata sampel yang distandardisasi mendekati distribusi normal ketika N bertambah. Untuk N yang cukup besar, rata-rata sampel `(X₁ + ... + Xₙ)/N` kira-kira berdistribusi normal dengan rata-rata &mu; dan varians &sigma;<sup>2</sup>/N.

> Hal ini berkaitan dengan distribusi rata-rata sampel berulang, bukan distribusi pengamatan asal. Teorema ini tidak berlaku untuk sembarang pengamatan dependen atau distribusi dengan varians tak terbatas tanpa syarat tambahan.

Hukum **bilangan besar** adalah hasil yang berbeda: dengan asumsi yang sesuai, rata-rata sampel akan semakin mendekati &mu; seiring bertambahnya ukuran sampel. Hukum ini tidak menjamin kesamaan yang persis pada sampel berhingga.

## Kovarians dan Korelasi

Salah satu hal yang dilakukan ilmu data adalah menemukan hubungan antar-data. Kita mengatakan bahwa dua deret **berkorelasi** ketika keduanya menunjukkan perilaku serupa pada saat yang sama, yaitu keduanya naik/atau turun secara bersamaan, atau satu deret naik saat deret lainnya turun dan sebaliknya. Dengan kata lain, tampaknya ada hubungan antara kedua deret tersebut.

> Korelasi saja tidak membuktikan adanya hubungan sebab-akibat. Variabel perancu, efek seleksi, dan kebetulan dapat menghasilkan keterkaitan. Buat grafik data dan periksa cara pengumpulannya sebelum menafsirkan korelasi.

 Secara matematis, konsep utama yang menunjukkan hubungan antara dua variabel acak adalah **kovarians**, yang dihitung sebagai berikut: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Kita menghitung penyimpangan kedua variabel dari nilai rata-ratanya, lalu mengalikan penyimpangan tersebut. Jika kedua variabel menyimpang secara bersamaan, hasil kalinya akan selalu positif sehingga menghasilkan kovarians positif. Jika penyimpangan kedua variabel tidak searah (yaitu, satu variabel berada di bawah rata-rata saat variabel lainnya berada di atas rata-rata), kita akan selalu memperoleh nilai negatif sehingga menghasilkan kovarians negatif. Jika penyimpangan tersebut tidak bergantung satu sama lain, jumlahnya akan kira-kira nol.

Kovarians bergantung pada satuan pengukuran. Dengan membaginya dengan kedua simpangan baku, kita memperoleh **korelasi Pearson**, antara -1 dan 1 jika kedua variabel memiliki varians bukan nol. Nilai 1 dan -1 menunjukkan hubungan linear positif dan negatif yang sempurna; 0 berarti tidak ada hubungan linear, **bukan berarti independen**. Sebagai contoh, X dan X² dapat memiliki korelasi nol untuk distribusi X yang simetris, meskipun keduanya dependen.

**Contoh**: Kita dapat menghitung korelasi antara berat dan tinggi pemain bisbol dari kumpulan data yang disebutkan di atas:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Hasilnya, kita memperoleh **matriks korelasi** seperti ini:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Dalam matriks korelasi C, C<sub>ij</sub> adalah korelasi antara variabel S<sub>i</sub> dan S<sub>j</sub>. Elemen diagonal bernilai 1 jika variabel memiliki varians bukan nol dan cukup banyak pengamatan valid. Kolom konstan atau kolom dengan pengamatan yang tidak memadai dapat menghasilkan entri (`NaN`) yang tidak terdefinisi.

Dalam kasus kita, nilai 0,53 menunjukkan adanya korelasi antara berat dan tinggi seseorang. Kita juga dapat membuat diagram sebar salah satu nilai terhadap nilai lainnya untuk melihat hubungannya secara visual:

![Hubungan antara berat dan tinggi](../../../../translated_images/id/weight-height-relationship.3f06bde4ca2aba99.webp)

> Contoh korelasi dan kovarians lainnya dapat ditemukan di [notebook pendamping](notebook.ipynb).

## Kesimpulan

Di bagian ini, kita telah mempelajari:

* sifat statistik dasar data, seperti rata-rata, varians, modus, dan kuartil
* berbagai distribusi variabel acak, termasuk distribusi normal
* cara menemukan korelasi antara berbagai atribut
* cara menggunakan uji statistik untuk menilai bukti bagi hipotesis, tanpa mengklaim bahwa hipotesis tersebut terbukti,
* cara menghitung interval kepercayaan untuk variabel acak berdasarkan sampel data

Meskipun daftar ini tentu saja tidak mencakup semua topik dalam probabilitas dan statistik, daftar ini seharusnya cukup untuk memberi Anda awal yang baik dalam kursus ini.

## 🚀 Tantangan

Gunakan kode contoh dalam notebook untuk menguji hipotesis lain bahwa: 

1. Pemain First_Baseman lebih tua daripada pemain Second_Baseman
2. Pemain First_Baseman lebih tinggi daripada pemain Third_Baseman
3. Pemain Shortstop lebih tinggi daripada pemain Second_Baseman

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Tinjauan & Belajar Mandiri

Probabilitas dan statistik adalah bidang yang sangat luas sehingga layak dipelajari dalam kursus tersendiri. Jika Anda tertarik mendalami teorinya, Anda dapat melanjutkan dengan membaca beberapa buku berikut:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) dari New York University memiliki catatan kuliah yang sangat bagus [Probabilitas dan Statistik untuk Ilmu Data](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (tersedia daring)
1. [Peter dan Andrew Bruce. Statistik Praktis untuk Ilmuwan Data.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[kode contoh dalam R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistik untuk Ilmu Data](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[kode contoh dalam R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Tugas

[Studi Diabetes Kecil](assignment.md)

## Kredit

Pelajaran ini ditulis dengan ♥️ oleh [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->