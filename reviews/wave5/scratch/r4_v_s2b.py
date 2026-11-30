"""T5.1 r4 verifier, section 2 part B: WGI, CPI, B-READY, LPI, Doing Business, index-ranks."""
import sys, json, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np

log = L.Log("s2b")
A = log.add
eco, ssa = L.economies(), L.ssa()
meta = L.meta(); AGG = set(meta.index[meta.is_agg])

def apijson(path):
    """WB API JSON -> wide. Doing Business JSON also carries sub-national cities under the same iso3
    (e.g. Beijing, Shanghai under CHN): keep the national entry (name == WB country name)."""
    d = json.load(open(path))[1]
    # some WB API rows carry an empty iso3 (seen: Congo Dem. Rep., Serbia, Taiwan China, Yemen): map by name
    name2iso = {"Congo, Dem. Rep.": "COD", "Serbia": "SRB", "Taiwan, China": "TWN", "Yemen, Rep.": "YEM", "Timor-Leste": "TLS"}
    rows = [(x["countryiso3code"] or name2iso.get(x["country"]["value"], ""), int(x["date"]), x["value"], x["country"]["value"]) for x in d
            if x["value"] is not None and (x["countryiso3code"] or x["country"]["value"] in name2iso)]
    df = pd.DataFrame(rows, columns=["iso3", "year", "v", "name"])
    dup = df.duplicated(["iso3", "year"], keep=False)
    names = meta["name"].to_dict()
    keep = ~dup | (df.name == df.iso3.map(names))
    df = df[keep].drop_duplicates(["iso3", "year"], keep="last")
    return df.pivot(index="iso3", columns="year", values="v")

# ---------------- WGI ----------------
dims = [("VA", "Voice and Accountability", 60.7, 44.4, (95, 208), (9, 48), (12, 47)),
        ("PV", "Political Stability", 62.7, 54.2, (137, 215), (16, 48), (19, 47)),
        ("GE", "Government Effectiveness", 57.5, 38.1, (89, 213), (6, 48), (10, 47)),
        ("RQ", "Regulatory Quality", 51.0, 43.2, (124, 213), (10, 48), (8, 47)),
        ("RL", "Rule of Law", 55.5, 45.5, (119, 215), (10, 48), (7, 47)),
        ("CC", "Control of Corruption", 51.1, 34.1, (88, 215), (6, 48), (8, 47))]
peer_shown = {"VA": ("18 of 48", "7 of 48", "35 of 48"), "PV": ("29 of 48", "9 of 48", "48 of 48"),
              "GE": ("12 of 48", "7 of 48", "41 of 48"), "RQ": ("8 of 48", "9 of 48", "30 of 48"),
              "RL": ("17 of 48", "8 of 48", "34 of 48"), "CC": ("13 of 48", "9 of 48", "28 of 48")}
