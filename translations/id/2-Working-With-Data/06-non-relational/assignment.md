# Laba Soda

## Petunjuk

Berkas [spreadsheet Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) tidak memiliki beberapa perhitungan. Pertama, buka salinan terpisah di Excel atau LibreOffice Calc. Pengurangan dasar dan `AVERAGE` didukung di keduanya, meskipun pemformatannya dapat berbeda. Biarkan makro tetap dinonaktifkan; latihan ini tidak memerlukannya.

Tugas Anda:

1. Hitung laba kotor FY '15, '16, '17, dan '18
    - Laba Kotor = Pendapatan operasional bersih - Harga pokok penjualan
1. Hitung rata-rata semua laba kotor. Cobalah menggunakan fungsi.
    - Rata-rata = Jumlah laba kotor dibagi jumlah tahun fiskal (10)
    - Dokumentasi tentang fungsi [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Sumber data: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Rubrik

Sangat Baik | Memadai | Perlu Perbaikan
--- | --- | -- |
Keempat laba yang hilang menggunakan rumus, rata-rata sepuluh tahun merujuk ke sepuluh nilai laba numerik, dan satu hasil diperiksa secara independen | Laba dan rata-rata benar, tetapi rumus atau pemeriksaan independen tidak ada | Ada tahun yang hilang, pengurangan keliru, atau rata-rata dihitung dari rentang yang salah |

## Metode acuan

Untuk setiap kolom tahun fiskal, masukkan `=<revenue cell>-<cost cell>` pada baris Laba Kotor, lalu salin ke empat tahun yang hilang. Gunakan `=AVERAGE(<ten gross-profit cells>)` untuk ringkasan, dan pastikan rentangnya mencakup sepuluh angka, bukan label atau sel kosong. Pilih sel yang telah diisi untuk memastikan bahwa referensinya mengarah ke **tahun yang sama**. `SUM` dari sepuluh laba tersebut, dibagi 10, seharusnya sama dengan `AVERAGE`.

Di buku kerja yang disertakan, masukkan `=I4-I5` di `I6` lalu salin hingga `L6`. Laba yang diharapkan (juta USD) adalah **26,812**, **25,398**, **22,155**, dan **20,086**. Di `C8`, `=AVERAGE(C6:L6)` menghasilkan **25,061.2 juta USD**. Periksa `=SUM(C6:L6)/10` secara independen. Nilai-nilai ini menggambarkan FY 2009–2018, bukan kondisi keuangan perusahaan saat ini.

Simpan buku kerja terpisah yang telah diselesaikan dan kirimkan keempat laba, rata-rata sepuluh tahun, referensi rumus, serta tangkapan layar atau ekspor teks yang dapat diakses. Berhasil membuka kontainer ZIP tidak membuktikan bahwa rumus telah dihitung ulang.

Untuk pemeriksaan maintainer yang dapat diulang, jalankan `python 2-Working-With-Data/tests/validate_spreadsheets.py` dari direktori root repositori dengan LibreOffice Calc dan Poppler (`pdftotext` serta `pdftoppm`) terpasang. Proses ini menyelesaikan dan menghitung ulang salinan sementara, mengubah satu input pendapatan untuk memeriksa apakah hasil yang bergantung padanya ikut diperbarui, dan memverifikasi contoh bagan pelajaran 16 secara terpisah. Laporan dan artefak hasil render disimpan di `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Pemeriksaan Calc tanpa antarmuka grafis ini tidak menjamin kompatibilitas dengan antarmuka Excel atau mengisi buku kerja asli milik peserta didik.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->