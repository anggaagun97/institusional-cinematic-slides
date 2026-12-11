# Produksi dan prompt

## Respons pada tiga skenario

**Chat baru + skill:** tampilkan katalog tujuh warna dan pandu pilihan menurut [pendampingan](pilihan-warna-dan-pendampingan.md). Minta topik/bahan yang belum tersedia. Jangan mengaku sudah mempunyai isi.

**Chat sudah membuat paparan + skill:** gunakan versi terakhir yang benar-benar tersedia. Jika beberapa versi sama-sama masuk akal, tanyakan sumber yang dimaksud. Jangan otomatis membuat deck baru.

**Skill + file bersamaan:** perlakukan sebagai redesain jika itu maksud permintaannya. Baca file, pertahankan isi, buat peta slide asal–hasil, kemudian terapkan gaya.

Contoh ketika sumber/warna sudah jelas:

> Saya akan meredesain paparan ini dengan kombinasi warna yang Anda pilih, mempertahankan isi dan sumbernya. Saya mulai dengan inventaris slide, lalu membuat contoh sampul dan satu slide isi untuk Anda nilai sebelum seluruh paparan disusun.

## Pilih jalur produksi

Inventaris teks, data, catatan dan pengecualian sekali di awal. Simpan satu brief/manifest sederhana: keputusan pengguna, sumber, ukuran kanvas, font/warna, serta per slide teks, layout, aset, dependensi dan status QC. Pakai catatan ini kembali selama revisi; format bebas, tanpa framework baru.

