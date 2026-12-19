# Rencanakan dan evaluasi eksperimen klasifikasi low-code

## Petunjuk

Gunakan dataset pelajaran atau ajukan dataset tabular berlisensi dan nonpribadi.
Jelaskan target, waktu prediksi, sumber,/lisensi, jenis kolom, dan risiko kebocoran
data. Siapkan data pelatihan dan data uji akhir secara terpisah, lalu jelaskan alasan pemilihan
metrik evaluasi dan baseline sederhana.

Konfigurasikan (atau, jika tidak memiliki akses, dokumentasikan) tugas AutoML Azure ML Studio yang dibatasi:
data berversi, minimum nol dan maksimum/satu node pelatihan, satu uji coba serentak, serta
batas waktu dan/uji coba yang dinyatakan secara eksplisit. Eksekusi langsung memerlukan ruang kerja, peran,
kuota, dan anggaran yang disetujui. Catat ID data,/model,/lingkungan,/dan tugas serta metrik yang sebenarnya
hanya jika Anda menjalankannya; jika tidak, tandai langkah-langkah tersebut sebagai **terhambat**.

Deployment HTTPS terkelola bersifat opsional dan memerlukan anggaran terpisah. Jika dilakukan,
periksa bentuk respons/atas permintaan terautentikasi dan penanganan input yang formatnya tidak valid, evaluasi
data yang ditahan untuk pengujian akhir tanpa penyetelan ulang, dan pastikan pembersihan tercakup. Jelaskan mengapa
model ini bukan alat klinis. Jangan menyatakan bahwa algoritme atau label tertentu
dijamin.

## Rubrik

| Kriteria | Unggul | Memadai | Perlu Ditingkatkan |
| --- | --- | --- | --- |
| Kontrak data | Mencantumkan lisensi/dan sumber, memeriksa skema serta versi, menjelaskan waktu prediksi dan kebocoran data yang dikecualikan. | Menentukan target dan memeriksa sebagian besar kolom. | Tidak mencantumkan asal-usul data atau menyertakan/kebocoran target dari masa depan. |
| Eksperimen | Pengaturan terbatas yang dapat direproduksi, validasi yang beralasan,/data uji akhir dan baseline; mencatat bukti eksekusi langsung atau kendala secara eksplisit. | Menjelaskan pengaturan inti, tetapi melewatkan beberapa batasan atau bukti. | Menggunakan pengaturan default yang tidak terkendali atau mengarang keberhasilan eksekusi. |
| Interpretasi | Menjelaskan metrik, ketidakseimbangan, ketidakpastian, dan penjelasan nonkausal. | Melaporkan hasil dengan satu keterbatasan. | Menganggap pemenang papan peringkat sebagai bukti keamanan di dunia nyata. |
| Operasional | Penyajian opsional telah mendapat otorisasi; pembersihan tercakup dan biaya sisa dicatat, atau direncanakan secara jujur tetapi belum dijalankan. | Mencakup pembersihan, tetapi mengabaikan beberapa sumber daya. | Membiarkan sumber daya yang masih berjalan tanpa pencatatan atau mengusulkan penghapusan secara luas. |

## Pembelajaran lanjutan opsional

Baca materi Microsoft tentang [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
untuk membandingkan pembuatan konten dengan prediksi target klasifikasi tabular.
Topik terpisah ini tidak dinilai di sini dan tidak memerlukan deployment tambahan;
fokuskan tugas ini pada Azure ML Studio klasik.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->