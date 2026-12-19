# Menghasilkan Visualisasi Bermakna

|![ Nota lakaran oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualisasi Bermakna - _Nota lakaran oleh [@nitya](https://twitter.com/nitya)_ |

> "Jika anda menyeksa data cukup lama, data itu akan mengaku apa sahaja" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Salah satu kemahiran asas seorang saintis data ialah kebolehan menghasilkan visualisasi data yang bermakna untuk membantu menjawab soalan yang mungkin anda ada. Sebelum memvisualisasikan data, anda perlu memastikan data itu telah dibersihkan dan disediakan, seperti yang anda lakukan dalam pelajaran terdahulu. Selepas itu, anda boleh mula menentukan cara terbaik untuk mempersembahkan data tersebut.

Dalam pelajaran ini, anda akan mengulang kaji:

1. Cara memilih jenis carta yang sesuai
2. Cara mengelakkan carta yang mengelirukan
3. Cara menggunakan warna
4. Cara menggayakan carta agar mudah dibaca
5. Bila animasi atau 3D membantu, dan bila ia menyamarkan data
6. Cara membina visualisasi kreatif

## [Kuiz Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pilih jenis carta yang sesuai

Dalam pelajaran terdahulu, anda telah mencuba membina pelbagai jenis visualisasi data yang menarik menggunakan Matplotlib dan Seaborn untuk menghasilkan carta. Secara umum, anda boleh memilih [jenis carta yang sesuai](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) untuk soalan yang anda ajukan dengan menggunakan jadual ini:

| Anda perlu:               | Anda patut menggunakan:                 |
| -------------------------- | ------------------------------- |
| Menunjukkan trend data dari semasa ke semasa | Garis                            |
| Membandingkan kategori         | Bar dengan garis dasar sifar        |
| Membandingkan jumlah dan bahagian   | Bar, Bar Bertindan                |
| Menunjukkan hubungan         | Serakan; gunakan faset untuk membandingkan kumpulan |
| Menunjukkan taburan         | Histogram, Kotak, Violin          |
| Menunjukkan perkadaran           | Bar; Pai, Donat atau Wafel untuk beberapa bahagian daripada satu keseluruhan |

> ✅ Tukarkan teks angka kepada nombor sebelum membuat plot, dan semak unit serta nilai yang hilang. Gunakan garis hanya apabila menghubungkan pemerhatian itu membawa makna, seperti dalam jujukan masa; nama kategori tidak secara automatik menjadi skala berterusan.

## Elakkan penipuan

Walaupun seorang saintis data berhati-hati memilih carta yang sesuai untuk data yang betul, terdapat banyak cara untuk memaparkan data demi membuktikan sesuatu pendapat, sering kali dengan mengorbankan ketepatan data itu sendiri. Terdapat banyak contoh carta dan infografik yang mengelirukan!

[![How Charts Lie oleh Alberto Cairo](../../../../translated_images/ms/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik imej di atas untuk menonton ceramah persidangan tentang carta yang mengelirukan

Carta ini membalikkan paksi X untuk menunjukkan perkara yang bertentangan dengan kebenaran berdasarkan tarikh:

![carta buruk 1](../../../../translated_images/ms/bad-chart-1.93130f495b748bed.webp)

[Carta ini](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) lebih mengelirukan lagi kerana mata tertarik ke kanan lalu membuat kesimpulan bahawa kes COVID-19 di pelbagai daerah telah menurun dari semasa ke semasa. Sebenarnya, jika anda meneliti tarikhnya, anda akan mendapati bahawa tarikh itu telah disusun semula untuk menghasilkan trend menurun yang mengelirukan tersebut.

![carta buruk 2](../../../../translated_images/ms/bad-chart-2.c20e36dd4e6f617c.webp)

Contoh ini menggunakan warna dan paksi menegak terbalik: angka kematian yang lebih besar kelihatan lebih rendah pada halaman. Ini boleh menyebabkan peningkatan kelihatan seperti penurunan. Masa sesuatu undang-undang ditunjukkan pada carta tidak dengan sendirinya membuktikan bahawa undang-undang itu menyebabkan perubahan:

![carta buruk 3](../../../../translated_images/ms/bad-chart-3.6865d0afac4108d7.webp)

Carta pelik ini menunjukkan bagaimana perkadaran boleh dimanipulasi, sehingga menghasilkan kesan yang melucukan:

![carta buruk 4](../../../../translated_images/ms/bad-chart-4.68cfdf4011b45447.webp)

Satu **korelasi palsu** ialah perkaitan statistik yang kelihatan wujud tetapi tidak membuktikan hubungan sebab-akibat yang bermakna. [Spurious Correlations](https://tylervigen.com/spurious-correlations) menunjukkan hal ini melalui siri masa yang tidak berkaitan, seperti kadar perceraian dan penggunaan marjerin. Sebuah kumpulan Reddit juga mengumpulkan [carta yang mengelirukan atau sukar difahami](https://www.reddit.com/r/dataisugly/top/?t=all).

Penting untuk memahami betapa mudahnya mata kita tertipu oleh carta yang mengelirukan. Walaupun niat saintis data itu baik, pemilihan jenis carta yang tidak sesuai, seperti carta pai yang menunjukkan terlalu banyak kategori, boleh mengelirukan.

## Warna

Dalam carta 'Keganasan Senjata Api Florida' di atas, anda telah melihat bagaimana warna boleh memberikan lapisan makna tambahan kepada carta, terutamanya carta yang tidak direka menggunakan pustaka seperti Matplotlib dan Seaborn yang disertakan dengan pelbagai pustaka warna dan palet yang telah disemak. Jika anda membuat carta secara manual, luangkan sedikit masa untuk mempelajari [teori warna](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Jangan bergantung pada warna semata-mata. Tambahkan label terus, bentuk penanda atau gaya garis yang mudah dibezakan, kontras yang mencukupi serta ringkasan teks atau jadual data. Petua alat sepatutnya melengkapi, bukan menggantikan, maklumat yang tersedia tanpa perlu mengalih penuding.

Makna warna berbeza mengikut budaya dan konteks; merah tidak semestinya bermaksud bahaya, begitu juga hijau tidak semestinya bermaksud kejayaan. Terangkan pemetaan dengan label dan bukannya mengharapkan pembaca membuat andaian sendiri.

Pilih palet mengikut jenis pemboleh ubah yang anda ada:

| Pemboleh ubah | Palet | Contoh |
| --- | --- | --- |
| Kategori tidak bertertib | Warna yang berbeza tanpa menunjukkan sebarang susunan | Spesies burung |
| Nilai angka bertertib | Berjujukan: peralihan jelas daripada cerah kepada gelap | Pengeluaran daripada rendah kepada tinggi |
| Nilai di sekitar titik tengah yang bermakna | Divergen: dua arah yang menjauhi pusat neutral | Perubahan di bawah atau di atas sifar |

## Menggayakan carta agar mudah dibaca

Carta tidak bermakna jika tidak dapat dibaca. Pilih saiz yang memastikan label mudah dibaca. Jika pemboleh ubah kategori mempunyai banyak label panjang, seperti nama negeri, gunakan bar mendatar atau bahagikan carta kepada panel yang lebih kecil.

Labelkan paksi anda, sediakan petunjuk jika perlu dan tawarkan petua alat agar data lebih mudah difahami.

Jika label panjang, cuba balutkan teksnya sebelum memutarkannya. [Kit alat 3D Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) boleh memplot data tiga dimensi, tetapi perspektif boleh menyembunyikan titik dan memesongkan perbandingan. Utamakan paparan dua dimensi atau panel kecil melainkan dimensi ketiga membantu menjawab soalan anda.

![plot 3d](../../../../translated_images/ms/3d.0cec12bcc60f0ce7.webp)

## Paparan carta animasi dan 3D

Animasi boleh membantu pembaca mengikuti perubahan, tetapi juga boleh mengalih perhatian atau menyukarkan mereka mengingati perbandingan. Sediakan kawalan jeda, hormati pilihan untuk mengurangkan gerakan dan berikan ringkasan statik semasa mereka bentuk carta animasi.

Contoh sejarah ialah *Bussed Out*, daripada Guardian, yang menggabungkan peta dan carta interaktif dengan artikel menatal untuk menyiasat program yang memindahkan orang yang mengalami kehilangan tempat tinggal ke lokasi lain di seluruh Amerika Syarikat. Anggap ini sebagai contoh penceritaan, bukannya panduan persediaan pustaka terkini.

![pemindahan dengan bas](../../../../translated_images/ms/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: How America Moves its Homeless" daripada [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisasi oleh Nadieh Bremer & Shirley Wu

Pelajaran ini tidak cukup mendalam untuk mengajar pustaka visualisasi berkuasa ini secara terperinci, tetapi cubalah D3 dalam aplikasi Vue.js menggunakan pustaka untuk memaparkan visualisasi buku "Dangerous Liaisons" sebagai rangkaian sosial animasi.

> *Les Liaisons Dangereuses* (1782), oleh Choderlos de Laclos, ialah sebuah **novel epistolari**: iaitu cerita yang disampaikan melalui surat. Wataknya termasuk Vicomte de Valmont dan Marquise de Merteuil. Memetakan pengirim dan penerima membolehkan anda meneroka siapa berkomunikasi dengan siapa tanpa menganggap graf itu sebagai gambaran lengkap cerita tersebut.

Anda akan melengkapkan aplikasi web menggunakan [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 dan binaan keserasian Vue. Satu **nod** mewakili watak; satu **pautan**, atau sisi, mewakili sepucuk surat. Simulasi daya menggerakkan nod untuk menghasilkan susun atur yang mudah dibaca. Menyeret nod mengubah kedudukannya, bukan data surat-menyurat yang mendasarinya. Jarak ialah pilihan susun atur, bukannya ukuran persahabatan atau kepentingan.

Komponen graf yang lebih lama dikekalkan untuk latihan ini, dan tidak dipersembahkan sebagai pelaksanaan asli Vue 3. Gunakan kebergantungan projek yang disertakan dan bukannya menggantikannya dengan versi daripada tutorial luar. Paparan animasi ini tidak menyediakan alternatif kebolehcapaian yang lengkap: sertakan jadual pengirim–penerima dan ringkasan teks apabila mengadaptasikannya untuk orang lain.

![liaisons](../../../../translated_images/ms/liaisons.7b440b28f6d07ea4.webp)

## Projek: Bina carta untuk menunjukkan rangkaian menggunakan D3.js

> Folder pelajaran ini mengandungi `solution` folder yang memuatkan projek yang telah siap sebagai rujukan anda.

1. Ikut arahan dalam fail README.md yang terletak di akar folder permulaan. Pastikan NPM dan Node.js tersedia pada komputer anda sebelum memasang kebergantungan projek.

2. Buka `starter/src` folder. Anda akan menemui `assets` folder yang mengandungi fail .json dengan semua surat daripada novel itu, bernombor dan mempunyai anotasi 'to' serta 'from'.

3. Lengkapkan kod dalam `components/Nodes.vue` untuk mengaktifkan visualisasi. Cari kaedah yang dipanggil `createLinks()` dan tambahkan kod berikut.

Bina carian daripada nama setiap watak kepada ID nodnya, kemudian cipta satu pautan bagi setiap surat. Nama mesti sepadan tepat: set data menggunakan secara konsisten `Cécile Volanges`, termasuk surat 1 (yang ejaan sumbernya ialah `Cécile de Volanges`). Semak kedua-dua hujung sebelum mencipta sisi; jangan sekali-kali menggantikan nama yang tidak diketahui dengan nod sifar atau menggunakan semula titik hujung surat sebelumnya.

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

`Map.has` membezakan nama yang tidak diketahui daripada ID yang sah `0`. Menggantikan `this.links` juga menghalang sisi pendua jika anda membina semula graf. Penyelesaian rujukan mengasingkan algoritma ini ke dalam `src/graph.mjs` supaya ia boleh diuji tanpa pelayar. Dari direktori pelajaran ini, jalankan `node --test tests/graph.test.mjs`: kedua-dua set data mesti menghasilkan 176 pautan yang dikenal pasti dengan betul merentasi 15 watak. Surat berulang antara watak yang sama kekal sebagai sisi berasingan.

Untuk latar belakang pilihan tentang tatasusunan JavaScript dan peristiwa pelayar, lihat [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Ini melengkapi, bukannya menggantikan, latihan visualisasi tersebut.

Jalankan `npm run serve` dari direktori permulaan dan periksa graf. Bandingkan beberapa pautan dengan rekod surat sebelum mentafsir rangkaian itu.

## 🚀 Cabaran

Jelajahi internet untuk menemui visualisasi yang mengelirukan. Bagaimanakah pengarang memperdaya pengguna, dan adakah ia disengajakan? Cuba betulkan visualisasi itu supaya menunjukkan rupa yang sepatutnya.

## [Kuiz Pasca-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ulang Kaji & Pembelajaran Kendiri

Berikut ialah beberapa artikel untuk dibaca tentang visualisasi data yang mengelirukan:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Terokai visualisasi aset dan artifak bersejarah ini:

https://handbook.pubpub.org/

Baca artikel ini tentang cara animasi dapat mempertingkatkan visualisasi anda:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tugasan

[Bina visualisasi tersuai anda sendiri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->