| Kondisi sumber/hasil | Jalur yang digunakan |
|---|---|
| Paparan baru dengan hasil editable | Buat background, hero/foto, ikon dan ornamen terpisah; rakit teks, panel geometris, tabel dan chart native sejak awal. Render komposit menjadi bukti visual. Tidak perlu membuat slide utuh berteks lalu menghapus teks dan melakukan cutout. |
| Redesain PPTX yang masih mempunyai objek native | Pertahankan teks, data dan objek yang dapat digunakan; ubah gaya/layout dan ganti visual yang perlu. Rekonstruksi raster hanya untuk bagian yang memang berupa gambar utuh. |
| Gambar/PDF raster yang tampilannya sudah disetujui | Gunakan [rekonstruksi raster](editable-dan-tipografi.md#rekonstruksi-khusus-sumber-raster): clean plate, pemisahan aset, pengetikan ulang dan pencocokan terhadap visual. |
| Pengguna secara khusus meminta slide utuh hasil image generation | Ikuti permintaan sebagai bukti visual. Jika hasil akhir juga editable, jelaskan bahwa diperlukan rekonstruksi dan kecocokan font diuji pada contoh; jangan mengklaim slide raster sebagai teks editable. |

Sebelum produksi penuh hasil editable, ekspor contoh sampul dan satu slide isi sebagai **PPTX kandidat**, buka kembali, periksa font sebenarnya, ukuran, baris, efek dan objek editable. Tampilkan render/PDF dari kandidat tersebut sesuai [checkpoint contoh](pilihan-warna-dan-pendampingan.md#6-contoh-desain-sebelum-seluruh-deck). Gambar AI saja bukan validasi native. Bila alat tidak dapat membuat/memeriksa PPTX, jelaskan keterbatasannya sebelum batch; jangan mengaku tahap native sudah lolos. Untuk revisi kecil atas contoh native yang masih valid, cukup uji bagian/peran yang berubah.

Produksi batch kecil, misalnya 3–5 slide, membantu kontinuitas. Aset yang independen boleh dikerjakan paralel jika alat mendukung dan gaya sudah ditetapkan. Jangan paralelkan perubahan pada dokumen yang sama atau pekerjaan yang membutuhkan hasil langkah sebelumnya. Generasi ulang hanya untuk visual yang belum cocok.

## Revisi tanpa mengulang pekerjaan yang sudah benar

Gunakan ulang aset dan pemeriksaan yang masih valid dalam proyek yang sama. Jangan membuat ulang katalog, foto, background atau layout yang sudah disetujui hanya karena merevisi teks. Hasil lama boleh digunakan hanya bila input, gaya dan alat render yang memengaruhinya tetap sama.

| Perubahan | Yang dibangun/diperiksa ulang |
|---|---|
| Teks lokal atau satu foto | Slide tersebut; tambahan slide yang bergantung pada isinya. Foto lain dan background tetap dipakai. |
| Angka/data | Tabel/chart, label, ringkasan dan total yang bergantung pada angka tersebut. |
| Font, ukuran bersama atau efek teks global | Semua slide/peran teks terdampak, termasuk tabel/chart dan contoh native. |
| Palet, logo bersama atau master | Semua slide yang memakai unsur tersebut; aset lama tidak dibawa jika warnanya tidak sesuai. |
| Ukuran kanvas, aplikasi atau renderer | Semua slide, karena posisi, pemenggalan baris dan efek dapat berubah. |

Periksa visual seluruh slide pada QC pertama. Pada revisi berikutnya, render ulang semua yang terdampak; hasil visual sebelumnya untuk slide lain tetap sah hanya jika sumber dan dependensinya tidak berubah. Pada setiap finalisasi, jalankan pemeriksaan paket/jumlah slide, kelengkapan isi, status seluruh slide dan pengecualian. Jika cakupan dampak tidak jelas, periksa seluruh deck kembali. Jangan memakai cache sebagai alasan melewati QC atau perubahan global.

## Prompt visual master

Adaptasi semua bagian dalam kurung:

> Buat visual paparan institusional cinematic premium berasio [rasio], untuk pesan [pesan slide]. Terapkan palet pilihan [kode/nama dan proporsi warna], jangan membawa warna dominan dari referensi yang berbeda. Ikuti karakter referensi: aksen metalik terkendali, bingkai bersudut berkelas, cahaya terarah dan kedalaman realistis. Pada bidang terang gunakan teks gelap; pada bidang gelap gunakan teks terang. Gunakan komposisi [tipe layout], dengan area kosong jelas bagi [judul/isi/data]. Adegan [tindakan kontekstual] dengan [subjek, atribut dan lingkungan sesuai sumber]. Jaga proporsi dan identitas. Visual pendukung tanpa teks presentasi, angka, logo baru atau watermark. Teks dan logo resmi akan dirakit terpisah. Jaga bidang isi tenang dan dekorasi tidak mengalahkan informasi.

Jika pengguna membutuhkan bukti visual dengan teks, berikan teks persis dan periksa hasilnya; teks generatif bukan sumber otoritatif.

## Prompt background bersama

> Buat background utama sesuai palet [kode/nama dan proporsi] dan referensi [visual]. Gunakan warna dasar pilihan, tekstur halus, pencahayaan serta piping metalik terkendali, ornamen identitas [yang dipilih]. Tengah/area isi tetap tenang. Jangan otomatis memakai navy atau Merah Putih jika tidak termasuk pilihan. Tanpa teks, judul, angka, logo, foto utama, ikon isi atau panel informasi. Background akan dipakai bersama dan elemen lain ditempatkan terpisah.

## Prompt clean plate

> Hapus hanya seluruh teks presentasi pada [area], termasuk shadow, outline dan bekas huruf; pulihkan tekstur di belakangnya. Pertahankan posisi, geometri bingkai, pencahayaan, foto, ikon dan ornamen. Jangan mengubah wajah, pose atau seragam, dan jangan menambah objek. Keluaran ini clean plate untuk rekonstruksi, bukan slide editable final.

## Prompt cutout

> Pisahkan [elemen] sebagai cutout transparan. Pertahankan bentuk, detail, warna dan tepi asli. Jangan menyertakan teks/panel lain atau menambah bayangan yang tidak ada pada sumber.

Gunakan image editing untuk pengisian area hilang. Crop presisi dan alpha mask dapat memakai alat yang sesuai bila diizinkan. Jika pembersihan mengubah foto, pulihkan crop foto asli yang tersedia. Clean plate utuh bukan pengganti pemisahan elemen.

## Negative prompt

> Hindari slide datar minimalis yang tidak sesuai referensi; emas neon; glow berlebihan; tekstur ramai di belakang teks; bingkai terlalu tebal; layout berulang tanpa hubungan dengan isi; teks kecil/terpotong; salah eja; angka, hukum atau sumber rekaan; logo palsu; landmark tidak relevan; seragam/pangkat keliru; tangan/wajah cacat; objek duplikat; klaim dokumentasi nyata pada foto AI; watermark asing.

## Data, tabel, chart dan hukum

Gunakan sumber yang ditetapkan pengguna; pertahankan periode, satuan, definisi, denominator dan pembulatan. Jangan mengubah nilai demi visual atau menyajikan data ilustratif sebagai fakta.

Bangun tabel/chart/label/sumber native dan data chart bila didukung. Pilih chart menurut hubungan: tren, perbandingan, komposisi, distribusi atau tahapan; sumbu/skala harus jujur. Screenshot chart tidak disebut editable.

Pertahankan kutipan hukum pada redesain. Jika diminta memeriksa keberlakuan atau menambah interpretasi, verifikasi melalui sumber resmi sebagai pekerjaan terpisah; jangan diam-diam mengubah substansi.
