# Menilai Dataset

Seorang klien menghubungi tim Anda untuk meminta bantuan menyelidiki kebiasaan belanja musiman pelanggan taksi di New York City.

Mereka ingin mengetahui: **Apakah penumpang taksi kuning di New York City memberikan tip lebih banyak kepada pengemudi pada musim dingin atau musim panas?**

Tim Anda berada pada tahap [Pengumpulan](README.md#capturing) dalam Siklus Hidup Ilmu Data dan Anda bertanggung jawab menangani dataset. Anda telah diberikan sebuah notebook dan [data](../../../../data/taxi.csv) untuk dijelajahi.

Di direktori ini terdapat sebuah [notebook](notebook.ipynb) yang menggunakan Python untuk memuat data perjalanan taksi kuning dari [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Anda juga dapat membuka file data taksi di editor teks atau perangkat lunak spreadsheet seperti Excel.

## Petunjuk

- Nilailah apakah data dalam dataset ini dapat membantu menjawab pertanyaan tersebut.
- Jelajahi [katalog NYC Open Data](https://data.cityofnewyork.us/browse). Identifikasi dataset tambahan yang berpotensi membantu menjawab pertanyaan klien.
- Tuliskan tiga pertanyaan yang akan Anda ajukan kepada klien untuk memperjelas masalahnya.

Lihat [kamus data](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) dan [panduan pengguna](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) untuk informasi lebih lanjut.

## Rubrik

| Kriteria | Sangat Baik | Memadai | Perlu Perbaikan |
| --- | --- | --- | --- |
| Kesesuaian data | Memeriksa tanggal, satuan, nilai yang hilang, dan sampel 200 baris; membedakan sampel ini dari seluruh perjalanan di NYC. Menjelaskan bahwa tip yang tercatat tidak mencakup tip tunai. | Memeriksa tanggal dan kolom yang relevan; mengidentifikasi setidaknya satu keterbatasan. | Menganggap sampel mewakili semua perjalanan tanpa melakukan pemeriksaan. |
| Bukti tambahan | Mencantumkan dataset tambahan serta menjelaskan kunci penggabungan, cakupan, dan bagaimana dataset tersebut dapat membantu menjawab pertanyaan. | Mengidentifikasi dataset yang relevan dan tujuannya. | Tidak memberikan sumber atau tidak mengaitkannya dengan pertanyaan. |
| Pertanyaan untuk pemangku kepentingan | Mengajukan tiga pertanyaan berbeda yang mencakup makna “lebih banyak” (jumlah atau persentase), populasi/periode waktu, dan keputusan yang ingin diambil. | Mengajukan tiga pertanyaan yang relevan dengan sedikit tumpang tindih. | Mengajukan kurang dari tiga pertanyaan yang relevan. |
| Kesimpulan | Menjelaskan apakah bukti tambahan diperlukan tanpa menyatakan adanya dampak musiman yang bersifat kausal. | Memberikan kesimpulan beserta satu keterbatasan. | Menyatakan pemenang musiman tanpa dukungan bukti. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->