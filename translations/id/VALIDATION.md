# Memvalidasi kursus bahasa Inggris

Kursus ini mencakup contoh referensi yang dapat dijalankan, latihan siswa yang sengaja tidak lengkap
dan aktivitas yang memerlukan browser, spreadsheet, R, atau akun Azure.
Semua ini memerlukan pemeriksaan berbeda. Import Python atau build JavaScript yang berhasil tidak
membuktikan bahwa setiap pelajaran berfungsi.

Ikuti [INSTALLATION.md](INSTALLATION.md) terlebih dahulu. Gunakan lingkungan Python terisolasi
dan profil dependensi yang disertakan dalam repositori. Profil lokal terpisah dari profil
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Jalur cloud tetap berupa pembelajaran mesin tabular klasik di Azure ML Studio
dan SDK v2, bukan migrasi ke platform AI lain.

## Cakupan khusus bahasa Inggris

`scripts/english-manifest.json` mengidentifikasi pelajaran bahasa Inggris dan sumber
pengiriman. `scripts/python-assets.json` mengklasifikasikan notebook berdasarkan peran dan persyaratan
eksekusinya. Sertakan katalog kuis bahasa Inggris yang ditulis langsung di bawah
`quiz-app/src/assets/translations/en`; kecualikan setiap katalog non-Inggris,
root/pohon terjemahan bertingkat, dan `translated_images`.
Direktori yang dihasilkan `artifacts` dikecualikan agar keluaran validasi lokal
tidak dihitung sebagai sumber kurikulum.

Jangan isi TODO siswa hanya untuk mendapatkan proses yang lolos. Jangan perbaiki
formulir HTML yang sengaja cacat dalam tugas persiapan seolah-olah itu
solusi referensi. Jangan ubah bagian terjemahan yang dihasilkan dalam file root.
Saat menambahkan aset bahasa Inggris, perbarui inventaris dan pemeriksaan penerimaannya.

## Contoh Python lokal

Dari root repositori:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Tes contoh menjalankan skrip dari root repositori, direktori masing-masing,
dan direktori lain yang tidak terkait; tes ini memeriksa hasil bermakna dan enam file PNG
aktual. Tes juga mencakup keluaran Windows yang dialihkan dan alur kerja burung dalam
mode interaktif/noninteraktif. File yang dihasilkan tetap berada di direktori sementara.

Profil yang dipatok di-resolve pada Windows/Python 3.13; dependensi khusus Windows
ditandai sebagaimana mestinya. CI menginstalnya ke lingkungan Linux dan Windows yang baru
untuk baseline pengajaran CPython 3.13.5 yang tepat dan rilis pemeliharaan 3.12/dan 3.13
yang berlaku. Baseline lama bukan rekomendasi pembaruan keamanan; lihat
[INSTALLATION.md](INSTALLATION.md). Catat versi interpreter aktual dan
hasil setiap tugas, alih-alih menyimpulkan kompatibilitas dari eksekusi lokal yang berbeda.
`requirements.in` mendokumentasikan rentang dependensi langsung; pemelihara sebaiknya me-resolve
dan menguji perubahan dengan saksama, bukan melepas pin seluruh lingkungan untuk memperbaiki
satu paket. Profil pengajaran ini mematok pandas 2.3. Tugas kompatibilitas Linux terpisah/CPython 3.13.5
meningkatkan hanya pandas ke rilis 3.x saat ini dan menjalankan
pemeriksaan yang sama tanpa mengubah lockfile pengajaran. Laporkan versi
pandas aktual dan hasil tugas tersebut secara terpisah.

## Notebook dengan kernel baru

Pertama, validasi struktur dan laporkan peran setiap aset:

```console
python scripts/validate_notebooks.py
```

Jalankan notebook referensi Python lokal yang telah ditinjau:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Gunakan `--only <path-fragment>` untuk menjalankan ulang secara terfokus. Runner menggunakan kernel
interpreter ini, bukan kernel Jupyter sembarang yang dipasang pengguna. Runner menyalin aset pendukung
ke direktori sementara, menjalankan dari lokasi yang dinyatakan setiap notebook,
membatasi waktu eksekusi sel, serta menulis notebook yang telah dieksekusi dan `notebook-results.json`
di luar checkout. Runner tidak pernah menulis keluaran eksekusi ke sumber pelajaran.

