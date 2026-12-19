# Pengenalan kepada Etika Data

|![ Nota sketsa oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etika Sains Data - _Nota sketsa oleh [@nitya](https://twitter.com/nitya)_ |

---

Kita semua ialah warga data yang hidup dalam dunia yang didigitalkan dengan data.

Pasaran data membolehkan organisasi bertukar-tukar set data. Sebagai **Pembangun Aplikasi**, kita boleh menyepadukan cerapan berasaskan data dan automasi berasaskan algoritma ke dalam pengalaman pengguna, tetapi ketersediaan tidak bermakna kita mendapat kebenaran, kualiti atau kesesuaian. Kita juga perlu mempertimbangkan potensi mudarat apabila algoritma digunakan secara meluas.

Bagi **Saintis Data**, koleksi besar data peribadi dan tingkah laku memungkinkan pemprofilan terperinci. Profil sedemikian boleh mempengaruhi keputusan tanpa orang ramai memahami caranya. Hal ini menimbulkan persoalan tentang privasi, autonomi, persetujuan termaklum dan sama ada pengumpulan data itu benar-benar perlu. Prinsip di sini tidak bergantung pada ramalan tertentu tentang jumlah data global.

Etika data ialah _perlindungan yang diperlukan_ untuk sains data dan kejuruteraan, yang membantu kita meminimumkan potensi mudarat dan akibat yang tidak diingini. Ilustrasi Gartner 2020 berikut ialah contoh sejarah minat industri terhadap isu ini, bukannya ramalan semasa.

![Kitaran Hype Gartner untuk AI - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Dalam pelajaran ini, kita akan meneroka bidang etika data yang menarik — daripada konsep teras dan cabaran kepada kajian kes dan konsep AI gunaan seperti tadbir urus — yang membantu membina budaya etika dalam pasukan dan organisasi yang menggunakan data dan AI.




## Objektif pembelajaran dan prasyarat

Bina berdasarkan proses sains data dalam pelajaran 01 untuk mengenal pasti pihak yang terjejas, membezakan kebimbangan etika daripada penemuan undang-undang, dan mencadangkan langkah perlindungan praktikal. Tiada pengaturcaraan atau akaun diperlukan. Contoh sejarah menggambarkan prinsip; contoh tersebut bukan nasihat undang-undang semasa.

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definisi Asas

Mari kita mulakan dengan memahami istilah asas.

Perkataan "etika" berasal daripada [perkataan Yunani "ethikos"](https://en.wikipedia.org/wiki/Ethics) (dan akar katanya, "ethos") yang bermaksud _watak atau sifat moral_. 

**Etika** berkaitan dengan nilai bersama dan prinsip moral yang mengawal tingkah laku kita dalam masyarakat. Etika tidak berasaskan undang-undang, tetapi pada
norma yang diterima umum tentang perkara yang "betul berbanding salah". Walau bagaimanapun, pertimbangan etika boleh mempengaruhi inisiatif tadbir urus korporat dan peraturan kerajaan yang mewujudkan lebih banyak insentif untuk pematuhan.

**Etika Data** ialah [cabang etika yang baharu](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) yang "mengkaji dan menilai masalah moral berkaitan dengan _data, algoritma dan amalan yang berkaitan_". Di sini, **"data"** merangkumi tindakan berkaitan penjanaan, perekodan, pengurusan, pemprosesan, penyebaran, perkongsian dan penggunaan, **"algoritma"** merangkumi AI, ejen, pembelajaran mesin dan robot, manakala **"amalan"** merangkumi topik seperti inovasi bertanggungjawab, pengaturcaraan, penggodaman dan kod etika.

**Etika Gunaan** ialah [penerapan praktikal pertimbangan moral](https://en.wikipedia.org/wiki/Applied_ethics). Ini ialah proses menyiasat isu etika dalam _tindakan, produk dan proses dunia sebenar_, kemudian mengambil langkah pembetulan supaya semuanya selaras dengan nilai etika kita.

**Budaya Etika** berkaitan dengan [_menerapkan_ etika gunaan](https://hbr.org/2019/05/how-to-design-an-ethical-organization) untuk memastikan prinsip dan amalan etika kita diterima pakai secara konsisten dan berskala di seluruh organisasi. Budaya etika yang berjaya mentakrifkan prinsip etika pada seluruh organisasi, menyediakan insentif bermakna untuk pematuhan, dan mengukuhkan norma etika dengan menggalakkan serta memperluas tingkah laku yang diingini pada setiap peringkat organisasi.


## Konsep Etika

Dalam bahagian ini, kita akan membincangkan konsep seperti **nilai bersama** (prinsip) dan **cabaran etika** (masalah) dalam etika data — dan meneroka **kajian kes** yang membantu anda memahami konsep ini dalam konteks dunia sebenar.

### 1. Prinsip Etika

Setiap strategi etika data bermula dengan mentakrifkan _prinsip etika_ — "nilai bersama" yang menerangkan tingkah laku yang boleh diterima dan membimbing tindakan yang patuh dalam projek data dan AI kita. Anda boleh mentakrifkannya pada peringkat individu atau pasukan. Walau bagaimanapun, kebanyakan organisasi besar menggariskannya dalam _AI beretika_ pernyataan misi atau rangka kerja yang ditakrifkan pada peringkat korporat dan dikuatkuasakan secara konsisten merentas semua pasukan.

**Contoh:** Pernyataan misi [AI Bertanggungjawab](https://www.microsoft.com/en-us/ai/responsible-ai) Microsoft berbunyi: _"Kami komited terhadap kemajuan AI yang dipacu oleh prinsip etika yang mengutamakan manusia"_ — mengenal pasti 6 prinsip etika dalam rangka kerja di bawah:

![AI Bertanggungjawab di Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Mari kita terokai prinsip ini secara ringkas. _Ketelusan_ dan _akauntabiliti_ merupakan nilai asas yang mendasari prinsip lain — jadi mari kita mulakan dengan kedua-duanya:

* [**Akauntabiliti**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) menjadikan pengamal _bertanggungjawab_ atas operasi data dan AI mereka serta pematuhan kepada prinsip etika ini.
* [**Ketelusan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) memastikan tindakan berkaitan data dan AI _dapat difahami_ (boleh ditafsirkan) oleh pengguna, dengan menerangkan perkara yang dilakukan dan sebab di sebalik keputusan.
* [**Kesaksamaan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) — menumpukan pada memastikan AI melayan _semua orang_ secara adil, dengan menangani sebarang bias sosio-teknikal yang bersifat sistemik atau tersirat dalam data dan sistem.
* [**Kebolehpercayaan dan Keselamatan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — memastikan AI berkelakuan _secara konsisten_ selaras dengan nilai yang ditetapkan, sambil meminimumkan potensi mudarat atau akibat yang tidak diingini.
* [**Privasi dan Keselamatan**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — berkaitan dengan memahami asal usul data serta menyediakan _privasi data dan perlindungan berkaitan_ kepada pengguna.
* [**Keterangkuman**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — berkaitan dengan mereka bentuk penyelesaian AI secara terancang dan menyesuaikannya untuk memenuhi _pelbagai keperluan dan_ keupayaan manusia.

> 🚨 Fikirkan pernyataan misi etika data anda. Terokai rangka kerja AI beretika daripada organisasi lain — berikut ialah contoh daripada [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), dan [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Apakah nilai bersama yang sama-sama dimiliki oleh organisasi tersebut? Bagaimanakah prinsip ini berkaitan dengan produk AI atau industri yang diceburi?

### 2. Cabaran Etika

Setelah prinsip etika ditetapkan, langkah seterusnya ialah menilai tindakan kita berkaitan data dan AI untuk melihat sama ada tindakan tersebut selaras dengan nilai bersama itu. Fikirkan tindakan anda dalam dua kategori: _pengumpulan data_ dan _reka bentuk algoritma_. 

Dalam pengumpulan data, tindakan berkemungkinan melibatkan **data peribadi** atau maklumat pengenalpastian peribadi (PII) bagi individu hidup yang boleh dikenal pasti. Ini termasuk [pelbagai item data bukan peribadi](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) yang _secara gabungan_ mengenal pasti seseorang individu. Cabaran etika boleh berkaitan dengan _privasi data_, _pemilikan data_, dan topik berkaitan seperti _persetujuan termaklum_ serta _hak harta intelek_ pengguna.

Dalam reka bentuk algoritma, tindakan melibatkan pengumpulan dan pengurusan **set data**, kemudian menggunakannya untuk melatih dan melaksanakan **model data** yang meramalkan hasil atau mengautomatikkan keputusan dalam konteks dunia sebenar. Cabaran etika boleh timbul daripada _bias set data_, _isu kualiti data_ , _ketidakadilan_ serta _salah gambaran_ dalam algoritma — termasuk sesetengah isu yang bersifat sistemik.

Dalam kedua-dua kes, cabaran etika menunjukkan bidang yang tindakannya mungkin bercanggah dengan nilai bersama kita. Untuk mengesan, mengurangkan, meminimumkan atau menghapuskan kebimbangan ini, kita perlu mengemukakan soalan moral "ya/atau tidak" berkaitan tindakan kita, kemudian mengambil langkah pembetulan apabila perlu. Mari kita lihat beberapa cabaran etika dan soalan moral yang ditimbulkannya:


#### 2.1 Pemilikan Data

Pengumpulan data sering melibatkan data peribadi yang boleh mengenal pasti subjek data. [Pemilikan data](https://permission.io/blog/data-ownership) berkaitan dengan _kawalan_ dan [_hak pengguna_](https://permission.io/blog/data-ownership) yang berkaitan dengan penciptaan, pemprosesan dan penyebaran data. 

Soalan moral yang perlu kita kemukakan ialah: 

 * Siapakah pemilik data? (pengguna atau organisasi)
 * Apakah hak yang dimiliki oleh subjek data? (cth.: akses, pemadaman, keboleh alihan)
 * Apakah hak yang dimiliki oleh organisasi? (cth.: membetulkan ulasan pengguna yang berniat jahat)

#### 2.2 Persetujuan Termaklum

[Persetujuan termaklum](https://legaldictionary.net/informed-consent/) mentakrifkan tindakan pengguna yang bersetuju dengan sesuatu tindakan (seperti pengumpulan data) dengan _pemahaman penuh_ tentang fakta yang berkaitan, termasuk tujuan, potensi risiko dan pilihan lain. 

Soalan yang perlu diterokai di sini ialah:

 * Adakah pengguna (subjek data) memberikan kebenaran untuk pengumpulan dan penggunaan data?
 * Adakah pengguna memahami tujuan pengumpulan data tersebut?
 * Adakah pengguna memahami potensi risiko daripada penyertaan mereka?

#### 2.3 Harta Intelek

[Harta intelek](https://en.wikipedia.org/wiki/Intellectual_property) merujuk kepada ciptaan tidak ketara hasil usaha manusia yang mungkin _mempunyai nilai ekonomi_ kepada individu atau perniagaan. 

Soalan yang perlu diterokai di sini ialah:

 * Adakah data yang dikumpulkan mempunyai nilai ekonomi kepada pengguna atau perniagaan?
 * Adakah **pengguna** mempunyai hak harta intelek dalam hal ini?
 * Adakah **organisasi** mempunyai hak harta intelek dalam hal ini?
 * Jika hak ini wujud, bagaimanakah kita melindunginya?

#### 2.4 Privasi Data

[Privasi data](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) atau privasi maklumat merujuk kepada pemeliharaan privasi pengguna dan perlindungan identiti pengguna berhubung dengan maklumat pengenalpastian peribadi. 

Soalan yang perlu diterokai di sini ialah:

 * Adakah (data peribadi) pengguna dilindungi daripada penggodaman dan kebocoran?
 * Adakah data pengguna hanya boleh diakses oleh pengguna dan dalam konteks yang dibenarkan?
 * Adakah kerahsiaan identiti pengguna dikekalkan apabila data dikongsi atau disebarkan?
 * Bolehkah seseorang dikenal pasti semula dengan memautkan set data ini kepada maklumat lain?


#### 2.5 Hak untuk Dilupakan

Hak untuk [Dilupakan](https://en.wikipedia.org/wiki/Right_to_be_forgotten) atau [Hak untuk Pemadaman](https://www.gdpreu.org/right-to-be-forgotten/) memberikan perlindungan data peribadi tambahan kepada pengguna. Secara khusus, hak ini memberikan pengguna hak untuk meminta pemadaman atau penghapusan data peribadi daripada carian Internet dan tempat lain, _dalam keadaan tertentu_ — membolehkan mereka memulakan semula kehidupan dalam talian tanpa tindakan lampau digunakan untuk menghukum mereka.

Soalan yang perlu diterokai di sini ialah:

 * Adakah sistem membolehkan subjek data meminta pemadaman?
 * Patutkah penarikan balik persetujuan pengguna mencetuskan pemadaman automatik?
 * Adakah data dikumpulkan tanpa persetujuan atau melalui cara yang menyalahi undang-undang?
 * Adakah kita mematuhi peraturan kerajaan berkenaan privasi data?


#### 2.6 Bias Set Data

Set data atau [Bias Pengumpulan](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) berkaitan dengan pemilihan _subset data yang tidak mewakili_ untuk pembangunan algoritma, yang berpotensi mewujudkan ketidakadilan dalam hasil bagi pelbagai kumpulan. Jenis bias termasuk bias pemilihan atau pensampelan, bias sukarelawan dan bias instrumen. 

Soalan yang perlu diterokai di sini ialah:

 * Adakah kita merekrut kumpulan subjek data yang mewakili populasi?
 * Adakah kita menguji set data yang dikumpulkan atau diurus untuk mengesan pelbagai bias?
 * Bolehkah kita mengurangkan atau menghapuskan sebarang bias yang ditemui?

#### 2.7 Kualiti Data

[Kualiti Data](https://lakefs.io/data-quality-testing/) menilai kesahihan set data terurus yang digunakan untuk membangunkan algoritma kita, dengan memeriksa sama ada ciri dan rekod memenuhi keperluan tahap ketepatan dan konsistensi yang diperlukan untuk tujuan AI kita.

Soalan yang perlu diterokai di sini ialah:

 * Adakah kita merekodkan _ciri_ yang sah untuk kes penggunaan kita?
 * Adakah data direkodkan _secara konsisten_ merentas pelbagai sumber data?
 * Adakah set data itu _lengkap_ untuk pelbagai keadaan atau senario?
 * Adakah maklumat direkodkan _dengan tepat_ dalam menggambarkan realiti?

#### 2.8 Kesaksamaan Algoritma

[Kesaksamaan Algoritma](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) menilai sama ada reka bentuk algoritma secara sistematik mendiskriminasi subkumpulan subjek data tertentu sehingga menyebabkan [potensi mudarat](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) dalam _pengagihan_ (apabila sumber tidak diberikan atau ditahan daripada kumpulan tersebut) dan _kualiti perkhidmatan_ (apabila AI kurang tepat untuk sesetengah subkumpulan berbanding subkumpulan lain). 

Soalan yang perlu diterokai di sini ialah:

 * Adakah kita menilai ketepatan model bagi pelbagai subkumpulan dan keadaan?
 * Adakah kita meneliti sistem untuk mengesan potensi mudarat (cth., stereotaip)?
 * Bolehkah kita menyemak semula data atau melatih semula model untuk mengurangkan mudarat yang dikenal pasti?

Terokai sumber seperti [Senarai semak Kesaksamaan AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) untuk mengetahui lebih lanjut.

#### 2.9 Salah Gambaran

[Salah Gambaran Data](https://www.sciencedirect.com/topics/computer-science/misrepresentation) berkaitan dengan persoalan sama ada kita menyampaikan cerapan daripada data yang dilaporkan dengan jujur secara mengelirukan demi menyokong naratif yang dikehendaki. 

Soalan yang perlu diterokai di sini ialah:

 * Adakah kita melaporkan data yang tidak lengkap atau tidak tepat?
 * Adakah kita menggambarkan data dengan cara yang mendorong kesimpulan yang mengelirukan?
 * Adakah kita menggunakan teknik statistik terpilih untuk memanipulasi hasil?
 * Adakah terdapat penjelasan alternatif yang mungkin memberikan kesimpulan berbeza?

#### 2.10 Pilihan Bebas

Ilusi [Pilihan Bebas](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) berlaku apabila "seni bina pilihan" sistem menggunakan algoritma pembuatan keputusan untuk mendorong orang ramai ke arah hasil yang diutamakan sambil kelihatan memberikan mereka pilihan dan kawalan. Corak [gelap](https://www.darkpatterns.org/) ini boleh menyebabkan kemudaratan sosial dan ekonomi kepada pengguna. Oleh sebab keputusan pengguna mempengaruhi profil tingkah laku, tindakan ini berpotensi mempengaruhi pilihan pada masa hadapan yang boleh memperbesar atau melanjutkan kesan mudarat tersebut.

Soalan yang perlu diterokai di sini ialah:

 * Adakah pengguna memahami implikasi pilihan yang dibuat?
 * Adakah pengguna menyedari (pilihan alternatif) serta kelebihan dan kekurangan setiap pilihan?
 * Bolehkah pengguna membatalkan pilihan automatik atau pilihan yang dipengaruhi kemudian?

### 3. Kajian Kes

Untuk meletakkan cabaran etika ini dalam konteks dunia sebenar, kita boleh meneliti kajian kes yang menonjolkan potensi kemudaratan dan akibat terhadap individu dan masyarakat apabila pelanggaran etika seperti ini diabaikan. 

Berikut beberapa contoh:

| Cabaran Etika | Kajian Kes  | 
|--- |--- |
| **Persetujuan Termaklum** | 1972 - [Kajian Sifilis Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Lelaki Afrika-Amerika yang menyertai kajian itu dijanjikan rawatan perubatan percuma _tetapi ditipu_ oleh penyelidik yang tidak memaklumkan diagnosis mereka atau ketersediaan rawatan kepada peserta. Ramai peserta meninggal dunia, manakala pasangan atau anak mereka turut terjejas; kajian itu berlangsung selama 40 tahun. | 
| **Privasi Data** |  2007 - [hadiah data Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) menyediakan para penyelidik dengan _10 juta penarafan filem tanpa nama daripada 50 ribu pelanggan_ untuk membantu menambah baik algoritma cadangan. Namun, penyelidik berjaya memadankan data tanpa nama itu dengan data yang boleh mengenal pasti individu dalam _set data luaran_ (contohnya, komen IMDb) - lalu secara berkesan "mengenal pasti semula" sesetengah pelanggan Netflix.|
| **Bias Pengumpulan**  | 2013 - Bandar Boston [membangunkan Street Bump](https://www.boston.gov/transportation/street-bump), sebuah aplikasi yang membolehkan penduduk melaporkan lubang jalan, sekali gus memberi bandar itu data jalan raya yang lebih baik untuk mencari dan membaiki masalah. Namun, [golongan berpendapatan rendah kurang mendapat akses kepada kereta dan telefon](https://hbr.org/2013/04/the-hidden-biases-in-big-data), menyebabkan masalah jalan raya mereka tidak kelihatan dalam aplikasi ini. Pembangun bekerjasama dengan ahli akademik untuk menangani isu _akses saksama dan jurang digital_ demi keadilan. |
| **Keadilan Algoritma** | 2018 - Kajian [Gender Shades](http://gendershades.org/overview.html) mengukur perbezaan kadar ralat merentas kumpulan tona kulit dan jantina binari yang dinilai dalam pengelas komersial. Aduan berasingan mengenai Apple Card pada 2019 membangkitkan kebimbangan tentang keadilan; [siasatan pengawal selia New York pada 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) tidak **menemukan** bukti diskriminasi yang menyalahi undang-undang, tetapi mengenal pasti kekurangan ketelusan dan khidmat pelanggan. Bezakan antara dakwaan, jurang yang diukur dan dapatan undang-undang. |
| **Salah Nyata Data** | 2020 - Jabatan [Kesihatan Awam Georgia menerbitkan carta COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) yang kelihatan mengelirukan penduduk tentang trend kes yang disahkan kerana susunan pada paksi x tidak mengikut kronologi. Ini menunjukkan salah nyata melalui helah visualisasi. |
| **Ilusi Pilihan Bebas** | 2020 - Aplikasi pembelajaran [ABCmouse membayar $$10 juta untuk menyelesaikan aduan FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) kerana ibu bapa terperangkap dalam langganan berbayar yang tidak dapat mereka batalkan. Ini menunjukkan corak gelap dalam seni bina pilihan, yang mendorong pengguna ke arah pilihan yang berpotensi memudaratkan. |
| **Privasi Data & Hak Pengguna** | 2021 - Laporan tentang [data Facebook yang terdedah bagi lebih 530 juta pengguna](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) menimbulkan persoalan tentang pemberitahuan dan ketelusan. Perkara ini bukan punca [2019 $penyelesaian privasi FTC sebanyak $5 bilion](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)yang berasingan. Bezakan peristiwa yang didokumenkan, dapatan undang-undang dan penilaian etika anda. |

Ingin meneroka lebih banyak kajian kes? Lihat sumber-sumber ini:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - dilema etika merentas pelbagai industri. 
* [kursus Etika Sains Data](https://www.coursera.org/learn/data-science-ethics#syllabus) - kajian kes penting yang diterokai.
* [Perkara yang telah berlaku silap](https://deon.drivendata.org/examples/) - senarai semak deon dengan contoh

> 🚨 Fikirkan kajian kes yang pernah anda lihat - pernahkah anda mengalami atau terkesan oleh cabaran etika yang serupa dalam kehidupan anda? Bolehkah anda fikirkan sekurang-kurangnya satu kajian kes lain yang menggambarkan salah satu cabaran etika yang telah kita bincangkan dalam bahagian ini?

## Etika Gunaan

Kita telah membincangkan konsep dan cabaran etika serta kajian kes dalam konteks dunia sebenar. Tetapi bagaimana kita mula _mengaplikasikan_ prinsip dan amalan etika dalam projek kita? Dan bagaimana kita _mengoperasikan_ amalan ini demi tadbir urus yang lebih baik? Mari kita terokai beberapa penyelesaian dunia sebenar: 

### 1. Kod Profesional

Kod Profesional menawarkan satu pilihan kepada organisasi untuk "memberi insentif" kepada ahli supaya menyokong prinsip etika dan pernyataan misi mereka. Kod ialah _panduan moral_ bagi tingkah laku profesional, yang membantu pekerja atau ahli membuat keputusan selaras dengan prinsip organisasi mereka. Keberkesanannya bergantung pada pematuhan sukarela ahli; namun, banyak organisasi menawarkan ganjaran dan penalti tambahan untuk menggalakkan pematuhan ahli.

Contohnya termasuk:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Kod Etika
 * [Persatuan Sains Data](http://datascienceassn.org/code-of-conduct.html) Kod Tatakelakuan (ditubuhkan pada 2013)
 * [Kod Etika dan Tatakelakuan Profesional ACM](https://www.acm.org/code-of-ethics) (sejak 1993)

> 🚨 Adakah anda ahli organisasi kejuruteraan profesional atau sains data? Terokai laman web mereka untuk melihat sama ada mereka mentakrifkan kod etika profesional. Apakah yang dikatakan oleh kod itu tentang prinsip etika mereka? Bagaimanakah mereka "memberi insentif" kepada ahli untuk mematuhi kod tersebut?

### 2. Senarai Semak Etika

Walaupun kod profesional mentakrifkan _tingkah laku beretika_ yang diwajibkan daripada pengamal, kod tersebut [mempunyai batasan yang diketahui](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) dari segi penguatkuasaan, terutamanya dalam projek berskala besar. Sebaliknya, ramai pakar sains data [menyokong penggunaan senarai semak](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), yang boleh **menghubungkan prinsip dengan amalan** dengan cara yang lebih pasti dan boleh dilaksanakan. 

Senarai semak menukar soalan kepada tugasan "ya/atau tidak" yang boleh dioperasikan, sekali gus membolehkan tugasan itu dijejaki sebagai sebahagian daripada aliran kerja keluaran produk standard. 

Contohnya termasuk:

 * [Deon](https://deon.drivendata.org/) - senarai semak etika data serba guna yang dibangunkan berdasarkan [saranan industri](https://deon.drivendata.org/#checklist-citations) berserta alat baris perintah untuk penyepaduan yang mudah.
 * [Senarai Semak Audit Privasi](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - menyediakan panduan umum untuk amalan pengendalian maklumat dari perspektif pendedahan undang-undang dan sosial.
 * [Senarai Semak Keadilan AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - dibangunkan oleh pengamal AI untuk menyokong penerapan dan penyepaduan semakan keadilan dalam kitaran pembangunan AI.
 * [22 soalan tentang etika dalam data dan AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - rangka kerja yang lebih terbuka, disusun untuk penerokaan awal isu etika dalam konteks reka bentuk, pelaksanaan dan organisasi.

### 3. Peraturan Etika

Etika berkaitan dengan penentuan nilai bersama dan melakukan perkara yang betul _secara sukarela_. **Pematuhan** pula berkaitan dengan _mematuhi undang-undang_ jika dan apabila ditetapkan. **Tadbir urus** secara umumnya merangkumi semua cara organisasi beroperasi untuk menguatkuasakan prinsip etika dan mematuhi undang-undang yang ditetapkan.

Hari ini, tadbir urus dalam organisasi mempunyai dua bentuk. Pertama, ia berkaitan dengan penentuan prinsip **AI beretika** dan penetapan amalan untuk mengoperasikan penerapannya merentas semua projek berkaitan AI dalam organisasi. Kedua, ia berkaitan dengan pematuhan kepada semua **peraturan perlindungan data** yang diwajibkan kerajaan di wilayah tempat organisasi itu beroperasi.

Contoh peraturan perlindungan data dan privasi:

 * `1974`, [Akta Privasi AS](https://www.justice.gov/opcl/privacy-act-1974) - mengawal selia _kerajaan persekutuan._ dalam pengumpulan, penggunaan dan pendedahan maklumat peribadi.
 * `1996`, [Akta Kebolehpindahan dan Kebertanggungjawaban Insurans Kesihatan AS (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - melindungi data kesihatan peribadi.
 * `1998`, [Akta Perlindungan Privasi Dalam Talian Kanak-kanak AS (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - melindungi privasi data kanak-kanak bawah umur 13 tahun.
 * `2018`, [Peraturan Perlindungan Data Umum (GDPR)](https://gdpr-info.eu/) - menyediakan hak pengguna serta perlindungan data dan privasi.
 * `2018`, [Akta Privasi Pengguna California (CCPA)](https://www.oag.ca.gov/privacy/ccpa) memberikan pengguna lebih banyak _hak_ terhadap (data) peribadi mereka.
 * `2021`, Undang-undang China tentang [Perlindungan Maklumat Peribadi](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) telah diluluskan dan berkuat kuasa pada 1 November 2021. Ini ialah pencapaian penting dari segi sejarah, bukan ringkasan semua kewajipan semasa. Semak undang-undang dan panduan pengawal selia yang terpakai bagi bidang kuasa dan tarikh anda.

> 🚨 Kesatuan Eropah mentakrifkan GDPR (Peraturan Perlindungan Data Umum) kekal sebagai antara peraturan privasi data yang paling berpengaruh pada hari ini. Tahukah anda bahawa peraturan ini turut mentakrifkan [8 hak pengguna](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) untuk melindungi privasi digital dan data peribadi warga? Ketahui apakah hak-hak ini dan sebabnya ia penting.


### 4. Budaya Etika

Harus diingat bahawa masih wujud jurang yang tidak ketara antara _pematuhan_ (iaitu melakukan secukupnya untuk memenuhi "kehendak undang-undang secara tersurat") dengan menangani [isu sistemik](https://www.coursera.org/learn/data-science-ethics/home/week/4) (seperti kekakuan, ketaksimetrian maklumat dan ketidakadilan pengagihan) yang boleh mempercepat penggunaan AI sebagai senjata. 

Perkara yang disebut kemudian memerlukan [pendekatan kolaboratif untuk mentakrifkan budaya etika](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) yang membina hubungan emosi dan nilai bersama yang konsisten _merentas organisasi_ dalam industri. Hal ini memerlukan lebih banyak [budaya etika data yang diformalkan](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) dalam organisasi - yang membolehkan _sesiapa sahaja_ untuk [menarik kord Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (bagi membangkitkan kebimbangan etika pada peringkat awal proses) serta menjadikan _penilaian etika_ (contohnya, dalam pengambilan pekerja) kriteria teras pembentukan pasukan dalam projek AI.

---

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Ulang Kaji & Pembelajaran Kendiri 

Kursus dan buku membantu memahami konsep dan cabaran etika teras, manakala kajian kes dan alat membantu mengamalkan etika gunaan dalam konteks dunia sebenar. Berikut beberapa sumber untuk memulakan pembelajaran.

* [Pembelajaran Mesin untuk Pemula](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - pelajaran tentang Keadilan, daripada Microsoft.
* [Prinsip AI Bertanggungjawab](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - laluan pembelajaran percuma daripada Microsoft Learn.
* [Etika dan Sains Data](https://resources.oreilly.com/examples/0636920203964) - e-buku O'Reilly (M. Loukides, H. Mason dan lain-lain)
* [Etika Sains Data](https://www.coursera.org/learn/data-science-ethics#syllabus) - kursus dalam talian daripada Universiti Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - kajian kes daripada Universiti Texas.

## Tugasan

[Tulis Kajian Kes Etika Data](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->