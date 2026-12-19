# Memvisualisasikan Kuantiti

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Memvisualisasikan Kuantiti - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, anda akan menggunakan Python untuk membandingkan ukuran dan mengira kategori dalam set data spesies burung Minnesota. Setiap satu daripada 443 baris menerangkan satu spesies, bukannya seekor burung individu atau tinjauan populasi. Anda juga akan menyiasat ukuran yang mencurigakan dan bukannya menganggap set data yang telah disediakan bebas daripada ralat.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Perhatikan rentang sayap menggunakan Matplotlib

Salah satu pustaka yang sangat baik untuk menghasilkan pelbagai jenis plot dan carta, daripada yang ringkas hingga yang canggih, ialah [Matplotlib](https://matplotlib.org/stable/index.html). Secara umum, proses memplot data menggunakan pustaka ini merangkumi mengenal pasti bahagian bingkai data yang ingin disasarkan, melakukan sebarang transformasi yang diperlukan pada data tersebut, menetapkan nilai paksi x dan y, menentukan jenis plot yang hendak dipaparkan, kemudian memaparkan plot itu. Matplotlib menawarkan pelbagai visualisasi, tetapi dalam pelajaran ini, mari tumpukan perhatian pada visualisasi yang paling sesuai untuk menggambarkan kuantiti: carta garis, plot serakan dan plot bar.

> ✅ Gunakan carta yang paling sesuai dengan struktur data anda dan cerita yang ingin anda sampaikan. 
>
> - Untuk menganalisis trend dari semasa ke semasa: garis
> - Untuk membandingkan nilai kategori: bar atau lajur
> - Untuk menunjukkan hubungan bahagian dengan keseluruhan: pai
> - Untuk menunjukkan taburan berangka: histogram atau plot kotak
> - Untuk menunjukkan hubungan antara dua ukuran: plot serakan

Jika anda mempunyai set data dan perlu mengetahui jumlah sesuatu item yang terkandung di dalamnya, salah satu tugas pertama yang perlu dilakukan ialah memeriksa nilainya. 

✅ Terdapat helaian rujukan ringkas Matplotlib yang sangat baik [di sini](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Bina plot garis untuk nilai rentang sayap burung

Buka `notebook.ipynb` fail di dalam direktori akar folder pelajaran ini dan tambahkan sel.

> Nota: data disimpan di direktori akar repositori ini dalam folder `/data` folder.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Data ini merupakan gabungan teks dan nombor:


|      | Nama                         | NamaSaintifik         | Kategori              | Order        | Famili   | Genus       | StatusPemuliharaan | PanjangMinimum | PanjangMaksimum | JisimBadanMinimum | JisimBadanMaksimum | RentangSayapMinimum | RentangSayapMaksimum |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Itik siulan berperut hitam | Dendrocygna autumnalis | Itik/Angsa/Unggas air | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Itik siulan fulvus       | Dendrocygna bicolor    | Itik/Angsa/Unggas air | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Angsa salji                   | Anser caerulescens     | Itik/Angsa/Unggas air | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Angsa Ross                 | Anser rossii           | Itik/Angsa/Unggas air | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Angsa dahi putih besar  | Anser albifrons        | Itik/Angsa/Unggas air | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Mari plotkan nilai rentang sayap maksimum. Garis pertama ini menghubungkan baris mengikut susunan dalam set data, bukannya mengikut masa: segmen penghubung ini hanyalah demonstrasi pemplotan, bukan bukti trend. Panjang dan rentang sayap dianggap dalam sentimeter (cm), manakala jisim badan dalam gram (g), dengan nilai yang mencurigakan disiasat di bawah.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Rentang Sayap Maksimum](../../../../translated_images/ms/max-wingspan-02.e79fd847b2640b89.webp)

Apakah yang anda perhatikan serta-merta? Nampaknya terdapat sekurang-kurangnya satu nilai terpencil — rentang sayap itu sungguh besar! Rentang sayap sepanjang 2300 sentimeter bersamaan 23 meter — adakah Pterodactyl berkeliaran di Minnesota? Mari kita siasat.

Anda boleh mengisih ukuran dalam Excel untuk mencari nilai luar biasa ini. Di sini, teruskan penyiasatan dengan melihat plot; jangan betulkannya tanpa menyemak sumber dan unit.

Tambahkan label pada paksi x untuk menunjukkan jenis burung yang dimaksudkan:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![rentang sayap dengan label](../../../../translated_images/ms/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Walaupun label diputar sebanyak 45 darjah, jumlahnya terlalu banyak untuk dibaca. Mari cuba strategi lain: labelkan hanya nilai terpencil itu dan letakkan label dalam carta. Anda boleh menggunakan carta serakan untuk menyediakan lebih banyak ruang bagi label:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Apakah yang berlaku di sini? Anda menggunakan `tick_params` untuk menyembunyikan label di bahagian bawah, kemudian mencipta gelung untuk set data burung anda. Dengan memplot carta menggunakan titik biru bulat yang kecil melalui `bo`, anda menyemak sama ada terdapat burung dengan rentang sayap maksimum melebihi 500 dan memaparkan labelnya di sebelah titik jika ada. Anda mengalih sedikit label pada paksi y (`y * (1 - 0.05)`) dan menggunakan nama burung sebagai label.

Apakah yang anda temui?

![nilai terpencil](../../../../translated_images/ms/labeled-wingspan-02.6110e2d2401cd523.webp)

## Tapis data anda

Helang botak dan falcon prairie mempunyai rekod rentang sayap yang luar biasa besar. Nilai **terpencil** ialah nilai yang jauh berbeza daripada kebanyakan nilai lain; ia mungkin menunjukkan ketidakpadanan unit, ralat catatan atau pemerhatian sebenar. Carta sahaja tidak dapat memberitahu kita yang mana satu. Sebagai perbandingan, lukiskan plot yang mengetepikan sementara dua spesies ini:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Plot ini mengetepikan sementara dua rentang sayap yang mencurigakan; ia tidak mengubah `birds`. Sahkan unit dengan sumber sebelum membetulkan ukuran. Kekalkan semua burung untuk pengiraan bilangan dan panjang, yang tidak bergantung pada rentang sayap ini.

![plot serakan rentang sayap](../../../../translated_images/ms/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Setelah rentang sayap yang selebihnya lebih mudah dibandingkan, kembali kepada set data lengkap untuk soalan lain.

Walaupun plot garis dan plot serakan boleh memaparkan maklumat tentang nilai data dan taburannya, kita mahu meneliti nilai yang wujud dalam set data ini. Anda boleh menghasilkan visualisasi untuk menjawab soalan berikut tentang kuantiti:

> - Berapa banyak spesies yang disenaraikan bagi setiap kategori burung?
> - Berapa banyak spesies yang disenaraikan bagi setiap status pemuliharaan yang direkodkan?
> - Berapa banyak spesies yang disenaraikan bagi setiap genus atau order (kumpulan pengelasan biologi)?

## Terokai carta bar

Carta bar berguna apabila anda perlu menunjukkan pengelompokan data. Mari terokai kategori burung dalam set data ini untuk melihat kategori yang paling lazim dari segi bilangan.

Dalam fail buku nota, cipta carta bar asas.

✅ Gunakan semua 443 rekod spesies untuk mengira kategori. Rentang sayap yang mencurigakan tidak membatalkan kategori sesuatu spesies.

Pilih kuantiti dengan satu unit yang jelas. Kira spesies dalam setiap kategori dan bukannya menyusun panjang dan jisim, yang tidak boleh dijumlahkan secara bermakna:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Banyak nama kategori memenuhi paksi mendatar. Jadikan bar melintang supaya label lebih mudah dibaca tanpa mengubah bilangannya.

✅ Perhatikan bahawa anda menggunakan Pandas untuk mengurus data, kemudian membiarkan Matplotlib menghasilkan carta.

Memandangkan terdapat banyak kategori, letakkan labelnya pada paksi menegak dan gunakan bar mendatar:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategori dan panjang](../../../../translated_images/ms/category-counts-02.0b9a0a4de42275ae.webp)

Kategori Itik/Angsa/Kategori Unggas air mempunyai spesies tersenarai paling banyak: 45. Ini tidak bermakna kategori itu merangkumi paling banyak burung individu di Minnesota; set data ini tidak mengukur kelimpahan. Sertakan bilangan kategori dalam jadual di samping carta supaya pembaca boleh mendapatkan nilai tepat tanpa bergantung pada imej.

✅ Cuba kiraan lain menggunakan set data ini. Ada apa-apa yang mengejutkan anda?

## Membandingkan data

Anda boleh mencuba perbandingan berlainan bagi data berkumpulan dengan mencipta paksi baharu. Cuba bandingkan MaxLength burung berdasarkan kategorinya:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![membandingkan data](../../../../translated_images/ms/category-length-02.7304bf519375c980.webp)

Bandingkan nilai dengan jangkaan anda tentang burung ini, tetapi semak jadual sebelum menerima hasilnya. Carta yang kelihatan munasabah bukan bukti bahawa ukuran asasnya betul.

Anda boleh menghasilkan visualisasi carta bar yang lebih menarik dengan menindihkan data. Mari tindihkan Panjang Minimum dan Panjang Maksimum bagi kategori burung tertentu:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Setiap kategori mempunyai satu bar untuk nilai maksimum terpanjang dan satu lagi untuk nilai minimum terpendek. Nilai ekstrem ini mungkin berasal daripada spesies yang berlainan, jadi jurangnya bukan julat pertumbuhan seekor burung. Imej terdahulu menunjukkan versi lama; gunakan pengagregatan dan petunjuk yang dinyatakan dengan jelas dalam kod semasa.

![nilai bertindih](../../../../translated_images/ms/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Cabaran

Set data burung ini menawarkan banyak maklumat tentang pelbagai jenis burung dalam ekosistem tertentu. Cari di internet untuk melihat sama ada anda dapat menemukan set data lain yang berkaitan dengan burung. Berlatihlah membina carta dan graf berdasarkan burung ini untuk menemui fakta yang tidak anda sedari sebelum ini.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ulang Kaji & Pembelajaran Kendiri

Pelajaran pertama ini telah memberikan anda sedikit maklumat tentang cara menggunakan Matplotlib untuk memvisualisasikan kuantiti. Buat kajian tentang cara lain untuk menggunakan set data bagi tujuan visualisasi. [Plotly](https://github.com/plotly/plotly.py) ialah salah satu yang tidak akan kita kupas dalam pelajaran ini, jadi lihatlah perkara yang boleh ditawarkannya.

## Tugasan

[Garis, Plot Serakan dan Bar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->