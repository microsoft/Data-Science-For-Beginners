# Proyek visualisasi data Dangerous Liaisons

Untuk memulai, instal npm dan Node.js **20.19+ or 22.12+**. Instal dependensi (`npm ci`), lalu jalankan proyek secara lokal (`npm run serve`).

## Penyiapan proyek
```
npm ci
```

### Kompilasi dan muat ulang otomatis untuk pengembangan
```
npm run serve
```

### Kompilasi dan minimalkan untuk produksi
```
npm run build
```

### Periksa kode dengan ESLint
```
npm run lint
```

### Sesuaikan konfigurasi
Lihat [referensi konfigurasi Vite](https://vite.dev/config/).
Server pengembangan hanya mendengarkan di localhost. File produksi ditulis ke `dist`.
Build kompatibilitas Vue menjaga komponen `vue-d3-network` dalam pelajaran tetap berfungsi
tanpa mempertahankan rangkaian dependensi Vue CLI yang sudah usang.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->