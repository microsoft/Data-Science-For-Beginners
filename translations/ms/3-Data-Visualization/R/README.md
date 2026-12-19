# Visualisasi dengan R

Alternatif R dalam bahasa Inggeris merangkumi pelajaran 09–12 dengan set data terbundel yang sama seperti trek Python. Pelajaran 13 menggunakan [projek rangkaian JavaScript bersama](../13-meaningful-visualizations/README.md), bukan aplikasi R yang berasingan.

Sediakan pemasangan R yang masih disokong pada masa ini dengan **ggplot2 4.0 atau lebih baharu** dan **dplyr 1.1 atau lebih baharu** sebelum bermula. Gunakan proses pakej cermin CRAN yang diluluskan oleh organisasi anda/; contoh analisis tidak pernah memasang pakej atau memuat turun data. Anda tidak memerlukan tidyverse, lubridate, colorspace, webr atau waffle untuk contoh ini.

## Jalankan pelajaran

Tetapkan direktori kerja R kepada direktori yang mengandungi README pelajaran itu (contohnya `3-Data-Visualization/R/09-visualization-quantities`). Jalankan `r` blok kodnya mengikut turutan dalam sesi R baharu. Laluan data seperti `../../../data/birds.csv` adalah relatif kepada direktori itu. Imej ilustrasi sedia ada ialah imej lama; kod mentakrifkan label, pengagregatan dan semantik carta semasa.

Pakej yang diperlukan boleh diperiksa tanpa memasang apa-apa:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Sahkan contoh bahasa Inggeris

Dari akar repositori, dengan Python dan `Rscript` dalam PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Pelaksana mengekstrak hanya pagar kod R daripada empat README pelajaran bahasa Inggeris, melaksanakan setiap urutan dalam proses **baharu** `Rscript --vanilla` , mencetak objek ggplot ke PDF dan memeriksa jumlah set data serta pengagregatan. Ia tidak pernah melaksanakan pagar pemasangan shell atau kandungan setempat. Skrip, PDF dan log ditulis di bawah/yang diabaikan `3-Data-Visualization/artifacts/r`; tiada buku nota sumber atau ilustrasi ditulis ganti.

Runtime R atau pakej yang tiada ialah **pintu gerbang pengesahan yang gagal**, bukan lulus. Jalankan arahan ini pada mesin yang dilengkapi R untuk memeriksa perubahan anda; ujian buku nota Python atau JavaScript tidak mengesahkan R. Lihat [rekod pengesahan](../../VALIDATION.md) repositori untuk mengetahui perbezaan antara ketersediaan runtime setempat dengan pelaksanaan CI R yang telah selesai.

## Latihan dan hasil yang dijangka

- [09: Kuantiti](09-visualization-quantities/README.md): 443 rekod spesies burung; jumlah kiraan kategori ialah 443. Kekalkan pemerhatian rentang sayap yang mencurigakan dalam sumber.
- [10: Taburan](10-visualization-distributions/README.md): 193 rekod spesies dalam subset 1–60 g; gunakan bekas yang sama dan label kiraan yang tepat.
- [11: Perkadaran](11-visualization-proportions/README.md): 8,124 pemerhatian cendawan; 4,208 boleh dimakan dan 3,916 beracun. Carta waffle 1,000 jubin menggunakan pembundaran eksplisit.
- [12: Hubungan](12-visualization-relationships/README.md): 626 pemerhatian madu negeri/tahun; jumlah dan hasil berwajaran koloni berbeza daripada harga purata negeri tanpa pemberat.
- [13: Visualisasi bermakna](13-meaningful-vizualizations/README.md): latihan dan tugasan graf bersama.

Tugasan kekal sebagai hasil kerja pelajar. Aktiviti Excel ialah latihan semakan carta secara manual; menjalankan pemeriksaan ini tidak menyelesaikannya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->