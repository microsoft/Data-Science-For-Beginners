# Menilai Data daripada Borang

Seorang pelanggan telah menguji [borang ringkas](../../../../2-Working-With-Data/08-data-preparation/index.html) untuk mengumpulkan beberapa data asas tentang pangkalan pelanggan mereka. Mereka telah membawa dapatan mereka kepada anda untuk mengesahkan data yang telah dikumpulkan. Anda boleh membuka `index.html` halaman dalam pelayar untuk melihat borang tersebut.

Anda telah diberikan [set data rekod csv](../../../../data/form.csv) yang mengandungi entri daripada borang serta beberapa visualisasi asas. Pelanggan menyatakan bahawa sesetengah visualisasi kelihatan tidak betul tetapi mereka tidak pasti cara membetulkannya. Anda boleh menerokainya dalam [buku nota tugasan](assignment.ipynb).

## Arahan

Gunakan teknik dalam pelajaran ini untuk membuat cadangan tentang borang tersebut supaya borang itu mengumpulkan maklumat yang tepat dan konsisten. 

## Rubrik

Cemerlang | Memadai | Perlu Penambahbaikan
--- | --- | -- |
Mengenal pasti negeri yang tidak konsisten/bulan dan isu pengesahan borang, mencadangkan pembaikan yang mudah diakses, mengekalkan nilai mentah dan menjelaskan entri yang tiada/atau samar-samar | Menemui sekurang-kurangnya dua isu dan mencadangkan pembaikan yang munasabah, tetapi kurang bukti atau tidak menangani kesamaran | Menganggap setiap ejaan yang berbeza sebagai kategori baharu atau memadamkan secara senyap/nilai tekaan |

## Pendekatan rujukan

HTML itu ialah **spesimen yang sengaja mengandungi kecacatan**, bukan borang produksi untuk digunakan. Jalankan buku nota tugasan dari direktori ini menggunakan persekitaran Python akar; ia memuatkan 10 baris dan 3 lajur daripada `data/form.csv`.

Periksa nilai unik `state` dan `birth_month` sebelum pembersihan. Petakan singkatan yang telah disahkan dan nama negeri penuh kepada satu nilai kanonik, normalkan ruang kosong/huruf besar-kecil, dan sahkan bulan menggunakan senarai yang diketahui. Kekalkan lajur mentah, tandakan nilai yang belum diselesaikan dan bandingkan kiraan sebelum/selepas; jumlah kategori bersama entri yang tiada mesti tetap merangkumi kesemua sepuluh baris. Jangan mereka-reka negeri atau bulan kelahiran seseorang.

Cadangkan label medan yang jelas, format yang mudah difahami, kawalan pilihan yang sesuai, akses papan kekunci dan mesej ralat yang berguna. Pengesahan pelayar meningkatkan maklum balas tetapi mesti diulangi pada pelayan dalam aplikasi sebenar. Kumpulkan hanya maklumat yang diperlukan untuk tujuan yang dinyatakan. Serahkan pemetaan anda, carta yang disemak semula dan tiga cadangan borang berserta justifikasi; jangan serahkan data pelanggan sebenar.

## Rujukan cabaran buku nota utama

Bagi TODO akhir yang berasingan dalam `notebook.ipynb`, baris 13 hendaklah mengekalkan `customer_id=13` dan `purchase_amount=150.00`, normalkan nama kepada `Diana Prince`, petakan `U.S.A.` kepada `USA`, dan tandakan umur 250 sebagai tiada sementara menunggu penjelasan. Tambahkannya dengan `pd.concat` dan tandakan kedua-dua padanan nama yang dinormalkan untuk semakan; jangan buang pembelian baharu atau menganggap kedua-dua rekod merujuk kepada orang yang sama. Jawapan lengkap menerangkan setiap transformasi dan mengekalkan semua 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->