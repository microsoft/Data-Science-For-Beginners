# Keuntungan Soda

## Arahan

Fail [hamparan Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) tiada beberapa pengiraan. Mula-mula, buka salinan berasingan dalam Excel atau LibreOffice Calc. Kedua-duanya menyokong penolakan asas dan `AVERAGE` tetapi pemformatan mungkin berbeza. Pastikan makro dinyahaktifkan; latihan ini tidak memerlukannya.

Tugasan anda:

1. Kira keuntungan kasar bagi FY '15, '16, '17 dan '18
    - Gross Profit = Net Operating revenues - Cost of goods sold
1. Kira purata semua keuntungan kasar. Cuba gunakan fungsi untuk melakukannya.
    - Purata = Jumlah keuntungan kasar dibahagikan dengan bilangan tahun fiskal (10)
    - Dokumentasi tentang fungsi [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Kredit sumber data kepada Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Rubrik

Cemerlang | Memadai | Perlu penambahbaikan
--- | --- | -- |
Keempat-empat keuntungan yang hilang menggunakan formula, purata sepuluh tahun merujuk kepada sepuluh nilai keuntungan berangka, dan satu hasil disemak secara berasingan | Keuntungan dan purata betul, tetapi formula atau semakan berasingan tiada | Tahun tidak lengkap, penolakan tidak betul atau purata menggunakan julat yang salah |

## Kaedah rujukan

Bagi setiap lajur tahun fiskal, masukkan `=<revenue cell>-<cost cell>` dalam baris Gross Profit, kemudian isikan merentasi empat tahun yang hilang. Gunakan `=AVERAGE(<ten gross-profit cells>)` untuk ringkasan, dan pastikan julat itu mengandungi sepuluh nombor, bukannya label atau sel kosong. Pilih sel yang telah diisi untuk mengesahkan bahawa rujukannya menunjuk kepada **tahun yang sama**. `SUM` purata bagi sepuluh keuntungan itu dibahagikan dengan 10 sepatutnya sepadan dengan `AVERAGE`.

Dalam buku kerja yang disertakan, masukkan `=I4-I5` dalam `I6` dan isikan sehingga `L6`. Keuntungan yang dijangkakan (juta USD) ialah **26,812**, **25,398**, **22,155**, dan **20,086**. Dalam `C8`, `=AVERAGE(C6:L6)` memberikan **25,061.2 juta USD**. Semak `=SUM(C6:L6)/10` secara berasingan. Nilai ini merujuk kepada FY 2009–2018, bukan keadaan kewangan syarikat semasa.

Simpan buku kerja berasingan yang telah dilengkapkan dan serahkan empat keuntungan, purata sepuluh tahun, rujukan formula serta tangkapan skrin atau eksport teks yang boleh diakses. Berjaya membuka bekas ZIP tidak mengesahkan bahawa formula telah dikira semula.

Untuk semakan penyelenggara yang boleh diulang, jalankan `python 2-Working-With-Data/tests/validate_spreadsheets.py` dari direktori akar repositori dengan LibreOffice Calc dan Poppler (`pdftotext` dan `pdftoppm`) yang dipasang. Ia melengkapkan dan mengira semula salinan sementara, mengubah satu input hasil untuk menyemak sama ada hasil yang bergantung padanya dikemas kini, dan mengesahkan contoh carta pelajaran 16 secara berasingan. Laporan dan artifak yang dirender disimpan di bawah `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Pemeriksaan Calc tanpa GUI ini tidak mendakwa keserasian dengan UI Excel atau mengisi buku kerja asal pelajar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->