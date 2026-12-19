# Memvisualisasikan Hubungan: Segala-galanya tentang Madu 🍯

|![ Nota lakaran oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ms/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Memvisualisasikan Hubungan - _Nota lakaran oleh [@nitya](https://twitter.com/nitya)_ |

Meneruskan contoh berfokuskan alam semula jadi, terokai hubungan antara pengeluaran madu, bilangan koloni, hasil dan harga menggunakan set data yang diperoleh daripada [Jabatan Pertanian Amerika Syarikat](https://www.nass.usda.gov/About_NASS/index.php). Baris-barisnya menerangkan negeri dan tahun, bukannya jenis madu.

Set data ini mengandungi 626 pemerhatian negeri pelapor/tahun dari 1998–2012. Lajurnya merekodkan bilangan koloni, hasil bagi setiap koloni, jumlah pengeluaran, stok, harga bagi setiap paun dan nilai pengeluaran. Tidak semua negeri muncul pada setiap tahun.

Anda boleh bertanya bagaimana pengeluaran dan harga berubah dalam sesebuah negeri, atau membandingkan hasil bagi setiap koloni antara negeri. Tempoh ini bertindih dengan laporan tentang [gangguan keruntuhan koloni](https://npic.orst.edu/envir/ccd.html), tetapi set data ini tidak mengandungi ukuran langsung tentang gangguan itu, penyakit atau kesihatan lebah individu.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Gunakan `geom_point()` dan `geom_line()` ggplot2 untuk meneroka [hubungan statistik](https://ggplot2.tidyverse.org/). Mulakan dengan pemerhatian individu, kemudian ringkaskan secara eksplisit nilai yang diperlukan untuk garis tahunan.

## Plot serakan

Gunakan plot serakan untuk menunjukkan perubahan harga madu dari tahun ke tahun bagi setiap negeri. ggplot2, dengan menggunakan `ggplot` dan `geom_point`, mengelompokkan data negeri dengan mudah serta memaparkan titik data bagi data kategori dan numerik. 

Mari mulakan dengan mengimport data:

Mulakan R dalam direktori pelajaran ini dengan `ggplot2` telah dipasang; lihat [Panduan persediaan dan pengesahan R](../README.md). 626 pemerhatian ini meliputi 44 negeri pelapor pada 1998–2012, dengan liputan yang berbeza-beza mengikut tahun. Pengeluaran diukur dalam paun, hasil dalam paun bagi setiap koloni, dan harga dalam USD nominal bagi setiap paun (tidak diselaraskan mengikut inflasi). Set data sejarah ini tidak dapat menentukan punca perubahan kesihatan lebah atau menggambarkan keadaan semasa.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Anda akan mendapati data madu ini mempunyai beberapa lajur yang menarik, termasuk tahun dan harga bagi setiap paun. Mari terokai data ini dengan mengelompokkannya mengikut negeri di A.S.:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Bina plot serakan asas untuk menunjukkan hubungan antara harga madu bagi setiap paun dengan negeri asalnya di A.S. Jadikan `y` paksi cukup tinggi untuk memaparkan semua negeri:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![plot serakan 1](../../../../../translated_images/ms/scatter1.86b8900674d88b26.webp)

Sekarang petakan tahun kepada skala warna berterusan untuk menunjukkan bila setiap pemerhatian direkodkan:

> ✅ Ketahui tentang skala [viridis yang seragam dari segi persepsi](https://ggplot2.tidyverse.org/reference/scale_viridis.html), yang direka supaya kekal berguna bagi bentuk kekurangan penglihatan warna yang lazim.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![plot serakan 2](../../../../../translated_images/ms/scatter2.4d1cbc693bad20e2.webp)

Semak nilai sebenar sesebuah negeri dan jangan hanya bergantung pada warna. Harga nominal Arizona lebih tinggi pada penghujung tempoh berbanding pada permulaannya, tetapi harganya tidak meningkat setiap tahun. Kekalkan jadual di samping carta sebagai cara yang mudah diakses untuk mendapatkan semula nilai tepat:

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


Satu lagi cara untuk mengekodkan tahun ialah saiz titik. Titik yang lebih besar mewakili tahun yang lebih lewat, bukannya harga yang lebih tinggi; kedudukan mendatar masih menunjukkan harga. Kekalkan petunjuk saiz untuk membezakan pengekodan ini.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Anda dapat melihat saiz titik meningkat secara beransur-ansur.

![plot serakan 3](../../../../../translated_images/ms/scatter3.722d21e6f20b3ea2.webp)

Mungkinkah perubahan dalam pengeluaran membantu menjelaskan corak harga? Ini ialah soalan untuk disiasat, bukannya kesimpulan. Rekod ini sahaja tidak dapat membezakan kesan bekalan, permintaan, inflasi, perubahan pelaporan atau alam sekitar. Mulakan dengan membandingkan ringkasan tahunan.

## Carta garis

Soalan: Adakah terdapat kenaikan harga madu yang jelas bagi setiap paun dari tahun ke tahun? Cara paling mudah untuk mengetahuinya ialah dengan mencipta satu carta garis:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` ialah min tanpa pemberat bagi harga negeri pelapor, bukannya harga nasional berwajaran. `totalprod` dan `numcol` ialah jumlah bagi negeri pelapor; `yieldpercol` ialah jumlah pengeluaran dibahagikan dengan jumlah koloni. `geom_line()` menghubungkan ringkasan tahunan yang dinyatakan secara eksplisit ini tanpa pelicinan atau jalur keyakinan. Selang di sekitar min negeri tidak mengukur ketidakpastian tentang jumlah nasional.

Harga min negeri secara umumnya meningkat sepanjang tempoh ini, tetapi bukan setiap tahun. Contohnya, harga meningkat daripada kira-kira $1.37/paun pada 2002 kepada $1.49/paun pada 2003, kemudian turun kepada $1.28/paun pada 2004. Bilangan negeri pelapor juga berubah daripada 44 kepada 41 pada 2004.

![carta garis 1](../../../../../translated_images/ms/line1.299b576fbb2a59e6.webp)

Adakah pengeluaran madu negeri pelapor meningkat atau menurun dari 2002 hingga 2003? Bandingkan jumlah tahunan:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![carta garis 2](../../../../../translated_images/ms/line2.3b18fcda7176ceba.webp)

Pengeluaran meningkat daripada 171,265,000 paun pada 2002 kepada 181,372,000 paun pada 2003, dengan 44 negeri pelapor pada kedua-dua tahun. Pengeluaran dan harga min negeri meningkat dalam tempoh itu; penjelasan mudah seperti “pengeluaran yang lebih rendah bermakna harga lebih tinggi” tidak menggambarkan perbandingan ini.

Perbandingan ini tidak mengenal pasti punca perubahan harga. Seterusnya, periksa pemerhatian pada peringkat negeri untuk melihat corak yang tersembunyi dalam jumlah tahunan.

## Grid faset

Satu **grid faset** mengulangi carta yang sama dalam panel berasingan bagi kumpulan pemerhatian (di sini, satu tahun bagi setiap panel). Gunakan pemboleh ubah paksi dan skala yang sama untuk memudahkan perbandingan. ggplot2 memplot setiap pemerhatian/tahun negeri sebagai titik; jangan sambungkan negeri yang berbeza dengan garis kerana negeri tidak mempunyai susunan semula jadi pada paksi ini.

Cipta grid faset dengan menggunakan `facet_wrap` seperti yang disyorkan oleh [dokumentasi ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Dalam visualisasi ini, anda boleh membandingkan hasil bagi setiap koloni dengan bilangan koloni dari tahun ke tahun secara sebelah-menyebelah, dengan tetapan balutan 3 untuk lajur:

![grid faset](../../../../../translated_images/ms/facet.491ad90d61c2a7cc.webp)

Cari negeri yang mempunyai bilangan koloni atau hasil yang luar biasa tinggi, dan sahkan sebarang titik yang menarik dengan merujuk jadual. Panel yang kelihatan serupa tidak membuktikan bahawa keadaannya tidak berubah.

## Plot Garis Dwipaksi

Carta garis **dwipaksi** berkongsi satu paksi mendatar tetapi memberikan skala menegak yang berasingan kepada setiap siri. Fungsi R `par()` dan `plot()` membolehkan anda membandingkan jumlah bilangan koloni dengan hasil bagi setiap koloni, yang menggunakan unit berbeza. Baca setiap garis berdasarkan paksi berlabelnya sendiri:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![plot bertindih](../../../../../translated_images/ms/dual-line.fc4665f360a54018.webp)

Paksi berkembar menggunakan skala yang dipilih secara berasingan; persilangan garis tidak menunjukkan nilai yang sama atau hubungan sebab-akibat. Cuba plot berasingan yang dijajarkan secara menegak sebagai alternatif. Imej sejarah di atas mendahului jumlah eksplisit dan faset serakan: tafsirkan kod semasa, tempoh 1998–2012 dan liputan negeri pelapor yang berubah-ubah, bukannya keadaan lebah hari ini.

Teruskan, lebah, teruskan!

🐝❤️

## 🚀 Cabaran

Dalam pelajaran ini, anda telah mempelajari sedikit lagi tentang kegunaan lain plot serakan dan grid garis, termasuk grid faset. Cabar diri anda untuk mencipta grid faset menggunakan set data yang berbeza, mungkin set data yang pernah anda gunakan sebelum pelajaran ini. Perhatikan tempoh masa yang diperlukan untuk menciptanya dan fikirkan dengan teliti tentang jumlah grid yang perlu dilukis menggunakan teknik ini.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ulang Kaji & Pembelajaran Kendiri

Plot garis boleh jadi ringkas atau agak rumit. Luangkan sedikit masa membaca [dokumentasi ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) tentang pelbagai cara untuk membinanya. Cuba tingkatkan carta garis yang anda bina dalam pelajaran ini dengan kaedah lain yang disenaraikan dalam dokumentasi.

## Tugasan

[Selami sarang lebah](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->