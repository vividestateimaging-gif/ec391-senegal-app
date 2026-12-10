"""r5 s5 text: numbers in content/s5.md and analysis/s5/takeaways.md beyond the chart checks."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s5_text")
AGG = {"A5_A7", "APEC", "ASEAN", "E", "EA19", "EU15", "EU27_2020", "EU28", "EU28XEU15", "F", "G20", "NAFTA", "OECD", "S2", "S2_S8", "WXD", "WXOECD", "W_O"}
sh = pd.read_csv(os.path.join(RAW, "oecd_tiva", "tiva2025_mainsh_total_allareas.csv"), usecols=["MEASURE", "REF_AREA", "TIME_PERIOD", "OBS_VALUE"])
lv = pd.read_csv(os.path.join(RAW, "oecd_tiva", "tiva2025_mainlv_total_allareas.csv"), usecols=["MEASURE", "REF_AREA", "TIME_PERIOD", "OBS_VALUE"])
sh = sh[~sh.REF_AREA.isin(AGG)]; lv = lv[~lv.REF_AREA.isin(AGG)]
TS = sh.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
TV = lv.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
par = TS["EXGR_FVA"] + TS["FEXGR_DVA"]
p95 = {k[0]: v for k, v in par.items() if k[1] == 1995}
sen = {y: par[("SEN", y)] for y in range(1995, 2023)}
low = min(sen, key=sen.get)
L.add("s5.md L27 + takeaways / participation 1995 rank 35 of 80; low 33.5% in 2016", "35 of 80; 33.5 (2016)", f"{rank_of(p95, 'SEN')}; {sen[low]:.2f} ({low})", "oecd_tiva mainsh",
      rank_of(p95, "SEN") == (35, 80) and low == 2016 and close(33.5, sen[low], dec=1))
gap = (TS["EXGR_FVA"] - 100 * TV["EXGR_FVA"] / TV["EXGR"]).abs().max()
L.add("s5 takeaways L13 / TiVA identity: max gap between published FVA share and FVA/gross exports 0.0035 points", "0.0035", f"{gap:.4f}", "oecd_tiva mainsh vs mainlv", close(0.0035, gap, dec=4))
wb = pd.read_csv(os.path.join(CLEAN, "gvc_wb_country_year.csv"))
r = wb[(wb.iso3 == "SEN") & (wb.year == 2022) & (wb.wb_source_table == "tiva")].iloc[0]
L.add("s5 takeaways L16 / WB GVC-related trade 2,321 on WB exports 6,240 (94.6% of TiVA's 2022 total)", "2321, 6240, 94.6", f"{r.gvc:.0f}, {r.gross_exports:.0f}, {100*r.gross_exports/TV['EXGR'][('SEN',2022)]:.2f}",
      "data/clean/gvc_wb_country_year.csv + oecd_tiva", close(2321, r.gvc, dec=0) and close(6240, r.gross_exports, dec=0) and close(94.6, 100 * r.gross_exports / TV["EXGR"][("SEN", 2022)], dec=1))
oe = wb[(wb.wb_source_table == "tiva") & (wb.year == 2022) & (~wb.iso3.isin(["ROW", "WLD"]))]
oe = dict(zip(oe.iso3, oe.forwardness))
L.add("s5.md L61 / CIV forwardness 0.22 (2022), 18 of 80, 5 of 8 (1 = most upstream)", "0.22, 18/80, 5/8", f"{oe['CIV']:.3f}, {rank_of(oe, 'CIV')}, {rank_of(oe, 'CIV', True, ssa())}",
      "data/clean/gvc_wb_country_year.csv (WB GVC, OECD tables)", close(0.22, oe["CIV"], dec=2) and rank_of(oe, "CIV") == (18, 80) and rank_of(oe, "CIV", True, ssa()) == (5, 8))
L.dump()