est_shown = {"VA": 0.16, "PV": -0.17, "GE": 0.25, "RQ": -0.26, "RL": -0.19, "CC": 0.15}
radar = L.chart("s2-wgi-radar")
improved = 0
for k, name, sc, avg, gw, gr_, g05 in dims:
    est, fe = L.wdi_wide(f"GOV_WGI_{k}.EST", "data/raw/wgi")
    scw, fs = L.wdi_wide(f"GOV_WGI_{k}.SC", "data/raw/wgi")
    allw = set(est.index)  # WGI universe incl. non-WB economies, no aggregates in DS3
    A("home/s2/s2-wgi-ranks", f"{k} score 2025", sc, scw.loc["SEN", 2025], fs)
    A("s2-wgi-ranks", f"{k} estimate 2025", est_shown[k], est.loc["SEN", 2025], fe)
    ss = scw[2025][scw.index.isin(ssa)].dropna()
    A("s2/s2-wgi-ranks", f"{k} SSA avg score", avg, ss.mean(), fs, note=f"n={len(ss)}")
    g = L.rank(est[2025], universe=allw)
    r = L.rank(est[2025], universe=ssa)
    A("home/s2/s2-wgi-ranks", f"{k} global rank", gw, g, fe)
    A("home/s2/s2-wgi-ranks", f"{k} SSA rank", gr_, r, fe)
    g_sc = L.rank(scw[2025], universe=allw)
    A("s2-wgi-ranks note", f"{k} rank on score = rank on estimate", g, g_sc, fs)
    r05 = L.rank(est[2005], universe=ssa)
    A("s2-wgi-ranks", f"{k} SSA rank 2005", g05, r05, fe)
    improved += r[0] < r05[0]
    for iso, shown in zip(["CIV", "GHA", "MLI"], peer_shown[k]):
        rr = L.rank(est[2025], iso=iso, universe=ssa)
        A("s2-wgi-ranks", f"{k} {iso} SSA rank", shown, f"{rr[0]} of {rr[1]}", fe)
    above = scw.loc["SEN", 2025] > ss.mean()
    A("s2/s2-wgi-radar", f"{k} SEN above SSA avg", "True", str(above), fs)
    j = [d for d, _ in [("VA", 0), ("PV", 1), ("GE", 2), ("RQ", 3), ("RL", 4), ("CC", 5)]].index(k)
    for s in radar["data"]["series"]:
        ref = ss.mean() if s["iso3"] == "SSF" else scw.loc[s["iso3"], 2025]
        A("s2-wgi-radar data", f"{k} {s['iso3']}", round(s["values"][j], 4), ref, fs, tol=0.0005)
    if k in ("GE", "CC"):
        best = all(scw.loc["SEN", 2025] > scw.loc[i, 2025] for i in ("CIV", "GHA", "MLI"))
        A("s2/s2-wgi-radar", f"{k} SEN above all 3 peers", "True", str(best), fs)
    if k == "RL":
        c = L.chart("s2-wgi-rule-of-law"); mx = 0
        for s in c["data"]["series"]:
            for x, y in zip(s["x"], s["y"]):
                if y is None:
                    continue
                ref = scw[x][scw.index.isin(ssa)].dropna().mean() if s["iso3"] == "SSF" else scw.loc[s["iso3"], x]
                mx = max(mx, abs(y - ref))
        A("s2-wgi-rule-of-law data", "all series max abs diff", 0, mx, fs, tol=0.0005)
        best_year = min(range(2005, 2026), key=lambda y: (L.rank(est[y], universe=ssa)[0] if not math.isnan(est.loc["SEN"].get(y, float("nan"))) else 999, y))
        A("s2/s2-wgi-rule-of-law", "RL best regional year", 2005, best_year, fe)
A("s2/s2-wgi-ranks", "dimensions with improved SSA rank since 2005", 4, improved, "data/raw/wgi/*EST*", tol=0)

# ---------------- CPI ----------------
fc = "data/raw/ti_cpi/CPI2025_Results.xlsx"
ts = L.xlsx_strict(fc, "CPI Timeseries 2012 - 2025")
hdr_i = next(i for i, r in enumerate(ts) if r and r[0] == "Country / Territory")
hdr = [h.replace("CPI Score", "CPI score") if isinstance(h, str) else h for h in ts[hdr_i]]
T = pd.DataFrame(ts[hdr_i + 1:], columns=hdr)
for y in range(2012, 2026):
    if f"Rank {y}" not in T.columns:
        T[f"Rank {y}"] = np.nan  # TI file has no rank column for 2012-2016
T = T[T["ISO3"].notna()].set_index("ISO3")
cur = L.xlsx_strict(fc, "CPI2025")
h2 = next(i for i, r in enumerate(cur) if r and r[0] == "Country / Territory")
C = pd.DataFrame(cur[h2 + 1:], columns=cur[h2]); C = C[C["ISO3"].notna()].set_index("ISO3")
crk = L.chart("s2-cpi-ranks")
hh = L.xlsx_strict(fc, "CPI Historical")
hi_ = next(i for i, r in enumerate(hh) if r and r[0] == "Country / Territory")
H = pd.DataFrame(hh[hi_ + 1:], columns=hh[hi_]); H = H[H["ISO3"].notna()]
H["Year"] = H["Year"].astype(int)
for row in crk["data"]["rows"]:
    y = int(row[0])
    Hy = H[H.Year == y].set_index("ISO3")
    sc = pd.to_numeric(Hy["CPI score"], errors="coerce").dropna()
    A("s2-cpi-ranks", f"{y} SEN score", row[1], sc["SEN"], fc + " [CPI Historical]")
    g = L.rank(sc)
    r = L.rank(sc, universe=ssa)
    A("s2-cpi-ranks", f"{y} global rank", row[4], f"{g[0]} of {g[1]}", fc + " [CPI Historical]")
    A("s2-cpi-ranks", f"{y} SSA rank", row[5], f"{r[0]} of {r[1]}", fc + " [CPI Historical]")
    A("s2-cpi-ranks note", f"{y} own rank = TI rank", g[0], Hy.loc["SEN", "Rank"], fc + " [CPI Historical]")
    ssm = sc[sc.index.isin(ssa)].mean()
    A("s2-cpi-ranks", f"{y} SSA avg", row[3], ssm, fc + " [CPI Historical]")
    A("s2-cpi-ranks", f"{y} sources", row[6], Hy.loc["SEN", "Number of sources"], fc + " [CPI Historical]")
    lo, hi = Hy.loc["SEN", "Lower CI"], Hy.loc["SEN", "Upper CI"]
    A("s2-cpi-ranks", f"{y} 90% CI (TI Lower/Upper CI)", row[2], f"{L.r1(lo, 0):.0f} to {L.r1(hi, 0):.0f}", fc + " [CPI Historical]", note=f"{lo:.2f}-{hi:.2f}")
    # cross-check vs the timeseries sheet
    sct = pd.to_numeric(T[f"CPI score {y}"], errors="coerce")
    A("s2-cpi (raw consistency)", f"{y} SEN score timeseries vs historical", sc["SEN"], sct["SEN"], fc)
