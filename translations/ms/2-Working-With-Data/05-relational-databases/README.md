# Bekerja dengan Data: Pangkalan Data Hubungan

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ms/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Bekerja dengan Data: Pangkalan Data Hubungan - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Kemungkinan besar anda pernah menggunakan hamparan untuk menyimpan maklumat. Anda mempunyai satu set baris dan lajur, dengan baris mengandungi maklumat (atau data), dan lajur menerangkan maklumat tersebut (kadangkala dipanggil metadata). Pangkalan data hubungan dibina berasaskan prinsip teras lajur dan baris dalam jadual ini, yang membolehkan maklumat disebarkan merentasi berbilang jadual. Ini membolehkan anda mengendalikan data yang lebih kompleks, mengelakkan penduaan dan mempunyai fleksibiliti dalam cara anda meneroka data. Mari kita terokai konsep pangkalan data hubungan.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Semuanya bermula dengan jadual

Pada terasnya, pangkalan data hubungan mempunyai jadual. Seperti hamparan, jadual ialah himpunan lajur dan baris. Baris mengandungi data atau maklumat yang ingin kita gunakan, seperti nama bandar atau jumlah hujan. Lajur menerangkan data yang disimpannya.

Mari mulakan penerokaan kita dengan membuat jadual untuk menyimpan maklumat tentang bandar. Kita boleh bermula dengan nama dan negara bandar tersebut. Anda boleh menyimpannya dalam jadual seperti berikut:

| Bandar     | Negara       |
| -------- | ------------- |
| Tokyo    | Jepun         |
| Atlanta  | Amerika Syarikat |
| Auckland | New Zealand   |

Perhatikan bahawa nama lajur **Bandar** dan **Negara** menerangkan data yang disimpan, dan setiap baris mengandungi maklumat tentang sebuah bandar.

## Kelemahan pendekatan menggunakan satu jadual

Kemungkinan besar jadual di atas agak biasa bagi anda. Mari tambahkan beberapa data lagi pada pangkalan data kita yang sedang berkembang - jumlah hujan tahunan (dalam milimeter). Kita akan menumpukan perhatian pada tahun 2018, 2019 dan 2020. Jika kita menambahkannya untuk Tokyo, jadualnya mungkin kelihatan seperti ini:

| Bandar  | Negara | Tahun | Jumlah |
| ----- | ------- | ---- | ------ |
| Tokyo | Jepun   | 2020 | 1690   |
| Tokyo | Jepun   | 2019 | 1874   |
| Tokyo | Jepun   | 2018 | 1445   |

Apakah yang anda perhatikan tentang jadual kita? Anda mungkin menyedari bahawa kita mengulang nama dan negara bandar itu berkali-kali. Ini boleh menggunakan ruang storan yang agak banyak, sedangkan salinan berulang sebahagian besarnya tidak diperlukan. Lagipun, Tokyo hanya mempunyai satu nama yang kita perlukan.

Baiklah, mari cuba cara lain. Mari tambah lajur baharu bagi setiap tahun:

| Bandar     | Negara       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Jepun         | 1445 | 1874 | 1690 |
| Atlanta  | Amerika Syarikat | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Walaupun cara ini mengelakkan pengulangan baris, ia menimbulkan beberapa cabaran lain. Kita perlu mengubah struktur jadual setiap kali tahun baharu ditambah. Selain itu, apabila data kita bertambah, menyimpan tahun sebagai lajur akan menyukarkan usaha mendapatkan dan mengira nilai.

Sebab itulah kita memerlukan berbilang jadual dan perhubungan. Dengan memisahkan data, kita dapat mengelakkan penduaan dan mempunyai lebih banyak fleksibiliti dalam cara kita mengendalikan data.

## Konsep perhubungan

Mari kembali kepada data kita dan tentukan cara untuk memisahkannya. Kita tahu bahawa kita mahu menyimpan nama dan negara bagi bandar, jadi kemungkinan besar cara terbaik ialah menyimpannya dalam satu jadual.

| Bandar     | Negara       |
| -------- | ------------- |
| Tokyo    | Jepun         |
| Atlanta  | Amerika Syarikat |
| Auckland | New Zealand   |

Namun, sebelum membuat jadual seterusnya, kita perlu memikirkan cara merujuk setiap bandar. Kita memerlukan sejenis pengecam, ID atau (dalam istilah teknikal pangkalan data) kunci primer. Kunci primer ialah nilai yang digunakan untuk mengenal pasti satu baris tertentu dalam jadual. Walaupun kunci ini boleh berdasarkan nilai itu sendiri (contohnya, kita boleh menggunakan nama bandar), hampir sentiasa lebih baik jika kunci itu berupa nombor atau pengecam lain. Kita tidak mahu ID itu berubah kerana perubahan tersebut akan memutuskan perhubungan. Dalam kebanyakan kes, anda akan mendapati kunci primer atau ID dijana secara automatik sebagai nombor.

> ✅ Kunci primer sering disingkatkan sebagai PK

### cities

| city_id | Bandar     | Negara       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Jepun         |
| 2       | Atlanta  | Amerika Syarikat |
| 3       | Auckland | New Zealand   |

> ✅ Dalam jadual ini, setiap `city_id` ialah kunci primer: nilainya mestilah unik dan bukan null. Indeks DataFrame pandas, yang diperkenalkan kemudian, tidak secara automatik menjadi kunci primer; pandas membenarkan label indeks pendua melainkan anda menyemak atau mengehadkannya.

