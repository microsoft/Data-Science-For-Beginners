# Pengantar Etika Data

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etika Ilmu Data - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

---

Kita semua adalah warga data yang hidup di dunia yang terdigitalisasi oleh data.

Pasar data memungkinkan organisasi bertukar kumpulan data. Sebagai **Pengembang Aplikasi**, kita dapat mengintegrasikan wawasan berbasis data dan otomatisasi berbasis algoritma ke dalam pengalaman pengguna, tetapi ketersediaan tidak berarti adanya izin, kualitas, atau kesesuaian. Kita juga harus mempertimbangkan potensi bahaya ketika algoritma digunakan dalam skala besar.

Bagi **Ilmuwan Data**, kumpulan besar data pribadi dan perilaku memungkinkan pembuatan profil yang terperinci. Profil semacam itu dapat memengaruhi keputusan tanpa dipahami oleh orang yang bersangkutan. Hal ini menimbulkan pertanyaan tentang privasi, otonomi, persetujuan yang diinformasikan, dan apakah pengumpulan data memang diperlukan. Prinsip-prinsip di sini tidak bergantung pada perkiraan tertentu mengenai volume data dunia.

Etika data adalah _rambu pengaman yang diperlukan_ bagi ilmu dan rekayasa data, yang membantu kita meminimalkan potensi bahaya dan konsekuensi yang tidak diinginkan. Ilustrasi Gartner tahun 2020 berikut merupakan contoh historis dari perhatian industri terhadap isu-isu ini, bukan ramalan terkini.

