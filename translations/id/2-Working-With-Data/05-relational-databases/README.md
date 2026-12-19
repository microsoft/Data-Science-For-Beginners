# Bekerja dengan Data: Database Relasional

|![ Sketchnote oleh [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/id/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Bekerja dengan Data: Database Relasional - _Sketchnote oleh [@nitya](https://twitter.com/nitya)_ |

Kemungkinan besar, sebelumnya Anda pernah menggunakan spreadsheet untuk menyimpan informasi. Anda memiliki sekumpulan baris dan kolom, dengan baris berisi informasi (atau data), dan kolom menjelaskan informasi tersebut (yang terkadang disebut metadata). Database relasional dibangun berdasarkan prinsip utama kolom dan baris dalam tabel ini, sehingga informasi dapat tersebar di beberapa tabel. Dengan demikian, Anda dapat mengolah data yang lebih kompleks, menghindari duplikasi, dan memiliki fleksibilitas dalam menjelajahi data. Mari kita pelajari konsep database relasional.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Semuanya dimulai dari tabel

Inti dari database relasional adalah tabel. Sama seperti spreadsheet, tabel merupakan kumpulan kolom dan baris. Baris berisi data atau informasi yang ingin kita olah, seperti nama kota atau jumlah curah hujan. Kolom menjelaskan data yang disimpannya.

Mari mulai penjelajahan kita dengan membuat tabel untuk menyimpan informasi tentang kota. Kita dapat memulainya dengan nama kota dan negara. Informasi ini dapat disimpan dalam tabel seperti berikut:

| Kota     | Negara       |
| -------- | ------------- |
| Tokyo    | Jepang         |
| Atlanta  | Amerika Serikat |
| Auckland | Selandia Baru   |

Perhatikan bahwa nama kolom **Kota** dan **Negara** menjelaskan data yang disimpan, dan setiap baris berisi informasi tentang satu kota.

## Kekurangan pendekatan satu tabel

Tabel di atas mungkin terasa cukup familier bagi Anda. Mari tambahkan beberapa data ke database kita yang sedang berkembang ini—curah hujan tahunan (dalam milimeter). Kita akan berfokus pada tahun 2018, 2019, dan 2020. Jika kita menambahkan data untuk Tokyo, tabelnya mungkin akan terlihat seperti ini:

| Kota  | Negara | Tahun | Jumlah |
| ----- | ------- | ---- | ------ |
| Tokyo | Jepang   | 2020 | 1690   |
| Tokyo | Jepang   | 2019 | 1874   |
| Tokyo | Jepang   | 2018 | 1445   |

Apa yang Anda perhatikan pada tabel kita? Mungkin Anda menyadari bahwa nama dan negara kota yang sama terus berulang. Hal ini dapat menghabiskan cukup banyak ruang penyimpanan, dan sebagian besar salinannya tidak diperlukan. Lagi pula, Tokyo hanya memiliki satu nama yang kita perlukan.

Baiklah, mari coba cara lain. Kita tambahkan kolom baru untuk setiap tahun:

| Kota     | Negara       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Jepang         | 1445 | 1874 | 1690 |
| Atlanta  | Amerika Serikat | 1779 | 1111 | 1683 |
| Auckland | Selandia Baru   | 1386 | 942  | 1176 |

Cara ini menghindari pengulangan baris, tetapi menimbulkan beberapa tantangan lain. Kita perlu mengubah struktur tabel setiap kali ada tahun baru. Selain itu, seiring bertambahnya data, menyimpan tahun sebagai kolom akan mempersulit pengambilan dan penghitungan nilai.

Itulah sebabnya kita memerlukan beberapa tabel dan relasi. Dengan memisahkan data, kita dapat menghindari duplikasi dan memiliki lebih banyak fleksibilitas dalam mengolahnya.

## Konsep relasi

Mari kembali ke data kita dan tentukan cara memisahkannya. Kita tahu bahwa kita ingin menyimpan nama dan negara kota, jadi informasi ini paling sesuai disimpan dalam satu tabel.

| Kota     | Negara       |
| -------- | ------------- |
| Tokyo    | Jepang         |
| Atlanta  | Amerika Serikat |
| Auckland | Selandia Baru   |

Namun, sebelum membuat tabel berikutnya, kita perlu mencari cara untuk merujuk ke setiap kota. Kita memerlukan suatu bentuk pengenal, ID, atau (dalam istilah teknis database) kunci utama. Kunci utama adalah nilai yang digunakan untuk mengidentifikasi satu baris tertentu dalam tabel. Nilai ini dapat didasarkan pada suatu nilai itu sendiri (misalnya, kita dapat menggunakan nama kota), tetapi hampir selalu sebaiknya berupa angka atau pengenal lainnya. Kita tidak ingin ID berubah karena hal itu akan merusak relasi. Dalam kebanyakan kasus, kunci utama atau ID dibuat secara otomatis dalam bentuk angka.

> ✅ Kunci utama sering disingkat PK

### kota

| city_id | Kota     | Negara       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Jepang         |
| 2       | Atlanta  | Amerika Serikat |
| 3       | Auckland | Selandia Baru   |

> ✅ Dalam tabel ini, setiap `city_id` merupakan kunci utama: nilainya harus unik dan tidak boleh null. Indeks DataFrame pandas yang akan diperkenalkan nanti tidak otomatis menjadi kunci utama; pandas mengizinkan label indeks duplikat kecuali Anda memeriksa atau membatasinya.

Setelah tabel kota dibuat, mari simpan data curah hujan. Daripada mengulang deskripsi lengkap setiap kota, kita dapat merujuk ke ID-nya. Di sini, kita memberikan setiap catatan curah hujan sebuah `rainfall_id` kunci utama. Kunci utama juga dapat terdiri dari beberapa kolom: untuk satu pengukuran tahunan per kota, `(city_id, year)` dapat berupa kombinasi unik.

### curah hujan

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

Perhatikan **city_id** kolom di dalam tabel **rainfall** yang baru dibuat. Kolom ini berisi nilai yang merujuk ke ID dalam tabel **cities** . Dalam istilah teknis data relasional, ini disebut **kunci asing**; —kunci utama dari tabel lain. Anggap saja sebagai referensi atau penunjuk. **city_id** 1 merujuk ke Tokyo.

> [!NOTE] 
> Kunci asing sering disingkat FK

## Mengambil data

Setelah data dipisahkan ke dalam dua tabel, mungkin Anda bertanya-tanya bagaimana cara mengambilnya. Jika kita menggunakan database relasional seperti MySQL, SQL Server, atau Oracle, kita dapat menggunakan bahasa yang disebut Structured Query Language atau SQL. SQL (terkadang dilafalkan sequel) adalah bahasa standar yang digunakan untuk mengambil dan mengubah data dalam database relasional.

Untuk mengambil data, gunakan perintah `SELECT`. Pada intinya, Anda **select** kolom yang ingin ditampilkan **from** tabel tempat kolom tersebut berada. Jika Anda hanya ingin menampilkan nama kota, Anda dapat menggunakan perintah berikut:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` adalah tempat Anda mencantumkan kolom, sedangkan `FROM` adalah tempat Anda mencantumkan tabel.

> [!NOTE] 
> Sintaks SQL tidak membedakan huruf besar dan kecil, artinya `select` dan `SELECT` memiliki arti yang sama. Namun, bergantung pada jenis database yang digunakan, nama kolom dan tabel mungkin membedakan huruf besar dan kecil. Karena itu, praktik terbaiknya adalah selalu memperlakukan semuanya dalam pemrograman seolah-olah huruf besar dan kecil dibedakan. Saat menulis kueri SQL, konvensi umumnya adalah menuliskan kata kunci dengan huruf kapital semua.

Kueri di atas akan menampilkan semua kota. Misalkan kita hanya ingin menampilkan kota-kota di Selandia Baru. Kita memerlukan semacam filter. Kata kunci SQL untuk ini adalah `WHERE`, atau “di mana suatu kondisi bernilai benar”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Tujuan pembelajaran dan prasyarat

Dengan menggunakan tabel yang diperkenalkan di atas, Anda akan memilih kolom, memfilter baris, dan menggabungkan catatan berdasarkan kunci. Bacaan ini tidak memerlukan akun atau server database. Untuk tugas, gunakan file SQLite yang disertakan dan klien SQLite lokal; kueri referensi menjelaskan jumlah yang diharapkan dan baris yang tidak cocok.

## Menggabungkan data

Sampai saat ini, kita telah mengambil data dari satu tabel. Sekarang kita ingin menggabungkan data dari **cities** dan **rainfall**. Hal ini dilakukan dengan *menggabungkan* keduanya. Dengan demikian, Anda membuat semacam sambungan antara kedua tabel dan mencocokkan nilai dari sebuah kolom di setiap tabel.

Dalam contoh kita, kita akan mencocokkan kolom **city_id** di dalam **rainfall** dengan kolom **city_id** di dalam **cities**. Ini akan mencocokkan nilai curah hujan dengan kota yang bersangkutan. Jenis penggabungan yang akan kita lakukan disebut *inner* join, yang berarti baris yang tidak cocok dengan baris mana pun dari tabel lain tidak akan ditampilkan. Dalam kasus kita, setiap kota memiliki data curah hujan, jadi semuanya akan ditampilkan.

Mari ambil data curah hujan tahun 2019 untuk semua kota.

Kita akan melakukannya secara bertahap. Langkah pertama adalah menggabungkan data dengan menentukan kolom untuk sambungannya— **city_id** seperti yang disorot sebelumnya.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Kita telah menyorot kedua kolom yang diinginkan, serta menunjukkan bahwa kita ingin menggabungkan tabel berdasarkan **city_id**. Sekarang kita dapat menambahkan pernyataan `WHERE` untuk memfilter data sehingga hanya tahun 2019 yang ditampilkan.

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

## Ringkasan

Database relasional berpusat pada pembagian informasi ke beberapa tabel, yang kemudian digabungkan kembali untuk ditampilkan dan dianalisis. Cara ini memberikan fleksibilitas tinggi untuk melakukan perhitungan dan memanipulasi data dengan cara lain. Anda telah mempelajari konsep inti database relasional dan cara menggabungkan dua tabel.

## 🚀 Tantangan

Ada banyak database relasional yang tersedia di internet. Anda dapat menjelajahi data dengan menggunakan keterampilan yang telah dipelajari di atas.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Tinjauan & Belajar Mandiri

Ada beberapa sumber yang tersedia di [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) agar Anda dapat terus menjelajahi SQL dan konsep database relasional

- [Jelaskan konsep data relasional](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Mulai membuat kueri dengan Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL adalah salah satu versi SQL)
- [Materi SQL di Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Tugas

[Menampilkan data bandara](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->