# Kuis

Kuis-kuis ini adalah kuis sebelum dan sesudah kuliah untuk kurikulum ilmu data di https://aka.ms/datascience-beginners

## Menambahkan set kuis terjemahan

Tambahkan terjemahan kuis dengan membuat struktur kuis yang sesuai di `src/assets/translations` folder. Kuis kanonis berada di `src/assets/translations/en`. Kuis dibagi menjadi beberapa kelompok. Pastikan penomorannya sesuai dengan bagian kuis yang tepat. Ada total 40 kuis dalam kurikulum ini, dengan hitungan dimulai dari 0.

Setelah mengedit terjemahan, edit file index.js di folder terjemahan untuk mengimpor semua file sesuai konvensi di `en`.

Edit `index.js` berkas di `src/assets/translations` untuk mengimpor berkas terjemahan baru.

Lalu, edit menu tarik-turun di `App.vue` pada aplikasi ini untuk menambahkan bahasa Anda. Sesuaikan singkatan lokal dengan nama folder untuk bahasa Anda.

Terakhir, edit semua tautan kuis di pelajaran terjemahan, jika ada, untuk menyertakan lokal ini sebagai parameter kueri: misalnya `?loc=fr`.



## Penyiapan proyek

Gunakan Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), atau 26+ dan npm.
Pemeriksaan delivery bersama dijalankan dengan Node.js 22.24.0.
Jalankan perintah berikut dari `quiz-app`:

```sh
npm ci
```

### Kompilasi dan muat ulang otomatis untuk pengembangan

```sh
npm run serve
```

Buka alamat yang ditampilkan oleh Vite, biasanya `http://localhost:5173`.

### Kompilasi dan minifikasi untuk produksi

```sh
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

Tes memvalidasi semua 40 ID kuis bahasa Inggris dan kunci jawaban, serta perilaku setiap pertanyaan untuk
jawaban salah,/percobaan ulang,/dan penyelesaian, pemulihan ID tidak valid, pemilihan lokal,
Pertanyaan berlanjut sesuai dengan data setiap kuis, bukan jumlah pertanyaan yang ditetapkan secara hard-coded.
Setelah selesai, tombol jawaban disembunyikan.

### Sesuaikan konfigurasi

Aplikasi ini menggunakan Vue 3, Vue Router 4, vue-i18n 11, dan Vite. Lihat
[referensi konfigurasi Vite](https://vite.dev/config/). Vue CLI dan Babel
tidak lagi diperlukan. Data kuis tetap berada di `src/assets/translations`; data ini ditampilkan
sebagai teks biasa, bukan dikompilasi sebagai templat pesan vue-i18n.

Basis publik default adalah `/`. Untuk deployment subpath, jalankan
`npm run build -- --base=/quizzes/` (atau `npm run serve -- --base=/quizzes/`
untuk pengembangan lokal). Riwayat router dan URL aset menggunakan basis yang sama.
Konfigurasikan host agar menyajikan `index.html` untuk rute riwayat seperti `/quiz/0`;
untuk deployment subpath, batasi fallback tersebut ke subpath juga.
`public/staticwebapp.config.json` menyediakan fallback riwayat Azure Static
Web Apps; aset dikecualikan sehingga file yang hilang menghasilkan 404.
Untuk deployment subpath, ubah fallback host menjadi `/quizzes/index.html`.
Konfigurasi `routes.json` yang sudah usang tidak digunakan.
Terapkan `dist`, bukan folder sumber. File yang dilacak `dist` dibuat ulang
dengan `npm run build`; bangun ulang setelah perubahan dependensi atau sumber.

`?loc=en`, `?loc=es`, dan terjemahan parsial yang sudah ada `?loc=fr` tetap
didukung. Parameter locale yang tidak dikenal atau berulang akan kembali ke bahasa Inggris.
Tautan beranda dan kuis mempertahankan locale yang dipilih.
ID kuis yang tidak valid menampilkan tautan pemulihan, bukan kartu kuis kosong.

Dari root repositori, `npm run test:browser` membangun salinan produksi terisolasi
salinan untuk `/` dan `/quizzes/`, menguji pemuatan langsung dan pemuatan ulang di Chromium, lalu
memeriksa sidebar Docsify dan gambar lokal. Skrip ini menghapus salinan build-nya dan
menghentikan server lokalnya bahkan jika terjadi kegagalan; skrip ini tidak pernah mengganti `dist` file yang dilacak.
Bagian Docsify memerlukan akses ke aset CDN yang versinya ditetapkan di `index.html`.

Kredit: Terima kasih kepada versi asli aplikasi kuis ini: https://github.com/arpan45/simple-quiz-vue

## Menerapkan ke Azure

Penyebaran Azure bersifat opsional; kurikulum dan kuis lokal tidak memerlukan sumber daya cloud yang
berbayar. Tinjau paket yang dipilih, izin, dan biaya terlebih dahulu.

Ikuti versi terbaru dari [panduan memulai cepat Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
untuk menghubungkan repositori yang Anda kendalikan. Gunakan setelan build berikut untuk aplikasi ini:

| Pengaturan | Nilai |
| --- | --- |
| Lokasi aplikasi | `quiz-app` |
| Lokasi API | Biarkan kosong; aplikasi kuis ini tidak memiliki API |
| Lokasi output | `dist` |
| Perintah build | `npm run build` |

Tinjau alur kerja yang dihasilkan untuk deployment Anda alih-alih menyalin templat lama untuk
alur kerja. Simpan kredensial deployment di secrets GitHub Actions, jangan pernah
dalam file sumber atau output notebook. Gunakan versi Node.js yang didukung sebagaimana dijelaskan
di atas dan instal dependensi dengan `npm ci`.

Proses build menyalin `public/staticwebapp.config.json` ke dalam `dist`. Lihat versi terkini dari
[referensi konfigurasi](https://learn.microsoft.com/azure/static-web-apps/configuration)
untuk fallback navigasi dan deployment subpath. Setelah deployment, buka dan
muat ulang URL kuis langsung seperti `/quiz/0?loc=en`; pastikan URL aset yang tidak ditemukan
mengembalikan 404, bukan titik masuk HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->