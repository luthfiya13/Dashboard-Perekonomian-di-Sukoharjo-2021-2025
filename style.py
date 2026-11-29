"""CSS & komponen HTML (ikon SVG, kartu KPI, header panel)."""

NAVY = "#14306b"
BLUE = "#1f6fd1"
ORANGE = "#f28c1e"
GREEN = "#2e9e6b"
PURPLE = "#8a5fb3"
GREY = "#a9b0bb"

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stApp {{ font-family: 'Plus Jakarta Sans','Segoe UI',sans-serif; }}
.stApp {{ background: linear-gradient(135deg,#e8f0fb 0%,#f6f9fe 55%,#e6eefb 100%); }}
header[data-testid="stHeader"] {{ background: transparent; }}
#MainMenu, footer {{ visibility: hidden; }}
.block-container {{ padding: 1.4rem 1.8rem 1rem 1.8rem; max-width: 100%; }}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {{ background: linear-gradient(180deg,#0a2150 0%,#123a80 100%); min-width: 250px; max-width: 250px; }}
[data-testid="stSidebar"] * {{ color: #fff; }}
[data-testid="stSidebar"] .block-container {{ padding-top: 1rem; }}
.brand {{ text-align:center; padding: .4rem 0 1.2rem 0; }}
.brand .t {{ font-size: .95rem; line-height: 1.25; font-weight: 600; margin-top: .5rem; }}
.sb-foot {{ text-align:center; font-style: italic; font-size:.85rem; opacity:.85; margin-top: 3rem; }}
[data-testid="stSidebar"] div[role="radiogroup"] {{ gap: .35rem; }}
[data-testid="stSidebar"] div[role="radiogroup"] label {{
    padding: .65rem .9rem; border-radius: 10px; width: 100%; cursor: pointer;
}}
[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {{ display: none; }}
[data-testid="stSidebar"] div[role="radiogroup"] label p {{ font-size: .98rem; font-weight: 500; }}
[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{ background: rgba(255,255,255,.08); }}
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {{
    background: #2f7de1; box-shadow: 0 4px 12px rgba(47,125,225,.45);
}}
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {{ font-weight: 700; }}

/* ---------- Judul ---------- */
.page-title {{ font-size: 2rem; font-weight: 800; line-height: 1.15; color: {NAVY}; margin: 0; }}

/* ---------- Kartu KPI ---------- */
.kpi {{
    display:flex; align-items:center; gap: .8rem; background:#fff; border:1px solid #d6e0f2;
    border-radius:14px; padding: .9rem 1rem; box-shadow: 0 2px 8px rgba(18,48,107,.06);
    min-height: 112px; height: auto; box-sizing: border-box;
}}
.kpi .ic {{ flex: 0 0 58px; display:flex; justify-content:center; }}
.kpi .ic svg {{ width: 58px; height: 58px; }}
.kpi > div:last-child {{ min-width: 0; }}
.kpi .lb {{ font-weight: 700; color:#1b2a4a; font-size: .92rem; line-height:1.18; }}
.kpi .vl {{ font-weight: 800; color:{NAVY}; font-size: 1.62rem; line-height:1.12; overflow-wrap:anywhere; }}
.kpi .dl {{ font-size:.78rem; line-height:1.35; color:#44506b; overflow-wrap:anywhere; }}
.up {{ color:#1e9e5a; font-weight:700; }}
.down {{ color:#d6453d; font-weight:700; }}

/* ---------- Panel ---------- */
div[class*="st-key-panel_"] {{
    background:#fff; border:1px solid #d6e0f2; border-radius:14px; overflow:hidden;
    box-shadow: 0 2px 8px rgba(18,48,107,.06); padding: 0 0 .7rem 0; gap: .3rem;
}}
div[class*="st-key-panel_"] [data-testid="stHorizontalBlock"] {{ padding: 0 .9rem; }}
.panel-h {{
    background:{NAVY}; color:#fff; font-weight:700; font-size:1.05rem;
    padding:.7rem 1.1rem; display:flex; align-items:center; gap:.65rem;
}}
.note {{
    background:#e6eefb; border-radius:12px; padding:.9rem 1rem; font-size:.88rem; line-height:1.5;
    color:#16306b;
}}
.note b {{ color:#0d2a63; }}
.caption-box {{
    background:#e6eefb; border-radius:8px; padding:.55rem .9rem; font-size:.88rem; font-weight:600;
    text-align:center; color:#16306b; margin: 0 .9rem;
}}
.warn {{ background:#fff4e3; border-left:4px solid {ORANGE}; border-radius:8px; padding:.55rem .8rem;
    font-size:.82rem; color:#6b4a12; margin-top:.6rem; }}

/* ---------- Kesimpulan ---------- */
.concl {{
    display:flex; align-items:center; gap:1rem; background:#e6eefb; border:1px solid #c5d5ef;
    border-radius:14px; padding: .9rem 1.3rem;
}}
.concl h4 {{ margin:0 0 .2rem 0; color:{NAVY}; font-weight:800; font-size:1.1rem; }}
.concl p {{ margin:0; font-size:.9rem; color:#1b2a4a; line-height:1.45; }}
.tagline {{
    background:{NAVY}; color:#fff; border-radius:14px; padding:.9rem 1.3rem; height:100%;
    display:flex; align-items:center; gap:1rem; font-style: italic; font-size:.85rem; font-weight:600;
}}

/* Slider periode */
div[data-testid="stSlider"] {{ background:#fff; border:1px solid #d6e0f2; border-radius:14px; padding: .35rem 1.3rem .1rem 1.3rem; }}

@media (max-width: 1100px) {{
    .kpi {{ gap: .55rem; padding-left: .7rem; padding-right: .7rem; }}
    .kpi .ic {{ flex-basis: 48px; }}
    .kpi .ic svg {{ width: 48px; height: 48px; }}
    .kpi .lb {{ font-size: .82rem; }}
    .kpi .vl {{ font-size: 1.38rem; }}
    .kpi .dl {{ font-size: .72rem; }}
}}
</style>
"""

# ---------------------------------------------------------------- Ikon SVG
ICON_COINS = """<svg width="64" height="64" viewBox="0 0 64 64">
<g fill="#f7c531" stroke="#d99a0b" stroke-width="2">
<ellipse cx="22" cy="48" rx="16" ry="6"/><path d="M6 48v-6c0 3 7 6 16 6s16-3 16-6v6c0 3-7 6-16 6S6 51 6 48z"/>
<ellipse cx="22" cy="38" rx="16" ry="6"/><path d="M6 38v-6c0 3 7 6 16 6s16-3 16-6v6c0 3-7 6-16 6S6 41 6 38z"/>
<ellipse cx="40" cy="26" rx="16" ry="6"/><path d="M24 26v-6c0 3 7 6 16 6s16-3 16-6v6c0 3-7 6-16 6s-16-3-16-6z"/>
<ellipse cx="40" cy="16" rx="16" ry="6"/></g></svg>"""

ICON_GROWTH = f"""<svg width="64" height="64" viewBox="0 0 64 64">
<rect x="6" y="40" width="12" height="18" rx="2" fill="{BLUE}"/><rect x="24" y="30" width="12" height="28" rx="2" fill="{BLUE}"/>
<rect x="42" y="20" width="12" height="38" rx="2" fill="{BLUE}"/>
<polyline points="6,30 24,18 34,24 56,6" fill="none" stroke="{NAVY}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<polygon points="46,4 58,4 58,16" fill="{NAVY}"/></svg>"""

ICON_PIE = f"""<svg width="64" height="64" viewBox="0 0 64 64">
<circle cx="30" cy="34" r="26" fill="{BLUE}"/>
<path d="M30 34 L30 6 A28 28 0 0 1 58 34 Z" fill="{ORANGE}"/>
<path d="M30 34 L58 34 A28 28 0 0 1 48 55 Z" fill="#f7c531"/></svg>"""


def _small(svg_path: str, color: str = "#fff") -> str:
    return f'<svg width="22" height="22" viewBox="0 0 24 24" fill="{color}">{svg_path}</svg>'


ICON_TREND = _small('<path d="M3 17l6-6 4 4 7-8-1.4-1.2L13 12.9 9 9l-7.4 7.4z"/><path d="M3 20h18v2H3z"/>')
ICON_BARS = _small('<path d="M4 20V10h4v10zM10 20V4h4v16zM16 20v-7h4v7z"/>')
ICON_GRID = _small('<path d="M3 3h8v8H3zM13 3h8v8h-8zM3 13h8v8H3zM13 13h8v8h-8z"/>')
ICON_STACK = _small('<path d="M4 4h16v4H4zM4 10h16v4H4zM4 16h16v4H4z"/>')
ICON_TABLE = _small('<path d="M3 3h18v18H3zm2 4v3h4V7zm6 0v3h8V7zM5 12v3h4v-3zm6 0v3h8v-3zM5 17v2h4v-2zm6 0v2h8v-2z"/>')


def kpi_card(icon: str, label: str, value: str, delta_html: str) -> str:
    return (
        f'<div class="kpi"><div class="ic">{icon}</div>'
        f'<div><div class="lb">{label}</div><div class="vl">{value}</div>'
        f'<div class="dl">{delta_html}</div></div></div>'
    )


def delta_html(value, suffix: str, tail: str = "", d: int = 2) -> str:
    """Segitiga hijau/merah + angka. value None/NaN -> tanda strip."""
    from data_loader import idn
    import math

    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "–"
    up = value >= 0
    cls, tri = ("up", "▲") if up else ("down", "▼")
    sign = "+" if up else "−"
    return f'<span class="{cls}">{tri} {sign}{idn(abs(value), d)}{suffix}</span> {tail}'


def panel_header(icon: str, title: str) -> str:
    return f'<div class="panel-h">{icon}<span>{title}</span></div>'
