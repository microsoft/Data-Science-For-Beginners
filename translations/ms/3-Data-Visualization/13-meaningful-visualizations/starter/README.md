# Projek visualisasi data Dangerous Liaisons

Gunakan versi keluaran Node.js yang disokong daripada profil seluruh repositori dalam [INSTALLATION.md](../../../INSTALLATION.md), yang juga memenuhi keperluan enjin aplikasi ini. npm disertakan bersama Node.js. Jalankan perintah berikut dari `starter` direktori ini.

## Persediaan projek

```shell
npm ci
```

### Kompil dan muat semula secara langsung untuk pembangunan

```shell
npm run serve
```

### Kompil dan minimumkan untuk pengeluaran

```shell
npm run build
```

### Semak kod dengan ESLint

```shell
npm run lint
```

### Sesuaikan konfigurasi

Lihat [rujukan konfigurasi Vite](https://vite.dev/config/).
Pelayan pembangunan hanya mendengar pada localhost. Fail pengeluaran ditulis ke `dist`.
Binaan keserasian Vue memastikan komponen `vue-d3-network` pelajaran ini berfungsi
tanpa mengekalkan rantaian kebergantungan Vue CLI yang usang.

`createLinks()` dalam `src/components/Nodes.vue` belum disiapkan dengan sengaja: versi permulaan memaparkan 15 nod aksara terpencil sehingga anda melaksanakannya. Ikuti [algoritma pelajaran yang mengekalkan identiti](../README.md); penyelesaian rujukan mempunyai 176 pautan. Lihat [arahan pengesahan penyelesaian](../solution/README.md#validate-the-graph) untuk semakan set data dan pelayar yang dikongsi oleh kedua-dua aplikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->