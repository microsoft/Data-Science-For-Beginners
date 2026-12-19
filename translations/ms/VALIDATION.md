# Mengesahkan kursus Bahasa Inggeris

Kursus ini merangkumi contoh rujukan yang boleh dijalankan, latihan pelajar yang
sengaja tidak lengkap, serta aktiviti yang memerlukan pelayar, hamparan elektronik, akaun R atau Azure.
Semua ini memerlukan pemeriksaan yang berbeza. Import Python atau binaan JavaScript yang berjaya tidak
membuktikan bahawa setiap pelajaran berfungsi.

Ikuti [INSTALLATION.md](INSTALLATION.md) terlebih dahulu. Gunakan persekitaran Python terpencil
dan profil kebergantungan yang disertakan dalam repositori. Profil setempat berasingan daripada profil
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Trek awan kekal sebagai pembelajaran mesin tabular klasik dalam Azure ML Studio
dan SDK v2, bukannya migrasi ke platform AI yang lain.

## Skop Bahasa Inggeris sahaja

`scripts/english-manifest.json` mengenal pasti pelajaran dan sumber penyampaian dalam Bahasa Inggeris
. `scripts/python-assets.json` mengelaskan buku nota mengikut peranan dan keperluan
pelaksanaan. Sertakan katalog kuiz Bahasa Inggeris yang dikarang di bawah
`quiz-app/src/assets/translations/en`; kecualikan setiap katalog bukan Bahasa Inggeris,
direktori root/pokok terjemahan bersarang dan `translated_images`.
direktori yang dijana `artifacts` dikecualikan supaya output pengesahan setempat
tidak dikira sebagai sumber kurikulum.

Jangan isi TODO pelajar semata-mata untuk mendapatkan pelaksanaan yang lulus. Jangan baiki
borang HTML yang sengaja cacat dalam tugasan persediaan seolah-olah ia
penyelesaian rujukan. Jangan ubah bahagian terjemahan yang dijana dalam fail root.
Apabila menambah aset Bahasa Inggeris, kemas kini inventori dan pemeriksaan penerimaannya.

## Contoh Python setempat

Dari root repositori:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Ujian contoh melancarkan skrip dari root repositori, direktori skrip itu sendiri
dan direktori yang tidak berkaitan; ujian menyemak hasil yang bermakna dan enam fail PNG
sebenar. Ujian turut merangkumi output Windows yang diubah hala dan
mod interaktif/serta bukan interaktif. Fail yang dijana kekal dalam direktori sementara.

Profil yang dikunci telah diselesaikan pada Windows/Python 3.13; kebergantungan khusus Windows
ditandakan sewajarnya. CI memasangnya dalam persekitaran Linux dan Windows yang baharu
untuk garis dasar pengajaran tepat CPython 3.13.5 serta keluaran penyelenggaraan/3.13 semasa
. Garis dasar yang lebih lama bukan saranan kemas kini keselamatan; lihat
[INSTALLATION.md](INSTALLATION.md). Catat versi penterjemah sebenar dan
hasil setiap kerja dan bukannya membuat kesimpulan tentang keserasian berdasarkan pelaksanaan setempat yang berbeza.
`requirements.in` mendokumenkan julat kebergantungan langsung; penyelenggara harus menyelesaikan
dan menguji perubahan dengan teliti dan bukannya membuka kunci seluruh persekitaran untuk membaiki
satu pakej. Profil pengajaran ini mengunci pandas 2.3. Kerja keserasian Linux/CPython 3.13.5
yang berasingan hanya menaik taraf pandas kepada keluaran 3.x semasa dan menjalankan
pemeriksaan yang sama tanpa mengubah fail kunci pengajaran. Laporkan versi pandas sebenar
dan hasil kerja itu secara berasingan.

## Buku nota kernel baharu

Mula-mula sahkan struktur dan laporkan peranan setiap aset:

```console
python scripts/validate_notebooks.py
```

Jalankan buku nota rujukan Python setempat yang telah disemak:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Gunakan `--only <path-fragment>` untuk pelaksanaan semula yang khusus. Pelaksana menggunakan kernel
penterjemah ini, bukan kernel Jupyter sewenang-wenangnya yang dipasang pengguna. Pelaksana menyalin aset sokongan
ke direktori sementara, berjalan dari lokasi yang diisytiharkan oleh setiap buku nota,
mengehadkan masa pelaksanaan sel, dan menulis buku nota yang telah dilaksanakan serta `notebook-results.json`
di luar salinan kerja. Ia tidak sekali-kali menulis output pelaksanaan ke dalam sumber pelajaran.

