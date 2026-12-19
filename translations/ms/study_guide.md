# Panduan belajar: bina keyakinan dengan data

Selamat datang! Anda tidak perlu memahami keseluruhan bidang sains data sebelum
anda bermula. Mulakan dengan soalan yang anda minati, lakukan satu contoh kecil,
dan gunakan perkara yang anda pelajari untuk mengemukakan soalan yang lebih baik.

Panduan ini membantu anda mengikuti [kurikulum 20 pelajaran](README.md#lessons).
Panduan ini melengkapi pelajaran, bukannya menggantikan penerangannya,
set data, kuiz atau tugasan. Catat nota anda sendiri sepanjang pembelajaran.

## Pengenalan

Sains data menggunakan pemerhatian untuk menyiasat soalan. Contohnya, senarai
suhu harian boleh membantu anda menghuraikan keadaan selama seminggu, tetapi tidak dapat menjelaskan setiap
sebab cuaca berubah. Belajar membezakan perkara yang ditunjukkan oleh data daripada perkara yang
tidak dapat dipastikannya sama pentingnya dengan belajar menulis kod.

Anda akan beralih daripada soalan dan penggunaan data secara bertanggungjawab kepada penyediaan, carta
dan komunikasi. Pelajaran seterusnya memperkenalkan perkhidmatan awan dan pembelajaran
mesin, iaitu program mempelajari corak daripada contoh. Mulakan dengan aktiviti
setempat dahulu; anda tidak memerlukan akaun Azure untuk bermula.

## Objektif pembelajaran

Matlamatnya adalah untuk menerangkan pilihan anda, bukan sekadar menghasilkan semula output. Hasil yang berguna
merangkumi soalan, data yang digunakan, langkah yang diambil dan batasan
kesimpulan anda.

Gunakan matlamat berikut untuk menyemak kemajuan anda. Jika sesuatu masih terasa asing,
kembali ke pelajaran itu dan cuba contoh yang lebih kecil sebelum meneruskan.

- **Kemukakan soalan yang berguna**: Kenal pasti perkara yang ingin anda pelajari dan sama ada
  pemerhatian yang tersedia dapat membantu menjawabnya.
- **Gunakan data secara bertanggungjawab**: Semak kebenaran, privasi dan kemungkinan bias,
  iaitu herotan sistematik dalam data atau cara anda mentafsirkannya.
- **Sediakan dan terokai pemerhatian**: Cari nilai yang hilang, bandingkan kumpulan dan
  pilih pengiraan yang sesuai dengan soalan.
- **Terangkan hasil dengan jelas**: Pilih carta yang sesuai, nyatakan unitnya
  dan elakkan dakwaan bahawa hubungan membuktikan sebab dan akibat.
- **Pastikan kerja anda boleh dihasilkan semula**: Catat maklumat yang mencukupi supaya orang lain dapat
  mengulangi langkah anda dengan data dan perisian yang sama.

## Latar belakang penting

Mulakan dengan [panduan pemasangan](INSTALLATION.md), kemudian jalankan salah satu daripada
[contoh pengenalan](examples/README.md). Program kecil ini memberi anda
peluang untuk menyemak persediaan sebelum membuka buku nota yang lebih panjang.

Buku nota menggabungkan penerangan dengan sel kod yang boleh dijalankan. Kernel *kernel* ialah
proses yang menjalankan kod dan mengingati nilai antara sel. Memulakan semula
kernel dan menjalankan sel mengikut urutan membantu mendedahkan langkah yang secara tidak sengaja
bergantung pada percubaan terdahulu.

- **Asas Python**: Berlatih menyimpan nilai, menggunakan senarai item dan memanggil
  fungsi, iaitu operasi bernama yang boleh menerima input dan mengembalikan
  hasil. Pelajaran 07 membina asas ini dan bukannya mengajar keseluruhan Python.
- **Persekitaran berasingan**: Gunakan persekitaran Python yang didokumenkan dalam kursus,
  iaitu himpunan pakej yang diasingkan daripada projek anda yang lain. Ikuti
  versi yang disokong dan nota keselamatan dalam panduan pemasangan, bukannya
  memasang versi yang kebetulan tersedia.
- **Tempat untuk hasil kerja anda**: Asingkan nota dan salinan latihan anda daripada
  penyelesaian rujukan. Jangan masukkan kelayakan, rekod peribadi atau output yang dijana
  apabila berkongsi fork.

## Rancang laluan anda

Kursus ini mencadangkan tempoh sepuluh minggu, dengan dua pelajaran setiap minggu. Anggap ini sebagai
panduan perancangan dan bukannya tarikh akhir: statistik atau alat pengaturcaraan baharu mungkin
memerlukan satu sesi belajar tambahan.

Jadual ini memberikan sasaran hasil kecil untuk setiap peringkat. Lengkapkan juga
aktiviti pelajaran itu sendiri; titik semakan ringkas ini tidak menggantikan
tugasan atau panduan pemarkahannya.

| Minggu | Pelajaran | Titik semakan yang berguna |
| --- | --- | --- |
| 1 | [01: Mentakrifkan sains data](1-Introduction/01-defining-data-science/README.md) dan [02: Etika](1-Introduction/02-ethics/README.md) | Tulis satu soalan dan kenal pasti pihak yang mungkin terjejas akibat penggunaan data tersebut. |
| 2 | [03: Mentakrifkan data](1-Introduction/03-defining-data/README.md) dan [04: Statistik dan kebarangkalian](1-Introduction/04-stats-and-probability/README.md) | Huraikan jenis nilai dalam set data dan terangkan satu ringkasan tanpa membuat dakwaan sebab-akibat. |
| 3 | [05: Data hubungan](2-Working-With-Data/05-relational-databases/README.md) dan [06: Data bukan hubungan](2-Working-With-Data/06-non-relational/README.md) | Terangkan bila jadual berkaitan atau rekod berbentuk dokumen sesuai untuk sesuatu soalan. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) dan [08: Penyediaan](2-Working-With-Data/08-data-preparation/README.md) | Muatkan jadual, periksa nilai yang hilang dan terangkan keputusan pembersihan data. |
| 5 | [09: Kuantiti](3-Data-Visualization/09-visualization-quantities/README.md) dan [10: Taburan](3-Data-Visualization/10-visualization-distributions/README.md) | Bandingkan kumpulan dan tunjukkan taburan ukuran. |
| 6 | [11: Perkadaran](3-Data-Visualization/11-visualization-proportions/README.md) dan [12: Hubungan](3-Data-Visualization/12-visualization-relationships/README.md) | Labelkan perbandingan bahagian kepada keseluruhan dan terangkan sebab korelasi bukan bukti sebab-akibat. |
| 7 | [13: Visualisasi yang bermakna](3-Data-Visualization/13-meaningful-visualizations/README.md) dan [14: Kitar hayat sains data](4-Data-Science-Lifecycle/14-Introduction/README.md) | Pilih carta untuk khalayak tertentu dan catat sumber data. |
| 8 | [15: Analisis](4-Data-Science-Lifecycle/15-analyzing/README.md) dan [16: Komunikasi](4-Data-Science-Lifecycle/16-communication/README.md) | Bentangkan satu dapatan berserta bukti sokongan dan batasannya. |
| 9 | [17: Konsep awan](5-Data-Science-In-Cloud/17-Introduction/README.md) dan [18: Pembelajaran mesin kod rendah](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Terangkan bila sumber awan membantu dan kenal pasti keperluan kebenaran, kos dan pembersihannya. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) dan [20: Contoh dunia sebenar](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Bezakan latihan (mempelajari corak) daripada inferens (menggunakan model terlatih untuk membuat ramalan), dan nilai dakwaan dunia sebenar. |

Untuk bahasa alternatif bagi pemplotan,
[laluan visualisasi R](3-Data-Visualization/R/README.md) merangkumi pelajaran 09-12.
Gunakan arahan persediaannya sendiri; persekitaran Python yang berfungsi tidak memasang R.

## Bina rutin pembelajaran

Kini anda mempunyai laluan melalui kursus ini. Rutin yang boleh diulang memudahkan anda
menentukan sama ada kesukaran berpunca daripada idea baharu, data atau persediaan anda.

Cuba urutan yang sama untuk setiap pelajaran. Kuiz memberi peluang untuk mengenal pasti
perkara yang perlu diteliti semula, bukannya alasan untuk tergesa-gesa atau membandingkan kadar kemajuan anda dengan
orang lain.

1. **Cuba kuiz sebelum pelajaran** dan catat istilah yang tidak anda kenali.
2. **Baca pelajaran dalam bahagian kecil**, dengan menerangkan setiap idea baharu menggunakan
   kata-kata anda sendiri sebelum menyalin kodnya.
3. **Jalankan contoh dalam persekitaran dan direktori kerja yang didokumenkan**.
   Direktori kerja ialah folder yang digunakan untuk mencari laluan fail relatif.
4. **Ubah satu input dan ramalkan hasilnya**. Bandingkan ramalan anda dengan
   perkara yang benar-benar berlaku, kemudian cuba tugasan itu sebelum membuka penyelesaiannya.
5. **Cuba kuiz selepas pelajaran dan catat renungan ringkas**: perkara yang berjaya,
   perkara yang mengejutkan anda dan perkara yang ingin anda kaji semula.

Sel yang belum disiapkan dalam latihan kadangkala memang disengajakan. Gunakan
arahan pelajaran dan [panduan pengesahan](VALIDATION.md) untuk membezakan TODO pelajar
daripada contoh rujukan yang sepatutnya berjalan tanpa perubahan.

## Berlatih pengiraan kecil

Sebelum bekerja dengan set data yang lebih besar, cuba pengiraan yang boleh anda semak secara manual.
Tiga jisim burung di bawah ialah **nilai latihan rekaan dalam gram**, bukannya
pemerhatian daripada set data burung kursus atau sampel populasi sebenar.

Jalankan setiap contoh dalam sel Python yang berasingan. Setiap blok mengandungi input yang
diperlukannya, jadi anda juga boleh menjalankannya secara berasingan. Mula-mula kita akan mengira pemerhatian,
kemudian mengira min, dan akhirnya menjadikan pengiraan itu boleh digunakan semula.

### Langkah 1: kira pemerhatian

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Kurungan siku menghasilkan *senarai*, iaitu koleksi nilai yang tersusun.
`len` mengira bilangannya, dan `print` memaparkan hasilnya: `3`. Anggap ini sebagai
menyemak bilangan ukuran pada helaian rekod sebelum membuat ringkasan.

### Langkah 2: kira min

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Min *min* ialah jumlah ukuran dibahagikan dengan bilangannya.
Di sini, `20 + 35 + 45` ialah `100`, dan `100 / 3` lebih kurang `33.3` gram.
Anda juga boleh membayangkan jumlah jisim dibahagikan sama rata antara tiga pemerhatian.

Program ini mencetak `Mean mass: 33.3 g`. Tanda `f` sebelum tanda petik
membolehkan nilai di dalam kurungan berkerinting muncul dalam teks; `:.1f` memaparkan satu tempat perpuluhan
. Pembundaran paparan tidak mengubah pengiraan yang disimpan.

### Langkah 3: gunakan semula pengiraan

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` mentakrifkan fungsi, dan `masses` menamakan senarai yang dibekalkan apabila fungsi itu
dipanggil. `return` mengembalikan min yang dikira kepada pemanggil. Hasilnya
masih `Mean mass: 33.3 g`, tetapi kini anda boleh menggunakan semula operasi yang sama dengan satu lagi
senarai ukuran berangka dalam gram.

`if not masses` menyemak sama ada senarai itu kosong. Dalam keadaan itu,
`raise ValueError(...)` berhenti dengan mesej yang jelas dan bukannya membahagi dengan sifar.
Senarai kosong tidak bermaksud minnya sifar; ini bermaksud tiada min yang boleh dikira
daripada pemerhatian yang diberikan.

## Menggabungkan semuanya

Contoh kecil ini mengikuti corak yang sama seperti analisis yang lebih besar: kemukakan
soalan, periksa pemerhatian, lakukan pengiraan yang sesuai dan terangkan
maksud hasilnya. Carta atau model terlatih menambah alat kepada proses ini;
ia tidak menghapuskan keperluan untuk membuat pertimbangan.

Gunakan kitaran ini untuk menghubungkan bahagian-bahagian kursus. Kebenaran, privasi dan kemungkinan
bias penting sepanjang proses ini, dan hasil yang tidak dijangka mungkin membawa anda kembali kepada
soalan asal.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Rajah ini menggunakan Mermaid, format rajah berasaskan teks yang disokong oleh GitHub.
Jika pembaca anda memaparkan kod sumber dan bukannya rajah, baca langkah-langkahnya begini:
soalan, data, penyediaan, analisis, komunikasi, kemudian soalan seterusnya.

## Latihan berpandu

Anda telah mengira pemerhatian dan min. Sekarang ubah input
untuk melihat bahagian hasil yang bergantung pada data dan bahagian yang bergantung pada
susunannya.

Buat ramalan sebelum setiap perubahan, kemudian jalankan semula contoh ketiga.
Simpan nilai asal dalam nota supaya anda dapat membandingkan hasil dan bukannya
cuba mengingatinya.

1. Tambahkan `100` pada senarai latihan. Ramalkan sama ada min akan naik atau turun.
2. Kembalikan nilai asal dan susun semula sebagai `[45, 20, 35]`. Ramalkan
   sama ada penyusunan semula mengubah min.
3. Cuba `mean_mass([])` selepas mentakrifkan fungsi. Baca mesej ralat itu
   dan terangkan sebab memulangkan sifar boleh mengelirukan.
4. Tulis dua ayat: satu menerangkan min yang dikira dan satu lagi
   menjelaskan sebab pemerhatian rekaan ini tidak dapat mewakili semua burung.

Untuk langkah seterusnya menggunakan data kursus sebenar, cuba
[contoh pemuatan dan analisis](examples/README.md). Semak sumber data,
huraian lajur dan unit sebelum mentafsir nilai.

## Panduan penyelesaian

Selepas mencuba latihan, bandingkan penaakulan anda dengan penerangan ini.
Hasil yang tidak dijangka ialah bukti yang berguna: semak nilai input dan
operasi sebelum menganggap bahawa anda memerlukan kaedah yang lebih rumit.

Fungsi yang sama mengendalikan dua perubahan pertama kerana ia menerima senarai sebagai
input. Perubahan ketiga sengaja menguji semakan input kosong;
ralat itu memang dijangka, bukannya tanda bahawa pemasangan anda rosak.

- **Menambah pemerhatian yang lebih besar**: Jumlahnya menjadi `200` dan bilangannya
  menjadi `4`, maka minnya ialah `50.0 g`. Nilai yang lebih besar boleh mengubah min
  dengan ketara, sebab itulah taburan juga perlu diperiksa.
- **Mengubah susunan**: Jumlah dan bilangannya kekal `100` dan `3`, maka
  min yang dipaparkan kekal `33.3 g`.
- **Mengosongkan semua pemerhatian**: Fungsi ini menghasilkan ralat `ValueError` dengan
  `Provide at least one mass in grams.` Kumpulkan atau berikan pemerhatian yang sah
  sebelum mengira min.
- **Menerangkan batasannya**: Anda boleh menulis, "Min bagi tiga nilai latihan ini
  ialah kira-kira 33.3 g. Nilai ini direka untuk latihan ini, jadi ia tidak
  menentukan min jisim mana-mana populasi burung."

## Semakan pengetahuan

Berhenti seketika dan terangkan idea-idea ini tanpa melihat kod. Keupayaan untuk memberikan
penerangan dalam bahasa mudah ialah cara yang berguna untuk menyemak sama ada pengiraan itu
masuk akal bagi anda.

Jika sesuatu jawapan tidak jelas, kembali kepada contoh kecil dan bukannya menambah lebih banyak
alat. Anda boleh membandingkan penaakulan anda dengan jawapan cadangan di bawah.

1. Mengapakah senarai kosong tidak patut menghasilkan min sifar?
2. Jika dua ukuran cenderung meningkat bersama, adakah itu membuktikan satu menyebabkan
   yang satu lagi berubah?

<details>
<summary>Bandingkan penaakulan anda</summary>

Senarai kosong tidak mengandungi pemerhatian. Sifar ialah nilai ukuran yang mungkin,
bukan pengganti bukti yang tiada.

Tidak. Hubungan mungkin mencerminkan pengaruh lain, cara pemerhatian telah
dipilih atau kebetulan. Menetapkan hubungan sebab-akibat memerlukan bukti tambahan dan
reka bentuk kajian yang sesuai.

</details>

## Raikan kemajuan anda dan pilih langkah seterusnya

Anda kini mempunyai laluan pembelajaran, rutin pelajaran yang boleh diulang dan pengiraan ringkas
yang boleh anda terangkan dan sesuaikan. Kekalkan tabiat tersebut apabila set data menjadi lebih besar:
periksa input, semak operasi dan nyatakan batasan hasilnya.

Teruskan dengan pelajaran kurikulum seterusnya sebelum menambah platform lain.
Aktiviti awan memerlukan kebenaran dan pembersihan tersendiri, dan semakan tempatan atau automatik yang berjaya
tidak membuktikan bahawa setiap perkhidmatan yang dihoskan
tersedia untuk akaun anda.

- **Perdalam pembelajaran mesin klasik**: Teruskan dengan
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  apabila anda mahu lebih banyak latihan memilih dan menilai model.
- **Terokai konsep AI yang lebih luas**: Gunakan
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) untuk mempelajari
  pendekatan di luar kursus sains data ini.
- **Terokai AI generatif secara berasingan**: Gunakan
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  untuk sistem yang menjana kandungan. Lanjutan pilihan ini tidak menggantikan
  laluan Azure Machine Learning klasik dalam kursus ini.

Jika sesuatu langkah tidak berfungsi, rujuk [penyelesaian masalah](TROUBLESHOOTING.md) dan
[sokongan](SUPPORT.md), atau bertanya dalam saluran
[Discord khusus](https://aka.ms/foundry/discord).
Apabila meminta bantuan, sertakan pelajaran, arahan,
versi perisian dan mesej ralat, tetapi buang kelayakan akses dan data peribadi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->