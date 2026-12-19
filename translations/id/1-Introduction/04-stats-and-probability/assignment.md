# Studi Diabetes Kecil

Dalam tugas ini, kita akan bekerja dengan kumpulan data kecil pasien diabetes yang diambil dari [sini](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Petunjuk

* Buka [notebook tugas](assignment.ipynb) di lingkungan notebook Jupyter
* Selesaikan semua tugas yang tercantum dalam notebook, yaitu:
   * [ ] Hitung nilai rata-rata dan varians untuk semua nilai
   * [ ] Buat plot boxplot untuk BMI, BP, dan Y berdasarkan kategori SEX yang tercatat; jangan menyimpulkan identitas gender dari kode ini
   * [ ] Bagaimana distribusi variabel Age, Sex, BMI, dan Y?
   * [ ] Uji korelasi antara berbagai variabel dan perkembangan penyakit (Y)
   * [ ] Gunakan uji Welch dua sisi untuk membandingkan rata-rata Y pada kedua kategori SEX yang tercatat; laporkan statistik uji, nilai-p, dan keterbatasannya

Jalankan dari direktori pelajaran ini menggunakan lingkungan Python root. Kumpulan data yang disertakan memiliki **442 baris dan 11 kolom**. Y adalah ukuran kuantitatif perkembangan penyakit setelah satu tahun. SEX bersifat kategoris meskipun dikodekan secara numerik, sehingga rata-rata aritmetikanya tidak memiliki makna kuantitatif yang relevan. S5 adalah trigliserida serum dalam skala logaritmik dan S6 adalah gula darah.

## Hasil acuan

File [notebook solusi](solution/assignment.ipynb) berjalan dari `solution` direktorinya. BMI dan S5 memiliki korelasi positif terbesar dengan Y di antara fitur-fitur lainnya. Uji Welch menghasilkan nilai sekitar `p = 0.3674`: pada ambang 0,05 yang telah ditentukan sebelumnya, hasil ini tidak cukup menjadi bukti bahwa rata-rata Y berbeda, tetapi juga bukan bukti bahwa rata-ratanya sama atau bukti adanya hubungan sebab-akibat. Histogram saja tidak membuktikan suatu keluarga distribusi. Latihan observasional historis ini bukan nasihat klinis.
   
## Rubrik

Sangat Baik | Memadai | Perlu Ditingkatkan
--- | --- | -- |
Semua tugas yang diwajibkan telah diselesaikan, diilustrasikan secara grafis, dan dijelaskan | Sebagian besar tugas telah diselesaikan, penjelasan atau kesimpulan dari grafik dan/atau nilai yang diperoleh tidak ada | Hanya tugas dasar seperti perhitungan rata-rata/varians dan plot dasar yang telah diselesaikan, tanpa kesimpulan dari data

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->