# Eksperimen Azure ML SDK v2 yang dapat direproduksi

## Instruksi

Gunakan data gagal jantung dari pelajaran ini, atau usulkan dataset tabular
klasifikasi berlisensi lain dengan target dan waktu prediksi yang jelas. Jangan gunakan
rekam medis pasien yang bersifat pribadi. Siapkan kamus data, sumber/lisensi/checksum,
pembagian data pelatihan/pengujian, serta alasan untuk mengecualikan kebocoran data.

Jalankan pengujian skema/payload secara lokal dan buat job AutoML SDK v2 dengan
versi data yang eksplisit, metrik validasi, serta pengaturan komputasi/waktu yang dibatasi.
Jelaskan cara Anda membandingkannya dengan baseline sederhana. Jangan gunakan set pengujian akhir
untuk pemilihan model.

Hanya setelah workspace, izin, kuota, dan anggaran disetujui, jalankan pelatihan dan
daftarkan model yang dipilih. Catat hash sumber/pembagian, versi data, ID job induk
dan anak, versi environment yang digunakan, metrik, dan versi model.
Deployment HTTPS terkelola yang opsional memerlukan persetujuan anggaran terpisah, pemeriksaan
permintaan/respons yang valid, dan bukti pembersihan sesuai cakupan. Jelaskan keterbatasan model;
jangan mengklaim bahwa ini adalah sistem prediksi klinis atau bahwa labelnya dijamin benar.

Jika tidak memiliki akses, kirimkan bukti lokal dan tandai setiap langkah live sebagai **terblokir**.
Penyerahan offline yang jujur dapat memenuhi rubrik pembelajaran; itu bukan
penerimaan cloud. Bandingkan pekerjaan Anda dengan [referensi](solution/notebook.ipynb).

## Rubrik

| Kriteria | Sangat Baik | Memadai | Perlu Perbaikan |
| --- | --- | --- | --- |
| Data/rancangan evaluasi | Mencantumkan lisensi dan checksum; menjelaskan alasan pemilihan fitur, waktu prediksi, pembagian data, metrik, dan baseline. | Mendefinisikan target dan pembagian data dengan beberapa keterbatasan. | Membocorkan target/informasi masa depan atau tidak memiliki asal-usul data. |
| SDK/reproduksibilitas | Menggunakan SDK v2, versi eksplisit, dan pengujian skema offline/API yang lulus; mencatat lineage live atau langkah yang jelas terblokir. | Membuat job yang valid dan mencatat sebagian besar input. | Menggunakan API usang atau mengklaim langkah yang tidak dijalankan telah lulus. |
| Interpretasi | Menjelaskan ketidakpastian, ketidakseimbangan kelas, dan penggunaan data holdout tanpa menjamin hasil. | Melaporkan hasil beserta keterbatasannya. | Menganggap metrik pemeringkatan sebagai validitas klinis atau hubungan sebab akibat. |
| Biaya/operasional | Menggunakan pelatihan dengan minimum nol, pencarian terbatas, serving opsional, dan bukti pembersihan sesuai cakupan (atau rencana pembersihan yang secara eksplisit belum dijalankan). | Menjelaskan komputasi dan pembersihan tetapi melewatkan biaya yang tersisa. | Tidak memperhitungkan sumber daya berbayar atau mengusulkan penghapusan secara luas. |

## Pembelajaran lanjutan opsional

Materi Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
menawarkan jalur terpisah untuk membangun aplikasi. Sebagai latihan membaca yang tidak dinilai,
bandingkan pertanyaan evaluasinya dengan metrik tugas klasifikasi ini dan
set pengujian yang disisihkan. Jangan mengganti alur kerja Azure ML SDK v2 atau melakukan deployment
sumber daya tambahan untuk perbandingan ini.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->