# Ilmu Data di Cloud: cara Low-Code/Tanpa Kode

## Pendahuluan

Anda telah berlatih mengumpulkan, menganalisis, dan mengomunikasikan data. Sekarang gunakan
keputusan yang sama di **Azure Machine Learning Studio** untuk mengonfigurasi eksperimen AutoML tabular klasik.
AutoML mencoba algoritme dan pengaturan; Anda tetap
menentukan apakah data, target, dan evaluasinya sesuai.

Persiapan lokal dapat diselesaikan tanpa akun Azure. Pelatihan dan
deployment opsional menggunakan sumber daya berbayar dan memerlukan otorisasi eksplisit.
Pembuatan data, pelatihan terbatas, pemeriksaan hasil, dan pendaftaran model telah
diperiksa di browser lengkap. Penyajian opsional lolos pemeriksaan SDK dan HTTPS,
tetapi panel Test di browser melaporkan kesalahan jaringan. Catatan deployment dan
validasi di bawah menjelaskan batasan tersebut. Label UI mungkin berbeda; gunakan
panduan resmi yang ditautkan dan catat perbedaannya alih-alih menebak-nebak saat melakukan
operasi berbayar.

[Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Tujuan Pembelajaran

Anda akan menjelaskan masalah klasifikasi, memeriksa aset data berversi,
mengonfigurasi pencarian AutoML kecil, dan menafsirkan hasil validasinya. Keterampilan ini
dapat diterapkan dalam alur kerja Python SDK v2 di pelajaran 19 pada platform yang sama.

Anda juga akan belajar memisahkan pelatihan dari inferensi opsional serta menyimpan
catatan pembersihan. Tindakan antarmuka yang berhasil bukan bukti bahwa model
aman atau berguna bagi populasi yang dituju.

## Landasan Konsep

Sebuah **eksperimen** mengelompokkan pekerjaan pelatihan yang berkaitan. Sebuah **pekerjaan** adalah proses yang dijalankan secara spesifik,
dan **pekerjaan anak** adalah percobaan yang menguji model berbeda. Sebuah **aset
data** memberi nama pada himpunan data dan versinya agar Anda dapat melacak input di kemudian hari.

Contoh kita menggunakan himpunan data historis Heart Failure Clinical Records.
`DEATH_EVENT` adalah kematian selama tindak lanjut pada pasien yang sudah mengalami gagal
jantung—bukan serangan jantung dan bukan timbulnya gagal jantung. Ini hanya
latihan pembelajaran, bukan layanan prediksi medis. Periode tindak lanjut bervariasi,
kohortnya kecil, dan latihan klasifikasi biner tidak menggantikan analisis survival
atau validasi klinis.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Pahami dan siapkan data

Mulailah dengan menentukan informasi apa yang akan tersedia saat prediksi dibuat. Untuk
latihan ini, kita menggunakan pengukuran awal dan mengecualikan durasi tindak lanjut `time`.
Menyertakan pengukuran yang baru diketahui kemudian merupakan **kebocoran
pada waktu prediksi**: hal ini dapat membuat validasi tampak lebih baik tanpa membantu prediksi nyata.

CSV asli memiliki 13 kolom berikut. Pertahankan kolom biner numerik sebagai 0/1;
jangan mengubahnya secara sewenang-wenang menjadi string atau nilai JSON Boolean antara
pelatihan dan inferensi.

| Kolom | Makna / satuan |
| --- | --- |
| `age` | Usia dalam tahun |
| `anaemia` | Penurunan sel darah merah atau hemoglobin, dikodekan 0/1 |
| `creatinine_phosphokinase` | Kadar enzim CPK, mcg/L dalam deskripsi sumber |
| `diabetes` | Indikator diabetes, 0/1 |
| `ejection_fraction` | Persentase darah yang keluar dari jantung pada setiap kontraksi |
| `high_blood_pressure` | Indikator hipertensi, 0/1 |
| `platelets` | Trombosit, kilotrombosit/mL dalam deskripsi sumber |
| `serum_creatinine` | Kreatinin serum, mg/dL |
| `serum_sodium` | Natrium serum, mEq/L |
| `sex` | Pengodean jenis kelamin biner dari sumber; jangan menyimpulkan definisi gender yang menyeluruh |
| `smoking` | Indikator merokok, 0/1 |
| `time` | Periode tindak lanjut dalam hari; kecualikan dari prediktor awal |
| `DEATH_EVENT` | Kematian selama tindak lanjut, 0/1; target, bukan fitur input |

Gunakan [himpunan data UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([unduh ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Sumber [cerminan Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
hanya menjadi sumber alternatif jika CSV cocok dengan checksum di bawah.
Cantumkan atribusi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
dan kutip sumbernya: Chicco dan Jurman (2020), *Pembelajaran mesin dapat memprediksi
kelangsungan hidup pasien gagal jantung hanya dari kreatinin serum dan fraksi
ejeksi*. Kohort klinis asli dijelaskan dalam
dokumentasi himpunan data yang ditautkan. Judul makalah bukan dukungan klinis.

Sumber yang diperiksa berisi **299 baris, 203 target bernilai nol, dan 96 bernilai satu**. SHA-256 CSV-nya
adalah:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Gunakan [petunjuk persiapan lokal di pelajaran 19](../19-Azure/README.md#acquire-and-prepare-the-data)
untuk memperoleh pembagian data pelatihan 239 baris dan data uji/60 baris yang persis. Menjalankan helper lokal kecil ini merupakan persiapan opsional
untuk pelajaran low-code ini, bukan pelatihan Azure SDK.
Pengajar dapat memberikan folder dan manifes yang telah disiapkan kepada peserta yang
memilih jalur yang sepenuhnya berbasis UI. Jangan diam-diam mengganti dengan
himpunan data yang belum diverifikasi.

Unggah hanya `artifacts/train` folder tersebut. Folder ini berisi `records.csv`, dengan 11
prediktor awal dan `DEATH_EVENT`, serta sebuah berkas `MLTable` . `MLTable` adalah berkas
teks kecil berisi petunjuk pembacaan: berkas ini menyebutkan CSV dan menentukan pemisah,
pengodean, header, dan tipe bilangan bulat untuk `DEATH_EVENT`. Teks CSV tidak menyimpan
tipe kolom. Tanpa konversi eksplisit ke bilangan bulat, Studio dapat menyimpulkan label desimal
dan menolaknya untuk klasifikasi, meskipun semua nilainya 0 atau 1.
Alur kerja **Table (mltable)** Studio memerlukan berkas ini bersama data;
mengunggah CSV saja tidak cukup.

Pastikan folder ini hanya berisi kedua berkas tersebut dan `time` telah
dihapus dari CSV. Simpan `artifacts/test/records.csv` dan `request.json` lokal
untuk evaluasi akhir. Ada 19 kasus positif dalam data uji. Jangan unggah seluruh folder
artifacts, karena akan mencampur baris pelatihan dan pengujian.

## 2. Konfigurasikan eksperimen Studio kecil

Sebelum membuka Studio, sepakati workspace dan langganan yang sudah ada,/grup
sumber daya, wilayah, izin yang disetujui administrator, kuota CPU, anggaran
biaya, dan penanggung jawab pembersihan. Jangan membuat workspace atau meminta peran Owner yang luas
hanya untuk melewati kegagalan izin. Penawaran langganan atau kredit tidak
menjamin bahwa eksperimen ini gratis.

Masuk ke [Azure Machine Learning Studio](https://ml.azure.com) hanya setelah
mendapat persetujuan. Tutorial resmi [tanpa kode](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
menjelaskan layar pembuatan pekerjaan, tetapi menggunakan **himpunan data yang berbeda**. Beberapa contoh deployment di
halaman tersebut masih menjelaskan penyajian ACI dengan/autentikasi dinonaktifkan;
jangan gunakan pengaturan tersebut di sini **Deployment opsional kita mengikuti**. panduan endpoint MLflow terkelola yang berlaku saat ini.
Gunakan browser lengkap untuk masuk secara interaktif dan selesaikan permintaan Windows Hello,

kunci keamanan, atau autentikasi multifaktor di sana. Periksa
Profile **dan** Switch **Directory
agar browser menggunakan akun, direktori, dan langganan yang disetujui.** Autentikasi Azure CLI terpisah: sesi CLI yang berfungsi tidak memastikan
akun mana yang digunakan Studio.
Pilih workspace yang disetujui. Buka

1. Authoring → Automated ML → New **Automated ML job
   Wizard yang diperiksa mengelompokkan pengaturannya ke dalam**. Training **method
   Basic settings**, **Task type & data**, **Task settings**, **Compute**,
   **dan** Review **Pilih pelatihan otomatis jika diminta memilih metode.**. Di
2. Basic settings **beri nama eksperimen, misalnya**, dan berikan nama unik untuk pekerjaan yang Anda catat. `heart-failure-education`
   Di bagian
3. Task type & data **pilih**, Classification **Untuk aset baru,**. pilih
   Create **dan beri nama** . Jika nama tersebut `heart-failure-baseline-studio`sudah digunakan, biarkan wizard pekerjaan tetap terbuka lalu buka daftar
   Data **workspace di tab browser lain. Pilih aset yang ada dan pilih**
   New version
   **alih-alih membuat nama duplikat. Pada kedua alur, pertahankan** Table
   **mltable (sebagai tipenya, lalu pilih)** From local files **Pilih datastore yang disetujui, lalu**.
4. Upload folder **dan pilih hanya** . File
   `artifacts/train`harus merujuk ke `MLTable` dengan pemisah koma, `./records.csv` pengodean UTF-8, header baris pertama, serta konversi bilangan bulat untuk
   ; helper persiapan menulis pengaturan ini. Pastikan kedua
   `DEATH_EVENT`berkas selesai diunggah, dengan opsi
   Overwrite if already exists
   **dinonaktifkan. Alur ini menggunakan** petunjuk pembacaan, bukan layar format CSV terpisah. `MLTable`
   Tinjau dan buat aset. Aset baru dimulai pada versi
5. ; koreksi `1`akan membuat versi baru. Catat tipe, ID, dan versinya. Kembali ke wizard
   pekerjaan,
   Refresh **daftar data, lalu pilih kembali aset secara eksplisit:** memperbarui daftar saja dapat mempertahankan pilihan sebelumnya. Jangan timpa berkas
   yang mendasari versi sebelumnya. Nama yang berbeda menghindari kebingungan dengan MLTable
   milik pelajaran 19. Periksa bahwa berkas sumber memiliki 239 baris
   `heart-failure-baseline-train:1` dan 12 kolom numerik, mencakup kedua kelas target dan tanpa
   , lalu periksa `time`kolom yang dibaca Studio sebelum pelatihan.
   Pilih
6. sebagai target dan pastikan Studio melaporkan tipe bilangan bulat, `DEATH_EVENT` bukan
   Decimal **Pilih**. AUCWeighted **sebagai metrik utama** Ejaan SDK:
   (. Pilih `AUC_weighted`)validasi silang k-fold **dan atur** Number of cross validations
   **menjadi** Mengubah pilihan data dapat **3**. mengatur ulang kolom ini, jadi periksa kembali sebelum mengirimkan. Biarkan
   Test data **sebagai** None
   **jangan gunakan berkas pengujian yang disisihkan untuk pemilihan model.**; Buka
7. View additional configuration settings **Hapus centang**. Explain best **model
   dan** Enable ensemble stacking **Nonaktifkan**. Use all supported **models
   lalu pilih**, LogisticRegression **dan** RandomForest **di bagian** Allowed models
   **Biarkan opsi**. Positive class label **kosong untuk** pemilihan otomatis. Ini adalah pengaturan model, bukan kolom masuk: abaikan saran
   pengelola kata sandi dan hapus detail akun yang terisi otomatis.
   Simpan pengaturan ini. Catat daftar blokir yang setara jika antarmuka Anda
   menawarkan opsi tersebut.
   Perluas
8. Limits **Atur**. Max trials **menjadi** Max concurrent trials **3**, **menjadi**
   Max nodes **1**, **menjadi** Experiment timeout **1**, **menit (menjadi)** dan **20**
   Iteration timeout **menit (menjadi)** Antarmuka Studio yang diperiksa **15**. menolak batas waktu iterasi di bawah 15 menit; jangan salin batas lima menit dari contoh SDK
   ke kolom ini. Periksa pesan validasi sebaris
   sebelum melanjutkan.
   Pilih klaster
9. komputasi CPU **yang disetujui, dengan jumlah minimum**, dan maksimum **0**, node, **1** serta
   120 detik **sebelum penskalaan turun saat idle. Jangan gunakan instans komputasi yang terus berjalan** atau default serverless yang belum ditinjau. Pilih SKU yang sebenarnya
   hanya setelah memeriksa memori, harga, kapasitas wilayah, dan kuota.
   Tinjau semua pengaturan sebelum
10. Submit training job **Jika UI saat ini tidak dapat**. menyatakan batasan tersebut, hentikan sebelum mengirimkan dan gunakan konfigurasi SDK v2 eksplisit
    di pelajaran 19, alih-alih menerima pengaturan default tanpa batas.
    Antarmuka Studio yang diperiksa menyediakan tombol stacking, tetapi tidak ada tombol voting

terpisah. Kedua metode menggabungkan model yang telah dilatih; menonaktifkan stacking saja tidak
membuktikan bahwa voting dinonaktifkan. Pekerjaan ensemble voting dapat menambahkan pekerjaan setelah
percobaan pencarian. Profil SDK di pelajaran 19 secara eksplisit menonaktifkan kedua metode dan
menggunakan batas waktu percobaan lima menit. Pilih profil yang sesuai dengan
anggaran yang disetujui, bukan menganggap kedua konfigurasi identik.
Pantau pekerjaan dan biayanya. Jika mencapai batas waktu 30 menit, batalkan proses yang belum selesai

di Studio, pastikan pembatalan berhasil, lalu lakukan pembersihan. Batas waktu pencarian bukan
batas pengeluaran yang ketat: penyediaan, penjelasan, dan operasi lainnya dapat menambah waktu
dan biaya. Anggaran kecil dapat berakhir tanpa model yang berhasil.
3. Periksa hasilnya, bukan hanya papan peringkat

## Setelah pekerjaan induk mencapai status

Completed **buka**, Models + child jobs **dan periksa** percobaan yang dipilih di bagian
Metrics **Catat ID pekerjaan induk dan anak, versi data**. pelatihan, versi lingkungan yang digunakan, metrik, dan metode validasi.
Tinjau matriks kebingungan dan recall per kelas, serta AUC.
“Terbaik” berarti terbaik di antara percobaan yang dilakukan menurut metrik ini—bukan yang terbaik

secara mutlak, tidak bias, atau valid secara klinis. Penjelasan fitur menggambarkan
perilaku model yang dipasang, bukan hubungan sebab-akibat. Membuat penjelasan merupakan pekerjaan
opsional dengan anggaran terpisah.
Di bagian

Outputs + logs **milik anak yang dipilih, temukan folder model MLflow**, yang berisi
, tanda tangannya, `MLmodel`dan model yang disimpan. Baca metadata runtime serta `conda.yaml`, `python_env.yaml`,
`requirements.txt` nama fitur; runtime pelatihan terpisah dari lingkungan Python lokal Anda.
Buka bilah alat anak
More commands → Register model

Pilih keluaran bernama **yang berisi folder tersebut, konfirmasikan tipe**. MLflow
dan masukkan nama model serta **versinya. Tinjau sebelum memilih** Register
Ikuti tautan keberhasilan dan periksa **tipe, versi, dan tautan**. Created by job
model tersebut, lalu cocokkan dengan anak yang dipilih. **Jika artefak tidak ada, selidiki pekerjaan tersebut alih-alih memilih sebuah** model yang tidak terkait.
.
pickle acak. Bandingkan dengan
[panduan pendaftaran resmi](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Penerapan HTTPS opsional dan pembersihan

Anda dapat menyelesaikan pelajaran pelatihan tanpa membiarkan layanan web tetap berjalan.
Penerapan bersifat opsional dan memiliki kuota/izin/serta batas anggaran tersendiri.
Instans online terkelola dapat dikenai biaya meskipun tidak menerima permintaan.

Untuk mencoba inferensi, gunakan **Endpoints → Real-time endpoints → Create** dan pilih
model MLflow yang didaftarkan. Pilih **More options** alih-alih langsung
mengirimkan panel penerapan cepat: pilihan bakunya yang dicentang adalah tiga instans.
Di **Endpoint**, pilih nama unik, **Managed** compute dan **Microsoft Entra
berbasis token (Azure AD)** authentication (`aad_token`). Pastikan identitas yang masuk
memiliki izin penilaian. Tinjau pengaturan penerapan dan komputasi,
termasuk satu instans penyajian yang disetujui, sebelum mengirimkan apa pun.

Penerapan MLflow tanpa kode dapat membuat lingkungan penilaian dari model.
Tinjau dependensinya dan sumber paket yang disetujui organisasi Anda sebelum
mengizinkan build. Pelajaran 19 menyediakan lingkungan hasil resolusi yang dikurasi Microsoft
dengan adaptor penilaian eksplisit serta memverifikasi artefak model yang diunduh
.

Langkah **Code + environment** di wizard lanjutan memiliki **Customize environment
dan sakelar skrip penilaian** . Untuk jalur eksplisit itu, pilih
[adaptor penilaian pelajaran 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) dan versi persis lingkungan terkurasi
yang tercatat untuk model. Jangan menggantinya dengan versi terbaru dari pemilih. Pada antarmuka yang diperiksa,
tercantum, tetapi `ai-ml-automl:65` memfilter berdasarkan versi model yang telah diresolusi
tidak menampilkan hasil. Halaman registri berversi `41` dan referensi SDK tetap tersedia. Jika versi atau pengaturan autentikasi yang diperlukan
tidak tersedia di wizard, berhenti sebelum
Deploy
**dan gunakan konfigurasi SDK eksplisit dari pelajaran 19 dengan persetujuan; jangan** menonaktifkan autentikasi atau membuat lingkungan pengganti yang belum ditinjau.
Catat apakah penerapan dibuat melalui Studio atau SDK. Kemudian periksa

lingkungan penyajian aktual dan tanda tangan model terhadap permintaan 11 fitur.
Tunggu hingga status penerapan menjadi
Succeeded **pada antarmuka yang diperiksa**; tidak menampilkan
Test **saat penerapan masih dibuat. Buka** Test **, pilih penerapan yang dimaksud secara eksplisit, lalu tempelkan permintaan yang telah disiapkan**,
. `request.json`.
Contoh yang lebih singkat ini menunjukkan struktur yang sama dengan satu baris:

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

Baris di atas bersifat sintetis dan hanya menunjukkan bentuk. Jangan pernah menyertakan target
atau durasi tindak lanjut dalam permintaan. Amplop ini `input_data` sesuai dengan penyajian tanpa kode MLflow
dan adaptor pelajaran 19; skrip khusus lainnya mungkin memerlukan format berbeda. Verifikasi
bahwa URI endpoint diawali dengan
HTTPS **, biarkan verifikasi TLS aktif, dan jangan pernah**, menempelkan kredensial ke notebook yang disimpan.
Pilih

Test **dan periksa respons aktual. Jika panel menampilkan** Network Error
**, jangan anggap pesan itu sebagai prediksi atau mengubah**, autentikasi, TLS, atau perlindungan browser agar pesan itu hilang. Catat kegagalan
browser secara terpisah dari pemeriksaan HTTPS SDK yang diizinkan. Selama
validasi, permintaan satu baris dari set pengujian yang disisihkan berhasil melalui/HTTPS terautentikasi, tetapi permintaan yang sama di Studio menampilkan
Failed to test model: Network Error
.
**Harapkan satu label kelas untuk setiap baris, bukan suatu**.

urutan yang dijamin. Nilai nol `[true, false]` berarti model terlatih memilih kelas “tidak ada kematian tercatat selama tindak lanjut”;
ini tidak menjamin seseorang aman atau tidak akan mengalami serangan jantung. Gunakan
label aktual yang disisihkan sekali untuk melaporkan akurasi, recall, dan
baseline kelas mayoritas. Dokumentasikan ketidakpastian alih-alih menyetel model berdasarkan set pengujian akhir.
Setelah pengujian—atau setelah penerapan gagal—hapus

hanya endpoint dan penerapan **latihan ini. Batalkan tugas yang belum selesai, hapus**
klaster pelatihan khusus, dan hentikan
hapus instans komputasi yang dibuat secara terpisah. Pastikan nama-nama tersebut/sudah tidak ada dan tidak ada simpul yang berjalan. Catat bukti pembersihan. Data yang diunggah,
aset model, penyimpanan, citra registri, dan log mungkin tetap dikenai biaya;
mengarsipkan aset tidak menghapus byte-nya. Penghapusan seluruh grup sumber daya
memerlukan konfirmasi terpisah bahwa semua sumber daya adalah bagian dari latihan ini.
Retensi soft-delete Azure ML dapat mencadangkan nama ruang kerja yang dihapus; gunakan
nama baru untuk latihan sementara yang baru, alih-alih memulihkan atau menghapus permanen
ruang kerja yang kepemilikannya belum Anda verifikasi.
Menyatukan Semuanya

## Studio dan SDK v2 menyatakan keputusan ML yang sama, meskipun wizard aset datanya

berbeda. Simpan hash data asli, manifes pemisahan yang disiapkan, ID aset yang tepat,
versi, tugas,
lingkungan/, ID model, evaluasi, dan pembersihan secara bersamaan./Pada 11 Desember 2026, panduan melalui browser lengkap mengunggah data pelatihan yang disiapkan,/membuat versi aset target bilangan bulat yang telah dikoreksi, dan mengirimkan satu tugas Studio dengan batasan yang jelas.

Tugas tersebut selesai dalam sekitar 12 menit. Papan peringkatnya berisi dua
uji coba RandomForest dan satu VotingEnsemble pemenang, dengan validasi silang
AUC tertimbang
. Metrik pemenang, berkas MLflow, dan metadata runtime
diperiksa sebelum mendaftarkannya melalui Studio. **0.7644**. Matriks kebingungan mentah menggabungkan tiga lipatan validasi. Baris adalah label sebenarnya
dan kolom adalah label prediksi:

Kelas sebenarnya
Prediksi 0

| Prediksi 1 | Untuk kelas 1, | recall |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

adalah proporsi positif aktual yang ditemukan: **, atau** Ini merupakan peringatan berguna agar tidak menilai
`38 / (39 + 38)`model hanya berdasarkan AUC. Jumlah ini menggambarkan baris validasi silang data pelatihan, **49.35%**. bukan set pengujian 60 baris yang disisihkan. Rasio yang dihitung dari jumlah gabungan juga dapat
berbeda dari rata-rata metrik per lipatan di Studio.
Wizard endpoint diperiksa secara terpisah: autentikasi Entra dan skrip penilaian khusus
tersedia, tetapi runtime terkurasi yang persis tidak tercantum.

Fallback SDK yang disetujui menerapkan model yang didaftarkan Studio dengan adaptor kursus
dan runtime yang tepat. Pemanggilan SDK dan HTTPS terautentikasi sama-sama menghasilkan
60 prediksi yang sama untuk data uji yang disisihkan. Permintaan dengan kolom yang hilang dan bilangan bulat terlalu besar
ditolak dengan HTTP 424 dan status model 400, bukan dihitung sebagai prediksi.
Pada data uji yang tidak disentuh itu, akurasi adalah
dibandingkan dengan

baseline kelas mayoritas. Recall kelas kematian adalah **71.67%**, 5 dari 19 kasus **68.33%**
recall kelas bukan-kematian adalah **26.32%** (38 dari 41);
. Ini adalah baris dan **92.68%** (metrik yang berbeda dari hasil validasi silang di atas. Hanya label kelas yang)dikumpulkan, sehingga AUC data uji yang disisihkan tidak dihitung.
Tab Test bawaan diperiksa setelah penerapan. Permintaan yang dipicu pengguna
menampilkan

Failed to test model: Network Error
sehingga inferensi browser tetap **belum terverifikasi meskipun pemeriksaan layanan berhasil. Ini bukan klaim bahwa penerapan hanya melalui UI atau bahwa UI berhasil dari awal hingga akhir. Lihat pelajaran 19 untuk hasil**, model berbeda yang dilatih dengan SDK. Kuota, izin, kompatibilitas lingkungan,
penerapan, biaya, dan pembersihan Anda sendiri tetap perlu diverifikasi; pemeriksaan
sebelumnya bukan jaminan atau validasi klinis.
Waktu Latihan
Selesaikan
tugas

## . Jika akses cloud tidak tersedia, kirimkan

kontrak data dan rencana konfigurasi beranotasi dengan langkah langsung yang secara eksplisit [ditandai terhambat; jangan mengarang tangkapan layar atau metrik.](assignment.md)Untuk latar belakang ML klasik lebih lanjut, lihat kurikulum
klasifikasi ML for Beginners dari Microsoft
. Kurikulum tersebut melengkapi konsep evaluasi tanpa mengubah platform pelajaran ini.

Untuk topik opsional terpisah, pelajari
[Generative AI for Beginners dari Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Pelajaran aplikasi AI generatifnya tidak menggantikan eksperimen Studio Azure ML klasik ini

atau menambahkan persyaratan pada tugas.
[Panduan Solusi](https://github.com/microsoft/generative-ai-for-beginners).
Bandingkan konfigurasi Anda dengan tabel dan pengaturan tugas berbatas di
pelajaran 19

## . Referensinya mencakup pemeriksaan permintaan lokal

dan alur kerja Azure opsional yang terlindungi. Algoritme pemenang atau
[prediksi yang berbeda bukan dengan sendirinya kesalahan.](../19-Azure/README.md)Periksa saja apakah fitur
target sudah benar, set pengujian disisihkan,
metrik bernilai hingga, silsilah tercatat, dan pembersihan terverifikasi. Kuota yang tidak tersedia

atau proses pelatihan yang tidak berhasil harus didokumentasikan dengan jujur./Uji Pengetahuan
Mengapa pengukuran tindak lanjut harus dikecualikan dari prediksi baseline?
Mengapa AUC validasi yang tinggi tidak membuktikan kegunaan klinis?

## Ringkasan Bab

1. Anda menghubungkan keputusan tentang himpunan data dengan alur kerja AutoML Studio dan belajar
2. membedakan eksperimen edukatif kecil dari sistem operasional. Pada pelajaran berikutnya, Anda akan menyatakan keputusan yang sama menggunakan SDK v2 yang didukung.

## Kuis pascakuliah

Tinjauan & Belajar Mandiri
Sumber ditinjau pada 11 Desember 2026:
Mengonfigurasi AutoML

[Endpoint MLflow terkelola dan format input](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Mengautentikasi endpoint online

Himpunan data UCI dan atribusi

- [Tangkapan layar lama di repositori adalah ilustrasi historis, bukan bukti](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [perilaku UI saat ini. Tidak ada implikasi bahwa Azure Container Instances akan dihentikan;](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [kursus ini sekarang memilih endpoint terkelola yang terautentikasi.](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Sumber data UCI dan atribusi](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Tangkapan layar lama di repositori adalah ilustrasi historis, bukan bukti
perilaku UI saat ini. Tidak ada implikasi bahwa Azure Container Instances akan dihentikan;
kursus ini sekarang memilih endpoint terkelola yang terautentikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->