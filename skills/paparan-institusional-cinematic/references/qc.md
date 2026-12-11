# QC dan penyerahan

## Isi

Periksa catatan keputusan pengguna: gambar katalog sudah ditampilkan atau kendalanya dijelaskan; warna dipilih/diotorisasi; perlakuan isi, gaya, visual, keluaran dan pengecualian jelas. Pada pendampingan bertahap, brief serta contoh desain telah dikonfirmasi. Jangan mengarang status persetujuan atau menganggap diam sebagai jawaban.

Bandingkan teks sumber dan hasil dengan normalisasi yang tidak menghapus makna. Periksa khusus angka, nama, istilah, pasal, tanggal, persentase, satuan, tanda negatif dan sumber. Peta asal–hasil menjelaskan slide yang dipecah/dipindah. Catatan pembicara tidak menggantikan isi yang seharusnya terlihat. Periksa data objek native beserta tampilannya.

## Visual seluruh slide

Buka seluruh halaman pada QC pertama pada ukuran yang cukup terbaca, tidak hanya sampul/contact sheet kecil. Untuk revisi, gunakan [aturan dampak perubahan](produksi-dan-prompt.md#revisi-tanpa-mengulang-pekerjaan-yang-sudah-benar); render ulang semua slide terdampak dan pastikan pemeriksaan slide lain masih valid. Periksa:

- Keluarga/bobot font, tinggi judul, lebar baris, posisi, warna dan font pengganti.
- Overflow, benturan judul/subtitle, teks menyentuh bingkai, baris terpotong dan teks lama tersisa.
- Tepi crop, halo, transparansi, foto/ikon ganda atau tertutup panel.
- Logo tidak terdistorsi; wajah, tangan, seragam dan perlengkapan masuk akal.
- Sumber/disclosure terbaca, kontras cukup dan ornamen tidak mengambil alih isi.

## Teknis

Sebelum batch, contoh native harus lolos pemeriksaan font/editabilitas. Pada setiap finalisasi, jalankan validator presentasi lingkungan bila tersedia, buka kembali PPTX, dan verifikasi jumlah slide, teks/data native, font serta pengecualian. Hash, posisi dan crop media membantu memeriksa aset yang dipertahankan; pemeriksaan itu belum mencakup semua efek, master atau isi slide.

`scripts/audit_pptx.py` mencatat font, ukuran, jumlah teks/gambar serta media. `--compare` bersama `--preserve` memeriksa bytes, posisi dan crop gambar pada slide pengecualian. `image_bytes_placement_and_crop_same` harus benar; perubahan crop membuat exit code 1. Hash dihitung sekali per media dalam setiap berkas, bukan sekali per kemunculan. Efek gambar, transform induk grup, master, akurasi isi, font turunan dan render aplikasi tetap memerlukan pemeriksaan terpisah.

```text
python scripts/audit_pptx.py hasil.pptx --output pemeriksaan.json
python scripts/audit_pptx.py hasil.pptx --compare sumber.pptx --preserve 18-20 --output pemeriksaan.json
```

Nomor 18–20 hanya contoh; gunakan daftar pengguna.

Uji regresi skrip memakai standard library: `python -m unittest discover -s tests -v` dari folder skill. Tidak memerlukan dependensi tambahan.

## Penyerahan

Simpan hasil final terpisah dari berkas kerja. Serahkan PPTX, PDF bukti tampilan dan ZIP aset jika pemisahan aset diminta; manifest teks/posisi atau catatan font dapat disertakan bila berguna. Jelaskan bagian editable, gambar terpisah dan pengecualian secara singkat. Jangan menyebut identik bila hanya pendekatan font generatif. Jangan mengaku PDF/PPTX telah diperiksa jika belum dibuka/dirender.
