---
name: paparan-institusional-cinematic
description: Buat atau redesain paparan institusional cinematic elegan dengan tujuh pilihan palet visual, pendampingan bertahap untuk pengguna awam, visual kontekstual, dan PowerPoint berlapis dengan teks editable. Gunakan untuk gaya mewah dalam referensi dan rekonstruksi slide raster; bukan untuk video.
---

# Paparan Institusional Cinematic

Hasilkan paparan dengan kombinasi warna pilihan pengguna, aksen metalik terkendali, bingkai berkelas, fotografi/ilustrasi kontekstual dan hierarki huruf kuat. Navy–Gold adalah salah satu pilihan, bukan warna wajib. Jika diminta editable, teks/data menjadi objek native; gambar slide utuh hanya referensi visual.

## Memulai

1. Periksa pesan, lampiran, paparan yang sudah dikerjakan dalam chat, dan referensi visual terbaru. Jangan mengaku sudah membaca file/chat yang belum diakses.
2. Tentukan mode tanpa meminta pengguna mengulang konteks:
   - **Baru:** ada topik/bahan, belum ada paparan yang perlu dipertahankan.
   - **Redesain:** ada PPTX/PDF/gambar paparan, termasuk yang telah dibuat dalam chat atau diunggah bersama skill.
   - **Rekonstruksi editable:** tampilan gambar sudah disetujui, tetapi elemen dan teks perlu dipisahkan.
3. **Tampilkan `assets/katalog-7-palet.jpg` kepada pengguna di awal.** Ikuti [pendampingan](references/pilihan-warna-dan-pendampingan.md) untuk pilihan warna, brief dan persetujuan contoh; itulah sumber tunggal urutan konfirmasi. Gunakan jawaban yang sudah tersedia, jangan mengunci Navy–Gold otomatis.
4. Catat format keluaran, jumlah slide, identitas institusi, ruang lingkup perubahan, dan slide pengecualian. Jangan menjadikan pengecualian proyek sebagai aturan umum. Slide 18–20 pada contoh dipertahankan karena permintaan khusus pengguna, bukan karena selalu harus melewati tiga slide terakhir.
5. Ikuti [jalur produksi](references/produksi-dan-prompt.md#pilih-jalur-produksi) yang sesuai. Contoh untuk hasil editable harus diuji sebagai PPTX native sebelum produksi penuh; gambar generatif saja belum membuktikan font dan editabilitas.

## Panduan yang dibaca sesuai kebutuhan

- Semua mode: [pilihan warna dan pendampingan](references/pilihan-warna-dan-pendampingan.md), [sistem desain](references/sistem-desain.md), lalu lihat referensi yang relevan di `assets/`.
- Pembuatan/redesain: [produksi dan prompt](references/produksi-dan-prompt.md).
- Semua hasil editable: [tipografi dan pemeriksaan aplikasi](references/editable-dan-tipografi.md#tipografi-untuk-semua-hasil-editable). Baca bagian rekonstruksi hanya jika sumbernya raster.
- Pemeriksaan/penyerahan: [QC](references/qc.md).

Gunakan kemampuan presentasi, PDF, dan image generation yang tersedia di lingkungan saat ini; temukan alat dan baca petunjuknya bila tersedia. Ikuti pilihan aplikasi pengguna. Jangan mengunci skrip pada topik HAM, 20 slide, atau direktori komputer dari proyek contoh.

## Aturan terkunci setelah brief disepakati

- Pertahankan fakta, angka, nama, kutipan, satuan, dan sumber. Buat peta slide asal → hasil; catat pemecahan atau perpindahan, jangan menghilangkan isi diam-diam.
- Pertahankan kombinasi warna dan identitas yang disetujui. Isi menentukan ilustrasi serta susunan; jangan memaksakan satu layout untuk semua slide.
- Gunakan logo resmi asli dari pengguna/sumber resmi; jangan generate ulang logo, tanda tangan, atau identitas resmi. Jangan menambahkan simbol/landmark yang tidak relevan.
- Untuk editable: judul, isi, label dan sumber berupa teks native; tabel/chart native dengan data bila didukung. Foto, bingkai raster dan ilustrasi tetap gambar terpisah. Jelaskan batas editabilitas secara tepat.
- Kecocokan huruf mencakup bentuk, bobot, ukuran tampak, lebar, tinggi, pemenggalan baris, warna dan efek. Mengganti nama font saja tidak cukup.
- Jangan meratakan slide menjadi satu gambar lalu menyebutnya editable. Bersihkan teks lama sampai shadow/outline-nya tidak terlihat.
- Pertahankan slide yang dikecualikan dan verifikasi lagi setelah ekspor.

## Alur ringkas

Inventaris → pilihan dan brief → contoh native → produksi sesuai jenis sumber → QC → PDF/PPTX final. Rincian produksi dan aturan revisi berada di [produksi](references/produksi-dan-prompt.md); rincian konfirmasi hanya di [pendampingan](references/pilihan-warna-dan-pendampingan.md).

## Referensi tersimpan

- `assets/katalog-7-palet.jpg`: satu gambar berisi tujuh contoh penerapan warna yang digenerate; tampilkan di langkah awal. ID dan spesifikasi palet ada pada `references/palet-warna.json`. Jangan generate ulang katalog pada setiap penggunaan.
- `assets/referensi-visual-slide05.png`: visual yang disetujui; acuan bingkai, proporsi, huruf metalik dan penekanan kata.
- `assets/referensi-visual-slide17.png`: contoh enam panel dengan hero dan isi padat. Jangan menyalin isi HAM ke topik lain.
- `assets/referensi-editable-slide05.jpg`: bukti tampilan hasil ekspor PowerPoint; contoh pendekatan native, bukan identifikasi pasti font gambar generatif.
- `assets/background-master.png`: background tanpa teks untuk identitas Indonesia pada gaya contoh; adaptasi bila brief memerlukan identitas lain.

Ini skill alur kerja dengan referensi visual, bukan template resmi aplikasi atau plugin. Upload skill ke chat biasa menyediakan konteks instruksi, tidak memasang kemampuan alat secara otomatis.
