# Dashboard PDRB Kabupaten Sukoharjo 2021–2025

Dashboard Streamlit untuk analisis PDRB menurut lapangan usaha. Semua angka turunan dihitung dari workbook pada `data/`; tidak ada angka analisis yang di-hard-code.

## Menjalankan lokal

```bash
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
```

Untuk pengujian: `pip install -r requirements-dev.txt` lalu `pytest -q`.

Dashboard menyediakan periode global, KPI nominal/riil, deflator implisit, median pertumbuhan, andil sektor, heatmap divergen, kuadran share × pertumbuhan, struktur ekonomi, Profil Sektor, serta Data dan sumber.

## Data

Ganti `data/PDRB_Sukoharjo_2021_2025_Clean.xlsx` hanya dengan workbook yang mempertahankan sheet dan kolom yang sama. Transportasi dan Pergudangan 2022 sebesar 66,99% tetap ditampilkan sebagai outlier sesuai sumber dan diberi catatan untuk dicek ke publikasi BPS.

## Deploy ke Streamlit Community Cloud

Push repository beserta `app.py`, `pdrb/`, `assets/`, dan `data/` ke GitHub, buat aplikasi baru, pilih branch, lalu set **Main file path** ke `app.py`. `requirements.txt` berada di root aplikasi dan tidak memerlukan secrets.
