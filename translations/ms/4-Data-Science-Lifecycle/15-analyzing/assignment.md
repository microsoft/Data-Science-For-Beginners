# Meneroka untuk mencari jawapan

Ini ialah sambungan pelajaran sebelumnya, iaitu tugasan [tugasan](../14-Introduction/assignment.md), yang sekilas meninjau set data. Kini kita akan meneliti data dengan lebih mendalam.

Sekali lagi, soalan yang ingin diketahui oleh pelanggan ialah: **Adakah penumpang teksi kuning di New York City memberikan tip yang lebih banyak kepada pemandu pada musim sejuk atau musim panas?**

Pasukan anda berada pada peringkat [Menganalisis](README.md) dalam Kitar Hayat Sains Data, iaitu peringkat anda bertanggungjawab menjalankan analisis data penerokaan pada set data. Anda telah diberikan buku nota dan set data yang mengandungi 200 transaksi teksi dari Januari dan Julai 2019.

## Arahan

Dalam direktori ini terdapat [buku nota](assignment.ipynb) serta data daripada [Suruhanjaya Teksi & Limusin](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Rujuk [kamus set data](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) dan [panduan pengguna](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) untuk mendapatkan maklumat lanjut tentang data tersebut.


Gunakan beberapa teknik dalam pelajaran ini untuk menjalankan analisis data penerokaan anda sendiri dalam buku nota (tambah sel jika anda mahu) dan jawab soalan berikut:

- Apakah faktor lain dalam data yang boleh mempengaruhi jumlah tip?
- Lajur manakah yang berkemungkinan besar tidak diperlukan untuk menjawab soalan pelanggan?
- Berdasarkan maklumat yang diberikan setakat ini, adakah data tersebut memberikan sebarang bukti tentang tingkah laku pemberian tip mengikut musim?


## Rubrik

| Kriteria | Cemerlang | Memadai | Perlu Penambahbaikan |
| --- | --- | --- | --- |
| Penerokaan yang boleh dihasilkan semula | Buku nota dijalankan dari direktori ini; menyemak 200 baris, tarikh, nilai yang hilang dan unit, serta mendokumenkan sebarang penapisan. | Kod berjalan dan merangkumi ringkasan asas. | Hasil tidak dapat dihasilkan semula atau penapis tidak dijelaskan. |
| Perbandingan | Membandingkan Januari dan Julai menggunakan ringkasan dan carta berlabel; membezakan jumlah tip daripada peratus tip serta mengendalikan tambang sifar dengan jelas. | Membuat perbandingan berlabel dengan satu ringkasan yang sesuai. | Membandingkan kuantiti yang tidak setara atau tidak menjelaskan unit. |
| Bias dan faktor pengeliruan | Membincangkan jenis pembayaran (tip tunai tidak direkodkan), tambang/tempoh perjalanan dan sampel kecil yang tidak mewakili. | Menerangkan sekurang-kurangnya satu faktor pengeliruan atau batasan pensampelan yang berkaitan. | Menganggap korelasi sebagai bukti bahawa musim menyebabkan pemberian tip. |
| Jawapan | Menjawab ketiga-tiga soalan dengan bukti dan menyatakan ketidakpastian; “bukti tidak mencukupi” boleh diterima. | Menjawab soalan dengan sedikit bukti. | Memaksakan kesimpulan musim sejuk/atau musim panas tanpa sokongan. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->