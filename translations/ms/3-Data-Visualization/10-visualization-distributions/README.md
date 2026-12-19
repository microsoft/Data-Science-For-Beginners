# Memvisualisasikan Taburan

|![ Lakaran nota oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Memvisualisasikan Taburan - _Lakaran nota oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran sebelumnya, anda menyiasat nilai rentang sayap yang mencurigakan dan membandingkan kategori burung berdasarkan panjang. Di sini, anda akan meneroka taburan ukuran bagi spesies yang disenaraikan. Nilai yang mencurigakan wajar disiasat; nilai terpencil tidak semestinya satu kesilapan.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Terokai set data burung

Satu lagi cara untuk mendalami data adalah dengan melihat taburannya, atau cara data disusun sepanjang paksi. Contohnya, mungkin anda ingin mengetahui taburan umum rentang sayap maksimum atau jisim badan maksimum burung di Minnesota dalam set data ini. 

Mari kita temui beberapa fakta tentang taburan data dalam set data ini. Dalam fail _notebook.ipynb_ di direktori akar folder pelajaran ini, import Pandas, Matplotlib dan data anda:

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


Secara umum, anda boleh melihat dengan pantas cara data diagihkan menggunakan plot serakan seperti yang kita lakukan dalam pelajaran sebelumnya:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![panjang maksimum mengikut order](../../../../translated_images/ms/scatter-wb.9d98b0ed7f0388af.webp)

Setiap titik mewakili panjang maksimum satu spesies dalam sentimeter, dikelompokkan mengikut order biologi. Untuk melihat bilangan spesies dalam setiap julat ukuran, gunakan histogram.

## Menggunakan histogram

Sebuah **histogram** membahagikan nilai berangka kepada selang yang dipanggil **bin**, kemudian mengira pemerhatian dalam setiap selang. Tidak seperti carta bar bagi kategori bernama, paksi mengufuknya menggunakan skala berangka. Di sini, `kind='hist'` melukis histogram jisim badan maksimum; setiap baris mengira satu spesies, bukannya seekor burung.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![taburan merangkumi seluruh set data](../../../../translated_images/ms/dist1-wb.0d0cac82e2974fbb.webp)

Kebanyakan spesies yang disenaraikan mempunyai jisim badan maksimum kurang daripada 2,000 g. Cuba gunakan 30 bin dan bukannya 10 untuk melihat perincian yang lebih halus. Pilihan bin mengubah paparan, bukan pemerhatian asas:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![taburan merangkumi seluruh set data dengan parameter bin yang lebih besar](../../../../translated_images/ms/dist2-wb.2c0a7a3499b2fbf5.webp)

Taburan penuh **condong ke kanan**: kebanyakan pemerhatian berada pada hujung rendah, dengan ekor panjang menuju jisim yang lebih besar. Untuk mengkaji spesies yang lebih kecil, pilih subset—tetapi huraikan penapis dengan jelas kerana carta baharu itu tidak lagi mewakili semua spesies.

Pilih spesies yang jisim badan maksimumnya lebih besar daripada 1 g dan kurang daripada 60 g, kemudian gunakan 40 bin:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histogram yang ditapis](../../../../translated_images/ms/dist3-wb.64b88db7f9780200.webp)

✅ Untuk kembali kepada taburan penuh, plot `birds['MaxBodyMass']` dan bukannya `filteredBirds['MaxBodyMass']`. Memilih lajur dan menapis baris ialah operasi yang berbeza.

Histogram juga menawarkan beberapa penambahbaikan warna dan pelabelan yang menarik untuk dicuba:

Histogram **2D** membahagikan dua paksi berangka kepada bin segi empat tepat. Warna setiap segi empat tepat menunjukkan bilangan pemerhatian dalam pasangan julat tersebut. Bandingkan jisim badan maksimum dalam gram dengan panjang maksimum dalam sentimeter:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Bar warna menunjukkan bilangan spesies, bukan kekuatan korelasi. Periksa tempat pemerhatian berkumpul, kemudian semak sama ada hubungan yang kelihatan itu kekal apabila pilihan bin diubah.

![Plot 2D](../../../../translated_images/ms/2D-wb.ae22fdd33936507a.webp)

Histogram biasanya berfungsi dengan baik untuk data berangka. Bagaimana pula jika anda perlu melihat taburan berdasarkan data teks? 

## Terokai taburan dalam set data menggunakan data teks 

Set data ini turut mengandungi maklumat berguna tentang kategori burung, genus, spesies dan familinya, serta status pemuliharaannya. Mari kita teliti maklumat pemuliharaan ini. Bagaimanakah taburan burung mengikut status pemuliharaannya?

