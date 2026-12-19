# Menampilkan data bandara

Anda telah diberi sebuah [basis data](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) yang dibangun menggunakan [SQLite](https://sqlite.org/index.html) yang berisi informasi tentang bandara. Skemanya ditampilkan di bawah. Anda akan menggunakan [ekstensi SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) di [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) untuk menampilkan informasi bandara di berbagai kota.

## Petunjuk

Untuk memulai tugas ini, Anda perlu melakukan beberapa langkah. Anda perlu memasang sejumlah alat dan mengunduh basis data contoh.

### Siapkan sistem Anda

Anda dapat menggunakan Visual Studio Code dan ekstensi SQLite untuk berinteraksi dengan basis data.

1. Buka [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) dan ikuti petunjuk untuk memasang Visual Studio Code
1. Pasang ekstensi [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) sesuai petunjuk di halaman Marketplace

### Unduh dan buka basis data

Selanjutnya, Anda akan mengunduh dan membuka basis data.

1. Unduh [file basis data dari GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) dan simpan ke sebuah direktori
1. Buka Visual Studio Code
1. Buka basis data di ekstensi SQLite dengan memilih **Ctl-Shift-P** (atau **Cmd-Shift-P** di Mac) lalu mengetik `SQLite: Open database`
1. Pilih **Pilih basis data dari file** dan buka file **airports.db** yang sebelumnya Anda unduh
1. Setelah membuka basis data (Anda tidak akan melihat perubahan di layar), buat jendela kueri baru dengan memilih **Ctl-Shift-P** (atau **Cmd-Shift-P** di Mac) lalu mengetik `SQLite: New query`

Setelah terbuka, jendela kueri baru dapat digunakan untuk menjalankan pernyataan SQL pada basis data. Anda dapat menggunakan perintah **Ctl-Shift-Q** (atau **Cmd-Shift-Q** di Mac) untuk menjalankan kueri pada basis data.

> [!NOTE] 
> Untuk informasi selengkapnya tentang ekstensi SQLite, Anda dapat membaca [dokumentasi](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Skema basis data

Skema basis data adalah desain dan struktur tabelnya. Basis data **airports** memiliki dua tabel, `cities`, yang berisi daftar kota di Britania Raya dan Irlandia, serta `airports`, yang berisi daftar semua bandara. Karena beberapa kota mungkin memiliki lebih dari satu bandara, dua tabel dibuat untuk menyimpan informasi tersebut. Dalam latihan ini, Anda akan menggunakan join untuk menampilkan informasi tentang berbagai kota.

| Kota           |
| ---------------- |
| id (PK, integer) |
| city (teks)      |
| country (teks)   |

| Bandara                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (teks)                      |
| code (teks)                      |
| city_id (FK ke id dalam **Kota**) |

## Tugas

Buat kueri untuk menampilkan informasi berikut:

1. semua nama kota dalam tabel `Cities` tabel
1. semua kota di Irlandia dalam tabel `Cities` tabel
1. semua nama bandara beserta kota dan negaranya
1. semua bandara di London, Britania Raya

## Rubrik penilaian

| Sangat Baik | Memadai | Perlu Perbaikan |
| --------- | -------- | ----------------- |
| Empat kueri hanya-baca yang dapat dijalankan mengembalikan kolom dan baris yang diminta dengan benar; menjelaskan bandara yang tidak cocok | Setidaknya tiga kueri berfungsi, tetapi join atau interpretasinya perlu diperjelas | Kurang dari tiga kueri yang benar, atau join tanpa kunci yang cocok |

## Kueri referensi dan pemeriksaan

Repositori ini sudah menyertakan `airports.db`; tidak perlu mengunduhnya setelah melakukan clone. Editor yang mendukung SQLite atau pustaka standar Python `sqlite3` dapat menguerinya secara lokal. Jangan mengedit basis data agar jumlahnya sesuai.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Untuk versi yang disertakan, jumlah yang diharapkan adalah **170**, **16**, **180** dan **6** baris. Ada 181 bandara, tetapi satu tidak memiliki kota yang cocok; inner join akan mengecualikannya. Temukan bandara tersebut dengan `LEFT JOIN` dan `WHERE cities.id IS NULL`. Join juga dapat meningkatkan jumlah baris jika kuncinya tidak unik, jadi selalu periksa kunci daripada menganggap jumlah baris tabel sama.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->