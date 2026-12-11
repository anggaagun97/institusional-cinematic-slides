# Institusional Cinematic Slides

Skill berbahasa Indonesia untuk membuat atau meredesain paparan institusional yang elegan, dengan visual kontekstual dan PowerPoint berlapis yang teksnya dapat diedit.

## Tujuh pilihan warna

![Katalog tujuh kombinasi warna elegan](skills/paparan-institusional-cinematic/assets/katalog-7-palet.jpg)

A. Hitam–Gold · B. Navy–Gold · C. Merah Burgundy–Gold · D. Merah–Putih–Gold · E. Navy–Putih/Silver–Gold · F. Emerald–Gold · G. Ivory–Champagne Gold.

Ketujuh contoh slide digenerate secara terpisah lalu digabung dalam satu katalog agar mudah dibandingkan dan hemat berkas. Warna serta proporsinya dapat dimodifikasi; contoh bukan warna resmi institusi.

## Menggunakan skill di Codex

Folder skill: [`skills/paparan-institusional-cinematic`](skills/paparan-institusional-cinematic).

1. Unduh atau clone repositori ini menggunakan akun yang memiliki akses.
2. Salin folder `paparan-institusional-cinematic` beserta seluruh isinya ke direktori skill pribadi Codex, biasanya `~/.codex/skills/`.
3. Mulai chat baru atau muat ulang daftar skill bila diperlukan.
4. Panggil `$paparan-institusional-cinematic`, kemudian sertakan topik, bahan, atau file paparan.

Contoh permintaan:

> Gunakan $paparan-institusional-cinematic untuk meredesain paparan terlampir. Tampilkan pilihan warna dan pandu saya memilih gaya. Pertahankan isi lengkap dan hasilkan PPTX editable serta PDF.

Skill mendeteksi paparan baru, redesain, atau rekonstruksi raster; menampilkan katalog warna dan memandu keputusan dalam kelompok kecil. Sumber tunggal urutan konfirmasi ada pada [panduan pendampingan](skills/paparan-institusional-cinematic/references/pilihan-warna-dan-pendampingan.md); jawaban yang sudah jelas digunakan kembali. Jika pengguna meminta langsung diselesaikan atau menyerahkan keputusan kepada agen, ikuti arahan tersebut.

## Alur produksi

Inventaris isi → pilihan dan brief → contoh **PPTX native editable** yang diekspor dan dibuka kembali → produksi sesuai sumber → QC → PDF/PPTX final.

- **Paparan baru:** buat aset terpisah dan teks/data native sejak awal; tidak perlu membuat gambar slide utuh lalu membongkarnya kembali.
- **PPTX yang masih editable:** gunakan ulang objek dan data yang sesuai; rekonstruksi hanya bagian raster.
- **Visual raster yang telah disetujui:** lakukan clean plate, cutout dan pengetikan ulang dengan pencocokan terhadap referensi.

Font, ukuran, baris, efek dan editabilitas diuji pada contoh sebelum batch. Revisi memakai ulang aset yang masih benar: perubahan lokal memeriksa slide terdampak; perubahan font/palet/master/renderer memeriksa semua bagian yang bergantung padanya. QC pertama mencakup seluruh slide, dan finalisasi selalu memeriksa paket, jumlah slide, isi serta pengecualian. Lihat [jalur produksi dan aturan revisi](skills/paparan-institusional-cinematic/references/produksi-dan-prompt.md).

Teks, label, sumber, tabel dan chart menggunakan objek native sesuai dukungan alat. Foto, ikon dan bingkai raster tetap gambar terpisah yang dapat dipindah atau diganti. Cutout judul berupa gambar tidak disebut teks editable. Pengecualian slide mengikuti setiap proyek, bukan selalu tiga slide terakhir.

## Isi paket

- [`SKILL.md`](skills/paparan-institusional-cinematic/SKILL.md): instruksi utama dan pemilihan mode.
- [`references/`](skills/paparan-institusional-cinematic/references): palet, pendampingan pengguna awam, sistem desain, prompt, tipografi dan QC.
- [`assets/`](skills/paparan-institusional-cinematic/assets): katalog warna, visual referensi dan background.
- [`scripts/audit_pptx.py`](skills/paparan-institusional-cinematic/scripts/audit_pptx.py): inventaris font, ukuran, teks/gambar native serta perbandingan bytes, posisi dan crop gambar pada slide pengecualian. Hash dihitung sekali per aset dalam setiap berkas. Menggunakan Python standard library.
- [`tests/`](skills/paparan-institusional-cinematic/tests): uji regresi crop, posisi, bytes gambar, pemakaian ulang hash dan perlindungan berkas masukan.

Contoh audit:

```text
python skills/paparan-institusional-cinematic/scripts/audit_pptx.py hasil.pptx --output pemeriksaan.json
python -m unittest discover -s skills/paparan-institusional-cinematic/tests -v
```

Pada perbandingan pengecualian, `image_bytes_placement_and_crop_same` harus benar; perubahan crop menghasilkan exit code 1. Audit ini belum memeriksa semua efek gambar, transform induk grup, master, font turunan atau isi slide lainnya. Pemeriksaan visual dan pembukaan file di aplikasi tujuan tetap diperlukan.

## Batas penggunaan

Skill adalah instruksi dan referensi, bukan aplikasi pembuat slide mandiri. Ketersediaan image generation, pencarian gambar, PDF dan ekspor PPTX mengikuti alat yang tersedia dalam lingkungan pengguna. Mengunggah berkas skill ke chat biasa tidak otomatis memasang kemampuan tersebut.

Adegan generatif merupakan ilustrasi AI, bukan dokumentasi kegiatan nyata. Logo, identitas resmi, sumber data dan akurasi isi tetap harus mengikuti bahan yang benar.
