# Ilmu Data di Cloud: Azure Machine Learning SDK v2

## Pendahuluan

Pada pelajaran 18, Anda menggunakan Azure Machine Learning Studio untuk menjelaskan sebuah
eksperimen pelatihan. Di sini, Anda menjelaskan tugas klasifikasi tabular klasik yang sama dalam
Python. Platformnya tetap **Azure Machine Learning**, bukan layanan AI yang
berbeda.

Mulai secara lokal: Anda dapat memvalidasi data dan membuat objek SDK tanpa masuk
atau mengeluarkan biaya. Pelatihan dan deployment opsional merupakan langkah terpisah yang
harus diotorisasi secara eksplisit. **Pemeriksaan offline tidak membuktikan bahwa job atau endpoint cloud
berfungsi.**

[Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Tujuan Pembelajaran

Anda akan menghubungkan tahap pengumpulan, analisis, dan pemeliharaan dalam siklus hidup dengan
aset Azure ML berversi. Versi adalah snapshot bernama yang memungkinkan Anda
mengetahui input mana yang menghasilkan suatu hasil.

Di akhir pelajaran, Anda dapat menyiapkan pemisahan data yang mencegah kebocoran, menjelaskan sebuah job AutoML yang dibatasi,
menelusuri garis keturunan data/job/lingkungan/model, serta menjelaskan cara menguji dan
menghapus endpoint terkelola terautentikasi yang opsional.

## Dasar Konsep

Target `DEATH_EVENT` berarti **kematian selama masa tindak lanjut pada pasien dengan gagal
jantung**. Ini tidak berarti serangan jantung atau timbulnya gagal jantung. Dataset historis kecil ini
digunakan untuk pendidikan, bukan diagnosis, triase, atau pengobatan.
Masa tindak lanjut yang beragam dan populasi terpilih membatasi generalisasi.

Kami tidak menyertakan `time` (durasi tindak lanjut) sebagai prediktor karena nilainya tidak diketahui pada
waktu prediksi awal yang diusulkan. Menghapusnya tidak menjadikan latihan ini
model klinis tervalidasi. Lihat [pelajaran 18](../18-Low-Code/README.md) untuk
makna fitur, atribusi sumber, dan pengaturan Studio yang sesuai.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Siapkan lingkungan lokal Anda

Gunakan lingkungan Python kursus untuk notebook. Instal paket tambahan
[profil cloud](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) ke lingkungan terisolasi, bukan ke
lingkungan yang menjalankan aplikasi produksi. Python 3.10–3.13 memenuhi persyaratan
paket klien ini; lingkungan pelatihan AutoML yang dikelola dari jarak jauh
merupakan lingkungan yang berbeda.

Rilis publik stabil yang diperiksa pada **11 Desember 2026** adalah
`azure-ai-ml==1.35.2` dan `azure-identity==1.27.1`. “SDK v2” adalah generasi API;
versi paket `1.x` tidak **menjadikannya** SDK v1. Jalur yang sudah dihentikan
`azureml.core`/`azureml-sdk` tidak digunakan. Jangan salin contoh `AutoMLConfig`,
`AciWebservice` atau `Model.deploy` darinya ke notebook ini.

Dari `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Pengujian ini membuat serialisasi entitas SDK sungguhan dengan jaringan diblokir.
Pengujian ini juga menolak input penilaian yang formatnya salah. Pengujian ini tidak mengautentikasi, mengirimkan
job, atau memvalidasi izin layanan.

### Dapatkan dan siapkan data

Unduh [ZIP UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
dan ekstrak `heart_failure_clinical_records_dataset.csv` ke dalam `artifacts/source`.
Sebagai alternatif, dapatkan byte yang sama dari [cermin Kaggle kursus](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Jangan unggah data pasien pribadi. Byte sumber telah diperiksa terhadap SHA-256 ini:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skrip [persiapan](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) memeriksa checksum ini, 13
kolom sumber, nilai numerik berhingga, 299 baris, dan jumlah target (203 nol, 96 satu).
Unduhan yang berbeda harus diselidiki, bukan diam-diam diterima sebagai versi 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Skrip ini menulis 239 baris pelatihan dan 60 baris yang ditahan untuk pengujian, sebuah file `MLTable` di samping setiap CSV,
`request.json` serta `data-manifest.json`. MLTable menjelaskan cara membaca tabel.
Setiap file secara eksplisit mengonversi `DEATH_EVENT` menjadi bilangan bulat: teks CSV tidak
menentukan tipe kolom, dan Studio menolak target desimal hasil inferensi untuk
klasifikasi. Instruksi pembacaan ini tidak mengubah nilai CSV.
SDK mengunggah folder hanya ketika Anda secara eksplisit mendaftarkan data tersebut.

Pemisahan menggunakan seed 42 di setiap kelas target, dengan 19 kasus positif dalam data uji.
Jangan gunakan set uji tersebut untuk pemilihan model. CSV yang disiapkan berisi 11
prediktor dasar ditambah target; tidak satu pun menyertakan `time`.

### Buka notebook

Jalankan [notebook panduan](notebook.ipynb) dari direktori pelajaran ini. Notebook dimulai
dengan input sintetis semata-mata untuk menguji format permintaan, bukan untuk menyimulasikan bukti klinis.
Jalankan [notebook referensi](solution/notebook.ipynb) dari `solution`;
notebook ini secara eksplisit menemukan helper induk dan artefak.

Semua sakelar cloud dalam referensi secara default bernilai `False`. Biarkan tetap nonaktif sampai persyaratan berikut terpenuhi. Jangan gunakan “Run all” setelah mengaktifkan operasi cloud.
Jangan gunakan “Run all” setelah mengaktifkan operasi cloud.

## 2. Otorisasi proses pelatihan kecil

Gunakan workspace Azure ML yang sudah ada dan disetujui secara eksplisit. Sepakati langganan,
grup sumber daya, wilayah, izin yang disetujui administrator, kuota CPU, dan
anggaran biaya sebelum masuk. Notebook tidak pernah membuat workspace atau
menetapkan peran. Mintalah administrator memberi hanya izin yang diperlukan untuk data workspace,/job,
komputasi, dan (jika diperlukan) operasi endpoint, bukan akses Owner untuk seluruh langganan.

Setelah mendapat otorisasi, autentikasi menggunakan Azure CLI di komputer Anda dan pilih
langganan yang disetujui. Referensi menggunakan `AzureCliCredential` agar
menggunakan proses masuk yang disengaja tersebut, bukan mencoba kredensial lain yang tidak terkait. Tetapkan
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` dan
`AZUREML_TRAINING_SKU` di shell lokal Anda. Pengidentifikasi ini adalah konfigurasi,
bukan rahasia; jangan pernah memasukkan token atau kredensial ke notebook.

SKU dipilih dengan sengaja setelah memeriksa ketersediaan regional, memori,
harga, dan kuota. Ukuran CPU seperti `Standard_DS3_v2` hanya contoh, bukan
jaminan kapasitas atau harga tetap.

| Pengaturan | Default kursus | Alasan |
| --- | --- | --- |
| Node pelatihan | Minimum 0, maksimum 1 | Kurangi skala komputasi pelatihan yang menganggur. |
| Pengurangan skala saat menganggur | 120 detik | Hindari node minimum yang selalu aktif. |
| Konkurensi uji coba | 1 | Batasi pelatihan yang berjalan secara bersamaan. |
| Batas waktu AutoML / batas waktu uji coba | 20 / 5 menit | Batasi pencarian; model yang berguna tidak dijamin. |
| Uji coba / lipatan validasi | 3 / 3 | Pencarian kecil dengan validasi silang hanya pada data pelatihan. |
| Ensemble / job penjelasan | Dinonaktifkan pada awalnya | Hindari pekerjaan tambahan di luar batas waktu utama. |
| Instans komputasi notebook | Tidak diperlukan | Orkestrasi secara lokal alih-alih menyewa VM tambahan. |
| Deployment online | Nonaktif | Inferensi yang disediakan dapat menimbulkan biaya meskipun sedang tidak digunakan. |

Batas waktu bukan batas biaya: antrean,/penyediaan, penyimpanan, dan pembersihan dapat
memperpanjang waktu yang berlalu. Referensi juga membatalkan job pelatihan yang belum selesai
setelah jendela pemantauan lokal selama 30 menit. Pantau Cost Management dan
job di Studio; memutuskan koneksi notebook **tidak** membatalkan pekerjaan jarak jauh.

## 3. Bangun, periksa, dan telusuri job

Helper membangun job tanpa mengirimkannya ke Azure. Mulailah dengan objek kecil:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referensi mendaftarkan folder yang telah disiapkan sebagai MLTable berversi secara eksplisit,
lalu memberikan ID aset yang dikembalikan ke fungsi ini. Referensi menggunakan klasifikasi,
`AUC_weighted` dan validasi silang tiga lipatan. AUC mengukur pemeringkatan pada berbagai
ambang; metrik ini bukan probabilitas individual yang terkalibrasi atau persetujuan klinis.
Periksa juga recall khusus kelas, matriks kebingungan, dan keterbatasan populasi.

Setelah job induk berstatus **Completed** , gunakan **Models + child jobs** di Studio untuk memeriksa
uji coba yang dipilih. Catat nama job anaknya secara persis dan metrik utama berhingga
antara 0 dan 1. Jangan memilih dengan melihat hasil set uji yang ditahan. Referensi
sengaja meminta Anda meninjau job anak tersebut, bukan memperkenalkan runtime AutoML lokal
kedua/MLflow.

Di bagian **Outputs + logs**, pastikan folder `outputs/mlflow-model` berisi
`MLmodel`, tanda tangan model, dan `conda.yaml`. Notebook mendaftarkan
folder tersebut, bukan berkas pickle yang ditebak, dengan nama dan versi model yang eksplisit.
Kemudian notebook mengunduh model yang terdaftar melalui API aset model dan memeriksa
tanda tangan fitur, lokasi berkas dependensi, serta hash berkas tanpa
melakukan unpickling pada model. Ini juga menghindari `jobs.download()`, yang secara internal memanggil
pengambilan job anak yang tidak didukung untuk beberapa proses AutoML.
Notebook memeriksa bahwa job yang dipilih adalah job anak yang selesai dan tercantum di bawah job induk ini.
Beberapa job anak AutoML dapat dicantumkan melalui SDK, tetapi tidak dapat diambil menggunakan
`jobs.get(child_name)`. Referensi menggunakan daftar tersebut, bukan pengambilan
yang tidak didukung itu. Jika daftar tidak mencantumkan lingkungan, salin referensi
berversi yang telah ditetapkan **Environment** untuk job terpilih dari Studio ke `REVIEWED_ENVIRONMENT_ID`.
Jangan menggantinya dengan versi yang ditebak atau `latest` label.

Referensi mencari versi lingkungan yang persis tersebut di registrinya atau
workspace saat ini; ID yang formatnya benar tetapi tidak ada tidaklah memadai.
Referensi mencatat ID lingkungan yang telah ditetapkan dan asal-usulnya bersama ID data,
job induk, job anak, dan model di `lineage.json`. Simpan definisi lingkungan,
kode pelatihan yang dihasilkan, dan berkas dependensi model bersama bukti proses Anda.
Referensi lingkungan yang ditinjau secara manual tidak diklaim telah
disimpulkan secara otomatis dari SDK.

Referensi menolak menimpa `lineage.json`yang sudah ada. Sebelum memulai
proses lain, selesaikan dan verifikasi pembersihan, lalu simpan tanda terima tersebut di bawah ID prosesnya dalam direktori bukti Anda.
Jangan pernah menghapus tanda terima yang belum selesai hanya untuk melewati
pemeriksaan ini; tanda terima tersebut membantu Anda menemukan sumber daya setelah sesi notebook gagal.

AutoML memilih lingkungan pelatihan terkelolanya; SDK lokal yang dipatok versinya tidak
mematok runtime jarak jauh tersebut. Jangan menggantinya dengan citra “latest” yang dibuat-buat.
Agar pelatihan ulang dapat direproduksi secara ketat, periksa kode pelatihan yang diekspor dan
lingkungan yang telah ditetapkan sebelum membangun job perintah terpisah.

## 4. Inferensi HTTPS terkelola opsional dan pembersihan

Referensi memasangkan `python_function` model MLflow terdaftar dengan
[adapter penilaian eksplisit](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) serta lingkungan pelatihan yang telah ditetapkan.
Untuk contoh AutoML ini, gunakan lingkungan kurasi Microsoft yang sesuai
dan verifikasi bahwa lingkungan tersebut mendukung model yang diekspor dan server
inferensi. Jangan membuat tag citra atau memasang paket ke dalam
build kontainer yang belum ditinjau.

Ini adalah rute penilaian kustom yang didokumentasikan, bukan pembuatan lingkungan otomatis tanpa kode.
Adapter memuat model terverifikasi satu kali, membaca nama fiturnya
dari tanda tangan model, memvalidasi permintaan, dan mengembalikan label kelas numerik.
Adapter tidak memasang paket. Menyediakan lingkungan pelatihan saja tidak
membuktikan bahwa kontainer inferensi yang dibuat otomatis akan berjalan.

Periksa [reservasi kuota endpoint terkelola](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
bukan hanya jumlah inti satu VM. Untuk SKU yang tunduk pada reservasi instans 20%,
satu instans memerlukan kuota untuk dua instans setelah pembulatan ke atas. Oleh karena itu, DS3_v2
DS3_v2 memerlukan delapan inti keluarga yang tersedia saat validasi, bukan enam. Pilih
SKU yang disetujui dan memenuhi kebutuhan memori runtime maupun kuota sebenarnya;
jangan menghindari pemeriksaan ini atau berasumsi bahwa instans yang lebih kecil akan selalu berfungsi.

Helper memeriksa ulang hash artefak yang diunduh sebelum deployment. Periksa
tanda tangan model sebelum mengirimkan JSON yang telah disiapkan. `input_data` Berkas
skrip penilaian yang dibuat memiliki `Inputs` struktur **yang berbeda** dari kontrak tersebut.

Dengan kuota penyajian yang disetujui secara terpisah/dan anggaran, tetapkan `AZUREML_SERVING_SKU` dan
aktifkan deployment. Endpoint terkelola menggunakan autentikasi Microsoft Entra
(`aad_token`), satu instans, dan HTTPS. Identitas pemanggil juga memerlukan izin penilaian endpoint
yang sesuai. Jangan nonaktifkan verifikasi TLS atau
mencetak token bearer. Notebook memverifikasi URI penilaian HTTPS, memanggil
deployment tertentu, dan memeriksa satu hasil 0/atau 1 untuk setiap input. Notebook tidak menjanjikan
label tertentu. Permintaan dengan kolom yang hilang harus gagal dalam validasi; Azure dapat
langsung mengembalikan HTTP 400/atau 422, maupun HTTP 424 dengan header kesalahan model yang menunjukkan
400/422. Kegagalan autentikasi bukan pengujian input salah format yang berhasil.
Jika deployment gagal, helper berupaya menyimpan log diagnostik secara lokal
sebelum pembersihan. Jaga kerahasiaannya. Kegagalan memulai kontainer memerlukan diagnosis runtime,
bukan autentikasi yang lebih lemah atau anggapan bahwa kuota adalah penyebabnya.

Gunakan label yang ditahan untuk pengujian satu kali guna melaporkan akurasi dan recall khusus kelas,
termasuk baseline kelas mayoritas dan ukuran set uji yang kecil. Terus-menerus
menyesuaikan model terhadap set uji ini akan menjadikannya set validasi lain. Penjelasan model
opsional memerlukan pekerjaan tambahan dan menjelaskan model yang dipasang, bukan hubungan sebab-akibat.

Jalankan pembersihan referensi yang dikonfirmasi secara eksplisit, bahkan setelah kegagalan. Pembersihan ini
hanya menghapus endpoint dan klaster pelatihan dengan nama unik serta tag kepemilikan proses ini.
Penghapusan endpoint turut menghapus deployment-nya. Konfirmasikan penghapusan dan
periksa job yang berjalan, node, dan instans komputasi apa pun yang dibuat secara terpisah di Studio.
Aset model dan/data, blob yang diunggah, citra registri, dan log mungkin
tetap ada dan menimbulkan biaya. Mengarsipkan aset tidak menghapus byte yang disimpannya.
Hapus seluruh grup sumber daya hanya melalui proses pembersihan sumber daya khusus yang telah disetujui secara terpisah—
bukan melalui notebook ini.

Penghapusan lunak workspace [Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
dapat mempertahankan metadata dan mencadangkan nama workspace yang dihapus selama 14 hari. Menghapus
grup sumber daya tidak berarti nama langsung dapat digunakan kembali. Untuk workspace sekali pakai yang
telah diotorisasi secara terpisah, tinjau penghapusan permanen **sebelum** menghapus
grup sumber dayanya; jangan pernah menghapus permanen workspace/bersama untuk menghindari
konflik nama.

## Menyatukan Semuanya

Kini Anda memiliki dua jenis bukti yang berbeda: skema lokal/pemeriksaan API dan,
hasil layanan langsung hanya setelah eksekusi yang diotorisasi. Catat keduanya secara terpisah.
Simpan hash sumber, hash pemisahan turunan, aset yang tepat/lingkungan/ID pekerjaan,
metrik, tanda tangan model, bentuk respons, dan bukti penghapusan secara bersamaan.

Pada 11 Desember 2026, pemeriksaan Azure ML klasik yang terisolasi menyelesaikan pendaftaran data,
ketiga uji coba AutoML yang dibatasi, pendaftaran model, serta verifikasi lima
file model yang diunduh. Adaptor penskoran eksplisit diterapkan pada DS2_v2
instans dengan lingkungan terkurasi Microsoft yang telah ditentukan dan menghasilkan 60
prediksi numerik melalui endpoint HTTPS terautentikasi.

Akurasi pada data yang ditahan adalah **70%**, dibandingkan dengan **68.3%** kelas mayoritas
dasar. Recall kelas kematian hanya **36.8%**; recall kelas nonkematian adalah
**85.4%**. AUC validasi silang pelatihan sebesar **0.7738** merupakan metrik yang berbeda
pada baris yang berbeda. Hasil dari kohort kecil ini bukan validasi klinis.

Pemeriksaan permintaan yang salah format pertama mengungkap kegagalan penguraian kesalahan SDK karena
adaptor mengembalikan string kesalahan, bukan objek dengan kode dan
pesan. Setelah koreksi itu, tindak lanjut langsung yang dibatasi memverifikasi pemanggilan SDK
dan HTTPS terautentikasi secara langsung. Keduanya menghasilkan 60 prediksi yang sama
untuk input valid. Permintaan dengan kolom yang hilang dan bilangan bulat yang terlalu besar masing-masing menghasilkan
HTTP 424 dengan status model 400 dan sebuah kesalahan terstruktur `InvalidRequest` Kesalahan. Dalam kasus ini,
424 menunjukkan bahwa model menolak input; ini adalah pemeriksaan penolakan yang
diharapkan, bukan prediksi yang berhasil atau kegagalan autentikasi.

Tindak lanjut tersebut menggunakan kembali model terverifikasi dan lingkungan bawaan yang persis sama tanpa
pelatihan ulang, dan hash sumber penskorannya cocok dengan adaptor yang dipublikasikan. Endpoint
dan ruang kerja khusus dihapus, dan ketiadaan grup sumber daya diverifikasi
secara independen. Kegagalan startup kontainer dan kuota penyajian sebelumnya
tetap merupakan kegagalan historis yang nyata, bukan uji negatif yang diharapkan.

Panduan terpisah menggunakan browser secara penuh kemudian membuat aset pelatihan
berversi, menyelesaikan pekerjaan terbatas yang diajukan melalui Studio, dan memeriksa metriknya,
matriks kebingungan, lima file MLflow, dan metadata runtime. Model pemenangnya,
VotingEnsemble, didaftarkan melalui Studio. AUC validasi silangnya adalah
**0.7644**; jangan keliru menganggap proses tersebut sebagai model yang dilatih dengan SDK dan dievaluasi di atas.
Lihat [panduan pelajaran 18](../18-Low-Code/README.md#putting-it-together)
untuk konfigurasi UI dan interpretasinya.

Wizard endpoint lanjutan menampilkan autentikasi Entra dan penskoran kustom,
tetapi pemilih lingkungan terkurasi tidak menampilkan versi model yang telah ditentukan.
Halaman registri berversi tetap dapat diakses. Fallback SDK yang disetujui
menerapkan lingkungan persis tersebut dan adaptor yang tidak diubah bersama model
yang didaftarkan melalui Studio. Pemanggilan SDK dan HTTPS terautentikasi kembali menghasilkan
60 prediksi yang cocok, dan kedua kasus input salah format menghasilkan HTTP 424 dengan
status model 400 dan `InvalidRequest`.

Untuk model yang dilatih melalui Studio ini, akurasi pada data yang ditahan adalah **71.67%** dibandingkan dengan
dasar yang **68.33%** sama. Recall kelas kematian adalah **26.32%** dan recall kelas nonkematian
adalah **92.68%**. Akurasi yang lebih tinggi tidak berarti pengenalan yang lebih baik terhadap
kelas kematian. Hasil ini berasal dari proses VotingEnsemble yang terpisah,
bukan RandomForest yang dilatih dengan SDK sebelumnya. AUC pada data yang ditahan tidak dihitung dari
label kelas yang dikumpulkan.

Tab **Uji** Studio bawaan muncul setelah penerapan selesai. Permintaan satu baris yang
dipicu pengguna menampilkan **Gagal menguji model: Kesalahan Jaringan**,
meskipun permintaan yang sama berhasil melalui HTTPS terautentikasi. Oleh karena itu, inferensi
di browser belum terverifikasi; keberhasilan layanan tidak menghapus kegagalan UI.
Jangan diam-diam beralih runtime, menonaktifkan autentikasi, atau melemahkan
perlindungan browser. Simpan bukti penghapusan dengan cakupan terbatas untuk setiap proses;
tagihan cloud akhir belum diverifikasi.

## Saatnya Berlatih

Selesaikan [tugas](assignment.md). Tanpa akses Azure, kirimkan pemeriksaan lokal
dan spesifikasi pekerjaan yang telah ditinjau, serta tandai secara eksplisit langkah langsung yang terhambat.
Itu merupakan bukti yang berguna, bukan klaim bahwa model telah diterapkan.

Bandingkan penjelasan Anda tentang klasifikasi dan evaluasi dengan pelajaran klasifikasi
[ML for Beginners dari Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Materi ML klasik tambahan ini tidak menggantikan platform Azure ML.

Jika kelak Anda ingin membangun aplikasi AI generatif,
[Generative AI for Beginners dari Microsoft](https://github.com/microsoft/generative-ai-for-beginners)
merupakan jalur pembelajaran opsional yang terpisah. Model dan alur kerja aplikasinya
bukan pengganti eksperimen Azure ML SDK v2 klasik dalam pelajaran ini.

## Panduan Solusi

Buku [notebook referensi](solution/notebook.ipynb) memisahkan persiapan, pelatihan,
pemilihan/pendaftaran, penerapan, dan penghapusan. Baca sel penjelasan
sebelum mengaktifkan setiap tahap. Helper ini digunakan bersama notebook terpandu, sehingga
skema payload dan pengaturan pekerjaan yang aman pada keduanya tidak dapat menyimpang secara terpisah.

Hasil lokal yang diharapkan adalah 239/baris pelatihan dan 60/baris pengujian, tanpa kolom target/tindak lanjut
dalam permintaan, dan pengujian offline yang berhasil. Pemenang, metrik, dan label prediksi langsung
bergantung pada proses yang dijalankan; kegagalan dan kuota yang tidak tersedia harus dilaporkan.

## Uji Pemahaman

1. Mengapa mengecualikan `time` mengurangi kebocoran saat prediksi tanpa membuktikan validitas klinis?
2. Biaya apa saja yang masih dapat timbul setelah klaster pelatihan dengan minimum nol menjadi idle?

## Rangkuman Bab

Anda menghubungkan kontrak data dengan alur kerja AutoML yang dibatasi dan berversi, serta mempelajari
batas bukti lokal. Berikutnya, pelajaran 20 membahas cara mempertanyakan bukti
dalam aplikasi dunia nyata.

[Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Sumber dan tinjauan versi

Ditinjau 11 Desember 2026:

- [Riwayat rilis Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) dan [Riwayat rilis Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): pin klien stabil saat ini tercantum di atas; entri yang belum dirilis bukan target instalasi.
- [Rilis PyYAML](https://github.com/yaml/pyyaml/releases): parser yang dipatok versinya membaca metadata model yang diekspor dengan `safe_load`; profil ini bukan file kunci lengkap untuk semua dependensi transitif.
- [Mengonfigurasi AutoML dengan SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, klasifikasi, dan batasan.
- [Contoh AutoML tabular resmi](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): pekerjaan turunan dan artefak yang dihasilkan; datasetnya berbeda dari dataset kita.
- [Panduan endpoint terkelola MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): model terdaftar, tanpa kode dan penskoran kustom eksplisit, serta `input_data`.
- [Autentikasi endpoint](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) dan [izin ruang kerja](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Pemberitahuan dukungan SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): dukungan berakhir pada 30 Juni 2026; ini tidak menyatakan bahwa setiap pekerjaan v1 yang sudah ada berhenti berjalan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->