"""Pemrosesan data Excel; tidak berisi logika tampilan."""
from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "PDRB_Sukoharjo_2021_2025_Clean.xlsx"


def load_data(path=DATA_FILE):
    sector = pd.read_excel(path, sheet_name="Data_Long")
    total = pd.read_excel(path, sheet_name="Indikator_Total")
    extras = {name: pd.read_excel(path, sheet_name=name) for name in ("Keterangan", "Audit_Sumber", "Rekonsiliasi_Revisi")}
    sector["Tahun"] = sector["Tahun"].astype(int)
    total["Tahun"] = total["Tahun"].astype(int)
    short_labels = {
        "Pertanian, Kehutanan, dan Perikanan": "Pertanian, Kehutanan, Perikanan",
        "Pertambangan dan Penggalian": "Pertambangan & Penggalian",
        "Pengadaan Listrik dan Gas": "Listrik & Gas",
        "Pengadaan Air, Sampah, Limbah": "Air, Sampah & Limbah",
        "Perdagangan Besar dan Eceran; Reparasi Mobil dan Sepeda Motor": "Perdagangan Besar & Eceran",
        "Transportasi dan Pergudangan": "Transportasi & Pergudangan",
        "Akomodasi dan Makan Minum": "Akomodasi & Makan Minum",
        "Informasi dan Komunikasi": "Informasi & Komunikasi",
        "Jasa Keuangan dan Asuransi": "Jasa Keuangan & Asuransi",
        "Administrasi Pemerintahan, Pertahanan dan Jaminan Sosial Wajib": "Administrasi Pemerintahan",
        "Jasa Kesehatan dan Kegiatan Sosial": "Kesehatan & Sosial",
    }
    sector["Label"] = sector["Lapangan_Usaha_Singkat"].fillna(sector["Lapangan_Usaha"]).replace(short_labels)
    sector["Nama"] = sector["Lapangan_Usaha"]
    return {"sector": sector.sort_values(["Tahun", "Kode"]).reset_index(drop=True),
            "total": total.sort_values("Tahun").reset_index(drop=True), **extras}
