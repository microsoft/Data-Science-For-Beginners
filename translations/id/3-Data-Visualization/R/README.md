# Visualisasi dengan R

Alternatif R berbahasa Inggris mencakup pelajaran 09–12 dengan kumpulan data bawaan yang sama seperti jalur Python. Pelajaran 13 menggunakan [proyek jaringan JavaScript bersama](../13-meaningful-visualizations/README.md), bukan aplikasi R terpisah.

Siapkan instalasi R yang saat ini didukung dengan **ggplot2 4.0 atau yang lebih baru** dan **dplyr 1.1 atau yang lebih baru** sebelum memulai. Gunakan proses paket mirror CRAN yang disetujui organisasi Anda/; contoh analisis tidak pernah memasang paket atau mengunduh data. Anda tidak memerlukan tidyverse, lubridate, colorspace, webr, atau waffle untuk contoh-contoh ini.

## Menjalankan pelajaran

Atur direktori kerja R ke direktori yang berisi README pelajaran tersebut (misalnya `3-Data-Visualization/R/09-visualization-quantities`). Jalankan `r` blok kode secara berurutan dalam sesi R baru. Jalur data seperti `../../../data/birds.csv` bersifat relatif terhadap direktori tersebut. Gambar ilustrasi yang sudah ada merupakan materi historis; kode menetapkan label, agregasi, dan semantik bagan yang berlaku saat ini.

Paket yang diperlukan dapat diperiksa tanpa memasang apa pun:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Memvalidasi contoh berbahasa Inggris

Dari root repositori, dengan Python dan `Rscript` tersedia di PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Runner mengekstrak hanya blok R dari empat README pelajaran berbahasa Inggris, menjalankan setiap urutan dalam proses **baru** `Rscript --vanilla` mencetak objek ggplot ke PDF, serta memeriksa total kumpulan data dan agregasi. Runner tidak pernah menjalankan blok pemasangan shell atau konten terlokalisasi. Skrip, PDF, dan log ditulis di bawah/; tidak ada notebook sumber atau ilustrasi yang ditimpa. `3-Data-Visualization/artifacts/r`; tidak ada notebook sumber atau ilustrasi yang ditimpa.

Runtime R atau paket yang tidak tersedia merupakan **gerbang validasi yang gagal**, bukan kelulusan. Jalankan perintah ini pada mesin yang dilengkapi R untuk memeriksa perubahan Anda; pengujian notebook Python atau JavaScript tidak memvalidasi R. Lihat [catatan validasi](../../VALIDATION.md) repositori untuk memahami perbedaan antara ketersediaan runtime lokal dan proses CI R yang telah selesai.

## Latihan dan hasil yang diharapkan

- [09: Kuantitas](09-visualization-quantities/README.md): 443 catatan spesies burung; jumlah kategori totalnya 443. Pertahankan pengamatan rentang sayap yang mencurigakan dalam sumber data.
- [10: Distribusi](10-visualization-distributions/README.md): 193 catatan spesies dalam subset 1–60 g; gunakan bin yang sama dan label jumlah yang akurat.
- [11: Proporsi](11-visualization-proportions/README.md): 8.124 pengamatan jamur; 4.208 dapat dimakan dan 3.916 beracun. Wafel 1.000 ubin menggunakan pembulatan eksplisit.
- [12: Hubungan](12-visualization-relationships/README.md): 626 pengamatan madu menurut negara bagian/tahun; total dan hasil berbobot koloni berbeda dari harga rata-rata negara bagian tanpa pembobotan.
- [13: Visualisasi yang bermakna](13-meaningful-vizualizations/README.md): latihan dan tugas grafik bersama.

Tugas tetap menjadi pekerjaan peserta didik. Aktivitas Excel adalah latihan peninjauan bagan manual; menjalankan pemeriksaan ini tidak menyelesaikannya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->