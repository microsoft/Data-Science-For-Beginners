# Tugas Pemrosesan Data dengan Python

Dalam tugas ini, Anda akan mengembangkan kode yang telah mulai kita buat dalam tantangan-tantangan sebelumnya. Tugas ini terdiri dari dua bagian:

## Pemodelan Penyebaran COVID-19

 - [ ] Buat plot rasio pertumbuhan kasus terlapor selama empat hari di notebook untuk 5–6 negara pada rentang tanggal yang sama; beri label sebagai proksi, bukan estimasi Rₜ yang tervalidasi
 - [ ] Lihat korelasi antara jumlah kematian dan kesembuhan dengan jumlah kasus terinfeksi.
 - [ ] Bandingkan kurva kasus/dan kematian yang digeser, lalu bahas keterlambatan pelaporan dan anomali. Jelaskan mengapa kurva agregat tidak dapat menentukan durasi penyakit seseorang.
 - [ ] Hitung rasio deskriptif kematian terlapor/terhadap kasus terlapor dengan penanganan nilai nol/dan data hilang yang dinyatakan secara eksplisit. Jelaskan mengapa rasio ini bukan angka kematian infeksi dan bagaimana deteksi kasus serta tindak lanjut yang tidak lengkap memengaruhinya.

## Analisis Makalah COVID-19

- [ ] Buat matriks kemunculan bersama berbagai obat, lalu lihat obat mana yang sering muncul bersama (yaitu disebutkan dalam satu abstrak). Anda dapat mengubah kode untuk membuat matriks kemunculan bersama obat dan diagnosis.
- [ ] Visualisasikan matriks ini menggunakan peta panas.
- [ ] Sebagai tujuan tambahan, visualisasikan kemunculan bersama obat menggunakan [diagram tali busur](https://en.wikipedia.org/wiki/Chord_diagram). [Pustaka ini](https://pypi.org/project/chord/) dapat membantu Anda menggambar diagram tali busur.
- [ ] Sebagai tujuan tambahan lainnya, ekstrak dosis berbagai obat (seperti **400mg** dalam *minum 400mg klorokuin setiap hari*) menggunakan ekspresi reguler, lalu buat dataframe yang menampilkan berbagai dosis untuk berbagai obat. **Catatan**: pertimbangkan nilai numerik yang letaknya berdekatan dengan nama obat dalam teks.

## Rubrik Penilaian

Sangat Baik | Memadai | Perlu Perbaikan
--- | --- | -- |
Menyelesaikan empat tugas deret waktu dan peta panas kemunculan bersama obat/melaporkan asal-usul dan keterbatasan data masukan, serta memeriksa invarian yang bermakna | Menyelesaikan setidaknya empat tugas inti dengan plot yang mudah dibaca dan menyebutkan beberapa keterbatasan | Kurang dari empat tugas inti atau kesimpulan kausal medis/yang tidak didukung oleh data ini |

Tujuan tambahan bersifat opsional dan tidak diperlukan untuk memperoleh nilai penuh. Gunakan abstrak sintetis bawaan atau rilis CORD-19 nyata yang diidentifikasi secara eksplisit; jangan pernah menyajikan hasil sintetis sebagai temuan biomedis.

## Pemeriksaan Acuan

Untuk obat,/kemunculan bersama obat, bentuk matriks kehadiran biner `present = df[medications].gt(0).to_numpy(dtype=int)` dan hitung `present.T @ present`. Hasilnya berukuran 11 × 11, simetris, tidak negatif, dan diagonalnya sama dengan jumlah abstrak yang menyebutkan setiap obat. Penyebutan berulang dalam satu abstrak hanya dihitung satu kali.

Untuk COVID, setiap agregat/negara-tanggal harus sama dengan jumlah baris provinsinya. Biarkan jendela rasio pertumbuhan yang datanya hilang tetap hilang ketika penyebutnya nol atau koreksi pelaporannya negatif. Nyatakan tanggal cuplikan data yang sebenarnya dan bedakan jumlah historis yang dilaporkan dari kondisi saat ini. Penjelasan ketidakpastian yang baik lebih penting daripada kurva yang tampak mulus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->