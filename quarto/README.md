# Laporan praktikum Quarto

Carol Dupino Pereira — NIM 52250051.

## File utama

- `_quarto.yml`: konfigurasi situs (dua laporan).
- `index.qmd`: beranda.
- `praktikum-var.qmd`: laporan pertemuan 12.
- `praktikum-kalman.qmd`: laporan pertemuan 13.
- `assets/`: seluruh gambar output, diperlukan saat render.
- `notebooks/`: notebook dengan jawaban dan identitas, dapat diunduh dari situs.
- `airline-passengers.csv`: data lokal yang tersedia untuk reproduksi.

## Render dan pratinjau

Pasang Quarto CLI, buka terminal di folder ini, lalu jalankan:

```sh
quarto render
quarto preview
```

Hasil HTML berada di `_site/`. QMD menampilkan kode sebagai kode sumber biasa dan menyertakan hasil notebook yang telah tersimpan; Python tidak dieksekusi saat render. Untuk menghitung ulang, jalankan notebook dan ekspor ulang laporan.

## Publikasi langsung ke Posit Connect Cloud — tanpa GitHub

```sh
quarto publish posit-connect-cloud
```

Ikuti login/otorisasi akun Posit pada browser yang dibuka. Perintah ini menerbitkan situs beserta dua laporan. Tidak diperlukan repository GitHub. Quarto akan membuat `_publish.yml` setelah publikasi berhasil. Folder ini belum dihubungkan ke akun atau tujuan publikasi tertentu.

Jika perintah `quarto` tidak ditemukan pada Windows tetapi RStudio terpasang, gunakan executable Quarto bawaan RStudio:

```powershell
& 'C:\Program Files\RStudio\resources\app\bin\quarto\bin\quarto.exe' render
& 'C:\Program Files\RStudio\resources\app\bin\quarto\bin\quarto.exe' publish posit-connect-cloud
```

Referensi resmi: https://quarto.org/docs/publishing/posit-connect-cloud.html

## Reproduksi analisis

Dependensi Python ada pada `requirements.txt`. Notebook asli dosen untuk P13 membaca Airline melalui URL, sehingga menjalankan semua sel memerlukan akses internet. Untuk penggunaan offline, salin CSV ke direktori kerja dan ubah pembacaan URL pada salinan notebook yang akan dijalankan. Materi dan kode contoh dosen pada notebook yang disertakan tidak dimodifikasi untuk deployment.

## Hasil pemeriksaan lokal

Ketiga halaman berhasil dirender dengan Quarto 1.10.18. Dua belas gambar, panel kode, rumus, tautan internal, dan unduhan notebook diperiksa tersedia. `_site/index.html` adalah halaman awal hasil HTML. Belum ada deployment ke akun cloud.
