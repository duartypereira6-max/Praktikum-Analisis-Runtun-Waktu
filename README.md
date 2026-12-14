# Praktikum Analisis Runtun Waktu

**Carol Dupino Pereira — NIM 52250051**  
Program Studi Sains Data, Institut Teknologi Sains Bandung.

Laporan praktikum pertemuan 12–13 tentang **Vector Autoregression (VAR)**, **State-Space**, dan **Kalman Filter**. Jawaban latihan mencakup rumus, tahapan, kode Python, grafik, perhitungan, pembahasan berdasarkan transkrip video pembelajaran, dan logbook.

## Akses cepat

- [Laporan di Posit Connect Cloud](https://connect.posit.cloud/carol/content/01a27261-5fb5-35ca-c14a-5aa3bd16d98c)
- [PDF lengkap dengan sampul, daftar isi, dan tautan akses](output/pdf/Laporan_Praktikum_12_13_Carol_Dupino_Pereira_52250051_Revisi_Tautan.pdf)
- [Buka notebook VAR di Google Colab](https://colab.research.google.com/github/duartypereira6-max/Praktikum-Analisis-Runtun-Waktu/blob/main/P12_Vector_Autoregression.ipynb)
- [Buka notebook Kalman di Google Colab](https://colab.research.google.com/github/duartypereira6-max/Praktikum-Analisis-Runtun-Waktu/blob/main/P13_State_Space_Kalman_Filter.ipynb)

## Isi repository

| File/folder | Isi |
|---|---|
| `P12_Vector_Autoregression.ipynb` | VAR tiga dan lima variabel, diagnostik, Granger, IRF, FEVD, serta evaluasi ramalan |
| `P13_State_Space_Kalman_Filter.ipynb` | Local level, filtering/smoothing, SES–Kalman, dan local linear trend dari nol |
| `airline-passengers.csv` | Salinan data Airline untuk penggunaan lokal |
| `quarto/` | Sumber situs Quarto, grafik, dan notebook unduhan |
| `output/pdf/` | PDF laporan revisi |
| `buat_quarto.py` | Ekspor notebook dan output tersimpan menjadi laporan Quarto |

Materi dan soal asli dosen dipertahankan pada notebook. Tambahan jawaban berada pada bagian latihan dan logbook. Folder backup, file sementara, serta hasil build HTML tidak disertakan dalam Git.

## Menjalankan notebook

Di Google Colab, buka salah satu tautan di atas dan jalankan sel berurutan melalui **Runtime → Run all**. Untuk menjalankan secara lokal:

```sh
python -m pip install -r quarto/requirements.txt
```

Buka notebook dengan Jupyter atau editor yang mendukung notebook Python. Dataset makroekonomi AS dan Nil tersedia melalui statsmodels. Persiapan asli P13 membaca Airline melalui URL sehingga memerlukan koneksi internet. Untuk penggunaan offline, pada salinan notebook yang dijalankan, ganti URL pembacaan Airline dengan `airline-passengers.csv` dari direktori kerja yang sesuai.

## Melihat dan menerbitkan laporan Quarto

Pasang Quarto CLI, kemudian:

```sh
cd quarto
quarto render
quarto preview
```

HTML akan dibuat di `quarto/_site/`. QMD menyertakan hasil yang tersimpan pada notebook dan menampilkan kode sebagai kode sumber; render tidak menghitung ulang Python. Jika notebook telah diubah dan dijalankan kembali, dari root repository jalankan `python buat_quarto.py` untuk memperbarui ekspor, lalu render ulang.

Untuk publikasi langsung ke Posit Connect Cloud tanpa GitHub:

```sh
cd quarto
quarto publish posit-connect-cloud
```

Ikuti login dan otorisasi akun Posit. Panduan lebih lanjut ada di [README Quarto](quarto/README.md) dan [dokumentasi resmi Quarto](https://quarto.org/docs/publishing/posit-connect-cloud.html).

## Catatan interpretasi

Kausalitas Granger menunjukkan informasi prediktif, bukan bukti sebab-akibat struktural. IRF dan FEVD ortogonal bergantung pada urutan Cholesky. Smoothing menggunakan informasi masa depan dalam sampel historis, sehingga tidak boleh diperlakukan sebagai ramalan waktu nyata. Penggunaan STL seluruh sampel pada latihan Airline merupakan analisis historis.

## Referensi pembelajaran

Penjelasan jawaban mengacu pada transkrip berjudul *Vector Auto Regression | Time Series Talk*, *Visually Explained: Kalman Filters*, dan *Why Kalman Filters Work So Well*. Tautan dosen: [video 1](https://youtu.be/IFeCIbljreY), [video 2](https://youtu.be/UQQHSbeIaB0), dan [video 3](https://youtu.be/zFmO_b05jU4). Pemetaan judul ke urutan tautan belum diverifikasi. Referensi metode dan dataset juga tercantum pada notebook.
