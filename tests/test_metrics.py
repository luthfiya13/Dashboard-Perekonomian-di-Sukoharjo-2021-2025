import math
from pdrb.data import load_data
from pdrb.fmt import fmt
from pdrb.metrics import cagr_from_total, contribution, contribution_top_with_other, implicit_deflator, median_growth

def test_reference_values():
    d=load_data(); total,sector=d["total"],d["sector"]
    assert math.isclose(float(total.loc[total.Tahun==2025,"PDRB_ADHB_Triliun"].iloc[0]),53.49,abs_tol=.01)
    assert math.isclose(cagr_from_total(total,"PDRB_ADHB_Miliar",2021,2025),8.22,abs_tol=.01)
    assert math.isclose(cagr_from_total(total,"PDRB_ADHK_Miliar",2021,2025),5.28,abs_tol=.01)
    for actual,expected in zip(implicit_deflator(total).dropna().Inflasi_Implisit,[3.89,3.43,2.31,1.57]): assert math.isclose(actual,expected,abs_tol=.02)
    med=median_growth(sector,[2021,2022,2023,2024,2025]); assert math.isclose(med.iloc[0],10.71,abs_tol=.01); assert math.isclose(med.iloc[-1],-.58,abs_tol=.01)
    assert fmt(53.48929,2)=="53,49" and fmt(3371.91,2)=="3.371,91"

def test_shapes_and_short_periods():
    d=load_data(); assert len(d["sector"])==85 and len(d["total"])==5; assert cagr_from_total(d["total"],"PDRB_ADHB_Miliar",2025,2025) is None

def test_contribution_total_and_other():
    d = load_data(); all_contrib = contribution(d["sector"], 2025)
    top, total_andil = contribution_top_with_other(d["sector"], 2025, 6)
    assert math.isclose(all_contrib["Andil_pp"].sum(), 5.48, abs_tol=.01)
    assert math.isclose(all_contrib.loc[all_contrib.Kode == "C", "Andil_pp"].iloc[0], 1.56, abs_tol=.01)
    assert math.isclose(all_contrib.loc[all_contrib.Kode == "G", "Andil_pp"].iloc[0], 1.00, abs_tol=.01)
    excluded = ["C", "G", "J", "I", "F", "H"]
    assert math.isclose(all_contrib.loc[~all_contrib.Kode.isin(excluded), "Andil_pp"].sum(), 1.02, abs_tol=.01)
    assert math.isclose(top.iloc[-1]["Andil_pp"], 1.02, abs_tol=.02)
    assert math.isclose(top["Andil_pp"].sum(), total_andil, abs_tol=.001)
    assert top.iloc[-1]["Label"] == "Lainnya"
