"""Fungsi pembuat grafik Plotly."""
import pandas as pd
import plotly.graph_objects as go

from data_loader import idn
from style import BLUE, GREEN, GREY, NAVY, ORANGE, PURPLE

FONT = dict(family="Plus Jakarta Sans, Segoe UI, sans-serif", size=12, color="#1b2a4a")
GRID = "#e3eaf6"

# palet 17 sektor (untuk grafik struktur lengkap)
PALET_17 = [
    "#2e9e6b", "#7a6a53", "#1f6fd1", "#e0b100", "#4fb3c8", "#8a5fb3", "#f28c1e", "#d6453d", "#e86f9b",
    "#3b4cc0", "#00897b", "#9ccc65", "#6d4c41", "#546e7a", "#ffb300", "#26a69a", "#a9b0bb",
]


def _base(fig, height, margin=None):
    fig.update_layout(
        height=height,
        margin=margin or dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=FONT,
        hoverlabel=dict(font=FONT),
    )
    return fig


# ------------------------------------------------------------------ 1. Tren PDRB
def line_adhb_adhk(total: pd.DataFrame, height=330):
    t = total
    x = t["Tahun"].astype(str)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=x, y=t["PDRB_ADHB_Triliun"], name="ADHB", mode="lines+markers+text",
        line=dict(color=BLUE, width=3), marker=dict(size=9),
        text=[idn(v) for v in t["PDRB_ADHB_Triliun"]], textposition="top center",
        textfont=dict(color=BLUE, size=12),
        hovertemplate="<b>%{x}</b><br>ADHB: Rp %{y:.2f} triliun<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=x, y=t["PDRB_ADHK_Triliun"], name="ADHK (2010)", mode="lines+markers+text",
        line=dict(color=ORANGE, width=3), marker=dict(size=9, symbol="square"),
        text=[idn(v) for v in t["PDRB_ADHK_Triliun"]], textposition="bottom center",
        textfont=dict(color=ORANGE, size=12),
        hovertemplate="<b>%{x}</b><br>ADHK: Rp %{y:.2f} triliun<extra></extra>",
    ))
    fig.update_yaxes(title="Nilai PDRB (Triliun Rupiah)", gridcolor=GRID, rangemode="tozero",
                     range=[0, float(t["PDRB_ADHB_Triliun"].max()) * 1.2], zeroline=False)
    fig.update_xaxes(type="category", showgrid=False)
    fig.update_layout(legend=dict(orientation="h", y=1.12, x=0.5, xanchor="center"))
    return _base(fig, height, dict(l=10, r=20, t=30, b=10))


# ------------------------------------------------------------------ 2. Kontribusi sektor
def bar_kontribusi(df_year: pd.DataFrame, top=5, height=330):
    """df_year: baris sektor untuk satu tahun (kolom Label, Distribusi_Persen)."""
    d = df_year.sort_values("Distribusi_Persen", ascending=False)
    if top:
        head = d.head(top)
        rest = d.iloc[top:]["Distribusi_Persen"].sum()
        d = pd.concat([head, pd.DataFrame({"Label": ["Lainnya"], "Distribusi_Persen": [rest]})])
        colors = [BLUE] * len(head) + [GREY]
    else:
        colors = [BLUE] * len(d)
    fig = go.Figure(go.Bar(
        x=d["Distribusi_Persen"], y=d["Label"], orientation="h", marker_color=colors,
        text=[f"{idn(v)}%" for v in d["Distribusi_Persen"]], textposition="outside",
        cliponaxis=False, hovertemplate="%{y}<br>%{x:.2f}% dari PDRB<extra></extra>",
    ))
    fig.update_yaxes(autorange="reversed", showgrid=False, automargin=True)
    fig.update_xaxes(title="Kontribusi terhadap PDRB (%)", gridcolor=GRID,
                     range=[0, float(d["Distribusi_Persen"].max()) * 1.2])
    return _base(fig, height, dict(l=10, r=60, t=10, b=10))


