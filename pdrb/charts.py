"""Figure Plotly dengan label, sumbu, dan tooltip yang ramah pembaca."""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from .fmt import fmt

NAVY, BLUE, DARK_BLUE, ORANGE, GREEN, GREY = "#1b3a6e", "#2f80ed", "#1f4e8c", "#f28c28", "#2e9e6b", "#b3bbc9"
FONT = dict(family="Plus Jakarta Sans, Segoe UI, sans-serif", size=12, color="#16294d")


def base(fig, height=360, margin=None):
    fig.update_layout(height=height, margin=margin or dict(l=50, r=35, t=35, b=45), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=FONT, separators=",.")
    return fig


def _years(fig, years):
    labels = [str(y) for y in years]
    fig.update_xaxes(type="category", tickmode="array", tickvals=labels, ticktext=labels, tickangle=0, automargin=True)


def trend(total, height=360, unit="Triliun rupiah"):
    fig = go.Figure()
    years = total["Tahun"].astype(int).tolist()
    for col, name, color, symbol in (("PDRB_ADHB_Triliun", "ADHB", BLUE, "circle"), ("PDRB_ADHK_Triliun", "ADHK (2010)", ORANGE, "square")):
        y = total[col]
        fig.add_trace(go.Scatter(x=years, y=y, name=name, mode="lines+markers+text", line=dict(color=color, width=3), marker=dict(symbol=symbol, size=9), text=[fmt(v) for v in y], textposition="top center", textfont=dict(size=11, color=color), hovertemplate=f"%{{x}}<br>{name}: Rp %{{y:.2f}} {unit.lower()}<extra></extra>"))
    _years(fig, years); fig.update_yaxes(title=unit, rangemode="tozero", automargin=True)
    fig.update_layout(legend=dict(orientation="h", y=1.12, x=.5, xanchor="center"))
    return base(fig, height, dict(l=50, r=25, t=45, b=45))


def sector_value(df, height=360):
    fig = go.Figure()
    years = df["Tahun"].astype(int).tolist()
    for col, name, color in (("PDRB_ADHB_Miliar", "ADHB", BLUE), ("PDRB_ADHK_Miliar", "ADHK (2010)", ORANGE)):
        fig.add_trace(go.Scatter(x=years, y=df[col], name=name, mode="lines+markers+text", line=dict(color=color, width=3), marker=dict(size=8), text=[fmt(v) for v in df[col]], textposition="top center", textfont=dict(size=10, color=color), hovertemplate=f"%{{x}}<br>{name}: Rp %{{y:,.2f}} miliar<extra></extra>"))
    _years(fig, years); fig.update_yaxes(title="Miliar Rupiah", rangemode="tozero", tickformat=",.0f", automargin=True); fig.update_layout(legend=dict(orientation="h", y=1.12, x=.5, xanchor="center"))
    return base(fig, height, dict(l=55, r=25, t=45, b=45))


def sector_growth(df, height=320):
    years = df["Tahun"].astype(int).tolist(); vals = df["Laju_Pertumbuhan_Persen"]
    fig = go.Figure(go.Bar(x=years, y=vals, marker_color=[DARK_BLUE if v >= 0 else ORANGE for v in vals], text=[f"{fmt(v)}%" for v in vals], textposition="outside", textfont=dict(size=11), hovertemplate="%{x}<br>%{y:.2f}%<extra></extra>"))
    _years(fig, years); fig.update_yaxes(title="Laju pertumbuhan (%)", automargin=True); return base(fig, height)


def sector_share(df, height=320):
    years = df["Tahun"].astype(int).tolist(); vals = df["Distribusi_Persen"]
    fig = go.Figure(go.Scatter(x=years, y=vals, mode="lines+markers+text", line=dict(color=GREEN, width=3), marker=dict(size=8), text=[f"{fmt(v)}%" for v in vals], textposition="top center", textfont=dict(size=10), hovertemplate="%{x}<br>Share: %{y:.2f}%<extra></extra>"))
    _years(fig, years); fig.update_yaxes(title="Distribusi (%)", rangemode="tozero", automargin=True); return base(fig, height)


def nominal_real(total, height=360):
    fig = go.Figure(); years = total["Tahun"].astype(int).tolist()
    for col, name, color in (("Pertumbuhan_ADHB_Persen", "Nominal (ADHB)", ORANGE), ("Laju_Pertumbuhan_Persen", "Riil (ADHK)", BLUE)):
        values = total[col].where(total[col].notna(), None)
        fig.add_trace(go.Bar(x=years, y=values, name=name, marker_color=color, text=[f"{fmt(v)}%" if v == v else "–" for v in values], textposition="outside", textfont=dict(size=11), hovertemplate=f"%{{x}}<br>{name}: %{{y:.2f}}%<extra></extra>"))
    _years(fig, years); fig.update_layout(barmode="group", legend=dict(orientation="h", y=1.12, x=.5, xanchor="center")); fig.update_yaxes(title="%", rangemode="tozero", automargin=True); return base(fig, height, dict(l=45, r=25, t=45, b=45))


