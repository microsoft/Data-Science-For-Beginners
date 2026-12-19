# Jelajahi dataset Planetary Computer

## Petunjuk

Gunakan [Katalog publik](https://planetarycomputer.microsoft.com/catalog) dan
[Explorer](https://planetarycomputer.microsoft.com/explore) untuk menyelidiki satu
contoh kecil tentang keberlanjutan yang dapat direproduksi. Tidak diperlukan langganan Azure, pengajuan
akun, atau Hub terkelola untuk kegiatan utama ini.

1. Baca [panduan Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   serta deskripsi, lisensi, penyedia, satuan, dan resolusi suatu koleksi.
2. Pilih [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   atau koleksi lain yang terdokumentasi. Untuk contoh dengan batas yang jelas, gunakan wilayah Seattle
   dengan (bujur -122.4 hingga -122.2; lintang 47.5 hingga 47.7) dan Juli 2023.
3. Render satu citra sebelum memperluas kueri. Catat ID koleksi/item,
   kotak pembatas, tanggal, pita yang dipilih/skala warna, dan tanggal akses. Jangan
   mengunduh seluruh koleksi.
4. Sertakan tangkapan layar dan deskripsi teks dari bukti visual yang sama.
   Bedakan pengamatan Anda dari hipotesis yang memerlukan lebih banyak data.

### Alternatif metadata publik

Contoh Python berikut menggunakan pustaka standar dan membaca paling banyak satu halaman dengan satu
item. Contoh ini memerlukan internet, tetapi tidak memerlukan login atau komputasi berbayar. Contoh ini tidak mengunduh
raster satelit atau membuktikan bahwa Explorer telah merendernya.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Kueri ini mengembalikan `LC08_L2SP_046027_20230731_02_T1` selama peninjauan pada 11 Desember 2026.
Urutan atau isi Katalog dapat berubah; catat item aktual yang Anda
terima alih-alih memaksakan ID tersebut. Cakupan citra dapat melampaui
kotak pembatas yang diminta. Metadata menjelaskan suatu pengamatan, bukan
kesimpulan lingkungan.

Buka tautan pratinjau HTTPS yang dikembalikan untuk melihat satu citra tersebut tanpa mengunduh
pita raster beresolusi penuhnya. PNG contoh berukuran 1,24 MB diambil dan
diperiksa secara visual selama peninjauan: gambar tersebut menunjukkan perairan, kawasan terbangun, vegetasi,
pegunungan, serta awan cerah yang tersebar/salju. Pengamatan tersebut tidak membuktikan
perubahan penggunaan lahan atau tren iklim. Catat pita merah/hijau/biru yang dipilih dan
pengaturan warna dalam tautan yang dikembalikan; penerimaan oleh Explorer interaktif tetap merupakan
pemeriksaan terpisah.

### Alternatif luring

Jika layanan, peramban, atau jaringan tidak tersedia, gunakan ilustrasi historis
Explorer yang disertakan ini. Beri label **ilustrasi historis, bukan kueri baru**.
Jelaskan hanya apa yang terlihat; tandai rincian koleksi/tanggal/pita yang tidak diketahui sebagai
tidak diketahui dan jelaskan apa yang perlu Anda verifikasi. Anda dapat menjawab lima
pertanyaan yang sama, tetapi tidak boleh mengklaim adanya pengukuran lingkungan baru atau validasi
UI saat ini.

![Antarmuka historis Planetary Computer Explorer yang digunakan untuk kritik luring](../../../../translated_images/id/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Tugas Anda

Jawab kelima pertanyaan berikut:

1. Fitur, satuan, serta cakupan spasial/temporal apa yang dimiliki dataset tersebut?
2. Pengamatan apa yang didukung oleh visualisasi tersebut, dan apa yang masih berupa hipotesis?
3. Bagaimana pengamatan tersebut dapat memberikan informasi untuk menjawab pertanyaan tentang keberlanjutan?
4. Keterbatasan apa yang timbul akibat resolusi, awan, pengambilan sampel, rentang tanggal, atau rendering?
5. Visualisasi alternatif apa yang akan membantu, dan data tambahan apa yang diperlukannya?

## Pengembangan opsional

Gunakan notebook contoh yang didokumentasikan untuk koleksi tersebut di **komputer lokal Anda** untuk
menjelajahi subset kecil dan membuat visualisasi alternatif. Baca terlebih dahulu
persyaratan dependensi, ukuran unduhan, dan lisensinya. URL aset yang ditandatangani
dapat kedaluwarsa; gunakan alur kerja penandatanganan Planetary Computer yang terdokumentasi alih-alih
memublikasikan token. Pemrosesan cloud tidak diperlukan dan tidak diizinkan dalam
tugas ini.

## Rubrik

| Sangat baik | Memadai | Perlu ditingkatkan |
| --- | --- | --- |
| Menjawab kelima pertanyaan; mencatat kueri/pilihan render yang dapat direproduksi atau memberi label yang jelas pada alternatif luring; mencantumkan lisensi/penyedia; membedakan pengamatan, ketidakpastian, dan hipotesis keberlanjutan; menyediakan alternatif teks. | Menjawab kelima pertanyaan dengan sumber dan beberapa keterbatasan, tetapi reproduktibilitas atau interpretasi memerlukan detail tambahan. | Tidak menjawab sebagian pertanyaan atau tidak mencantumkan atribusi, menyajikan gambar historis sebagai bukti baru, atau menarik kesimpulan yang tidak didukung oleh visualisasi. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->