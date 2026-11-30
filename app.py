"""Router dan halaman dashboard PDRB Kabupaten Sukoharjo."""
from pathlib import Path

import pandas as pd
import streamlit as st
from pdrb import charts
from pdrb.data import load_data
from pdrb.fmt import fmt, pct, signed
from pdrb.insights import main_conclusion
from pdrb.metrics import contribution, contribution_top_with_other, cagr_from_total, implicit_deflator, median_growth, top_with_other
from pdrb.ui import header, icon, kpi, load_css

st.set_page_config(page_title="PDRB Kabupaten Sukoharjo", page_icon=":material/analytics:", layout="wide", initial_sidebar_state="expanded")
load_css()

@st.cache_data
def get_data():
    return load_data()


def table_indonesia(df):
    out = df.copy()
    for col in out.columns:
        if pd.api.types.is_numeric_dtype(out[col]):
            out[col] = out[col].map(lambda x: fmt(x, 2) if pd.notna(x) else "–")
        else:
            out[col] = out[col].fillna("–").replace({"None": "–", "nan": "–"})
    return out


data = get_data(); sector, total = data["sector"], data["total"]
years = sorted(total.Tahun.unique().tolist())
if "page" not in st.session_state: st.session_state.page = "Dashboard"
with st.sidebar:
    # `alt` is not available in all Streamlit Cloud versions; keep the logo
    # call compatible with the pinned deployment version.
    logo_path = Path(__file__).resolve().parent / "assets" / "logo-bps.png"
    st.image(str(logo_path), width=112)
    st.markdown("<div style='text-align:center;font-weight:700;padding:.5rem 0 1rem'>Badan Pusat Statistik<br>Kabupaten Sukoharjo</div>", unsafe_allow_html=True)
    for label, material in (("Dashboard", "home"), ("Profil Sektor", "pie_chart"), ("Data", "table_chart")):
        if st.button(f":material/{material}:  {label}", key=f"nav_{label}", type="primary" if st.session_state.page == label else "secondary", width="stretch"):
            st.session_state.page = label
    st.caption("Data Berkualitas untuk Indonesia Maju")

left, right = st.columns([3.2, 1.5], vertical_alignment="center")
with left: st.markdown("<p class='page-title'>Analisis dan Visualisasi PDRB<br>Kabupaten Sukoharjo Menurut Lapangan Usaha</p>", unsafe_allow_html=True)
with right: start, end = st.select_slider("Periode", options=years, value=(years[0], years[-1]), key="period")
sel_sector = sector[sector.Tahun.between(start, end)]
sel_total = total[total.Tahun.between(start, end)]
last = total.loc[total.Tahun == end].iloc[0]
last_sector = sector.loc[sector.Tahun == end].copy()
top = last_sector.sort_values("Distribusi_Persen", ascending=False).iloc[0]
deflator = implicit_deflator(total)
infl = deflator.loc[deflator.Tahun == end, "Inflasi_Implisit"].iloc[0]
real_cagr = cagr_from_total(total, "PDRB_ADHK_Miliar", start, end)
nom_cagr = cagr_from_total(total, "PDRB_ADHB_Miliar", start, end)


