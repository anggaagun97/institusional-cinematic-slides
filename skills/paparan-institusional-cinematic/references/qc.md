# QC dan penyerahan

## Isi

Periksa catatan keputusan pengguna: gambar katalog sudah ditampilkan atau kendalanya dijelaskan; warna dipilih/diotorisasi; perlakuan isi, gaya, visual, keluaran dan pengecualian jelas. Pada pendampingan bertahap, brief serta contoh desain telah dikonfirmasi. Jangan mengarang status persetujuan atau menganggap diam sebagai jawaban.

Bandingkan teks sumber dan hasil dengan normalisasi yang tidak menghapus makna. Periksa khusus angka, nama, istilah, pasal, tanggal, persentase, satuan, tanda negatif dan sumber. Peta asal–hasil menjelaskan slide yang dipecah/dipindah. Catatan pembicara tidak menggantikan isi yang seharusnya terlihat. Periksa data objek native beserta tampilannya.

## Visual seluruh slide

Buka seluruh halaman pada ukuran yang cukup terbaca, tidak hanya sampul/contact sheet kecil. Periksa:

- Keluarga/bobot font, tinggi judul, lebar baris, posisi, warna dan font pengganti.
- Overflow, benturan judul/subtitle, teks menyentuh bingkai, baris terpotong dan teks lama tersisa.
- Tepi crop, halo, transparansi, foto/ikon ganda atau tertutup panel.
- Logo tidak terdistorsi; wajah, tangan, seragam dan perlengkapan masuk akal.
- Sumber/disclosure terbaca, kontras cukup dan ornamen tidak mengambil alih isi.

## Teknis

Jalankan validator presentasi lingkungan bila tersedia, lalu buka kembali PPTX. Verifikasi jumlah slide, teks/data native, font dan pengecualian. Hash media pada slide raster yang dikecualikan membantu membuktikan aset tetap sama; periksa juga ukuran/posisi tampilannya.

`scripts/audit_pptx.py` mencatat font, ukuran, jumlah teks/gambar dan media per slide. `--compare` bersama `--preserve` memeriksa media pada slide pengecualian. Ini bukan bukti mutu visual, akurasi isi atau keberhasilan rendering PowerPoint.

```text
python scripts/audit_pptx.py hasil.pptx --output pemeriksaan.json
python scripts/audit_pptx.py hasil.pptx --compare sumber.pptx --preserve 18-20 --output pemeriksaan.json
```

Nomor 18–20 hanya contoh; gunakan daftar pengguna.

## Penyerahan

Simpan hasil final terpisah dari berkas kerja. Serahkan PPTX, PDF bukti tampilan dan ZIP aset jika pemisahan aset diminta; manifest teks/posisi atau catatan font dapat disertakan bila berguna. Jelaskan bagian editable, gambar terpisah dan pengecualian secara singkat. Jangan menyebut identik bila hanya pendekatan font generatif. Jangan mengaku PDF/PPTX telah diperiksa jika belum dibuka/dirender.
