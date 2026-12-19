# Memaparkan data lapangan terbang

Anda telah diberikan sebuah [pangkalan data](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) yang dibina menggunakan [SQLite](https://sqlite.org/index.html) yang mengandungi maklumat tentang lapangan terbang. Skemanya dipaparkan di bawah. Anda akan menggunakan [sambungan SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) dalam [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) untuk memaparkan maklumat tentang lapangan terbang di bandar yang berlainan.

## Arahan

Untuk memulakan tugasan ini, anda perlu melakukan beberapa langkah. Anda perlu memasang sedikit peralatan dan memuat turun pangkalan data sampel.

### Sediakan sistem anda

Anda boleh menggunakan Visual Studio Code dan sambungan SQLite untuk berinteraksi dengan pangkalan data.

1. Layari [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) dan ikuti arahan untuk memasang Visual Studio Code
1. Pasang sambungan [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) seperti yang diarahkan pada halaman Marketplace

### Muat turun dan buka pangkalan data

Seterusnya, anda akan memuat turun dan membuka pangkalan data.

1. Muat turun [fail pangkalan data daripada GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) dan simpan dalam direktori
1. Buka Visual Studio Code
1. Buka pangkalan data dalam sambungan SQLite dengan memilih **Ctl-Shift-P** (atau **Cmd-Shift-P** pada Mac) dan menaip `SQLite: Open database`
1. Pilih **Pilih pangkalan data daripada fail** dan buka fail **airports.db** yang anda muat turun sebelum ini
1. Selepas membuka pangkalan data (anda tidak akan melihat sebarang perubahan pada skrin), cipta tetingkap pertanyaan baharu dengan memilih **Ctl-Shift-P** (atau **Cmd-Shift-P** pada Mac) dan menaip `SQLite: New query`

Setelah dibuka, tetingkap pertanyaan baharu boleh digunakan untuk menjalankan pernyataan SQL pada pangkalan data. Anda boleh menggunakan arahan **Ctl-Shift-Q** (atau **Cmd-Shift-Q** pada Mac) untuk menjalankan pertanyaan pada pangkalan data.

> [!NOTE] 
> Untuk mendapatkan maklumat lanjut tentang sambungan SQLite, anda boleh merujuk [dokumentasi](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Skema pangkalan data

Skema pangkalan data ialah reka bentuk dan strukturnya. Pangkalan data **airports** mempunyai dua jadual, `cities`, yang mengandungi senarai bandar di United Kingdom dan Ireland, dan `airports`, yang mengandungi senarai semua lapangan terbang. Oleh sebab sesetengah bandar mungkin mempunyai beberapa lapangan terbang, dua jadual dicipta untuk menyimpan maklumat tersebut. Dalam latihan ini, anda akan menggunakan cantuman untuk memaparkan maklumat tentang bandar yang berlainan.

| Bandar           |
| ---------------- |
| id (PK, integer) |
| city (teks)      |
| country (teks)   |

| Lapangan terbang                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (teks)                      |
| code (teks)                      |
| city_id (FK kepada id dalam **Cities**) |

## Tugasan

Cipta pertanyaan untuk mendapatkan maklumat berikut:

1. semua nama bandar dalam jadual `Cities` jadual
1. semua bandar di Ireland dalam jadual `Cities` jadual
1. semua nama lapangan terbang berserta bandar dan negaranya
1. semua lapangan terbang di London, United Kingdom

## Rubrik

| Cemerlang | Memadai | Perlu penambahbaikan |
| --------- | -------- | ----------------- |
| Empat pertanyaan baca sahaja yang boleh dilaksanakan mengembalikan lajur yang diminta dan baris yang betul; menerangkan lapangan terbang yang tidak sepadan | Sekurang-kurangnya tiga pertanyaan berfungsi, tetapi cantuman atau tafsiran memerlukan penjelasan | Kurang daripada tiga pertanyaan yang betul atau cantuman tanpa kunci yang sepadan |

## Pertanyaan rujukan dan semakan

Repositori ini sudah mengandungi `airports.db`; muat turun tidak diperlukan selepas pengklonan. Editor yang menyokong SQLite atau pustaka standard Python `sqlite3` boleh membuat pertanyaan secara setempat. Jangan edit pangkalan data untuk menyelaraskan jumlah rekod.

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

Bagi versi yang disertakan, jangkakan **170**, **16**, **180** dan **6** baris masing-masing. Terdapat 181 lapangan terbang, tetapi satu daripadanya tidak mempunyai bandar yang sepadan; cantuman dalaman mengecualikannya. Cari lapangan terbang itu menggunakan `LEFT JOIN` dan `WHERE cities.id IS NULL`. Cantuman juga boleh menambah bilangan baris apabila kunci tidak unik, jadi sentiasa periksa kunci dan jangan anggap saiz jadual adalah sama.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->