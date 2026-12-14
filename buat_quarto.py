from pathlib import Path
from copy import deepcopy
import base64
import contextlib
import hashlib
import io
import re
import shutil
import nbformat as nb
import yaml

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'quarto'
OUT.mkdir(exist_ok=True)
(OUT/'assets').mkdir(exist_ok=True)
(OUT/'notebooks').mkdir(exist_ok=True)

REPORTS=[('P12_Vector_Autoregression.ipynb','praktikum-var','Pertemuan 12 — Vector Autoregression'),
         ('P13_State_Space_Kalman_Filter.ipynb','praktikum-kalman','Pertemuan 13 — State-Space dan Kalman Filter')]

for filename,slug,title in REPORTS:
    p=ROOT/filename
    backup=ROOT/'backup'/filename
    backup_hash=hashlib.sha256(backup.read_bytes()).hexdigest()
    book=nb.read(p,4)
    previous=deepcopy(book)
    log=next(c for c in book.cells if c.cell_type=='code' and c.source.lstrip().startswith('logbook ='))
    log.source=log.source.replace('BELUM DIISI — lengkapi nama dan NIM','Carol Dupino Pereira / 52250051')
    capture=io.StringIO()
    with contextlib.redirect_stdout(capture):
        exec(log.source,{})
    log.outputs=[nb.v4.new_output('stream',name='stdout',text=capture.getvalue())]
    for a,b in zip(previous.cells,book.cells):
        if b is not log:
            assert a==b
    nb.validate(book)
    nb.write(book,p)
    assert backup_hash==hashlib.sha256(backup.read_bytes()).hexdigest()
    shutil.copy2(p,OUT/'notebooks'/filename)
    header={
        'title':title,
        'subtitle':'Praktikum Analisis Runtun Waktu · SDT-3329',
        'author':[{'name':'Carol Dupino Pereira','affiliation':'NIM 52250051'}],
        'date':'2026-12-14',
        'date-format':'D MMMM YYYY',
        'description':'Materi praktikum, kode, hasil analisis, pembahasan latihan, dan logbook.',
    }
    parts=['---\n'+yaml.safe_dump(header,allow_unicode=True,sort_keys=False).strip()+'\n---\n',
        '::: {.callout-note collapse="true"}\n## Tentang laporan\n\n'
        'Laporan ini menampilkan materi dan hasil yang tersimpan pada notebook, termasuk grafik, jawaban latihan, dan logbook. '
        'Materi dosen tetap dipertahankan; penjelasan tambahan ditempatkan pada jawaban latihan. '
        'Kode Python dapat dibuka pada setiap panel dan tidak dihitung ulang ketika laporan dirender. '
        'Untuk menjalankan ulang analisis, unduh notebook di bawah.\n:::\n',
        f'[Unduh notebook Python](notebooks/{filename}){{.btn .btn-outline-primary}}\n']
    image_count=0
    code_count=0
    for ci,cell in enumerate(book.cells):
        if cell.cell_type=='markdown':
            text=cell.source
            # Pemisah asli notebook bukan blok YAML tambahan dalam QMD.
            text=re.sub(r'^---\s*$', '***', text, flags=re.M)
            if ci==0:
                text=re.sub(r'^# .*\n','',text,count=1)
                text=re.sub(r'^## Notebook Praktikum.*\n','',text,count=1,flags=re.M)
            parts.append(text)
        elif cell.cell_type=='code':
            code_count+=1
            parts.append('<details class="python-code">\n<summary>Kode Python · sel '+str(code_count)+'</summary>\n\n```python\n'+cell.source.rstrip()+'\n```\n\n</details>\n')
            for oi,output in enumerate(cell.get('outputs',[])):
                if output.output_type=='error':
                    raise ValueError(f'Output error: {filename}, cell {ci}')
                data=output.get('data',{})
                if output.output_type=='stream':
                    text=output.get('text','')
                    if text.strip():
                        parts.append('```text\n'+text.rstrip()+'\n```\n')
                elif 'image/png' in data:
                    image_count+=1
                    img=f'assets/{slug}-{image_count:02}.png'
                    (OUT/img).write_bytes(base64.b64decode(data['image/png']))
                    parts.append(f'![Visualisasi {image_count} — {title}]({img}){{.analysis-figure}}\n')
                elif 'text/html' in data:
                    parts.append('::: {.table-responsive}\n'+data['text/html']+'\n:::\n')
                elif 'text/plain' in data:
                    text=data['text/plain']
                    if not text.startswith('<Figure size'):
                        parts.append('```text\n'+text.rstrip()+'\n```\n')
    (OUT/f'{slug}.qmd').write_text('\n\n'.join(parts)+'\n',encoding='utf-8')
    print(filename,': identitas terisi;',slug+'.qmd',':',image_count,'grafik,',code_count,'sel kode')

