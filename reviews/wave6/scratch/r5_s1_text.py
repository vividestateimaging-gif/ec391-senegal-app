"""r5 s1 text: numbers in content/s1.md and analysis/s1/takeaways.md not covered by chart checks. From data/raw."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s1_text")
ECON, SSA = economies() - {"TWN"}, ssa()
h = pd.read_csv(os.path.join(RAW, "undp_hdr", "HDR25_Composite_indices_complete_time_series.csv"), encoding="latin-1", keep_default_na=False, na_values=[""])
hn = h[~h.iso3.str.startswith("ZZ")].set_index("iso3")
hs = h[h.iso3 == "ZZJ.SSA"].iloc[0]


def hr(col, iso, universe=None):
    v = {k: x for k, x in hn[col].dropna().items()}
    return rank_of(v, iso, True, universe)


g90, g23 = hs["hdi_1990"] - hn.loc["SEN", "hdi_1990"], hs["hdi_2023"] - hn.loc["SEN", "hdi_2023"]
L.add("s1.md L62 / HDI 0.377 (1990), gap 0.028 (1990) to 0.038 (2023)", "0.377, 0.028, 0.038", f"{hn.loc['SEN','hdi_1990']:.3f}, {g90:.4f}, {g23:.4f}", "undp_hdr",
      close(0.377, hn.loc["SEN", "hdi_1990"], dec=3) and close(0.028, g90, dec=3) and close(0.038, g23, dec=3))
rr = {y: hr(f"hdi_{y}", "SEN", SSA) for y in (1990, 2000, 2010, 2023)}
L.add("s1.md L62 / SSA HDI rank 20 of 31 (1990), 27 of 40 (2000), 29 of 47 (2010), 27 of 48 (2023)", "20/31, 27/40, 29/47, 27/48", rr, "undp_hdr",
      rr == {1990: (20, 31), 2000: (27, 40), 2010: (29, 47), 2023: (27, 48)})
pe = {p: hr("gnipc_2023", p)[0] - hr("hdi_2023", p)[0] for p in ("CIV", "GHA", "MLI")}
L.add("s1.md L66 / income rank minus HDI rank: CIV -21, GHA -8, MLI -10", "-21, -8, -10", pe, "undp_hdr", pe == {"CIV": -21, "GHA": -8, "MLI": -10})
m, e = hn.loc["SEN", "mys_2023"] / hs["mys_2023"], hn.loc["SEN", "eys_2023"] / hs["eys_2023"]
L.add("s1.md L68 / mean schooling 48% of region, expected 9.1 = 88% of 10.3", "48%, 88%", f"{100*m:.2f}, {100*e:.2f} ({hn.loc['SEN','eys_2023']:.2f} / {hs['eys_2023']:.2f})", "undp_hdr",
      close(48, 100 * m, dec=0) and close(88, 100 * e, dec=0))
L.add("s1.md L76 / literacy CIV 50% (2021), GHA 76% (2021), Mali none in 2019-2023", "50, 76, none",
      f"{wdi_val('SE.ADT.LITR.ZS','CIV',2021)}, {wdi_val('SE.ADT.LITR.ZS','GHA',2021)}, MLI years {sorted(wdi('SE.ADT.LITR.ZS')[wdi('SE.ADT.LITR.ZS').iso3=='MLI'].year.tolist())}", "wdi/SE.ADT.LITR.ZS",
      close(50, wdi_val("SE.ADT.LITR.ZS", "CIV", 2021), dec=0) and close(76, wdi_val("SE.ADT.LITR.ZS", "GHA", 2021), dec=0)
      and not any(2019 <= y <= 2023 for y in wdi("SE.ADT.LITR.ZS")[wdi("SE.ADT.LITR.ZS").iso3 == "MLI"].year))
L.add("s1.md L84 + takeaways / secondary 50.5% (2015) to 44.5% (2019); primary 84.9% (2015) to 83.3% (2019)", "50.5, 44.5, 84.9, 83.3",
      [round(wdi_val("SE.SEC.ENRR", "SEN", 2015), 2), round(wdi_val("SE.SEC.ENRR", "SEN", 2019), 2), round(wdi_val("SE.PRM.ENRR", "SEN", 2015), 2), round(wdi_val("SE.PRM.ENRR", "SEN", 2019), 2)], "wdi/SE.SEC.ENRR, SE.PRM.ENRR",
      close(50.5, wdi_val("SE.SEC.ENRR", "SEN", 2015), dec=1) and close(44.5, wdi_val("SE.SEC.ENRR", "SEN", 2019), dec=1) and close(84.9, wdi_val("SE.PRM.ENRR", "SEN", 2015), dec=1) and close(83.3, wdi_val("SE.PRM.ENRR", "SEN", 2019), dec=1))
t = wdi("SE.TER.ENRR")
st = t[t.iso3 == "SEN"].sort_values("year"); ft = t[t.iso3 == "SSF"].sort_values("year")
L.add("s1 takeaways L32 / SSA tertiary ends 2021, Senegal to 2024 (15.3%)", "2021, 2024, 15.3", f"{ft.year.max()}, {st.year.max()}, {st.value.iloc[-1]:.2f}", "wdi/SE.TER.ENRR",
      ft.year.max() == 2021 and st.year.max() == 2024 and close(15.3, st.value.iloc[-1], dec=1))
L.dump()
