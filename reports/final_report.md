# Laporan Akhir Analisis Pembatalan Reservasi Hotel

**Mata Kuliah:** Teknik Sampling dan Data Wrangling — S1 Sains Data, ITS  
**Tim Penyusun:** Elmecca Adisti Naula Mumtaz (`5052251001`) & Hanun Naila Zahra (`5052251021`)

---

## 1. Pendahuluan & Tujuan Analisis

Tingkat pembatalan reservasi yang tinggi menjadi salah satu tantangan operasional utama di industri perhotelan karena memengaruhi proyeksi okupansi, strategi penetapan harga (*revenue management*), dan alokasi sumber daya. Proyek ini menerapkan alur *data wrangling* yang terstruktur dan dapat direproduksi (*reproducible*) terhadap data pemesanan **Resort Hotel** (`H1.csv`, `40.060` baris) dan **City Hotel** (`H2.csv`, `79.330` baris) dengan total `119.390` reservasi.

Analisis difokuskan untuk menjawab pertanyaan utama mengenai faktor-faktor yang berkaitan dengan pembatalan reservasi hotel melalui tiga pertanyaan bisnis: perbedaan tingkat pembatalan berdasarkan tipe hotel (BQ1), pola hubungan jarak waktu pemesanan atau `lead_time` terhadap pembatalan (BQ2), serta keterkaitan segmen pasar (`market_segment`) dan jenis deposit (`deposit_type`) terhadap risiko pembatalan (BQ3).

---

## 2. Audit Kualitas Data & Pipeline Pembersihan

Pada tahap *profiling* awal, dataset gabungan mencatat tingkat kelengkapan (*completeness*) sebesar **96,61%** dengan total `129.425` sel kosong (`3,39%`) serta tingkat keunikan (*uniqueness*) sebesar **73,20%**. Beberapa permasalahan kualitas data yang ditemukan dan ditangani pada tahap *cleaning* meliputi:

- **Nilai Kosong (*Missing Values*):** Kolom `company` memiliki tingkat kekosongan ekstrem sebesar `94,31%`, sehingga dikonversi menjadi fitur indikator biner `is_company` lalu kolom asalnya dihapus. Kolom `country` (`488` kosong) diisi dengan kategori `"Unknown"`, `children` (`4` kosong) diimputasi menggunakan nilai median (`0`), dan `agent` yang kosong diisi dengan `-1`.
- **Standardisasi & Validitas Nilai:** Kode negara `CN` (`1.279` baris) diseragamkan ke format ISO tiga huruf `CHN` (`999` baris yang sudah ada). Satu nilai harga rata-rata harian (`adr`) negatif (`-6,38`) diubah menjadi `NaN`, sedangkan kolom `reservation_status_date` dikonversi ke tipe `datetime64`.
- **Penanganan Duplikat & Outlier:** Baris duplikat eksak tidak langsung dihapus melainkan ditandai melalui kolom `is_exact_duplicate`, karena dalam konteks reservasi hotel entri identik dapat merepresentasikan pemesanan kamar dalam jumlah banyak oleh grup atau agen perjalanan yang sama. Demikian pula, `180` baris dengan nol tamu (`adults=0, children=0, babies=0`) dan nilai ekstrem pada `adr` (maksimum `5.400`), `lead_time` (maksimum `737` hari), serta `days_in_waiting_list` (maksimum `391` hari) tetap dipertahankan untuk menjaga keutuhan analisis sensitivitas.

Seluruh aturan skema, rentang nilai non-negatif, integritas struktural, dan konsistensi tipe data kemudian diverifikasi kembali menggunakan rangkaian pemeriksaan otomatis (`D1–D7`) hingga seluruh pemeriksaan berstatus `PASS`.

---

## 3. Temuan Utama Analisis Eksploratif

### 3.1 Perbedaan Berdasarkan Tipe Hotel (BQ1)
Terdapat kesenjangan yang jelas antara kedua jenis properti. **City Hotel** menangani volume pemesanan hampir dua kali lipat lebih besar (`79.330` reservasi) sekaligus mencatat tingkat pembatalan sebesar **41,73%**. Sebaliknya, **Resort Hotel** mencatat `40.060` reservasi dengan tingkat pembatalan yang jauh lebih rendah, yaitu **27,76%**. Selisih hampir `14` poin persentase ini mengindikasikan bahwa karakteristik tamu hotel perkotaan—yang cenderung lebih fleksibel dalam membandingkan harga dan jadwal—memiliki kerentanan pembatalan yang lebih tinggi dibandingkan tamu resor yang umumnya merencanakan perjalanan liburan lebih spesifik.

### 3.2 Hubungan Jarak Waktu Pemesanan (`lead_time`) dengan Pembatalan (BQ2)
Pengelompokan `lead_time` ke dalam enam interval kronologis menunjukkan pola kenaikan pembatalan yang konsisten dan monoton. Pemesanan jangka pendek (`0–7 hari` sebelum kedatangan, `19.746` reservasi) hanya memiliki tingkat pembatalan **9,63%**. Angka ini melonjak menjadi **27,86%** pada rentang `8–30 hari` (`18.960` reservasi), **37,70%** pada `31–90 hari` (`29.553` reservasi), **44,71%** pada `91–180 hari` (`26.439` reservasi), dan **55,45%** pada `181–365 hari` (`21.544` reservasi). Pada kelompok pemesanan lebih dari setahun (`>365 hari`, `3.148` reservasi), tingkat pembatalan mencapai puncaknya di angka **67,66%**. Semakin jauh jarak antara tanggal pemesanan dan tanggal kedatangan, semakin besar peluang terjadinya perubahan rencana dari pihak tamu.

