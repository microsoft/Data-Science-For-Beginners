# Menghasilkan Visualisasi yang Bermakna

|![ Nota lakaran oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ms/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualisasi Bermakna - _Nota lakaran oleh [@nitya](https://twitter.com/nitya)_ |

> "Jika anda menyeksa data cukup lama, data itu akan mengaku apa sahaja" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Salah satu kemahiran asas seorang saintis data ialah keupayaan menghasilkan visualisasi data yang bermakna untuk membantu menjawab soalan yang mungkin anda ada. Sebelum memvisualisasikan data, anda perlu memastikan data itu telah dibersihkan dan disediakan, seperti yang anda lakukan dalam pelajaran terdahulu. Selepas itu, anda boleh mula menentukan cara terbaik untuk mempersembahkan data tersebut.

Dalam pelajaran ini, anda akan mengulang kaji:

1. Cara memilih jenis carta yang sesuai
2. Cara mengelakkan carta yang mengelirukan
3. Cara bekerja dengan warna
4. Cara menggayakan carta agar mudah dibaca
5. Bila animasi atau 3D membantu, dan bila ia mengaburkan data
6. Cara membina visualisasi yang kreatif

## [Kuiz Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pilih jenis carta yang sesuai

Dalam pelajaran terdahulu, anda menggunakan ggplot2 dan R asas untuk menghasilkan carta. Pilih [jenis carta yang sesuai](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) untuk soalan yang anda ajukan menggunakan jadual ini:

| Keperluan anda:               | Jenis yang patut digunakan:                 |
| -------------------------- | ------------------------------- |
| Menunjukkan trend data dari semasa ke semasa | Garis                            |
| Membandingkan kategori         | Bar dengan garis dasar sifar        |
| Membandingkan jumlah dan bahagiannya   | Bar, Bar Bertindan                |
| Menunjukkan hubungan         | Serakan; gunakan faset untuk membandingkan kumpulan |
| Menunjukkan taburan         | Histogram, Kotak, Biola          |
| Menunjukkan perkadaran           | Bar; Pai, Donat atau Wafel untuk beberapa bahagian daripada satu keseluruhan |

> ✅ Tukar teks angka kepada nombor sebelum memplot, dan semak unit serta nilai yang hilang. Gunakan garis hanya apabila menghubungkan pemerhatian mempunyai makna, seperti dalam jujukan masa; nama kategori tidak secara automatik membentuk skala berterusan.

## Elakkan penipuan

Walaupun saintis data berhati-hati memilih carta yang sesuai untuk data yang betul, terdapat banyak cara untuk memaparkan data bagi membuktikan sesuatu perkara, selalunya dengan mengorbankan ketepatan data itu sendiri. Terdapat banyak contoh carta dan infografik yang mengelirukan!

[![How Charts Lie oleh Alberto Cairo](../../../../../translated_images/ms/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik imej di atas untuk menonton ceramah persidangan tentang carta yang mengelirukan

Carta ini membalikkan paksi X untuk menunjukkan perkara yang bertentangan dengan kebenaran berdasarkan tarikh:

![carta buruk 1](../../../../../translated_images/ms/bad-chart-1.596bc93425a8ac30.webp)

[Carta ini](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) lebih mengelirukan lagi, kerana mata tertarik ke kanan lalu menyimpulkan bahawa kes COVID di pelbagai daerah menurun dari semasa ke semasa. Sebenarnya, jika anda melihat tarikh dengan teliti, anda akan mendapati tarikh itu telah disusun semula untuk menghasilkan trend menurun yang mengelirukan tersebut.

![carta buruk 2](../../../../../translated_images/ms/bad-chart-2.62edf4d2f30f4e51.webp)

Contoh ini menggunakan warna dan paksi menegak yang diterbalikkan: jumlah kematian yang lebih tinggi kelihatan lebih rendah pada halaman. Ini boleh membuatkan peningkatan kelihatan seperti penurunan. Masa penguatkuasaan undang-undang pada carta itu sahaja tidak membuktikan bahawa undang-undang tersebut menyebabkan perubahan:

![carta buruk 3](../../../../../translated_images/ms/bad-chart-3.e201e2e915a230bc.webp)

Carta pelik ini menunjukkan bagaimana perkadaran boleh dimanipulasi sehingga menghasilkan kesan yang menggelikan:

![carta buruk 4](../../../../../translated_images/ms/bad-chart-4.8872b2b881ffa96c.webp)

Satu **korelasi palsu** ialah perkaitan statistik yang kelihatan wujud tetapi tidak membuktikan hubungan sebab-akibat yang bermakna. [Spurious Correlations](https://tylervigen.com/spurious-correlations) menggambarkan hal ini menggunakan siri masa yang tidak berkaitan, seperti kadar perceraian dan penggunaan marjerin. Sebuah kumpulan Reddit juga mengumpulkan [carta yang mengelirukan atau mengelirukan pemahaman](https://www.reddit.com/r/dataisugly/top/?t=all).

Penting untuk memahami betapa mudahnya mata kita tertipu oleh carta yang mengelirukan. Walaupun niat saintis data itu baik, pemilihan jenis carta yang tidak sesuai, seperti carta pai yang menunjukkan terlalu banyak kategori, boleh mengelirukan.

## Warna

Dalam carta 'keganasan senjata api Florida' di atas, anda telah melihat bagaimana warna boleh memberikan lapisan makna tambahan pada carta, terutamanya carta yang tidak dihasilkan menggunakan pustaka seperti ggplot2 dan RColorBrewer, yang disertakan dengan pelbagai pustaka dan palet warna yang telah disemak. Jika anda membuat carta secara manual, luangkan sedikit masa untuk mengkaji [teori warna](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Jangan bergantung pada warna semata-mata. Tambahkan label terus, bentuk penanda atau gaya garisan yang dapat dibezakan, kontras yang mencukupi serta ringkasan teks atau jadual data. Petua alat sepatutnya melengkapi, bukannya menggantikan, maklumat yang boleh dilihat tanpa mengarahkan penuding ke atasnya.

Makna warna berbeza mengikut budaya dan konteks; merah tidak semestinya bermaksud bahaya, begitu juga hijau tidak semestinya bermaksud kejayaan. Terangkan pemetaan menggunakan label dan bukannya mengharapkan pembaca menekanya.

Pilih palet yang sesuai dengan jenis pemboleh ubah anda:

| Pemboleh ubah | Palet | Contoh |
| --- | --- | --- |
| Kategori tanpa susunan | Warna berbeza tanpa gambaran susunan tertentu | Spesies burung |
| Nilai berangka tersusun | Berjujukan: peralihan jelas daripada cerah kepada gelap | Pengeluaran daripada rendah kepada tinggi |
| Nilai di sekitar titik tengah yang bermakna | Mencapah: dua arah menjauhi pusat neutral | Perubahan di bawah atau di atas sifar |

## Menggayakan carta agar mudah dibaca

Carta tidak bermakna jika tidak boleh dibaca. Pilih saiz yang memastikan label mudah dibaca. Jika pemboleh ubah kategori mempunyai banyak label yang panjang, seperti nama negeri, gunakan bar mendatar atau bahagikan carta kepada panel yang lebih kecil.

Labelkan paksi anda, sediakan petunjuk jika perlu, dan tawarkan petua alat agar data lebih mudah difahami.

Jika label panjang, cuba balut teksnya sebelum memutarkannya. Pakej pilihan [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) boleh memplot data tiga dimensi, tetapi perspektif boleh menyembunyikan titik dan memesongkan perbandingan. Utamakan paparan dua dimensi atau panel kecil melainkan dimensi ketiga menjawab soalan anda. Pelajaran ini tidak memerlukan pemasangan plot3D.

![plot 3D](../../../../../translated_images/ms/3d.db1734c151eee87d.webp)

## Paparan carta animasi dan 3D

Animasi boleh membantu pembaca mengikuti peralihan, tetapi juga boleh mengganggu perhatian atau menyukarkan mereka mengingati perbandingan. Sediakan kawalan jeda, hormati pilihan untuk mengurangkan gerakan, dan berikan ringkasan statik apabila mereka bentuk carta animasi.

Contoh sejarah ialah *Bussed Out*, milik Guardian, yang menggabungkan peta dan carta interaktif dengan artikel yang menatal untuk menyiasat program pemindahan individu yang mengalami kehilangan tempat tinggal ke seluruh Amerika Syarikat. Anggap ini sebagai contoh penceritaan, bukannya panduan persediaan pustaka semasa.

![pemindahan menggunakan bas](../../../../../translated_images/ms/busing.8157cf1bc89a3f65.webp)

> "Bussed Out: How America Moves its Homeless" daripada [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisasi oleh Nadieh Bremer & Shirley Wu

Pelajaran ini tidak cukup mendalam untuk mengajar penggunaan pustaka visualisasi berkuasa ini, tetapi cubalah D3 dalam aplikasi Vue.js menggunakan pustaka untuk memaparkan visualisasi buku "Dangerous Liaisons" sebagai rangkaian sosial animasi.

> *Les Liaisons Dangereuses* (1782), karya Choderlos de Laclos, ialah sebuah **novel epistolari**: iaitu cerita yang disampaikan melalui surat. Watak-wataknya termasuk Vicomte de Valmont dan Marquise de Merteuil. Memetakan pengirim dan penerima membolehkan anda meneroka siapa berkomunikasi dengan siapa tanpa menganggap graf itu sebagai gambaran lengkap cerita tersebut.

Anda akan melengkapkan aplikasi web menggunakan [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 dan binaan keserasian Vue. Sebuah **nod** mewakili watak; satu **pautan**, atau sisi mewakili sepucuk surat. Simulasi daya menggerakkan nod untuk menghasilkan susun atur yang mudah dibaca. Menyeret nod mengubah kedudukannya, bukan data surat-menyurat yang mendasarinya. Jarak ialah pilihan susun atur, bukannya ukuran persahabatan atau kepentingan.

Komponen graf yang lebih lama dikekalkan untuk latihan ini, bukan dikemukakan sebagai pelaksanaan asli Vue 3. Gunakan kebergantungan projek yang disertakan dan bukannya menggantikannya dengan versi daripada tutorial luaran. Paparan animasi ini tidak menyediakan alternatif kebolehcapaian yang lengkap: sertakan jadual pengirim–penerima dan ringkasan teks apabila menyesuaikannya untuk orang lain.

![liaisons](../../../../../translated_images/ms/liaisons.90ce7360bcf84765.webp)

## Projek: Bina carta untuk menunjukkan rangkaian menggunakan D3.js

> Laluan R ini berkongsi [rangka permulaan](../../13-meaningful-visualizations/starter/README.md) dan [penyelesaian](../../13-meaningful-visualizations/solution/README.md) dengan laluan Python; tiada aplikasi web setempat yang berasingan.

1. Ikuti arahan dalam README rangka permulaan bersama yang dipautkan di atas. Pastikan anda mempunyai npm dan versi Node.js yang disokong sebelum memasang kebergantungan projek.

2. Buka `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Foldernya `assets` mengandungi surat-surat yang bernombor, dengan anotasi 'kepada' dan 'daripada'.

3. Lengkapkan `createLinks()` dalam `components/Nodes.vue` menggunakan carian di bawah. Nama mesti sepadan dengan tepat; kedua-dua set data menggunakan secara konsisten `Cécile Volanges` (termasuk surat 1, yang ejaan asalnya ialah `Cécile de Volanges`).

Bina carian daripada nama watak kepada ID nod, kemudian cipta satu entri dalam tatasusunan `links` bagi setiap surat. Tolak nama yang tidak dikenali dan bukannya menyambungkan surat secara senyap kepada watak yang salah:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Semak keahlian menggunakan `Map.has`: ID nod `0` adalah sah, tetapi nama yang tidak dikenali mesti menyebabkan kegagalan dan bukannya menggunakan semula titik hujung surat sebelumnya. Membina semula akan menggantikan tatasusunan dan bukannya menggandakan sisi. Lihat [pelajaran bersama](../../13-meaningful-visualizations/README.md) untuk arahan regresi graf dan jangkaan 176 pautan merentasi 15 nod.

Jalankan `npm run serve` daripada direktori rangka permulaan bersama dan periksa graf. Bandingkan beberapa pautan dengan rekod surat sebelum mentafsir rangkaian tersebut.

## 🚀 Cabaran

Jelajahi internet untuk menemui visualisasi yang mengelirukan. Bagaimanakah pengarang memperdaya pengguna, dan adakah hal itu disengajakan? Cuba betulkan visualisasi tersebut untuk menunjukkan rupa yang sepatutnya.

## [Kuiz pasca kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ulang Kaji & Pembelajaran Kendiri

Berikut ialah beberapa artikel untuk dibaca tentang visualisasi data yang mengelirukan:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Terokai visualisasi aset dan artifak bersejarah ini:

https://handbook.pubpub.org/

Teliti artikel ini tentang cara animasi dapat mempertingkatkan visualisasi anda:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tugasan

[Bina visualisasi tersuai anda sendiri](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->