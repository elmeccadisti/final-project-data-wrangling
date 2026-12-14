# Advanced Data Wrangling: From Raw Data to Reproducible Data Products

**Final Project — Teknik Sampling dan Data Wrangling**  
Departemen Sains Data, Institut Teknologi Sepuluh Nopember (ITS)

- **Anggota Kelompok:**
  - Elmecca Adisti Naula Mumtaz (`5052251001`)
  - Hanun Naila Zahra (`5052251021`)
- **Repositori GitHub:** [elmeccadisti/final-project-data-wrangling](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Felmeccadisti%2Ffinal-project-data-wrangling)
- **Publikasi Kaggle Notebook:** `[Tambahkan URL Kaggle Notebook setelah dipublikasikan]`

---

## 1. Ringkasan Proyek & Pertanyaan Analitis

Proyek ini mengimplementasikan pipeline *data wrangling* end-to-end pada dataset **Hotel Booking Demand** (`H1.csv` untuk Resort Hotel dan `H2.csv` untuk City Hotel, total `119.390` baris reservasi) untuk menjawab pertanyaan utama:

> **Pertanyaan Utama:** Faktor-faktor apa saja yang berkaitan dengan pembatalan reservasi hotel?

Pertanyaan tersebut diturunkan menjadi tiga *Business Questions* (BQ):
1. **BQ1 (Tipe Hotel):** Bagaimana perbedaan tingkat pembatalan reservasi antara City Hotel dan Resort Hotel?
2. **BQ2 (Lead Time):** Bagaimana hubungan antara jarak waktu pemesanan (`lead_time`) dan tingkat pembatalan reservasi hotel?
3. **BQ3 (Segmen Pasar & Deposit):** Bagaimana hubungan antara segmen pasar (`market_segment`) dan jenis deposit (`deposit_type`) dengan tingkat pembatalan reservasi?

---

## 2. Struktur Repositori

```text
final-project-data-wrangling/
├── data/
│   ├── raw/                     # Dataset mentah (H1.csv, H2.csv, hotels.csv)
│   └── processed/               # Dataset bersih & tabel agregasi hasil wrangling
├── figures/                     # Grafik kualitas data (Task B) & visualisasi EDA (Task E)
├── notebooks/
│   ├── 01_task_a_acquisition.ipynb
│   ├── 02_task_b_profiling_quality.ipynb
│   ├── 03_task_c_cleaning_transformation.ipynb
│   ├── 04_task_d_validation.ipynb
│   ├── 04_part2_eda.ipynb
│   └── 05_kaggle_publication.ipynb
├── reports/
│   ├── final_report.md          # Laporan akhir analisis & temuan
│   ├── quality_issue_log.csv    # Log temuan kualitas data (Task B)
│   └── validation_results.csv   # Hasil validasi otomatis D1–D7 (Task D)
├── src/
│   ├── __init__.py
│   ├── cleaning.py              # Pipeline pembersihan & penanganan missing values
│   ├── transformation.py        # Binning lead_time & fungsi agregasi
│   ├── validation.py            # Fungsi validasi & metrik kualitas data
│   └── visualization.py         # Helper visualisasi standar
├── README.md
└── requirements.txt
```

---

## 3. Sumber Data

