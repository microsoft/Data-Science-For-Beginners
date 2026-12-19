# Bekerja dengan Data: Data Non-Relasional

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Bekerja dengan Data NoSQL - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

## [Kuis Sebelum Pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data tidak terbatas pada basis data relasional. Pelajaran ini berfokus pada data non-relasional dan membahas dasar-dasar spreadsheet serta NoSQL.

## Tujuan pembelajaran dan prasyarat

Lanjutkan dari pelajaran 05 untuk membandingkan buku kerja tabular dengan dokumen JSON, menghitung laba menggunakan referensi sel, dan memfilter bidang dokumen. Latihan spreadsheet memerlukan Excel atau LibreOffice Calc. Latihan Cosmos DB lokal opsional memiliki persyaratan khusus platform yang dijelaskan di bawah dan tidak memerlukan langganan Azure.

## Spreadsheet

Spreadsheet adalah cara yang umum digunakan untuk menyimpan dan menjelajahi data tanpa harus menyiapkan basis data terlebih dahulu. Dalam pelajaran ini, Anda akan mempelajari komponen dasar, rumus, dan fungsinya. Contoh-contohnya menggunakan Microsoft Excel; aplikasi spreadsheet lain biasanya menyediakan fitur serupa dengan nama yang berbeda.

![Buku kerja Microsoft Excel kosong dengan dua lembar kerja](../../../../translated_images/id/parts-of-spreadsheet.120711c82aa18a45.webp)

Spreadsheet adalah sebuah file yang dapat diakses melalui sistem file komputer, perangkat, atau sistem file berbasis cloud. Perangkat lunaknya dapat berbasis browser atau berupa aplikasi yang harus dipasang di komputer atau diunduh sebagai aplikasi. Di Excel, file-file ini juga disebut **buku kerja** dan istilah ini akan digunakan sepanjang sisa pelajaran.

Sebuah buku kerja berisi satu atau beberapa **lembar kerja**, yang masing-masing ditandai dengan tab. Lembar kerja berisi **sel**, yang menyimpan nilai atau rumus. Sel adalah perpotongan baris dan kolom: kolom diberi label huruf dan baris diberi label angka. Misalnya, `B3` adalah sel di kolom B, baris 3. Sel header menjelaskan arti nilai dalam baris atau kolom.