### 3.3 Pengaruh Segmen Pasar & Jenis Deposit (BQ3)
Berdasarkan segmen pasar, `Online TA` menyumbang volume reservasi terbesar (`56.477` reservasi dengan `20.739` pembatalan atau **36,72%**), diikuti `Offline TA/TO` (`24.219` reservasi, **34,32%**) dan `Groups` (`19.811` reservasi) yang justru memiliki tingkat pembatalan tertinggi di antara segmen utama sebesar **61,06%** (`12.097` pembatalan). Sebaliknya, pemesanan langsung (`Direct`, `12.606` reservasi) dan korporasi (`Corporate`, `5.295` reservasi) jauh lebih stabil dengan tingkat pembatalan masing-masing **15,34%** dan **18,73%**. Segmen minoritas seperti `Complementary` (`743` reservasi, **13,06%**), `Aviation` (`237` reservasi, **21,94%**), dan `Undefined` (`2` reservasi, **100,0%**) memiliki proporsi volume yang sangat kecil.

Dari sisi jenis deposit, mayoritas mutlak reservasi menggunakan skema `No Deposit` (`104.641` reservasi) dengan tingkat pembatalan **28,38%** (`29.694` pembatalan), sedangkan `Refundable` hanya berjumlah `162` reservasi dengan tingkat pembatalan **22,22%**. Temuan paling kontras muncul pada kategori **`Non Refund`**: dari `14.587` reservasi, sebanyak `14.494` di antaranya berakhir dibatalkan (**99,36%**).

Penelusuran interaksi silang antara segmen pasar dan jenis deposit menjelaskan anomali tersebut. Tingkat pembatalan ekstrem pada `Non Refund` terjadi hampir merata di seluruh segmen utama—mencapai **99,94%** pada `Offline TA/TO`, **99,32%** pada `Groups`, **94,64%** pada `Online TA`, **93,41%** pada `Corporate`, dan **84,21%** pada `Direct`. Sebaliknya, ketika transaksi yang sama menggunakan skema `No Deposit`, tingkat pembatalan `Groups` turun menjadi **28,3%** dan `Offline TA/TO` turun menjadi **17,2%**. Pola ini mengindikasikan bahwa kebijakan `Non Refund` dalam dataset bukan sekadar instrumen penahan pembatalan dari sisi tamu, melainkan kemungkinan besar berkaitan dengan pencatatan blok reservasi berisiko tinggi, pembatalan massal oleh agen/grup, atau mekanisme administratif pada sistem pemesanan.

---

## 4. Analisis Sensitivitas terhadap Duplikat Eksak

Untuk menguji apakah keberadaan baris duplikat eksak memengaruhi kesimpulan utama, dilakukan simulasi penghapusan duplikat penuh pada dataset bersih. Hasilnya menunjukkan penurunan volume dan tingkat pembatalan yang signifikan terutama pada segmen pemesanan massal:

- **Berdasarkan Tipe Hotel:** Tingkat pembatalan `City Hotel` turun **-11,69 poin persentase** dari `41,73%` (`79.330` baris) menjadi `30,04%` (`53.428` baris), sedangkan `Resort Hotel` turun **-4,28 poin persentase** dari `27,76%` (`40.060` baris) menjadi `23,48%` (`33.964` baris).
- **Berdasarkan Segmen Pasar:** Dampak paling tajam terlihat pada `Groups` yang turun **-34,05 poin persentase** (dari `61,06%` pada `19.811` baris menjadi `27,01%` pada `4.942` baris) serta `Offline TA/TO` yang turun **-19,46 poin persentase** (dari `34,32%` pada `24.219` baris menjadi `14,85%` pada `13.889` baris). Sementara itu, `Online TA` relatif stabil dengan penurunan hanya **-1,37 poin persentase** (`36,72%` menjadi `35,35%`).
- **Berdasarkan Jenis Deposit:** Sebagian besar entri `Non Refund` ternyata merupakan baris duplikat (`14.587` turun menjadi `1.038` baris), meski tingkat pembatalannya tetap sangat tinggi di angka **94,70%** (`-4,66` poin persentase).

Temuan ini menegaskan keputusan untuk **mempertahankan duplikat eksak dengan penandaan (`is_exact_duplicate`)** sudah tepat: menghapusnya secara membabi buta akan menghilangkan sinyal pembatalan massal pada segmen grup dan agen luring, sedangkan menyimpannya tanpa penandaan akan menyamarkan perbedaan perilaku antara pemesanan individu dan pemesanan blok.

---

## 5. Kesimpulan & Rekomendasi

Pembatalan reservasi hotel paling kuat berkaitan dengan kombinasi **lokasi properti (City Hotel)**, **jarak waktu pemesanan yang panjang (`lead_time > 90 hari`)**, serta **transaksi segmen `Groups` dan `Offline TA/TO` yang tercatat dengan skema `Non Refund`**. Berdasarkan temuan ini, manajemen hotel disarankan untuk:

1. **Menerapkan *overbooking* terukur dan konfirmasi berkala** pada reservasi dengan `lead_time` di atas `90` hari, terutama di City Hotel.
2. **Mengaudit alur pencatatan `Non Refund`** bersama mitra `Offline TA/TO` dan `Groups` untuk membedakan apakah tingginya pembatalan disebabkan oleh pemesanan tentatif (*tentative block*) atau kendala pembayaran di sistem.
3. **Memprioritaskan kanal `Direct` dan `Corporate`** melalui program retensi atau insentif pemesanan langsung, karena kedua segmen ini terbukti memiliki tingkat realisasi kedatangan tertinggi (`>81%`).
