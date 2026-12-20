# CHANGELOG — Revisi Laporan KP

Berkas asli: `C:\Users\USER\Downloads\Josjis.docx` (tidak ditimpa).
Berkas hasil revisi: `Laporan_KP_Revisi.docx` dan `Laporan_KP_Revisi.pdf`.

---

## 1. Perubahan per Bagian / Bab

### Bagian Awal (Front Matter)
- **Penghapusan Lembar Persetujuan**: Halaman *Lembar Persetujuan* dikeluarkan dari `Laporan_KP_Revisi.docx` karena duplikat dengan *Halaman Pengesahan* dan tidak terdaftar di Daftar Isi. (Dapat dipulihkan dari `Josjis.docx` bila diperlukan).
- **Penomoran Halaman**: Bagian Awal menggunakan angka Romawi kecil (`ii` pada *Halaman Pengesahan*; halaman sampul tidak menampilkan nomor halaman). *Section break (Next Page)* ditambahkan sebelum **BAB I** sehingga penomoran Arab dimulai dari `1` pada halaman pertama BAB I hingga Lampiran.
- **Otomatisasi Daftar & Rujukan Silang**: *Daftar Isi*, *Daftar Gambar*, *Daftar Tabel*, dan *Daftar Lampiran* menggunakan field Word otomatis (`TOC` dan `SEQ` untuk *Gambar* serta *Tabel*, dengan hyperlink `\h`). Judul lampiran memakai style khusus `LampiranJudul`.
- **Kata Pengantar**: Menghapus pengulangan ucapan terima kasih kepada Ibu Kurnia Lutfi Astuti, S.Si., M.M. pada paragraf ketiga.
- **Daftar Istilah**: Menghapus entri `CRISP-DM`; menambahkan `DSRM`, `DeLone dan McLean`, `KPI`, `pandas`, `pytest`, dan `AppTest`.
- **Abstrak & Abstract**: Ditulis ulang secara lengkap (maks. 250 kata, 5 kata kunci) mengikuti alur latar belakang → tujuan → metode DSRM → hasil → simpulan dengan angka final dashboard.

### BAB I – Pendahuluan
- **1.1 Latar Belakang**: Menambah alasan pemilihan PDRB di paragraf 1; menyatakan masalah secara eksplisit di paragraf 2 beserta sitasi kesulitan pembaca terhadap tabel statis (`Shemy, 2022`; `Phan et al., 2023`; `Oktaviarini et al., 2024`); memaparkan solusi dashboard interaktif dan kelebihannya (`Jusoh et al., 2024`; `Kobi, 2024`); membandingkan perangkat BI (`Patel, 2023`) serta alasan pemilihan Python dan Streamlit (`Karudin et al., 2025`); menegaskan bahwa dashboard bertujuan menyajikan kondisi dan struktur PDRB, bukan mengevaluasi kinerja Pemkab.
- **1.2 Tujuan**: Tujuan Umum disatukan menjadi **1 kalimat**; Tujuan Khusus tetap **3 poin**.
- **1.3 Manfaat**: Mengisi placeholder `//` untuk tiga kelompok penerima manfaat (Mahasiswa, BPS Kabupaten Sukoharjo, Masyarakat dan Akademisi).
- **1.4 Waktu Pelaksanaan**: Menyesuaikan rujukan jadwal ke Sub-bab **3.4**.

### BAB II – Tinjauan Pustaka
- Menghapus placeholder `2.1 //` dan seluruh teori `CRISP-DM` (`Shimaoka et al., 2024`).
- Menyusun ulang menjadi 6 sub-bab terstruktur:
  - **2.1** PDRB Menurut Lapangan Usaha (definisi, 3 pendekatan, ADHB/ADHK 2010, 17 lapangan usaha).
  - **2.2** Indikator Analisis PDRB dan KPI Dashboard (konsep KPI/scorecard + rumus bernomor `(2.1)`–`(2.7)` beserta sumber resmi BPS/literatur).
  - **2.3** Visualisasi Data dan Dashboard Interaktif (pengertian, manfaat, tools, kesesuaian jenis grafik).
  - **2.4** Ekosistem Python, pandas, Plotly, Streamlit, GitHub, dan Streamlit Community Cloud.
  - **2.5** Design Science Research Methodology (DSRM) secara ringkas (`Peffers et al., 2007`).
  - **2.6** Pengujian Perangkat Lunak (`pytest`, `AppTest`) dan Model Kesuksesan Sistem Informasi (`DeLone & McLean, 1992`, `2003`; `Rieg, 2025`; `Almasi et al., 2023`).

### BAB III – Metode Pelaksanaan KP
- **3.1**: Dipertahankan (Gambaran Umum Lokasi KP dan Aktivitas KP).
- **3.2**: Menjelaskan jumlah & jenis data (data sekunder PDRB dengan metode dokumen; observasi & kuesioner sebagai data primer), memperbarui `Tabel 3.1`, menghapus komentar `//`.
- **3.3**: Mengganti metode analisis ke **DSRM** (alasan pemilihan + 6 tahap berurutan); menyertakan sketsa wireframe dashboard (`Gambar 3.1`), rumus utama dengan rujukan ke Bab II, pembagian evaluasi menjadi pengujian teknis (`pytest` & `AppTest`, kode di Lampiran 2) dan evaluasi pengguna berbasis DeLone & McLean (instrumen & pemetaan di Lampiran 3), serta `Gambar 3.2` Diagram Alir Pelaksanaan KP.
- **3.4**: Melengkapi centang (`√`) pada `Tabel 3.3` termasuk baris *Penutup*; rincian kegiatan mingguan dipindahkan ke **Lampiran 4**.

