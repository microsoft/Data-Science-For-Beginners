# Projek visualisasi data Dangerous Liaisons

Gunakan versi Node.js yang disokong berdasarkan profil seluruh repositori dalam [INSTALLATION.md](../../../INSTALLATION.md), yang turut memenuhi keperluan enjin aplikasi ini. npm disertakan bersama Node.js. Jalankan arahan berikut dari `solution` direktori ini.

## Persediaan projek

```shell
npm ci
```

### Kompil dan muat semula secara langsung untuk pembangunan

```shell
npm run serve
```

### Kompil dan minifikasikan untuk pengeluaran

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
Binaan keserasian Vue memastikan komponen `vue-d3-network` dalam pelajaran ini berfungsi
tanpa mengekalkan rantaian kebergantungan Vue CLI yang sudah lapuk.

### Sahkan graf

Jalankan `npm test` di sini untuk semakan identiti bagi kedua-dua set data (176 huruf dan 15 aksara, termasuk huruf 1) serta penolakan nama yang tidak diketahui. Fungsi kod permulaan `createLinks()` masih merupakan latihan. Penyesuai D3 menyalin nod dan pautan ke dalam keadaan simulasi tidak reaktif supaya kemas kini koordinat D3 tidak berulang kali mencetuskan pemerhati input Vue; panggil balik tick menyegarkan graf yang dipaparkan dan nyahlekap menghentikan simulasi.

Untuk pemeriksaan pelayar, sediakan Playwright Chromium menggunakan proses pemasangan pelayar yang diluluskan. Anda boleh mengarahkannya `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` kepada fail boleh laku Chromium sedia ada dan bukannya memuat turunnya. Dari akar repositori, bina kedua-dua aplikasi di luar direktori output sumber, kemudian jalankan:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Ujian memulakan pelayan yang hanya boleh dicapai melalui loopback, menyekat permintaan pelayar luaran, memeriksa nod/pautan, animasi, perubahan saiz dan proses penutupan, menyimpan tangkapan skrin di bawah `3-Data-Visualization/artifacts`, serta menutup pelayar dan pelayan. Pasang kebergantungan dalam kedua-dua direktori apl sebelum membina; Playwright ialah kebergantungan pembangunan untuk penyelesaian sahaja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->