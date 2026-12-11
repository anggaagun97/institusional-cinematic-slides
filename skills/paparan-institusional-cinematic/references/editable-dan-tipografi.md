# Rekonstruksi dan tipografi

## Rekonstruksi khusus sumber raster

Gunakan bagian ini hanya untuk gambar slide utuh atau bagian raster yang perlu direkonstruksi. Untuk paparan baru atau objek native yang masih bisa dipakai, ikuti [jalur produksi](produksi-dan-prompt.md#pilih-jalur-produksi) tanpa clean plate dan cutout yang tidak diperlukan.

1. Simpan sumber dan visual target tanpa menimpa. Tentukan slide yang direkonstruksi dan yang tetap utuh.
2. Buat background bersama bebas teks dan elemen isi; gunakan master/layout bila didukung.
3. Buat clean plate. Hapus huruf, shadow, outline dan ghost text.
4. Pisahkan hero, foto, panel/bingkai, ikon dan ornamen. Buat lubang transparan atau urutan lapisan yang benar agar panel tidak menutupi foto.
5. Simpan judul artistik asli sebagai cutout. Jika judul aktif adalah cutout, sebut sebagai gambar. Jika diminta teks editable, bangun ulang native dan gunakan cutout hanya sebagai referensi/alternatif.
6. Rakit background → hero/foto → panel/bingkai → ikon → teks → sumber/disclosure, disesuaikan komposisi sebenarnya.
7. Ketik ulang teks sumber. OCR membantu koordinat dan baris, bukan pembenaran menyalin kesalahannya.
8. Bangun tabel/chart native. Simpan manifest teks, aset dan posisi bila berguna.
9. Periksa PDF/render, ekspor PPTX dari sumber berlapis yang sama. Jangan meratakan PDF menjadi gambar slide.

## Tipografi untuk semua hasil editable

Arial Narrow pada versi awal tidak menyerupai contoh dan renderer dapat menggantinya dengan font lain. Mengecilkan semua ukuran untuk mengatasi overflow membuat perbedaan makin besar. Hindari kedua pola itu.

- Bandingkan spesimen dengan referensi: A/G/M/R/W, angka, lebar, terminal, bobot dan tinggi huruf kecil. Pakai Katalog Font bila tersedia; pilih bentuk, bukan nama kategori saja.
- Kandidat referensi: Montserrat ExtraBold untuk judul/heading dan Calibri Bold untuk isi. Ini pendekatan, bukan identifikasi pasti lettering AI.
- Periksa varian terpasang. Jika renderer memiliki registri font terpisah, daftarkan berkas font yang benar sebelum pengukuran/render. Nama pada XML tidak membuktikan font dipakai pada pratinjau.
- Ukur tinggi ink/glyph, lebar baris, posisi kiri dan baseline. Konversikan pixel–point satu kali; jangan mengecilkan ukuran dua kali.
- Pertahankan baris yang baik dan perbedaan ukuran menurut peran. Baris native terpisah boleh dipakai untuk presisi, tanpa menghilangkan kata/mengubah urutan.
- OCR dapat menggabungkan kolom atau salah menentukan kotak. Crop per area membantu, tetapi jangan menerima koordinat yang menabrakkan judul/subtitle atau membuat isi keluar panel.
- Untuk overflow, cek font pengganti, lebar kotak, line spacing, line break dan posisi dahulu. Koreksi area terkait, bukan mengecilkan seluruh deck.
- Cocokkan gradient serta kata berwarna emas. Outline/shadow membantu relief, bukan mengaburkan huruf.
- Bevel/extrusion native dapat menjaga metalik dan editabilitas di PowerPoint. Verifikasi dukungan format/tampilan; renderer lain mungkin tidak menampilkan relief.
- Jika font tujuan tidak tersedia, jelaskan kebutuhan atau gunakan embedding yang sah dan didukung. Jangan diam-diam mengganti keluarga atau memasang font tanpa dasar izin.

## Pemeriksaan aplikasi tujuan

Lakukan pemeriksaan pertama pada **PPTX kandidat contoh sebelum batch**, bukan menunggu seluruh deck selesai. Buka kandidat/hasil ekspor di PowerPoint bila tersedia; cek font yang benar-benar dipakai, judul panjang, paragraf padat, data dan editabilitas. Pada finalisasi, buka kembali hasil ekspor dan jalankan [QC](qc.md). Jika efek berbeda, ekspor PDF dari aplikasi tujuan sebagai bukti tampilan. Pada proyek contoh, bevel tampil lebih baik di PowerPoint daripada pratinjau awal.

Jangan mengaku telah memeriksa PowerPoint jika hanya memakai renderer pengganti.

## Batas editabilitas

Teks native dapat diubah kata, ukuran dan warnanya. Data tabel/chart dapat diedit sesuai dukungan format. Foto/hero/bingkai/ikon PNG dapat dipindah, diperbesar atau diganti; objek di dalam foto tidak menjadi vektor. Cutout judul merupakan gambar, bukan font editable. Slide raster yang dikecualikan tetap raster.
