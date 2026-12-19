# Proyek visualisasi data Hubungan Berbahaya

Gunakan rilis Node.js yang didukung dari profil seluruh repositori di [INSTALLATION.md](../../../INSTALLATION.md), yang juga memenuhi persyaratan engine aplikasi ini. npm disertakan dengan Node.js. Jalankan perintah berikut dari `solution` direktori ini.

## Penyiapan proyek

```shell
npm ci
```

### Mengompilasi dan memuat ulang secara langsung untuk pengembangan

```shell
npm run serve
```

### Mengompilasi dan meminifikasi untuk produksi

```shell
npm run build
```

### Memeriksa kode dengan ESLint

```shell
npm run lint
```

### Menyesuaikan konfigurasi

Lihat [referensi konfigurasi Vite](https://vite.dev/config/).
Server pengembangan hanya menerima koneksi di localhost. File produksi ditulis ke `dist`.
Build kompatibilitas Vue membuat komponen `vue-d3-network` dalam pelajaran tetap berfungsi
tanpa mempertahankan rangkaian dependensi Vue CLI yang sudah usang.

### Validasi graf

Jalankan `npm test` di sini untuk pemeriksaan identitas pada kedua dataset (176 huruf dan 15 karakter, termasuk huruf 1) dan penolakan terhadap nama yang tidak dikenal. Versi starter `createLinks()` tetap menjadi latihan. Adaptor D3 menyalin node dan tautan ke dalam status simulasi nonreaktif agar pembaruan koordinat D3 tidak berulang kali memicu watcher input Vue; callback tick-nya memperbarui graf yang dirender dan proses unmount menghentikan simulasi.

Untuk pemeriksaan browser, siapkan Chromium Playwright dengan proses instalasi browser yang disetujui. Anda dapat mengarahkan `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` ke executable Chromium yang sudah ada alih-alih mengunduhnya. Dari root repositori, build kedua aplikasi di luar direktori output sumber, lalu jalankan:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Pengujian menjalankan server yang hanya menerima koneksi loopback, memblokir permintaan browser eksternal, memeriksa node/tautan, animasi, pengubahan ukuran, dan pembersihan, menyimpan tangkapan layar di `3-Data-Visualization/artifacts`, dan menutup browser serta server. Instal dependensi di kedua direktori aplikasi sebelum melakukan build; Playwright hanya merupakan dependensi pengembangan untuk solusi ini.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->