![Siklus Hype Gartner untuk AI - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Dalam pelajaran ini, kita akan menjelajahi bidang etika data yang menarik—mulai dari konsep inti dan tantangan, hingga studi kasus dan konsep AI terapan seperti tata kelola—yang membantu membangun budaya etika dalam tim dan organisasi yang bekerja dengan data dan AI.




## Tujuan pembelajaran dan prasyarat

Berangkat dari proses ilmu data pada pelajaran 01 untuk mengidentifikasi pihak yang terdampak, membedakan persoalan etika dari temuan hukum, dan mengusulkan perlindungan praktis. Tidak diperlukan pemrograman atau akun. Contoh historis mengilustrasikan prinsip; contoh tersebut bukan nasihat hukum terkini.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definisi Dasar

Mari mulai dengan memahami terminologi dasar.

Kata "etika" berasal dari [kata Yunani "ethikos"](https://en.wikipedia.org/wiki/Ethics) (dan kata dasarnya "ethos") yang berarti _karakter atau sifat moral_. 

**Etika** berkaitan dengan nilai-nilai bersama dan prinsip moral yang mengatur perilaku kita dalam masyarakat. Etika tidak didasarkan pada hukum, melainkan pada
norma yang diterima secara luas tentang apa yang "benar dan salah". Namun, pertimbangan etis dapat memengaruhi inisiatif tata kelola perusahaan dan peraturan pemerintah yang menciptakan insentif lebih besar untuk mematuhi aturan.

**Etika Data** adalah [cabang etika yang baru](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) yang "mempelajari dan mengevaluasi masalah moral terkait dengan _data, algoritma, dan praktik terkait_". Di sini, **"data"** berfokus pada tindakan terkait pembuatan, pencatatan, kurasi, pemrosesan, penyebaran, pembagian, dan penggunaan, **"algoritma"** berfokus pada AI, agen, pembelajaran mesin, dan robot, sedangkan **"praktik"** berfokus pada topik seperti inovasi yang bertanggung jawab, pemrograman, peretasan, dan kode etik.

**Etika Terapan** adalah [penerapan praktis pertimbangan moral](https://en.wikipedia.org/wiki/Applied_ethics). Ini adalah proses menyelidiki masalah etika dalam _tindakan, produk, dan proses di dunia nyata_, lalu mengambil langkah korektif untuk memastikan semuanya selaras dengan nilai-nilai etika kita.

**Budaya Etika** berkaitan dengan [_penerapan dalam praktik_ etika terapan](https://hbr.org/2019/05/how-to-design-an-ethical-organization) untuk memastikan prinsip dan praktik etika kita diterapkan secara konsisten dan dapat diperluas di seluruh organisasi. Budaya etika yang berhasil menetapkan prinsip etika di seluruh organisasi, memberikan insentif yang bermakna untuk kepatuhan, serta memperkuat norma etika dengan mendorong dan meningkatkan perilaku yang diharapkan di setiap tingkat organisasi.


## Konsep Etika

Di bagian ini, kita akan membahas konsep seperti **nilai-nilai bersama** (prinsip) serta **tantangan etika** (dan masalah) dalam etika data—serta menelaah **studi kasus** yang membantu Anda memahami konsep-konsep ini dalam konteks dunia nyata.

### 1. Prinsip Etika

Setiap strategi etika data dimulai dengan menetapkan _prinsip etika_ —"nilai-nilai bersama" yang menjelaskan perilaku yang dapat diterima dan memandu tindakan yang patuh dalam proyek data dan AI kita. Prinsip ini dapat ditetapkan pada tingkat individu atau tim. Namun, sebagian besar organisasi besar menguraikannya dalam _AI yang etis_ pernyataan misi atau kerangka kerja yang ditetapkan di tingkat perusahaan dan diterapkan secara konsisten di semua tim.

**Contoh:** Pernyataan misi [AI yang Bertanggung Jawab](https://www.microsoft.com/en-us/ai/responsible-ai) Microsoft berbunyi: _"Kami berkomitmen untuk memajukan AI yang didorong oleh prinsip etika dan mengutamakan manusia"_ —dengan mengidentifikasi 6 prinsip etika dalam kerangka kerja di bawah ini:

![AI yang Bertanggung Jawab di Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Mari kita telusuri prinsip-prinsip ini secara singkat. _Transparansi_ dan _akuntabilitas_ adalah nilai-nilai mendasar yang menjadi landasan bagi prinsip-prinsip lainnya—jadi mari kita mulai dari sini:

* [**Akuntabilitas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) membuat para praktisi _bertanggung jawab_ atas operasional data dan AI mereka, serta kepatuhan terhadap prinsip-prinsip etika ini.
* [**Transparansi**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) memastikan tindakan terkait data dan AI _dapat dipahami_ (dan ditafsirkan) oleh pengguna, dengan menjelaskan apa dan mengapa di balik keputusan.
* [**Keadilan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) —berfokus pada memastikan AI memperlakukan _semua orang_ secara adil, dengan menangani bias sosio-teknis sistemik maupun tersirat dalam data dan sistem.
* [**Keandalan dan Keamanan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) —memastikan AI berperilaku _secara konsisten_ sesuai dengan nilai-nilai yang ditetapkan, sekaligus meminimalkan potensi bahaya atau konsekuensi yang tidak diinginkan.
* [**Privasi dan Keamanan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) —berkaitan dengan pemahaman asal-usul data dan pemberian _privasi data serta perlindungan terkait_ kepada pengguna.
* [**Inklusivitas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) —berkaitan dengan merancang solusi AI secara terarah dan menyesuaikannya untuk memenuhi _beragam kebutuhan dan kemampuan manusia_ .

> 🚨 Pikirkan seperti apa pernyataan misi etika data Anda. Jelajahi kerangka kerja AI yang etis dari organisasi lain—berikut contohnya dari [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), dan [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Nilai-nilai bersama apa yang mereka miliki? Bagaimana prinsip-prinsip ini berkaitan dengan produk AI atau industri tempat mereka beroperasi?

### 2. Tantangan Etika

Setelah prinsip etika ditetapkan, langkah berikutnya adalah mengevaluasi tindakan kita terkait data dan AI untuk melihat apakah tindakan tersebut selaras dengan nilai-nilai bersama itu. Pertimbangkan tindakan Anda dalam dua kategori: _pengumpulan data_ dan _perancangan algoritma_. 

Dalam pengumpulan data, tindakan kemungkinan akan melibatkan **data pribadi** atau informasi yang dapat mengidentifikasi seseorang (PII) milik individu yang masih hidup dan dapat diidentifikasi. Ini mencakup [beragam unsur data nonpribadi](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) yang _secara kolektif_ mengidentifikasi seseorang. Tantangan etika dapat berkaitan dengan _privasi data_, _kepemilikan data_, serta topik terkait seperti _persetujuan yang diinformasikan_ dan _hak kekayaan intelektual_ bagi pengguna.

Dalam perancangan algoritma, tindakan akan melibatkan pengumpulan dan kurasi **kumpulan data**, lalu menggunakannya untuk melatih dan menerapkan **model data** yang memprediksi hasil atau mengotomatiskan keputusan dalam konteks dunia nyata. Tantangan etika dapat timbul dari _bias kumpulan data_, _masalah kualitas data_ , _ketidakadilan_ , dan _representasi yang keliru_ dalam algoritma—termasuk sejumlah masalah yang bersifat sistemik.

Dalam kedua kasus tersebut, tantangan etika menunjukkan area tempat tindakan kita mungkin bertentangan dengan nilai-nilai bersama. Untuk mendeteksi, mengurangi, meminimalkan, atau menghilangkan masalah ini, kita perlu mengajukan pertanyaan moral "ya/atau tidak" terkait tindakan kita, lalu mengambil langkah korektif sesuai kebutuhan. Mari kita lihat beberapa tantangan etika dan pertanyaan moral yang ditimbulkannya:


#### 2.1 Kepemilikan Data

Pengumpulan data sering melibatkan data pribadi yang dapat mengidentifikasi subjek data. [Kepemilikan data](https://permission.io/blog/data-ownership) berkaitan dengan _kendali_ dan [_hak pengguna_](https://permission.io/blog/data-ownership) terkait pembuatan, pemrosesan, dan penyebaran data. 

Pertanyaan moral yang perlu kita ajukan adalah: 

 * Siapa pemilik data? (pengguna atau organisasi)
 * Hak apa yang dimiliki subjek data? (misalnya: akses, penghapusan, portabilitas)
 * Hak apa yang dimiliki organisasi? (misalnya: memperbaiki ulasan pengguna yang berniat jahat)

#### 2.2 Persetujuan yang Diinformasikan

[Persetujuan yang diinformasikan](https://legaldictionary.net/informed-consent/) mendefinisikan tindakan pengguna yang menyetujui suatu tindakan (seperti pengumpulan data) dengan _pemahaman penuh_ atas fakta terkait, termasuk tujuan, potensi risiko, dan alternatif. 

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah pengguna (sebagai subjek data) memberikan izin untuk pengambilan dan penggunaan data?
 * Apakah pengguna memahami tujuan pengambilan data tersebut?
 * Apakah pengguna memahami potensi risiko dari partisipasi mereka?

#### 2.3 Kekayaan Intelektual

[Kekayaan intelektual](https://en.wikipedia.org/wiki/Intellectual_property) mengacu pada ciptaan tak berwujud yang dihasilkan dari inisiatif manusia, yang mungkin _memiliki nilai ekonomi_ bagi individu atau perusahaan. 

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah data yang dikumpulkan memiliki nilai ekonomi bagi pengguna atau perusahaan?
 * Apakah **pengguna** memiliki hak kekayaan intelektual atas hal ini?
 * Apakah **organisasi** memiliki hak kekayaan intelektual atas hal ini?
 * Jika hak-hak ini ada, bagaimana kita melindunginya?

#### 2.4 Privasi Data

[Privasi data](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) atau privasi informasi mengacu pada terjaganya privasi pengguna dan perlindungan identitas pengguna terkait informasi yang dapat mengidentifikasi seseorang. 

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah (data pribadi) pengguna diamankan dari peretasan dan kebocoran?
 * Apakah data pengguna hanya dapat diakses oleh pengguna dan dalam konteks yang berwenang?
 * Apakah anonimitas pengguna tetap terjaga saat data dibagikan atau disebarkan?
 * Dapatkah seseorang diidentifikasi kembali dengan menghubungkan kumpulan data ini dengan informasi lain?


#### 2.5 Hak untuk Dilupakan

Hak [untuk Dilupakan](https://en.wikipedia.org/wiki/Right_to_be_forgotten) atau [Hak untuk Menghapus](https://www.gdpreu.org/right-to-be-forgotten/) memberikan perlindungan data pribadi tambahan bagi pengguna. Secara khusus, hak ini memberi pengguna hak untuk meminta penghapusan data pribadi dari pencarian Internet dan lokasi lainnya, _dalam keadaan tertentu_ —sehingga mereka dapat memulai kembali kehidupan daring tanpa tindakan masa lalu digunakan untuk merugikan mereka.

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah sistem memungkinkan subjek data meminta penghapusan?
 * Haruskah pencabutan persetujuan pengguna memicu penghapusan otomatis?
 * Apakah data dikumpulkan tanpa persetujuan atau melalui cara yang melanggar hukum?
 * Apakah kita mematuhi peraturan pemerintah tentang privasi data?


#### 2.6 Bias Kumpulan Data

Bias Kumpulan Data atau [Bias Pengumpulan](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) berkaitan dengan pemilihan _subset yang tidak representatif_ dari data untuk pengembangan algoritma, sehingga berpotensi menimbulkan ketidakadilan pada hasil bagi beragam kelompok. Jenis bias mencakup bias pemilihan atau pengambilan sampel, bias sukarelawan, dan bias instrumen. 

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah kita merekrut kelompok subjek data yang representatif?
 * Apakah kita menguji kumpulan data yang dikumpulkan atau dikurasi untuk menemukan berbagai bias?
 * Dapatkah kita mengurangi atau menghapus bias yang ditemukan?

#### 2.7 Kualitas Data

[Kualitas Data](https://lakefs.io/data-quality-testing/) meninjau validitas kumpulan data yang dikurasi dan digunakan untuk mengembangkan algoritma kita, dengan memeriksa apakah fitur dan catatan memenuhi persyaratan tingkat akurasi dan konsistensi yang dibutuhkan untuk tujuan AI kita.

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah kita menangkap _fitur_ yang valid untuk kasus penggunaan kita?
 * Apakah data ditangkap _secara konsisten_ dari berbagai sumber data?
 * Apakah kumpulan data _lengkap_ untuk beragam kondisi atau skenario?
 * Apakah informasi ditangkap _secara akurat_ dalam mencerminkan kenyataan?

#### 2.8 Keadilan Algoritma

[Keadilan Algoritma](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) memeriksa apakah rancangan algoritma secara sistematis mendiskriminasi subkelompok tertentu dari subjek data sehingga menimbulkan [potensi bahaya](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) dalam _alokasi_ (ketika sumber daya ditolak atau tidak diberikan kepada kelompok tersebut) serta _kualitas layanan_ (ketika AI tidak seakurat bagi beberapa subkelompok dibandingkan subkelompok lainnya). 

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah kita mengevaluasi akurasi model pada beragam subkelompok dan kondisi?
 * Apakah kita meneliti sistem untuk menemukan potensi bahaya (misalnya, stereotip)?
 * Dapatkah kita merevisi data atau melatih ulang model untuk mengurangi bahaya yang teridentifikasi?

Jelajahi sumber daya seperti [daftar periksa Keadilan AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) untuk mempelajari lebih lanjut.

#### 2.9 Representasi yang Keliru

[Representasi Data yang Keliru](https://www.sciencedirect.com/topics/computer-science/misrepresentation) berkaitan dengan pertanyaan apakah kita menyampaikan wawasan dari data yang dilaporkan secara jujur dengan cara menyesatkan demi mendukung narasi yang diinginkan. 

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah kita melaporkan data yang tidak lengkap atau tidak akurat?
 * Apakah kita memvisualisasikan data dengan cara yang mendorong kesimpulan menyesatkan?
 * Apakah kita menggunakan teknik statistik selektif untuk memanipulasi hasil?
 * Adakah penjelasan alternatif yang mungkin menghasilkan kesimpulan berbeda?

#### 2.10 Pilihan Bebas

Ilusi [Pilihan Bebas](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) terjadi ketika "arsitektur pilihan" sistem menggunakan algoritma pengambilan keputusan untuk mengarahkan orang pada hasil yang diinginkan, sambil seolah-olah memberi mereka pilihan dan kendali. Hal-hal ini, yaitu [pola gelap](https://www.darkpatterns.org/) dapat menimbulkan kerugian sosial dan ekonomi bagi pengguna. Karena keputusan pengguna memengaruhi profil perilaku, tindakan ini berpotensi mengarahkan pilihan di masa mendatang yang dapat memperbesar atau memperluas dampak kerugian tersebut.

Pertanyaan yang perlu ditelaah di sini adalah:

 * Apakah pengguna memahami implikasi dari pilihan tersebut?
 * Apakah pengguna mengetahui adanya (pilihan alternatif) serta kelebihan dan kekurangan masing-masing?
 * Dapatkah pengguna membatalkan pilihan yang diotomatiskan atau dipengaruhi di kemudian hari?

### 3. Studi Kasus

Untuk menempatkan tantangan etika ini dalam konteks dunia nyata, kita dapat melihat studi kasus yang menyoroti potensi bahaya dan dampaknya terhadap individu dan masyarakat ketika pelanggaran etika semacam ini diabaikan. 

Berikut beberapa contohnya:

| Tantangan Etika | Studi Kasus  | 
|--- |--- |
| **Persetujuan Berdasarkan Informasi** | 1972 - [Tuskegee Syphilis Study](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Pria Afrika-Amerika yang berpartisipasi dalam studi dijanjikan layanan kesehatan gratis _tetapi ditipu_ oleh para peneliti yang tidak memberi tahu para peserta tentang diagnosis mereka atau ketersediaan pengobatan. Banyak peserta meninggal, dan pasangan atau anak mereka terdampak; studi ini berlangsung selama 40 tahun. | 
| **Privasi Data** |  2007 - [hadiah data Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) memberikan kepada para peneliti _10 juta peringkat film yang dianonimkan dari 50 ribu pelanggan_ untuk membantu meningkatkan algoritme rekomendasi. Namun, para peneliti dapat mencocokkan data anonim dengan data yang dapat mengidentifikasi seseorang dalam _kumpulan data eksternal_ (misalnya, komentar IMDb) - yang secara efektif "membuka anonimitas" beberapa pelanggan Netflix.|
| **Bias Pengumpulan**  | 2013 - Kota Boston [mengembangkan Street Bump](https://www.boston.gov/transportation/street-bump), aplikasi yang memungkinkan warga melaporkan jalan berlubang sehingga kota memperoleh data jalan yang lebih baik untuk menemukan dan memperbaiki masalah. Namun, [orang berpenghasilan rendah memiliki akses yang lebih terbatas ke mobil dan ponsel](https://hbr.org/2013/04/the-hidden-biases-in-big-data), sehingga masalah jalan di lingkungan mereka tidak terdeteksi oleh aplikasi ini. Pengembang bekerja sama dengan akademisi untuk menangani masalah _akses yang setara dan kesenjangan digital_ demi keadilan. |
| **Keadilan Algoritmik** | 2018 - Studi [Gender Shades](http://gendershades.org/overview.html) mengukur perbedaan tingkat kesalahan pada kelompok warna kulit dan gender biner yang dievaluasi dalam sistem klasifikasi komersial. Keluhan terpisah mengenai Apple Card pada 2019 menimbulkan kekhawatiran tentang keadilan; [penyelidikan regulator New York pada 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) tidak **menemukan** bukti diskriminasi yang melanggar hukum, tetapi mengidentifikasi kekurangan dalam transparansi dan layanan pelanggan. Bedakan antara tuduhan, disparitas yang terukur, dan temuan hukum. |
| **Penyajian Data yang Menyesatkan** | 2020 - [Departemen Kesehatan Masyarakat Georgia merilis grafik COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) yang tampak menyesatkan warga mengenai tren kasus terkonfirmasi karena sumbu x disusun tidak secara kronologis. Hal ini menunjukkan penyajian yang menyesatkan melalui manipulasi visualisasi. |
| **Ilusi Kebebasan Memilih** | 2020 - Aplikasi pembelajaran [ABCmouse membayar $10 juta dolar untuk menyelesaikan pengaduan FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) yang menyebutkan bahwa orang tua terjebak membayar langganan yang tidak dapat mereka batalkan. Ini menunjukkan pola gelap dalam arsitektur pilihan, yang mendorong pengguna ke pilihan yang berpotensi merugikan. |
| **Privasi Data & Hak Pengguna** | 2021 - Pemberitaan tentang [data Facebook yang terekspos milik lebih dari 530 juta pengguna](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) memunculkan pertanyaan tentang pemberitahuan dan transparansi. Hal ini bukan penyebab dari penyelesaian terpisah terkait privasi FTC sebesar [2019 $5 miliar dolar](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Bedakan antara peristiwa yang terdokumentasi, temuan hukum, dan penilaian etis Anda. |

Ingin menjelajahi lebih banyak studi kasus? Lihat sumber-sumber berikut:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - dilema etika di berbagai industri. 
* [Kursus Etika Ilmu Data](https://www.coursera.org/learn/data-science-ethics#syllabus) - membahas studi kasus penting.
* [Saat Ada yang Tidak Beres](https://deon.drivendata.org/examples/) - daftar periksa Deon dengan berbagai contoh

> 🚨 Pikirkan studi kasus yang pernah Anda lihat—pernahkah Anda mengalami atau terdampak tantangan etika serupa dalam hidup Anda? Dapatkah Anda memikirkan setidaknya satu studi kasus lain yang menggambarkan salah satu tantangan etika yang kita bahas di bagian ini?

## Etika Terapan

Kita telah membahas konsep dan tantangan etika, serta studi kasus dalam konteks dunia nyata. Namun, bagaimana kita mulai _menerapkan_ prinsip dan praktik etika dalam proyek kita? Dan bagaimana kita _mengoperasionalkan_ praktik-praktik ini demi tata kelola yang lebih baik? Mari kita lihat beberapa solusi nyata: 

### 1. Kode Profesional

Kode profesional merupakan salah satu pilihan bagi organisasi untuk "mendorong" anggotanya mendukung prinsip etika dan pernyataan misi mereka. Kode ini adalah _pedoman moral_ untuk perilaku profesional, yang membantu karyawan atau anggota mengambil keputusan sesuai dengan prinsip organisasi mereka. Keberhasilannya bergantung pada kepatuhan sukarela para anggota; namun, banyak organisasi memberikan penghargaan dan sanksi tambahan untuk mendorong kepatuhan.

Contohnya meliputi:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Kode Etik
 * [Asosiasi Ilmu Data](http://datascienceassn.org/code-of-conduct.html) Kode Perilaku (dibuat pada 2013)
 * [Kode Etik dan Perilaku Profesional ACM](https://www.acm.org/code-of-ethics) (sejak 1993)

> 🚨 Apakah Anda tergabung dalam organisasi profesional di bidang teknik atau ilmu data? Kunjungi situsnya untuk melihat apakah mereka menetapkan kode etik profesional. Apa yang dikatakannya tentang prinsip etika mereka? Bagaimana mereka "mendorong" anggota untuk mematuhi kode tersebut?

### 2. Daftar Periksa Etika

Meskipun kode profesional menetapkan _perilaku etis_ yang diwajibkan bagi para praktisi, kode tersebut [memiliki keterbatasan yang diketahui](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) dalam penegakannya, terutama dalam proyek berskala besar. Sebagai gantinya, banyak pakar ilmu data [menganjurkan penggunaan daftar periksa](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), yang dapat **menghubungkan prinsip dengan praktik** secara lebih deterministik dan mudah ditindaklanjuti. 

Daftar periksa mengubah pertanyaan menjadi tugas "ya/atau tidak" yang dapat dioperasionalkan dan dilacak sebagai bagian dari alur kerja standar untuk merilis produk. 

Contohnya meliputi:

 * [Deon](https://deon.drivendata.org/) - daftar periksa etika data untuk keperluan umum yang disusun berdasarkan [rekomendasi industri](https://deon.drivendata.org/#checklist-citations) serta dilengkapi alat baris perintah agar mudah diintegrasikan.
 * [Daftar Periksa Audit Privasi](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - memberikan panduan umum untuk praktik penanganan informasi dari perspektif paparan hukum dan sosial.
 * [Daftar Periksa Keadilan AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - dibuat oleh praktisi AI untuk mendukung penerapan dan integrasi pemeriksaan keadilan dalam siklus pengembangan AI.
 * [22 pertanyaan tentang etika dalam data dan AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - kerangka kerja yang lebih terbuka dan disusun untuk penelusuran awal isu etika dalam konteks desain, implementasi, dan organisasi.

### 3. Regulasi Etika

Etika berkaitan dengan penetapan nilai bersama dan melakukan hal yang benar _secara sukarela_. **Kepatuhan** berarti _mematuhi hukum_ jika dan di mana hal itu ditetapkan. **Tata kelola** secara luas mencakup semua cara organisasi beroperasi untuk menegakkan prinsip etika dan mematuhi hukum yang berlaku.

Saat ini, tata kelola dalam organisasi memiliki dua bentuk. Pertama, tata kelola berkaitan dengan penetapan prinsip **AI yang etis** dan penerapan praktik untuk mengoperasionalkan prinsip tersebut di seluruh proyek terkait AI dalam organisasi. Kedua, tata kelola berkaitan dengan kepatuhan terhadap semua **peraturan perlindungan data** yang diwajibkan pemerintah di wilayah tempat organisasi beroperasi.

Contoh peraturan perlindungan data dan privasi:

 * `1974`, [Undang-Undang Privasi AS](https://www.justice.gov/opcl/privacy-act-1974) - mengatur _pemerintah federal._ dalam mengumpulkan, menggunakan, dan mengungkapkan informasi pribadi.
 * `1996`, [Undang-Undang Portabilitas dan Akuntabilitas Asuransi Kesehatan AS (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - melindungi data kesehatan pribadi.
 * `1998`, [Undang-Undang Perlindungan Privasi Daring Anak AS (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - melindungi privasi data anak-anak di bawah usia 13 tahun.
 * `2018`, [Peraturan Perlindungan Data Umum (GDPR)](https://gdpr-info.eu/) - memberikan hak kepada pengguna serta perlindungan data dan privasi.
 * `2018`, [Undang-Undang Privasi Konsumen California (CCPA)](https://www.oag.ca.gov/privacy/ccpa) memberi konsumen lebih banyak _hak_ atas (data) pribadi mereka.
 * `2021`, Undang-Undang Tiongkok tentang [Perlindungan Informasi Pribadi](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) disahkan dan mulai berlaku pada 1 November 2021. Ini adalah tonggak sejarah, bukan rangkuman semua kewajiban yang berlaku saat ini. Periksa undang-undang dan panduan regulator yang berlaku sesuai yurisdiksi dan tanggal Anda.

> 🚨 Uni Eropa menetapkan GDPR (Peraturan Perlindungan Data Umum) tetap menjadi salah satu peraturan privasi data paling berpengaruh hingga kini. Tahukah Anda bahwa peraturan ini juga menetapkan [8 hak pengguna](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) untuk melindungi privasi digital dan data pribadi warga? Pelajari apa saja hak tersebut dan mengapa hak-hak itu penting.


### 4. Budaya Etika

Perlu diketahui bahwa masih ada kesenjangan tak berwujud antara _kepatuhan_ (—melakukan secukupnya untuk memenuhi "bunyi hukum"—) dan menangani [masalah sistemik](https://www.coursera.org/learn/data-science-ethics/home/week/4) (seperti kekakuan, asimetri informasi, dan ketidakadilan distribusional) yang dapat mempercepat penggunaan AI sebagai senjata. 

Untuk menangani hal tersebut, diperlukan [pendekatan kolaboratif untuk membentuk budaya etika](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) yang membangun keterikatan emosional dan nilai-nilai bersama yang konsisten _di seluruh organisasi_ dalam industri. Hal ini menuntut [budaya etika data yang lebih terlembaga](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) di dalam organisasi—yang memungkinkan _siapa pun_ untuk [menarik tali Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (guna mengangkat kekhawatiran etika sejak awal proses) serta menjadikan _penilaian etis_ (misalnya, dalam perekrutan) sebagai kriteria inti dalam pembentukan tim proyek AI.

---

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Tinjauan & Belajar Mandiri 

Kursus dan buku membantu memahami konsep dan tantangan etika utama, sedangkan studi kasus dan alat bantu mendukung penerapan praktik etika dalam konteks dunia nyata. Berikut beberapa sumber untuk memulai.

* [Pembelajaran Mesin untuk Pemula](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - pelajaran tentang keadilan dari Microsoft.
* [Prinsip AI yang Bertanggung Jawab](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - jalur pembelajaran gratis dari Microsoft Learn.
* [Etika dan Ilmu Data](https://resources.oreilly.com/examples/0636920203964) - EBook O'Reilly (M. Loukides, H. Mason dkk.)
* [Etika Ilmu Data](https://www.coursera.org/learn/data-science-ethics#syllabus) - kursus daring dari University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - studi kasus dari University of Texas.

## Tugas

[Tulis Studi Kasus Etika Data](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->