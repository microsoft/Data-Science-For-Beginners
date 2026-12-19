# Mendefinisikan Data

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Mendefinisikan Data - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Data terdiri daripada fakta, pemerhatian dan pengukuran yang digunakan untuk meneroka persoalan dan menyokong keputusan termaklum. Satu **titik data** ialah satu pemerhatian atau nilai tunggal dalam satu **set data**, iaitu himpunan data yang berkaitan. Set data mempunyai format dan struktur yang berbeza bergantung pada sumber dan tujuannya. Contohnya, pendapatan bulanan mungkin disimpan dalam hamparan, manakala jam tangan pintar mungkin merekodkan ukuran kadar denyutan jantung dalam JavaScript Object Notation (**JSON**), format teks untuk nilai bernama dan objek bersarang. Satu set data boleh mengandungi beberapa jenis data.

Pelajaran ini memfokuskan pada mengenal pasti dan mengklasifikasikan data mengikut ciri-ciri dan sumbernya.

## Objektif pembelajaran dan prasyarat

Selepas pelajaran pengenalan, anda akan mengelaskan perwakilan, membezakan kuantiti daripada kod kategori, dan menerangkan data primer berbanding data sekunder dari perspektif penyiasat. Pengaturcaraan tidak diperlukan. Berlatihlah memberikan alasan bagi sesuatu pengelasan, bukannya menghafal sambungan fail.

## [Kuiz Pra-Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Bagaimana Data Diterangkan

### Data Mentah

Data mentah ialah data yang dikekalkan dalam bentuk asalnya ketika dikumpulkan, sebelum transformasi yang digunakan untuk sesuatu analisis. Data itu mungkin sudah mempunyai struktur: eksport CSV asal daripada sensor masih merupakan data mentah. Periksa format sumber, unit dan nilai yang hilang sebelum mengubahnya, serta simpan salinan asal. Berstruktur, separa berstruktur dan tidak berstruktur menerangkan susunan data, bukan sama ada data telah dianalisis.

### Data Kuantitatif

Data kuantitatif adalah pemerhatian berangka dalam satu set data dan biasanya boleh dianalisis, diukur dan digunakan secara matematik. Beberapa contoh data kuantitatif adalah: populasi sesebuah negara, ketinggian seseorang atau pendapatan suku tahunan syarikat. Dengan beberapa analisis tambahan, data kuantitatif boleh digunakan untuk menemui tren bermusim Indeks Kualiti Udara (AQI) atau menganggarkan kebarangkalian trafik waktu puncak pada hari kerja biasa.

### Data Kualitatif

Data kualitatif menerangkan kategori atau sifat, bukannya kuantiti. Kategori boleh direkodkan secara objektif (model kereta) atau secara subjektif (pendapat seseorang). Nombor telefon ialah pengecam, bukannya kuantiti: mengambil purata nombor telefon tidak mempunyai makna yang berguna. Simpan pengecam sebagai rentetan untuk mengekalkan sifar di hadapan dan awalan antarabangsa. Cap masa ialah data temporal: perbezaan antara cap masa boleh mengukur tempoh. Komen teks bebas ialah kandungan kualitatif, tetapi tidak semestinya terdiri daripada set kategori yang tetap.

### Data Berstruktur

Data berstruktur mengikut skema yang ditetapkan, biasanya dalam baris dan lajur. Setiap lajur mempunyai makna khusus dan jenis data yang dijangka. Peraturan pengesahan membantu memastikan nilai yang berguna: medan nombor telefon mungkin memerlukan awalan antarabangsa dan bilangan digit yang sesuai, sementara nilai itu disimpan sebagai teks untuk mengekalkan `+` dan sifar di hadapan. Sesuatu peraturan harus sesuai dengan tujuan dan orang yang diwakili, bukannya menganggap format setiap negara adalah sama.

Kelebihan data berstruktur adalah ia boleh disusun dengan cara yang boleh dikaitkan dengan data berstruktur lain. Namun, kerana data direka untuk diatur dalam cara tertentu, membuat perubahan pada struktur keseluruhannya boleh mengambil banyak usaha. Sebagai contoh, menambah lajur e-mel ke hamparan pelanggan yang tidak boleh kosong bermakna anda perlu mencari cara bagaimana menambah nilai ini ke baris pelanggan yang sedia ada dalam set data.

Contoh data berstruktur: hamparan elektronik yang disusun secara konsisten dalam bentuk jadual, jadual hubungan atau transaksi bank yang dieksport dengan skema tetap. Nombor telefon ialah nilai medan, bukannya struktur set data; penyata bank yang diimbas ialah imej dan bukannya jadual sehingga kandungannya diekstrak.

### Data Tidak Berstruktur

