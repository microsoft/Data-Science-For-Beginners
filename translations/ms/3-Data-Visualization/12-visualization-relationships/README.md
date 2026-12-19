# Memvisualisasikan Hubungan: Segala-galanya tentang Madu 🍯

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Memvisualisasikan Hubungan - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Meneruskan contoh berfokuskan alam semula jadi, terokai hubungan antara pengeluaran madu, bilangan koloni, hasil dan harga menggunakan set data yang diperoleh daripada [Jabatan Pertanian Amerika Syarikat](https://www.nass.usda.gov/About_NASS/index.php). Baris-baris ini menerangkan negeri dan tahun, bukan jenis madu.

Set data sejarah ini mempunyai 626 pemerhatian merentas 44 negeri A.S. dari 1998–2012, dengan satu baris bagi setiap negeri pelapor/tahun. Liputan berbeza mengikut tahun. Harga ialah USD nominal bagi setiap paun (tidak diselaraskan mengikut inflasi); pengeluaran diukur dalam paun dan hasil dalam paun bagi setiap koloni. Pemerhatian ini boleh menunjukkan perkaitan, tetapi tidak dapat menentukan punca perubahan kesihatan lebah atau menggambarkan keadaan hari ini.

Anda boleh bertanya bagaimana pengeluaran dan harga berubah dalam sesebuah negeri, atau membandingkan hasil bagi setiap koloni antara negeri. Tempoh ini bertindih dengan laporan tentang [gangguan keruntuhan koloni](https://npic.orst.edu/envir/ccd.html), tetapi set data ini tidak mengandungi ukuran langsung tentang gangguan itu, penyakit atau kesihatan lebah individu.

## [Kuiz pra-kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Dalam pelajaran ini, anda boleh menggunakan Seaborn, yang pernah anda gunakan sebelum ini, sebagai pustaka yang baik untuk memvisualisasikan hubungan antara pemboleh ubah. Penggunaan Seaborn yang amat menarik ialah `relplot` fungsi yang membolehkan plot serakan dan plot garis memvisualisasikan '[hubungan statistik](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)' dengan pantas, lalu membantu saintis data memahami dengan lebih baik hubungan antara pemboleh ubah.

## Plot serakan

Gunakan plot serakan untuk menunjukkan perubahan harga madu dari tahun ke tahun bagi setiap negeri. Seaborn, dengan menggunakan `relplot`, mengumpulkan data negeri dengan mudah dan memaparkan titik data bagi data kategori dan berangka. 

Mari mulakan dengan mengimport data dan Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Anda dapat melihat bahawa data madu mempunyai beberapa lajur yang menarik, termasuk tahun dan harga bagi setiap paun. Mari terokai data ini, dikumpulkan mengikut negeri A.S.:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Cipta plot serakan asas untuk menunjukkan hubungan antara harga madu bagi setiap paun dengan negeri asalnya di A.S. Jadikan `y` paksi cukup tinggi untuk memaparkan semua negeri:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![plot serakan 1](../../../../translated_images/ms/scatter1.5e1aa5fd6706c5d1.webp)

Sekarang, paparkan data yang sama dengan skema warna madu untuk menunjukkan perubahan harga sepanjang tahun. Anda boleh melakukannya dengan menambahkan parameter 'hue' untuk menunjukkan perubahan dari tahun ke tahun:

> ✅ Untuk nilai tersusun seperti tahun, pilih palet berjujukan dengan peralihan jelas daripada cerah kepada gelap. Lihat [panduan palet warna Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Kekalkan petunjuk dan alternatif berbentuk jadual; warna sahaja tidak dapat diakses oleh semua pembaca.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![plot serakan 2](../../../../translated_images/ms/scatter2.c0041a58621ca702.webp)

Semak nilai sebenar sesebuah negeri dan jangan bergantung pada warna sahaja. Harga nominal Arizona lebih tinggi pada penghujung tempoh berbanding permulaannya, tetapi harganya tidak meningkat setiap tahun:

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


Satu lagi cara untuk mengekodkan tahun ialah menggunakan saiz titik dan bukannya warna. Titik yang lebih besar mewakili tahun yang lebih lewat, bukannya harga yang lebih tinggi; kedudukan mendatar masih menunjukkan harga. Petunjuk saiz membantu pembaca membezakan kedua-dua pengekodan:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Anda dapat melihat saiz titik semakin meningkat secara beransur-ansur.

![plot serakan 3](../../../../translated_images/ms/scatter3.3c160a3d1dcb36b3.webp)

Mungkinkah perubahan dalam pengeluaran membantu menjelaskan corak harga? Ini persoalan untuk disiasat, bukannya kesimpulan. Rekod ini sahaja tidak dapat membezakan bekalan, permintaan, inflasi, perubahan pelaporan atau kesan alam sekitar. Mulakan dengan membandingkan ringkasan tahunan.

## Carta garis

Soalan: Adakah harga madu bagi setiap paun meningkat dengan jelas dari tahun ke tahun? Cara paling mudah untuk mengetahuinya ialah dengan mencipta satu carta garis:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Purata harga negeri secara umumnya meningkat sepanjang tempoh tersebut, tetapi bukan pada setiap tahun. Contohnya, harga meningkat daripada kira-kira $1.37/lb pada 2002 kepada $1.49/lb pada 2003, kemudian turun kepada $1.28/lb pada 2004. Bilangan negeri pelapor juga berubah daripada 44 kepada 41 pada 2004.

![carta garis 1](../../../../translated_images/ms/line1.f36eb465229a3b1f.webp)

✅ Kami mengagregatkan data secara eksplisit sebelum memplot: `mean_price` ialah purata tanpa pemberat bagi harga negeri pelapor, bukannya harga nasional yang diberi pemberat mengikut pengeluaran. `totalprod` dan `numcol` ialah jumlah keseluruhan bagi negeri pelapor. `yieldpercol` ialah jumlah pengeluaran dibahagi jumlah koloni (hasil berpemberat mengikut koloni). `estimator=None, errorbar=None` menghalang pengagregatan kedua atau jalur keyakinan bootstrap. Julat di sekitar purata negeri tidak menggambarkan ketidakpastian tentang jumlah nasional. Lihat [tutorial perhubungan Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

Adakah pengeluaran madu negeri pelapor meningkat atau menurun dari 2002 hingga 2003? Bandingkan jumlah tahunan:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![carta garis 2](../../../../translated_images/ms/line2.a5b3493dc01058af.webp)

Pengeluaran meningkat daripada 171,265,000 lb pada 2002 kepada 181,372,000 lb pada 2003, dengan 44 negeri pelapor pada kedua-dua tahun. Pengeluaran dan purata harga negeri meningkat dalam tempoh itu; penjelasan ringkas bahawa “pengeluaran yang lebih rendah bermakna harga lebih tinggi” tidak menggambarkan perbandingan ini.

Perbandingan ini tidak mengenal pasti punca perubahan harga. Seterusnya, periksa pemerhatian pada peringkat negeri untuk melihat corak yang terlindung oleh jumlah tahunan.

## Grid faset

Satu **grid faset** mengulang carta yang sama dalam panel berasingan mengikut kumpulan pemerhatian. Di sini, setiap panel menunjukkan satu tahun dengan pemboleh ubah dan skala paksi yang sama, lalu memudahkan perbandingan. Lima belas panel tahunan sudah pun banyak: elakkan pemisahan mengikut negeri dan tahun sekali gus, kecuali jika pembaca masih dapat memahami hasilnya.

Cipta grid faset dengan terus menggunakan `relplot` seperti yang disarankan oleh [dokumentasi Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Setiap titik ialah pemerhatian negeri/tahun. Jangan sambungkan negeri yang berlainan dengan garis: negeri tidak mempunyai urutan semula jadi pada paksi ini. Bandingkan hasil dan bilangan koloni bagi setiap tahun, dengan tiga faset pada setiap baris:

![grid faset](../../../../translated_images/ms/facet.6a34851dcd540050.webp)

Cari negeri dengan bilangan koloni atau hasil yang luar biasa tinggi, dan sahkan sebarang titik yang menarik dengan merujuk jadual. Panel yang kelihatan serupa tidak membuktikan bahawa keadaan tidak berubah.

## Plot Garis Dwi

Carta **garis dwi-paksi** berkongsi satu paksi mendatar tetapi memberikan skala menegak yang berasingan kepada setiap siri. Fungsi [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) Matplotlib membolehkan anda membandingkan jumlah bilangan koloni dengan hasil bagi setiap koloni, yang mempunyai unit berbeza. Baca setiap garis berdasarkan paksi berlabelnya sendiri:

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

![plot bertindih](../../../../translated_images/ms/dual-line.a4c28ce659603fab.webp)

Paksi dwi mempunyai skala yang dipilih secara berasingan: persilangan tidak bermakna nilainya sama atau menunjukkan sebab-akibat. Cuba carta berasingan yang dijajarkan secara menegak sebagai alternatif yang kurang mengelirukan. Imej sejarah di atas menggambarkan versi terdahulu; contoh boleh laksana kini menunjukkan jumlah negeri pelapor, hasil berpemberat dan faset serakan secara eksplisit. Tafsirkan tempoh 1998–2012 sahaja dan semak `annual['states']` perubahan liputan.

Terbanglah, lebah, terbanglah!

🐝❤️

## 🚀 Cabaran

Dalam pelajaran ini, anda telah mempelajari sedikit lagi tentang kegunaan plot serakan dan grid garis, termasuk grid faset. Cabar diri anda untuk mencipta grid faset menggunakan set data yang berbeza, mungkin set data yang anda gunakan sebelum mengikuti pelajaran ini. Perhatikan tempoh masa yang diperlukan untuk menciptanya dan cara anda perlu berhati-hati tentang bilangan grid yang perlu dilukis menggunakan teknik ini.

## [Kuiz pascakuliahan](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ulasan & Pembelajaran Kendiri

Plot garis boleh jadi ringkas atau agak rumit. Luangkan sedikit masa untuk membaca [dokumentasi Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) tentang pelbagai cara untuk membinanya. Cuba tingkatkan carta garis yang anda bina dalam pelajaran ini dengan kaedah lain yang disenaraikan dalam dokumentasi.

## Tugasan

[Selami sarang lebah](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->