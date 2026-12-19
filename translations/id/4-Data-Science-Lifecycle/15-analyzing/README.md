# Siklus Ilmu Data: Analisis

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Siklus Ilmu Data: Analisis - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuis Sebelum Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Tujuan pembelajaran dan prasyarat

Gunakan lingkungan Python kursus dan mulai notebook dalam
direktori pelajaran ini. Berdasarkan pelajaran 7 dan pelajaran 14, Anda akan merangkum, mengambil sampel, dan
mengkueri data; mengidentifikasi inkonsistensi; serta menjelaskan mengapa pola tidak dengan
sendirinya membuktikan adanya hubungan sebab akibat atau keterwakilan.

Tahap analisis dalam siklus data menyelidiki apakah data yang tersedia dapat digunakan untuk menjawab suatu pertanyaan. Tahap ini dapat mengungkapkan bahwa bukti tambahan atau bukti yang berbeda diperlukan. Langkah ini juga dapat mengevaluasi apakah model menangani masalah yang dimaksud. Pelajaran ini berfokus pada Analisis Data Eksploratif (EDA): teknik untuk menemukan fitur, hubungan, dan keterbatasan sebelum pemodelan.

 Kita akan menggunakan contoh himpunan data dari [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) untuk menunjukkan penerapannya dengan Python dan pustaka Pandas. Himpunan data ini berisi jumlah beberapa kata umum yang ditemukan dalam email, dengan sumber email yang anonim. Gunakan [notebook](notebook.ipynb) di direktori ini untuk mengikuti.

## Analisis Data Eksploratif

Pada tahap pengambilan dalam siklus ini, data diperoleh sekaligus masalah dan pertanyaan yang ada diidentifikasi. Namun, bagaimana kita tahu bahwa data tersebut dapat mendukung hasil akhir? 
Ingat bahwa seorang ilmuwan data mungkin mengajukan pertanyaan berikut saat memperoleh data:

-   Apakah data yang saya miliki cukup untuk menyelesaikan masalah ini?
-   Apakah kualitas data ini memadai untuk masalah ini?
-   Jika saya menemukan informasi tambahan melalui data ini, haruskah kita mempertimbangkan untuk mengubah atau mendefinisikan ulang tujuan?
Analisis Data Eksploratif adalah proses mengenal data tersebut dan dapat digunakan untuk menjawab pertanyaan-pertanyaan ini, sekaligus mengidentifikasi tantangan dalam bekerja dengan himpunan data. Mari kita bahas beberapa teknik yang digunakan untuk melakukannya.

## Pembuatan Profil Data, Statistik Deskriptif, dan Pandas

Bagaimana kita mengevaluasi apakah data yang tersedia cukup untuk menyelesaikan masalah ini? Pembuatan profil data dapat merangkum dan mengumpulkan informasi umum tentang himpunan data kita melalui teknik statistik deskriptif. Pembuatan profil data membantu kita memahami apa yang tersedia, sedangkan statistik deskriptif membantu kita memahami jumlah hal yang tersedia. 

Pada pelajaran sebelumnya, kita menggunakan [`describe()` metode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) pandas untuk merangkum kolom numerik. Metode ini melaporkan jumlah nilai yang tidak hilang, nilai minimum dan maksimum, rata-rata, simpangan baku, serta kuantil. Ringkasan ini membantu Anda memeriksa cakupan dan nilai yang tidak biasa, tetapi tidak dengan sendirinya membuktikan bahwa data tersebut cukup atau representatif.

## Pengambilan Sampel dan Pengkuerian

Menjelajahi seluruh isi himpunan data yang besar dapat memakan waktu. Sampel adalah pilihan data yang lebih kecil untuk membantu kita memeriksa data. Sampel yang lebih besar dan dirancang dengan baik dapat mengurangi ketidakpastian acak, tetapi ukuran saja tidak dapat memperbaiki bias pemilihan. Untuk menggeneralisasi ke populasi, kita perlu memahami bagaimana observasi dipilih. Notebook ini menggunakan `random_state=42` agar pemeriksaan sepuluh barisnya dapat diulang; hal ini tidak membuat sumber email yang mendasarinya representatif.
Pandas memiliki [`sample()` fungsi di dalam pustakanya](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) yang memungkinkan Anda memberikan argumen untuk menentukan jumlah sampel acak yang ingin diambil dan digunakan. 

Mengkueri data secara umum dapat membantu Anda menjawab pertanyaan dan menguji teori umum yang mungkin Anda miliki. Berbeda dengan pengambilan sampel, kueri memungkinkan Anda mengendalikan dan memusatkan perhatian pada bagian tertentu dari data yang ingin Anda selidiki. 
Metode [`query()` metode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) menyaring **baris** berdasarkan suatu kondisi. Di notebook, `email_df.query("the < to")` memilih email yang memuat kata “to” lebih sering daripada “the”. Memilih kolom merupakan operasi terpisah, misalnya `email_df[["the", "to"]]`.

## Menjelajahi dengan Visualisasi

Anda tidak perlu menunggu sampai data benar-benar dibersihkan dan dianalisis untuk mulai membuat visualisasi. Bahkan, representasi visual saat melakukan eksplorasi dapat membantu mengidentifikasi pola, hubungan, dan masalah dalam data. Selain itu, visualisasi menjadi sarana komunikasi dengan pihak yang tidak terlibat dalam pengelolaan data, dan dapat menjadi kesempatan untuk berbagi serta memperjelas pertanyaan tambahan yang belum terjawab pada tahap pengambilan data. Lihat [bagian tentang Visualisasi](../../3-Data-Visualization/README.md) untuk mempelajari beberapa cara populer untuk melakukan eksplorasi secara visual.

## Menjelajahi untuk Mengidentifikasi Inkonsistensi

Semua topik dalam pelajaran ini dapat membantu mengidentifikasi nilai yang hilang atau tidak konsisten, tetapi pandas menyediakan fungsi untuk memeriksa beberapa di antaranya. [isna() atau isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) dapat digunakan untuk memeriksa nilai yang hilang. Salah satu hal penting saat menelusuri nilai-nilai ini dalam data Anda adalah mencari tahu mengapa nilai tersebut menjadi seperti itu sejak awal. Ini dapat membantu Anda memutuskan [tindakan yang perlu diambil untuk mengatasinya](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Kuis Setelah Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Tugas

[Menjelajahi untuk Menemukan Jawaban](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->