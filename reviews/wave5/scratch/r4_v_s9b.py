"""T5.1 r4 verifier, section 9 part B: export mix and shares (BACI clean, raw Comtrade), oil and fish destinations,
ANSD monthly aggregates (clean file) with a raw-page check of a sample of the clean values."""
import sys, json, math, re, os, hashlib, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np
log = L.Log("s9b")
A = log.add
eco, ssa = L.economies(), L.ssa()
meta = L.meta()
H = pd.read_parquet("data/clean/trade_sen_hs6.parquet")
X = H[H.flow == "export"]
FH = "data/clean/trade_sen_hs6.parquet (BACI)"
def grp(y):
    d = X[X.year == y]
    v = lambda m: d[m].value_kusd.sum() / 1e6
    out = {"Crude oil (HS 2709)": v(d.hs4 == "2709"), "Petroleum gas (HS 2711)": v(d.hs4 == "2711"), "Refined petroleum products (HS 2710)": v(d.hs4 == "2710"),
           "Other fuels (rest of HS 27)": v((d.hs2 == "27") & ~d.hs4.isin(["2709", "2710", "2711"])), "Fish (HS 03)": v(d.hs2 == "03"), "Gold and precious metals (HS 71)": v(d.hs2 == "71")}
    out["Everything else"] = d.value_kusd.sum() / 1e6 - sum(out.values())
    out["_total"] = d.value_kusd.sum() / 1e6
    return out
G = {y: grp(y) for y in range(2019, 2025)}
def ct(f):
    return {r["cmdCode"]: r["primaryValue"] / 1e9 for r in json.load(open(f))["data"] if r.get("flowCode") == "X" and r.get("partnerCode") == 0}
