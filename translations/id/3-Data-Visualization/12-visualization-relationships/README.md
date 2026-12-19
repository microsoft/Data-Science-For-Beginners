# Memvisualisasikan Hubungan: Semua tentang Madu 🍯

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Memvisualisasikan Hubungan - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Melanjutkan contoh yang berfokus pada alam, jelajahi hubungan antara produksi madu, jumlah koloni, hasil, dan harga menggunakan kumpulan data yang bersumber dari [Departemen Pertanian Amerika Serikat](https://www.nass.usda.gov/About_NASS/index.php). Baris-barisnya menggambarkan negara bagian dan tahun, bukan varietas madu.

Kumpulan data historis ini memiliki 626 observasi dari 44 negara bagian AS pada 1998–2012, dengan satu baris untuk setiap negara bagian pelapor/tahun. Cakupannya bervariasi tiap tahun. Harga dinyatakan dalam USD nominal per pon (dan tidak disesuaikan dengan inflasi); produksi diukur dalam pon dan hasil dalam pon per koloni. Observasi ini dapat menunjukkan keterkaitan, tetapi tidak dapat memastikan penyebab perubahan kesehatan lebah atau menggambarkan kondisi saat ini.

Anda dapat menanyakan bagaimana produksi dan harga bervariasi dalam suatu negara bagian, atau membandingkan hasil per koloni antarnegara bagian. Periode ini beririsan dengan laporan tentang [gangguan keruntuhan koloni](https://npic.orst.edu/envir/ccd.html), tetapi kumpulan data ini tidak memuat pengukuran langsung tentang gangguan tersebut, penyakit, ataupun kesehatan lebah secara individual.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Dalam pelajaran ini, Anda dapat menggunakan Seaborn, yang pernah Anda gunakan sebelumnya, sebagai pustaka yang bagus untuk memvisualisasikan hubungan antarvariabel. Yang sangat menarik adalah penggunaan `relplot` fungsi yang memungkinkan diagram sebar dan diagram garis dengan cepat memvisualisasikan “[hubungan statistik](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, yang membantu ilmuwan data memahami dengan lebih baik bagaimana variabel saling berhubungan.

## Diagram Sebar

Gunakan diagram sebar untuk menunjukkan perubahan harga madu dari tahun ke tahun pada setiap negara bagian. Seaborn, dengan menggunakan `relplot`, dengan praktis mengelompokkan data negara bagian dan menampilkan titik data untuk data kategoris maupun numerik. 

Mari mulai dengan mengimpor data dan Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Anda akan melihat bahwa data madu memiliki beberapa kolom menarik, termasuk tahun dan harga per pon. Mari jelajahi data ini, yang dikelompokkan berdasarkan negara bagian AS:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Buat diagram sebar sederhana untuk menunjukkan hubungan antara harga madu per pon dan negara bagian asalnya di AS. Buat `y` sumbu cukup tinggi untuk menampilkan semua negara bagian:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![diagram sebar 1](../../../../translated_images/id/scatter1.5e1aa5fd6706c5d1.webp)

Sekarang, tampilkan data yang sama dengan skema warna madu untuk menunjukkan perubahan harga dari tahun ke tahun. Anda dapat melakukannya dengan menambahkan parameter 'hue' untuk menunjukkan perubahan tahunan:

> ✅ Untuk nilai berurutan seperti tahun, pilih palet berurutan dengan gradasi jelas dari terang ke gelap. Lihat [panduan palet warna Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Sertakan legenda dan alternatif berbentuk tabel; warna saja tidak dapat diakses oleh semua pembaca.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![diagram sebar 2](../../../../translated_images/id/scatter2.c0041a58621ca702.webp)

Periksa nilai aktual suatu negara bagian alih-alih hanya mengandalkan warna. Harga nominal Arizona lebih tinggi di akhir periode daripada di awal, tetapi tidak naik setiap tahun:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Cara lain untuk merepresentasikan tahun adalah dengan ukuran titik, bukan warna. Titik yang lebih besar menunjukkan tahun yang lebih akhir, bukan harga yang lebih tinggi; posisi horizontal tetap menunjukkan harga. Legenda ukuran membantu pembaca membedakan kedua representasi tersebut:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Anda dapat melihat ukuran titik yang bertambah secara bertahap.

![diagram sebar 3](../../../../translated_images/id/scatter3.3c160a3d1dcb36b3.webp)

Apakah perubahan produksi dapat membantu menjelaskan pola harga? Ini adalah pertanyaan untuk diselidiki, bukan kesimpulan. Catatan ini saja tidak dapat memisahkan pengaruh pasokan, permintaan, inflasi, perubahan pelaporan, atau lingkungan. Mulailah dengan membandingkan ringkasan tahunan.

## Diagram Garis

Pertanyaan: Apakah harga madu per pon jelas meningkat dari tahun ke tahun? Cara termudah untuk mengetahuinya adalah dengan membuat satu diagram garis:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Harga rata-rata negara bagian umumnya naik sepanjang periode tersebut, tetapi tidak setiap tahun. Misalnya, harganya naik dari sekitar $1.37/lb pada 2002 menjadi $1.49/lb pada 2003, lalu turun menjadi $1.28/lb pada 2004. Jumlah negara bagian pelapor juga berubah dari 44 menjadi 41 pada 2004.

![diagram garis 1](../../../../translated_images/id/line1.f36eb465229a3b1f.webp)

✅ Kami mengagregasikan data secara eksplisit sebelum membuat diagram: `mean_price` adalah rata-rata tanpa pembobotan dari harga negara bagian pelapor, bukan harga nasional yang dibobot berdasarkan produksi. `totalprod` dan `numcol` merupakan total dari negara bagian pelapor. `yieldpercol` adalah total produksi dibagi total koloni (hasil yang dibobot berdasarkan koloni). `estimator=None, errorbar=None` mencegah agregasi kedua atau pita kepercayaan bootstrap. Rentang di sekitar rata-rata harga negara bagian tidak menyatakan ketidakpastian tentang total nasional. Lihat [tutorial relasional Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

Apakah produksi madu negara bagian pelapor meningkat atau menurun dari 2002 ke 2003? Bandingkan total tahunan:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![diagram garis 2](../../../../translated_images/id/line2.a5b3493dc01058af.webp)

Produksi meningkat dari 171.265.000 lb pada 2002 menjadi 181.372.000 lb pada 2003, dengan 44 negara bagian pelapor pada kedua tahun tersebut. Produksi dan harga rata-rata negara bagian sama-sama naik selama periode itu; penjelasan sederhana bahwa “produksi yang lebih rendah berarti harga yang lebih tinggi” tidak menggambarkan perbandingan ini.

Perbandingan ini tidak mengidentifikasi penyebab perubahan harga. Selanjutnya, periksa observasi tingkat negara bagian untuk melihat pola yang tersembunyi oleh total tahunan.

## Grid Faset

Sebuah **grid faset** mengulang diagram yang sama dalam panel terpisah untuk kelompok observasi. Di sini, setiap panel menampilkan satu tahun dengan variabel dan skala sumbu yang sama, sehingga perbandingan menjadi lebih mudah. Lima belas panel tahunan sudah cukup banyak: hindari pemisahan berdasarkan negara bagian sekaligus tahun kecuali pembaca masih dapat memahami hasilnya.

Buat grid faset dengan tetap menggunakan `relplot` seperti yang direkomendasikan oleh [dokumentasi Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Setiap titik adalah observasi negara bagian/tahun. Jangan hubungkan negara bagian yang berbeda dengan garis: tidak ada urutan alami pada sumbu ini. Bandingkan hasil dan jumlah koloni pada setiap tahun, dengan tiga faset per baris:

![grid faset](../../../../translated_images/id/facet.6a34851dcd540050.webp)

Carilah negara bagian dengan jumlah koloni atau hasil yang sangat tinggi, lalu cocokkan titik yang menarik dengan tabel. Panel yang tampak serupa bukan bukti bahwa kondisinya tidak berubah.

## Diagram Garis dengan Dua Sumbu

Sebuah **diagram garis dua sumbu** menggunakan satu sumbu horizontal, tetapi memberikan skala vertikal tersendiri untuk setiap rangkaian data. Fitur Matplotlib [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) memungkinkan Anda membandingkan jumlah total koloni dengan hasil per koloni, yang memiliki satuan berbeda. Bacalah setiap garis dengan mengacu pada sumbunya sendiri yang berlabel:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![diagram yang ditumpuk](../../../../translated_images/id/dual-line.a4c28ce659603fab.webp)

Kedua sumbu memiliki skala yang dipilih secara terpisah: perpotongan garis tidak berarti nilainya sama atau menunjukkan hubungan sebab-akibat. Cobalah diagram terpisah yang disusun sejajar secara vertikal sebagai alternatif yang lebih jelas. Gambar historis di atas menunjukkan versi terdahulu; contoh yang dapat dijalankan kini menampilkan total eksplisit dari negara bagian pelapor, hasil berbobot, dan faset diagram sebar. Tafsirkan hanya periode 1998–2012 dan periksa `annual['states']` perubahan cakupan.

Ayo, lebah, ayo!!

🐝❤️

## 🚀 Tantangan

Dalam pelajaran ini, Anda telah mempelajari lebih banyak kegunaan diagram sebar dan grid garis, termasuk grid faset. Tantang diri Anda untuk membuat grid faset menggunakan kumpulan data lain, mungkin yang pernah Anda gunakan sebelum pelajaran ini. Perhatikan berapa lama waktu yang dibutuhkan dan pastikan Anda mempertimbangkan dengan cermat berapa banyak grid yang perlu digambar menggunakan teknik ini.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Tinjauan & Belajar Mandiri

Diagram garis bisa sederhana atau cukup rumit. Bacalah sedikit [dokumentasi Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) tentang berbagai cara untuk membuatnya. Cobalah menyempurnakan diagram garis yang Anda buat dalam pelajaran ini dengan metode lain yang tercantum dalam dokumentasi.

## Tugas

[Jelajahi sarang lebah](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->