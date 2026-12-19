# Proyek visualisasi data Dangerous Liaisons

Gunakan rilis Node.js yang didukung dari profil yang berlaku di seluruh repositori di [INSTALLATION.md](../../../INSTALLATION.md), yang juga memenuhi persyaratan engine aplikasi ini. npm disertakan dengan Node.js. Jalankan perintah berikut dari `starter` direktori ini.

## Penyiapan proyek

```shell
npm ci
```

### Kompilasi dan muat ulang otomatis untuk pengembangan

```shell
npm run serve
```

### Kompilasi dan minimalkan untuk produksi

```shell
npm run build
```

### Periksa kode dengan ESLint

```shell
npm run lint
```

### Sesuaikan konfigurasi

Lihat [referensi konfigurasi Vite](https://vite.dev/config/).
Server pengembangan hanya mendengarkan di localhost. File produksi ditulis ke `dist`.
Build kompatibilitas Vue menjaga komponen `vue-d3-network` dalam pelajaran tetap berfungsi
tanpa mempertahankan rangkaian dependensi Vue CLI yang sudah usang.

`createLinks()` di `src/components/Nodes.vue` sengaja belum diselesaikan: starter menampilkan 15 simpul karakter yang terpisah sampai Anda mengimplementasikannya. Ikuti [algoritme lesson yang menjaga identitas](../README.md); solusi referensi memiliki 176 tautan. Lihat [petunjuk validasi solusi](../solution/README.md#validate-the-graph) untuk pemeriksaan dataset dan browser yang digunakan bersama oleh kedua aplikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->