C25 = {**ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_HS2709-2711_X.json"), **ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_AG2.json"), **ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_TOTAL.json")}
C24 = {**ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_HS2709-2711_X.json"), **ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_AG2.json"), **ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL.json")}
C23 = {**ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2023_HS2709-2711_X.json"), **ct("data/raw/comtrade/T1.2_comtrade_preview_SEN_2023_TOTAL.json")}
g25 = {"Crude oil (HS 2709)": C25["2709"], "Petroleum gas (HS 2711)": C25["2711"], "Refined petroleum products (HS 2710)": C25["2710"],
       "Other fuels (rest of HS 27)": C25["27"] - C25["2709"] - C25["2710"] - C25["2711"], "Fish (HS 03)": C25["03"], "Gold and precious metals (HS 71)": C25["71"]}
g25["Everything else"] = C25["TOTAL"] - sum(g25.values())
mx = 0; worst = None
for s_ in L.chart("s9-export-mix")["data"]["series"]:
    for x, y in zip(s_["x"], s_["y"]):
        ref = g25[s_["name"]] if x.startswith("2025") else G[int(x)][s_["name"]]
        if abs(y - ref) > mx:
            mx, worst = abs(y - ref), (s_["name"], x, y, ref)
A("s9-export-mix data", "7 groups x 7 years max abs diff, bn USD", 0, mx, FH + " + Comtrade 2025 raw", tol=0.00005, note=str(worst))
sh = lambda y: (G[y]["Crude oil (HS 2709)"] + G[y]["Petroleum gas (HS 2711)"]) / G[y]["_total"] * 100
A("home?/s9-export-mix", "crude+gas share 2023 BACI %", 0.4, sh(2023), FH)
A("home?/s9-export-mix", "crude+gas share 2024 BACI %", 13.6, sh(2024), FH)
A("home?/s9-export-mix", "crude+gas share 2025 Comtrade %", 28.5, (C25["2709"] + C25["2711"]) / C25["TOTAL"] * 100, "Comtrade 2025 raw")
A("s9-export-mix", "crude share 2024 BACI %", 13.5, G[2024]["Crude oil (HS 2709)"] / G[2024]["_total"] * 100, FH)
A("s9-export-mix", "crude share 2025 Comtrade %", 26.4, C25["2709"] / C25["TOTAL"] * 100, "Comtrade 2025 raw")
A("s9-export-mix", "total exports 2025 bn", 10.0, C25["TOTAL"], "Comtrade 2025 raw")
for yy, C in [(2023, C23), (2024, C24), (2025, C25)]:
    A("s9-export-mix", f"non-oil exports {yy} bn (Comtrade)", {2023: 4.2, 2024: 4.3, 2025: 5.7}[yy], C["TOTAL"] - C["2709"] - C["2710"] - C["2711"], f"Comtrade {yy} raw")
A("s9-export-mix note", "BACI 2024 total / crude bn", "6.83/0.92", f"{G[2024]['_total']:.2f}/{G[2024]['Crude oil (HS 2709)']:.2f}", FH)
A("s9-export-mix note", "Comtrade 2024 total / crude bn", "6.31/0.76", f"{C24['TOTAL']:.2f}/{C24['2709']:.2f}", "Comtrade 2024 raw")
b13 = min((X[(X.year == y) & (X.hs6 == "271113")].value_kusd.sum() / X[(X.year == y) & (X.hs4 == "2711")].value_kusd.sum() * 100) for y in range(2019, 2025))
A("s9-export-mix note", "HS 271113 share of HS 2711, min over 2019-2024 %", ">=98.7", f"{b13:.2f}", FH, status="match" if round(b13, 1) >= 98.7 else "mismatch")
# destinations 2024
def dest(cond):
    d = X[(X.year == 2024) & cond].groupby("partner_iso3").value_kusd.sum() / 1e3
    return d.sort_values(ascending=False)
cr, fi = dest(X.hs4 == "2709"), dest(X.hs2 == "03")
reg = lambda i: meta.loc[i, "region"] if i in meta.index else "none"
A("s9-oil-destinations", "crude total 2024 USD m / partners", "919/13", f"{cr.sum():.0f}/{(cr > 0).sum()}", FH)
for iso, v in [("CHN", 63.5), ("NLD", 9.4), ("ESP", 8.3), ("USA", 8.2), ("ITA", 3.5)]:
    A("s9-oil-destinations", f"crude {iso} share %", v, cr[iso] / cr.sum() * 100, FH)
eu = cr[[reg(i) == "Europe & Central Asia" for i in cr.index]]
A("s9-oil-destinations", "crude to Europe % (WB Europe & Central Asia)", 27.6, eu.sum() / cr.sum() * 100, FH, note="members: " + ",".join(eu.index))
A("s9-oil-destinations", "crude to SSA %", 0.7, cr[[i in ssa for i in cr.index]].sum() / cr.sum() * 100, FH)
A("s9-oil-destinations", "fish total 2024 USD m", 422, fi.sum(), FH)
A("s9-oil-destinations", "fish CIV share %", 23.9, fi["CIV"] / fi.sum() * 100, FH)
A("s9-oil-destinations", "fish Europe share %", 40.2, fi[[reg(i) == "Europe & Central Asia" for i in fi.index]].sum() / fi.sum() * 100, FH)
A("s9-oil-destinations", "fish SSA share %", 38.5, fi[[i in ssa for i in fi.index]].sum() / fi.sum() * 100, FH)
od = L.chart("s9-oil-destinations")["data"]["series"]
nm2iso = {"China": "CHN", "Netherlands": "NLD", "Spain": "ESP", "United States": "USA", "Germany": "DEU", "Italy": "ITA", "Gibraltar": "GIB", "Mali": "MLI",
          "Côte d'Ivoire": "CIV", "France": "FRA", "Guinea": "GIN"}
for s_, src in [(od[0], cr), (od[1], fi)]:
    shown_named = [n for n in s_["x"] if n != "All others"]
    mxd = max(abs(y - src[nm2iso[n]]) for n, y in zip(s_["x"], s_["y"]) if n != "All others")
    oth = [y for n, y in zip(s_["x"], s_["y"]) if n == "All others"][0]
    A("s9-oil-destinations data", f"{s_['name'][:20]} named partners max abs diff USD m", 0, mxd, FH, tol=0.0005)
    A("s9-oil-destinations data", f"{s_['name'][:20]} All others USD m", oth, src.sum() - sum(src[nm2iso[n]] for n in shown_named), FH, tol=0.0005)
# ---- ANSD monthly (clean file; sample checked against raw bulletin pages) ----
M = pd.read_csv("data/clean/ansd_bmsce_monthly.csv")
FM = "data/clean/ansd_bmsce_monthly.csv (from data/raw/ansd/bmsce_*.pdf)"
def ser(series, measure):
    d = M[(M.series == series) & (M.measure == measure)]
    return d.set_index("period").value_std
def txt(p):
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return open(cp, encoding="utf-8").read()
print("measures:", M.groupby(["series", "measure", "unit", "unit_std"]).size().to_string())
samp = M[M.period.isin(["2023-06", "2024-06", "2024-07", "2024-08", "2024-09", "2025-02", "2025-05", "2025-12", "2026-03", "2026-09"])]
ok = bad = 0; badl = []
for _, r in samp.iterrows():
    t = txt(r.bulletin_file)
    pg = t[t.find(f"[[page {int(r.pdf_page)}]]"):t.find(f"[[page {int(r.pdf_page) + 1}]]")].replace(" ", " ").replace("\xa0", " ")
    v = r.value
    cands = {f"{v:,.0f}".replace(",", " "), f"{v:,.1f}".replace(",", " ").replace(".", ","), f"{v:.0f}"}
    if any(c in pg for c in cands):
        ok += 1
    else:
        bad += 1; badl.append((r.period, r.series, r.measure, v, r.bulletin_file.split("/")[-1], int(r.pdf_page)))
A("s9 ANSD clean vs raw", f"sample of {ok + bad} clean values found on their raw bulletin page", ok + bad, ok, FM, tol=0, note=str(badl[:8]))
crv, crt = ser("exports_crude_oil", "value"), ser("exports_crude_oil", "net_weight")
lgv, lgt = ser("exports_lng", "value"), ser("exports_lng", "net_weight")
opv, totv = ser("exports_other_petroleum_products", "value"), ser("exports_total", "value")
imt = ser("imports_crude_oil", "net_weight")
unit = M[(M.series == "exports_crude_oil") & (M.measure == "value")].unit_std.iloc[0]
k = 1e3 if "million" in str(unit).lower() else 1.0   # shown in billion FCFA
mr = L.chart("s9-monthly-ramp")["data"]["series"]
for s_, src in [(mr[0], crv), (mr[1], lgv), (mr[2], opv)]:
    mxd = max(abs(y - src.get(x, np.nan) / k) for x, y in zip(s_["x"], s_["y"]) if y is not None)
    A("s9-monthly-ramp data", f"{s_['name'][:22]} max abs diff bn FCFA", 0, mxd, FM, tol=0.0005)
mt = L.chart("s9-monthly-tonnes")["data"]["series"]
for s_, src in [(mt[0], crt), (mt[1], lgt), (mt[2], imt)]:
    mxd = max(abs(y - src.get(x, np.nan) / 1e3) for x, y in zip(s_["x"], s_["y"]) if y is not None)
    A("s9-monthly-tonnes data", f"{s_['name'][:22]} max abs diff kt", 0, mxd, FM, tol=0.0005)
y25 = [f"2025-{m:02d}" for m in range(1, 13)]; s26 = [f"2026-{m:02d}" for m in range(1, 10)]; s25 = [f"2025-{m:02d}" for m in range(1, 10)]
A("s9-monthly-ramp", "crude+LNG share of 2025 exports %", 28.3, (crv[y25].sum() + lgv.reindex(y25).fillna(0).sum()) / totv[y25].sum() * 100, FM)
A("s9-monthly-ramp", "crude+LNG share Jan-Sep 2026 %", 34.5, (crv[s26].sum() + lgv[s26].sum()) / totv[s26].sum() * 100, FM)
A("s9-monthly-ramp", "2025 crude months min / max bn", "36/303", f"{crv[y25].min() / k:.0f}/{crv[y25].max() / k:.0f}", FM)
A("s9-monthly-ramp", "Sep 2024 crude bn / kt", "117.5/333", f"{crv['2024-09'] / k:.1f}/{crt['2024-09'] / 1e3:.0f}", FM)
first10 = [p for p in crv.index if p >= "2023-06" and crv[p] / totv[p] > 0.10][0]
A("s9-monthly-ramp", "first month crude > 10% of exports", "2024-09", first10, FM)
A("s9-monthly-ramp", "first LNG month, bn / kt", "2025-05 9.0/36", f"{[p for p in lgv.index if lgv[p] > 0][0]} {lgv['2025-05'] / k:.1f}/{lgt['2025-05'] / 1e3:.0f}", FM)
A("s9-monthly-ramp", "crude Jun-Dec 2023 bn", 10.7, crv[[f"2023-{m:02d}" for m in range(6, 13)]].sum() / k, FM)
A("s9-monthly-ramp", "crude Jan-May 2024 bn", 8.4, crv[[f"2024-{m:02d}" for m in range(1, 6)]].sum() / k, FM)
A("s9-monthly-ramp", "crude Jun/Jul/Aug 2024 bn", "2.2/0.2/0.5", "/".join(f"{crv[p] / k:.1f}" for p in ("2024-06", "2024-07", "2024-08")), FM)
A("s9-monthly-ramp", "other products Jul 2024 bn", 163.5, opv["2024-07"] / k, FM)
opt = ser("exports_other_petroleum_products", "net_weight")
uv = lambda v, t, p: (v[p] / k) * 1e9 / (t[p] * 1e3)   # bn FCFA over tonnes -> FCFA per kg
A("s9-monthly-ramp note", "unit values FCFA/kg: other Jul/Jun/Aug 2024, crude Sep 2024", "549/556/553/353",
  "/".join(f"{x:.0f}" for x in (uv(opv, opt, "2024-07"), uv(opv, opt, "2024-06"), uv(opv, opt, "2024-08"), uv(crv, crt, "2024-09"))), FM)
A("s9-monthly-tonnes", "crude 2025 Mt", 5.12, crt[y25].sum() / 1e6, FM)
A("s9-monthly-tonnes", "crude 2025 value bn FCFA", 1528, crv[y25].sum() / k, FM)
A("s9-monthly-tonnes", "crude Jan-Sep 2026 / 2025 Mt", "4.29/3.79", f"{crt[s26].sum() / 1e6:.2f}/{crt[s25].sum() / 1e6:.2f}", FM)
A("s9-monthly-tonnes", "tonnes change %", 13.1, (crt[s26].sum() / crt[s25].sum() - 1) * 100, FM)
A("s9-monthly-tonnes", "value change %", 33.0, (crv[s26].sum() / crv[s25].sum() - 1) * 100, FM)
A("s9-monthly-tonnes", "unit value change %", 17.5, ((crv[s26].sum() / crt[s26].sum()) / (crv[s25].sum() / crt[s25].sum()) - 1) * 100, FM)
for yy, v in [(2023, 1.32), (2024, 1.18), (2025, 1.42)]:
    A("s9-monthly-tonnes", f"crude imports {yy} Mt", v, imt[[f"{yy}-{m:02d}" for m in range(1, 13)]].sum() / 1e6, FM)
A("s9 text", "months of production: annual (Jun 2024-Dec 2025) / monthly (Jun 2024-Sep 2026)", "19/28", f"{(2025 - 2024) * 12 + 12 - 6 + 1}/{(2026 - 2024) * 12 + 9 - 6 + 1}", "BCEAO first-oil date + data ends")
log.save()
