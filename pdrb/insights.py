"""Kalimat insight yang seluruh angkanya diturunkan dari data."""
from .fmt import pct, signed
from .metrics import cagr_from_total, contribution, median_growth, implicit_deflator


def main_conclusion(sector, total, start, end):
    final = total.loc[total.Tahun == end].iloc[0]
    real_cagr = cagr_from_total(total, "PDRB_ADHK_Miliar", start, end)
    period = sector[sector.Tahun.between(start, end)]
    top2 = sector[sector.Tahun == end].nlargest(2, "Distribusi_Persen")
    c = contribution(sector, end) if end > sector.Tahun.min() else None
    top_andil = c[c.Kode.isin(top2.Kode)]["Andil_pp"].sum() if c is not None else None
    d = implicit_deflator(total)
    first_infl = d.loc[d.Tahun == max(start + 1, 2022), "Inflasi_Implisit"]
    last_infl = d.loc[d.Tahun == end, "Inflasi_Implisit"]
    med = median_growth(sector, list(range(start, end + 1)))
    negative = period[period.Laju_Pertumbuhan_Persen < 0].groupby("Nama").size().sort_values(ascending=False)
    sentence1 = f"PDRB riil tumbuh {pct(final.Laju_Pertumbuhan_Persen)} pada {end} dan rata-rata {pct(real_cagr)} per tahun ({start}–{end})." if real_cagr is not None else f"PDRB riil tumbuh {pct(final.Laju_Pertumbuhan_Persen)} pada {end}; CAGR belum tersedia untuk periode satu tahun."
    sentence2 = f"{top2.iloc[0].Nama} ({pct(top2.iloc[0].Distribusi_Persen)}) dan {top2.iloc[1].Nama} ({pct(top2.iloc[1].Distribusi_Persen)}) menyumbang {pct(top2.Distribusi_Persen.sum())} PDRB dan sekitar {pct(top_andil, 2)} p.p. pertumbuhan." if top_andil is not None else "Data andil membutuhkan tahun sebelumnya."
    sentence3 = f"Inflasi implisit bergerak dari {pct(first_infl.iloc[0])} ke {pct(last_infl.iloc[0])}, sehingga perlambatan nominal perlu dibaca sebagai kenaikan harga yang makin pelan, bukan otomatis sebagai pelemahan ekonomi riil." if not first_infl.empty and not last_infl.empty else "Inflasi implisit tidak tersedia untuk periode terpilih."
    neg = f"{negative.index[0]} negatif dalam {int(negative.iloc[0])} tahun; sektor dengan median tertinggi adalah {med.index[0]} ({pct(med.iloc[0])}) dan terendah {med.index[-1]} ({pct(med.iloc[-1])})." if not negative.empty and not med.empty else "Belum ada cukup data untuk membandingkan sektor negatif."
    if end == 2025: neg += " Angka 2025 masih sangat sementara dan dapat direvisi."
    return " ".join((sentence1, sentence2, sentence3, neg))