Ralat yang tidak dijangka menyebabkan pelaksanaan gagal. Pengecualian pengajaran yang disengajakan dalam pelajaran penyediaan data
dikenal pasti mengikut sel dan jenis pengecualian; ini bukan kebenaran
untuk membenarkan semua ralat. Sel/shell pemasangan ditolak dalam laluan pelaksanaan setempat.
Pasang kebergantungan sebelum menjalankan analisis.

Laporkan **lulus**, **gagal**, **disekat**, **latihan yang disengajakan**, atau
**lulus dari segi struktur** dengan tepat. Lulus dari segi struktur bukan bukti pelaksanaan.
Entri buku nota awan dan R kekal disekat dalam pelaksana Python sehingga gerbang berasingan
dilaksanakan. `--require-all` memulangkan kegagalan jika entri rujukan
masih disekat; perintah setempat yang lazim sengaja menguji skop setempat yang
diisytiharkan.

## Carta, R, pangkalan data dan tugasan

Selepas menjalankan buku nota plot, periksa carta selain status keluarnya:
unit, label, pengagregatan, petunjuk, amaran kumpulan yang jarang dan kesimpulan mestilah
sepadan dengan data. Imej yang tidak kosong sahaja tidak membuktikan carta itu betul.

Ikuti [panduan R Bahasa Inggeris](3-Data-Visualization/R/README.md) dalam persekitaran R
sebenar. Hasil Python dan imej sejarah tidak mengesahkan kod R. Jalankan
contoh tanpa pemasangan dengan `Rscript --vanilla`, kemudian periksa plot yang dijana.

Sahkan contoh SQL terhadap kelengkapan setempat baharu dan pangkalan data lapangan terbang yang dibekalkan,
termasuk bilangan gabungan yang dijangka. Latihan hamparan memerlukan aplikasi hamparan sebenar
atau enjin pengiraan yang serasi; integriti ZIP tidak
membuktikan formula atau carta yang betul. Jangan dayakan makro buku kerja semata-mata
untuk memeriksa pelajaran formula. Ikuti rubrik setiap tugasan untuk analisis terbuka
dan bukannya mewajibkan kesimpulan pelajar yang serupa.

### Pengiraan semula dan pemaparan hamparan

Gerbang hamparan yang boleh diulang memerlukan LibreOffice Calc dan alat
Poppler (`pdftotext` serta `pdftoppm`). Ia menggunakan salinan sementara bagi buku kerja kewangan pelajaran 6
dan buku kerja komunikasi pelajaran 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Pelaksana membuang jawapan formula yang dicache, meminta Calc membuat pengiraan semula, dan menyemak
pengiraan untung kasar dan purata. Ia mengubah nilai input dalam salinan berasingan
untuk mengesahkan bahawa formula dan siri carta dikemas kini. Ia turut memaparkan carta
komunikasi kepada PDF dan PNG serta menyemak label carta yang dijangka.
Laporan dan buku kerja sementara disimpan di bawah
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; cincangan buku kerja sumber
mesti kekal tidak berubah.

Enjin yang tiada memulangkan kod keluar 2 dan berstatus **disekat**, bukannya lulus. Lulus Calc tanpa kepala
mengesahkan pengiraan dan pemaparan yang serasi, bukan tingkah laku UI Microsoft
Excel. Rekodkan langkah panduan Excel yang berasingan untuk memasukkan formula,
mengubah data carta dan memerhatikan nilai serta label yang terhasil.

### Cosmos DB untuk NoSQL

Profil Cosmos pilihan berasingan daripada persekitaran Python setempat:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Ujian unit tersebut menyemak kelengkapan, sekatan titik akhir, pemilikan pembersihan dan
pengendalian ralat tanpa menyambung kepada perkhidmatan. Ujian itu tidak membuktikan bahawa
Emulator atau akaun Azure berfungsi.