> ✅ Dalam set data ini, beberapa akronim digunakan untuk menerangkan status pemuliharaan. Akronim ini berasal daripada [Kategori Senarai Merah IUCN](https://www.iucnredlist.org/), sebuah organisasi yang merekodkan status spesies.
> 
> - CR: Terancam Genting
> - EN: Terancam
> - EX: Pupus
> - LC: Kurang Membimbangkan
> - NT: Hampir Terancam
> - VU: Rentan

Kumpulkan rentang sayap minimum berangka mengikut status pemuliharaan. Gunakan sempadan bin yang sama bagi setiap kumpulan supaya bilangannya boleh dibandingkan. Di sini, kita **menindankan** bilangan: jumlah ketinggian mengira semua spesies dalam bin itu. Sebaliknya, **tindihan**, melukis bar lutsinar di atas satu sama lain tanpa menjumlahkan ketinggiannya. Paksi y menunjukkan bilangan, bukannya rentang sayap atau jisim.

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

![gabungan rentang sayap dan status pemuliharaan](../../../../translated_images/ms/histogram-conservation-wb.3c40450eb072c14d.webp)

Sampel yang ditapis mengandungi 179 spesies LC, 10 NT, 3 VU dan 1 EN; EX dan CR tiada pemerhatian. Oleh itu, bilangan mentah kebanyakannya mencerminkan kumpulan LC, bukannya bukti bahawa rentang sayap meramalkan status pemuliharaan. Bandingkan perkadaran atau gunakan penapis lain sebelum membuat kesimpulan. Ilustrasi lama di atas mendahului versi bertindan dengan bin yang sama; carta semasa anda sepatutnya mempunyai label dan bilangan yang ditetapkan dalam kod.

## Plot ketumpatan

Anggaran ketumpatan **kernel (KDE)** melukis anggaran licin bagi taburan berangka. Paksi menegaknya menunjukkan ketumpatan kebarangkalian, bukannya bilangan: luas di bawah lengkung ternormal ialah 1. Ini tidak berkaitan dengan kepadatan populasi burung, yang memerlukan bilangan burung individu bagi setiap unit luas.

Untuk menggunakan plot ketumpatan, biasakan diri dengan pustaka pemplotan baharu, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Muatkan Seaborn, kemudian cuba plot ketumpatan asas:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Plot ketumpatan](../../../../translated_images/ms/density1.8801043bd4af2567.webp)

Lengkung ini merumuskan nilai rentang sayap minimum yang sama seperti histogram, tetapi ketinggiannya tidak boleh dibandingkan secara langsung dengan bar bilangan. Seperti yang [diterangkan dalam dokumentasi Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , pelicinan boleh menyembunyikan struktur atau melangkaui sempadan yang sah. Pemerhatian luar biasa ialah sebab untuk menyiasat data, bukannya alasan untuk membuangnya secara automatik.

Sekarang anggarkan taburan jisim badan maksimum. Anggaran ini mendapatkan ketumpatan daripada pemerhatian asal; ia tidak melicinkan ketinggian histogram sedia ada:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![garis jisim badan yang licin](../../../../translated_images/ms/density2.8e7647257060ff54.webp)

Lebar **jalur** mengawal pelicinan. Nilai yang lebih kecil `bw_adjust` menunjukkan lebih banyak variasi setempat; nilai yang lebih besar menghasilkan lebih banyak pelicinan. Tiada satu pun tetapan yang semestinya lebih tepat:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![garis jisim badan yang kurang licin](../../../../translated_images/ms/density3.84ae27da82f31e6b.webp)

✅ Baca tentang parameter yang tersedia untuk jenis plot ini dan cubalah!

Bandingkan taburan jisim badan mengikut order biologi. Dengan `common_norm=False`, luas lengkung setiap kumpulan ialah 1, jadi anda membandingkan bentuk, bukannya saiz kumpulan. Sertakan jadual bilangan di sisi plot untuk menunjukkan jumlah data yang menyokong setiap lengkung:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![jisim badan mengikut order](../../../../translated_images/ms/density4.e9d6c033f15c500f.webp)

Anda juga boleh membandingkan dua pemboleh ubah. Anggaran ketumpatan kernel (KDE) memerlukan pemerhatian yang berubah-ubah dalam jumlah yang mencukupi. Kekalkan semua spesies sebagai titik, tetapi anggarkan ketumpatan hanya bagi kumpulan yang mempunyai sekurang-kurangnya lima pemerhatian dan kovarians bukan singular (variasi dalam kedua-dua arah). Perlindungan pengajaran ini bukan jaminan kebolehpercayaan statistik.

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

![beberapa ketumpatan, bertindih](../../../../translated_images/ms/multi.56548caa9eae8d0f.webp)

Tiga pemerhatian Rentan dan satu pemerhatian Terancam kekal kelihatan sebagai titik, bukan kontur ketumpatan yang tidak boleh dipercayai. Siasat sama ada sampel yang lebih besar dapat menyokong pengelompokan yang kelihatan itu sebelum membuat tafsiran.

## 🚀 Cabaran

Cari contoh penggunaan histogram dalam bidang lain. Ukuran apakah yang diplot, apakah yang dikira oleh setiap bin, dan bagaimanakah lebar bin mempengaruhi ceritanya? Carta yang lebih rumit tidak semestinya lebih berguna.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ulang Kaji & Pembelajaran Kendiri

Dalam pelajaran ini, anda menggunakan Matplotlib dan mula menggunakan Seaborn untuk menghasilkan carta yang lebih canggih. Buat kajian tentang `kdeplot` dalam Seaborn, iaitu “lengkung ketumpatan kebarangkalian berterusan dalam satu atau lebih dimensi”. Baca [dokumentasi](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) untuk memahami cara ia berfungsi.

## Tugasan

[Gunakan kemahiran anda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->