Setelah jadual cities dibuat, mari simpan data hujan. Daripada mengulang keseluruhan perihalan setiap bandar, kita boleh merujuk ID-nya. Di sini kita memberikan setiap rekod hujan satu `rainfall_id` kunci primer. Kunci primer juga boleh terdiri daripada beberapa lajur: bagi satu ukuran tahunan untuk setiap bandar, `(city_id, year)` boleh menjadi gabungan yang unik.

### rainfall

| rainfall_id | city_id | Tahun | Jumlah |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Perhatikan **city_id** lajur di dalam jadual **rainfall** baharu itu. Lajur ini mengandungi nilai yang merujuk ID dalam jadual **cities** . Dalam istilah teknikal data hubungan, ini dipanggil **kunci asing**; ia ialah kunci primer daripada jadual lain. Anda boleh menganggapnya sebagai rujukan atau penunjuk. **city_id** 1 merujuk kepada Tokyo.

> [!NOTE] 
> Kunci asing sering disingkatkan sebagai FK

## Mendapatkan data

Setelah data kita dipisahkan kepada dua jadual, anda mungkin tertanya-tanya bagaimana untuk mendapatkannya semula. Jika kita menggunakan pangkalan data hubungan seperti MySQL, SQL Server atau Oracle, kita boleh menggunakan bahasa yang dipanggil Structured Query Language atau SQL. SQL (kadangkala disebut sebagai sequel) ialah bahasa piawai yang digunakan untuk mendapatkan dan mengubah suai data dalam pangkalan data hubungan.

Untuk mendapatkan data, anda menggunakan arahan `SELECT`. Pada asasnya, anda **memilih** lajur yang ingin dilihat **daripada** jadual yang mengandunginya. Jika anda hanya mahu memaparkan nama bandar, anda boleh menggunakan arahan berikut:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` ialah tempat anda menyenaraikan lajur, manakala `FROM` ialah tempat anda menyenaraikan jadual.

> [!NOTE] 
> Sintaks SQL tidak peka huruf besar-kecil, yang bermaksud `select` dan `SELECT` mempunyai maksud yang sama. Walau bagaimanapun, bergantung pada jenis pangkalan data yang anda gunakan, lajur dan jadual mungkin peka huruf besar-kecil. Oleh itu, amalan terbaik ialah sentiasa menganggap segala-galanya dalam pengaturcaraan peka huruf besar-kecil. Semasa menulis pertanyaan SQL, kebiasaannya kata kunci ditulis menggunakan huruf besar sepenuhnya.

Pertanyaan di atas akan memaparkan semua bandar. Katakan kita hanya mahu memaparkan bandar di New Zealand. Kita memerlukan sejenis penapis. Kata kunci SQL untuk tujuan ini ialah `WHERE`, atau "di mana sesuatu itu benar".

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Objektif pembelajaran dan prasyarat

Dengan menggunakan jadual yang diperkenalkan di atas, anda akan memilih lajur, menapis baris dan mencantumkan rekod menggunakan kunci. Bahan bacaan ini tidak memerlukan akaun atau pelayan pangkalan data. Untuk tugasan, gunakan fail SQLite yang disertakan bersama dan klien SQLite setempat; pertanyaan rujukan menerangkan bilangan yang dijangka dan baris yang tidak sepadan.

## Mencantumkan data

Sehingga kini, kita mendapatkan data daripada satu jadual sahaja. Kini kita mahu menggabungkan data daripada kedua-dua jadual **cities** dan **rainfall**. Cara untuk melakukannya ialah dengan *mencantumkan* kedua-duanya. Pada asasnya, anda akan membentuk sambungan antara dua jadual dan memadankan nilai daripada satu lajur dalam setiap jadual.

Dalam contoh kita, kita akan memadankan lajur **city_id** dalam **rainfall** dengan lajur **city_id** dalam **cities**. Ini akan memadankan nilai hujan dengan bandar yang berkenaan. Jenis cantuman yang akan kita lakukan dipanggil cantuman *dalaman* , iaitu jika terdapat baris yang tidak sepadan dengan mana-mana baris daripada jadual lain, baris tersebut tidak akan dipaparkan. Dalam kes kita, setiap bandar mempunyai data hujan, jadi semuanya akan dipaparkan.

Mari dapatkan data hujan bagi tahun 2019 untuk semua bandar kita.

Kita akan melakukannya secara berperingkat. Langkah pertama ialah mencantumkan data dengan menyatakan lajur yang menjadi penghubung - **city_id** seperti yang diserlahkan sebelum ini.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Kita telah menyerlahkan dua lajur yang dikehendaki serta hakikat bahawa kita mahu mencantumkan jadual menggunakan **city_id**. Kini kita boleh menambah pernyataan `WHERE` untuk menapis data supaya hanya tahun 2019 dipaparkan.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Rumusan

Pangkalan data hubungan berasaskan pembahagian maklumat kepada berbilang jadual, yang kemudiannya digabungkan semula untuk dipaparkan dan dianalisis. Cara ini memberikan fleksibiliti yang tinggi untuk melakukan pengiraan dan memanipulasi data dengan cara lain. Anda telah mempelajari konsep teras pangkalan data hubungan dan cara mencantumkan dua jadual.

## 🚀 Cabaran

Terdapat banyak pangkalan data hubungan yang tersedia di internet. Anda boleh meneroka data dengan menggunakan kemahiran yang telah dipelajari di atas.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Ulang Kaji & Pembelajaran Kendiri

Terdapat beberapa sumber yang tersedia di [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) untuk anda meneruskan penerokaan konsep SQL dan pangkalan data hubungan

- [Huraikan konsep data hubungan](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Mulakan Pertanyaan dengan Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL ialah versi SQL)
- [Kandungan SQL di Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Tugasan

[Memaparkan data lapangan terbang](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->