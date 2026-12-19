# Tugasan Pemprosesan Data dalam Python

Dalam tugasan ini, anda akan diminta mengembangkan kod yang telah mula kita bangunkan dalam cabaran-cabaran kita. Tugasan ini terdiri daripada dua bahagian:

## Pemodelan Penyebaran COVID-19

 - [ ] Plot nisbah pertumbuhan kes yang dilaporkan selama empat hari dalam buku nota bagi 5–6 negara untuk tarikh yang sepadan; labelkannya sebagai proksi, bukannya anggaran Rₜ yang disahkan
 - [ ] Lihat perkaitan antara bilangan kematian dan kes sembuh dengan bilangan kes yang dijangkiti.
 - [ ] Bandingkan lengkung kes/kematian yang dianjak dan bincangkan kelewatan pelaporan serta anomali. Terangkan sebab lengkung agregat tidak dapat menentukan tempoh penyakit seseorang.
 - [ ] Hitung nisbah deskriptif kematian yang dilaporkan/kes yang dilaporkan dengan pengendalian sifar/dan nilai yang hilang secara jelas. Terangkan sebab nisbah ini bukan kadar kematian akibat jangkitan dan bagaimana pengesanan kes serta susulan yang tidak lengkap mempengaruhinya.

## Analisis Makalah COVID-19

- [ ] Bina matriks ko-kemunculan bagi ubat yang berbeza, dan lihat ubat yang kerap muncul bersama (iaitu disebut dalam satu abstrak). Anda boleh mengubah suai kod untuk membina matriks ko-kemunculan bagi ubat dan diagnosis.
- [ ] Gambarkan matriks ini menggunakan peta haba.
- [ ] Sebagai matlamat tambahan, gambarkan ko-kemunculan ubat menggunakan [rajah kord](https://en.wikipedia.org/wiki/Chord_diagram). [Pustaka ini](https://pypi.org/project/chord/) mungkin membantu anda melukis rajah kord.
- [ ] Sebagai satu lagi matlamat tambahan, ekstrak dos bagi ubat yang berbeza (seperti **400 mg** dalam *ambil 400 mg klorokuin setiap hari*) menggunakan ungkapan nalar, dan bina dataframe yang menunjukkan dos yang berbeza bagi ubat yang berbeza. **Nota**: pertimbangkan nilai angka yang berada berdekatan dengan nama ubat dalam teks.

## Rubrik

Cemerlang | Memadai | Perlu Penambahbaikan
--- | --- | -- |
Menyelesaikan empat tugasan siri masa dan peta haba/ko-kemunculan ubat, melaporkan asal-usul dan batasan input, serta menyemak invarian yang bermakna | Menyelesaikan sekurang-kurangnya empat tugasan teras dengan plot yang mudah dibaca dan menyatakan beberapa batasan | Kurang daripada empat tugasan teras atau kesimpulan perubatan/kausal yang tidak disokong oleh data ini |

Matlamat tambahan adalah pilihan dan tidak diperlukan untuk mendapat markah penuh. Gunakan abstrak sintetik lalai atau keluaran CORD-19 sebenar yang dikenal pasti secara jelas; jangan sekali-kali mengemukakan hasil sintetik sebagai dapatan bioperubatan.

## Semakan rujukan

Untuk ubat/perkaitan ko-kemunculan ubat, bentuk matriks kehadiran binari `present = df[medications].gt(0).to_numpy(dtype=int)` dan hitung `present.T @ present`. Hasilnya ialah 11 × 11, simetri, tidak negatif, dan pepenjurunya bersamaan dengan bilangan abstrak yang menyebut setiap ubat. Sebutan berulang dalam satu abstrak dikira sekali sahaja.

Bagi COVID, setiap negara/agregat tarikh mesti bersamaan dengan jumlah baris wilayahnya. Kekalkan tetingkap nisbah pertumbuhan yang hilang sebagai nilai hilang apabila penyebutnya sifar atau pembetulan pelaporan bernilai negatif. Nyatakan tarikh petikan data sebenar dan bezakan kiraan sejarah yang dilaporkan daripada keadaan semasa. Penjelasan ketidakpastian yang baik lebih penting daripada lengkung yang kelihatan licin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->