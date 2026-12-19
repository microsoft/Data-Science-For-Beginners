# Pengenalan kepada Kitar Hayat Sains Data

|![ Lakaran nota oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Pengenalan kepada Kitar Hayat Sains Data - _Lakaran nota oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuiz Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Objektif pembelajaran dan prasyarat

Berdasarkan pelajaran 1–8: bezakan keputusan pengumpulan, pemprosesan dan penyelenggaraan;
kemukakan soalan pihak berkepentingan yang boleh diukur; dan nilai sama ada set data menyokong
soalan tersebut. Tugasan ini menggunakan fail CSV teksi yang disertakan dan pandas asas daripada pelajaran 7
(atau pemapar hamparan). Anda tidak memerlukan akaun awan.

Pada tahap ini, anda mungkin telah menyedari bahawa sains data ialah suatu proses. Proses ini boleh dibahagikan kepada 5 peringkat:

- Pengumpulan
- Pemprosesan
- Analisis
- Komunikasi
- Penyelenggaraan


Pelajaran ini memfokuskan pada 3 bahagian kitar hayat: pengumpulan, pemprosesan dan penyelenggaraan.

![Gambar rajah kitar hayat sains data](../../../../translated_images/ms/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto oleh [Sekolah Maklumat Berkeley](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Pengumpulan

Sebelum memulakan tugasan, gunakan persekitaran Python kursus dan buka
`notebook.ipynb` dengan direktori pelajaran ini sebagai direktori kerja. Tiada akaun Azure
diperlukan: sampel teksi telah disertakan dalam repositori.

Peringkat pertama kitar hayat amat penting kerana peringkat seterusnya bergantung padanya. Peringkat ini sebenarnya menggabungkan dua peringkat: memperoleh data serta menentukan tujuan dan masalah yang perlu ditangani. 
Menentukan matlamat projek memerlukan pemahaman konteks yang lebih mendalam tentang masalah atau soalan tersebut. Mula-mula, kita perlu mengenal pasti dan mendapatkan pihak yang memerlukan penyelesaian bagi masalah mereka. Mereka mungkin pihak berkepentingan dalam perniagaan atau penaja projek, yang dapat membantu mengenal pasti siapa atau perkara yang akan mendapat manfaat daripada projek ini, serta apa yang mereka perlukan dan sebabnya. Matlamat yang ditakrifkan dengan baik harus boleh diukur dan dikuantifikasikan untuk menentukan hasil yang boleh diterima. 

Soalan yang mungkin ditanya oleh seorang saintis data:

-	Pernahkah masalah ini ditangani sebelum ini? Apakah yang ditemui?
-	Adakah tujuan dan matlamat difahami oleh semua pihak yang terlibat?
-	Adakah terdapat kekaburan dan bagaimana cara mengurangkannya?
-	Apakah kekangannya?
-	Apakah kemungkinan rupa hasil akhirnya?
-	Berapa banyak sumber (masa, tenaga kerja, pengkomputeran) yang tersedia?

Seterusnya, kenal pasti, kumpulkan, kemudian teroka data yang diperlukan untuk mencapai matlamat yang telah ditetapkan ini. Pada langkah pemerolehan ini, saintis data juga mesti menilai kuantiti dan kualiti data. Hal ini memerlukan penerokaan data untuk mengesahkan bahawa data yang diperoleh akan membantu mencapai hasil yang diingini.  

Soalan yang mungkin ditanya oleh seorang saintis data tentang data:

-	Apakah data yang sudah tersedia untuk saya?
-	Siapakah pemilik data ini?
-	Apakah kebimbangan privasinya? 
-	Adakah data yang saya ada mencukupi untuk menyelesaikan masalah ini?
-	Adakah kualiti data ini boleh diterima untuk masalah ini?
-	Jika saya menemui maklumat tambahan melalui data ini, patutkah kita mempertimbangkan untuk mengubah atau mentakrifkan semula matlamat?

## Pemprosesan

Peringkat pemprosesan dalam kitar hayat memfokuskan pada penemuan corak dalam data serta pemodelan. Sesetengah teknik yang digunakan pada peringkat pemprosesan memerlukan kaedah statistik untuk menemukan corak tersebut. Biasanya, tugas ini akan memakan masa jika dilakukan oleh manusia terhadap set data yang besar, maka komputer akan digunakan untuk melakukan kerja berat bagi mempercepat proses. Pada peringkat ini juga, sains data dan pembelajaran mesin saling berkait. Seperti yang anda pelajari dalam pelajaran pertama, pembelajaran mesin ialah proses membina model untuk memahami data. Model mewakili hubungan antara pemboleh ubah dalam data yang membantu meramalkan hasil.

Teknik lazim yang digunakan pada peringkat ini dibincangkan dalam kurikulum ML for Beginners. Ikuti pautan untuk mengetahui lebih lanjut tentangnya:

- [Pengelasan](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Menyusun data ke dalam kategori agar dapat digunakan dengan lebih cekap.
- [Pengelompokan](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Mengumpulkan data ke dalam kumpulan yang serupa.
- [Regresi](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Menentukan hubungan antara pemboleh ubah untuk meramalkan atau mengunjurkan nilai.

## Penyelenggaraan

Dalam gambar rajah kitar hayat, anda mungkin menyedari bahawa penyelenggaraan terletak antara pengumpulan dengan pemprosesan. Penyelenggaraan ialah proses berterusan untuk mengurus, menyimpan dan melindungi data sepanjang proses projek, dan perlu dipertimbangkan sepanjang keseluruhan projek. 

### Menyimpan Data

Pertimbangan tentang cara dan tempat data disimpan boleh mempengaruhi kos penyimpanan serta kelajuan data dicapai. Keputusan seperti ini biasanya tidak dibuat oleh saintis data sahaja, tetapi mereka mungkin perlu membuat pilihan tentang cara bekerja dengan data berdasarkan cara data itu disimpan.

Berikut ialah beberapa aspek sistem storan data moden yang boleh mempengaruhi pilihan ini: 

**Di premis berbanding di luar premis berbanding awan awam atau persendirian**

**Di premis** bermaksud mengehos dan mengurus data pada infrastruktur di lokasi organisasi anda; **di luar premis** bermaksud mengehosnya di tempat lain. Penyedia awan awam berkongsi infrastruktur asas merentas pelanggan sambil mengasingkan sumber mereka secara logik. Anda masih perlu memilih rantau, kawalan akses, tetapan pengekalan dan langkah perlindungan data yang sesuai; penggunaan awan tidak menghapuskan tanggungjawab tersebut. Awan persendirian digunakan oleh satu organisasi dan boleh dihoskan di dalam atau di luar premis. Anda akan meneroka pilihan ini dalam [pelajaran awan](../../5-Data-Science-In-Cloud/README.md).

**Data sejuk berbanding data panas**

Semasa melatih model, anda mungkin memerlukan lebih banyak data latihan. Jika anda berpuas hati dengan model anda, lebih banyak data akan tiba untuk membolehkan model itu memenuhi tujuannya. Walau apa pun, kos penyimpanan dan pencapaian data akan meningkat apabila jumlah data terkumpul semakin banyak. Mengasingkan data yang jarang digunakan, yang dikenali sebagai data sejuk, daripada data panas yang kerap dicapai boleh menjadi pilihan penyimpanan data yang lebih murah melalui perkhidmatan perkakasan atau perisian. Jika data sejuk perlu dicapai, masa untuk mendapatkannya mungkin lebih lama sedikit berbanding data panas.

### Mengurus Data

Semasa bekerja dengan data, anda mungkin mendapati bahawa sesetengah data perlu dibersihkan menggunakan teknik yang dibincangkan dalam pelajaran tentang [penyediaan data](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) untuk membina model yang tepat. Apabila data baharu tiba, beberapa kaedah yang sama perlu digunakan untuk mengekalkan ketekalan kualiti. Sesetengah projek akan menggunakan alat automatik untuk pembersihan, pengagregatan dan pemampatan sebelum data dipindahkan ke lokasi akhirnya. Azure Data Factory ialah contoh salah satu alat ini.

### Melindungi Data

Salah satu matlamat utama perlindungan data ialah memastikan mereka yang bekerja dengannya mempunyai kawalan terhadap data yang dikumpulkan dan konteks penggunaannya. Perlindungan data merangkumi tindakan mengehadkan akses kepada mereka yang memerlukannya sahaja, mematuhi undang-undang dan peraturan tempatan serta mengekalkan piawaian etika, seperti yang dibincangkan dalam [pelajaran etika](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Berikut ialah beberapa perkara yang boleh dilakukan oleh pasukan dengan mengambil kira aspek keselamatan:

- Pastikan semua data disulitkan
- Berikan maklumat kepada pelanggan tentang cara data mereka digunakan
- Batalkan akses data bagi mereka yang telah meninggalkan projek 
- Benarkan hanya ahli projek tertentu mengubah data


## 🚀 Cabaran

Terdapat banyak versi Kitar Hayat Sains Data. Setiap langkah mungkin mempunyai nama dan bilangan peringkat yang berbeza, tetapi semuanya merangkumi proses yang sama seperti yang disebut dalam pelajaran ini.

Terokai [kitar hayat Proses Sains Data Pasukan](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) dan [proses piawai antara industri untuk perlombongan data](https://www.datascience-pm.com/crisp-dm-2/). Namakan 3 persamaan dan perbezaan antara kedua-duanya.

|Proses Sains Data Pasukan (TDSP)|Proses piawai antara industri untuk perlombongan data (CRISP-DM)|
|--|--|
|![Kitar Hayat Sains Data Pasukan](../../../../translated_images/ms/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Imej Data Science Process Alliance](../../../../translated_images/ms/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Imej oleh [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Imej oleh [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Kuiz Pasca-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Ulasan & Pembelajaran Kendiri

Penggunaan Kitar Hayat Sains Data melibatkan pelbagai peranan dan tugas, dan sesetengahnya mungkin memfokuskan pada bahagian tertentu bagi setiap peringkat. Proses Sains Data Pasukan menyediakan beberapa sumber yang menerangkan jenis peranan dan tugas yang mungkin dimiliki seseorang dalam sesuatu projek.

* [Peranan dan tugas Proses Sains Data Pasukan](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Laksanakan tugas sains data: penerokaan, pemodelan dan penggunaan](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Tugasan

[Menilai Set Data](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->