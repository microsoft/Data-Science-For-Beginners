# Menelusuri untuk mencari jawaban

Ini adalah kelanjutan dari [tugas](../14-Introduction/assignment.md), yang sekilas membahas kumpulan data. Sekarang kita akan menelaah data tersebut lebih dalam.

Sekali lagi, pertanyaan yang ingin diketahui klien adalah: **Apakah penumpang taksi kuning di New York City memberi tip lebih banyak kepada pengemudi pada musim dingin atau musim panas?**

Tim Anda berada pada tahap [Analisis](README.md) dalam Siklus Ilmu Data, yang bertanggung jawab melakukan analisis data eksploratif pada kumpulan data. Anda telah diberi notebook dan kumpulan data yang berisi 200 transaksi taksi dari Januari dan Juli 2019.

## Petunjuk

Di direktori ini terdapat sebuah [notebook](assignment.ipynb) serta data dari [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Lihat [kamus kumpulan data](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) dan [panduan pengguna](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) untuk informasi lebih lanjut tentang data tersebut.


Gunakan beberapa teknik dalam pelajaran ini untuk melakukan EDA Anda sendiri di notebook (tambahkan sel jika Anda mau) dan jawab pertanyaan berikut:

- Faktor lain apa dalam data yang dapat memengaruhi jumlah tip?
- Kolom mana yang kemungkinan besar tidak diperlukan untuk menjawab pertanyaan klien?
- Berdasarkan informasi yang tersedia sejauh ini, apakah data tersebut tampaknya memberikan bukti adanya perilaku memberi tip musiman?


## Rubrik

| Kriteria | Sangat Baik | Memadai | Perlu Peningkatan |
| --- | --- | --- | --- |
| Eksplorasi yang dapat direproduksi | Notebook dapat dijalankan dari direktori ini; memeriksa 200 baris, tanggal, nilai yang hilang, dan satuan, serta mendokumentasikan pemfilteran apa pun. | Kode dapat dijalankan dan mencakup ringkasan dasar. | Hasil tidak dapat direproduksi atau pemfilteran tidak dijelaskan. |
| Perbandingan | Membandingkan Januari dan Juli menggunakan ringkasan dan grafik berlabel; membedakan jumlah tip dari persentase tip dan secara eksplisit menangani tarif nol. | Membuat perbandingan berlabel dengan satu ringkasan yang sesuai. | Membandingkan besaran yang tidak sepadan atau tidak menjelaskan satuannya. |
| Bias dan faktor perancu | Membahas jenis pembayaran (tip tunai tidak dicatat), tarif/durasi perjalanan, dan sampel kecil yang tidak representatif. | Menjelaskan setidaknya satu faktor perancu atau keterbatasan pengambilan sampel yang relevan. | Menganggap korelasi sebagai bukti bahwa musim menyebabkan orang memberi tip. |
| Jawaban | Menjawab ketiga pertanyaan dengan bukti dan menyatakan ketidakpastian; “bukti tidak memadai” dapat diterima. | Menjawab pertanyaan dengan beberapa bukti. | Memaksakan kesimpulan musim dingin/musim panas tanpa bukti pendukung. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->