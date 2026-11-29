"""Komponen UI Streamlit dan ikon SVG."""
from pathlib import Path
import streamlit as st

ICONS = {
    "coins": '<svg viewBox="0 0 24 24"><path d="M4 7c0-2 4-3 8-3s8 1 8 3-4 3-8 3-8-1-8-3Zm0 0v5c0 2 4 3 8 3s8-1 8-3V7M4 12v5c0 2 4 3 8 3s8-1 8-3v-5"/></svg>',
    "growth": '<svg viewBox="0 0 24 24"><path d="M4 19v-6h4v6H4Zm6 0V9h4v10h-4Zm6 0V4h4v15h-4ZM4 9l5-4 3 2 7-5"/></svg>',
    "trend": '<svg viewBox="0 0 24 24"><path d="m3 17 5-5 4 3 7-8M15 7h4v4"/></svg>',
    "pie": '<svg viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 9 9h-9V3Zm2 0a9 9 0 0 1 7 7h-7V3Z"/></svg>',
    "table": '<svg viewBox="0 0 24 24"><path d="M4 4h16v16H4V4Zm0 5h16M4 14h16M9 4v16M15 4v16"/></svg>',
}


def load_css():
    css = Path(__file__).resolve().parent.parent.joinpath("assets/style.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def icon(name):
    return f'<span class="svg-icon svg-icon-{name}">{ICONS.get(name, "")}</span>'


def header(title, icon_name="trend"):
    st.markdown(f'<div class="panel-title">{icon(icon_name)}<span>{title}</span></div>', unsafe_allow_html=True)


def kpi(label, value, sub="", icon_name="trend"):
    st.markdown(f'<div class="kpi"><div class="kpi-icon">{icon(icon_name)}</div><div class="kpi-content"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div></div>', unsafe_allow_html=True)


def how_to_read(what, how, finding):
    with st.expander("Cara membaca grafik ini"):
        st.markdown(f"**Apa yang ditunjukkan**  \n{what}\n\n**Cara membaca**  \n{how}\n\n**Temuan utama**  \n{finding}")
