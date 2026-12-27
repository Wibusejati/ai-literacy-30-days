# Project 1: Document Summarizer

Skrip sederhana untuk membaca file `.txt` dan `.pdf` dari folder `input/`, mengekstrak hingga 5 poin penting, lalu menyimpannya ke folder `output/` dalam format Markdown (`.md`) dan CSV (`.csv`).

## Cara Kerja

1. `main.py` memindai semua file `.txt` dan `.pdf` di folder `input/`.
2. Teks dibaca dari file `.txt` (UTF-8) atau diekstrak per halaman dari file `.pdf` menggunakan `pypdf.PdfReader`.
3. Kalimat diberi skor berdasarkan frekuensi kemunculan kata (di luar *stopwords* umum), lalu 5 kalimat teratas diambil sesuai urutan aslinya di dokumen.
4. Hasil disimpan ke `output/<nama_file>_summary.md` dan `output/<nama_file>_summary.csv`.

## Instalasi

```bash
pip install -r requirements.txt
```

## Cara Menjalankan

1. Masukkan file `.txt` atau `.pdf` ke folder `input/`.
2. Jalankan skrip:

```bash
python main.py
```

3. Cek hasil ringkasan di folder `output/`.
