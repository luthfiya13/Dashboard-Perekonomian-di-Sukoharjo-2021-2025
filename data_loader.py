"""Pemuat & pengolah data PDRB Kabupaten Sukoharjo (tanpa dependensi Streamlit)."""
from pathlib import Path

import numpy as np
import pandas as pd

DATA_FILE = Path(__file__).parent / "data" / "PDRB_Sukoharjo_2021_2025_Clean.xlsx"

# Label pendek untuk sumbu grafik (kode sesuai kolom `Kode` di Excel)
LABEL_PENDEK = {
    "A": "Pertanian, Kehutanan, dan Perikanan",
    "B": "Pertambangan dan Penggalian",
    "C": "Industri Pengolahan",
    "D": "Pengadaan Listrik dan Gas",
    "E": "Pengadaan Air, Sampah, Limbah",
    "F": "Konstruksi",
    "G": "Perdagangan Besar dan Eceran",
    "H": "Transportasi dan Pergudangan",
    "I": "Akomodasi dan Makan Minum",
    "J": "Informasi dan Komunikasi",
    "K": "Jasa Keuangan dan Asuransi",
    "L": "Real Estat",
    "M,N": "Jasa Perusahaan",
    "O": "Administrasi Pemerintahan",
    "P": "Jasa Pendidikan",
    "Q": "Jasa Kesehatan dan Kegiatan Sosial",
    "R,S,T,U": "Jasa Lainnya",
}

OUTLIER_THRESHOLD = 30.0  # laju pertumbuhan (%) di atas ini dianggap perlu dicek


def idn(x, d: int = 2) -> str:
    """Format angka gaya Indonesia: 1.234,56"""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def load_data(path: Path = DATA_FILE):
    """Return (sektor_long, total) sebagai DataFrame."""
    sektor = pd.read_excel(path, sheet_name="Data_Long")
    total = pd.read_excel(path, sheet_name="Indikator_Total")

    sektor["Label"] = sektor["Kode"].map(LABEL_PENDEK).fillna(sektor["Lapangan_Usaha_Singkat"])
    sektor["Tahun"] = sektor["Tahun"].astype(int)
    total["Tahun"] = total["Tahun"].astype(int)
    sektor = sektor.sort_values(["Tahun", "Kode"]).reset_index(drop=True)
    total = total.sort_values("Tahun").reset_index(drop=True)
    return sektor, total


def pivot(sektor: pd.DataFrame, value: str, years=None) -> pd.DataFrame:
    """Pivot sektor x tahun (urutan sektor sesuai kode A..U)."""
    order = list(LABEL_PENDEK.values())
    df = sektor if years is None else sektor[sektor["Tahun"].isin(years)]
    p = df.pivot_table(index="Label", columns="Tahun", values=value, aggfunc="first")
    return p.reindex([o for o in order if o in p.index])


def find_outliers(growth_pivot: pd.DataFrame, threshold: float = OUTLIER_THRESHOLD):
    """Daftar (label, tahun, nilai) untuk laju pertumbuhan ekstrem."""
    out = []
    for lab, row in growth_pivot.iterrows():
        for yr, v in row.items():
            if pd.notna(v) and v > threshold:
                out.append((lab, int(yr), float(v)))
    return out


def status_tahun(total: pd.DataFrame) -> dict:
    return dict(zip(total["Tahun"], total["Status_Data"]))
