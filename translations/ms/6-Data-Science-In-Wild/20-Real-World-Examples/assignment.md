# Teroka set data Planetary Computer

## Arahan

Gunakan [Katalog](https://planetarycomputer.microsoft.com/catalog) dan
[Explorer](https://planetarycomputer.microsoft.com/explore) untuk menyiasat satu
contoh kemampanan yang kecil dan boleh dihasilkan semula. Tiada langganan Azure, akaun
aplikasi atau Hub terurus diperlukan untuk aktiviti teras ini.

1. Baca [panduan Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   dan perihalan koleksi, lesen, penyedia, unit dan resolusi.
2. Pilih [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   atau koleksi lain yang didokumenkan. Untuk contoh yang terhad, gunakan Seattle
   kawasan (longitud -122.4 hingga -122.2; latitud 47.5 hingga 47.7) dan Julai 2023.
3. Paparkan satu adegan sebelum memperluas pertanyaan. Catat koleksi/ID item,
   kotak sempadan, tarikh, jalur terpilih/skala warna dan tarikh akses. Jangan
   muat turun seluruh koleksi.
4. Sertakan tangkapan skrin dan perihalan teks tentang bukti kelihatan yang sama.
   Bezakan pemerhatian anda daripada hipotesis yang memerlukan lebih banyak data.

### Alternatif metadata awam

Contoh Python perpustakaan standard berikut membaca paling banyak satu halaman dengan satu
item. Contoh ini memerlukan internet, tetapi tiada log masuk atau pengkomputeran berbayar. Ia tidak memuat turun
raster satelit atau membuktikan bahawa Explorer memaparkannya.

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

Pertanyaan ini memulangkan `LC08_L2SP_046027_20230731_02_T1` semasa semakan pada 11 Disember 2026
Susunan atau kandungan Katalog boleh berubah; catat item sebenar yang
anda terima dan bukannya memaksa ID itu. Jejak kaki sesuatu adegan mungkin melangkaui
kotak sempadan yang diminta. Metadata menerangkan cerapan, bukannya
kesimpulan alam sekitar.

Buka pautan pratonton HTTPS yang dipulangkan untuk melihat satu adegan itu tanpa memuat turun
jalur raster resolusi penuhnya. PNG 1.24 MB dalam contoh telah diambil dan
diperiksa secara visual semasa semakan: ia menunjukkan air, kawasan terbangun, tumbuh-tumbuhan,
pergunungan dan awan cerah yang bertaburan/salji. Pemerhatian itu tidak membuktikan
perubahan guna tanah atau trend iklim. Catat jalur merah/hijau/biru dan
tetapan warna dalam pautan yang dipulangkan; penerimaan Explorer interaktif kekal sebagai
semakan berasingan.

### Sandaran luar talian

Jika perkhidmatan, pelayar atau rangkaian tidak tersedia, gunakan ilustrasi Explorer bersejarah
ini. Labelkannya sebagai **ilustrasi bersejarah, bukan pertanyaan baharu**.
Huraikan hanya perkara yang kelihatan; tandakan koleksi yang tidak diketahui/tarikh/butiran jalur sebagai
tidak diketahui dan jelaskan perkara yang perlu anda sahkan. Anda boleh menjawab lima soalan yang sama,
tetapi jangan mendakwa bahawa ini ialah pengukuran alam sekitar yang baharu atau pengesahan UI semasa
telah dilakukan.

![Antara muka Planetary Computer Explorer bersejarah yang digunakan untuk kritikan luar talian](../../../../translated_images/ms/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Tugasan anda

Jawab kelima-lima soalan:

1. Apakah ciri, unit dan liputan ruang/temporal yang terdapat pada set data ini?
2. Apakah pemerhatian yang disokong oleh visualisasi ini, dan apakah yang masih berupa hipotesis?
3. Bagaimanakah pemerhatian tersebut dapat membantu menjawab persoalan kemampanan?
4. Apakah batasan yang timbul daripada resolusi, awan, pensampelan, julat tarikh atau pemaparan?
5. Apakah visualisasi alternatif yang boleh membantu, dan apakah data tambahan yang diperlukan?

## Sambungan pilihan

Gunakan buku nota sampel koleksi yang didokumenkan pada **mesin tempatan anda** untuk
meneroka subset kecil dan menghasilkan visualisasi alternatif. Baca keperluan
kebergantungan, saiz muat turun dan pelesenannya terlebih dahulu. URL aset bertandatangan
mungkin luput; gunakan aliran kerja penandatanganan Planetary Computer yang didokumenkan dan bukannya
menerbitkan token. Pemprosesan awan tidak diperlukan dan tidak dibenarkan oleh
tugasan ini.

## Rubrik

| Cemerlang | Memadai | Perlu penambahbaikan |
| --- | --- | --- |
| Menjawab kelima-lima soalan; merekodkan pertanyaan yang boleh dihasilkan semula/atau pilihan pemaparan, atau melabel sandaran luar talian dengan jelas; memetik lesen/dan penyedia; membezakan pemerhatian, ketidakpastian dan hipotesis kemampanan; menyediakan alternatif teks. | Menjawab kelima-lima soalan dengan sumber dan beberapa batasan, tetapi kebolehulangan atau tafsiran memerlukan perincian lanjut. | Tidak menjawab soalan atau tidak memberikan atribusi, mengemukakan imej bersejarah sebagai bukti baharu, atau membuat kesimpulan yang tidak disokong oleh visualisasi. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->