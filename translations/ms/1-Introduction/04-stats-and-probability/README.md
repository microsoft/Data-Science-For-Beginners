# Pengenalan Ringkas kepada Statistik dan Kebarangkalian

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistik dan Kebarangkalian - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Teori Statistik dan Kebarangkalian ialah dua bidang Matematik yang sangat berkait rapat dan amat relevan dengan Sains Data. Kita boleh mengendalikan data tanpa pengetahuan matematik yang mendalam, tetapi lebih baik jika kita mengetahui sekurang-kurangnya beberapa konsep asas. Di sini kami akan memperkenalkan secara ringkas konsep yang akan membantu anda bermula.

[![Video Pengenalan](../../../../translated_images/ms/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Objektif pembelajaran dan prasyarat

Gunakan purata dan plot untuk meringkaskan data, tafsirkan selang keyakinan dan nilai-p dengan teliti, serta bezakan korelasi linear daripada sebab-akibat. Pengetahuan tentang pelajaran 03 dan aritmetik asas sudah memadai untuk membaca bahan ini. Untuk latihan Python, ikuti [panduan pemasangan](../../INSTALLATION.md) dan jalankan buku nota utama daripada direktori ini (tugasan rujukan daripada `solution`).

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Kebarangkalian dan Pemboleh Ubah Rawak

**Kebarangkalian** ialah nombor antara 0 dan 1 yang menyatakan sejauh mana berkemungkinan sesuatu **peristiwa** berlaku. Ia ditakrifkan sebagai bilangan hasil yang memihak (kepada peristiwa itu), dibahagikan dengan jumlah bilangan hasil, dengan andaian semua hasil mempunyai kebarangkalian yang sama. Contohnya, apabila kita membaling dadu, kebarangkalian mendapat nombor genap ialah 3/6 = 0.5.

Apabila membincangkan peristiwa, kita menggunakan **pemboleh ubah rawak**. Contohnya, pemboleh ubah rawak yang mewakili nombor yang diperoleh apabila membaling dadu akan mengambil nilai daripada 1 hingga 6. Set nombor daripada 1 hingga 6 dipanggil **ruang sampel**. Kita boleh membincangkan kebarangkalian pemboleh ubah rawak mengambil nilai tertentu, contohnya P(X=3)=1/6.

Pemboleh ubah rawak dalam contoh sebelumnya dipanggil **diskret**, kerana ruang sampelnya boleh dihitung, iaitu nilainya berasingan dan boleh disenaraikan. Ada keadaan apabila ruang sampel ialah julat nombor nyata, atau keseluruhan set nombor nyata. Pemboleh ubah sedemikian dipanggil **selanjar**. Contoh yang baik ialah waktu bas tiba.

## Taburan Kebarangkalian

Bagi pemboleh ubah rawak diskret, mudah untuk menerangkan kebarangkalian setiap peristiwa melalui fungsi P(X). Bagi setiap nilai *s* daripada ruang sampel *S* fungsi ini akan memberikan nombor antara 0 dan 1, supaya jumlah semua nilai P(X=s) bagi semua peristiwa bersamaan dengan 1.

Taburan diskret yang paling dikenali ialah **taburan seragam**, yang mempunyai ruang sampel dengan N unsur, dan setiap unsur mempunyai kebarangkalian 1/N. 

Taburan kebarangkalian pemboleh ubah selanjar lebih sukar diterangkan; nilainya diambil daripada suatu selang [a,b], atau keseluruhan set nombor nyata &Ropf;. Pertimbangkan waktu ketibaan bas. Sebenarnya, bagi setiap waktu ketibaan yang tepat *t*, kebarangkalian bas tiba tepat pada waktu itu ialah 0!

> Kini anda tahu bahawa peristiwa dengan kebarangkalian 0 boleh berlaku, malah kerap berlaku! sekurang-kurangnya setiap kali bas tiba!

Kita hanya boleh membincangkan kebarangkalian pemboleh ubah berada dalam suatu selang nilai, contohnya P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Dalam kes ini, taburan kebarangkalian diterangkan oleh suatu **fungsi ketumpatan kebarangkalian** p(x), dengan

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/ms/probability-density.a8aad29f17a14afb.webp)
  
Analog selanjar bagi taburan seragam dipanggil **seragam selanjar**, yang ditakrifkan pada suatu selang terhingga. Kebarangkalian nilai X berada dalam selang dengan panjang l berkadar dengan l, dan meningkat sehingga mencapai 1.

Satu lagi taburan penting ialah **taburan normal**, yang akan kita bincangkan dengan lebih terperinci di bawah.

## Min, Varians dan Sisihan Piawai

Katakan kita memerhatikan n nilai bagi pemboleh ubah rawak X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Nilai-nilai ini mempunyai **min** (atau **purata aritmetik**) yang bersamaan dengan (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Min populasi juga dipanggil **jangkaan**, dan ditandakan dengan **E**(X). Dengan andaian pensampelan yang sesuai, min sampel menghampiri jangkaan ini apabila saiz sampel bertambah; kita akan kembali kepada andaian tersebut dalam hukum nombor besar.

> Kita boleh menunjukkan bahawa bagi mana-mana taburan diskret dengan nilai {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} dan kebarangkalian sepadan p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, jangkaannya bersamaan dengan E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Untuk mengetahui sejauh mana nilai-nilai itu tersebar, kita boleh mengira varians &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, dengan &mu; ialah min jujukan tersebut. Nilai &sigma; dipanggil **sisihan piawai**, manakala &sigma;<sup>2</sup> dipanggil **varians**.

Formula itu menerangkan varians nilai-nilai yang diperhatikan (tetapan lalai NumPy). Apabila menganggarkan varians populasi daripada sampel, gunakan varians sampel dengan penyebut `n - 1`; pandas `var()` dan `std()` menggunakan konvensyen ini secara lalai. Varians mempunyai unit kuasa dua; sisihan piawai mempunyai unit asal.

## Mod, Median dan Kuartil

Kadangkala min tidak menggambarkan nilai "tipikal" dengan secukupnya: beberapa pemerhatian ekstrem boleh mengubahnya dengan ketara. Nilai **median** ialah nilai tengah selepas data disusun; jika bilangan pemerhatian genap, biasanya kita mengambil purata dua nilai tengah. Sekurang-kurangnya separuh daripada pemerhatian berada pada atau di bawahnya dan sekurang-kurangnya separuh berada pada atau di atasnya, termasuk nilai yang sama.

Untuk membantu kita memahami taburan data, kita boleh melihat **kuartil**:

* Kuartil pertama, atau Q1, ialah nilai yang menyebabkan 25% data berada di bawahnya
* Kuartil ketiga, atau Q3, ialah nilai yang menyebabkan 75% data berada di bawahnya

Secara grafik, hubungan antara median dengan kuartil boleh ditunjukkan dalam rajah yang dipanggil **plot kotak**:

<img src="../../../../translated_images/ms/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Di sini kita juga mengira **julat antara kuartil** IQR=Q3-Q1, serta nilai yang dipanggil **pencilan** — nilai yang berada di luar sempadan [Q1-1.5*IQR,Q3+1.5*IQR].

Nilai **mod** ialah nilai yang paling kerap diperhatikan dan berguna untuk data kategori seperti warna kegemaran. Jika merah dikodkan sebagai 1 dan biru sebagai 2, min kod tersebut tidak mewakili warna kegemaran yang bermakna; kod itu hanyalah label sewenang-wenangnya. Mod ialah warna yang paling popular. Jika dua atau lebih warna berkongsi bilangan tertinggi, terdapat beberapa mod.

## Data Dunia Sebenar

Apabila menganalisis data daripada kehidupan sebenar, data itu selalunya bukan pemboleh ubah rawak, dalam erti kata kita tidak menjalankan eksperimen dengan hasil yang tidak diketahui. Contohnya, pertimbangkan sekumpulan pemain besbol dan data tubuh mereka, seperti tinggi, berat dan umur. Nombor-nombor itu bukan benar-benar rawak, tetapi kita masih boleh menggunakan konsep matematik yang sama. Contohnya, jujukan berat badan beberapa orang boleh dianggap sebagai jujukan nilai yang diambil daripada suatu pemboleh ubah rawak. Di bawah ialah jujukan berat pemain besbol sebenar daripada [Major League Baseball](http://mlb.mlb.com/index.jsp), yang diambil daripada [set data ini](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (untuk kemudahan anda, hanya 20 nilai pertama ditunjukkan):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Nota**: Untuk melihat contoh penggunaan set data ini, rujuk [buku nota iringan](notebook.ipynb). Terdapat juga beberapa cabaran sepanjang pelajaran ini, dan anda boleh menyelesaikannya dengan menambahkan kod pada buku nota tersebut. Jika anda tidak pasti cara mengendalikan data, jangan risau — kita akan kembali kepada penggunaan Python untuk bekerja dengan data pada masa akan datang. Jika anda tidak tahu cara menjalankan kod dalam Jupyter Notebook, rujuk [artikel ini](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Berikut ialah plot kotak yang menunjukkan min, median dan kuartil bagi data kita:

![Plot Kotak Berat](../../../../translated_images/ms/weight-boxplot.1dbab1c03af26f8a.webp)

Memandangkan data kita mengandungi maklumat tentang peranan pemain yang berbeza **peranan**, kita juga boleh membuat plot kotak mengikut peranan — ini membolehkan kita melihat bagaimana nilai parameter berbeza antara peranan. Kali ini kita akan mempertimbangkan ketinggian:

![Plot kotak mengikut peranan](../../../../translated_images/ms/boxplot_byrole.036b27a1c3f52d42.webp)

Rajah ini menunjukkan bahawa pemain bes pertama dalam sampel ini secara purata lebih tinggi daripada pemain bes kedua. Kemudian kita akan menguji perbezaan itu dengan lebih formal sambil menyatakan andaian dan batasan perbandingan tersebut.

> Model kebarangkalian boleh membantu kita membuat penaakulan tentang pemerhatian, tetapi kita perlu mempertimbangkan cara data dikumpulkan. Rekod mungkin saling bergantung atau tidak mewakili populasi. Penggunaan kaedah statistik semata-mata tidak menjadikan ramalan boleh dipercayai.

Untuk melihat bentuk taburan data kita, kita boleh memplot graf yang dipanggil **histogram**. Paksi X akan menunjukkan beberapa selang berat yang berbeza, yang dipanggil (istilah yang dikenali sebagai **tong**), manakala paksi menegak menunjukkan bilangan kali sampel pemboleh ubah rawak kita berada dalam selang tertentu. 

![Histogram data dunia sebenar](../../../../translated_images/ms/weight-histogram.bfd00caf7fc30b14.webp)

Daripada histogram ini, anda dapat melihat bahawa semua nilai tertumpu di sekitar berat min tertentu, dan semakin jauh kita daripada berat itu, semakin sedikit berat dengan nilai tersebut yang ditemui. Iaitu, berat pemain besbol yang jauh berbeza daripada berat min adalah sangat tidak berkemungkinan. Varians berat menunjukkan sejauh mana berat berkemungkinan berbeza daripada min.

> Populasi yang berbeza, seperti pelajar universiti, mungkin mempunyai min dan varians **serta bentuk taburan yang berbeza**. Model yang dilatih menggunakan pemain besbol tidak semestinya sesuai untuk populasi tersebut. Inilah salah satu sebab kita perlu meneliti siapa yang diwakili dalam set data.
>
## Taburan Normal

Taburan berat yang kita lihat di atas sangat lazim, dan banyak ukuran daripada dunia sebenar mengikut jenis taburan yang sama, tetapi dengan min dan varians yang berbeza. Taburan ini dipanggil **taburan normal**, dan memainkan peranan yang sangat penting dalam statistik.

Taburan normal ialah penghampiran yang berguna untuk sesetengah ukuran, bukannya peraturan bahawa semua ukuran mengikut taburan ini. Selepas menyemak kesesuaian penghampiran itu, kita boleh mensimulasikan berat menggunakan min dan sisihan piawai yang diperhatikan:

```python
samples = np.random.normal(mean,std,1000)
``` 

Jika kita memplot histogram sampel yang dijana, kita akan melihat gambar yang sangat serupa dengan yang ditunjukkan di atas. Jika kita menambah bilangan sampel dan bilangan tong, kita boleh menghasilkan gambar taburan normal yang lebih hampir kepada bentuk ideal:

![Taburan Normal dengan min=0 dan sisihan piawai=1](../../../../translated_images/ms/normal-histogram.dfae0d67c202137d.webp)

*Taburan Normal dengan min=0 dan sisihan piawai=1*

## Selang Keyakinan

Apabila membincangkan berat pemain besbol, kita mengandaikan bahawa terdapat suatu **pemboleh ubah rawak W** yang sepadan dengan taburan kebarangkalian ideal bagi berat semua pemain besbol (yang dipanggil **populasi**). Jujukan berat kita sepadan dengan subset semua pemain besbol yang kita panggil **sampel**. Persoalan yang menarik ialah: bolehkah kita mengetahui parameter taburan W, iaitu min dan varians populasi?

Jawapan paling mudah ialah mengira min dan varians sampel kita. Namun, sampel rawak kita mungkin tidak mewakili keseluruhan populasi dengan tepat. Oleh itu, kita wajar membincangkan **selang keyakinan**.

> Selang **keyakinan 95%** dihasilkan melalui suatu prosedur yang akan merangkumi min populasi tetap dalam kira-kira 95% daripada sampel bebas berulang, berdasarkan andaian prosedur itu. Ini bukan bermaksud bahawa 95% pemain berada dalam selang tersebut atau bahawa selang yang telah dikira mempunyai kebarangkalian 95% untuk mengandungi min itu.

Merentas sampel berulang, min sampel dan titik hujung selang berubah-ubah; min populasi &mu; tidak berubah. Kita memerlukan proses pensampelan yang mewakili populasi serta andaian kebebasan yang sesuai. Selang yang sempit tidak dapat membetulkan pensampelan yang berat sebelah.

Buku nota ini menggunakan **selang-t Student**. Bagi pemerhatian bebas yang bertaburan normal, min sampel piawai yang menggunakan sisihan piawai anggaran mengikut taburan-t Student. Bagi populasi lain, ini mungkin sekadar penghampiran; teliti saiz sampel, kecondongan dan kebergantungan.

> **Fakta menarik**: Taburan Student dinamakan sempena ahli matematik William Sealy Gosset, yang menerbitkan makalahnya menggunakan nama samaran "Student". Beliau bekerja di kilang bir Guinness, dan menurut salah satu versi, majikannya tidak mahu orang awam mengetahui bahawa mereka menggunakan ujian statistik untuk menentukan kualiti bahan mentah.

Untuk aras keyakinan p, ambil kuantil positif `(1+p)/2` taburan t Student dengan `n-1` darjah kebebasan. Selangnya ialah X&pm;A*D/&radic;n, dengan X ialah min sampel dan D ialah sisihan piawai sampel.

> **Nota**: Kami juga tidak membincangkan konsep penting [darjah kebebasan](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), yang penting berkaitan dengan taburan Student. Anda boleh merujuk buku statistik yang lebih lengkap untuk memahami konsep ini dengan lebih mendalam.

Contoh pengiraan selang keyakinan bagi berat dan ketinggian diberikan dalam [notebook yang disertakan](notebook.ipynb).

| p | Min berat |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Berat dinyatakan dalam paun dan ketinggian dalam inci. Fail TSV yang disertakan menyimpan **ketinggian sebelum berat**. Kami mengetepikan satu nilai berat yang tiada dan bukannya mereka nilai berdasarkan pemain sebelumnya; 1,033 nilai berat yang diperhatikan menyumbang kepada selang ini.

Perhatikan bahawa semakin tinggi kebarangkalian keyakinan, semakin lebar selang keyakinan. 

## Pengujian Hipotesis 

Dalam set data pemain besbol kami, terdapat pelbagai peranan pemain, yang diringkaskan di bawah (lihat [notebook yang disertakan](notebook.ipynb) untuk melihat cara jadual ini boleh dikira):

| Peranan | Ketinggian | Berat | Bilangan |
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

Kita dapat melihat bahawa purata ketinggian pemain bes pertama lebih tinggi daripada pemain bes kedua. Oleh itu, kita mungkin terdorong untuk membuat kesimpulan bahawa **pemain bes pertama lebih tinggi daripada pemain bes kedua**.

> Pernyataan ini dipanggil **hipotesis**, kerana kita tidak tahu sama ada fakta itu benar atau tidak.

Namun begitu, tidak semestinya jelas sama ada kita boleh membuat kesimpulan ini. Daripada perbincangan di atas, kita tahu bahawa setiap min mempunyai selang keyakinan yang berkaitan dengannya, maka perbezaan ini mungkin sekadar ralat statistik. Kita memerlukan kaedah yang lebih formal untuk menguji hipotesis kita.

Mari kita kira selang keyakinan secara berasingan bagi ketinggian pemain bes pertama dan kedua:

| Keyakinan | Pemain Bes Pertama | Pemain Bes Kedua |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Selang yang dipaparkan tidak bertindih, menandakan adanya perbezaan. Membandingkan selang berasingan tidak sama dengan menguji perbezaan, dan kedua-dua pendekatan itu tidak membuktikan dakwaan tentang setiap pemain atau keseluruhan populasi.

Secara lebih formal, masalah yang kita cuba selesaikan ialah menentukan sama ada **dua taburan kebarangkalian adalah sama**, atau sekurang-kurangnya mempunyai parameter yang sama. Kita perlu menggunakan ujian yang berbeza bergantung pada taburan tersebut. Jika kita tahu bahawa taburan kita adalah normal, kita boleh menggunakan **[ujian-t Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Di sini kita menggunakan **ujian-t dua sampel Welch**, yang tidak mengandaikan varians populasi adalah sama. Hipotesis nolnya menyatakan bahawa purata ketinggian kedua-dua populasi adalah sama. Statistik-t menyatakan perbezaan min yang diperhatikan berbanding ralat piawai anggarannya.

Fungsi SciPy `ttest_ind(..., equal_var=False)` memulangkan statistik-t dan nilai-p dua hala. Nilai-p ialah kebarangkalian, **dengan andaian hipotesis nol dan andaian ujian adalah benar,**, untuk memperoleh keputusan yang sekurang-kurangnya sama ekstrem dengan keputusan yang diperhatikan. Nilai-p bukan kebarangkalian bahawa hipotesis nol itu benar. Pilih aras keertian sebelum menjalankan ujian dan laporkan perbezaan dalam inci serta nilai-p.

Sebagai contoh, perbandingan ketinggian pemain bes pertama dan kedua memberikan hasil berikut: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Nilai-p yang kecil ialah bukti yang menentang kesamaan purata ketinggian berdasarkan andaian ujian. Purata ketinggian pemain bes pertama dalam sampel ini kira-kira 2.64 inci lebih tinggi. Perbandingan pemerhatian ini tidak membuktikan bahawa bermain pada posisi tertentu menyebabkan perbezaan ketinggian.

Terdapat juga pelbagai jenis hipotesis lain yang mungkin ingin kita uji, contohnya:

* Menilai sama ada data yang diperhatikan selaras dengan taburan tertentu; kegagalan menolak hipotesis tidak membuktikan taburan itu benar.
* Menguji min populasi berbanding nilai tertentu
* Membandingkan min beberapa sampel (cth. apakah perbezaan tahap kebahagiaan antara kumpulan umur yang berbeza)

## Hukum Nombor Besar dan Teorem Had Pusat

Teorem **had pusat** menerangkan sebab anggaran normal muncul bagi purata. Bagi cerapan yang bebas dan bertaburan sama dengan min terhingga &mu; serta varians positif terhingga &sigma;<sup>2</sup>, min sampel piawai menghampiri taburan normal apabila N bertambah. Apabila N cukup besar, min sampel `(X₁ + ... + Xₙ)/N` kira-kira bertaburan normal dengan min &mu; dan varians &sigma;<sup>2</sup>/N.

> Hal ini berkaitan dengan taburan min sampel berulang, bukannya taburan cerapan asal. Teorem ini tidak terpakai kepada cerapan bersandar sewenang-wenangnya atau taburan dengan varians tak terhingga tanpa syarat tambahan.

Hukum **nombor besar** ialah hasil yang berbeza: berdasarkan andaian yang sesuai, min sampel menghampiri &mu; apabila saiz sampel meningkat. Hukum ini tidak menjanjikan kesamaan tepat dalam sampel terhingga.

## Kovarians dan Korelasi

Salah satu perkara yang dilakukan dalam sains data ialah mencari hubungan antara data. Kita mengatakan bahawa dua jujukan **berkorelasi** apabila kedua-duanya menunjukkan tingkah laku yang serupa pada masa yang sama, iaitu sama ada meningkat/atau menurun serentak, atau satu jujukan meningkat apabila jujukan yang lain menurun dan sebaliknya. Dengan kata lain, nampaknya terdapat hubungan antara dua jujukan itu.

> Korelasi sahaja tidak membuktikan hubungan sebab-akibat. Pemboleh ubah pengeliru, kesan pemilihan dan kebetulan boleh menghasilkan perkaitan. Plotkan data dan periksa cara data dikumpulkan sebelum mentafsir korelasi.

 Dari segi matematik, konsep utama yang menunjukkan hubungan antara dua pemboleh ubah rawak ialah **kovarians**, yang dikira seperti berikut: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Kita mengira sisihan kedua-dua pemboleh ubah daripada nilai min masing-masing, kemudian mendarabkan sisihan itu. Jika kedua-dua pemboleh ubah menyimpang seiring, hasil darabnya sentiasa positif lalu menyumbang kepada kovarians positif. Jika kedua-dua pemboleh ubah menyimpang secara tidak seiring (iaitu satu berada di bawah purata apabila satu lagi berada di atas purata), kita akan sentiasa mendapat nombor negatif yang menyumbang kepada kovarians negatif. Jika sisihan kedua-dua pemboleh ubah tidak bersandar, jumlahnya kira-kira sifar.

Kovarians bergantung pada unit ukuran. Dengan membahagikannya dengan kedua-dua sisihan piawai, kita memperoleh **korelasi Pearson**, antara -1 dengan 1 apabila kedua-dua pemboleh ubah mempunyai varians bukan sifar. Nilai 1 dan -1 menandakan hubungan linear positif dan negatif yang sempurna; 0 bermaksud tiada hubungan linear, **bukannya tiada kebergantungan**. Sebagai contoh, X dan X² boleh mempunyai korelasi sifar bagi taburan X yang simetri, walaupun kedua-duanya saling bergantung.

**Contoh**: Kita boleh mengira korelasi antara berat dengan ketinggian pemain besbol daripada set data yang disebutkan di atas:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Hasilnya, kita memperoleh **matriks korelasi** seperti yang berikut:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Dalam matriks korelasi C, C<sub>ij</sub> ialah korelasi antara pemboleh ubah S<sub>i</sub> dengan S<sub>j</sub>. Nilai pepenjuru ialah 1 apabila pemboleh ubah tersebut mempunyai varians bukan sifar dan bilangan cerapan sah yang mencukupi. Lajur malar atau yang mempunyai cerapan tidak mencukupi boleh menghasilkan nilai yang tidak ditakrifkan (`NaN`) sebagai gantinya.

Dalam kes kita, nilai 0.53 menunjukkan bahawa terdapat sedikit korelasi antara berat dengan ketinggian seseorang. Kita juga boleh memplotkan satu nilai berbanding nilai yang lain untuk melihat hubungan itu secara visual:

![Hubungan antara berat dengan ketinggian](../../../../translated_images/ms/weight-height-relationship.3f06bde4ca2aba99.webp)

> Lebih banyak contoh korelasi dan kovarians boleh didapati dalam [notebook yang disertakan](notebook.ipynb).

## Kesimpulan

Dalam bahagian ini, kita telah mempelajari:

* sifat statistik asas data, seperti min, varians, mod dan kuartil
* pelbagai taburan pemboleh ubah rawak, termasuk taburan normal
* cara mencari korelasi antara pelbagai sifat
* cara menggunakan ujian statistik untuk menilai bukti bagi hipotesis tanpa mendakwa bahawa hipotesis itu terbukti,
* cara mengira selang keyakinan bagi pemboleh ubah rawak berdasarkan sampel data

Walaupun senarai topik kebarangkalian dan statistik ini sememangnya tidak menyeluruh, topik-topik ini sepatutnya cukup untuk memberikan anda permulaan yang baik dalam kursus ini.

## 🚀 Cabaran

Gunakan kod contoh dalam notebook untuk menguji hipotesis lain bahawa: 

1. Pemain bes pertama lebih berusia daripada pemain bes kedua
2. Pemain bes pertama lebih tinggi daripada pemain bes ketiga
3. Pemain hentian pendek lebih tinggi daripada pemain bes kedua

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Ulasan & Pembelajaran Kendiri

Kebarangkalian dan statistik ialah topik yang begitu luas sehingga wajar mempunyai kursusnya sendiri. Jika anda berminat untuk mendalami teorinya, anda boleh terus membaca beberapa buku berikut:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) dari Universiti New York mempunyai nota kuliah yang sangat baik [Kebarangkalian dan Statistik untuk Sains Data](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (tersedia dalam talian)
1. [Peter dan Andrew Bruce. Statistik Praktikal untuk Saintis Data.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[kod contoh dalam R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistik untuk Sains Data](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[kod contoh dalam R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Tugasan

[Kajian Diabetes Kecil](assignment.md)

## Penghargaan

Pelajaran ini ditulis dengan ♥️ oleh [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->