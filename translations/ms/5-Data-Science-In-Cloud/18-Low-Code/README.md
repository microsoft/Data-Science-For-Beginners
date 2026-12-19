# Sains Data dalam Awan: Cara Low-Code/Tanpa Kod

## Pengenalan

Anda telah berlatih mengumpul, menganalisis dan menyampaikan data. Kini gunakan
keputusan yang sama dalam **Azure Machine Learning Studio** untuk mengkonfigurasi eksperimen AutoML jadual
klasik. AutoML mencuba algoritma dan tetapan; anda masih
perlu menentukan sama ada data, sasaran dan penilaiannya sesuai.

Penyediaan setempat boleh dilakukan tanpa akaun Azure. Latihan dan
penggunaan pilihan memerlukan sumber berbayar dan kebenaran yang jelas.
Penciptaan data, latihan berskala terhad, pemeriksaan hasil dan pendaftaran model telah
disahkan dalam pelayar penuh. Penyajian pilihan melepasi semakan SDK dan HTTPS,
tetapi panel Test pelayar melaporkan ralat rangkaian. Rekod penggunaan dan
pengesahan di bawah menerangkan batasan tersebut. Label UI mungkin berbeza; gunakan
panduan rasmi yang dipautkan dan catat perbezaannya, bukannya meneka semasa
melakukan operasi berbayar.

[Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Objektif Pembelajaran

Anda akan menerangkan masalah pengelasan, memeriksa aset data berversi,
mengkonfigurasi carian AutoML kecil dan mentafsir hasil pengesahannya. Kemahiran ini
boleh digunakan dalam aliran kerja Python SDK v2 pelajaran 19 pada platform yang sama.

Anda juga akan belajar memisahkan latihan daripada inferens pilihan dan menyimpan
rekod pembersihan. Tindakan antara muka yang berjaya bukan bukti bahawa model itu
selamat atau berguna untuk populasi yang dicadangkan.

## Asas Konsep

Satu **eksperimen** mengumpulkan kerja latihan yang berkaitan. Satu **kerja** ialah larian tertentu,
dan **kerja anak** ialah percubaan yang menguji model berbeza. Satu **aset
data** menamakan set data dan versinya supaya anda boleh menjejak input kemudian.

Contoh kita menggunakan set data sejarah Heart Failure Clinical Records.
`DEATH_EVENT` ialah kematian semasa tempoh susulan dalam kalangan pesakit yang telah mengalami kegagalan jantung
—bukan serangan jantung dan bukan permulaan kegagalan jantung. Ini hanya
latihan pembelajaran, bukan perkhidmatan ramalan perubatan. Tempoh susulan berbeza-beza,
kohortnya kecil, dan latihan pengelasan binari tidak menggantikan analisis kemandirian
atau pengesahan klinikal.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Fahami dan sediakan data

Mulakan dengan menentukan perkara yang akan tersedia apabila ramalan dibuat. Untuk
latihan ini, kita menggunakan ukuran garis dasar dan mengecualikan tempoh susulan `time`.
Menyertakan ukuran yang hanya diketahui kemudian ialah **kebocoran
pada masa ramalan**: ia boleh menjadikan pengesahan kelihatan lebih baik tanpa membantu ramalan sebenar.

CSV asal mempunyai 13 lajur ini. Kekalkan lajur binari angka sebagai 0/1;
jangan menukarkannya sewenang-wenangnya kepada rentetan atau nilai JSON Boolean antara
latihan dengan inferens.

| Lajur | Maksud / unit |
| --- | --- |
| `age` | Umur dalam tahun |
| `anaemia` | Pengurangan sel darah merah atau hemoglobin, dikodkan 0/1 |
| `creatinine_phosphokinase` | Paras enzim CPK, mcg/L dalam keterangan sumber |
| `diabetes` | Penunjuk diabetes, 0/1 |
| `ejection_fraction` | Peratusan darah yang keluar dari jantung pada setiap pengecutan |
| `high_blood_pressure` | Penunjuk hipertensi, 0/1 |
| `platelets` | Platelet, ribu platelet/mL dalam keterangan sumber |
| `serum_creatinine` | Kreatinin serum, mg/dL |
| `serum_sodium` | Natrium serum, mEq/L |
| `sex` | Pengekodan jantina binari sumber; jangan membuat kesimpulan tentang takrif jantina yang menyeluruh |
| `smoking` | Penunjuk merokok, 0/1 |
| `time` | Tempoh susulan dalam hari; kecualikan daripada peramal garis dasar |
| `DEATH_EVENT` | Kematian semasa tempoh susulan, 0/1; sasaran, bukan ciri input |

Gunakan [set data UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([muat turun ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Cermin [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
ialah sumber alternatif hanya jika CSV sepadan dengan checksum di bawah.
Kekalkan atribusi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
dan petik sumber: Chicco dan Jurman (2020), *Pembelajaran mesin boleh meramalkan
kemandirian pesakit yang mengalami kegagalan jantung berdasarkan kreatinin serum dan pecahan
ejeksi sahaja*. Kohort klinikal asal dihuraikan dalam
dokumentasi set data yang dipautkan. Tajuk kertas itu bukan sokongan klinikal.

Sumber yang disemak mengandungi **299 baris, 203 sifar sasaran dan 96 satu sasaran**. Hash CSV
SHA-256 ialah:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Gunakan [arahan penyediaan setempat pelajaran 19](../19-Azure/README.md#acquire-and-prepare-the-data)
untuk mendapatkan pecahan latihan tepat 239 baris/dan ujian 60 baris. Menjalankan pembantu setempat yang kecil itu ialah
persediaan pilihan untuk pelajaran low-code ini, bukan latihan Azure SDK.
Pengajar boleh memberikan folder dan manifes yang telah disediakan kepada pelajar yang
lebih memilih laluan sepenuhnya berasaskan UI. Jangan gantikan set data dengan yang belum disahkan secara senyap.
set data.

Muat naik hanya `artifacts/train` folder itu. Ia mengandungi `records.csv`, dengan 11
peramal garis dasar dan `DEATH_EVENT`, serta fail `MLTable` . `MLTable` ialah fail teks kecil yang mengandungi arahan pembacaan: ia menamakan CSV dan menentukan pembatasnya,
pengekodan, pengepala dan jenis integer bagi
. Teks CSV tidak menyimpan jenis `DEATH_EVENT`lajur. Tanpa penukaran integer yang jelas, Studio boleh membuat inferens label perpuluhan
dan menolaknya untuk pengelasan, walaupun setiap nilai ialah 0 atau 1.
Aliran kerja
Table **mltable (Studio memerlukan fail ini bersama data;)** memuat naik CSV sahaja tidak mencukupi.
Pastikan folder ini mengandungi hanya dua fail tersebut dan bahawa

telah `time` dialih keluar daripada CSV. Simpan
dan `artifacts/test/records.csv` setempat `request.json` untuk penilaian akhir. Terdapat 19 kes positif dalam data ujian. Jangan muat naik seluruh folder
artifacts, kerana ia akan mencampurkan baris latihan dan ujian.
2. Konfigurasikan eksperimen Studio yang kecil

## Sebelum memasuki Studio, persetujui ruang kerja, langganan

sumber/kumpulan, rantau, kebenaran yang diluluskan pentadbir, kuota CPU, bajet kewangan
dan pemilik pembersihan yang sedia ada. Jangan cipta ruang kerja atau minta peranan Owner yang luas
semata-mata untuk memintas kegagalan kebenaran. Tawaran langganan atau kredit tidak
menjamin eksperimen ini percuma.
Log masuk ke

Azure Machine Learning Studio [hanya selepas](https://ml.azure.com) kelulusan. Tutorial rasmi
tanpa kod [mendokumentasikan skrin penciptaan kerja tetapi menggunakan](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
set data yang berbeza **Sebahagian daripada**. contoh penggunaan pada halaman itu masih menerangkan penyajian ACI
tanpa pengesahan/;
jangan gunakan tetapan tersebut di sini **Penggunaan pilihan kami mengikut panduan titik akhir MLflow terurus**. semasa.
Gunakan pelayar penuh untuk log masuk interaktif dan lengkapkan sebarang gesaan Windows Hello,

kunci keselamatan atau pengesahan berbilang faktor di situ. Semak
Profile **dan** Switch **Directory
supaya pelayar menggunakan akaun, direktori dan langganan yang diluluskan.** Pengesahan Azure CLI adalah berasingan: sesi CLI yang berfungsi tidak mengesahkan
akaun yang sedang digunakan oleh Studio.
Pilih ruang kerja yang diluluskan. Pergi ke

1. Authoring → Automated ML → New **Automated ML job
   Wizard yang disemak mengumpulkan tetapan di bawah**. Training **method
   Basic settings**, **Task type & data**, **Task settings**, **Compute**,
   **dan** Review **Pilih latihan automatik jika diminta memilih kaedah.**. Dalam
2. Basic settings **namakan eksperimen, contohnya**, dan berikan nama unik kepada kerja yang anda rekodkan. `heart-failure-education`
   Di bawah
3. Task type & data **pilih**, Classification **Untuk aset baharu,**. pilih
   Create **dan namakannya** . Jika nama itu `heart-failure-baseline-studio`sudah wujud, biarkan wizard kerja terbuka dan buka senarai
   Data **ruang kerja dalam tab pelayar lain. Pilih aset sedia ada dan pilih**
   New version
   **dan bukannya mencipta nama pendua. Dalam kedua-dua aliran, kekalkan** Table
   **mltable (sebagai jenisnya, kemudian pilih)** From local files **Pilih datastore yang diluluskan, kemudian**.
4. Upload folder **dan pilih** sahaja. Fail
   `artifacts/train`itu mesti merujuk kepada `MLTable` dengan pembatas koma, `./records.csv` pengekodan UTF-8, pengepala baris pertama dan penukaran integer untuk
   ; pembantu penyediaan menetapkan tetapan ini. Sahkan kedua-dua
   `DEATH_EVENT`fail selesai dimuat naik, dengan
   Overwrite if already exists
   **dimatikan. Aliran ini menggunakan** arahan pembacaan, bukannya skrin format CSV yang berasingan. `MLTable`
   Semak dan cipta aset. Aset baharu bermula pada versi
5. ; pembetulan `1`akan mencipta versi baharu. Catat jenis, ID dan versinya. Kembali ke wizard kerja,
   Refresh
   senarai data dan pilih aset itu semula dengan jelas: **sekadar menyegarkan senarai boleh mengekalkan pilihan terdahulu. Jangan timpa fail** yang menyokong versi terdahulu. Nama yang berbeza mengelakkan kekeliruan dengan MLTable pelajaran 19.
   Pastikan fail sumber mempunyai 239 baris
   dan 12 lajur angka, kedua-dua kelas sasaran dan tiada
   `heart-failure-baseline-train:1` , kemudian periksa
   lajur yang dibaca Studio sebelum latihan. `time`Pilih
   sebagai sasaran dan semak bahawa Studio melaporkan jenis integer,
6. bukan `DEATH_EVENT` Decimal
   Pilih **AUCWeighted**. sebagai metrik utama **Ejaan SDK:** . Pilih
   (pengesahan lipatan-k `AUC_weighted`)dan tetapkan **Number of cross validations** kepada
   **Menukar pilihan data boleh** menetapkan semula medan ini, jadi semak semula sebelum penghantaran. Biarkan **3**. Test data
   sebagai **None** jangan gunakan fail ujian yang diketepikan untuk pemilihan model.
   **Buka**; View additional configuration settings
7. Kosongkan **Explain best**. model **dan
   Enable ensemble stacking** Matikan **Use all supported**. models **kemudian pilih
   LogisticRegression**, dan **RandomForest** di bawah **Allowed models** Biarkan pilihan
   **Positive class label**. kosong untuk **pemilihan automatik. Ini tetapan model, bukan medan log masuk: tutup** cadangan pengurus kata laluan dan buang sebarang butiran akaun yang diisi secara automatik.
   Simpan tetapan ini. Catat senarai sekatan yang setara jika antara muka anda
   menawarkan pilihan itu.
   Kembangkan
   Limits
8. Tetapkan **Max trials**. kepada **Max concurrent trials** kepada **3**, **Max nodes**
   kepada **1**, **Experiment timeout** minit **1**, **kepada (dan)** Iteration timeout **20**
   minit **kepada (Antara muka Studio yang disemak)** menolak had masa lelaran di bawah 15 minit; jangan salin had lima minit daripada contoh SDK **15**. ke dalam medan ini. Periksa mesej pengesahan sebaris
   sebelum meneruskan.
   Pilih kluster
   pengiraan CPU yang diluluskan
9. minimum **maksimum**, nod, **0**, dengan **1** 120 saat
   sebelum penskalaan turun apabila melahu. Jangan gunakan **instans pengiraan yang berjalan secara kekal atau lalai tanpa pelayan yang belum disemak. Pilih SKU sebenar** hanya selepas memeriksa memori, harga, kapasiti rantau dan kuota.
   Semak semua tetapan sebelum
   Submit training job
10. Jika UI semasa tidak dapat **menyatakan had tersebut, berhenti sebelum penghantaran dan gunakan konfigurasi SDK v2 yang jelas**. dalam pelajaran 19 dan bukannya menerima tetapan lalai tanpa sekatan.
    Antara muka Studio yang disemak menyediakan suis stacking, tetapi tiada suis voting yang berasingan.
    Kedua-dua kaedah menggabungkan model terlatih; mematikan stacking sahaja tidak

membuktikan voting dimatikan. Kerja ensembel voting mungkin menambah kerja selepas
percubaan carian. Profil SDK pelajaran 19 mematikan kedua-dua kaedah secara jelas dan
menggunakan had masa percubaan lima minit. Pilih profil yang sesuai dengan bajet yang diluluskan
dan bukannya menganggap kedua-dua konfigurasi itu sama.
Pantau kerja dan kos. Apabila had masa sebenar 30 minit dicapai, batalkan larian yang belum selesai
dalam Studio, sahkan pembatalannya, kemudian lakukan pembersihan. Had masa carian bukan

had perbelanjaan yang tegas: penyediaan sumber, penerangan dan operasi lain mungkin menambah masa
dan kos. Bajet kecil mungkin berakhir tanpa model yang berjaya.
3. Periksa hasil, bukan sekadar papan pendahulu
Selepas kerja induk mencapai status

## Completed

buka **Models + child jobs**, dan periksa **percubaan yang dipilih dalam** Metrics
Catat ID kerja induk dan anak, data latihan **versi, versi persekitaran yang diselesaikan, metrik dan kaedah pengesahan.**. Semak matriks kekeliruan dan ingat semula khusus kelas selain AUC.
“Terbaik” bermaksud terbaik antara percubaan yang dijalankan mengikut metrik ini—bukan yang terbaik mungkin,
tidak berat sebelah atau sah secara klinikal. Penerangan ciri menghuraikan

tingkah laku model terpasang, bukan hubungan sebab-akibat. Menjana penerangan ialah kerja pilihan
yang dianggarkan bajetnya secara berasingan.
Dalam bahagian
Outputs + logs

anak yang dipilih, cari folder model MLflow **yang mengandungi**, , tandatangannya,
dan model yang disimpan. Baca metadata masa jalan serta `MLmodel`nama ciri; masa jalan latihan berasingan daripada persekitaran Python setempat anda. `conda.yaml`, `python_env.yaml`,
`requirements.txt` Buka bar alat anak
More commands → Register model
Pilih output bernama

yang mengandungi folder itu, sahkan jenis **MLflow**. dan masukkan nama serta versi
model. Semak sebelum **Register** Ikuti pautan kejayaan dan periksa
jenis dan versi model serta pautan **Created by job**. berdasarkan anak yang dipilih.
Jika artifak tiada, siasat kerja itu dan bukannya memilih salah satu daripada **artifak yang hilang; semak kerja tersebut dan bukannya memilih satu lagi.** semak hasil kerja
yang lain.
pickle rawak. Bandingkan dengan
[panduan pendaftaran rasmi](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Penggunaan HTTPS pilihan dan pembersihan

Anda boleh menamatkan pelajaran latihan tanpa membiarkan perkhidmatan web terus berjalan.
Penggunaan adalah pilihan dan mempunyai kuota/kebenaran/dan gerbang belanjawan yang berasingan.
Instans dalam talian terurus boleh dikenakan caj walaupun tiada permintaan diterima.

Untuk mencuba inferens, gunakan **Endpoints → Real-time endpoints → Create** dan pilih
model MLflow yang didaftarkan. Pilih **More options** dan bukannya terus
menghantar panel penggunaan pantas: tetapan lalainya yang ditandai ialah tiga instans.
Dalam **Endpoint**, pilih nama unik, **Managed** compute dan **Microsoft Entra
berasaskan token (Azure AD)** pengesahan (`aad_token`). Sahkan bahawa
identiti yang telah log masuk mempunyai kebenaran pemarkahan. Semak tetapan penggunaan dan pengiraan,
termasuk tepat satu instans penyajian yang diluluskan, sebelum menghantar apa-apa.

Penggunaan MLflow tanpa kod boleh menjana persekitaran pemarkahan daripada model.
Semak kebergantungannya dan sumber pakej yang diluluskan oleh organisasi anda sebelum
membenarkan binaan. Pelajaran 19 sebaliknya menyediakan persekitaran pilihan Microsoft yang telah diselesaikan
dengan penyesuai pemarkahan yang dinyatakan secara jelas, serta mengesahkan artifak
model yang dimuat turun.

Langkah **Kod + persekitaran** dalam wizard lanjutan mempunyai suis **Sesuaikan persekitaran
dan skrip pemarkahan** . Untuk laluan eksplisit itu, pilih
[penyesuai pemarkahan pelajaran 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) serta versi tepat persekitaran pilihan
yang direkodkan untuk model. Jangan gantikannya dengan versi terbaharu dalam pemilih. Dalam antara muka yang disemak,
disenaraikan, tetapi `ai-ml-automl:65` penapisan untuk versi model yang telah diselesaikan
tidak memaparkan sebarang hasil. Halaman pendaftaran berversi `41` dan rujukan SDK masih tersedia. Jika versi atau tetapan pengesahan yang diperlukan tidak tersedia dalam wizard, berhenti sebelum
Penggunaan
dan gunakan konfigurasi SDK eksplisit pelajaran 19 dengan kelulusan; jangan
**nyahdayakan pengesahan atau bina persekitaran gantian yang belum disemak.** Rekodkan sama ada penggunaan dibuat melalui Studio atau SDK. Kemudian semak
persekitaran penyajian sebenar dan tandatangan model berbanding permintaan 11 ciri.

Tunggu sehingga penggunaan mencapai status
Berjaya
antara muka yang disemak **tidak memaparkan**; Uji
semasa penggunaan masih dibuat. Buka **Uji** pilih penggunaan yang dimaksudkan secara jelas, dan tampal **Contoh yang lebih pendek ini menunjukkan struktur yang sama dengan satu baris:**,
Baris di atas ialah sintetik dan hanya menunjukkan bentuk. Jangan sekali-kali sertakan sasaran `request.json`.
atau tempoh susulan dalam permintaan. Sampul ini

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

sepadan dengan penyajian MLflow
tanpa kod dan penyesuai pelajaran 19; skrip tersuai lain mungkin memerlukan format `input_data` yang berbeza. Sahkan bahawa
URI titik akhir bermula dengan
HTTPS
pastikan pengesahan TLS dihidupkan, dan jangan sekali-kali **menampal kelayakan ke dalam buku nota yang disimpan.**, Pilih
Uji

dan periksa respons sebenar. Jika panel melaporkan **Ralat Rangkaian** jangan anggap mesej itu sebagai ramalan atau ubah
**pengesahan, TLS atau perlindungan pelayar supaya mesej itu hilang. Rekodkan kegagalan pelayar**, secara berasingan daripada sebarang pemeriksaan SDK HTTPS yang dibenarkan. Semasa
pengesahan, permintaan satu baris daripada set ujian yang dikhaskan berjaya melalui
HTTPS yang disahkan, tetapi permintaan yang sama dalam Studio memaparkan/Gagal menguji model: Ralat Rangkaian
Jangkakan satu label kelas bagi setiap baris, bukannya satu
urutan yang dijamin. Sifar
**bermaksud model terlaras memilih kelas “tiada kematian yang direkodkan semasa susulan”;**.

ini tidak mengesahkan bahawa seseorang itu selamat atau tidak akan mengalami serangan jantung. Gunakan `[true, false]` label pegangan sebenar sekali untuk melaporkan ketepatan, recall dan garis dasar kelas majoriti. Dokumentasikan ketidakpastian dan bukannya melaras model berdasarkan set ujian akhir.
Selepas pengujian—atau selepas penggunaan gagal—padamkan
hanya titik akhir dan penggunaan
latihan ini. Batalkan kerja yang belum selesai, padamkan
kluster latihan yang dikhaskan, dan hentikan serta

padamkan sebarang instans pengiraan yang dibuat secara berasingan. Sahkan bahawa nama-nama itu tiada dan tiada nod yang sedang berjalan. Rekodkan bukti pembersihan. Data yang dimuat naik, aset model, storan, imej pendaftaran dan log mungkin masih dikenakan caj; **mengarkibkan aset tidak memadamkan baitnya. Pemadaman keseluruhan kumpulan sumber**
memerlukan pengesahan berasingan bahawa semua sumber adalah milik latihan ini.
Pengekalan padam lembut Azure ML boleh menempah nama ruang kerja yang telah dibuang; gunakan nama baharu/untuk latihan baharu yang boleh dilupuskan, bukannya memulihkan atau menghapuskan sepenuhnya
ruang kerja yang pemilikannya belum anda sahkan.
Menggabungkan Semuanya
Studio dan SDK v2 menyatakan keputusan ML yang sama, walaupun wizard aset data mereka berbeza. Simpan cincangan data asal, manifes pecahan yang disediakan, ID aset tepat,
versi, kerja,
persekitaran,
ID model, penilaian dan pembersihan bersama-sama.
Pada 11 Disember 2026, panduan penggunaan pelayar penuh memuat naik data latihan

## yang disediakan, mencipta versi aset sasaran integer yang dibetulkan dan menghantar satu

kerja Studio yang terhad. Kerja itu selesai dalam kira-kira 12 minit. Papan pendahulu mengandungi dua
percubaan RandomForest dan satu VotingEnsemble yang menang, dengan AUC berwajaran
pengesahan silang/Metrik pemenang, fail MLflow dan metadata masa jalan/diperiksa sebelum mendaftarkannya melalui Studio./Matriks kekeliruan mentah menggabungkan tiga lipatan pengesahan. Baris ialah label sebenar

dan lajur ialah label yang diramal:
Kelas sebenar
Ramalan 0
Ramalan 1
Bagi kelas 1, **0.7644**. recall
ialah pecahan positif sebenar yang dikenal pasti:

, atau
Ini amaran berguna supaya tidak menilai

| model berdasarkan AUC sahaja. Kiraan ini menerangkan baris pengesahan silang latihan, | bukannya set ujian 60 baris yang diasingkan. Nisbah yang dikira daripada kiraan terkumpul juga boleh | berbeza daripada purata metrik setiap lipatan dalam Studio. |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Wizard titik akhir diperiksa secara berasingan: pengesahan Entra dan skrip pemarkahan tersuai **tersedia, tetapi masa jalan pilihan yang tepat tidak disenaraikan.** Penggunaan SDK alternatif yang diluluskan menggunakan model berdaftar Studio dengan penyesuai kursus
`38 / (39 + 38)`dan masa jalan yang tepat. Kedua-dua seruan SDK dan HTTPS yang disahkan mengembalikan **49.35%**. ramalan pegangan 60 baris yang sama. Permintaan lajur hilang dan integer terlalu besar
ditolak dengan HTTP 424 dan status model 400, dan tidak dikira sebagai ramalan.
Pada set pegangan yang tidak disentuh itu, ketepatan ialah
berbanding dengan garis dasar

kelas majoriti. Recall kelas kematian ialah
5 daripada 19 kes
recall kelas bukan kematian ialah
38 daripada 41
. Ini ialah baris dan
metrik yang berbeza daripada hasil pengesahan silang di atas. Hanya label kelas

dikumpulkan, jadi AUC pegangan tidak dikira. **71.67%**, Tab Uji natif diperiksa selepas penggunaan. Permintaan yang dicetuskan pengguna **68.33%**
memaparkan **26.32%** (Gagal menguji model: Ralat Rangkaian);
maka inferens pelayar kekal **92.68%** (belum disahkan walaupun pemeriksaan perkhidmatan berjaya. Ini bukan dakwaan bahawa)penggunaan UI sahaja atau UI hujung ke hujung berjaya. Lihat pelajaran 19 untuk hasil model
yang dilatih dengan SDK secara berasingan. Kuota, kebenaran, keserasian persekitaran,
penggunaan, kos dan pembersihan anda sendiri masih perlu disahkan; semakan terdahulu

bukan jaminan atau pengesahan klinikal.
Masa untuk Berlatih **Lengkapkan**, tugasan
. Jika akses awan tidak tersedia, serahkan
kontrak data dan pelan konfigurasi beranotasi dengan langkah langsung ditandakan secara jelas
sebagai terhalang; jangan mereka tangkap layar atau metrik.
Untuk latar belakang ML klasik tambahan, lihat kurikulum klasifikasi
ML for Beginners

## daripada Microsoft. Ia melengkapi konsep penilaian tanpa mengubah platform pelajaran ini.

Untuk topik pilihan yang berasingan, terokai [Generative AI for Beginners](assignment.md)daripada Microsoft.
Pelajaran aplikasi AI generatifnya tidak menggantikan eksperimen Azure ML Studio klasik
ini atau menambah keperluan pada tugasan.

Panduan Penyelesaian
[Bandingkan konfigurasi anda dengan jadual dan tetapan kerja terhad dalam](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
pelajaran 19

. Rujukannya merangkumi pemeriksaan permintaan setempat
[dan aliran kerja Azure berpagar yang pilihan. Algoritma pemenang atau](https://github.com/microsoft/generative-ai-for-beginners).
ramalan yang berbeza tidak semestinya satu kesilapan.
Sebaliknya, semak bahawa sasaran

## dan ciri adalah betul, set ujian diasingkan,

metrik adalah terhingga, salasilah direkodkan dan pembersihan disahkan. Kuota yang tiada
[atau latihan yang tidak berjaya harus didokumentasikan dengan jujur.](../19-Azure/README.md)Semakan Pengetahuan
Mengapakah ukuran susulan perlu dikecualikan daripada ramalan garis dasar?
Mengapakah AUC pengesahan yang tinggi tidak membuktikan kegunaan klinikal?

Imbas Kembali Bab/Anda menghubungkan keputusan set data dengan aliran kerja AutoML Studio dan belajar membezakan eksperimen pendidikan yang kecil daripada sistem operasi. Dalam
pelajaran seterusnya, anda akan menyatakan keputusan yang sama menggunakan SDK v2 yang disokong.
Kuiz selepas kuliah

## Ulasan & Pembelajaran Kendiri

1. Sumber yang disemak pada 11 Disember 2026:
2. Konfigurasikan AutoML

## Titik akhir MLflow terurus dan format input

Sahkan titik akhir dalam talian
Set data UCI dan atribusi
Tangkapan skrin lama dalam repositori ialah ilustrasi sejarah, bukan bukti

[tingkah laku UI semasa. Tiada maksud bahawa Azure Container Instances akan ditamatkan;](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## kursus ini kini memilih titik akhir terurus yang disahkan.

pickel rawak. Bandingkan dengan

- [Panduan pendaftaran rasmi](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [4. Penggunaan HTTPS pilihan dan pembersihan](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Anda boleh menamatkan pelajaran latihan tanpa membiarkan perkhidmatan web terus berjalan.](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Penggunaan adalah pilihan dan mempunyai kuota](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

kebenaran
dan gerbang belanjawan yang berasingan.
Instans dalam talian terurus boleh dikenakan caj walaupun tiada permintaan diterima.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->