# Log perubahan

Log perubahan ini merekodkan perubahan yang ditujukan kepada pelajar dalam kurikulum bahasa Inggeris dan
pemeriksaan yang digunakan untuk menyelenggaranya. Mulakan dengan entri terkini jika anda
kembali mengikuti kursus ini.

Untuk laluan merentas pelajaran, gunakan [panduan belajar](study_guide.md).
Untuk arahan yang boleh dihasilkan semula dan batasan setiap pemeriksaan, gunakan
[VALIDATION.md](VALIDATION.md). Entri yang belum dikeluarkan bukanlah dakwaan bahawa
perubahan tersebut telah digabungkan atau digunakan.

## Belum dikeluarkan

Soalan tentang kursus dan persediaan kini menggunakan
[saluran Discord khusus](https://aka.ms/foundry/discord).
Pepijat yang boleh dihasilkan semula dan permintaan ciri kekal di GitHub Issues, manakala laporan keselamatan
kekal sulit seperti yang diterangkan dalam `SECURITY.md`.

Pembetulan susulan Studio dan nota pengesahan ini tidak disertakan dalam
penyegaran yang digabungkan di bawah.

### Susulan Studio

- **Susun atur PDF**: Menambahkan margin sisi dan memastikan tajuk kekal bersama
  kandungan yang menyusulinya untuk meningkatkan kebolehbacaan kursus yang dieksport.
- **Panduan log masuk Studio**: Menambahkan panduan log masuk pelayar penuh dan pemeriksaan
  untuk memastikan Studio menggunakan akaun yang diluluskan, bukannya menganggap akaun itu berkongsi identiti
  CLI.
- **Bukti pengesahan penyajian**: Susulan langsung yang telah dibetulkan mengesahkan permintaan yang sah
  dan tidak sah melalui SDK dan HTTPS yang disahkan, dengan penghapusan berskop disahkan. Bukti UI Studio kekal berasingan daripada
  pemeriksaan penyajian langsung ini dan regresi pengendalian ralat luar talian.
  Pemeriksaan ini berasingan daripada regresi pengendalian ralat luar talian.
- **Muat naik data Studio**: Membetulkan arahan CSV sahaja untuk semasa
  wizard (mltable) Table. Muat naik hanya folder latihan yang telah disediakan, yang mengandungi
  CSV dan arahan `MLTable` membacanya; simpan data pegangan di peranti setempat.
- **Skema sasaran pengelasan**: Pembantu penyediaan kini secara jelas
  menukar `DEATH_EVENT` kepada integer dalam arahan MLTable. Studio
  menolak label perpuluhan yang disimpulkan walaupun nilainya ialah 0 dan 1.
  Pembetulan ini mengekalkan bait CSV dan pecahan data yang diketepikan; aset sedia ada
  memerlukan versi baharu dan bukannya fail sandaran yang ditulis ganti. Studio mengesahkan
  sasaran Integer yang telah dibetulkan. Panduan ini juga memilih semula aset yang dikemas kini
  dan menyemak semula lipatan pengesahan selepas mengubah pilihan data.
- **Had kerja Studio**: Mendokumentasikan tamat masa percubaan minimum antara muka selama 15 minit
  dan kawalan penindanan yang berasingan. Percubaan SDK selama lima minit dan
  pelumpuhan jelas bagi kedua-dua kaedah ensembel ialah profil yang berbeza;
  tamat masa carian dan kluster dengan minimum sifar tidak menjamin had perbelanjaan.
- **Pemeriksaan hasil Studio**: Menggantikan bukti yang hanya menunjukkan navigasi dengan
  eksperimen yang dihantar melalui pelayar dan telah selesai, tafsiran matriks kekeliruan,
  pemeriksaan masa jalan MLflow dan pendaftaran model. Arahan penggunaan lanjutan
  kini membezakan sokongan penskoran tersuai Entra/daripada ketersediaan
  versi persekitaran tersusun pilihan yang tepat; versi yang tidak disenaraikan memerlukan
  sandaran SDK yang dinyatakan secara jelas, bukannya masa jalan lebih baharu yang belum disemak.
- **Bukti penyajian Studio**: Mengesahkan model yang dilatih dalam Studio melalui SDK
  dan HTTPS yang disahkan dengan permintaan yang sah dan tidak sah. Panel
  Uji dalam pelayar sebaliknya memaparkan ralat rangkaian; panduan ini merekodkan laluan UI yang
  belum diselesaikan tanpa mendakwa bahawa pemeriksaan perkhidmatan membuktikan inferens pelayar
  atau mencadangkan pengesahan yang lebih lemah.

## 2026-12-11

Penyegaran bahasa Inggeris digabungkan pada
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Ia mengekalkan struktur 20 pelajaran sedia ada dan
landasan klasik Azure Machine Learning sambil mengemas kini contoh, penerangan dan pengesahan.

Terjemahan dan bahagian terjemahan yang dijana tidak termasuk dalam penyegaran ini.
Latihan sedia ada untuk pelajar kekal sebagai latihan: TODO yang disengajakan tidak diisi
semata-mata untuk meluluskan pemeriksaan automatik.

### Ditambahkan

- **Panduan belajar untuk pemula**: Laluan sepuluh minggu, titik semakan pelajaran,
  contoh Python yang berkembang secara berperingkat, penerangan latihan dan kursus Microsoft
  untuk pemula sebagai susulan pilihan.
- **Liputan pengesahan yang jelas**: Inventori membezakan rujukan yang boleh dijalankan,
  persediaan latihan, pemula kosong dan laluan R Cloud yang/berasingan.
  Pelaksanaan buku nota menggunakan kernel baharu dan menulis hasil di luar
  checkout.
- **Pemeriksaan regresi**: Ujian meliputi skrip pengenalan, lekapan SQL setempat,
  statistik, penyediaan pandas, pengiraan R, carta, kuiz, laluan pelayar,
  tingkah laku graf, penghantaran PDF dan kontrak SDK Azure luar talian.
- **Pintu kawalan kualiti Markdown dan aliran kerja**: Pemeriksaan bahasa Inggeris sahaja meliputi struktur
  dokumen dan rujukan setempat. Pemeriksaan PR turut mengesahkan kontrak aliran kerja,
  sintaks aliran kerja dan pembersihan pelayar apabila berlaku kegagalan.
- **Pemeriksaan enjin hamparan sebenar**: Salinan buku kerja sementara
  dikira semula dan carta dirender dalam profil CI Linux; kes input yang diubah
  mengesan hasil formula dan siri carta yang lapuk.
- **Pengesahan NoSQL pilihan**: Profil SDK Cosmos dan pelaksana berasingan menyemak
  import, pertanyaan dan kes penolakan dalam pelajaran. PR hanya menjalankan pemeriksaan pengasingan
  lekapan/luar talian; ujian langsung memerlukan sasaran khusus yang dibenarkan
  dan tanggungjawab pembersihan yang jelas.
- **Profil yang boleh dihasilkan semula**: Pemeriksaan Linux dan Windows meliputi Python 3.12, 3.13
  dan asas pengajaran tepat 3.13.5, dengan pemeriksaan keserasian pandas 3
  yang berasingan. Asas tepat yang lebih lama bukan saranan untuk
  mengelakkan tampalan keselamatan semasa.

### Diubah

- **Pelajaran Azure ML klasik**: Menggantikan aliran kerja SDK v1 yang lapuk dengan
  klien SDK v2, input data berversi, kerja AutoML yang terhad dan kontrak titik akhir
  yang disahkan. Kebenaran awan, kuota, had masa jalan dan
  pembersihan dinyatakan dengan jelas.
- **Panduan pembelajaran**: Mengemas kini arahan persediaan, penyelesaian masalah dan guru,
  termasuk ketiadaan Dev Container yang disertakan dalam repositori,
  tingkah laku pembangunan kuiz semasa dan keperluan rangkaian Docsify.
- **Konteks alat dan perkhidmatan**: Membezakan sumber sejarah dan
  perkhidmatan yang telah dihentikan daripada laluan pembelajaran yang disokong. Bahan AI generatif yang berkaitan
  ialah sambungan pilihan, bukannya pengganti ML klasik.
- **Panduan penyelenggara**: Dikemas kini `AGENTS.md` untuk menerangkan
  persekitaran sebenar, batasan bahasa Inggeris sahaja, inventori sumber dan tanggungjawab pengesahan.
  Tanggungjawab pengesahan.

### Dibetulkan

- **Analisis dan penyediaan**: Membetulkan penerangan statistik, contoh SQL,
  pengagregatan pandas,/tingkah laku imputasi, pengendalian kalendar dan
  laluan yang bergantung pada direktori permulaan terminal. Imputasi min
  kini menerangkan min setiap lajur dan lajur yang langsung tiada nilai dengan betul.
- **Tafsiran data**: Membezakan bilangan spesies daripada kepadatan
  populasi, Hampir Terancam daripada kategori terancam, perkaitan daripada
  sebab-akibat dan sentimen teks daripada bukti tentang keadaan mental seseorang.
- **Visualisasi dan kuiz**: Membetulkan sambungan graf rujukan,
  tafsiran carta serta kunci jawapan bahasa Inggeris yang kabur atau salah sambil
  mengekalkan pengecam kuiz dan keadaan permulaan yang disengajakan.
- **Penghantaran**: Menggantikan konfigurasi penghalaan Static Web Apps yang tidak digunakan lagi,
  membina semula output kuiz yang dijejak dan memperkukuh pemeriksaan/pautan PDF.
- **Inventori sumber**: Mengecualikan direktori `artifacts` yang dijana supaya output pengesahan setempat
  tidak disalah anggap sebagai sumber kurikulum.
- **Kontrak penyajian**: Menambahkan penyesuai penskoran yang mengambil kira tandatangan model,
  respons permintaan tidak sah berstruktur, metadata artifak model yang disahkan
  dan penantian operasi Azure yang terhad. Bukti langsung kekal berasingan daripada
  regresi pengendalian ralat luar talian.

### Asas keselamatan dan penyatuan

- **Prasyarat keselamatan**: Kerja ini merangkumi kemas kini keselamatan terdahulu
  dalam [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  termasuk `css-what` penggantian. Kemas kini itu ialah prasyarat, bukannya pembaikan keselamatan baharu yang
  diperkenalkan oleh log perubahan ini.
- **Keselamatan kebergantungan Markdown**: Mengehadkan kebergantungan matematik pengesah kepada
  KaTeX 0.18.2 yang telah ditampal dan menambahkan pemeriksaan regresi bagi tetapan amanah yang diwarisi,
  tanpa mengubah profil keserasian bahagian hadapan sedia ada.
- **Satu PR penyegaran**: Memilih penambahbaikan yang saling melengkapi daripada
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  telah digabungkan ke dalam #877. PR pendua ditutup dengan cabang dan
  sejarahnya dikekalkan.
- **Pembaikan penyumbang dikekalkan**: Tujuan berguna daripada
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  oleh @kmsudhir dan
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  oleh @aman7052 diliputi oleh penyegaran yang disatukan, termasuk penerangan min
  mengikut lajur. PR ini ditutup sebagai digantikan selepas
  semakan dan pengesahan, dengan cabangnya dikekalkan.

### Batasan pengesahan

- **Pemeriksaan setempat dan perkhidmatan langsung adalah berbeza**: Binaan atau
  ujian SDK luar talian yang lulus tidak membuktikan kebenaran Azure, pendaftaran model,
  inferens yang digunakan atau antara muka Studio semasa.
- **Tingkah laku hamparan dan pelayar memerlukan pelaksanaan**: Struktur buku kerja
  bukan bukti pengiraan semula, dan halaman pelayar kosong yang berjaya bukan
  bukti bahawa laluan dan interaksi kursus berfungsi.
- **Bukti berkaitan dengan semakan tertentu**: Rekodkan arahan tepat, versi
  perisian, hasil dan pemeriksaan yang belum selesai untuk komit yang diuji. Gunakan
  bukti semasa PR, bukannya menganggap larian lama yang berjaya sebagai bukti
  bagi suntingan kemudian.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->