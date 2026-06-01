# Alur Kerja GitHub Actions (Workflow) - Preprocessing Ulasan Steam

Dokumen ini mendeskripsikan alur kerja otomatisasi preprocessing menggunakan GitHub Actions.

## Kegunaan
Setiap kali pengembang melakukan `push` atau `pull request` ke cabang `main` atau `master`, sistem GitHub Actions secara otomatis akan:
1. Menyiapkan Virtual Machine berbasis Ubuntu.
2. Memasang Python 3.10 dan dependensi (`pandas`, `nltk`).
3. Menjalankan skrip `automate_ikhsan_setiawan.py` untuk membersihkan ulasan game.
4. Mengunggah data bersih (`steam_reviews_clean.csv`) sebagai berkas artefak GitHub.

## Konfigurasi Workflow
Detail konfigurasi alur kerja dapat dilihat di berkas:
- [.github/workflows/preprocessing.yml](../../.github/workflows/preprocessing.yml)
- [Eksperimen_SML_ikhsan_setiawan/.github/workflows/preprocessing.yml](../.github/workflows/preprocessing.yml)
- [Eksperimen_SML_ikhsan_setiawan/.workflow/preprocessing.yml](./preprocessing.yml)
