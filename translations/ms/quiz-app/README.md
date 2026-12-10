# Kuiz

Kuiz ini ialah kuiz sebelum dan selepas kuliah untuk kurikulum sains data di https://aka.ms/datascience-beginners
## Menambah set kuiz terjemahan

Tambahkan terjemahan kuiz dengan mencipta struktur kuiz yang sepadan dalam folder `assets/translations`. Kuiz kanonik terdapat dalam `assets/translations/en`. Kuiz dibahagikan kepada beberapa kumpulan. Pastikan penomboran sejajar dengan bahagian kuiz yang betul. Terdapat 40 kuiz kesemuanya dalam kurikulum ini, dengan kiraan bermula dari 0.

Selepas mengedit terjemahan, edit fail index.js dalam folder terjemahan untuk mengimport semua fail mengikut konvensyen dalam `en`.

Edit fail `index.js` dalam `assets/translations` untuk mengimport fail terjemahan baharu.

Kemudian, edit menu lungsur dalam `App.vue` dalam aplikasi ini untuk menambah bahasa anda. Padankan singkatan setempat dengan nama folder untuk bahasa anda.

Akhir sekali, edit semua pautan kuiz dalam pelajaran terjemahan, jika ada, untuk memasukkan penyetempatan ini sebagai parameter pertanyaan: contohnya `?loc=fr`.



## Persediaan projek

Gunakan Node.js 22.13.0+ (22.x), 24+ (24.x), atau 26+ dan npm.
Jalankan perintah ini dari `quiz-app`:

```sh
npm ci
```

### Kompilasi dan muat semula automatik untuk pembangunan

```
npm run serve
```

### Kompilasi dan minifikasi untuk pengeluaran

```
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

Ujian merangkumi penghalaan kuiz, pemilihan setempat, maklum balas jawapan dan penyiapan.

### Sesuaikan konfigurasi

Aplikasi ini menggunakan Vue 3, Vue Router 4, vue-i18n 11 dan Vite. Lihat
[rujukan konfigurasi Vite](https://vite.dev/config/). Vue CLI dan Babel
tidak lagi diperlukan. Data kuiz kekal dalam `src/assets/translations`; data ini dipaparkan
sebagai teks biasa, bukan dikompil sebagai templat mesej vue-i18n.

Asas awam lalai ialah `/`. Untuk pelaksanaan sublaluan, jalankan
`npm run build -- --base=/quizzes/` (atau `npm run serve -- --base=/quizzes/`
untuk pembangunan setempat). Sejarah penghala dan URL aset menggunakan asas yang sama.
Konfigurasikan hos untuk menyajikan `index.html` bagi laluan sejarah seperti `/quiz/0`;
untuk pelaksanaan sublaluan, tetapkan skop sandaran itu kepada sublaluan juga.
Fail `public/routes.json` dan favicon sedia ada disalin ke `dist` tanpa perubahan.
Laksanakan `dist`, bukan folder sumber. Fail `dist` yang dijejak dijana semula
dengan `npm run build`; bina semula selepas perubahan kebergantungan atau sumber.

`?loc=en`, `?loc=es` dan terjemahan `?loc=fr` separa yang sedia ada masih
disokong. Parameter setempat yang tidak diketahui atau berulang akan kembali kepada bahasa Inggeris.
Pautan utama dan pautan kuiz mengekalkan setempat yang dipilih.

Penghargaan: Terima kasih kepada versi asal aplikasi kuiz ini: https://github.com/arpan45/simple-quiz-vue

## Melaksanakan ke Azure

Berikut ialah panduan langkah demi langkah untuk membantu anda bermula:

1. Fork Repositori GitHub
Pastikan kod aplikasi web statik anda berada dalam repositori GitHub anda. Fork repositori ini.

2. Cipta Azure Static Web App
- Cipta [akaun Azure](http://azure.microsoft.com)
- Pergi ke [portal Azure](https://portal.azure.com) 
- Klik “Cipta sumber” dan cari “Static Web App”.
- Klik “Cipta”.

3. Konfigurasikan Static Web App
- Asas: Langganan: Pilih langganan Azure anda.
- Kumpulan Sumber: Cipta kumpulan sumber baharu atau gunakan yang sedia ada.
- Nama: Berikan nama untuk aplikasi web statik anda.
- Rantau: Pilih rantau yang paling hampir dengan pengguna anda.

- #### Butiran Pelaksanaan:
- Sumber: Pilih “GitHub”.
- Akaun GitHub: Benarkan Azure mengakses akaun GitHub anda.
- Organisasi: Pilih organisasi GitHub anda.
- Repositori: Pilih repositori yang mengandungi aplikasi web statik anda.
- Cawangan: Pilih cawangan yang ingin anda gunakan untuk pelaksanaan.

- #### Butiran Binaan:
- Praset Binaan: Pilih rangka kerja yang digunakan untuk membina aplikasi anda (cth., React, Angular, Vue, dll.).
- Lokasi Aplikasi: Tentukan folder yang mengandungi kod aplikasi anda (cth., / jika berada di akar).
- Lokasi API: Jika anda mempunyai API, tentukan lokasinya (pilihan).
- Lokasi Output: Tentukan folder tempat output binaan dijana (cth., build atau dist).

4. Semak dan Cipta
Semak tetapan anda dan klik “Cipta”. Azure akan menyediakan sumber yang diperlukan dan mencipta aliran kerja GitHub Actions dalam repositori anda.

5. Aliran Kerja GitHub Actions
Azure akan mencipta fail aliran kerja GitHub Actions secara automatik dalam repositori anda (.github/workflows/azure-static-web-apps-<name>.yml). Aliran kerja ini akan mengendalikan proses binaan dan pelaksanaan.

6. Pantau Pelaksanaan
Pergi ke tab “Actions” dalam repositori GitHub anda.
Anda sepatutnya melihat aliran kerja sedang berjalan. Aliran kerja ini akan membina dan melaksanakan aplikasi web statik anda ke Azure.
Setelah aliran kerja selesai, aplikasi anda akan tersedia pada URL Azure yang diberikan.

### Contoh Fail Aliran Kerja

Berikut ialah contoh rupa fail aliran kerja GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Sumber Tambahan
- [Dokumentasi Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasi GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->