# Kuis

Kuis-kuis ini adalah kuis sebelum dan sesudah kuliah untuk kurikulum ilmu data di https://aka.ms/datascience-beginners
## Menambahkan set kuis terjemahan

Tambahkan terjemahan kuis dengan membuat struktur kuis yang sesuai di folder `assets/translations`. Kuis kanonis berada di `assets/translations/en`. Kuis dibagi menjadi beberapa kelompok. Pastikan penomorannya sesuai dengan bagian kuis yang tepat. Ada 40 kuis dalam kurikulum ini, dengan hitungan dimulai dari 0.

Setelah mengedit terjemahan, edit file index.js di folder terjemahan untuk mengimpor semua file sesuai konvensi di `en`.

Edit file `index.js` di `assets/translations` untuk mengimpor file terjemahan yang baru.

Lalu, edit menu tarik-turun di `App.vue` pada aplikasi ini untuk menambahkan bahasa Anda. Sesuaikan singkatan lokal dengan nama folder untuk bahasa Anda.

Terakhir, edit semua tautan kuis di pelajaran terjemahan, jika ada, untuk menyertakan lokal ini sebagai parameter kueri: misalnya `?loc=fr`.



## Penyiapan proyek

Gunakan Node.js 22.13.0+ (22.x), 24+ (24.x), atau 26+ dan npm.
Jalankan perintah berikut dari `quiz-app`:

```sh
npm ci
```

### Kompilasi dan muat ulang otomatis untuk pengembangan

```
npm run serve
```

### Kompilasi dan minifikasi untuk produksi

```
npm run build
```

### Lint file

```sh
npm run lint
```

Untuk perbaikan otomatis, jalankan `npm run lint -- --fix`.

### Menjalankan uji regresi

```sh
npm test
npm audit
```

Pengujian mencakup perutean kuis, pemilihan lokal, umpan balik jawaban, dan penyelesaian.

### Sesuaikan konfigurasi

Aplikasi ini menggunakan Vue 3, Vue Router 4, vue-i18n 11, dan Vite. Lihat
[referensi konfigurasi Vite](https://vite.dev/config/). Vue CLI dan Babel
tidak lagi diperlukan. Data kuis tetap berada di `src/assets/translations`; data ini ditampilkan
sebagai teks biasa, bukan dikompilasi sebagai templat pesan vue-i18n.

Basis publik default adalah `/`. Untuk penerapan di subjalur, jalankan
`npm run build -- --base=/quizzes/` (atau `npm run serve -- --base=/quizzes/`
untuk pengembangan lokal). Riwayat router dan URL aset menggunakan basis yang sama.
Konfigurasikan host untuk menyajikan `index.html` bagi rute riwayat seperti `/quiz/0`;
untuk penerapan di subjalur, cakup fallback tersebut ke subjalur juga.
`public/routes.json` yang ada dan favicon disalin ke `dist` tanpa perubahan.
Terapkan `dist`, bukan folder sumber. File `dist` yang dilacak dibuat ulang
dengan `npm run build`; bangun ulang setelah perubahan dependensi atau sumber.

`?loc=en`, `?loc=es`, dan terjemahan `?loc=fr` yang masih parsial tetap
didukung. Parameter lokal yang tidak dikenal atau berulang akan menggunakan bahasa Inggris sebagai fallback.
Tautan beranda dan kuis mempertahankan lokal yang dipilih.

Kredit: Terima kasih kepada versi asli aplikasi kuis ini: https://github.com/arpan45/simple-quiz-vue

## Menerapkan ke Azure

Berikut panduan langkah demi langkah untuk membantu Anda memulai:

1. Fork repositori GitHub
Pastikan kode aplikasi web statis Anda ada di repositori GitHub. Fork repositori ini.

2. Buat Azure Static Web App
- Buat [akun Azure](http://azure.microsoft.com)
- Buka [portal Azure](https://portal.azure.com) 
- Klik “Buat sumber daya” dan cari “Static Web App”.
- Klik “Buat”.

3. Konfigurasikan Static Web App
- Dasar: Langganan: Pilih langganan Azure Anda.
- Grup Sumber Daya: Buat grup sumber daya baru atau gunakan grup yang sudah ada.
- Nama: Berikan nama untuk aplikasi web statis Anda.
- Wilayah: Pilih wilayah yang paling dekat dengan pengguna Anda.

- #### Detail Penerapan:
- Sumber: Pilih “GitHub”.
- Akun GitHub: Berikan otorisasi kepada Azure untuk mengakses akun GitHub Anda.
- Organisasi: Pilih organisasi GitHub Anda.
- Repositori: Pilih repositori yang berisi aplikasi web statis Anda.
- Cabang: Pilih cabang yang ingin Anda gunakan untuk penerapan.

- #### Detail Build:
- Preset Build: Pilih kerangka kerja yang digunakan untuk membangun aplikasi Anda (misalnya React, Angular, Vue, dll.).
- Lokasi Aplikasi: Tentukan folder yang berisi kode aplikasi Anda (misalnya / jika berada di root).
- Lokasi API: Jika Anda memiliki API, tentukan lokasinya (opsional).
- Lokasi Output: Tentukan folder tempat output build dihasilkan (misalnya build atau dist).

4. Tinjau dan Buat
Tinjau pengaturan Anda dan klik “Buat”. Azure akan menyiapkan sumber daya yang diperlukan dan membuat alur kerja GitHub Actions di repositori Anda.

5. Alur Kerja GitHub Actions
Azure akan otomatis membuat file alur kerja GitHub Actions di repositori Anda (.github/workflows/azure-static-web-apps-<name>.yml). Alur kerja ini akan menangani proses build dan penerapan.

6. Pantau Penerapan
Buka tab “Actions” di repositori GitHub Anda.
Anda akan melihat alur kerja yang sedang berjalan. Alur kerja ini akan membangun dan menerapkan aplikasi web statis Anda ke Azure.
Setelah alur kerja selesai, aplikasi Anda akan aktif di URL Azure yang disediakan.

### Contoh File Alur Kerja

Berikut contoh tampilan file alur kerja GitHub Actions:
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

### Sumber Daya Tambahan
- [Dokumentasi Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasi GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->