mis = 0
for y in range(2012, 2026):
    Hy = H[H.Year == y].set_index("ISO3")
    sc = pd.to_numeric(Hy["CPI score"], errors="coerce").dropna()
    mis += int((sc.rank(ascending=False, method="min") != pd.to_numeric(Hy.loc[sc.index, "Rank"])).sum())
A("s2-cpi-trend note", "own ranks vs TI ranks, all countries 2012-2025, diffs", 0, mis, fc + " [CPI Historical]", tol=0)
if True:
    y = 2025
    if y == 2025:
        A("s2-cpi-trend note", "2025 CI (TI Lower/Upper CI)", "44.1 to 47.9", f"{C.loc['SEN','Lower CI']:.1f} to {C.loc['SEN','Upper CI']:.1f}", fc)
ns = [int((H.Year == y).sum()) for y in range(2012, 2026)]
A("s2-cpi-trend note", "N range 2012-2025", "168 to 182", f"{min(ns)} to {max(ns)}", fc)
for iso, s_, rr in [("CIV", 43, "10 of 48"), ("GHA", 43, "10 of 48"), ("MLI", 28, "27 of 48")]:
    sc = pd.to_numeric(T["CPI score 2025"], errors="coerce").dropna()
    A("s2/s2-cpi-trend", f"{iso} 2025 score", s_, sc[iso], fc)
    r = L.rank(sc, iso=iso, universe=ssa)
    A("s2/s2-cpi-trend", f"{iso} 2025 SSA rank", rr, f"{r[0]} of {r[1]}", fc)
