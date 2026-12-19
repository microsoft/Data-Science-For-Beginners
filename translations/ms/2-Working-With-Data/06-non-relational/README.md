# Bekerja dengan Data: Data Bukan Relasi

|![ Nota visual oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Bekerja dengan Data NoSQL - _Nota visual oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuiz Sebelum Kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data tidak terhad kepada pangkalan data relasi. Pelajaran ini memfokuskan data bukan relasi dan akan membincangkan asas hamparan serta NoSQL.

## Objektif pembelajaran dan prasyarat

Berdasarkan pelajaran 05, bandingkan buku kerja berbentuk jadual dengan dokumen JSON, kira keuntungan menggunakan rujukan sel dan tapis medan dokumen. Latihan hamparan memerlukan Excel atau LibreOffice Calc. Latihan Cosmos DB setempat yang pilihan mempunyai keperluan khusus platform seperti di bawah dan tidak memerlukan langganan Azure.

## Hamparan

Hamparan ialah cara yang biasa digunakan untuk menyimpan dan meneroka data tanpa perlu menyediakan pangkalan data terlebih dahulu. Dalam pelajaran ini, anda akan mempelajari komponen asas, formula dan fungsinya. Contoh menggunakan Microsoft Excel; aplikasi hamparan lain selalunya menawarkan ciri serupa dengan nama yang berbeza.

![Buku kerja Microsoft Excel kosong dengan dua lembaran kerja](../../../../translated_images/ms/parts-of-spreadsheet.120711c82aa18a45.webp)

Hamparan ialah fail yang boleh dicapai dalam sistem fail komputer, peranti atau sistem fail berasaskan awan. Perisian itu sendiri mungkin berasaskan pelayar atau aplikasi yang perlu dipasang pada komputer atau dimuat turun sebagai aplikasi. Dalam Excel, fail ini juga disebut sebagai **buku kerja** dan istilah ini akan digunakan sepanjang baki pelajaran ini.

Sebuah buku kerja mengandungi satu atau lebih **lembaran kerja**, yang setiap satunya dikenal pasti oleh tab. Lembaran kerja mengandungi **sel**, yang menyimpan nilai atau formula. Sel ialah persilangan antara baris dengan lajur: lajur dilabelkan dengan huruf dan baris dilabelkan dengan nombor. Contohnya, `B3` ialah sel dalam lajur B, baris 3. Sel pengepala menerangkan maksud nilai dalam baris atau lajur.

Untuk mempraktikkan konsep ini, kita akan menggunakan contoh inventori yang disertakan, yang asalnya diedarkan melalui [Templat Microsoft](https://templates.office.com/).

### Mengurus Inventori 

Fail hamparan bernama "InventoryExample" ialah hamparan berformat yang mengandungi item inventori dan tiga lembaran kerja, dengan tab berlabel "Inventory List", "Inventory Pick List" dan "Bin Lookup". Baris 4 dalam lembaran kerja Inventory List ialah pengepala yang menerangkan nilai setiap sel dalam lajur pengepala.

Buka salinan `InventoryExample.xltm` dalam Excel dengan **makro dilumpuhkan**. Latihan membaca formula tidak memerlukan VBA. Dalam LibreOffice Calc, periksa formula tetapi jangkakan beberapa perbezaan pemformatan; memuatkan fail atau melihat nilai cache tidak membuktikan pengiraan semula telah dilakukan.

![Formula yang diserlahkan daripada contoh senarai inventori dalam Microsoft Excel](../../../../translated_images/ms/formula-excel.ad1068c220892f5e.webp)

Ada kalanya nilai sel bergantung pada nilai sel lain. Hamparan Inventory List menjejak kos setiap item dalam inventori, tetapi bagaimana jika kita perlu mengetahui nilai keseluruhan inventori? [**Formula**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) melakukan operasi pada data sel dan digunakan untuk mengira kos inventori dalam contoh ini. Hamparan ini menggunakan formula dalam lajur Inventory Value untuk mengira nilai setiap item dengan mendarabkan kuantiti di bawah pengepala QTY dengan kosnya dalam sel di bawah pengepala COST. Klik dua kali pada sel atau serlahkannya untuk melihat formulanya. Anda akan mendapati formula bermula dengan tanda sama dengan, diikuti pengiraan atau operasi. 

![Fungsi yang diserlahkan daripada contoh senarai inventori dalam Microsoft Excel](../../../../translated_images/ms/function-excel.be2ae4feddc10ca0.webp)

Untuk menjumlahkan lajur Inventory Value, gunakan fungsi [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Fungsi ialah pengiraan bernama; **argumennya** ialah nilai atau julat sel yang digunakan. Contohnya, `=SUM(D5:D10)` menjumlahkan nilai dalam sel D5 hingga D10. Dalam contoh inventori, periksa formula dalam `B3` untuk melihat sel nilai inventori yang menyumbang kepada jumlahnya.

## NoSQL

NoSQL ialah istilah umum bagi pelbagai cara menyimpan data bukan relasi dan boleh ditafsirkan sebagai "bukan SQL", "bukan relasi" atau "bukan SQL sahaja". Sistem pangkalan data jenis ini boleh dikategorikan kepada 4 jenis.

![Perwakilan grafik stor data nilai-kunci yang menunjukkan 4 kunci angka unik yang dikaitkan dengan 4 nilai berbeza](../../../../translated_images/ms/kv-db.e8f2b75686bbdfcb.webp)
> Sumber daripada [Blog Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Nilai-kunci](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Pangkalan data memadankan kunci unik, iaitu pengecam unik yang dikaitkan dengan nilai. Pasangan ini disimpan menggunakan [jadual cincang](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) dengan fungsi pencincangan yang sesuai.


![Perwakilan grafik stor data graf yang menunjukkan hubungan antara orang, minat dan lokasi mereka](../../../../translated_images/ms/graph-db.d13629152f79a9da.webp)
> Sumber daripada [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graf](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) Pangkalan data menerangkan hubungan dalam data dan diwakili sebagai koleksi nod dan sisi. Nod mewakili entiti, iaitu sesuatu yang wujud dalam dunia sebenar seperti pelajar atau penyata bank. Sisi mewakili hubungan antara dua entiti. Setiap nod dan sisi mempunyai sifat yang memberikan maklumat tambahan tentang nod dan sisi tersebut.

![Perwakilan grafik stor data berkolum yang menunjukkan pangkalan data pelanggan dengan dua keluarga lajur bernama Identity dan Contact Info](../../../../translated_images/ms/columnar-db.ffcfe73c3e9063a8.webp)

[Berkolum](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) Stor data menyusun data dalam lajur dan baris seperti struktur data relasi, tetapi setiap lajur dibahagikan kepada kumpulan yang disebut keluarga lajur. Semua data di bawah satu lajur saling berkaitan dan boleh diambil serta diubah sebagai satu unit. 


### Stor Data Dokumen dengan Azure Cosmos DB 

[Dokumen](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) Stor data dibina berasaskan konsep stor data nilai-kunci dan terdiri daripada siri medan serta objek. Bahagian ini akan meneroka pangkalan data dokumen menggunakan emulator Cosmos DB. 

Azure Cosmos DB for NoSQL menyimpan dokumen JSON dan menyokong bahasa pertanyaan seperti SQL. `SELECT` dan `WHERE` akan kelihatan biasa daripada [pelajaran sebelumnya](../05-relational-databases/README.md), tetapi ini bukan dialek SQL atau model relasi yang sama. Contohnya, cantuman Cosmos DB beroperasi dalam sesuatu item, bukan antara bekas seperti cantuman relasi antara jadual. Kita akan menggunakan Cosmos DB Emulator setempat untuk berlatih mengimport dan membuat pertanyaan dokumen.

Dokumen ialah koleksi medan dan nilai objek, dengan medan menerangkan perkara yang diwakili oleh nilai objek. Di bawah ialah contoh dokumen.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Medan yang penting dalam dokumen ini ialah: `firstname`, `id`, dan `age`. Medan lain yang mempunyai garis bawah dijana oleh Cosmos DB.

#### Meneroka Data dengan Cosmos DB Emulator

Gunakan **Azure Cosmos DB for NoSQL** emulator secara setempat, bukan akaun Azure berbayar. Panduan persediaan [rasmi](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) menyediakan pemasang Windows (Windows 10 64-bit/11 atau Windows Server 2019, pemasangan pentadbiran, sekurang-kurangnya 2 GB RAM dan 10 GB ruang cakera). Ikuti panduan itu untuk memulakan emulator dan membuka Data Explorer setempatnya. Pasang emulator hanya pada mesin yang anda dibenarkan untuk mengubah sijil dan peraturan tembok api.

Linux/Pengguna macOS perlu menyemak [varian dan batasan emulator](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) serta [dokumentasi emulator Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), dan bukannya menganggap langkah Windows boleh digunakan tanpa perubahan. Varian berbeza dari segi platform dan sokongan ciri. Ikuti panduan pengimportan sijil; jangan nyahdayakan pengesahan TLS. Arahan sumber ini disemak pada Disember 2026; UI emulator tidak diuji semasa semakan ini.

Emulator membuka tetingkap pelayar, yang menyediakan paparan Explorer untuk meneroka dokumen.

![Paparan Explorer Cosmos DB Emulator](../../../../translated_images/ms/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Cipta pangkalan data setempat bernama `SampleDB` dan bekas bernama `Persons` dengan kunci sekatan `/id`. Bekas menyimpan dokumen. Untuk menghasilkan keputusan yang boleh diulang, gunakan enam rekod daripada `PersonsData.json`, **bukan** set data “Start with Sample” yang bergantung pada versi. Dengan **New Item**, tampal satu objek pada satu masa dan tambah rentetan unik `id` (`"person-1"` hingga `"person-6"`), kemudian simpan. Jangan salin tatasusunan JSON luaran sebagai satu item. Jika menggunakan UI muat naik pukal, pastikan ia mengimport enam dokumen berasingan dan menjana atau mengekalkan ID rentetan yang unik.

![Meneroka data sampel dalam Cosmos DB Emulator](../../../../translated_images/ms/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Membuat Pertanyaan Data Dokumen dengan Cosmos DB Emulator

Kita juga boleh membuat pertanyaan terhadap data sampel dengan mengklik butang SQL Query yang baharu (butang kedua dari kiri).

`SELECT * FROM c` memulangkan semua dokumen dalam bekas. Mari tambah klausa where untuk mencari semua orang yang berumur kurang daripada 40 tahun.

`SELECT * FROM c where c.age < 40`

 ![Menjalankan pertanyaan SELECT pada data sampel dalam Cosmos DB Emulator untuk mencari dokumen yang mempunyai nilai medan umur kurang daripada 40](../../../../translated_images/ms/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Dengan enam orang yang disertakan, pertanyaan itu memulangkan **empat** dokumen: Christophe, Prema, Arthur dan Zoe. Tangkapan skrin lama menunjukkan sampel yang berbeza; keputusan anda sepatutnya sepadan dengan rekod yang disertakan.

#### JSON dan Dokumen

JSON mewakili objek, tatasusunan dan nilai primitif. Fail `PersonsData.json` mengandungi enam objek yang digunakan di atas. Pastikan ID rentetan unik dan kunci sekatan betul sebelum mengimport; respons JSON tidak semestinya item pangkalan data yang sah.

Respons JSON API mungkin perlu disediakan sebelum menjadi item pangkalan data: periksa bentuknya, pengecam, kunci sekatan dan medan terpelihara. Contoh sejarah di bawah mewakili satu tweet yang diambil daripada akaun Twitter Microsoft dan disimpan sebagai dokumen.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Medan yang penting dalam dokumen ini ialah: `created_at`, `id`, dan `text`.

Ini ialah **petikan sejarah Twitter dari 2021**, bukan arahan untuk memanggil API X/Twitter semasa. Akaun API tidak diperlukan. Apabila mengimport objek tweet yang disediakan, kekalkan nilai rentetan bagi `id`, `text` dan `created_at`; gugurkan medan yang dijana oleh Cosmos `_rid`, `_self`, `_etag`, `_attachments` dan `_ts` . Emulator menjana metadatanya sendiri.

## 🚀 Cabaran


Gunakan sepuluh rekod sejarah dalam `TwitterData.json` dalam bekas yang berasingan:

1. Buat salinan kerja berasingan bagi fail JSON itu. Bagi setiap objek, kekalkan `id`, `text` dan `created_at`; buang medan yang dijana oleh Cosmos seperti yang disenaraikan di atas.
1. Pilih **New Container**, pilih pangkalan data sedia ada `SampleDB` dan namakan bekas itu `Tweets`.
1. Tetapkan kunci sekatan kepada `/id`. Pastikan anda menggunakan **emulator setempat**, dan bukannya akaun Azure yang dikenakan bayaran.
1. Buka `Tweets` dan gunakan **Upload Item** untuk mengimport salinan yang telah dibersihkan. Jika varian emulator anda tidak mempunyai muat naik pukal, gunakan **New Item** bagi setiap objek.
1. Jalankan `SELECT * FROM c` dan sahkan terdapat **sepuluh item berasingan**, setiap satunya dengan rentetan unik asalnya `id`. Jangan simpan tatasusunan luaran sebagai satu item.

Cuba jalankan beberapa pertanyaan select untuk mencari dokumen yang mengandungi Microsoft dalam medan teks. Petunjuk: cuba gunakan kata kunci [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Pertanyaan rujukan: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Gunakan padanan huruf besar dan kecil seperti yang ditunjukkan di sini: enam daripada sepuluh objek tweet yang disediakan mengandungi `Microsoft`. Jika emulator tidak tersedia, anda masih boleh memeriksa JSON dan menggunakan penapis Python yang setara (`'Microsoft' in item['text']`) untuk memahami data, tetapi ini **tidak mengesahkan** pelaksanaan pertanyaan Cosmos.

### Pengesahan masa jalan pilihan

Skrip pembantu penyelenggara [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) menjalankan import dan pertanyaan ini terhadap titik akhir **NoSQL** yang telah berjalan. Dalam mod emulator, skrip ini mencipta pangkalan data pengesahan bernama unik, memeriksa `/id` kunci sekatan dan perjalanan ulang-alik dokumen, kemudian memadam pangkalan data itu sahaja. Skrip ini juga mengesahkan bahawa item pendua ditolak dengan HTTP 409 dan pertanyaan yang cacat dengan HTTP 400. Skrip ini tidak memasang emulator, menyediakan akaun Azure atau mengesahkan UI Data Explorer.

Dari punca repositori, pasang kebergantungan pilihan dalam persekitaran terpencil:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Sebelum menjalankannya, berikan `COSMOS_KEY` secara peribadi melalui persekitaran anda dan tetapkan `COSMOS_ENDPOINT` kepada titik akhir HTTPS emulator anda (nilai lalai ialah `https://localhost:8081/`). Ikuti arahan rasmi untuk mengimport sijil; `COSMOS_CA_BUNDLE` boleh merujuk kepada himpunan sijil PEM yang dipercayai. Jangan sekali-kali nyahdayakan pengesahan TLS atau menyerahkan kunci kepada repositori. Bilangan yang dijangkakan ialah **6 orang, 4 berumur bawah 40 tahun, 10 tweet dan 6 padanan Microsoft yang peka huruf besar dan kecil**. Kebergantungan atau konfigurasi yang tiada akan melaporkan pemeriksaan tersekat, bukannya lulus.

Pengujian awan ialah laluan penyelenggara yang berasingan dan dibenarkan secara jelas, serta menggunakan **pengesahan Microsoft Entra tanpa kunci**, bukan `COSMOS_KEY`Penyelenggara yang diberi kuasa mesti terlebih dahulu menyediakan `dsbeg-validate-*` akaun NoSQL khusus, sebuah `dsbeg-validation-*` pangkalan data dan bekas kosong dengan kunci partition `Persons`/`Tweets` melalui API pengurusan Azure. Kebenaran data-plane Entra tidak menggantikan kebenaran pengurusan untuk mencipta pangkalan data dan bekas. Gunakan panduan `/id` peranan data-plane Cosmos DB asli [dengan mengehadkan peranan Contributor terbina dalam kepada pangkalan data khusus itu.](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)Selepas mengesahkan identiti CLI yang dilog masuk dan langganan, berikan titik akhir secara peribadi dan jalankan:

Dalam mod ini, pembantu hanya mengimport dan membuat pertanyaan terhadap data; ia tidak mencipta mahupun memadam pangkalan data yang telah disediakan. Pemilik sumber mesti memadam akaun khusus

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

kumpulan sumber dalam laluan/pembersihan dan mengesahkan secara bebas bahawa sumber itu tiada, walaupun pengesahan gagal. Laporan API yang berjaya tidak mengesahkan bahawa pembersihan telah dilakukan. Jangan sekali-kali memberikan kebenaran merangkumi seluruh langganan untuk pemeriksaan ini. `finally` Pengujian awan boleh dikenakan caj, dan hasilnya bukan bukti bahawa emulator setempat atau antara muka penggunanya berfungsi. Permintaan tarik biasa tidak boleh menyediakan sumber awan atau menerima bukti kelayakan Azure. Permintaan tersebut boleh menjalankan lekapan pustaka standard dan ujian pengasingan dengan

Kuiz selepas kuliah `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Ulang Kaji & Pembelajaran Kendiri](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Terdapat beberapa pemformatan dan ciri tambahan yang ditambahkan pada hamparan ini yang tidak dibincangkan dalam pelajaran ini. Microsoft mempunyai

- pustaka dokumentasi dan video yang besar [tentang Excel jika anda berminat untuk mengetahui lebih lanjut.](https://support.microsoft.com/excel) Dokumentasi seni bina ini memperincikan ciri-ciri pelbagai jenis data bukan hubungan:

- Data Bukan Hubungan dan NoSQL [Cosmos DB ialah pangkalan data bukan hubungan berasaskan awan yang juga boleh menyimpan pelbagai jenis NoSQL yang disebut dalam pelajaran ini. Ketahui lebih lanjut tentang jenis-jenis ini dalam](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Modul Microsoft Learn Cosmos DB [Tugasan](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Keuntungan Soda

[Keuntungan Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->