def treemap_kontribusi(df_year: pd.DataFrame, height=420):
    d = df_year.sort_values("Distribusi_Persen", ascending=False)
    fig = go.Figure(go.Treemap(
        labels=d["Label"], parents=[""] * len(d), values=d["Distribusi_Persen"],
        texttemplate="%{label}<br>%{value:.2f}%", textfont=dict(size=13),
        marker=dict(colors=d["Distribusi_Persen"], colorscale="Blues", line=dict(width=2, color="#fff")),
        hovertemplate="%{label}<br>%{value:.2f}%<extra></extra>",
    ))
    return _base(fig, height, dict(l=0, r=0, t=0, b=0))


# ------------------------------------------------------------------ 3. Heatmap pertumbuhan
def heatmap_growth(gp: pd.DataFrame, height=520, zmin=-6, zmax=12, show_text=True):
    """gp: pivot sektor x tahun (laju pertumbuhan %)."""
    text = [[idn(v, 1) if pd.notna(v) else "" for v in row] for row in gp.values]
    fig = go.Figure(go.Heatmap(
        z=gp.values, x=[str(c) for c in gp.columns], y=list(gp.index),
        zmin=zmin, zmax=zmax, colorscale="Blues", xgap=2, ygap=2,
        text=text, texttemplate="%{text}" if show_text else None, textfont=dict(size=10),
        colorbar=dict(title=dict(text="%", side="top"), thickness=14, len=0.9, ticksuffix="%"),
        hovertemplate="%{y}<br>%{x}: %{z:.2f}%<extra></extra>",
    ))
    fig.update_yaxes(autorange="reversed", automargin=True, tickfont=dict(size=11))
    fig.update_xaxes(side="top", type="category")
    return _base(fig, height, dict(l=10, r=10, t=30, b=10))


def line_growth_total(total: pd.DataFrame, height=320):
    fig = go.Figure(go.Scatter(
        x=total["Tahun"].astype(str), y=total["Laju_Pertumbuhan_Persen"], mode="lines+markers+text",
        line=dict(color=BLUE, width=3), marker=dict(size=9),
        text=[f"{idn(v)}%" for v in total["Laju_Pertumbuhan_Persen"]], textposition="top center",
        hovertemplate="<b>%{x}</b><br>Pertumbuhan: %{y:.2f}%<extra></extra>",
    ))
    fig.update_yaxes(title="Laju pertumbuhan (%)", gridcolor=GRID, rangemode="tozero",
                     range=[0, float(total["Laju_Pertumbuhan_Persen"].max()) * 1.3])
    fig.update_xaxes(type="category", showgrid=False)
    return _base(fig, height, dict(l=10, r=20, t=20, b=10))


def bar_growth_sector(df_year: pd.DataFrame, height=420):
    d = df_year.sort_values("Laju_Pertumbuhan_Persen", ascending=False)
    colors = [BLUE if v >= 0 else "#d6453d" for v in d["Laju_Pertumbuhan_Persen"]]
    fig = go.Figure(go.Bar(
        x=d["Laju_Pertumbuhan_Persen"], y=d["Label"], orientation="h", marker_color=colors,
        text=[f"{idn(v)}%" for v in d["Laju_Pertumbuhan_Persen"]], textposition="outside", cliponaxis=False,
        hovertemplate="%{y}<br>%{x:.2f}%<extra></extra>",
    ))
    fig.update_yaxes(autorange="reversed", automargin=True)
    fig.update_xaxes(title="Laju pertumbuhan (%)", gridcolor=GRID)
    return _base(fig, height, dict(l=10, r=60, t=10, b=10))


