# Memvisualisasikan Kuantitas

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Memvisualisasikan Kuantitas - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, Anda akan menggunakan Python untuk membandingkan pengukuran dan menghitung kategori dalam dataset spesies burung Minnesota. Setiap dari 443 baris menjelaskan satu spesies, bukan seekor burung atau survei populasi. Anda juga akan menyelidiki pengukuran yang mencurigakan alih-alih berasumsi bahwa dataset yang telah disiapkan bebas dari kesalahan.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Amati rentang sayap dengan Matplotlib

Salah satu pustaka yang sangat baik untuk membuat berbagai jenis plot dan bagan, baik yang sederhana maupun yang canggih, adalah [Matplotlib](https://matplotlib.org/stable/index.html). Secara umum, proses memplot data dengan menggunakan pustaka ini mencakup menentukan bagian dataframe yang ingin Anda gunakan, melakukan transformasi yang diperlukan terhadap data tersebut, menentukan nilai sumbu x dan y, memilih jenis plot yang akan ditampilkan, lalu menampilkan plot tersebut. Matplotlib menawarkan beragam visualisasi, tetapi dalam pelajaran ini, mari berfokus pada jenis yang paling sesuai untuk memvisualisasikan kuantitas: grafik garis, plot sebar, dan diagram batang.

> ✅ Gunakan bagan terbaik yang sesuai dengan struktur data dan cerita yang ingin Anda sampaikan. 
>
> - Untuk menganalisis tren dari waktu ke waktu: garis
> - Untuk membandingkan nilai kategori: batang atau kolom
> - Untuk menunjukkan hubungan bagian dengan keseluruhan: pai
> - Untuk menunjukkan distribusi numerik: histogram atau plot kotak
> - Untuk menunjukkan hubungan antara dua pengukuran: plot sebar

Jika Anda memiliki dataset dan perlu mengetahui berapa banyak suatu item tertentu yang tercakup di dalamnya, salah satu hal pertama yang perlu dilakukan adalah memeriksa nilainya. 

✅ Ada banyak "contekan" Matplotlib yang sangat bagus [di sini](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Buat plot garis nilai rentang sayap burung

Buka `notebook.ipynb` file di root folder pelajaran ini dan tambahkan sebuah sel.

> Catatan: data disimpan di root repositori ini, dalam folder `/data` folder tersebut.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Data ini merupakan campuran teks dan angka:


|      | Nama                         | NamaIlmiah         | Kategori              | Ordo        | Famili   | Genus       | StatusKonservasi | PanjangMinimum | PanjangMaksimum | MassaTubuhMinimum | MassaTubuhMaksimum | RentangSayapMinimum | RentangSayapMaksimum |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Bebek bersiul perut hitam | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Bebek bersiul fulvus       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Angsa salju                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Angsa Ross                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Angsa dahi putih besar  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Mari plot nilai rentang sayap maksimum. Garis pertama ini menghubungkan baris sesuai urutannya dalam dataset, bukan urutan waktu: segmen penghubung hanya demonstrasi pembuatan plot, bukan bukti adanya tren. Panjang dan rentang sayap dianggap dalam sentimeter (cm), dan massa tubuh dalam gram (g), sedangkan nilai yang mencurigakan akan diselidiki di bawah.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Rentang Sayap Maksimum](../../../../translated_images/id/max-wingspan-02.e79fd847b2640b89.webp)

Apa yang langsung Anda perhatikan? Tampaknya setidaknya ada satu pencilan—rentang sayap yang cukup besar! Rentang sayap sepanjang 2300 sentimeter sama dengan 23 meter—apakah ada Pterodactylus yang berkeliaran di Minnesota? Mari kita selidiki.

Anda dapat mengurutkan pengukuran di Excel untuk menemukan nilai-nilai yang tidak biasa ini. Di sini, lanjutkan penyelidikan langsung pada plot; jangan mengoreksinya tanpa memeriksa sumber dan satuannya.

Tambahkan label pada sumbu x untuk menunjukkan jenis burung yang dimaksud:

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

![rentang sayap dengan label](../../../../translated_images/id/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Bahkan dengan rotasi label diatur ke 45 derajat, jumlahnya terlalu banyak untuk dibaca. Mari coba strategi lain: beri label hanya pada pencilan dan letakkan label di dalam bagan. Anda dapat menggunakan bagan sebar agar tersedia lebih banyak ruang untuk label:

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

Apa yang terjadi di sini? Anda menggunakan `tick_params` untuk menyembunyikan label di bagian bawah, lalu membuat perulangan pada dataset burung Anda. Saat memplot bagan dengan titik biru kecil berbentuk bulat menggunakan `bo`, Anda memeriksa apakah ada burung dengan rentang sayap maksimum di atas 500 dan, jika ada, menampilkan labelnya di samping titik tersebut. Anda sedikit menggeser label pada sumbu y (`y * (1 - 0.05)`) dan menggunakan nama burung sebagai label.

Apa yang Anda temukan?

![pencilan](../../../../translated_images/id/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filter data Anda

Elang botak dan alap-alap Prairie memiliki catatan rentang sayap yang sangat besar. Sebuah **pencilan** adalah nilai yang jauh berbeda dari kebanyakan nilai lainnya; ini mungkin mencerminkan ketidakcocokan satuan, kesalahan pencatatan, atau pengamatan yang benar-benar terjadi. Bagan saja tidak dapat memberi tahu kita mana yang benar. Sebagai perbandingan, buat plot yang untuk sementara tidak menyertakan kedua spesies ini:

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

Plot ini untuk sementara mengecualikan dua rentang sayap yang mencurigakan; plot ini tidak mengubah `birds`. Verifikasikan satuan terhadap sumber sebelum mengoreksi pengukuran. Sertakan semua burung dalam penghitungan dan pengukuran panjang, yang tidak bergantung pada rentang sayap ini.

![plot sebar rentang sayap](../../../../translated_images/id/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Setelah rentang sayap lainnya lebih mudah dibandingkan, kembali ke dataset lengkap untuk menjawab pertanyaan lain.

Meskipun plot garis dan plot sebar dapat menampilkan informasi tentang nilai dan distribusi data, kita ingin memikirkan nilai-nilai yang terkandung dalam dataset ini. Anda dapat membuat visualisasi untuk menjawab pertanyaan kuantitas berikut:

> - Berapa banyak spesies yang tercatat dalam setiap kategori burung?
> - Berapa banyak spesies yang tercatat memiliki setiap status konservasi?
> - Berapa banyak spesies yang tercatat dalam setiap genus atau ordo (kelompok klasifikasi biologis)?

## Jelajahi diagram batang

Diagram batang praktis digunakan saat Anda perlu menunjukkan pengelompokan data. Mari jelajahi kategori burung yang ada dalam dataset ini untuk melihat kategori yang paling umum berdasarkan jumlahnya.

Buat diagram batang dasar di file notebook.

✅ Gunakan semua 443 catatan spesies untuk menghitung kategori. Rentang sayap yang mencurigakan tidak membuat kategori spesies menjadi tidak valid.

Pilih kuantitas dengan satuan yang jelas. Hitung jumlah spesies dalam setiap kategori, bukan menumpuk panjang dan massa yang tidak dapat dijumlahkan secara bermakna:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Banyaknya nama kategori membuat sumbu horizontal penuh sesak. Ubah batang menjadi horizontal agar label lebih mudah dibaca tanpa mengubah jumlahnya.

✅ Perhatikan bahwa Anda menggunakan Pandas untuk mengelola data, lalu Matplotlib untuk membuat bagannya.

Karena kategorinya banyak, letakkan label pada sumbu vertikal dan gunakan batang horizontal:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategori dan panjang](../../../../translated_images/id/category-counts-02.0b9a0a4de42275ae.webp)

Kategori Ducks/Geese/Kategori Waterfowl memiliki spesies tercatat terbanyak: 45. Ini tidak berarti bahwa kategori tersebut mencakup burung individu terbanyak di Minnesota; dataset ini tidak mengukur kelimpahan. Sertakan jumlah kategori dalam tabel di samping bagan agar pembaca dapat melihat nilai yang tepat tanpa mengandalkan gambar.

✅ Coba hitung hal lain dalam dataset ini. Apakah ada yang mengejutkan Anda?

## Membandingkan data

Anda dapat mencoba berbagai perbandingan data yang dikelompokkan dengan membuat sumbu baru. Cobalah membandingkan MaxLength burung berdasarkan kategorinya:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![membandingkan data](../../../../translated_images/id/category-length-02.7304bf519375c980.webp)

Bandingkan nilainya dengan perkiraan Anda tentang burung-burung ini, tetapi periksa tabel sebelum menerima hasilnya. Bagan yang tampak masuk akal bukanlah bukti bahwa pengukuran yang mendasarinya benar.

Anda dapat membuat visualisasi diagram batang yang lebih menarik dengan menumpangkan data. Mari tumpangkan Panjang Minimum dan Maksimum untuk kategori burung tertentu:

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

Setiap kategori memiliki satu batang untuk nilai maksimum terpanjang dan satu batang lagi untuk nilai minimum terpendek. Nilai ekstrem ini mungkin berasal dari spesies yang berbeda, jadi selisihnya bukan rentang pertumbuhan seekor burung. Gambar historis menunjukkan versi sebelumnya; gunakan agregasi dan legenda yang dinyatakan secara eksplisit dalam kode saat ini.

![nilai yang ditumpangkan](../../../../translated_images/id/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Tantangan

Dataset burung ini menawarkan banyak informasi tentang berbagai jenis burung dalam ekosistem tertentu. Jelajahi internet dan cari dataset lain yang berfokus pada burung. Berlatihlah membuat bagan dan grafik tentang burung-burung tersebut untuk menemukan fakta yang belum Anda ketahui.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Tinjauan & Belajar Mandiri

Pelajaran pertama ini telah memberi Anda beberapa informasi tentang cara menggunakan Matplotlib untuk memvisualisasikan kuantitas. Cari tahu cara lain untuk menggunakan dataset dalam visualisasi. [Plotly](https://github.com/plotly/plotly.py) adalah salah satu pustaka yang tidak akan kita bahas dalam pelajaran ini, jadi lihatlah apa yang dapat ditawarkannya.

## Tugas

[Garis, Plot Sebar, dan Batang](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->