Kandungan tidak berstruktur tidak sesuai secara langsung dengan jadual medan yang tetap. Contohnya termasuk prosa dalam ulasan pelanggan, rakaman audio atau gambar. Fail-fail ini tetap mempunyai format teknikal dan peraturan pengekodan; “tidak berstruktur” bukan bermaksud “tanpa sebarang struktur.”

Untuk menganalisis kandungan ini sebagai jadual, anda boleh terlebih dahulu mengekstrak ciri seperti kiraan perkataan atau dimensi imej. Kekalkan kandungan asal dan dokumentasikan cara ciri tersebut diperoleh. Rekod sensor dengan medan suhu dan tekanan yang dinamakan biasanya berstruktur atau separa berstruktur, walaupun sesetengah nilai tiada atau tidak sah.

Contoh data tidak berstruktur: fail teks, mesej teks, fail video

### Separuh Berstruktur

Data separuh berstruktur mempunyai ciri yang menjadikannya gabungan antara data berstruktur dan tidak berstruktur. Ia biasanya tidak mematuhi format baris dan lajur tetapi disusun dengan cara yang dianggap berstruktur dan mungkin mengikuti format tetap atau set peraturan. Struktur akan berbeza antara sumber, seperti hierarki yang ditakrifkan dengan baik kepada sesuatu yang lebih fleksibel yang membenarkan integrasi maklumat baru dengan mudah. Metadata adalah penunjuk yang membantu menentukan bagaimana data disusun dan disimpan dan akan mempunyai pelbagai nama, berdasarkan jenis data. Beberapa nama biasa untuk metadata adalah tag, elemen, entiti dan atribut. Sebagai contoh, mesej e-mel biasa akan mempunyai subjek, badan dan satu set penerima dan boleh diatur mengikut siapa atau bila ia dihantar.

Contoh data separa berstruktur: HTML dan JavaScript Object Notation bersarang (JSON). CSV dengan lajur yang konsisten biasanya ialah data jadual berstruktur; dokumen JSON juga mungkin mematuhi skema yang ketat. Kelaskan perwakilan dan medan sebenar, bukan sekadar sambungan nama fail. Satu set data boleh mengandungi jumlah kuantitatif, pengecam kategori dan komen tidak berstruktur secara serentak.

## Sumber Data

Sumber data ialah tempat data dihasilkan atau diperoleh. **Data primer** dikumpulkan secara langsung untuk kajian semasa penyelidik; **data sekunder** dikumpulkan sebelum ini atau oleh orang lain dan digunakan semula. Perbezaan ini bergantung pada siapa yang mengajukan soalan dan sebab data itu dikumpulkan, bukannya sama ada data itu diterima melalui API atau fail. Pemerhatian hutan hujan boleh menjadi data primer bagi pasukan penyelidikan lapangan dan data sekunder bagi pasukan lain yang menggunakannya semula.

Pangkalan data adalah sumber biasa dan bergantung pada sistem pengurusan pangkalan data untuk mengehos dan menyelenggara data di mana pengguna menggunakan arahan dipanggil pertanyaan untuk meneroka data. Fail sebagai sumber data boleh berupa fail audio, imej dan video serta hamparan seperti Excel. Sumber internet adalah lokasi biasa untuk mengehos data, di mana pangkalan data serta fail boleh dijumpai. Antara muka pengaturcaraan aplikasi, juga dikenali sebagai API membolehkan pengaturcara mencipta cara untuk berkongsi data dengan pengguna luaran melalui internet, manakala proses pengikisan web mengekstrak data dari halaman web. [Pelajaran dalam Bekerja dengan Data](../../../../../../../../../2-Working-With-Data) memfokuskan pada cara menggunakan pelbagai sumber data.

## Kesimpulan

Dalam pelajaran ini kami telah mempelajari:

- Apa itu data
- Bagaimana data diterangkan
- Bagaimana data diklasifikasikan dan dikategorikan
- Di mana data boleh didapati

## 🚀 Cabaran

Gunakan alat milik Kaggle, iaitu [alat carian set data](https://www.kaggle.com/datasets) untuk mencari 3–5 set data. Semak lesen dan keperluan akses setiap set data, kemudian klasifikasikan kandungan sebenar:

- Medan yang manakah bersifat kuantitatif, kualitatif atau temporal? Set data boleh merangkumi ketiga-tiganya.
- Adakah data itu berstruktur, tidak berstruktur atau separa berstruktur?

## [Kuiz pasca kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Ulang Kaji & Belajar Sendiri

- Unit Microsoft Learn ini, bertajuk [Kenal pasti format data](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) mempunyai pecahan terperinci tentang data berstruktur, separa berstruktur, dan tidak berstruktur.

## Tugasan

[Mengklasifikasikan Set Data](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->