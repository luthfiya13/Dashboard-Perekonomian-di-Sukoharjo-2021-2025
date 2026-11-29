"""Format angka Indonesia tanpa dependensi Streamlit."""
import math


def fmt(value, decimals=2):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "–"
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(value, decimals=2):
    return f"{fmt(value, decimals)}%"


def signed(value, decimals=2, suffix=""):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "–"
    sign = "+" if value >= 0 else "−"
    return f"{sign}{fmt(abs(value), decimals)}{suffix}"