shutil.copy2(ROOT/'airline-passengers.csv',OUT/'airline-passengers.csv')
config={
 'project':{'type':'website','output-dir':'_site','render':['index.qmd','praktikum-var.qmd','praktikum-kalman.qmd'],
            'resources':['notebooks/*.ipynb','airline-passengers.csv']},
 'website':{'title':'Praktikum Runtun Waktu','navbar':{'background':'#183b4e','foreground':'#ffffff',
             'left':[{'href':'index.qmd','text':'Beranda'},{'href':'praktikum-var.qmd','text':'P12 · VAR'},{'href':'praktikum-kalman.qmd','text':'P13 · Kalman'}]},
            'page-footer':{'left':'Carol Dupino Pereira · NIM 52250051','right':'Analisis Runtun Waktu · Praktikum 12–13'},'search':True},
 'lang':'id',
 'format':{'html':{'theme':'cosmo','css':'styles.css','toc':True,'toc-depth':4,'toc-title':'Daftar isi',
                   'anchor-sections':True,'code-copy':True,'smooth-scroll':True,'html-math-method':'mathjax',
                   'link-external-newwindow':True}},
 'execute':{'enabled':False}
}
(OUT/'_quarto.yml').write_text(yaml.safe_dump(config,allow_unicode=True,sort_keys=False),encoding='utf-8')
(OUT/'index.qmd').write_text('''---
title: "Praktikum Analisis Runtun Waktu"
subtitle: "Vector Autoregression · State-Space · Kalman Filter"
author:
  - name: Carol Dupino Pereira
    affiliation: NIM 52250051
date: 2026-12-14
date-format: D MMMM YYYY
toc: false
---

::: {.intro}
Laporan praktikum pertemuan 12 dan 13 untuk mata kuliah **Analisis Runtun Waktu (SDT-3329)**. Setiap laporan mencakup materi dosen, kode dan hasil analisis, jawaban latihan dengan rumus serta tahapan, pembahasan berdasarkan transkrip video, dan logbook.
:::

## Pilih laporan

::: {.grid}
::: {.g-col-12 .g-col-md-6}
::: {.report-card}
### Pertemuan 12 · VAR

Hubungan pertumbuhan PDB, konsumsi, dan investasi: stasioneritas, pemilihan lag, Granger, IRF, FEVD, evaluasi ramalan, diagnostik residu, dan perluasan model.

[Baca laporan VAR](praktikum-var.qmd){.btn .btn-primary}

[Unduh notebook P12](notebooks/P12_Vector_Autoregression.ipynb)
:::
:::

::: {.g-col-12 .g-col-md-6}
::: {.report-card}
### Pertemuan 13 · Kalman

State tersembunyi, filtering dan smoothing, data hilang, ramalan debit Nil, kesetaraan SES–Kalman, serta local linear trend pada log Airline.

[Baca laporan Kalman](praktikum-kalman.qmd){.btn .btn-primary}

[Unduh notebook P13](notebooks/P13_State_Space_Kalman_Filter.ipynb)
:::
:::
:::

## Identitas praktikan

| Keterangan | Isi |
|---|---|
| Nama | Carol Dupino Pereira |
| NIM | 52250051 |
| Mata kuliah | Analisis Runtun Waktu |
| Pertemuan | 12 dan 13 |
| Tanggal pada logbook | 14 Desember 2026 |

## Bahan pembelajaran

Penjelasan jawaban mengacu pada transkrip **Vector Auto Regression | Time Series Talk**, **Visually Explained: Kalman Filters**, dan **Why Kalman Filters Work So Well** yang disertakan bersama praktikum. Hubungan dengan konsep video dan batas interpretasi hasil dijelaskan pada tiap jawaban latihan.

Ketiga tautan video dari dosen: [video 1](https://youtu.be/IFeCIbljreY), [video 2](https://youtu.be/UQQHSbeIaB0), dan [video 3](https://youtu.be/zFmO_b05jU4). Pemetaan judul ke urutan tautan belum diverifikasi; pembahasan mengacu pada judul transkrip lokal.

## Membaca hasil

Rumus, tabel, dan grafik disajikan bersama interpretasi. Panel **Kode Python** dapat dibuka untuk melihat implementasi. Hasil berasal dari output notebook yang telah tersimpan; merender situs tidak menjalankan ulang perhitungan Python. Notebook unduhan disertakan untuk reproduksi analisis.
''',encoding='utf-8')
(OUT/'styles.css').write_text('''body { color: #21333e; line-height: 1.75; }
h1,h2,h3,h4 { color: #183b4e; }
h2 { margin-top: 2.8rem; padding-bottom: .45rem; border-bottom: 1px solid #dbe4e9; }
.quarto-title-block .quarto-title-banner { background: #f1f6f8; }
.intro { font-size: 1.15rem; max-width: 76ch; margin: 1.5rem 0 2.5rem; }
.report-card { border: 1px solid #dbe4e9; border-radius: 10px; padding: 1.5rem; height: 100%; background: #f8fafb; }
.report-card h3 { margin-top: 0; }
.python-code { margin: 1.5rem 0 1rem; border: 1px solid #dbe4e9; border-radius: 7px; padding: .7rem 1rem; }
.python-code summary { cursor: pointer; font-weight: 600; color: #25617c; }
.python-code[open] summary { margin-bottom: .8rem; }
pre { font-size: .84rem; }
.math.display { overflow-x: auto; padding: .6rem 0; }
.analysis-figure { max-width: 100%; height: auto; }
figcaption { color: #5b6d78; font-size: .9rem; text-align: center; }
table { font-size: .94rem; }
.table-responsive { overflow-x: auto; }
@media (max-width: 767px) { body { line-height: 1.65; } .report-card { margin-bottom: 1rem; } }
''',encoding='utf-8')
(OUT/'requirements.txt').write_text('''# Untuk menjalankan ulang notebook; render situs statis tidak memerlukan Python.
numpy
pandas
matplotlib
seaborn
statsmodels
scipy
nbformat
ipykernel
''',encoding='utf-8')
(OUT/'.gitignore').write_text('_site/\n.quarto/\n',encoding='utf-8')
(OUT/'README.md').write_text('''# Laporan praktikum Quarto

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
& 'C:\\Program Files\\RStudio\\resources\\app\\bin\\quarto\\bin\\quarto.exe' render
& 'C:\\Program Files\\RStudio\\resources\\app\\bin\\quarto\\bin\\quarto.exe' publish posit-connect-cloud
```

Referensi resmi: https://quarto.org/docs/publishing/posit-connect-cloud.html

## Reproduksi analisis

Dependensi Python ada pada `requirements.txt`. Notebook asli dosen untuk P13 membaca Airline melalui URL, sehingga menjalankan semua sel memerlukan akses internet. Untuk penggunaan offline, salin CSV ke direktori kerja dan ubah pembacaan URL pada salinan notebook yang akan dijalankan. Materi dan kode contoh dosen pada notebook yang disertakan tidak dimodifikasi untuk deployment.
''',encoding='utf-8')
print('Paket Quarto tersedia:',OUT)