def render_national_kpis():
    andil = contribution(sector, end)
    top_andil = andil.loc[andil.Kode == top.Kode, "Andil_pp"].iloc[0] if end > min(years) else None
    st.markdown("<div class='kpi-row-spacer'></div>", unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    with k1: kpi(f"Nilai PDRB ADHB ({end})", f"Rp {fmt(last.PDRB_ADHB_Triliun)} T", f"Nominal y/y {signed(last.Pertumbuhan_ADHB_Persen, 2, '%')}", "coins")
    with k2: kpi(f"Pertumbuhan ekonomi riil ({end})", pct(last.Laju_Pertumbuhan_Persen), f"Delta {signed(last.Selisih_Laju_Pertumbuhan_pp, 2, ' p.p.')}", "growth")
    with k3: kpi("Pertumbuhan riil rata-rata", pct(real_cagr) if real_cagr is not None else "–", f"per tahun · CAGR nominal {pct(nom_cagr)}" if nom_cagr is not None else "Periode 1 tahun", "trend")
    with k4: kpi("Sektor dominan", top.Label, f"≈ {pct(top.Distribusi_Persen)} PDRB; andil {pct(top_andil)}" if top_andil is not None else f"≈ {pct(top.Distribusi_Persen)} PDRB", "pie")


if st.session_state.page == "Dashboard":
    render_national_kpis(); a, b = st.columns(2)
    with a:
        with st.container(border=True):
            header("Tren PDRB ADHB vs ADHK (triliun rupiah)", "trend"); st.plotly_chart(charts.trend(sel_total), width="stretch", config={"displayModeBar": False}); st.caption("Satuan: triliun rupiah. 2024* sementara dan 2025** sangat sementara.")
    with b:
        with st.container(border=True):
            header("Pertumbuhan nominal vs riil (%)", "growth"); st.plotly_chart(charts.nominal_real(sel_total), width="stretch", config={"displayModeBar": False}); st.caption("Satuan: persen. 2021: tidak ada data 2020 untuk pertumbuhan nominal.")
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            header(f"5 Sektor Terbesar ({end}) (%)", "table"); top5 = top_with_other(last_sector, 5); st.plotly_chart(charts.horizontal(top5, "Distribusi_Persen"), width="stretch", config={"displayModeBar": False})
    with b:
        with st.container(border=True):
            header(f"Andil Sektor terhadap Pertumbuhan ({end}) (p.p.)", "growth")
            if end > min(years):
                c, total_andil = contribution_top_with_other(sector, end); st.plotly_chart(charts.horizontal(c.rename(columns={"Andil_pp": "Andil"}), "Andil", suffix=" p.p."), width="stretch", config={"displayModeBar": False}); st.caption(f"Jumlah andil ≈ {fmt(total_andil)} p.p.; mendekati pertumbuhan riil {pct(last.Laju_Pertumbuhan_Persen)} (selisih karena harga konstan tidak persis aditif).")
            else: st.info("Andil membutuhkan tahun sebelumnya.")
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            header("Laju Pertumbuhan 17 Sektor (%)", "table"); pivot = sel_sector.pivot(index="Label", columns="Tahun", values="Laju_Pertumbuhan_Persen"); order = last_sector.sort_values("Distribusi_Persen", ascending=False).Label.tolist(); pivot = pivot.reindex([x for x in order if x in pivot.index]); st.plotly_chart(charts.heatmap(pivot), width="stretch", config={"displayModeBar": False})
    with b:
        with st.container(border=True):
            header("Kuadran Share × Pertumbuhan", "trend"); med = median_growth(sel_sector, list(range(start, end + 1))).rename("Median"); q = last_sector.merge(med, left_on="Nama", right_index=True, how="left"); q["Label"] = q["Label"]; st.plotly_chart(charts.quadrant(q, include_transport_note=2022 in range(start, end + 1)), width="stretch", config={"displayModeBar": False})
    with st.container(border=True):
        header("Komposisi PDRB per Tahun (%) (Top 4 + Lainnya)", "table"); st.plotly_chart(charts.structure(sector, list(range(start, end + 1))), width="stretch", config={"displayModeBar": False})
    with st.container(border=True):
        header("Kesimpulan Utama", "trend"); st.markdown(f"<div class='insight'>{main_conclusion(sector, total, start, end)}</div>", unsafe_allow_html=True)
    st.caption("Status data: 2021–2023 tetap; 2024 sementara (*); 2025 sangat sementara (**). Sumber: BPS Kabupaten Sukoharjo.")
elif st.session_state.page == "Profil Sektor":
    names = sorted(sector.Nama.unique()); chosen = st.selectbox("Pilih lapangan usaha", names, index=names.index(top.Nama)); d = sector[(sector.Nama == chosen) & sector.Tahun.between(start, end)].sort_values("Tahun"); row = d[d.Tahun == end].iloc[0]
    a, b, c = st.columns(3)
    with a: kpi("PDRB ADHB", f"Rp {fmt(row.PDRB_ADHB_Miliar)} miliar", str(end), "coins")
    with b: kpi("Laju pertumbuhan", pct(row.Laju_Pertumbuhan_Persen), f"Median {pct(d[d.Tahun.between(start, end)].Laju_Pertumbuhan_Persen.median())}", "growth")
    with c: kpi("Share PDRB", pct(row.Distribusi_Persen), str(end), "pie")
    a, b = st.columns(2)
    with a:
        with st.container(border=True): header("Nilai ADHB dan ADHK (miliar rupiah)", "trend"); st.plotly_chart(charts.sector_value(d), width="stretch", config={"displayModeBar": False})
    with b:
        with st.container(border=True): header("Laju pertumbuhan per tahun (%)", "growth"); st.plotly_chart(charts.sector_growth(d), width="stretch", config={"displayModeBar": False})
    with st.container(border=True): header("Perubahan share PDRB (%)", "pie"); st.plotly_chart(charts.sector_share(d), width="stretch", config={"displayModeBar": False})
else:
    st.header("Data dan sumber")
    raw = sel_sector[["Tahun", "Status_Data", "Kode", "Nama", "PDRB_ADHB_Miliar", "PDRB_ADHK_Miliar", "Laju_Pertumbuhan_Persen", "Distribusi_Persen"]].rename(columns={"Status_Data":"Status data", "Nama":"Lapangan usaha", "PDRB_ADHB_Miliar":"PDRB ADHB (miliar Rp)", "PDRB_ADHK_Miliar":"PDRB ADHK (miliar Rp)", "Laju_Pertumbuhan_Persen":"Laju pertumbuhan (%)", "Distribusi_Persen":"Distribusi (%)"})
    st.download_button("Unduh CSV numerik", raw.to_csv(index=False).encode("utf-8-sig"), "pdrb_sukoharjo.csv", "text/csv", width="content")
    st.dataframe(table_indonesia(raw), width="stretch", height=520, hide_index=True)
    st.subheader("Sumber data publikasi BPS")
    st.caption("Data dashboard diringkas dari publikasi resmi Kabupaten Sukoharjo Dalam Angka dan workbook pengolahan PDRB.")
    sources = {
        2026: "https://sukoharjokab.bps.go.id/id/publication/2026/02/27/0a2c3647a19045efe0a72367/kabupaten-sukoharjo-dalam-angka-2026.html",
        2025: "https://sukoharjokab.bps.go.id/id/publication/2025/02/28/62475876f91dbbd011494158/kabupaten-sukoharjo-dalam-angka-2025.html",
        2024: "https://sukoharjokab.bps.go.id/id/publication/2024/02/28/6747c6cc9fb2192176eb55ca/kabupaten-sukoharjo-dalam-angka-2024.html",
        2023: "https://sukoharjokab.bps.go.id/id/publication/2023/02/28/d281e92af1f8f5786dd7407d/kabupaten-sukoharjo-dalam-angka-2023.html",
        2022: "https://sukoharjokab.bps.go.id/id/publication/2022/02/25/f8677e7a8de674621d721eaa/kabupaten-sukoharjo-dalam-angka-2022.html",
        2021: "https://sukoharjokab.bps.go.id/id/publication/2021/02/26/168579a130b39528b943a8fc/kabupaten-sukoharjo-dalam-angka-2021.html",
    }
    st.markdown("\n".join(f"- [{year} — Kabupaten Sukoharjo Dalam Angka]({url})" for year, url in sorted(sources.items(), reverse=True)))
    st.subheader("Revisi antar edisi publikasi"); st.dataframe(table_indonesia(data["Rekonsiliasi_Revisi"]), width="stretch", height=300, hide_index=True); st.subheader("Audit sumber"); st.dataframe(table_indonesia(data["Audit_Sumber"]), width="stretch", hide_index=True)
