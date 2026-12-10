# Projek visualisasi data Dangerous Liaisons

Untuk bermula, pasang npm dan Node.js **20.19+ or 22.12+**. Pasang kebergantungan (`npm ci`) dan kemudian jalankan projek secara setempat (`npm run serve`).

## Persediaan projek
```
npm ci
```

### Kompil dan muat semula secara langsung untuk pembangunan
```
npm run serve
```

### Kompil dan minifikasikan untuk pengeluaran
```
npm run build
```

### Semak kod dengan ESLint
```
npm run lint
```

### Sesuaikan konfigurasi
Lihat [rujukan konfigurasi Vite](https://vite.dev/config/).
Pelayan pembangunan hanya mendengar pada localhost. Fail pengeluaran ditulis ke `dist`.
Binaan keserasian Vue memastikan komponen `vue-d3-network` dalam pelajaran ini berfungsi
tanpa mengekalkan rantaian kebergantungan Vue CLI yang sudah lapuk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->