def horizontal(df, value, height=360, suffix="%"):
    d = df.copy(); label_col = "Label" if "Label" in d.columns else "Nama"; d[label_col] = d[label_col].astype(str)
    d["_other"] = d[label_col].eq("Lainnya"); d = pd.concat([d[~d["_other"]].sort_values(value, ascending=False), d[d["_other"]]], ignore_index=True)
    colors = [GREY if x == "Lainnya" else DARK_BLUE for x in d[label_col]]
    fig = go.Figure(go.Bar(x=d[value], y=d[label_col], orientation="h", marker_color=colors, text=[f"{fmt(v)}{suffix}" for v in d[value]], textposition="outside", textfont=dict(size=11), cliponaxis=False, hovertemplate="%{y}<br>%{x:.2f}" + suffix + "<extra></extra>"))
    fig.update_yaxes(categoryorder="array", categoryarray=d[label_col].tolist()[::-1], automargin=True, tickfont=dict(size=10)); fig.update_xaxes(title="Kontribusi terhadap PDRB (%)" if suffix == "%" else "Andil (p.p.)", rangemode="tozero", tickangle=0, automargin=True)
    return base(fig, height, dict(l=10, r=75, t=15, b=45))


def heatmap(pivot, height=560):
    text = [[fmt(v, 1) if v == v else "" for v in row] for row in pivot.values]
    fig = go.Figure(go.Heatmap(z=pivot.values, x=[str(x) for x in pivot.columns], y=list(pivot.index), zmin=-6, zmax=12, colorscale=[[0,"#f4a259"],[.333,"#fce4c8"],[.5,"#fff"],[.667,"#a9c5e8"],[1,"#16407a"]], text=text, texttemplate="%{text}", textfont=dict(size=10), xgap=2, ygap=2, colorbar=dict(title="%", ticksuffix="%"), hovertemplate="%{y}<br>%{x}: %{z:.2f}%<extra></extra>"))
    fig.update_xaxes(side="top", type="category", tickmode="array", tickvals=[str(x) for x in pivot.columns], ticktext=[str(x) for x in pivot.columns], tickfont=dict(size=10)); fig.update_yaxes(autorange="reversed", automargin=True, tickfont=dict(size=10)); return base(fig, height, dict(l=10, r=10, t=35, b=10))


def quadrant(df, growth_col="Median", height=440, include_transport_note=False):
    d = df.copy(); share_median = float(d["Distribusi_Persen"].median()); growth_median = float(d[growth_col].median())
    important = set(d.nlargest(4, "Distribusi_Persen")["Label"]) | set(d.nlargest(1, growth_col)["Label"]) | set(d.nsmallest(1, growth_col)["Label"])
    d["Text"] = d["Label"].where(d["Label"].isin(important), "")
    positions = []
    for _, row in d.iterrows():
        if not row["Text"]:
            positions.append("top center")
        elif row["Distribusi_Persen"] > share_median:
            positions.append("middle left")
        elif row[growth_col] > growth_median:
            positions.append("bottom center")
        else:
            positions.append("top center")
    sizes = np.clip(np.sqrt(d["PDRB_ADHB_Miliar"].fillna(0)) / 2 + 5, 8, 28)
    fig = go.Figure(go.Scatter(x=d["Distribusi_Persen"], y=d[growth_col], mode="markers+text", text=d["Text"], textposition=positions, textfont=dict(size=10), marker=dict(size=sizes, sizemode="diameter", color=DARK_BLUE, opacity=.78), hovertext=d["Label"], hovertemplate="%{hovertext}<br>Share: %{x:.2f}%<br>Median pertumbuhan: %{y:.2f}%<extra></extra>"))
    fig.add_vline(x=share_median, line_dash="dash", line_color="#8c96a8"); fig.add_hline(y=growth_median, line_dash="dash", line_color="#8c96a8")
    annotations=[("Besar & cepat",.82,.92),("Kecil tapi cepat",.12,.92),("Besar tapi lambat",.82,.08),("Kecil & lambat",.12,.08)]
    for text,x,y in annotations: fig.add_annotation(x=x,y=y,xref="paper",yref="paper",text=text,showarrow=False,font=dict(size=10,color="#59657a"))
    fig.update_xaxes(title="Share PDRB (%)", rangemode="tozero", automargin=True); fig.update_yaxes(title="Median pertumbuhan tahunan (%)", automargin=True); return base(fig,height,dict(l=80,r=30,t=25,b=55))


def structure(df, years, height=460):
    p=df[df.Tahun.isin(years)].pivot_table(index="Tahun",columns="Label",values="Distribusi_Persen",aggfunc="first").sort_index(); top=df[df.Tahun.isin(years)].groupby("Label").Distribusi_Persen.mean().nlargest(4).index
    x_years = [int(year) for year in p.index]
    fig=go.Figure()
    for label,color in zip(top,[BLUE,ORANGE,GREEN,"#8a5fb3"]): fig.add_trace(go.Bar(x=x_years,y=p[label],name=label,marker_color=color,text=[f"{fmt(v,1)}%" if v>=5 else "" for v in p[label]],textposition="inside",hovertemplate=f"{label}<br>%{{x}}: %{{y:.2f}}%<extra></extra>"))
    other=p.drop(columns=list(top)).sum(axis=1); fig.add_trace(go.Bar(x=x_years,y=other,name="Lainnya",marker_color=GREY,text=[f"{fmt(v,1)}%" for v in other],textposition="inside"))
    fig.update_layout(barmode="stack",legend=dict(orientation="h",y=-.2,x=.5,xanchor="center"),separators=",."); fig.update_yaxes(range=[0,100],ticksuffix="%",automargin=True); fig.update_xaxes(type="linear",tickmode="array",tickvals=x_years,ticktext=[str(year) for year in x_years],tickangle=0,automargin=True)
    return base(fig,height,dict(l=30,r=25,t=20,b=100))
