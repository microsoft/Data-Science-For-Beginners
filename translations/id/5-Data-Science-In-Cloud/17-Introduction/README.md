# Pengantar Ilmu Data di Cloud

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Ilmu Data di Cloud: Pengantar - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |


Dalam pelajaran ini, Anda akan mempelajari prinsip-prinsip dasar Cloud, lalu melihat mengapa menggunakan layanan Cloud untuk menjalankan proyek ilmu data Anda bisa bermanfaat, serta meninjau beberapa contoh proyek ilmu data yang dijalankan di Cloud. 


## [Kuis Pra-Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Apa itu Cloud?

Cloud, atau komputasi awan, adalah penyediaan berbagai layanan komputasi dengan sistem bayar sesuai penggunaan, yang dihosting pada infrastruktur melalui internet. Layanan ini mencakup solusi seperti penyimpanan, basis data, jaringan, perangkat lunak, analitik, dan layanan cerdas. 

Biasanya, kita membedakan Cloud publik, privat, dan hibrida sebagai berikut: 

* Cloud publik: cloud publik dimiliki dan dioperasikan oleh penyedia layanan Cloud pihak ketiga yang menyediakan sumber daya komputasinya melalui internet kepada publik. 
* Cloud privat: merujuk pada sumber daya komputasi awan yang digunakan secara eksklusif oleh satu bisnis atau organisasi, dengan layanan dan infrastruktur yang dikelola di jaringan privat. 
* Cloud hibrida: menghubungkan infrastruktur cloud privat atau lokal dengan layanan cloud publik, sehingga organisasi dapat memilih lokasi untuk berbagai beban kerja dan data.

Sebagian besar layanan komputasi awan termasuk dalam tiga kategori: Infrastruktur sebagai Layanan (IaaS), Platform sebagai Layanan (PaaS) dan Perangkat Lunak sebagai Layanan (SaaS).

* Infrastruktur sebagai Layanan (IaaS): pengguna menyewa infrastruktur TI seperti server dan mesin virtual (VM), penyimpanan, jaringan, dan sistem operasi 
* Platform sebagai Layanan (PaaS): pengguna menyewa lingkungan untuk mengembangkan, menguji, menyampaikan, dan mengelola aplikasi perangkat lunak. Pengguna tidak perlu mengkhawatirkan penyiapan atau pengelolaan infrastruktur dasar berupa server, penyimpanan, jaringan, dan basis data yang diperlukan untuk pengembangan. 
* Perangkat Lunak sebagai Layanan (SaaS): pengguna memperoleh akses ke aplikasi perangkat lunak melalui internet, sesuai permintaan dan biasanya berdasarkan langganan. Pengguna tidak perlu mengkhawatirkan hosting dan pengelolaan aplikasi perangkat lunak, infrastruktur dasarnya, atau pemeliharaan seperti peningkatan perangkat lunak dan penambalan keamanan. 

Beberapa penyedia Cloud terbesar adalah Amazon Web Services, Google Cloud Platform, dan Microsoft Azure.

Tanggung jawab dibagi: meskipun penyedia mengelola server dan pembaruan perangkat lunak
, Anda tetap perlu menetapkan izin data, kontrol akses,
konfigurasi, dan keputusan retensi yang sesuai. Sistem bayar sesuai penggunaan bukanlah batas pengeluaran.
Penyimpanan dan titik akhir inferensi yang telah disediakan dapat terus menimbulkan biaya meskipun tidak ada pekerjaan pelatihan
yang sedang berjalan.

## Mengapa Memilih Cloud untuk Ilmu Data? 

Pengembang dan profesional TI memilih bekerja dengan Cloud karena berbagai alasan, termasuk berikut ini:

* Inovasi: Anda dapat memperkuat aplikasi dengan mengintegrasikan layanan inovatif yang dibuat oleh penyedia Cloud langsung ke dalam aplikasi Anda.
* Fleksibilitas: Anda hanya membayar layanan yang dibutuhkan dan dapat memilih dari berbagai layanan. Biasanya, Anda membayar sesuai penggunaan dan menyesuaikan layanan dengan kebutuhan yang terus berkembang. 
* Anggaran: Anda tidak perlu melakukan investasi awal untuk membeli perangkat keras dan perangkat lunak, menyiapkan dan menjalankan pusat data di lokasi; Anda cukup membayar sesuai yang digunakan. 
* Skalabilitas: sumber daya Anda dapat diskalakan sesuai kebutuhan proyek, sehingga aplikasi dapat menggunakan lebih banyak atau lebih sedikit daya komputasi, penyimpanan, dan bandwidth dengan menyesuaikan diri terhadap faktor eksternal kapan saja. 
* Produktivitas: Anda dapat berfokus pada bisnis alih-alih menghabiskan waktu untuk tugas yang dapat dikelola pihak lain, seperti mengelola pusat data. 
* Keandalan: komputasi awan menawarkan berbagai cara untuk terus mencadangkan data, dan Anda dapat menyiapkan rencana pemulihan bencana agar bisnis dan layanan tetap berjalan, bahkan saat krisis.
* Keamanan: Anda dapat memanfaatkan kebijakan, teknologi, dan kontrol yang memperkuat keamanan proyek Anda. 

 Inilah beberapa alasan paling umum orang memilih menggunakan layanan Cloud. Setelah memahami lebih baik apa itu Cloud dan manfaat utamanya, mari kita bahas lebih khusus pekerjaan ilmuwan data dan pengembang yang bekerja dengan data, serta bagaimana Cloud dapat membantu mereka menghadapi berbagai tantangan: 

