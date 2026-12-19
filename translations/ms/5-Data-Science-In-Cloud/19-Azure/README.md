# Sains Data dalam Awan: Azure Machine Learning SDK v2

## Pengenalan

Dalam pelajaran 18, anda menggunakan Azure Machine Learning Studio untuk menerangkan satu
eksperimen latihan. Di sini, anda menerangkan tugas pengelasan jadual klasik yang sama dalam
Python. Platformnya masih **Azure Machine Learning**, bukannya perkhidmatan AI yang
berbeza.

Mulakan secara setempat: anda boleh mengesahkan data dan membina objek SDK tanpa log masuk
atau membelanjakan wang. Latihan dan penggunaan pilihan ialah langkah berasingan yang
memerlukan kebenaran nyata. **Pemeriksaan luar talian tidak membuktikan bahawa kerja awan atau titik akhir
berfungsi.**

[Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Objektif Pembelajaran

Anda akan mengaitkan peringkat pengumpulan, analisis dan penyelenggaraan dalam kitaran hayat dengan
aset Azure ML berversi. Versi ialah petikan bernama yang membolehkan anda
mengenal pasti input yang menghasilkan sesuatu keputusan.

Pada akhir pelajaran, anda boleh menyediakan pemisahan yang mengelakkan kebocoran, menerangkan
kerja AutoML yang terhad, menjejaki keturunan data/kerja/persekitaran/model, serta menerangkan cara menguji dan
mengalih keluar titik akhir terurus pilihan yang memerlukan pengesahan.

## Asas Konsep

Sasaran `DEATH_EVENT` bermaksud **kematian semasa tempoh susulan dalam kalangan pesakit yang mengalami kegagalan
jantung**. Ia tidak bermaksud serangan jantung atau permulaan kegagalan jantung. Set data sejarah yang kecil ini
adalah untuk tujuan pendidikan, bukan diagnosis, triage atau rawatan.
Tempoh susulan yang berbeza-beza dan populasi terpilih mengehadkan kebolehgunaan umum.

Kami mengetepikan `time` (tempoh susulan) daripada peramal kerana ia tidak diketahui pada
masa ramalan asas yang dicadangkan. Menggugurkannya tidak menjadikan latihan ini
model klinikal yang disahkan. Lihat [pelajaran 18](../18-Low-Code/README.md) untuk
makna ciri, atribusi sumber dan tetapan Studio yang sepadan.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Sediakan persekitaran setempat anda

Gunakan persekitaran Python kursus untuk buku nota. Pasang profil
[awan](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) dalam persekitaran terpencil, bukan
persekitaran yang menjalankan aplikasi pengeluaran. Python 3.10–3.13 memenuhi keperluan
pakej klien ini; persekitaran latihan AutoML yang diurus dari jauh
ialah persekitaran yang berbeza.

Keluaran awam stabil yang disemak pada **11 Disember 2026** ialah
`azure-ai-ml==1.35.2` dan `azure-identity==1.27.1`. “SDK v2” ialah generasi API;
versi `1.x` pakej itu **tidak** menjadikannya SDK v1. Laluan yang telah ditamatkan
`azureml.core`/`azureml-sdk` tidak digunakan. Jangan salin contoh `AutoMLConfig`,
`AciWebservice` atau `Model.deploy` daripadanya ke dalam buku nota ini.

Daripada `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Ujian ini membina dan mensirikan entiti SDK sebenar dengan rangkaian disekat.
Ujian ini juga menolak input pemarkahan yang cacat. Ujian ini tidak mengesahkan identiti, menghantar
kerja atau mengesahkan kebenaran perkhidmatan.

### Dapatkan dan sediakan data

Muat turun [ZIP Rekod Klinikal Kegagalan Jantung UCI](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
dan ekstrak `heart_failure_clinical_records_dataset.csv` ke dalam `artifacts/source`.
Sebagai alternatif, dapatkan bait yang sama daripada [cermin Kaggle kursus](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Jangan muat naik data pesakit peribadi. Bait sumber telah disemak dengan SHA-256 ini:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skrip [penyediaan](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) menyemak checksum ini, 13 lajur sumber,
nilai berangka terhingga, 299 baris dan bilangan sasaran (203 sifar, 96 satu).
Muat turun yang berbeza perlu disiasat, bukan diterima secara senyap sebagai versi 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Ia menulis 239 baris latihan dan 60 baris pegangan keluar, serta fail `MLTable` di sebelah setiap CSV,
`request.json` dan `data-manifest.json`. MLTable menerangkan cara membaca jadual.
Setiap fail menukar secara nyata `DEATH_EVENT` kepada integer: teks CSV tidak
mengisytiharkan jenis lajur, dan Studio menolak sasaran perpuluhan yang disimpulkan untuk
pengelasan. Arahan pembacaan ini tidak menulis semula nilai CSV.
SDK memuat naik folder hanya apabila anda mendaftarkan data secara nyata.

Pemisahan menggunakan benih 42 dalam setiap kelas sasaran, dengan 19 kes ujian positif.
Jauhkan set ujian itu daripada pemilihan model. CSV yang disediakan mengandungi 11 peramal
asas berserta sasaran; kedua-duanya tidak mengandungi `time`.

### Buka buku nota

Jalankan [buku nota berpandu](notebook.ipynb) daripada direktori pelajaran ini. Ia bermula
dengan input sintetik semata-mata untuk menguji format permintaan, bukan untuk mensimulasikan
bukti klinikal. Jalankan [buku nota rujukan](solution/notebook.ipynb) daripada `solution`;
ia mencari pembantu induk dan artifak secara nyata.

Semua suis awan rujukan ditetapkan secara lalai kepada `False`. Biarkan suis itu dinyahdayakan sehingga syarat
berikut dipenuhi. Jangan gunakan “Run all” selepas mendayakan operasi awan.

## 2. Berikan kebenaran untuk larian latihan kecil

Gunakan ruang kerja Azure ML sedia ada yang diluluskan secara nyata. Persetujui langganan,
kumpulan sumber, rantau, kebenaran yang diluluskan pentadbir, kuota CPU dan
belanjawan kewangan sebelum log masuk. Buku nota ini tidak pernah mencipta ruang kerja atau
menetapkan peranan. Minta pentadbir memberikan hanya operasi yang diperlukan untuk data ruang kerja/kerja,
pengiraan dan (jika perlu,) titik akhir, bukannya akses Owner seluruh langganan.

Selepas mendapat kebenaran, sahkan identiti menggunakan Azure CLI pada mesin anda dan pilih
langganan yang diluluskan. Rujukan ini menggunakan `AzureCliCredential` supaya ia
menggunakan log masuk yang disengajakan itu dan bukannya mencuba kelayakan yang tidak berkaitan. Tetapkan
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` dan
`AZUREML_TRAINING_SKU` dalam shell setempat anda. Pengecam ini ialah konfigurasi,
bukannya rahsia; jangan sekali-kali memasukkan token atau kelayakan ke dalam buku nota.

SKU ialah pilihan yang disengajakan selepas menyemak ketersediaan rantau, memori,
harga dan kuota. Saiz CPU seperti `Standard_DS3_v2` ialah contoh, bukannya
jaminan kapasiti atau harga tetap.

| Tetapan | Lalai kursus | Sebab |
| --- | --- | --- |
| Nod latihan | Minimum 0, maksimum 1 | Kurangkan skala pengiraan latihan yang melahu. |
| Penskalaan turun semasa melahu | 120 saat | Elakkan nod minimum yang sentiasa aktif. |
| Keserentakan percubaan | 1 | Hadkan latihan serentak. |
| Had masa AutoML / had masa percubaan | 20 / 5 minit | Hadkan carian; model yang berguna tidak dijamin. |
| Percubaan / lipatan pengesahan | 3 / 3 | Carian kecil dengan pengesahan silang hanya pada data latihan. |
| Ensemble / kerja kebolehjelasan | Dinyahdayakan pada mulanya | Elakkan kerja tambahan di luar had masa utama. |
| Instans pengiraan buku nota | Tidak diperlukan | Orkestrakan secara setempat dan bukannya menyewa VM lain. |
| Penggunaan dalam talian | Dimatikan | Inferens yang diperuntukkan boleh dikenakan caj walaupun melahu. |

Had masa bukan had kewangan: giliran baris gilir,/peruntukan, storan dan pembersihan boleh
memanjangkan masa berlalu. Rujukan ini turut membatalkan kerja latihan yang belum selesai
selepas tempoh pemantauan setempat selama 30 minit. Pantau Cost Management dan
kerja dalam Studio; memutuskan sambungan buku nota tidak **akan** membatalkan kerja jauh.

## 3. Bina, periksa dan jejak kerja

Pembantu ini membina kerja tanpa menghantarnya ke Azure. Mulakan dengan objek kecil:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Rujukan ini mendaftarkan folder yang disediakan sebagai MLTable berversi secara nyata,
kemudian membekalkan ID aset yang dipulangkan kepada fungsi ini. Ia menggunakan pengelasan,
`AUC_weighted` dan pengesahan silang tiga lipatan. AUC mengukur pemeringkatan merentas
ambang; ia bukan kebarangkalian individu yang ditentukur atau kelulusan klinikal.
Periksa juga ingatan semula khusus kelas, matriks kekeliruan dan batasan populasi.

Selepas kerja **Completed** induk, gunakan **Models + child jobs** Studio untuk memeriksa
percubaan yang dipilih. Catat nama kerja anak yang tepat dan metrik utama terhingga
antara 0 hingga 1. Jangan membuat pilihan dengan melihat keputusan ujian pegangan keluar. Rujukan ini
sengaja meminta anda menyemak anak kerja itu dan bukannya memperkenalkan
runtime AutoML/MLflow setempat yang kedua.

Dalam **Outputs + logs**, sahkan bahawa folder `outputs/mlflow-model` mengandungi
`MLmodel`, tandatangan model dan `conda.yaml`. Buku nota ini mendaftarkan
folder itu, bukannya fail pickle yang diteka, menggunakan nama dan versi model yang nyata.
Kemudian, buku nota memuat turun model berdaftar melalui API aset model dan menyemak
tandatangan ciri, lokasi fail kebergantungan dan cincangan fail tanpa
menyahsirikan model. Cara ini juga mengelakkan `jobs.download()`, yang secara dalaman memanggil
pengambilan kerja anak yang tidak disokong untuk sesetengah larian AutoML.
Ia menyemak bahawa kerja yang dipilih ialah anak kerja yang selesai dan disenaraikan di bawah induk ini.
Sesetengah anak AutoML boleh disenaraikan melalui SDK tetapi tidak boleh diperoleh menggunakan
`jobs.get(child_name)`. Rujukan ini menggunakan penyenaraian, bukan
pengambilan yang tidak disokong itu. Jika penyenaraian tidak menyertakan persekitaran, salin rujukan
berversi yang telah diselesaikan bagi kerja **Environment** yang dipilih daripada Studio ke dalam `REVIEWED_ENVIRONMENT_ID`.
Jangan gantikan dengan versi yang diteka atau `latest` label.

Rujukan ini mencari versi persekitaran yang tepat itu dalam daftarnya atau
ruang kerja semasa; ID yang berformat betul tetapi tidak wujud tidak mencukupi.
Ia merekodkan ID persekitaran yang telah diselesaikan dan asal usulnya bersama-sama data,
kerja induk, kerja anak dan ID model dalam `lineage.json`. Kekalkan takrif persekitaran,
kod latihan yang dijana dan fail kebergantungan model bersama bukti larian anda.
Dakwaan tidak dibuat bahawa rujukan persekitaran yang disemak secara manual itu
disimpulkan secara automatik daripada SDK.

Rujukan ini enggan menulis ganti `lineage.json`. Sebelum memulakan
larian lain, selesaikan dan sahkan pembersihan, kemudian simpan resit itu di bawah ID
larian tersebut dalam direktori bukti anda. Jangan sekali-kali mengalih keluar resit yang belum selesai hanya untuk memintas
semakan ini; inilah cara anda mencari sumber selepas sesi buku nota gagal.

AutoML memilih persekitaran latihan terurusnya; SDK yang dipinkan secara setempat tidak
meminkan runtime jauh itu. Jangan gantikannya dengan imej “latest” yang direka-reka.
Untuk kebolehulangan latihan semula yang ketat, semak kod latihan yang dieksport dan
persekitaran yang telah diselesaikan sebelum membina kerja perintah yang berasingan.

## 4. Inferens HTTPS terurus pilihan dan pembersihan

Rujukan ini memadankan model MLflow yang `python_function` berdaftar dengan
[penyesuai pemarkahan yang nyata](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) dan persekitaran latihan yang telah diselesaikan. Untuk contoh AutoML ini, gunakan
persekitaran terpilih Microsoft yang sepadan dan sahkan bahawa ia menyokong model yang dieksport serta pelayan
inferens. Jangan mereka-reka tag imej atau memasang pakej ke dalam binaan kontena
yang belum disemak.
Ini ialah laluan pemarkahan tersuai yang didokumenkan, bukan penjanaan persekitaran

automatik tanpa kod. Penyesuai memuatkan model yang disahkan sekali, membaca nama cirinya
daripada tandatangan model, mengesahkan permintaan dan memulangkan label kelas berangka.
Ia tidak memasang pakej. Membekalkan persekitaran latihan sahaja tidak
membuktikan bahawa kontena inferens yang dijana secara automatik akan bermula.
Semak

kuota titik akhir terurus [yang ditempah](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
bukan sekadar bilangan teras satu VM. Bagi SKU yang tertakluk pada simpanan instans 20%,
satu instans memerlukan kuota untuk dua selepas pembundaran ke atas. Oleh itu, DS3_v2
DS3_v2 memerlukan lapan teras keluarga yang tersedia dalam pengesahan, bukannya enam. Pilih
SKU yang diluluskan dan memenuhi kedua-dua keperluan memori runtime serta kuota sebenar;
jangan pintas semakan ini atau anggap bahawa instans yang lebih kecil pasti berfungsi.

Pembantu ini menyemak semula cincangan artifak yang dimuat turun sebelum penggunaan. Semak
tandatangan model sebelum menghantar JSON `input_data` yang disediakan. Skrip
pemarkahan yang dijana mempunyai `Inputs` sampul surat **kontrak** yang berbeza.

Dengan kuota penyajian yang diluluskan secara berasingan,/tetapkan `AZUREML_SERVING_SKU` dan
dayakan penggunaan. Titik akhir terurus menggunakan pengesahan Microsoft Entra,
(`aad_token`)satu instans dan HTTPS. Identiti yang memanggilnya juga memerlukan kebenaran pemarkahan titik akhir
yang sesuai. Jangan nyahdayakan pengesahan TLS atau mencetak token pembawa. Buku nota ini mengesahkan URI pemarkahan HTTPS, memanggil
penggunaan tertentu dan menyemak satu hasil 0 hingga
1 bagi setiap input. Ia tidak menjanjikan/label tertentu. Permintaan dengan lajur yang tiada mesti gagal pengesahan; Azure mungkin
memulangkan HTTP 400 atau
422 secara langsung, atau HTTP 424 dengan pengepala ralat model yang mengenal pasti/422. Kegagalan pengesahan identiti bukan ujian input cacat yang berjaya.
400/Apabila penggunaan gagal, pembantu cuba menyimpan log diagnostik secara setempat
sebelum pembersihan. Pastikan log ini sulit. Kegagalan permulaan kontena memerlukan
diagnosis runtime, bukan pengesahan yang lebih lemah atau anggapan bahawa kuota ialah puncanya.
Gunakan label pegangan keluar sekali untuk melaporkan ketepatan dan ingatan semula khusus kelas,

termasuk garis dasar kelas majoriti dan saiz ujian yang kecil. Pelarasan berulang
berdasarkan set ujian ini akan menjadikannya set pengesahan yang lain. Penjelasan model
pilihan memerlukan kerja tambahan dan menerangkan model terpasang, bukan sebab-akibat.
Jalankan pembersihan yang disahkan secara nyata dalam rujukan ini walaupun selepas kegagalan. Ia

memadamkan hanya titik akhir dan kluster latihan dengan nama unik
serta tag pemilikan untuk larian ini. Pemadaman titik akhir turut mengalih keluar penggunaannya. Sahkan pemadaman
dan periksa Studio untuk kerja yang sedang berjalan, nod dan sebarang instans pengiraan yang dibuat
secara berasingan. Aset model,
data,/blob yang dimuat naik, imej daftar dan log mungkin
kekal dan dikenakan caj. Mengarkibkan aset tidak memadamkan bait yang disimpannya.
Padamkan seluruh kumpulan sumber hanya melalui proses pembersihan sumber khusus yang
diluluskan secara berasingan—bukan melalui buku nota ini.

Pemadaman lembut ruang kerja [Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
boleh mengekalkan metadata dan menempah nama ruang kerja yang dipadamkan selama 14 hari. Mengalih keluar
kumpulan sumber tidak bermakna nama itu boleh digunakan semula serta-merta. Bagi ruang kerja sementara yang
dibenarkan secara berasingan, semak pemadaman kekal **sebelum** mengalih keluar
kumpulan sumbernya; jangan sekali-kali memadam secara kekal/ruang kerja kongsi sedia ada untuk memintas
konflik nama.

## Menggabungkan Semuanya

Kini anda mempunyai dua jenis bukti yang berbeza: skema setempat/semakan API dan,
hanya selepas pelaksanaan yang dibenarkan, hasil perkhidmatan langsung. Rekodkannya secara berasingan.
Simpan cincangan sumber, cincangan pecahan terbitan, aset tepat/persekitaran/ID kerja,
metrik, tandatangan model, bentuk respons dan bukti pembersihan bersama-sama.

Pada 11 Disember 2026, semakan Azure ML klasik yang terasing telah menyelesaikan pendaftaran data,
ketiga-tiga percubaan AutoML yang terhad, pendaftaran model dan pengesahan lima
fail model yang dimuat turun. Penyesuai pemarkahan eksplisit itu digunakan pada tika DS2_v2
dengan persekitaran pilihan Microsoft yang telah dikenal pasti dan memulangkan 60
ramalan berangka melalui titik akhir HTTPS yang disahkan.

Ketepatan pada set pegangan ialah **70%**, berbanding **68.3%** garis dasar kelas majoriti sebanyak
Kadar ingatan kelas kematian hanya **36.8%**; manakala kadar ingatan kelas bukan kematian ialah
**85.4%**. AUC pengesahan silang latihan sebanyak **0.7738** ialah metrik yang berbeza
pada baris yang berbeza. Keputusan daripada kohort kecil ini bukan pengesahan klinikal.

Semakan permintaan cacat yang pertama mendedahkan kegagalan penguraian ralat SDK kerana
penyesuai memulangkan rentetan ralat dan bukannya objek yang mempunyai kod dan
mesej. Selepas pembetulan itu, susulan langsung yang terhad mengesahkan kedua-dua
seruan SDK dan HTTPS terus yang disahkan. Kedua-duanya memulangkan 60 ramalan yang sama
untuk input yang sah. Permintaan lajur yang tiada dan integer terlalu besar masing-masing memulangkan
HTTP 424 dengan status model 400 serta ralat berstruktur `InvalidRequest` ini. Di sini,
424 menunjukkan bahawa model menolak input; ini ialah semakan penolakan yang dijangka,
bukan ramalan yang berjaya atau kegagalan pengesahan.

Susulan itu menggunakan semula model yang telah disahkan dan persekitaran tepat yang telah dibina tanpa
latihan semula, dan cincangan sumber pemarkahannya sepadan dengan penyesuai yang diterbitkan. Titik
akhir dan ruang kerja khusus telah dialih keluar, dengan ketiadaan kumpulan sumber
disahkan secara bebas. Kegagalan permulaan kontena dan kuota penyajian yang terdahulu
kekal sebagai kegagalan sejarah sebenar, bukannya ujian negatif yang dijangka.

Panduan langkah demi langkah berasingan menggunakan pelayar penuh kemudiannya mencipta aset latihan
berversi, menyelesaikan kerja terhad yang dihantar melalui Studio dan memeriksa metriknya,
matriks kekeliruan, lima fail MLflow dan metadata masa jalan. Model pemenangnya,
VotingEnsemble, didaftarkan melalui Studio. AUC pengesahan silangnya ialah
**0.7644**; jangan kelirukan larian itu dengan model yang dilatih melalui SDK dan dinilai di atas.
Lihat [panduan langkah demi langkah pelajaran 18](../18-Low-Code/README.md#putting-it-together)
untuk konfigurasi UI dan tafsirannya.

Wizard titik akhir lanjutan memaparkan pengesahan Entra dan pemarkahan tersuai,
tetapi pemilih persekitaran pilihan susunannya tidak menyenaraikan versi model yang telah dikenal pasti.
Halaman pendaftaran berversi masih boleh diakses. Sandaran SDK yang diluluskan
menggunakan persekitaran tepat itu dan penyesuai yang tidak berubah bersama model
yang didaftarkan melalui Studio. Seruan SDK dan HTTPS yang disahkan sekali lagi memulangkan
60 ramalan yang sepadan, dan kedua-dua kes input cacat memulangkan HTTP 424 dengan
status model 400 dan `InvalidRequest`.

Bagi model yang dilatih melalui Studio ini, ketepatan pada set pegangan ialah **71.67%** berbanding
garis dasar yang sama, iaitu **68.33%** Kadar ingatan kelas kematian ialah **26.32%** dan kadar ingatan kelas bukan kematian
ialah **92.68%**. Ketepatan yang lebih tinggi tidak bermakna pengecaman kelas
kematian lebih baik. Keputusan ini adalah daripada larian VotingEnsemble yang berasingan,
bukan RandomForest yang dilatih melalui SDK sebelum ini. Tiada AUC set pegangan dikira daripada
label kelas yang dikumpulkan.

Tab asli Studio **Test** muncul sebaik sahaja penggunaan selesai. Permintaannya
yang dicetuskan pengguna dengan satu baris memaparkan **Failed to test model: Network Error**,
walaupun permintaan yang sama itu berjaya melalui HTTPS yang disahkan. Oleh itu, inferens
pelayar belum disahkan; kejayaan perkhidmatan tidak memadamkan kegagalan UI itu.
Jangan bertukar masa jalan secara senyap, melumpuhkan pengesahan atau melemahkan
perlindungan pelayar. Simpan bukti pembersihan berskop bagi setiap larian; bil awan akhir
belum disahkan.

## Masa untuk Berlatih

Lengkapkan [tugasan](assignment.md)itu. Tanpa akses Azure, serahkan
semakan setempat dan spesifikasi kerja yang telah disemak, dengan jelas menandakan langkah langsung sebagai tersekat.
Itu bukti yang berguna, bukannya dakwaan bahawa model telah digunakan.

Bandingkan penerangan anda tentang pengelasan dan penilaian dengan pelajaran pengelasan Microsoft
[ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Bahan ML klasik tambahan ini tidak menggantikan platform Azure ML.

Jika anda kemudian mahu membina aplikasi AI generatif,
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
Microsoft ialah laluan pembelajaran pilihan yang berasingan. Model dan aliran kerja aplikasinya
bukan pengganti eksperimen Azure ML SDK v2 klasik dalam pelajaran ini.

## Panduan Penyelesaian

Buku nota [rujukan](solution/notebook.ipynb) mengasingkan penyediaan, latihan,
pemilihan,/pendaftaran, penggunaan dan pembersihan. Baca sel penjelasan
sebelum mengaktifkan setiap peringkat. Pembantu ini dikongsi dengan buku nota berpandu, jadi
skema muatan dan tetapan kerja selamat kedua-duanya tidak boleh berubah secara berasingan.

Hasil setempat yang dijangka ialah 239/baris latihan dan 60/baris ujian, tanpa lajur/susulan sasaran
dalam permintaan, serta ujian luar talian yang lulus. Pemenang langsung, metrik dan label ramalan
bergantung pada larian; kegagalan dan kuota yang tidak tersedia mesti dilaporkan.

## Semakan Pengetahuan

1. Mengapakah mengecualikan `time` mengurangkan kebocoran pada masa ramalan tanpa membuktikan kesahan klinikal?
2. Kos apakah yang boleh kekal selepas kluster latihan minimum sifar menjadi melahu?

## Rumusan Bab

Anda menghubungkan kontrak data dengan aliran kerja AutoML berversi yang terhad dan mempelajari
di mana bukti setempat berakhir. Seterusnya, pelajaran 20 meneroka cara mempersoalkan bukti
dalam aplikasi dunia sebenar.

[Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Sumber dan semakan versi

Disemak pada 11 Disember 2026:

- [Sejarah keluaran Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) dan [Sejarah keluaran Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): pin klien stabil semasa yang dinyatakan di atas; entri yang belum dikeluarkan bukan sasaran pemasangan.
- [Keluaran PyYAML](https://github.com/yaml/pyyaml/releases): penghurai yang dipinkan membaca metadata model yang dieksport dengan `safe_load`; profil ini bukan fail kunci transitif penuh.
- [Konfigurasikan AutoML dengan SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, pengelasan dan had.
- [Contoh AutoML jadual rasmi](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): kerja anak dan artifak yang dijana; set datanya berbeza daripada set data kami.
- [Panduan titik akhir terurus MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): model berdaftar, pemarkahan tanpa kod dan pemarkahan tersuai eksplisit, serta `input_data`.
- [Pengesahan titik akhir](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) dan [keizinan ruang kerja](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Notis sokongan SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): sokongan berakhir pada 30 Jun 2026; ini tidak bermaksud setiap kerja v1 sedia ada telah berhenti berjalan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->