Untuk mempraktikkan konsep-konsep ini, kita akan menggunakan contoh inventaris yang disertakan, yang awalnya didistribusikan melalui [Microsoft Templates](https://templates.office.com/).

### Mengelola Inventaris 

File spreadsheet bernama "InventoryExample" adalah spreadsheet berformat yang berisi barang-barang dalam inventaris dan mencakup tiga lembar kerja, dengan tab berlabel "Inventory List", "Inventory Pick List", dan "Bin Lookup". Baris 4 pada lembar kerja Inventory List adalah header yang menjelaskan arti setiap sel pada kolom header.

Buka salinan `InventoryExample.xltm` di Excel dengan **makro dinonaktifkan**. Latihan membaca rumus tidak memerlukan VBA. Di LibreOffice Calc, periksa rumusnya, tetapi perkirakan beberapa perbedaan pemformatan; baik memuat file maupun melihat nilai yang tersimpan tidak membuktikan bahwa perhitungan ulang telah dilakukan.

![Rumus yang disorot dari contoh daftar inventaris di Microsoft Excel](../../../../translated_images/id/formula-excel.ad1068c220892f5e.webp)

Terkadang nilai sebuah sel bergantung pada nilai sel lain. Spreadsheet Inventory List mencatat biaya setiap barang dalam inventaris, tetapi bagaimana jika kita perlu mengetahui nilai seluruh barang dalam inventaris? [**Rumus**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) melakukan tindakan pada data sel dan digunakan untuk menghitung biaya inventaris dalam contoh ini. Spreadsheet ini menggunakan rumus di kolom Inventory Value untuk menghitung nilai setiap barang dengan mengalikan jumlah di bawah header QTY dengan biaya di bawah header COST. Klik dua kali atau sorot sebuah sel untuk melihat rumusnya. Anda akan melihat bahwa rumus dimulai dengan tanda sama dengan, diikuti oleh perhitungan atau operasi. 

![Fungsi yang disorot dari contoh daftar inventaris di Microsoft Excel](../../../../translated_images/id/function-excel.be2ae4feddc10ca0.webp)

Untuk menjumlahkan kolom Inventory Value, gunakan [**fungsi SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Fungsi adalah perhitungan bernama; **argumennya** adalah nilai atau rentang sel yang digunakannya. Misalnya, `=SUM(D5:D10)` menjumlahkan nilai dalam sel D5 hingga D10. Dalam contoh inventaris, periksa rumus di `B3` untuk melihat sel nilai inventaris mana yang dijumlahkan.

## NoSQL

NoSQL adalah istilah umum untuk berbagai cara menyimpan data non-relasional dan dapat diartikan sebagai "non-SQL", "non-relasional", atau "bukan hanya SQL". Jenis sistem basis data ini dapat dikategorikan menjadi 4 tipe.

![Representasi grafis penyimpanan data pasangan kunci-nilai yang menunjukkan 4 kunci numerik unik yang masing-masing terkait dengan nilai berbeda](../../../../translated_images/id/kv-db.e8f2b75686bbdfcb.webp)
> Sumber dari [Blog Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Kunci-nilai](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Basis data memasangkan kunci unik—pengenal unik yang terkait dengan suatu nilai. Pasangan ini disimpan menggunakan [tabel hash](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) dengan fungsi hashing yang sesuai.


![Representasi grafis penyimpanan data graf yang menunjukkan hubungan antara orang, minat, dan lokasi mereka](../../../../translated_images/id/graph-db.d13629152f79a9da.webp)
> Sumber dari [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graf](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) Basis data menggambarkan hubungan dalam data dan direpresentasikan sebagai kumpulan simpul dan sisi. Simpul mewakili entitas, yaitu sesuatu yang ada di dunia nyata seperti siswa atau rekening koran. Sisi mewakili hubungan antara dua entitas. Setiap simpul dan sisi memiliki properti yang memberikan informasi tambahan tentang simpul dan sisi tersebut.

![Representasi grafis penyimpanan data kolumnar yang menunjukkan basis data pelanggan dengan dua kelompok kolom bernama Identity dan Contact Info](../../../../translated_images/id/columnar-db.ffcfe73c3e9063a8.webp)

[Kolumnar](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) Penyimpanan data mengatur data ke dalam kolom dan baris seperti struktur data relasional, tetapi setiap kolom dibagi menjadi kelompok yang disebut kelompok kolom. Semua data dalam satu kolom saling terkait serta dapat diambil dan diubah sebagai satu unit. 


### Penyimpanan Data Dokumen dengan Azure Cosmos DB 

[Dokumen](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) Penyimpanan data dibangun berdasarkan konsep penyimpanan data kunci-nilai dan terdiri atas serangkaian bidang dan objek. Bagian ini akan membahas basis data dokumen menggunakan emulator Cosmos DB. 

Azure Cosmos DB for NoSQL menyimpan dokumen JSON dan mendukung bahasa kueri yang mirip SQL. `SELECT` dan `WHERE` akan terlihat familier dari [pelajaran sebelumnya](../05-relational-databases/README.md), tetapi ini bukan dialek SQL atau model relasional yang sama. Misalnya, operasi join di Cosmos DB berlaku dalam satu item, bukan antar-container seperti join relasional antar-tabel. Kita akan menggunakan Cosmos DB Emulator lokal untuk berlatih mengimpor dan membuat kueri dokumen.

Dokumen adalah kumpulan bidang dan nilai objek, yang bidangnya menjelaskan apa yang diwakili oleh nilai objek. Berikut adalah contoh dokumen.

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

Bidang yang perlu diperhatikan dalam dokumen ini adalah: `firstname`, `id`, dan `age`. Bidang lainnya yang diawali garis bawah dibuat oleh Cosmos DB.

#### Menjelajahi Data dengan Cosmos DB Emulator

Gunakan **Azure Cosmos DB for NoSQL** emulator secara lokal, bukan akun Azure berbayar. Panduan [penyiapan resmi](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) menyediakan installer Windows (Windows 10/64-bit, 11 atau Windows Server 2019, instalasi dengan hak administrator, RAM minimal 2 GB, dan ruang disk 10 GB). Ikuti panduan tersebut untuk memulai emulator dan membuka Data Explorer lokalnya. Pasang emulator hanya di mesin yang mengizinkan Anda mengubah sertifikat dan aturan firewall.

Linux/Pengguna macOS sebaiknya meninjau [varian dan keterbatasan emulator](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) serta [dokumentasi emulator Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), daripada menganggap langkah-langkah Windows dapat langsung digunakan tanpa perubahan. Varian berbeda dalam dukungan platform dan fitur. Ikuti panduan impor sertifikat; jangan nonaktifkan validasi TLS. Petunjuk sumber ini ditinjau pada Desember 2026; UI emulator tidak diuji dalam pembaruan ini.

Emulator akan membuka jendela browser, tempat tampilan Explorer memungkinkan Anda menjelajahi dokumen.

![Tampilan Explorer pada Cosmos DB Emulator](../../../../translated_images/id/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Buat basis data lokal bernama `SampleDB` dan container bernama `Persons` dengan kunci partisi `/id`. Container menyimpan dokumen. Agar hasilnya dapat direproduksi, gunakan enam rekaman dari `PersonsData.json`, **bukan** kumpulan data “Start with Sample” yang bergantung pada versi. Dengan **New Item**, tempelkan satu objek setiap kali dan tambahkan string unik `id` (`"person-1"` hingga `"person-6"`), lalu simpan. Jangan salin array JSON terluar sebagai satu item. Jika menggunakan UI unggah massal, pastikan enam dokumen terpisah diimpor dan ID string unik dibuat atau dipertahankan.

![Menjelajahi data contoh di Cosmos DB Emulator](../../../../translated_images/id/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Membuat Kueri Data Dokumen dengan Cosmos DB Emulator

Kita juga dapat membuat kueri atas data contoh dengan mengeklik tombol SQL Query yang baru (tombol kedua dari kiri).

`SELECT * FROM c` menampilkan semua dokumen dalam container. Mari tambahkan klausa where dan cari semua orang yang berusia di bawah 40 tahun.

`SELECT * FROM c where c.age < 40`

 ![Menjalankan kueri SELECT pada data contoh di Cosmos DB Emulator untuk menemukan dokumen dengan nilai bidang usia kurang dari 40](../../../../translated_images/id/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Dengan enam orang yang disertakan, kueri menghasilkan **empat** dokumen: Christophe, Prema, Arthur, dan Zoe. Tangkapan layar lama menunjukkan data contoh yang berbeda; hasil Anda seharusnya sesuai dengan rekaman yang disertakan.

#### JSON dan Dokumen

JSON merepresentasikan objek, array, dan nilai primitif. File `PersonsData.json` berisi enam objek yang digunakan di atas. Pastikan ID string unik dan kunci partisi sudah benar sebelum mengimpor; respons JSON tidak otomatis menjadi item basis data yang valid.

Respons JSON dari API mungkin perlu disiapkan sebelum menjadi item basis data: periksa strukturnya, pengenal, kunci partisi, dan bidang yang dicadangkan. Contoh lama di bawah ini mewakili satu tweet yang diambil dari akun Twitter Microsoft dan disimpan sebagai dokumen.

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

Bidang yang perlu diperhatikan dalam dokumen ini adalah: `created_at`, `id`, dan `text`.

Ini adalah **cuplikan historis Twitter tahun 2021**, bukan petunjuk untuk memanggil API X/Twitter saat ini. Akun API tidak diperlukan. Saat mengimpor objek tweet yang disediakan, pertahankan `id`, `text` string `created_at`dan `_rid`, `_self`, `_etag`, `_attachments` ; hilangkan bidang `_ts` yang dibuat Cosmos. Emulator akan membuat metadatanya sendiri.

## 🚀 Tantangan


Gunakan sepuluh rekaman historis di `TwitterData.json` dalam container terpisah:

1. Buat salinan kerja terpisah dari file JSON. Untuk setiap objek, pertahankan `id`, `text` dan `created_at`; hapus bidang yang dibuat Cosmos dan disebutkan di atas.
1. Pilih **New Container**, pilih `SampleDB` basis data yang sudah ada, lalu beri nama container `Tweets`.
1. Atur kunci partisi ke `/id`. Pastikan Anda menggunakan **emulator lokal**, bukan akun Azure yang dikenai biaya.
1. Buka `Tweets` dan gunakan **Upload Item** untuk mengimpor salinan yang sudah dibersihkan. Jika varian emulator Anda tidak memiliki fitur unggah massal, gunakan **New Item** untuk setiap objek.
1. Jalankan `SELECT * FROM c` dan pastikan ada **sepuluh item terpisah**, yang masing-masing memiliki string unik aslinya `id`. Jangan simpan array terluar sebagai satu item.

Cobalah menjalankan beberapa kueri select untuk menemukan dokumen yang memiliki Microsoft di bidang teks. Petunjuk: coba gunakan kata kunci [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Kueri referensi: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Ikuti penggunaan huruf besar-kecil yang ditampilkan di sini: enam dari sepuluh objek tweet yang disediakan berisi `Microsoft`. Jika emulator tidak tersedia, Anda tetap dapat memeriksa JSON dan menerapkan filter Python yang setara (`'Microsoft' in item['text']`) untuk memahami data, tetapi ini **tidak memvalidasi** eksekusi kueri Cosmos.

### Validasi runtime opsional

Helper pemelihara [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) menjalankan impor dan kueri ini terhadap endpoint **NoSQL** yang sudah berjalan. Dalam mode emulator, helper membuat basis data validasi dengan nama unik, memeriksa kunci partisi dan proses bolak-balik dokumen, lalu hanya menghapus basis data tersebut. Helper juga memeriksa bahwa item duplikat ditolak dengan HTTP 409 dan kueri yang tidak valid menghasilkan HTTP 400. Helper tidak memasang emulator, menyediakan akun Azure, atau memvalidasi UI Data Explorer. `/id` Dari root repositori, pasang dependensi opsional ke lingkungan terisolasi:

Sebelum menjalankannya, berikan

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

secara privat melalui lingkungan Anda dan atur `COSMOS_KEY` ke endpoint HTTPS emulator Anda `COSMOS_ENDPOINT` nilai default-nya adalah (. Ikuti petunjuk resmi untuk mengimpor sertifikat; `https://localhost:8081/`)dapat diarahkan ke bundel sertifikat PEM tepercaya. Jangan pernah menonaktifkan verifikasi TLS atau memasukkan kunci ke repositori. Jumlah yang diharapkan adalah `COSMOS_CA_BUNDLE` 6 orang, 4 berusia di bawah 40 tahun, 10 tweet, dan 6 kecocokan Microsoft yang peka huruf besar-kecil **Dependensi atau konfigurasi yang tidak tersedia akan dilaporkan sebagai pemeriksaan terblokir, bukan berhasil.**. .

Pengujian cloud adalah jalur pengelola terpisah yang secara eksplisit diotorisasi dan menggunakan **autentikasi Microsoft Entra tanpa kunci**, bukan `COSMOS_KEY`. Pengelola yang berwenang harus terlebih dahulu menyiapkan sumber daya khusus `dsbeg-validate-*` akun NoSQL, sebuah `dsbeg-validation-*` basis data, dan `Persons`/`Tweets` kontainer kosong dengan kunci partisi `/id` melalui API manajemen Azure. Izin bidang data Entra tidak menggantikan izin manajemen untuk membuat basis data dan kontainer. Gunakan panduan [peran bidang data Cosmos DB asli](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), dengan membatasi peran Data Contributor bawaan hanya untuk basis data khusus tersebut.

Setelah memastikan identitas CLI dan langganan yang sedang masuk, berikan endpoint secara privat dan jalankan:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Dalam mode ini, helper hanya mengimpor dan mengkueri data; helper tidak membuat maupun menghapus basis data yang telah disiapkan. Pemilik sumber daya harus menghapus akun khusus/grup sumber daya melalui jalur `finally` pembersihan dan memverifikasi secara independen bahwa sumber daya sudah tidak ada, bahkan ketika validasi gagal. Laporan API yang berhasil tidak membuktikan bahwa pembersihan telah dilakukan. Jangan pernah memberikan izin yang mencakup seluruh langganan untuk pemeriksaan ini.

Pengujian cloud dapat menimbulkan biaya, dan hasilnya bukan bukti bahwa emulator lokal atau UI-nya berfungsi. Pull request biasa tidak boleh menyediakan sumber daya cloud atau menerima kredensial Azure. Pull request tersebut dapat menjalankan fixture pustaka standar dan pengujian isolasi dengan `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Kuis pascapelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Tinjauan & Belajar Mandiri

- Ada beberapa pemformatan dan fitur tambahan yang ditambahkan ke spreadsheet ini yang tidak dibahas dalam pelajaran ini. Microsoft memiliki [pustaka dokumentasi dan video yang besar](https://support.microsoft.com/excel) tentang Excel jika Anda tertarik untuk mempelajari lebih lanjut.

- Dokumentasi arsitektur ini merinci karakteristik berbagai jenis data non-relasional: [Data Non-relasional dan NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB adalah basis data non-relasional berbasis cloud yang juga dapat menyimpan berbagai jenis NoSQL yang disebutkan dalam pelajaran ini. Pelajari lebih lanjut tentang jenis-jenis ini dalam [Modul Microsoft Learn Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Tugas

[Soda Profits](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->