* Menyimpan data dalam jumlah besar: alih-alih membeli, mengelola, dan melindungi server besar, Anda dapat menyimpan data langsung di cloud dengan solusi seperti Azure Cosmos DB, Azure SQL Database, dan Azure Data Lake Storage.
* Melakukan integrasi data: integrasi data adalah bagian penting dari ilmu data yang memungkinkan Anda beralih dari pengumpulan data ke pengambilan tindakan. Dengan layanan integrasi data yang ditawarkan di cloud, Anda dapat mengumpulkan, mengubah, dan mengintegrasikan data dari berbagai sumber ke dalam satu gudang data menggunakan Data Factory. 
* Memproses data: pemrosesan data dalam jumlah besar membutuhkan daya komputasi yang tinggi, dan tidak semua orang memiliki akses ke mesin yang cukup kuat. Karena itu, banyak orang memilih memanfaatkan langsung daya komputasi cloud yang besar untuk menjalankan dan menerapkan solusi mereka. 
* Menggunakan layanan analitik data: layanan cloud seperti Azure Synapse Analytics, Azure Stream Analytics, dan Azure Databricks membantu Anda mengubah data menjadi wawasan yang dapat ditindaklanjuti. 
* Menggunakan layanan pembelajaran mesin dan kecerdasan data: daripada memulai dari awal, Anda dapat menggunakan algoritme pembelajaran mesin yang ditawarkan penyedia cloud melalui layanan seperti AzureML. Anda juga dapat menggunakan layanan kognitif seperti ucapan ke teks, teks ke ucapan, visi komputer, dan lainnya.

## Tujuan pembelajaran dan prasyarat

Gunakan siklus hidup data untuk menjelaskan kapan komputasi jarak jauh/dan penyimpanan berguna,
bandingkan tanggung jawab dan biaya layanan cloud, serta tentukan kapan analisis lokal
sudah memadai. Ini adalah pelajaran membaca dan/riset: akun, penerapan,
atau sumber daya berbayar tidak diperlukan. Dua pelajaran berikutnya tetap membahas Azure Machine
Learning untuk ML tabular klasik.

## Contoh Ilmu Data di Cloud 

Mari kita bahas beberapa skenario agar hal ini lebih nyata. 
 
### Analisis sentimen media sosial secara waktu nyata

Ini adalah ilustrasi arsitektur historis, bukan latihan yang dapat dijalankan. Per tanggal
peninjauan kursus ini pada (11 Desember 2026), data X/Twitter secara langsung memerlukan akses API terverifikasi secara terpisah,
ketentuan, privasi,/keputusan persetujuan, dan biaya. Sumber daya streaming Azure
juga dapat menimbulkan biaya. Jangan sediakan sumber daya tersebut untuk tugas riset pelajaran ini;
gunakan sampel statis berlisensi sesuai untuk membahas desainnya.

Kita akan mulai dengan skenario yang umum dipelajari oleh orang-orang yang mulai mendalami pembelajaran mesin: analisis sentimen media sosial secara waktu nyata. 

Misalkan Anda menjalankan situs web berita dan ingin memanfaatkan data langsung untuk memahami konten apa yang mungkin menarik bagi pembaca. Untuk mengetahuinya, Anda dapat membuat program yang melakukan analisis sentimen waktu nyata terhadap data dari publikasi Twitter mengenai topik yang relevan bagi pembaca Anda. 

Indikator utama yang akan Anda amati adalah volume tweet tentang topik tertentu (tagar) dan sentimen, yang ditentukan menggunakan alat analitik untuk menganalisis sentimen terkait topik yang ditetapkan. 

Langkah-langkah untuk membuat proyek ini adalah sebagai berikut: 

* Buat hub peristiwa untuk masukan streaming, yang akan mengumpulkan data dari Twitter 
* Konfigurasikan dan mulai aplikasi klien Twitter, yang akan memanggil Twitter Streaming APIs 
* Buat pekerjaan Stream Analytics 
* Tentukan masukan dan kueri pekerjaan 
* Buat tujuan keluaran dan tentukan keluaran pekerjaan 
* Mulai pekerjaan 

Untuk melihat proses lengkapnya, lihat [dokumentasi](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analisis makalah ilmiah

Mari kita lihat contoh lain proyek yang dibuat oleh [Dmitry Soshnikov](http://soshnikov.com), salah satu penulis kurikulum ini. 

Dmitry membuat alat untuk menganalisis makalah COVID. Dengan meninjau proyek ini, Anda akan melihat bagaimana membuat alat yang mengekstrak pengetahuan dari makalah ilmiah, memperoleh wawasan, dan membantu peneliti menelusuri kumpulan besar makalah secara efisien.

Mari kita lihat berbagai langkah yang digunakan: 

* Mengekstrak dan melakukan prapemrosesan informasi dengan [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Menggunakan [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) untuk memparalelkan pemrosesan
* Menyimpan dan membuat kueri informasi dengan [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Buat dasbor interaktif untuk eksplorasi dan visualisasi data menggunakan Power BI

Untuk melihat proses lengkapnya, kunjungi [blog Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Seperti yang Anda lihat, kita dapat memanfaatkan layanan Cloud dengan berbagai cara untuk melakukan ilmu data. 

## Catatan kaki

Sumber:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Kuis Pascapelajaran

## [Kuis pascapelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Tugas

[Riset Pasar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->