Kesalahan tak terduga menyebabkan proses gagal. Pengecualian pengajaran yang disengaja pada pelajaran persiapan data
diidentifikasi berdasarkan sel dan jenis pengecualian; ini bukan izin
untuk membolehkan semua kesalahan. Sel shell instalasi/ditolak di jalur eksekusi lokal. Pasang dependensi sebelum menjalankan
analisis.

Laporkan **lulus**, **gagal**, **terblokir**, **latihan yang disengaja**, atau
**lulus secara struktural** dengan akurat. Lulus secara struktural bukan bukti eksekusi.
Entri notebook cloud dan R tetap terblokir di runner Python sampai
gerbang terpisahnya dilaksanakan. `--require-all` mengembalikan kegagalan jika entri referensi
masih terblokir; perintah lokal yang biasa memang hanya menguji cakupan lokal yang
dinyatakannya.

## Bagan, R, basis data, dan tugas

Setelah menjalankan notebook plotting, periksa bagannya selain status keluarnya:
satuan, label, agregasi, legenda, peringatan kelompok jarang, dan kesimpulan harus
sesuai dengan data. Gambar yang tidak kosong saja tidak membuktikan bahwa bagan benar.

Ikuti [panduan R bahasa Inggris](3-Data-Visualization/R/README.md) dalam lingkungan R
sesungguhnya. Hasil Python dan gambar historis tidak memvalidasi kode R. Jalankan
contoh tanpa instalasi dengan `Rscript --vanilla`, lalu periksa plot yang dihasilkan.

Validasi contoh SQL terhadap fixture lokal baru dan basis data bandara yang disediakan,
termasuk jumlah join yang diharapkan. Latihan spreadsheet memerlukan aplikasi spreadsheet sungguhan
atau mesin kalkulasi yang kompatibel; integritas ZIP tidak
membuktikan rumus atau bagan benar. Jangan aktifkan makro workbook hanya
untuk memeriksa pelajaran rumus. Ikuti rubrik setiap tugas untuk analisis terbuka
alih-alih mensyaratkan kesimpulan peserta yang identik.

### Penghitungan ulang dan perenderan spreadsheet

Gerbang spreadsheet yang dapat diulang mensyaratkan LibreOffice Calc dan alat
Poppler (`pdftotext` serta `pdftoppm`). Gerbang ini menggunakan salinan sekali pakai dari
workbook keuangan pelajaran 6 dan workbook komunikasi pelajaran 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Runner menghapus jawaban rumus yang di-cache, meminta Calc menghitung ulang, dan memeriksa
perhitungan laba kotor dan rata-rata. Runner mengubah nilai input dalam salinan terpisah
untuk memverifikasi bahwa rumus dan seri bagan diperbarui. Runner juga merender
bagan komunikasi ke PDF dan PNG serta memeriksa label bagan yang diharapkan.
Laporan dan workbook sekali pakai disimpan di bawah
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; hash workbook sumber
harus tetap tidak berubah.

Mesin yang tidak tersedia mengembalikan kode keluar 2 dan berstatus **terblokir**, bukan lulus. Kelulusan Calc tanpa antarmuka
membuktikan kalkulasi dan perenderan yang kompatibel, bukan perilaku UI Microsoft
Excel. Catat penelusuran Excel terpisah untuk memasukkan rumus,
mengubah data bagan, dan mengamati nilai serta label yang dihasilkan.

### Cosmos DB untuk NoSQL

Profil Cosmos opsional terpisah dari lingkungan Python lokal:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Tes unit tersebut memeriksa fixture, pembatasan endpoint, kepemilikan pembersihan, dan
penanganan kesalahan tanpa terhubung ke layanan. Tes tersebut tidak membuktikan bahwa
Emulator atau akun Azure berfungsi.