Dataset berasal dari repositori dataset perkuliahan berbasis Hotel Booking Demand:
- **Resort Hotel (`H1.csv` — 40.060 baris):** [Raw GitHub URL](https://raw.githubusercontent.com/neni1705/FinalProject_DataWrangling-DS-ITS/488de37a5a559275194d62baa48812ce69d2307c/Dataset/Hotel%20dataset/H1.csv)
- **City Hotel (`H2.csv` — 79.330 baris):** [Raw GitHub URL](https://raw.githubusercontent.com/neni1705/FinalProject_DataWrangling-DS-ITS/488de37a5a559275194d62baa48812ce69d2307c/Dataset/Hotel%20dataset/H2.csv)
- **Combined (`hotels.csv` — 119.390 baris):** [Raw GitHub URL](https://raw.githubusercontent.com/neni1705/FinalProject_DataWrangling-DS-ITS/488de37a5a559275194d62baa48812ce69d2307c/Dataset/Hotel%20dataset/hotels.csv)

---

## 4. Cara Menjalankan & Reproduksibilitas

1. **Clone repositori:**
   ```bash
   git clone https://github.com/elmeccadisti/final-project-data-wrangling.git
   cd final-project-data-wrangling
   ```
2. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Jalankan notebook secara berurutan** dari folder `notebooks/` (menggunakan path relatif `../data/`, `../reports/`, `../figures/`), atau impor modul dari `src/` secara langsung:
   ```python
   import pandas as pd
   from src.cleaning import preprocess_hotel_data
   from src.transformation import add_lead_time_group, cancellation_summary
   from src.validation import calculate_quality_metrics
   ```

---

## 5. Ringkasan Temuan Utama

- **Kualitas Data & Cleaning:** Dataset gabungan memiliki kelengkapan awal **96,61%** (`129.425` sel kosong, didominasi kolom `company` sebesar `94,31%` yang diubah menjadi indikator biner `is_company`) dan keunikan **73,20%**. Nilai `country` (`CN` → `CHN`, missing → `"Unknown"`), `children` (`4` missing → median `0`), `adr < 0` (`1` baris `-6,38` → `NaN`), dan `reservation_status_date` (`datetime64`) dibersihkan tanpa menghapus baris duplikat eksak (ditandai dengan `is_exact_duplicate`).
- **Tipe Hotel (BQ1):** **City Hotel** memiliki tingkat pembatalan jauh lebih tinggi (**41,73%** dari `79.330` reservasi) dibanding **Resort Hotel** (**27,76%** dari `40.060` reservasi).
- **Lead Time (BQ2):** Tingkat pembatalan meningkat monoton seiring lamanya waktu tunggu pemesanan, dari **9,63%** (`0–7 hari`) menjadi **67,66%** (`>365 hari`).
- **Segmen Pasar & Jenis Deposit (BQ3):** Secara agregat, segmen `Groups` mencatat pembatalan tertinggi (**61,06%**), diikuti `Online TA` (**36,72%**) dan `Offline TA/TO` (**34,32%**). Namun, anomali terbesar berasal dari tipe deposit **`Non Refund`** yang memiliki tingkat pembatalan **99,36%** (`14.494` dari `14.587` reservasi), jauh di atas `No Deposit` (**28,38%**) dan `Refundable` (**22,22%**).
- **Analisis Sensitivitas Duplikat:** Jika duplikat eksak dihapus, tingkat pembatalan `Groups` turun drastis sebesar **-34,05 poin persentase** (dari `61,06%` menjadi `27,01%`) dan `Offline TA/TO` turun **-19,46 poin persentase** (dari `34,32%` menjadi `14,85%`), membuktikan bahwa entri berulang/grup memiliki pengaruh besar terhadap angka pembatalan mentah.

---

## 6. Kontribusi Anggota

- **Elmecca Adisti Naula Mumtaz (`5052251001`):** Akuisisi & integrasi data (Task A), pipeline pembersihan & transformasi (Task C), pengembangan modul `src/`, visualisasi & interpretasi EDA (Task E), serta penyusunan dokumentasi akhir & publikasi Kaggle (Task F).
- **Hanun Naila Zahra (`5052251021`):** Profiling & audit kualitas data (Task B), perancangan dan eksekusi validasi kualitas data D1–D7 (Task D), analisis sensitivitas, serta penyusunan laporan akhir dan materi presentasi (Task F).

---

## 7. Pernyataan Penggunaan AI (*Academic Integrity Disclosure*)

Sesuai ketentuan integritas akademik mata kuliah, proyek ini memanfaatkan asisten AI generatif sebagai alat bantu pendukung untuk peninjauan *debugging* kode Python/Matplotlib, perapian struktur modul `src/`, serta penyuntingan dokumentasi dan laporan. Seluruh logika analisis, verifikasi metrik, keputusan pembersihan data, serta interpretasi hasil tetap diperiksa, dijalankan, dan dipertanggungjawabkan sepenuhnya oleh anggota kelompok.
