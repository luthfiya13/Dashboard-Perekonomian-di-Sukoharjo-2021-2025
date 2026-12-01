"""Metrik murni pandas untuk analisis dan pengujian."""
import numpy as np
import pandas as pd


def cagr(start, end, years):
    if not years or start is None or end is None or start <= 0:
        return None
    return ((end / start) ** (1 / years) - 1) * 100


def cagr_from_total(total, column, start_year, end_year):
    if start_year == end_year:
        return None
    a = total.loc[total["Tahun"] == start_year, column]
    b = total.loc[total["Tahun"] == end_year, column]
    return cagr(float(a.iloc[0]), float(b.iloc[0]), end_year - start_year)


def implicit_deflator(total):
    out = total[["Tahun", "PDRB_ADHB_Miliar", "PDRB_ADHK_Miliar"]].copy()
    out["Deflator"] = out["PDRB_ADHB_Miliar"] / out["PDRB_ADHK_Miliar"] * 100
    out["Inflasi_Implisit"] = out["Deflator"].pct_change() * 100
    return out


def median_growth(sector, years):
    d = sector[sector["Tahun"].isin(years)]
    return d.groupby("Nama")["Laju_Pertumbuhan_Persen"].median().sort_values(ascending=False)


def contribution(sector, year):
    """Hitung andil pertumbuhan riil tiap sektor dalam poin persentase.

    Sesuai konsep BPS, pembagi adalah total PDRB ADHK tahun sebelumnya,
    sedangkan pembilang adalah perubahan PDRB ADHK sektor tersebut.
    Dengan begitu, jumlah andil sektor konsisten dengan pertumbuhan riil
    total (selisih kecil hanya berasal dari pembulatan tampilan).
    """
    cur = sector[sector["Tahun"] == year].copy()
    prev = sector[sector["Tahun"] == year - 1][["Kode", "PDRB_ADHK_Miliar"]].rename(
        columns={"PDRB_ADHK_Miliar": "PDRB_ADHK_prev"}
    )
    denominator = prev["PDRB_ADHK_prev"].sum()
    out = cur.merge(prev, on="Kode", how="left", validate="one_to_one")
    out["Andil_pp"] = (out["PDRB_ADHK_Miliar"] - out["PDRB_ADHK_prev"]) / denominator * 100
    return out.drop(columns="PDRB_ADHK_prev")


def sector_groups(sector):
    groups = {"Primer": {"A", "B"}, "Sekunder": {"C", "D", "E", "F"},
              "Tersier": {"G", "H", "I", "J", "K", "L", "M,N", "O", "P", "Q", "R,S,T,U"}}
    mapping = {code: group for group, codes in groups.items() for code in codes}
    d = sector.copy()
    d["Kelompok"] = d["Kode"].map(mapping)
    return d.groupby(["Tahun", "Kelompok"], as_index=False)["Distribusi_Persen"].sum()


def top_with_other(year_data, n=5):
    d = year_data.sort_values("Distribusi_Persen", ascending=False).copy()
    top = d.head(n).copy()
    other = d.iloc[n:]["Distribusi_Persen"].sum()
    other_row = pd.DataFrame({"Nama": ["Lainnya"], "Label": ["Lainnya"], "Distribusi_Persen": [other]})
    return pd.concat([top, other_row], ignore_index=True)


def contribution_top_with_other(sector, year, n=6):
    """Andil sektor teratas plus agregat sektor yang tersisa."""
    d = contribution(sector, year).sort_values("Andil_pp", ascending=False).copy()
    top = d.head(n)[["Kode", "Nama", "Label", "Andil_pp"]].copy()
    other = d.iloc[n:]["Andil_pp"].sum()
    rest = pd.DataFrame({"Kode": ["OTHER"], "Nama": ["Lainnya"], "Label": ["Lainnya"], "Andil_pp": [other]})
    return pd.concat([top, rest], ignore_index=True), float(d["Andil_pp"].sum())
