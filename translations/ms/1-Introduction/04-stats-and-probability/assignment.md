# Kajian Diabetes Kecil

Dalam tugasan ini, kita akan menggunakan set data kecil pesakit diabetes yang diambil dari [sini](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Arahan

* Buka [buku nota tugasan](assignment.ipynb) dalam persekitaran buku nota Jupyter
* Lengkapkan semua tugasan yang disenaraikan dalam buku nota, iaitu:
   * [ ] Hitung nilai min dan varians bagi semua nilai
   * [ ] Plotkan plot kotak untuk BMI, BP dan Y mengikut kategori SEX yang direkodkan; jangan membuat andaian tentang identiti jantina berdasarkan kod ini
   * [ ] Bagaimanakah taburan pemboleh ubah Age, Sex, BMI dan Y?
   * [ ] Uji korelasi antara pemboleh ubah yang berbeza dengan perkembangan penyakit (Y)
   * [ ] Gunakan ujian Welch dua hala untuk membandingkan min Y merentas dua kategori SEX yang direkodkan; laporkan statistik, nilai-p dan batasannya

Jalankan dari direktori pengajaran ini menggunakan persekitaran Python akar. Set data yang disertakan mempunyai **442 baris dan 11 lajur**. Y ialah ukuran kuantitatif perkembangan penyakit selepas setahun. SEX bersifat kategori walaupun dikodkan secara angka, jadi min aritmetik bagi pemboleh ubah ini bukan kuantiti fizikal yang bermakna. S5 ialah trigliserida serum log dan S6 ialah gula darah.

## Hasil rujukan

Buku nota [penyelesaian](solution/assignment.ipynb) dijalankan dari direktori `solution` BMI dan S5 mempunyai korelasi positif terbesar dengan Y dalam kalangan ciri-ciri tersebut. Ujian Welch memberikan anggaran `p = 0.3674`: pada ambang 0.05 yang ditetapkan terlebih dahulu, ini merupakan bukti yang tidak mencukupi bahawa min Y berbeza, bukannya bukti bahawa min adalah sama atau bukti tentang sebab-akibat. Histogram semata-mata tidak membuktikan sesuatu keluarga taburan. Latihan pemerhatian bersejarah ini bukan nasihat klinikal.
   
## Rubrik

Cemerlang | Memadai | Perlu Penambahbaikan
--- | --- | -- |
Semua tugasan yang diperlukan telah diselesaikan, digambarkan secara grafik dan diterangkan | Kebanyakan tugasan telah diselesaikan, tetapi penjelasan atau dapatan daripada graf dan/atau nilai yang diperoleh tidak disertakan | Hanya tugasan asas seperti pengiraan min/varians dan plot asas telah diselesaikan; tiada kesimpulan dibuat daripada data

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->