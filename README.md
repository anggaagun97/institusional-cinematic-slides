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

Skill akan mendeteksi paparan baru, redesain, atau rekonstruksi editable; menampilkan katalog warna; memandu keputusan dalam kelompok kecil; lalu menawarkan contoh sampul dan satu slide isi sebelum produksi penuh. Jika pengguna meminta langsung diselesaikan atau menyerahkan keputusan kepada agen, ikuti arahan tersebut.

## Alur produksi

Inventaris isi → pilihan warna dan brief → contoh desain → visual per slide → background bersama dan pemisahan aset → susunan berlapis serta pencocokan font → pemeriksaan seluruh slide/PDF → ekspor dan pemeriksaan ulang PPTX.

Teks, label, sumber, tabel dan chart menggunakan objek native sesuai dukungan alat. Foto, ikon dan bingkai raster tetap gambar terpisah yang dapat dipindah atau diganti. Cutout judul berupa gambar tidak disebut teks editable. Pengecualian slide mengikuti setiap proyek, bukan selalu tiga slide terakhir.

## Isi paket

- [`SKILL.md`](skills/paparan-institusional-cinematic/SKILL.md): instruksi utama dan pemilihan mode.
- [`references/`](skills/paparan-institusional-cinematic/references): palet, pendampingan pengguna awam, sistem desain, prompt, tipografi dan QC.
- [`assets/`](skills/paparan-institusional-cinematic/assets): katalog warna, visual referensi dan background.
- [`scripts/audit_pptx.py`](skills/paparan-institusional-cinematic/scripts/audit_pptx.py): inventaris font, ukuran, teks/gambar native serta perbandingan media pada slide pengecualian. Menggunakan Python standard library.

Contoh audit:

```text
python skills/paparan-institusional-cinematic/scripts/audit_pptx.py hasil.pptx --output pemeriksaan.json
```

Audit struktur tidak menggantikan pemeriksaan visual atau pembukaan file di PowerPoint.

## Batas penggunaan

Skill adalah instruksi dan referensi, bukan aplikasi pembuat slide mandiri. Ketersediaan image generation, pencarian gambar, PDF dan ekspor PPTX mengikuti alat yang tersedia dalam lingkungan pengguna. Mengunggah berkas skill ke chat biasa tidak otomatis memasang kemampuan tersebut.

Adegan generatif merupakan ilustrasi AI, bukan dokumentasi kegiatan nyata. Logo, identitas resmi, sumber data dan akurasi isi tetap harus mengikuti bahan yang benar.