Untuk Emulator lokal yang sudah ada, atur `COSMOS_KEY` secara privat dan percayai
sertifikatnya melalui `COSMOS_CA_BUNDLE` bila diperlukan. Jangan nonaktifkan verifikasi TLS
. Endpoint default adalah `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Pengujian Azure langsung juga memerlukan akun khusus yang secara eksplisit diotorisasi,
`dsbeg-validate-*` database `dsbeg-validation-*` , dan `Persons` serta
`Tweets` kontainer dengan kunci partisi `/id`. Sediakan semua itu melalui API manajemen,
gunakan izin bidang data dengan cakupan minimum, dan atur `COSMOS_ENDPOINT`
secara privat ke endpoint HTTPS akun tersebut. Ganti placeholder di bawah
dengan langganan pengujian dan database yang telah diverifikasi:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Runner memeriksa enam orang, empat orang berusia di bawah 40 tahun, sepuluh tweet, dan enam
kecocokan Microsoft yang peka huruf besar-kecil. Runner mensyaratkan HTTP 409 untuk item duplikat
dan HTTP 400 untuk kueri yang formatnya salah, serta memverifikasi bahwa file fixture
tidak berubah. Laporan tidak menyertakan kredensial dan teks kesalahan mentah penyedia.

Helper cloud tidak menyediakan atau menghapus akun yang telah disiapkan/dan database:
pemilik grup sumber daya yang berwenang harus menghapus sumber daya pengujian tersebut dan memverifikasi
pembersihan, bahkan jika terjadi kegagalan. Jalur Emulator lokal hanya menghapus
database sementaranya sendiri. Dependensi atau flag ikut serta yang tidak tersedia berstatus **terblokir**, bukan
lulus. Bukti SDK NoSQL langsung bukan bukti UI Emulator.

## Kuis, situs web, dan PDF bahasa Inggris

Pasang dependensi root dan kuis dari masing-masing lockfile:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Gunakan perintah validasi bahasa Inggris yang tercantum di root `package.json` untuk
katalog, tautan lokal, dan pemeriksaan browser. Jalankan lint pelajaran 13/build dan pemeriksaan perilaku graf
di direktori starter/solusinya. Starter tanpa sisi
sebelum latihannya diselesaikan memang disengaja; solusi referensi yang menetapkan
sisi ke karakter yang salah tidak.

Untuk perubahan Markdown, jalankan:

```console
npm run test:markdown
npm run validate:markdown
```

Pemeriksaan kualitas menggunakan inventaris bahasa Inggris dan juga menyertakan root
`AGENTS.md`. Pemeriksaan ini memeriksa struktur heading, pagar kode berlabel dan tertutup,
kolom tabel, spasi yang diperlukan agar blok mudah dibaca, tautan kosong dan target
lokal/serta anchor. Blok terjemahan yang dihasilkan dikecualikan tanpa menggeser
nomor baris sumber yang dilaporkan. Peninjauan manusia tetap diperlukan untuk
makna penjelasan, deskripsi bagan yang aksesibel, atau
klaim ilmiah; linter tidak dapat memastikan keakuratan faktual.

Rangkaian tes Python pengantar juga mengeksekusi tiga contoh yang telah ditinjau
di `study_guide.md` secara terpisah dan memeriksa kalkulasi serta perilaku masukan kosong
. Rangkaian ini tidak mengeksekusi perintah shell sembarang yang disalin dari Markdown.

Penerimaan browser mencakup kuis bahasa Inggris pertama dan terakhir, ID tidak valid,
penilaian/penyelesaian, muat ulang langsung, dan basis deployment yang didokumentasikan. Pemeriksaan situs web
mencakup navigasi dan gambar lokal representatif. Pertahankan perilaku non-Inggris
tanpa mengedit konten yang dihasilkan.

Penerimaan PDF harus memeriksa seluruh 20 bab, teks dan
gambar representatif, serta tujuan tautan, bukan hanya sebuah `%PDF-` signature. Tautan dalam PDF yang didistribusikan
tidak boleh mengungkapkan jalur checkout lokal pengembang. PDF yang dihasilkan dan build
pengujian terisolasi bukan perubahan sumber; jangan commit. File terlacak yang ada
`quiz-app/dist` merupakan pengecualian yang disengaja: buat ulang dari sumber final
dengan `npm --prefix quiz-app run build`, jangan pernah menyalin bundle dari branch lain.

## Gerbang langsung Azure Machine Learning

Jalankan [tes offline pelajaran 19](5-Data-Science-In-Cloud/19-Azure/README.md)
sebelum meminta tugas cloud. Tes tersebut membuat entitas SDK sungguhan tanpa akses jaringan
dan memvalidasi skema sumber, pemisahan deterministik, dan payload penskoran.
Tes tersebut **tidak** membuktikan izin Azure, pelatihan, pendaftaran model, atau inferensi.

Untuk penerimaan langsung, pilih secara eksplisit langganan, workspace/grup
sumber daya dan wilayah, lalu verifikasi izin, kuota, ketersediaan SKU, dan anggaran.
Gunakan eksekusi pengujian bertag yang unik; node pelatihan minimum nol, maksimum satu; uji AutoML
dan runtime yang dibatasi; inferensi HTTPS terautentikasi berumur pendek bila opsional.
Jangan pernah menggunakan ulang endpoint orang lain atau melemahkan kebijakan organisasi agar
tes lolos.

Catat hash sumber dan turunan, data/model/versi lingkungan, ID tugas induk/dan anak
, metrik evaluasi terbatas, bentuk respons penskoran, dan perilaku input cacat yang diharapkan
. Prediksi bukan label terjamin atau saran klinis. Uji
alur Studio saat ini secara terpisah dari orkestrasi SDK.

Adapter penskoran pelajaran berjalan dalam lingkungan jarak jauh berversi yang telah ditinjau,
bukan lingkungan SDK lokal. Verifikasi prediksi valid dan permintaan cacat
terhadap adapter yang benar-benar diterapkan. Penolakan yang diharapkan adalah HTTP 400/422,
atau HTTP 424 dengan header kesalahan model yang menunjukkan 400/422. Kegagalan autentikasi,
pengecualian parsing SDK, atau HTTP 404 setelah pembongkaran bukan bukti bahwa
kontrak input berfungsi. Ambil respons sebelum pembersihan, dan catat
hash sumber penskoran yang tepat agar perbaikan lokal di kemudian hari tidak disalahartikan sebagai kelulusan langsung.

Batalkan tugas yang belum selesai, hapus hanya sumber daya pengujian yang diotorisasi,
dan verifikasi pembersihan. Penyimpanan, gambar, dan log dapat terus menimbulkan biaya setelah komputasi
berhenti. Hapus seluruh grup sumber daya hanya jika memang secara eksplisit dikhususkan untuk
eksekusi ini dan penghapusannya disetujui. Target pengeluaran bukan batas tagihan Azure
yang diberlakukan.

## Otomatisasi pull request

Alur kerja kurikulum bahasa Inggris berjalan untuk perubahan pada pelajaran bahasa Inggris, data pendukung,
contoh, kode pengiriman, dan pemeriksaannya sendiri. Jalur khusus terjemahan
dikecualikan, dengan katalog kuis bahasa Inggris yang ditulis langsung disertakan secara eksplisit.

Alur kerja memeriksa Markdown dan tautan lokal, kuis, perilaku browser, interaksi graf,
pengiriman PDF, contoh Python, dan notebook dengan kernel baru. Pekerjaan terpisah
menguji kontrak R dan Azure SDK offline. Pekerjaan SDK memasang dan
memeriksa profil ML dan Cosmos yang terpisah serta menjalankan fixture Cosmos dan
tes isolasi tanpa autentikasi. Satu pekerjaan Linux terkunci/Python 3.13
memasang mesin spreadsheet sungguhan dan menyimpan bukti penghitungan ulang serta
perenderannya, termasuk laporan dari eksekusi yang gagal.

Tes kontrak alur kerja dan actionlint yang dipatok checksum memeriksa otomatisasi
itu sendiri. Actions menggunakan revisi yang tak berubah, checkout tidak menyimpan kredensial,
dan izin PR hanya-baca. Eksekusi PR biasa tidak menerima kredensial Azure
atau membuat sumber daya cloud berbayar. Azure langsung dan penelusuran portal terautentikasi
tetap menjadi gerbang penerimaan yang diotorisasi secara terpisah.

## Bukti penyelesaian

Catat versi interpreter/Node/R/browser/dan SDK, perintah persis, hasil, asersi bermakna
serta penghambat yang masih ada dalam pull request atau laporan validasi.
Jangan commit kredensial, URL paket privat, konfigurasi khusus langganan,
gangguan notebook hasil eksekusi, atau dataset yang dihasilkan/dan model.

Semua 20 pelajaran harus memiliki hasil praktik yang ditinjau dan status validasi yang eksplisit
. Pemeriksaan R, spreadsheet, Studio, atau cloud langsung yang tidak tersedia tetap menjadi penghambat yang terlihat
bagi klaim bahwa seluruh kursus “berfungsi sepenuhnya”, meskipun CI lokal lolos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->