c = L.chart("s2-cpi-trend"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        sc = pd.to_numeric(H[H.Year == x].set_index("ISO3")["CPI score"], errors="coerce")
        ref = sc[sc.index.isin(ssa)].mean() if s["iso3"] == "SSF" else sc[s["iso3"]]
        mx = max(mx, abs(y - ref))
A("s2-cpi-trend data", "all series max abs diff", 0, mx, fc, tol=0.0005)

# ---------------- B-READY ----------------
codes = [("P1.RF", "Pillar 1: Regulatory Framework"), ("P2.PS", "Pillar 2: Public Services"), ("P3.OE", "Pillar 3: Operational Efficiency"),
         ("BE.OS", "Topic: Business Entry"), ("BL.OS", "Topic: Business Location"), ("US.OS", "Topic: Utility Services"),
         ("LB.OS", "Topic: Labor"), ("FS.OS", "Topic: Financial Services"), ("IT.OS", "Topic: International Trade"),
         ("TX.OS", "Topic: Taxation"), ("DR.OS", "Topic: Dispute Resolution"), ("MC.OS", "Topic: Market Competition"),
         ("BI.OS", "Topic: Business Insolvency"), ("IT.P1", "International Trade, pillar 1: regulations"),
         ("IT.P2", "International Trade, pillar 2: public services"), ("IT.P3", "International Trade, pillar 3: efficiency of importing and exporting")]
bt = L.chart("s2-bready-topics")
rowmap = {r[0]: r for r in bt["data"]["rows"]}
for code, label in codes:
    w, f = L.wdi_wide(f"IC.BRE.{code}")
    yr = max(c for c in w.columns if w[c].notna().sum() > 50)
    v = w[yr]
    v = v[v.index.isin(eco)].dropna()
    vs = v[v.index.isin(ssa)]
    row = rowmap[label]
    A("s2-bready-topics", f"{code} SEN score", row[1], v["SEN"], f, note=f"year col {yr}, N={len(v)}, SSA n={len(vs)}")
    A("s2-bready-topics", f"{code} SSA avg", row[2], vs.mean(), f)
    A("s2-bready-topics", f"{code} all-100 avg", row[3], v.mean(), f)
    g = L.rank(v); r = L.rank(v, universe=ssa)
    A("home/s2/s2-bready-topics", f"{code} global rank", row[4], f"{g[0]} of {g[1]}", f)
    A("home/s2/s2-bready-topics", f"{code} SSA rank", row[5], f"{r[0]} of {r[1]}", f)
    for j, iso in [(6, "CIV"), (7, "GHA"), (8, "MLI")]:
        A("s2-bready-topics", f"{code} {iso} score", row[j], v[iso], f)
# pillars chart
bp = L.chart("s2-bready-pillars")
for j, code in enumerate(["P1.RF", "P2.PS", "P3.OE"]):
    w, f = L.wdi_wide(f"IC.BRE.{code}")
    yr = max(c for c in w.columns if w[c].notna().sum() > 50)
    v = w[yr][w.index.isin(eco)].dropna()
    for s in bp["data"]["series"]:
        ref = v[v.index.isin(ssa)].mean() if s["iso3"] == "SSF" else v[s["iso3"]]
        A("s2-bready-pillars data", f"{code} {s['iso3']}", round(s["y"][j], 4), ref, f, tol=0.0005)
# topic best/worst
topic_r = {}
for code, label in codes[3:13]:
    w, f = L.wdi_wide(f"IC.BRE.{code}")
    yr = max(c for c in w.columns if w[c].notna().sum() > 50)
    v = w[yr][w.index.isin(eco)].dropna()
    topic_r[label] = L.rank(v, universe=ssa)[0]
best = min(topic_r, key=topic_r.get); worst = max(topic_r, key=topic_r.get)
A("s2/s2-bready-topics", "best topic in region", "Topic: Labor (4)", f"{best} ({topic_r[best]})", "IC.BRE.*")
A("s2/s2-bready-topics", "worst topic in region", "Topic: Business Entry (14)", f"{worst} ({topic_r[worst]})", "IC.BRE.*")

# ---------------- LPI ----------------
comp = [("OVRL", "Overall LPI", "2.25", "2.45", "141 of 160", "28 of 39", ("2 of 39", "13 of 39", "10 of 39")),
        ("CUST", "Customs", "2.17", "2.27", "130 of 160", "23 of 39", ("2 of 39", "11 of 39", "24 of 39")),
        ("INFR", "Infrastructure", "2.22", "2.20", "118 of 160", "18 of 39", ("2 of 39", "9 of 39", "14 of 39")),
        ("ITRN", "International shipments", "2.36", "2.52", "128 of 160", "25 of 39", ("3 of 39", "18 of 39", "12 of 39")),
        ("LOGS", "Logistics competence", "2.11", "2.39", "149 of 160", "32 of 39", ("1 of 39", "10 of 39", "17 of 39")),
        ("TRAC", "Tracking and tracing", "2.11", "2.50", "150 of 160", "33 of 39", ("2 of 39", "16 of 39", "3 of 39")),
        ("TIME", "Timeliness", "2.52", "2.77", "145 of 160", "31 of 39", ("5 of 39", "16 of 39", "18 of 39"))]
below = 0
def lpi_json(code):
    p = f"data/raw/lpi/LP.LPI.{code}.XQ_source66.json"
    return apijson(p), p
for code, lab, s_, a_, g_, r_, peers in comp:
    w, f = lpi_json(code)
    wc, fcsv = L.wdi_wide(f"LP.LPI.{code}.XQ", "data/raw/lpi")
    dd = max(abs(w.loc[i, y] - wc.loc[i, y]) for i in w.index if i in wc.index for y in (2007, 2010, 2012, 2014, 2016, 2018)
             if not math.isnan(w.loc[i].get(y, float("nan"))) and not math.isnan(wc.loc[i].get(y, float("nan"))))
    A("s2-lpi (raw consistency)", f"{code} JSON vs CSV max diff 2007-2018", 0, dd, f + " vs " + fcsv, tol=0.0051, note="CSV is rounded to 2 decimals")
    v = w[2018][~w.index.isin(AGG)].dropna()
    vs = v[v.index.isin(ssa)]
    A("home/s2/s2-lpi-ranks", f"{code} SEN 2018", s_, v["SEN"], f)
    A("s2/s2-lpi-ranks", f"{code} SSA avg 2018", a_, vs.mean(), f, note=f"n={len(vs)}")
    g = L.rank(v); r = L.rank(v, universe=ssa)
    A("home/s2/s2-lpi-ranks", f"{code} global rank", g_, f"{g[0]} of {g[1]}", f)
    A("home/s2/s2-lpi-ranks", f"{code} SSA rank", r_, f"{r[0]} of {r[1]}", f)
    try:
        rk, frk = L.wdi_wide(f"LP.LPI.{code}.RK", "data/raw/lpi")
        A("s2-lpi-ranks note", f"{code} official rank 2018", int(g_.split()[0]), rk.loc["SEN", 2018], frk)
    except FileNotFoundError:
        pass
    for iso, shown in zip(["CIV", "GHA", "MLI"], peers):
        rr = L.rank(v, iso=iso, universe=ssa)
        A("s2-lpi-ranks", f"{code} {iso} SSA rank", shown, f"{rr[0]} of {rr[1]}", f)
    if code != "OVRL":
        below += v["SEN"] < vs.mean()
    c = L.chart("s2-lpi-components")
    j = [x[0] for x in comp].index(code)
    for s in c["data"]["series"]:
        ref = vs.mean() if s["iso3"] == "SSF" else v[s["iso3"]]
        A("s2-lpi-components data", f"{code} {s['iso3']}", round(s["y"][j], 4), ref, f, tol=0.0005)
A("s2/s2-lpi-ranks", "components below SSA avg", 5, below, "data/raw/lpi", tol=0)
w, f = lpi_json("OVRL")
lb, flb = L.wdi_wide("LP.LPI.OVRL.RK.LB", "data/raw/lpi")
ub, fub = L.wdi_wide("LP.LPI.OVRL.RK.UB", "data/raw/lpi")
A("s2/s2-lpi-components", "rank range 2018", "115 to 159", f"{lb.loc['SEN', 2018]:.0f} to {ub.loc['SEN', 2018]:.0f}", flb)
trend = {2007: ("101 of 150", "16 of 39"), 2010: ("58 of 155", "2 of 36"), 2012: ("110 of 155", "17 of 38"),
         2014: ("101 of 160", "11 of 42"), 2016: ("132 of 160", "26 of 40"), 2018: ("141 of 160", "28 of 39")}
for y, (gs, rs) in trend.items():
    v = w[y][~w.index.isin(AGG)].dropna()
    g = L.rank(v); r = L.rank(v, universe=ssa)
    A("s2/s2-lpi-trend", f"{y} global rank", gs, f"{g[0]} of {g[1]}", f)
    A("s2-lpi-trend note", f"{y} SSA rank", rs, f"{r[0]} of {r[1]}", f)
A("s2/s2-lpi-trend", "2010 score", 2.86, w.loc["SEN", 2010], f)
A("s2/s2-lpi-trend", "peak year", 2010, int(w.loc["SEN"].dropna().idxmax()), f)
A("s2/s2-lpi-trend", "editions with SEN", 6, int(w.loc["SEN"].notna().sum()), f, tol=0)
v23 = w[2023][~w.index.isin(AGG)].dropna()
A("s2-lpi-trend note", "LPI 2023 economies / SSA", "139/26", f"{len(v23)}/{len(v23[v23.index.isin(ssa)])}", f)
A("s2/s2-lpi-trend", "SEN in 2023", "False", str("SEN" in v23.index), f)
c = L.chart("s2-lpi-trend"); mx = 0
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if y is None:
            continue
        vv = w[x][~w.index.isin(AGG)].dropna()
        ref = vv[vv.index.isin(ssa)].mean() if s["iso3"] == "SSF" else w.loc[s["iso3"], x]
        mx = max(mx, abs(y - ref))
A("s2-lpi-trend data", "all series max abs diff", 0, mx, f, tol=0.0005)

# ---------------- Doing Business ----------------
rk = apijson("data/raw/doing_business/IC.BUS.EASE.XQ.json")
sc = apijson("data/raw/doing_business/IC.BUS.EASE.DFRN.XQ.DB1719.json")
trk = apijson("data/raw/doing_business/TRD.ACRS.BRDR.RK.DB19.json")
tsc = apijson("data/raw/doing_business/TRD.ACRS.BRDR.DB1619.DFRN.json")
fdb = "data/raw/doing_business/*.json"
db = L.chart("s2-doing-business")
rkv = rk[2019].dropna(); rkv = rkv[~rkv.index.isin(AGG)]
trv = trk[2019].dropna(); trv = trv[~trv.index.isin(AGG)]
for row in db["data"]["rows"][:5]:
    name = row[0]
    iso = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}.get(name, "MUS")
    A("s2-doing-business", f"{iso} score", row[1], sc.loc[iso, 2019], fdb)
    A("s2-doing-business", f"{iso} global rank", row[2], f"{int(rkv[iso])} of {len(rkv)}", fdb)
    rr = rkv[rkv.index.isin(ssa)].rank(method="min")
    A("s2-doing-business", f"{iso} SSA rank", row[3], f"{int(rr[iso])} of {len(rr)}", fdb)
    A("s2-doing-business", f"{iso} TAB score", row[4], tsc.loc[iso, 2019], fdb)
    A("s2-doing-business", f"{iso} TAB global rank", row[5], f"{int(trv[iso])} of {len(trv)}", fdb)
    tr = trv[trv.index.isin(ssa)].rank(method="min")
    A("s2-doing-business", f"{iso} TAB SSA rank", row[6], f"{int(tr[iso])} of {len(tr)}", fdb)