### BAB IV – Hasil dan Pembahasan
- Diringkas menjadi **tepat 4 sub-bab** (`4.1`–`4.4`) sesuai 1 tujuan umum + 3 tujuan khusus, masing-masing berisi **Hasil** diikuti **Pembahasan** (interpretasi bersitasi). Sub-bab `4.5` dan `4.6` lama dihapus.
- **4.1**: Pencapaian Tujuan Umum (penerapan alur sains data & pengalaman di BPS, `Tabel 4.1` struktur 9 sheet, `Tabel 4.2` rekonsiliasi revisi antaredisi + interpretasi).
- **4.2**: Proses Pembuatan Dashboard (`Tabel 4.3`, `Gambar 4.1` + interpretasi arsitektur modular).
- **4.3**: Tampilan dan Fungsi Dashboard diselaraskan dengan kode terbaru (`app.py`): **4 kartu KPI dan 6 grafik utama** pada halaman Dashboard (`Gambar 4.2`–`4.3`), 3 kartu KPI dan 3 grafik pada Profil Sektor (`Gambar 4.4`), halaman Data (`Gambar 4.5`), respons filter (`Gambar 4.6`), serta `Tabel 4.4`–`4.5`. Grafik lama *Komposisi PDRB per Tahun (%)* dihapus dari narasi dan daftar gambar.
- **4.4**: Ringkasan hasil `pytest` (`Tabel 4.6`, 3 passed), `AppTest` (`Tabel 4.7`, 4 skenario lulus), dan evaluasi pengguna agregat (`Tabel 4.8`, `n = 3`, 10 butir terisi, rata-rata `4,20` Baik) + pembahasan makna "Baik", alasan aspek Kegunaan terendah (`4,00`), bagian yang perlu ditingkatkan menuju "Sangat Baik", serta keterbatasan bersitasi (`Oktaviarini et al., 2024`; `Almasi et al., 2023`).
- **Audit Hitung Ulang Tabel 4.8 & 4.9 Asli**: Hitung ulang seluruh 30 skor mentah pada `Josjis.docx` menghasilkan nilai identik hingga 2 desimal (Kemudahan `4,44`, Kejelasan Tampilan `4,11`, Kejelasan Status & Sumber `4,17`, Kegunaan `4,00`, Keseluruhan `4,20`; selisih = `0,00`).

### BAB V – Penutup & Lampiran
- **5.1 Simpulan**: 4 poin (menjawab 1 tujuan umum + 3 tujuan khusus).
- **5.2 Saran**: 3 poin selaras keterbatasan.
- **Lampiran**: Memuat data hasil (`Lampiran 1`), kode `pytest` & `AppTest` + hasil (`Lampiran 2`), pemetaan DeLone & McLean + instrumen 16 butir + rekap skor mentah (`Lampiran 3`), kegiatan mingguan + tautan deploy/GitHub (`Lampiran 4`), serta placeholder `[LAMPIRKAN: ...]` untuk `Lampiran 5–7`.

### Daftar Pustaka
- Menghapus rujukan CRISP-DM (`Shimaoka et al., 2024`).
- Memperbaiki entri `BPS n.d.-a/n.d.-b` menjadi `Badan Pusat Statistik (2026)` (Katalog `9302025`, Publikasi `07100.26002`).
- Melengkapi nama seluruh penulis pada `Karudin, A., Leni, D., Sari, D. Y., Fernanda, Y., & Kusuma, Y. P. (2025)`.
- Menerapkan garis panjang (`———.`) untuk penulis berulang (`BPS Kabupaten Sukoharjo`, `DeLone & McLean`, `Indonesia`).

---

## 2. Butir yang Menunggu Masukan / Tindakan Pengguna

1. **Tangkapan Layar Dashboard Terbaru (`Gambar 4.3` / halaman Dashboard penuh)**: Karena grafik *"Komposisi PDRB per Tahun (%) (Top 4 + Lainnya)"* telah dihapus dari `app.py`, `Gambar 4.4` lama telah dikeluarkan. `Gambar 4.2` dan `Gambar 4.3` masih menggunakan tangkapan layar sebelumnya (yang belum menampilkan ulang bagian bawah kotak *Kesimpulan Utama* tepat di bawah *Heatmap* & *Kuadran*). Disarankan mengambil ulang tangkapan layar bagian bawah halaman Dashboard terbaru jika ingin menampilkan posisi terbaru kotak *Kesimpulan Utama*.
2. **Lampiran Administrasi (`Lampiran 5–7`)**: Berkas foto dokumentasi kegiatan KP, surat tugas/izin KP, bukti permohonan penerimaan nilai, dan lembar penilaian pembimbing lapangan belum tersedia di workspace sehingga diberi placeholder `[LAMPIRKAN: ...]`.
