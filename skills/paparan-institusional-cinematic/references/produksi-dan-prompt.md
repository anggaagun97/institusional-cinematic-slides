# Produksi dan prompt

## Respons pada tiga skenario

**Chat baru + skill:** tampilkan katalog tujuh warna dan pandu pilihan menurut [pendampingan](pilihan-warna-dan-pendampingan.md). Minta topik/bahan yang belum tersedia. Jangan mengaku sudah mempunyai isi.

**Chat sudah membuat paparan + skill:** gunakan versi terakhir yang benar-benar tersedia. Jika beberapa versi sama-sama masuk akal, tanyakan sumber yang dimaksud. Jangan otomatis membuat deck baru.

**Skill + file bersamaan:** perlakukan sebagai redesain jika itu maksud permintaannya. Baca file, pertahankan isi, buat peta slide asal–hasil, kemudian terapkan gaya.

Contoh ketika sumber/warna sudah jelas:

> Saya akan meredesain paparan ini dengan kombinasi warna yang Anda pilih, mempertahankan isi dan sumbernya. Saya mulai dengan inventaris slide, lalu membuat contoh sampul dan satu slide isi untuk Anda nilai sebelum seluruh paparan disusun.

## Batch

Simpan brief: mode, sumber, warna, keluaran, jumlah slide, pengecualian, font, identitas dan keputusan pengguna. Catat per slide: pesan, teks persis, layout, adegan, sumber data, aset dan status QC.

Dalam pendampingan bertahap, minta konfirmasi ringkasan brief dan contoh sampul + slide isi sebelum produksi penuh. Batch kecil, misalnya 3–5 slide, membantu kontinuitas; setelah contoh disetujui jangan meminta izin berulang untuk keputusan yang sama. Jika pengguna meminta menyelesaikan semua atau menyerahkan keputusan, ikuti arahan itu.

Untuk jalur image generation per slide yang dipilih pengguna, simpan visual sebagai target penampilan. Jika editable diketahui sejak awal, utamakan generasi aset tanpa teks lalu rakit teks native; gunakan render komposit sebagai bukti desain. Jangan merekonstruksi raster jika objek native yang sesuai sudah ada.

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
