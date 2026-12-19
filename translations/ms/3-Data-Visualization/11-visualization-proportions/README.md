# Memvisualisasikan Perkadaran

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Memvisualisasikan Perkadaran - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Dalam pelajaran ini, anda akan memvisualisasikan **perkiraan**: bilangan kategori dibahagikan dengan jumlah bilangan pemerhatian. Set data cendawan Agaricus/Lepiota mengandungi 8,124 sampel hipotesis dengan 23 lajur. Bilangan baris bukanlah kiraan spesies berbeza atau anggaran kelimpahannya di alam semula jadi.

Sampel ini bertujuan untuk pembelajaran analisis data, bukannya untuk menentukan sama ada cendawan sebenar selamat dimakan. Anda akan membandingkan tiga cara untuk memaparkan bahagian daripada keseluruhan:

- Carta pai 🥧
- Carta donat 🍩
- Carta wafel 🧇

> 💡 Gunakan contoh Matplotlib dan PyWaffle dalam pelajaran ini untuk meneroka set data cendawan. Repositori [Charticulator](https://github.com/microsoft/charticulator) Microsoft telah diarkibkan; tutorial lamanya bukan laluan pembelajaran yang diwajibkan atau diselenggarakan.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Kenali cendawan anda 🍄

Cendawan sangat menarik. Mari import set data untuk mengkajinya:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Satu jadual dicetak dengan beberapa data yang hebat untuk dianalisis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Beracun | Cembung    | Licin      | Perang     | Berbintik | Pedas | Bebas            | Rapat        | Sempit    | Hitam      | Membesar   | Sama      | Licin                   | Licin                   | Putih                  | Putih                  | Separa   | Putih      | Satu         | Tergantung   | Hitam             | Bertaburan  | Bandar   |
| Boleh dimakan    | Cembung    | Licin      | Kuning    | Berbintik | Badam  | Bebas            | Rapat        | Lebar     | Hitam      | Membesar   | Gada       | Licin                   | Licin                   | Putih                  | Putih                  | Separa   | Putih      | Satu         | Tergantung   | Perang             | Banyak   | Rumput |
| Boleh dimakan    | Loceng      | Licin      | Putih     | Berbintik | Bunga lawang   | Bebas            | Rapat        | Lebar     | Perang      | Membesar   | Gada       | Licin                   | Licin                   | Putih                  | Putih                  | Separa   | Putih      | Satu         | Tergantung   | Perang             | Banyak   | Padang rumput |
| Beracun | Cembung    | Bersisik       | Putih     | Berbintik | Pedas | Bebas            | Rapat        | Sempit    | Perang      | Membesar   | Sama      | Licin                   | Licin                   | Putih                  | Putih                  | Separa   | Putih      | Satu         | Tergantung   | Hitam             | Bertaburan  | Bandar   |

Lajur menerangkan kategori menggunakan teks. Untuk memplot perkadaran, kira baris dalam setiap kategori; anda tidak perlu memberikan nombor sewenang-wenangnya kepada nama kategori. Dalam profil pengajaran pandas 2.3 kursus ini, lajur teks ini menggunakan `object` dtype (jenis data):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Outputnya ialah:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Versi pandas yang lebih baharu mungkin membuat inferens tentang dtype rentetan khusus sebagai gantinya, jadi senarai di atas mungkin berbeza. Penukaran pilihan berikut menukar lajur teks yang dikesan kepada `category` dtype pandas; langkah pengiraan berfungsi dengan lajur teks atau kategori.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ialah ringkasan baharu yang dikumpulkan mengikut kelas boleh dimakan/atau beracun; baris asal dalam `mushrooms` kekal tersedia. `count()` mengira entri bukan nilai hilang dalam setiap lajur. Dalam kes ini, kiraan tersebut sepadan kerana lajur yang digunakan untuk carta ini tidak mempunyai nilai hilang.


| Kelas | Bilangan sampel | Peratus daripada 8,124 sampel |
| --- | ---: | ---: |
| Boleh dimakan | 4,208 | 51.8% |
| Beracun | 3,916 | 48.2% |

Jadual ringkas ini merumuskan kiraan yang digunakan di bawah. Lajur sumber `population` mengandungi label kategori seperti “Bertaburan”; `edibleclass['population']` mengandungi **kiraan entri bukan nilai hilang**, bukannya populasi cendawan yang diukur.

Jika anda mengikuti susunan yang ditunjukkan dalam jadual ini untuk menghasilkan label kategori kelas, anda boleh membina carta pai:

## Pai!

Carta **carta pai** membahagikan bulatan kepada hirisan yang berkadaran dengan kiraan. Gunakan kategori yang saling eksklusif dan bersama-sama membentuk keseluruhan yang dinyatakan. Sediakan jadual kiraan di sebelah carta supaya pembaca tidak perlu menganggarkan nilai daripada sudut hirisan.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, carta pai yang menunjukkan perkadaran data ini mengikut dua kelas cendawan tersebut. Sangat penting untuk mendapatkan susunan label yang betul, terutamanya di sini, jadi pastikan anda menyemak susunan pembinaan tatasusunan label!

![carta pai](../../../../translated_images/ms/pie1-wb.e201f2fcc3354131.webp)

## Donat!

Carta pai yang agak lebih menarik secara visual ialah carta donat, iaitu carta pai yang mempunyai lubang di tengah. Mari lihat data kita menggunakan kaedah ini.

Lihat pelbagai habitat tempat cendawan tumbuh:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Di sini, anda mengumpulkan data mengikut habitat. Terdapat 7 habitat yang disenaraikan, jadi gunakan habitat tersebut sebagai label untuk carta donat anda:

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

![carta donat](../../../../translated_images/ms/donut-wb.be3c12a22712302b.webp)

Kod ini menambahkan bulatan putih di atas bahagian tengah pai. Ubah `0.40` untuk melaraskan jejari lubang, bukan perkadaran asas. Bagi tujuh kategori, carta bar mendatar berlabel selalunya lebih mudah digunakan untuk membuat perbandingan berbanding hirisan.

Carta donat boleh diubah suai dalam beberapa cara untuk menukar label. Label khususnya boleh diserlahkan agar lebih mudah dibaca. Ketahui lebih lanjut dalam [dokumentasi](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Kini setelah anda tahu cara mengumpulkan data dan memaparkannya sebagai carta pai atau donat, anda boleh meneroka jenis carta yang lain. Cuba carta wafel, iaitu cara lain untuk meneroka kuantiti.

## Wafel!

Carta 'wafel' memaparkan perkadaran sebagai grid petak. Gunakan [PyWaffle](https://pywaffle.readthedocs.io/) daripada [persekitaran kursus yang dikongsi](../../INSTALLATION.md); sediakannya sebelum membuka buku nota dan bukannya memasang pakej di dalam sel analisis.

Pilih segmen data anda untuk dikumpulkan:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Cipta carta wafel dengan menghasilkan label dan kemudian mengumpulkan data anda:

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

Setiap daripada 1,000 jubin mewakili kira-kira 0.1% pemerhatian. Membundarkan kuota tepat ke bawah dan memperuntukkan jubin yang tinggal kepada baki pecahan terbesar memastikan jumlahnya tepat 1,000; setiap kategori berbeza daripada perkadaran tepatnya kurang daripada satu jubin. Label dan warna mengikut indeks kategori yang sama, jadi kedua-duanya tidak boleh terpisah secara senyap. Sampel hipotesis ini adalah untuk analisis, bukannya panduan tentang kebolehgunaan cendawan sebagai makanan.

![carta wafel](../../../../translated_images/ms/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle juga menyokong ikon daripada sumber Font Awesome yang disertakan; ikon yang tersedia bergantung pada versi yang dipasang. Jika anda mencuba ikon, pastikan saiznya konsisten dan sediakan kiraan atau peratusan dalam teks, bukannya bergantung pada warna sahaja.

Anda telah berlatih tiga cara untuk memaparkan bahagian daripada keseluruhan. Sebelum memilih salah satu, pastikan kategori tidak bertindih dan jumlah kiraannya sama dengan jumlah keseluruhan yang dinyatakan. Sediakan kiraan tepat dan gunakan carta bar apabila perbandingan tepat lebih penting daripada paparan bahagian-keseluruhan.

## 🚀 Cabaran

Gunakan Matplotlib untuk membandingkan kiraan kategori yang sama dalam carta pai dan carta bar. Pastikan label dan warna kategori konsisten, dan terangkan carta yang memudahkan perbandingan perbezaan kecil.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ulasan & Pembelajaran Kendiri

Kadangkala, tidak jelas bila hendak menggunakan carta pai, donat atau wafel. Berikut ialah beberapa artikel untuk dibaca tentang topik ini:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Buat penyelidikan untuk mencari maklumat lanjut tentang keputusan yang sukar ini.

## Tugasan

[Cuba dalam Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->