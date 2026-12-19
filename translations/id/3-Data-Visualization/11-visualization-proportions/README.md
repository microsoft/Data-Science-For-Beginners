# Memvisualisasikan Proporsi

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Memvisualisasikan Proporsi - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, Anda akan memvisualisasikan **proporsi**: jumlah kategori yang dibagi dengan jumlah seluruh observasi. Dataset jamur Agaricus/Lepiota berisi 8.124 sampel hipotetis dengan 23 kolom. Jumlah baris bukanlah jumlah spesies yang berbeda atau perkiraan kelimpahannya di alam.

Sampel ini digunakan untuk belajar analisis data, bukan untuk menentukan apakah jamur sungguhan aman dimakan. Anda akan membandingkan tiga cara menampilkan bagian dari keseluruhan:

- Diagram lingkaran 🥧
- Diagram donat 🍩
- Diagram wafel 🧇

> 💡 Gunakan contoh Matplotlib dan PyWaffle dalam pelajaran ini untuk menjelajahi dataset jamur. Repositori [Charticulator milik Microsoft](https://github.com/microsoft/charticulator) telah diarsipkan; tutorial historisnya bukan jalur belajar yang wajib atau terus dipelihara.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Kenali jamur Anda 🍄

Jamur sangat menarik. Mari impor dataset untuk mempelajarinya:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Sebuah tabel ditampilkan dengan sejumlah data menarik untuk dianalisis:


| kelas     | bentuk tudung | permukaan tudung | warna tudung | memar | bau    | perlekatan insang | jarak insang | ukuran insang | warna insang | bentuk tangkai | akar tangkai | permukaan tangkai di atas cincin | permukaan tangkai di bawah cincin | warna tangkai di atas cincin | warna tangkai di bawah cincin | jenis selubung | warna selubung | jumlah cincin | jenis cincin | warna cetakan spora | populasi | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Beracun | Cembung    | Halus      | Cokelat     | Memar | Menyengat | Bebas            | Rapat        | Sempit    | Hitam      | Membesar   | Sama      | Halus                   | Halus                   | Putih                  | Putih                  | Parsial   | Putih      | Satu         | Menggantung   | Hitam             | Tersebar  | Perkotaan   |
| Dapat dimakan    | Cembung    | Halus      | Kuning    | Memar | Almond  | Bebas            | Rapat        | Lebar     | Hitam      | Membesar   | Gada       | Halus                   | Halus                   | Putih                  | Putih                  | Parsial   | Putih      | Satu         | Menggantung   | Cokelat             | Banyak   | Rerumputan |
| Dapat dimakan    | Lonceng      | Halus      | Putih     | Memar | Adas manis   | Bebas            | Rapat        | Lebar     | Cokelat      | Membesar   | Gada       | Halus                   | Halus                   | Putih                  | Putih                  | Parsial   | Putih      | Satu         | Menggantung   | Cokelat             | Banyak   | Padang rumput |
| Beracun | Cembung    | Bersisik       | Putih     | Memar | Menyengat | Bebas            | Rapat        | Sempit    | Cokelat      | Membesar   | Sama      | Halus                   | Halus                   | Putih                  | Putih                  | Parsial   | Putih      | Satu         | Menggantung   | Hitam             | Tersebar  | Perkotaan   |

Kolom-kolom menjelaskan kategori menggunakan teks. Untuk membuat grafik proporsi, hitung jumlah baris dalam setiap kategori; Anda tidak perlu menetapkan angka sembarang pada nama kategori. Dalam profil pengajaran pandas 2.3 di kursus ini, kolom teks tersebut menggunakan `object` dtype (tipe data):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Hasilnya adalah:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Versi pandas yang lebih baru mungkin menyimpulkan dtype string khusus, sehingga daftar di atas bisa berbeda. Konversi opsional berikut mengubah kolom teks yang terdeteksi menjadi `category` dtype; langkah-langkah penghitungan dapat digunakan baik dengan kolom teks maupun kolom kategoris.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` adalah ringkasan baru yang dikelompokkan menurut kelas dapat dimakan/dan beracun; baris asli dalam `mushrooms` tetap tersedia. `count()` menghitung entri yang bukan nilai hilang pada setiap kolom. Di sini jumlah tersebut sama karena kolom yang digunakan untuk grafik ini tidak memiliki nilai yang hilang.


| Kelas | Jumlah sampel | Proporsi dari 8.124 sampel |
| --- | ---: | ---: |
| Dapat dimakan | 4,208 | 51.8% |
| Beracun | 3,916 | 48.2% |

Tabel ringkas ini merangkum jumlah yang digunakan di bawah. Kolom sumber `population` berisi label kategori seperti “Tersebar”; `edibleclass['population']` berisi **jumlah entri yang bukan nilai hilang**, bukan populasi jamur yang diukur.

Jika Anda mengikuti urutan yang ditampilkan dalam tabel ini untuk membuat label kategori kelas, Anda dapat membuat diagram lingkaran:

## Diagram lingkaran!

Sebuah **diagram lingkaran** membagi lingkaran menjadi irisan yang sebanding dengan jumlah. Gunakan kategori yang saling eksklusif dan secara bersama-sama mencakup keseluruhan yang dinyatakan. Sertakan tabel jumlah di samping grafik agar pembaca tidak perlu memperkirakan nilai dari sudut irisan.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voila, diagram lingkaran yang menunjukkan proporsi data ini berdasarkan dua kelas jamur tersebut. Urutan label sangat penting, terutama di sini, jadi pastikan untuk memeriksa urutan saat larik label dibuat!

![diagram lingkaran](../../../../translated_images/id/pie1-wb.e201f2fcc3354131.webp)

## Diagram donat!

Diagram yang sedikit lebih menarik secara visual adalah diagram donat, yaitu diagram lingkaran dengan lubang di tengahnya. Mari kita lihat data kita menggunakan metode ini.

Perhatikan berbagai habitat tempat jamur tumbuh:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Di sini, Anda mengelompokkan data berdasarkan habitat. Ada 7 habitat yang tercantum, jadi gunakan semuanya sebagai label diagram donat Anda:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![diagram donat](../../../../translated_images/id/donut-wb.be3c12a22712302b.webp)

Kode ini menambahkan lingkaran putih di atas bagian tengah diagram lingkaran. Ubah `0.40` untuk menyesuaikan radius lubang, bukan proporsi dasarnya. Untuk tujuh kategori, diagram batang horizontal berlabel sering kali lebih mudah dibandingkan daripada irisan.

Diagram donat dapat disesuaikan dengan beberapa cara untuk mengubah label. Secara khusus, label dapat ditonjolkan agar lebih mudah dibaca. Pelajari lebih lanjut di [dokumentasi](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Sekarang setelah Anda mengetahui cara mengelompokkan data lalu menampilkannya sebagai diagram lingkaran atau donat, Anda dapat menjelajahi jenis grafik lainnya. Cobalah diagram wafel, cara lain untuk menjelajahi kuantitas.

## Diagram wafel!

Diagram “wafel” menampilkan proporsi sebagai kisi persegi. Gunakan [PyWaffle](https://pywaffle.readthedocs.io/) dari [lingkungan kursus bersama](../../INSTALLATION.md); siapkan sebelum membuka notebook, bukan dengan memasang paket di dalam sel analisis.

Pilih segmen data untuk dikelompokkan:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Buat diagram wafel dengan membuat label, lalu mengelompokkan data:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Masing-masing dari 1.000 ubin mewakili sekitar 0,1% observasi. Membulatkan kuota tepat ke bawah lalu menetapkan sisa ubin berdasarkan sisa pecahan terbesar membuat jumlah total tepat 1.000; selisih setiap kategori dari proporsi tepatnya kurang dari satu ubin. Label dan warna mengikuti indeks kategori yang sama, sehingga keduanya tidak mungkin berbeda tanpa terdeteksi. Sampel hipotetis ini digunakan untuk analisis, bukan sebagai panduan apakah jamur dapat dimakan.

![diagram wafel](../../../../translated_images/id/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle juga mendukung ikon dari sumber daya Font Awesome yang disertakan; ikon yang tersedia bergantung pada versi terpasang. Jika mencoba ikon, jaga ukurannya tetap konsisten dan cantumkan jumlah atau persentase dalam teks, alih-alih hanya mengandalkan warna.

Anda telah berlatih tiga cara menampilkan bagian dari keseluruhan. Sebelum memilih salah satunya, pastikan kategorinya tidak tumpang tindih dan jumlahnya sama dengan total yang dinyatakan. Sediakan jumlah pasti dan gunakan diagram batang jika perbandingan yang presisi lebih penting daripada tampilan bagian terhadap keseluruhan.

## 🚀 Tantangan

Gunakan Matplotlib untuk membandingkan jumlah kategori yang sama dalam diagram lingkaran dan diagram batang. Pertahankan konsistensi label dan warna kategori, lalu jelaskan grafik mana yang memudahkan perbandingan selisih kecil.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Tinjauan & Belajar Mandiri

Terkadang tidak jelas kapan sebaiknya menggunakan diagram lingkaran, donat, atau wafel. Berikut beberapa artikel untuk dibaca tentang topik ini:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Lakukan riset untuk menemukan informasi lebih lanjut tentang keputusan yang sulit ini.

## Tugas

[Cobalah di Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->