Untuk Emulator setempat yang sedia ada, tetapkan `COSMOS_KEY` secara peribadi dan percayai
sijilnya melalui `COSMOS_CA_BUNDLE` apabila perlu. Jangan lumpuhkan pengesahan TLS
. Titik akhir lalai ialah `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Ujian Azure langsung turut memerlukan akaun khusus yang dibenarkan secara jelas,
`dsbeg-validate-*` pangkalan data `dsbeg-validation-*` dan `Persons` serta
`Tweets` bekas dengan kunci sekatan `/id`. Sediakan semua itu melalui API
pengurusan, gunakan kebenaran satah data minimum yang terhad, dan tetapkan `COSMOS_ENDPOINT`
secara peribadi kepada titik akhir HTTPS akaun tersebut. Gantikan ruang letak di bawah
dengan langganan ujian dan pangkalan data yang telah disahkan:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Pelaksana menyemak enam orang, empat orang berumur di bawah 40 tahun, sepuluh ciapan dan enam padanan Microsoft
peka huruf besar-kecil. Pelaksana memerlukan HTTP 409 untuk item pendua
dan HTTP 400 untuk pertanyaan yang cacat, serta mengesahkan bahawa fail kelengkapan
tidak berubah. Laporan tidak mengandungi kelayakan dan teks ralat mentah penyedia.

Pembantu awan tidak menyediakan atau memadam akaun/pangkalan data yang disediakan:
pemilik kumpulan sumber yang dibenarkan mesti mengalih keluar sumber ujian tersebut dan mengesahkan
pembersihan, walaupun selepas kegagalan. Laluan Emulator setempat hanya mengalih keluar pangkalan data sementara
miliknya sendiri. Kebergantungan atau bendera ikut serta yang tiada berstatus **disekat**, bukannya
lulus. Bukti SDK NoSQL langsung bukan bukti UI Emulator.

## Kuiz Bahasa Inggeris, laman web dan PDF

Pasang kebergantungan root dan kuiz daripada fail kunci masing-masing:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Gunakan perintah pengesahan Bahasa Inggeris yang disenaraikan dalam root `package.json` untuk
pemeriksaan katalog, pautan setempat dan pelayar. Jalankan lint pelajaran 13/serta pemeriksaan binaan dan tingkah laku graf
dalam direktori penyelesaian pemulanya. Pemula tanpa sisi/sebelum latihannya diselesaikan adalah disengajakan; penyelesaian rujukan yang memberikan
sisi kepada aksara yang salah bukanlah disengajakan.
Untuk perubahan Markdown, jalankan:

Untuk perubahan Markdown, jalankan:

```console
npm run test:markdown
npm run validate:markdown
```

Pemeriksaan kualiti menggunakan inventori Bahasa Inggeris dan turut menyertakan root
`AGENTS.md`. Pemeriksaan ini menyemak struktur tajuk, pagar kod berlabel dan tertutup,
lajur jadual, jarak yang diperlukan untuk blok yang mudah dibaca, pautan kosong dan sasaran
setempat/serta sauh. Blok terjemahan yang dijana dikecualikan tanpa mengalihkan
nombor baris sumber yang dilaporkan. Semakan manusia masih diperlukan untuk menilai
makna penerangan, keterangan carta yang boleh diakses atau tuntutan saintifik;
pemeriksa kod tidak dapat menentukan ketepatan fakta.

Suite ujian Python pengenalan turut melaksanakan tiga contoh yang telah disemak
secara `study_guide.md` berasingan dan menyemak pengiraannya serta tingkah laku input kosong
. Suite ini tidak melaksanakan arahan shell sewenang-wenangnya yang disalin daripada Markdown.

Penerimaan pelayar merangkumi kuiz Bahasa Inggeris pertama dan terakhir, ID tidak sah,
pemarkahan/penyelesaian, muat semula terus dan asas penggunaan yang didokumenkan. Pemeriksaan laman web
merangkumi navigasi dan imej setempat yang mewakili. Kekalkan tingkah laku bukan Bahasa Inggeris
tanpa mengedit kandungannya yang dijana.

Penerimaan PDF mesti menyemak kesemua 20 bab, teks dan imej yang mewakili,
serta destinasi pautan, bukan sekadar `%PDF-` tandatangan. Pautan dalam PDF yang diedarkan
tidak boleh mendedahkan laluan salinan kerja setempat pembangun. PDF yang dijana dan binaan ujian terpencil
bukan perubahan sumber; jangan komitkannya. Fail sedia ada yang dijejak
`quiz-app/dist` ialah pengecualian yang disengajakan: jana semula daripada sumber akhir
dengan `npm --prefix quiz-app run build`, jangan sekali-kali menyalin himpunan daripada cabang lain.

## Gerbang langsung Azure Machine Learning

Jalankan [ujian luar talian pelajaran 19](5-Data-Science-In-Cloud/19-Azure/README.md)
sebelum meminta kerja awan. Ujian ini membina entiti SDK sebenar tanpa akses rangkaian
dan mengesahkan skema sumber, pembahagian deterministik serta muatan pemarkahan.
Ujian tersebut **tidak** membuktikan kebenaran Azure, latihan, pendaftaran model atau inferens.

Untuk penerimaan langsung, pilih langganan, ruang kerja secara jelas/kumpulan sumber
dan rantau, kemudian sahkan kebenaran, kuota, ketersediaan SKU dan belanjawan.
Gunakan larian ujian berteg yang unik; minimum nod latihan sifar, maksimum satu; percubaan AutoML
dan masa jalan yang dihadkan; inferens HTTPS yang disahkan dan pilihan, dengan tempoh hayat singkat.
Jangan sekali-kali menggunakan semula titik akhir orang lain atau melonggarkan dasar organisasi untuk membuat
ujian lulus.

Rekodkan cincangan sumber dan terbitan, data/model/versi persekitaran, ID kerja induk/dan anak
, metrik penilaian terhingga, bentuk respons pemarkahan serta tingkah laku input cacat yang dijangka.
Ramalan bukan label terjamin atau nasihat klinikal. Uji
aliran kerja Studio semasa secara berasingan daripada orkestrasi SDK.

Penyesuai pemarkahan pelajaran dijalankan dalam persekitaran jauh yang disemak dan diberi versi,
bukan persekitaran SDK setempat. Sahkan ramalan yang sah dan permintaan cacat
terhadap penyesuai yang benar-benar digunakan. Penolakan yang dijangka ialah HTTP 400/422,
atau HTTP 424 dengan pengepala ralat model yang menunjukkan 400/atau 422. Kegagalan pengesahan
kegagalan pengesahan, pengecualian penghuraian SDK atau HTTP 404 selepas perobohan bukan bukti bahawa
kontrak input berfungsi. Tangkap respons sebelum pembersihan dan rekodkan
cincangan sumber pemarkahan yang tepat supaya pembaikan setempat kemudian tidak disalah anggap sebagai lulus langsung.

Batalkan kerja yang belum selesai, alih keluar hanya sumber ujian yang dibenarkan,
dan sahkan pembersihan. Storan, imej dan log mungkin terus dikenakan bayaran selepas pengiraan
berhenti. Padamkan seluruh kumpulan sumber hanya jika kumpulan itu dikhususkan secara jelas untuk
larian ini dan pemadamannya telah diluluskan. Sasaran perbelanjaan bukan had bil Azure
.

## Automasi permintaan tarik

Aliran kerja kurikulum Bahasa Inggeris dijalankan untuk perubahan pada pelajaran Bahasa Inggeris, data sokongan,
contoh, kod penyampaian dan pemeriksaannya sendiri. Laluan terjemahan
dikecualikan, manakala katalog kuiz Bahasa Inggeris yang dikarang disertakan secara jelas.

Aliran kerja menyemak Markdown dan pautan setempat, kuiz, tingkah laku pelayar, interaksi graf,
penyampaian PDF, contoh Python dan buku nota kernel baharu. Kerja berasingan
menguji kontrak SDK R dan Azure luar talian. Kerja SDK memasang dan
menyemak profil ML dan Cosmos yang berasingan serta menjalankan kelengkapan Cosmos dan
ujian pengasingan tanpa pengesahan. Satu kerja Linux berkunci/Python 3.13
memasang enjin hamparan sebenar dan mengekalkan bukti pengiraan semula serta
pemaparan, termasuk laporan daripada pelaksanaan yang gagal.

Ujian kontrak aliran kerja dan actionlint yang dipinkan dengan checksum menyemak automasi itu
sendiri. Actions menggunakan semakan yang tidak berubah, checkout tidak mengekalkan kelayakan,
dan kebenaran PR adalah baca sahaja. Pelaksanaan PR biasa tidak menerima kelayakan Azure
atau mencipta sumber awan berbayar. Panduan portal langsung Azure dan yang disahkan
kekal sebagai gerbang penerimaan berasingan yang memerlukan kebenaran.

## Bukti penyelesaian

Rekodkan versi penterjemah/Node/R/pelayar/dan SDK, perintah yang tepat, hasil,
penegasan bermakna dan halangan yang masih ada dalam permintaan tarik atau laporan pengesahan.
Jangan komit kelayakan, URL pakej peribadi, persediaan khusus langganan,
hingar buku nota yang telah dilaksanakan atau set data yang dijana/model.

Kesemua 20 pelajaran mesti mempunyai hasil latihan yang telah disemak dan status pengesahan yang jelas
. Pemeriksaan R, hamparan, Studio atau awan langsung yang tidak tersedia kekal sebagai halangan yang nyata
kepada dakwaan bahawa keseluruhan kursus “berfungsi sepenuhnya”, walaupun CI setempat lulus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->