# Eksperimen Azure ML SDK v2 yang boleh dihasilkan semula

## Arahan

Gunakan data kegagalan jantung dalam pelajaran, atau cadangkan set data klasifikasi berjadual berlesen lain
dengan sasaran dan masa ramalan yang dinyatakan dengan jelas. Jangan gunakan
rekod pesakit peribadi. Sediakan kamus data, sumber/lesen/checksum,
latihan/pemisahan ujian dan alasan untuk mengecualikan kebocoran.

Jalankan skema setempat/ujian payload dan bina tugas AutoML SDK v2 dengan
versi data, metrik pengesahan dan tetapan masa/pengiraan yang dihadkan secara jelas.
Terangkan cara anda akan membandingkannya dengan garis dasar yang ringkas. Pastikan set ujian akhir
tidak digunakan dalam pemilihan model.

Hanya dengan ruang kerja, kebenaran, kuota dan belanjawan yang diluluskan, jalankan latihan dan
daftarkan model yang dipilih. Rekodkan cincangan sumber/pemisahan, versi data, ID tugas induk
dan anak, versi persekitaran yang diselesaikan, metrik dan versi model.
Penggunaan HTTPS terurus pilihan memerlukan kelulusan belanjawan berasingan, semakan
permintaan/dan respons yang sah serta bukti pembersihan berskop. Terangkan batasan model;
jangan mendakwa bahawa ini sistem ramalan klinikal atau menjamin label.

Tanpa akses, serahkan bukti setempat dan tandakan setiap langkah langsung sebagai **disekat**.
Penyerahan luar talian yang jujur boleh memenuhi rubrik pembelajaran; ia bukan
penerimaan awan. Bandingkan hasil kerja anda dengan [rujukan](solution/notebook.ipynb).

## Rubrik

| Kriteria | Cemerlang | Memadai | Perlu Penambahbaikan |
| --- | --- | --- | --- |
| Data/reka bentuk penilaian | Menyatakan lesen dan checksum; mewajarkan ciri, masa ramalan, pemisahan, metrik dan garis dasar. | Mentakrifkan sasaran dan pemisahan serta menyatakan beberapa batasan. | Membocorkan sasaran/atau maklumat masa hadapan, atau tiada maklumat asal usul data. |
| Kebolehulangan/SDK | Menggunakan SDK v2, versi eksplisit dan semakan skema luar talian/API yang lulus; merekodkan garis keturunan langsung atau langkah yang disekat dengan jelas. | Membina tugas yang sah dan merekodkan kebanyakan input. | Menggunakan API usang atau mendakwa langkah yang belum dilaksanakan telah lulus. |
| Tafsiran | Menerangkan ketidakpastian, ketidakseimbangan kelas dan penggunaan set tahanan tanpa menjamin hasil. | Melaporkan hasil dengan satu batasan. | Menganggap metrik kedudukan sebagai kesahan klinikal atau sebab-akibat. |
| Kos/operasi | Menggunakan latihan zero-min, carian terhad, penyajian pilihan dan bukti resit pembersihan berskop (atau pelan pembersihan yang secara jelas belum dilaksanakan). | Menerangkan pengiraan dan pembersihan tetapi tidak mengambil kira kos baki. | Tidak mengambil kira sumber berbayar atau mencadangkan pemadaman meluas. |

## Pembelajaran lanjutan pilihan

Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
menawarkan laluan berasingan untuk membina aplikasi. Sebagai latihan bacaan yang tidak dinilai,
bandingkan soalan penilaiannya dengan metrik tugas klasifikasi ini dan
set ujian yang diasingkan. Jangan gantikan aliran kerja Azure ML SDK v2 atau gunakan
sumber tambahan untuk perbandingan ini.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->