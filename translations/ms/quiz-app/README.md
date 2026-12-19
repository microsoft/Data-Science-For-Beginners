# Kuiz

Kuiz ini ialah kuiz sebelum dan selepas kuliah untuk kurikulum sains data di https://aka.ms/datascience-beginners

## Menambah set kuiz terjemahan

Tambahkan terjemahan kuiz dengan mencipta struktur kuiz yang sepadan dalam `src/assets/translations` folder. Kuiz kanonik terdapat dalam `src/assets/translations/en`. Kuiz dibahagikan kepada beberapa kumpulan. Pastikan penomboran sepadan dengan bahagian kuiz yang betul. Terdapat 40 kuiz keseluruhannya dalam kurikulum ini, dengan kiraan bermula dari 0.

Selepas mengedit terjemahan, edit fail index.js dalam folder terjemahan untuk mengimport semua fail mengikut konvensyen dalam `en`.

Edit `index.js` fail dalam `src/assets/translations` untuk mengimport fail terjemahan baharu.

Kemudian, edit menu lungsur dalam `App.vue` dalam aplikasi ini untuk menambah bahasa anda. Padankan singkatan setempat dengan nama folder untuk bahasa anda.

Akhir sekali, edit semua pautan kuiz dalam pelajaran terjemahan, jika ada, untuk memasukkan penyetempatan ini sebagai parameter pertanyaan: contohnya `?loc=fr`.



## Persediaan projek

Gunakan Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), atau 26+ dan npm.
Pemeriksaan penghantaran bersama dijalankan menggunakan Node.js 22.24.0.
Jalankan arahan ini dari `quiz-app`:

```sh
npm ci
```

### Kompilasi dan muat semula automatik untuk pembangunan

```sh
npm run serve
```

Buka alamat yang dipaparkan oleh Vite, biasanya `http://localhost:5173`.

### Kompilasi dan minifikasi untuk pengeluaran

```sh
npm run build
```

### Semak fail dengan linter

```sh
npm run lint
```

Untuk pembaikan automatik, jalankan `npm run lint -- --fix`.

### Jalankan ujian regresi

```sh
npm test
npm audit
```

Ujian mengesahkan semua 40 ID kuiz bahasa Inggeris dan kunci jawapan, serta setiap soalan dari segi
jawapan yang salah,/percubaan semula dan/tingkah laku selepas selesai, pemulihan apabila ID tidak sah, pemilihan bahasa,
penggunaan semula laluan dan laluan asas deployment. Soalan bergerak maju mengikut setiap kuiz dari segi
data, bukan bilangan soalan yang ditetapkan secara keras. Apabila selesai, butang jawapan disembunyikan.

### Sesuaikan konfigurasi

Aplikasi ini menggunakan Vue 3, Vue Router 4, vue-i18n 11 dan Vite. Lihat
[rujukan konfigurasi Vite](https://vite.dev/config/). Vue CLI dan Babel
tidak lagi diperlukan. Data kuiz kekal dalam `src/assets/translations`; data ini dipaparkan
sebagai teks biasa, bukan dikompil sebagai templat mesej vue-i18n.

Asas awam lalai ialah `/`. Untuk penggunaan sublaluan, jalankan
`npm run build -- --base=/quizzes/` (atau `npm run serve -- --base=/quizzes/`
untuk pembangunan setempat). Sejarah penghala dan URL aset menggunakan asas yang sama.
Konfigurasikan hos untuk menyajikan `index.html` untuk laluan sejarah seperti `/quiz/0`;
untuk penggunaan sublaluan, hadkan fallback itu kepada sublaluan juga.
`public/staticwebapp.config.json` menyediakan fallback sejarah Azure Static
Web Apps untuk deployment akar; aset dikecualikan supaya fail yang tiada menghasilkan respons 404.
Untuk penggunaan sublaluan, ubah fallback hos kepada `/quizzes/index.html`.
Tetapan usang `routes.json` tidak digunakan.
Sebarkan `dist`, bukan folder sumber. Fail yang dijejak `dist` dijana semula
dengan `npm run build`; bina semula selepas perubahan kebergantungan atau sumber.

`?loc=en`, `?loc=es`, dan terjemahan separa sedia ada `?loc=fr` kekal disokong
Parameter lokal yang tidak diketahui atau berulang akan menggunakan bahasa Inggeris.
Pautan Laman Utama dan kuiz mengekalkan lokal yang dipilih.
ID kuiz yang tidak sah memaparkan pautan pemulihan dan bukannya kad kuiz kosong.

Dari direktori akar repositori, `npm run test:browser` membina salinan produksi yang terasing
untuk `/` dan `/quizzes/`, menguji pemuatan langsung dan pemuatan semula dalam Chromium, kemudian
memeriksa bar sisi Docsify dan imej setempat. Ia mengalih keluar salinan binaannya dan
menghentikan pelayan setempatnya walaupun berlaku kegagalan; ia tidak pernah menggantikan `dist` fail yang dijejaki.
Bahagian Docsify memerlukan akses kepada aset CDN yang dikunci versinya dalam `index.html`.

Penghargaan: Terima kasih kepada versi asal aplikasi kuiz ini: https://github.com/arpan45/simple-quiz-vue

## Melaksanakan ke Azure

Pengerahan Azure adalah pilihan; kurikulum dan kuiz tempatan tidak memerlukan sebarang
sumber awan berbayar. Semak pelan, kebenaran dan kos yang dipilih terlebih dahulu.

Ikuti panduan terkini [panduan mula pantas Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
untuk menyambungkan repositori yang anda kawal. Gunakan tetapan binaan ini untuk aplikasi ini:

| Tetapan | Nilai |
| --- | --- |
| Lokasi aplikasi | `quiz-app` |
| Lokasi API | Biarkan kosong; aplikasi kuiz ini tidak mempunyai API |
| Lokasi output | `dist` |
| Perintah binaan | `npm run build` |

Semak aliran kerja yang dijana untuk deployment anda dan bukannya menggunakan versi lama bagi
templat aliran kerja. Simpan kelayakan deployment dalam secrets GitHub Actions, jangan sekali-kali
dalam fail sumber atau output notebook. Gunakan versi Node.js yang disokong seperti yang diterangkan
di atas dan pasang kebergantungan dengan `npm ci`.

Proses binaan menyalin `public/staticwebapp.config.json` ke dalam `dist`. Lihat versi semasa bagi
[rujukan konfigurasi](https://learn.microsoft.com/azure/static-web-apps/configuration)
untuk sandaran navigasi dan penggunaan sublaluan. Selepas pelaksanaan, buka dan
muat semula URL kuiz terus seperti `/quiz/0?loc=en`; sahkan bahawa URL aset yang tidak wujud
mengembalikan 404 dan bukannya titik masuk HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->