# Kitar Hayat Sains Data: Menganalisis

|![ Lakaran nota oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Kitar Hayat Sains Data: Menganalisis - _Lakaran nota oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuiz Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Objektif pembelajaran dan prasyarat

Gunakan persekitaran Python kursus dan mulakan buku nota dalam
direktori pelajaran ini. Berdasarkan pelajaran 7 dan pelajaran 14, anda akan meringkaskan, mengambil sampel dan
membuat pertanyaan terhadap data; mengenal pasti ketidakselarasan; dan menjelaskan sebab corak tidak dengan sendirinya
membuktikan sebab-akibat atau keterwakilan.

Peringkat analisis dalam kitar hayat data menyiasat sama ada data yang tersedia boleh membantu menjawab sesuatu soalan. Peringkat ini mungkin menunjukkan bahawa lebih banyak atau bukti yang berbeza diperlukan. Langkah ini juga boleh menilai sama ada model menangani masalah yang dimaksudkan. Pelajaran ini menumpukan pada Analisis Data Penerokaan (EDA): teknik untuk menemukan ciri, hubungan dan batasan sebelum pemodelan.

 Kita akan menggunakan set data contoh daripada [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) untuk menunjukkan cara menerapkannya dengan Python dan pustaka Pandas. Set data ini mengandungi bilangan beberapa perkataan lazim yang ditemukan dalam e-mel; sumber e-mel ini tidak diketahui. Gunakan [buku nota](notebook.ipynb) dalam direktori ini untuk mengikuti langkah-langkahnya.

## Analisis Data Penerokaan

Dalam fasa pemerolehan kitar hayat, data diperoleh dan masalah serta persoalan yang perlu ditangani dikenal pasti. Namun, bagaimana kita tahu bahawa data itu dapat membantu mencapai hasil yang diingini? 
Ingat bahawa seorang saintis data mungkin mengemukakan soalan berikut apabila memperoleh data:

-   Adakah saya mempunyai data yang mencukupi untuk menyelesaikan masalah ini?
-   Adakah kualiti data ini boleh diterima untuk masalah ini?
-   Jika saya menemukan maklumat tambahan melalui data ini, patutkah kita mempertimbangkan untuk mengubah atau mentakrifkan semula matlamat?
Analisis Data Penerokaan ialah proses mengenali data tersebut. Proses ini boleh digunakan untuk menjawab soalan-soalan ini serta mengenal pasti cabaran dalam mengendalikan set data. Mari kita tumpukan pada beberapa teknik yang digunakan untuk melakukannya.

## Pemprofilan Data, Statistik Deskriptif dan Pandas

Bagaimanakah kita menilai sama ada kita mempunyai data yang mencukupi untuk menyelesaikan masalah ini? Pemprofilan data boleh meringkaskan dan mengumpulkan maklumat umum tentang set data kita melalui teknik statistik deskriptif. Pemprofilan data membantu kita memahami perkara yang tersedia, manakala statistik deskriptif membantu kita memahami jumlah perkara yang tersedia. 

Dalam pelajaran terdahulu, kita menggunakan [`describe()` kaedah](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) pandas untuk meringkaskan lajur berangka. Kaedah ini melaporkan bilangan nilai bukan hilang, nilai minimum dan maksimum, min, sisihan piawai serta kuantil. Ringkasan ini membantu anda memeriksa liputan dan nilai yang luar biasa, tetapi dengan sendirinya tidak membuktikan bahawa data itu mencukupi atau mewakili populasi.

## Pensampelan dan Pertanyaan

Meneroka setiap perkara dalam set data yang besar boleh memakan masa. Sampel ialah pilihan yang lebih kecil untuk membantu kita memeriksa data. Sampel yang lebih besar dan direka dengan baik boleh mengurangkan ketidakpastian rawak, tetapi saiz sahaja tidak dapat mengatasi bias pemilihan. Untuk membuat generalisasi kepada populasi, kita perlu memahami cara pemerhatian dipilih. Buku nota ini menggunakan `random_state=42` supaya pemeriksaan sepuluh barisnya boleh diulang; hal ini tidak menjadikan sumber e-mel yang mendasarinya mewakili populasi.
Pandas mempunyai [`sample()` fungsi dalam pustakanya](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) yang membolehkan anda memberikan bilangan sampel rawak yang ingin diperoleh dan digunakan. 

Pertanyaan umum terhadap data boleh membantu anda menjawab beberapa soalan umum dan menguji teori yang mungkin anda ada. Berbeza daripada pensampelan, pertanyaan membolehkan anda mengawal dan menumpukan perhatian pada bahagian tertentu dalam data yang ingin anda selidiki. 
Kaedah [`query()` kaedah](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) menapis **baris** menggunakan syarat. Dalam buku nota, `email_df.query("the < to")` memilih e-mel yang mengandungi lebih banyak kejadian “to” berbanding “the”. Memilih lajur ialah operasi yang berasingan, seperti `email_df[["the", "to"]]`.

## Meneroka dengan Visualisasi

Anda tidak perlu menunggu sehingga data dibersihkan dan dianalisis sepenuhnya untuk mula menghasilkan visualisasi. Malah, perwakilan visual semasa penerokaan boleh membantu mengenal pasti corak, hubungan dan masalah dalam data. Selain itu, visualisasi menyediakan cara untuk berkomunikasi dengan mereka yang tidak terlibat dalam pengurusan data, dan boleh menjadi peluang untuk berkongsi serta menjelaskan soalan tambahan yang belum ditangani pada peringkat pemerolehan. Rujuk [bahagian tentang Visualisasi](../../3-Data-Visualization/README.md) untuk mengetahui lebih lanjut tentang beberapa cara popular untuk meneroka data secara visual.

## Meneroka untuk mengenal pasti ketidakselarasan

Semua topik dalam pelajaran ini boleh membantu mengenal pasti nilai yang hilang atau tidak konsisten, tetapi pandas menyediakan fungsi untuk menyemak sesetengah daripadanya. [isna() atau isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) boleh menyemak nilai yang hilang. Satu perkara penting semasa meneroka nilai-nilai ini dalam data anda ialah menyiasat sebab nilai tersebut menjadi begitu pada mulanya. Hal ini boleh membantu anda memutuskan [tindakan yang perlu diambil untuk mengatasinya](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Kuiz Pasca-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Tugasan

[Meneroka untuk mencari jawapan](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->