scs = sc[2019][sc.index.isin(ssa)].dropna()
A("s2-doing-business", "SSA avg score", db["data"]["rows"][5][1], scs.mean(), fdb, note=f"n={len(scs)}")
tss = tsc[2019][tsc.index.isin(ssa)].dropna()
A("s2-doing-business", "SSA avg TAB", db["data"]["rows"][5][4], tss.mean(), fdb, note=f"n={len(tss)}")
best = rkv[rkv.index.isin(ssa)].idxmin()
A("s2-doing-business", "best SSA economy", "MUS", best, fdb)
allsc = sc[2019][~sc.index.isin(AGG)].dropna()
A("takeaways s2", "re-rank all scores -> SEN", 124, L.rank(allsc)[0], fdb, note=f"N scored={len(allsc)}")

# ---------------- index-ranks counts (D10 rule) ----------------
ir = L.chart("s2-index-ranks")
cur_rows = [r for r in ir["data"]["rows"] if "Doing Business" not in r[0]]
def frac(s):
    a, b = s.split(" of "); return int(a) / int(b)
top_r = sum(frac(r[4]) <= 0.25 for r in cur_rows)
gov = [r for r in cur_rows if r[0].startswith("WGI") or r[0].startswith("Corruption")]
A("home/s2/s2-index-ranks", "current measures", 12, len(cur_rows), "s2-index-ranks (re-derived ranks above)", tol=0)
A("s2/s2-index-ranks", "top quarter of SSA (rank/N<=0.25)", 7, top_r, "derived", tol=0)
A("s2/s2-index-ranks", "governance measures in top quarter", "6 of 7", f"{sum(frac(r[4]) <= 0.25 for r in gov)} of {len(gov)}", "derived")
mid = sum(0.25 < frac(r[3]) <= 0.75 for r in cur_rows)
A("s2/s2-index-ranks", "world middle two quarters", 11, mid, "derived", tol=0)
lpi_row = [r for r in cur_rows if r[0].startswith("Logistics")][0]
A("s2/s2-index-ranks", "LPI world bottom quarter", "True", str(frac(lpi_row[3]) > 0.75), "derived")
A("s2/s2-index-ranks", "LPI SSA lower half", "True", str(0.5 < frac(lpi_row[4]) <= 0.75), "derived")
for r in ir["data"]["rows"]:
    f_ = frac(r[4])
    place = "in the top quarter" if f_ <= 0.25 else "in the upper half" if f_ <= 0.5 else "in the lower half" if f_ <= 0.75 else "in the bottom quarter"
    A("s2-index-ranks", f"place label {r[0][:30]}", r[5], place, "derived")
log.save()