# ------------------------------------------------------------------ 4. Struktur ekonomi
def stacked_structure(sektor: pd.DataFrame, years, height=400):
    """100% stacked: Industri, Perdagangan, Pertanian, Konstruksi, Lainnya."""
    d = sektor[sektor["Tahun"].isin(years)]
    p = d.pivot_table(index="Tahun", columns="Label", values="Distribusi_Persen", aggfunc="first")
    groups = [
        ("Industri Pengolahan", BLUE),
        ("Perdagangan Besar dan Eceran", ORANGE),
        ("Pertanian, Kehutanan, dan Perikanan", GREEN),
        ("Konstruksi", PURPLE),
    ]
    fig = go.Figure()
    used = []
    for name, color in groups:
        used.append(name)
        fig.add_trace(go.Bar(
            x=p.index.astype(str), y=p[name], name=name, marker_color=color,
            text=[f"{idn(v, 1)}%" for v in p[name]], textposition="inside",
            textfont=dict(color="#fff", size=11),
            hovertemplate=f"{name}<br>%{{x}}: %{{y:.2f}}%<extra></extra>",
        ))
    lain = p.drop(columns=used).sum(axis=1)
    fig.add_trace(go.Bar(
        x=p.index.astype(str), y=lain, name="Lainnya", marker_color=GREY,
        text=[f"{idn(v, 1)}%" for v in lain], textposition="inside", textfont=dict(color="#fff", size=11),
        hovertemplate="Lainnya<br>%{x}: %{y:.2f}%<extra></extra>",
    ))
    fig.update_layout(barmode="stack", legend=dict(orientation="v", x=1.01, y=0.95),
                      bargap=0.25)
    fig.update_yaxes(range=[0, 100], ticksuffix="%", gridcolor=GRID)
    fig.update_xaxes(type="category")
    return _base(fig, height, dict(l=10, r=10, t=10, b=10))


def stacked_structure_full(sektor: pd.DataFrame, years, height=520):
    d = sektor[sektor["Tahun"].isin(years)]
    p = d.pivot_table(index="Tahun", columns="Label", values="Distribusi_Persen", aggfunc="first")
    fig = go.Figure()
    for i, col in enumerate(p.columns):
        fig.add_trace(go.Bar(x=p.index.astype(str), y=p[col], name=col, marker_color=PALET_17[i % 17],
                             hovertemplate=f"{col}<br>%{{x}}: %{{y:.2f}}%<extra></extra>"))
    fig.update_layout(barmode="stack", bargap=0.25, legend=dict(font=dict(size=11)))
    fig.update_yaxes(range=[0, 100.5], ticksuffix="%", gridcolor=GRID)
    fig.update_xaxes(type="category")
    return _base(fig, height, dict(l=10, r=10, t=10, b=10))


# ------------------------------------------------------------------ Halaman PDRB
def line_sector(sektor: pd.DataFrame, label: str, height=340):
    d = sektor[sektor["Label"] == label].sort_values("Tahun")
    x = d["Tahun"].astype(str)
    fig = go.Figure()
    fig.add_trace(go.Bar(x=x, y=d["PDRB_ADHB_Miliar"], name="ADHB", marker_color=BLUE,
                         hovertemplate="%{x}<br>ADHB: Rp %{y:,.2f} miliar<extra></extra>"))
    fig.add_trace(go.Bar(x=x, y=d["PDRB_ADHK_Miliar"], name="ADHK (2010)", marker_color=ORANGE,
                         hovertemplate="%{x}<br>ADHK: Rp %{y:,.2f} miliar<extra></extra>"))
    fig.update_layout(barmode="group", legend=dict(orientation="h", y=1.12, x=0.5, xanchor="center"))
    fig.update_yaxes(title="Miliar Rupiah", gridcolor=GRID)
    fig.update_xaxes(type="category")
    return _base(fig, height, dict(l=10, r=10, t=30, b=10))


def bar_adhb_growth_total(total: pd.DataFrame, height=340):
    d = total.dropna(subset=["Pertumbuhan_ADHB_Persen"])
    fig = go.Figure(go.Bar(
        x=d["Tahun"].astype(str), y=d["Pertumbuhan_ADHB_Persen"], marker_color=BLUE,
        text=[f"{idn(v)}%" for v in d["Pertumbuhan_ADHB_Persen"]], textposition="outside",
        hovertemplate="%{x}<br>%{y:.2f}%<extra></extra>",
    ))
    fig.update_yaxes(title="Pertumbuhan PDRB ADHB (%)", gridcolor=GRID,
                     range=[0, float(d["Pertumbuhan_ADHB_Persen"].max()) * 1.25])
    fig.update_xaxes(type="category")
    return _base(fig, height, dict(l=10, r=10, t=20, b=10))
