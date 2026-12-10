"""r5 s2 governance, business, CPI, LPI: re-derive from raw files."""
import json
import statistics
import sys
from r5_lib import *
from r5_xlsx import read_sheet

L = Log("s2_gov")
ECON, SSA = economies(), ssa()
WGI_U = economies_all()  # WGI note: global N counts every economy WGI covers, incl. non-World Bank ones such as Taiwan


def rk_tuple(rk):
    return (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"])


# ---------------- B-READY
codes = {"Pillar 1: Regulatory Framework": "IC.BRE.P1.RF", "Pillar 2: Public Services": "IC.BRE.P2.PS",
         "Pillar 3: Operational Efficiency": "IC.BRE.P3.OE", "Topic: Business Entry": "IC.BRE.BE.OS",
         "Topic: Business Location": "IC.BRE.BL.OS", "Topic: Utility Services": "IC.BRE.US.OS", "Topic: Labor": "IC.BRE.LB.OS",
         "Topic: Financial Services": "IC.BRE.FS.OS", "Topic: International Trade": "IC.BRE.IT.OS", "Topic: Taxation": "IC.BRE.TX.OS",
         "Topic: Dispute Resolution": "IC.BRE.DR.OS", "Topic: Market Competition": "IC.BRE.MC.OS", "Topic: Business Insolvency": "IC.BRE.BI.OS",
         "International Trade, pillar 1: regulations": "IC.BRE.IT.P1", "International Trade, pillar 2: public services": "IC.BRE.IT.P2",
         "International Trade, pillar 3: efficiency of importing and exporting": "IC.BRE.IT.P3"}
c = chart("s2-bready-topics")
for row in c["data"]["rows"]:
    code = codes[row[0]]
    d = wdi(code)
    yrs = sorted(d.year.unique())
    d = d[d.year == yrs[-1]]
    v = {k: x for k, x in zip(d.iso3, d.value) if k in ECON}
    ssa_v = [x for k, x in v.items() if k in SSA]
    rk = ranks(v)
    derived = [round(v["SEN"], 1), round(statistics.mean(ssa_v), 1), round(statistics.mean(v.values()), 1),
               f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}",
               round(v["CIV"], 1), round(v["GHA"], 1), round(v["MLI"], 1)]
    shown = [float(row[1]), float(row[2]), float(row[3]), row[4], row[5], float(row[6]), float(row[7]), float(row[8])]
    ok = all((abs(a - b) < 0.051 if isinstance(a, float) else a == b) for a, b in zip(shown, derived))
    L.add(f"s2-bready-topics / {row[0]} ({yrs[-1]})", shown, derived, f"wdi/{code}", ok)
c = chart("s2-bready-pillars")
for s in c["data"]["series"]:
    for ax, val in zip(s["x"], s["y"]):
        code = {"Regulatory Framework": "IC.BRE.P1.RF", "Public Services": "IC.BRE.P2.PS", "Operational Efficiency": "IC.BRE.P3.OE"}[ax]
        d = wdi(code)
        d = d[d.year == d.year.max()]
        v = {k: x for k, x in zip(d.iso3, d.value) if k in ECON}
        ref = statistics.mean([x for k, x in v.items() if k in SSA]) if s["iso3"] == "SSF" else v.get(s["iso3"])
        if not close(val, ref, dec=4):
            L.add(f"s2-bready-pillars / {s['name']} / {ax}", val, ref, f"wdi/{code}", False)
L.add("s2-bready-pillars / all bars", "all points", "checked against raw (mismatches listed separately if any)", "wdi/IC.BRE.P*", True)

# ---------------- Doing Business
def db_load(fn):
    j = json.load(open(os.path.join(RAW, "doing_business", fn)))
    rows = []
    for e in j[1]:
        rows.append((e["countryiso3code"], e["country"]["value"], e["country"]["id"], int(e["date"]), e["value"]))
    return pd.DataFrame(rows, columns=["iso3", "name", "id2", "year", "value"])

rk_ = db_load("IC.BUS.EASE.XQ.json"); sc_ = db_load("IC.BUS.EASE.DFRN.XQ.DB1719.json")
tr_ = db_load("TRD.ACRS.BRDR.RK.DB19.json"); ts_ = db_load("TRD.ACRS.BRDR.DB1619.DFRN.json")
reg = regions().set_index("iso3")


# national names: the ranking file has exactly one row per ranked economy (190 in 2019, Taiwan with empty iso3)
_rk19 = rk_[(rk_.year == 2019) & rk_.value.notna()]
NAT_NAME = {(r.iso3 or r.id2): r.name for r in _rk19.itertuples()}


def national(df, year):
    """Keep national rows only (score files also hold city rows such as Beijing, Lagos that share the iso3)."""
    d = df[(df.year == year) & df.value.notna()]
    out = {}
    for r in d.itertuples():
        key = r.iso3 or r.id2
        if NAT_NAME.get(key) == r.name:
            out[key] = r.value
    return out

R19, S19, T19, TS19 = national(rk_, 2019), national(sc_, 2019), national(tr_, 2019), national(ts_, 2019)
c = chart("s2-doing-business")
for row in c["data"]["rows"]:
    name = row[0]
    iso = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI", "Mauritius (best in Sub-Saharan Africa)": "MUS"}.get(name)
    if iso is None:
        ssa_sc = [v for k, v in S19.items() if k in SSA]
        ssa_ts = [v for k, v in TS19.items() if k in SSA]
        derived = [round(statistics.mean(ssa_sc), 1), round(statistics.mean(ssa_ts), 1), len(ssa_sc)]
        L.add("s2-doing-business / SSA average", [row[1], row[4]], derived, "doing_business/*.json", close(float(row[1]), derived[0], dec=1) and close(float(row[4]), derived[1], dec=1) and derived[2] == 48)
        continue
    g = R19.get(iso); nG = len(R19)
    rr = rank_of(R19, iso, higher_better=False, universe=SSA)
    tg = T19.get(iso); nT = len(T19)
    tr = rank_of(T19, iso, higher_better=False, universe=SSA)
    derived = [round(S19[iso], 1), f"{int(g)} of {nG}", f"{rr[0]} of {rr[1]}", round(TS19[iso], 1), f"{int(tg)} of {nT}", f"{tr[0]} of {tr[1]}"]
    shown = [float(row[1]), row[2], row[3], float(row[4]), row[5], row[6]]
    ok = all((abs(a - b) < 0.051 if isinstance(a, float) else a == b) for a, b in zip(shown, derived))
    L.add(f"s2-doing-business / {name}", shown, derived, "doing_business/*.json", ok)
# re-ranking scores gives the official ranks?
srt = sorted(((v, k) for k, v in S19.items() if k in R19), reverse=True)
diff = sum(1 for k in R19 if (1 + sum(1 for v in S19.values() if v > S19[k])) != R19[k] and k in S19)
L.add("s2-doing-business note / re-ranked scores equal official ranks", "0 differences", diff, "doing_business", diff == 0, "ranks of the 190 ranked economies with scores")

# ---------------- WGI
dims = {"Voice and Accountability": "VA", "Political Stability": "PV", "Government Effectiveness": "GE",
        "Regulatory Quality": "RQ", "Rule of Law": "RL", "Control of Corruption": "CC"}
wgi_rk = {}
c = chart("s2-wgi-ranks")
for row in c["data"]["rows"]:
    dm = dims[row[0]]
    est = wdi(f"GOV_WGI_{dm}.EST"); sc = wdi(f"GOV_WGI_{dm}.SC")
    e25 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.EST", 2025).items() if k in WGI_U}
    s25 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.SC", 2025).items() if k in WGI_U}
    e05 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.EST", 2005).items() if k in WGI_U}
    rk = ranks(e25, universe=WGI_U)
    rk05 = rank_of(e05, "SEN", True, SSA)
    peers = [rank_of(e25, p, True, SSA) for p in ("CIV", "GHA", "MLI")]
    ssa_avg = statistics.mean([v for k, v in s25.items() if k in SSA])
    derived = [round(e25["SEN"], 2), round(s25["SEN"], 1), round(ssa_avg, 1), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}",
               f"{rk05[0]} of {rk05[1]}"] + [f"{p[0]} of {p[1]}" for p in peers]
    shown = [float(row[1]), float(row[2]), float(row[3])] + row[4:]
    ok = all((abs(a - b) < 0.0051 + (0.045 if i > 0 else 0) if isinstance(a, float) else a == b) for i, (a, b) in enumerate(zip(shown, derived)))
    L.add(f"s2-wgi-ranks / {row[0]}", shown, derived, f"wgi/GOV_WGI_{dm}.EST,.SC", ok)
    # rank on score equals rank on estimate?
    rks = ranks(s25, universe=WGI_U)
    wgi_rk[row[0]] = rk
    if rk_tuple(rks) != rk_tuple(rk):
        L.add(f"s2-wgi-ranks note / score rank = estimate rank, {row[0]}", "0 differences", (rk_tuple(rk), rk_tuple(rks)), "wgi", False)
c = chart("s2-wgi-radar")
nbad = 0
for s in c["data"]["series"]:
    for ax, val in zip(c["data"]["axes"], s["values"]):
        dm = dims[ax]
        s25 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.SC", 2025).items() if k in WGI_U}
        ref = statistics.mean([v for k, v in s25.items() if k in SSA]) if s["iso3"] == "SSF" else s25.get(s["iso3"])
        if not close(val, ref, dec=4):
            nbad += 1
            L.add(f"s2-wgi-radar / {s['name']} / {ax}", val, ref, "wgi", False)
L.add("s2-wgi-radar / all 96 values", "16 series x 6 axes", f"{nbad} differ", "wgi/GOV_WGI_*.SC", nbad == 0)
c = chart("s2-wgi-rule-of-law")
rl = wdi("GOV_WGI_RL.SC")
compare_series(L, "s2-wgi-rule-of-law", series(c, iso3="SEN"), {r.year: r.value for r in rl[rl.iso3 == "SEN"].itertuples()}, 4, raw="wgi/GOV_WGI_RL.SC")
ref = {}
for y in range(2005, 2026):
    d = {k: v for k, v in wdi_year_dict("GOV_WGI_RL.SC", y).items() if k in SSA}
    if d:
        ref[y] = statistics.mean(d.values())
compare_series(L, "s2-wgi-rule-of-law", series(c, iso3="SSF"), ref, 4, raw="wgi/GOV_WGI_RL.SC")
best = None
for y in range(2005, 2026):
    e = {k: v for k, v in wdi_year_dict("GOV_WGI_RL.EST", y).items() if k in WGI_U}
    r = rank_of(e, "SEN", True, SSA)
    if best is None or r[0] < best[1][0]:
        best = (y, r)
L.add("s2-wgi-rule-of-law / best regional rank year", "2005 (7 of 47)", best, "wgi/GOV_WGI_RL.EST", best == (2005, (7, 47)))

# ---------------- CPI
rows = read_sheet(os.path.join(RAW, "ti_cpi", "CPI2025_Results.xlsx"), "CPI Timeseries 2012 - 2025")
hdr = [str(h).strip().lower() if h is not None else "" for h in rows[3]]
data = [r for r in rows[4:] if r and len(r) > 1 and r[1]]


def _col(label):
    label = label.lower()
    return hdr.index(label) if label in hdr else None


def _get(r, i):
    return r[i] if i is not None and i < len(r) else None


# Use the 'CPI Historical' sheet: one row per country-year with TI's published rank, SE, sources, lower/upper CI.
hist = read_sheet(os.path.join(RAW, "ti_cpi", "CPI2025_Results.xlsx"), "CPI Historical")
H = [str(h).strip() for h in hist[3]]
ix = {k: H.index(k) for k in ("ISO3", "Year", "CPI score", "Rank", "Standard error", "Number of sources", "Lower CI", "Upper CI")}
cpi = {}
for r in hist[4:]:
    if not r or len(r) <= ix["Upper CI"] or not isinstance(r[ix["Year"]], float) or not isinstance(r[ix["CPI score"]], float):
        continue
    y = int(r[ix["Year"]])
    cpi.setdefault(y, {})[r[ix["ISO3"]]] = (r[ix["CPI score"]], r[ix["Rank"]], r[ix["Standard error"]], r[ix["Number of sources"]], r[ix["Lower CI"]], r[ix["Upper CI"]])


def half_up(x):
    return int(np.floor(x + 0.5))


# do computed competition ranks equal TI's published ranks for every country and year?
ndiff = 0
for y, d in cpi.items():
    sc = {k: v[0] for k, v in d.items()}
    for k, v in d.items():
        if isinstance(v[1], float) and rank_of(sc, k, True)[0] != int(v[1]):
            ndiff += 1
L.add("s2-cpi-trend note / our ranks equal TI's published ranks", "0 differences", f"{ndiff} differences over {sum(len(d) for d in cpi.values())} country-years", "ti_cpi/CPI2025_Results.xlsx (CPI Historical)", ndiff == 0)
c = chart("s2-cpi-ranks")
for row in c["data"]["rows"]:
    y = int(row[0])
    v = {k: x[0] for k, x in cpi[y].items()}
    g = rank_of(v, "SEN", True)  # universe: all scored countries
    r = rank_of(v, "SEN", True, SSA)
    sen = cpi[y]["SEN"]
    ssa_avg = statistics.mean([x for k, x in v.items() if k in SSA])
    derived = [int(sen[0]), f"{half_up(sen[4])} to {half_up(sen[5])}", half_up(ssa_avg), f"{g[0]} of {g[1]}", f"{r[0]} of {r[1]}", int(sen[3])]
    shown = [int(row[1]), row[2], int(row[3]), row[4], row[5], int(row[6])]
    official = int(sen[1]) if isinstance(sen[1], float) else None
    ok = shown == derived and (official is None or official == g[0])
    L.add(f"s2-cpi-ranks / {y}", shown, derived + [f"TI rank {official}", f"TI CI {sen[4]}-{sen[5]}"], "ti_cpi/CPI2025_Results.xlsx (CPI Historical)", ok)
c = chart("s2-cpi-trend")
s = series(c, iso3="SSF")
ref = {y: statistics.mean([x[0] for k, x in cpi[y].items() if k in SSA]) for y in cpi}
compare_series(L, "s2-cpi-trend", s, ref, 4, raw="ti_cpi")
ref = {y: cpi[y]["SEN"][0] for y in cpi}
compare_series(L, "s2-cpi-trend", series(c, iso3="SEN"), ref, 1, raw="ti_cpi")
ns = [len(cpi[y]) for y in cpi]
L.add("s2-cpi-trend note / N range", "168 to 182", f"{min(ns)} to {max(ns)}", "ti_cpi", (min(ns), max(ns)) == (168, 182))
lo, hi = cpi[2025]["SEN"][4], cpi[2025]["SEN"][5]
L.add("s2-cpi-trend note / 2025 90% CI", "44.1 to 47.9", f"{lo:.2f} to {hi:.2f}", "ti_cpi", close(44.1, lo, dec=1) and close(47.9, hi, dec=1))
L.add("s2-cpi-trend takeaway / 36 (2012) to 46 (2025), SSA 32, 65 of 182, 6 of 48", "36, 46, 32, 65/182, 6/48",
      f"{cpi[2012]['SEN'][0]}, {cpi[2025]['SEN'][0]}, {statistics.mean([x[0] for k, x in cpi[2025].items() if k in SSA]):.2f}, {rank_of({k: x[0] for k, x in cpi[2025].items()}, 'SEN')}, {rank_of({k: x[0] for k, x in cpi[2025].items()}, 'SEN', True, SSA)}",
      "ti_cpi", cpi[2012]['SEN'][0] == 36 and cpi[2025]['SEN'][0] == 46 and rank_of({k: x[0] for k, x in cpi[2025].items()}, 'SEN') == (65, 182) and rank_of({k: x[0] for k, x in cpi[2025].items()}, 'SEN', True, SSA) == (6, 48))
for p, txt in (("CIV", "43 (10 of 48)"), ("GHA", "43 (10 of 48)"), ("MLI", "28 (27 of 48)")):
    v = {k: x[0] for k, x in cpi[2025].items()}
    r = rank_of(v, p, True, SSA)
    L.add(f"s2.md CPI peers 2025 / {p}", txt, f"{int(v[p])} ({r[0]} of {r[1]})", "ti_cpi", txt == f"{int(v[p])} ({r[0]} of {r[1]})")
after = [cpi[y]["SEN"][0] for y in range(2015, 2026)]
L.add("s2.md CPI / 44 by 2015, between 43 and 46 since", "44; 43-46", f"{cpi[2015]['SEN'][0]}; {min(after)}-{max(after)}", "ti_cpi", cpi[2015]["SEN"][0] == 44 and (min(after), max(after)) == (43, 46))

# ---------------- LPI
lpi_codes = {"Overall LPI": "OVRL", "Customs": "CUST", "Infrastructure": "INFR", "International shipments": "ITRN",
             "Logistics competence": "LOGS", "Tracking and tracing": "TRAC", "Timeliness": "TIME"}
c = chart("s2-lpi-ranks")
for row in c["data"]["rows"]:
    cd = lpi_codes[row[0]]
    v = {k: x for k, x in lpi66_year(f"LP.LPI.{cd}.XQ", 2018).items() if k in ECON}
    rk = ranks(v)
    ssa_avg = statistics.mean([x for k, x in v.items() if k in SSA])
    peers = [rank_of(v, p, True, SSA) for p in ("CIV", "GHA", "MLI")]
    off = wdi_val(f"LP.LPI.{cd}.RK", "SEN", 2018)
    derived = [round(v["SEN"], 2), round(ssa_avg, 2), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"] + [f"{p[0]} of {p[1]}" for p in peers]
    shown = [float(row[1]), float(row[2])] + row[3:]
    ok = all((abs(a - b) < 0.0051 if isinstance(a, float) else a == b) for a, b in zip(shown, derived)) and off == rk["global"]
    L.add(f"s2-lpi-ranks / {row[0]}", shown, derived + [f"official {off}"], f"lpi/LP.LPI.{cd}.XQ_source66.json, .RK csv", ok)
below = sum(1 for k, cd in lpi_codes.items() if k != "Overall LPI" and lpi66_year(f"LP.LPI.{cd}.XQ", 2018)["SEN"] < statistics.mean([x for kk, x in lpi66_year(f"LP.LPI.{cd}.XQ", 2018).items() if kk in SSA]))
L.add("s2-lpi-ranks / components below SSA average", "5 of 6", below, "lpi", below == 5)
lb, ub = wdi_val("LP.LPI.OVRL.RK.LB", "SEN", 2018), wdi_val("LP.LPI.OVRL.RK.UB", "SEN", 2018)
L.add("s2-lpi-components note / rank range", "115 to 159", f"{lb} to {ub}", "lpi/LP.LPI.OVRL.RK.LB,UB", (lb, ub) == (115, 159))
# components bar chart: every bar vs raw, SSA bar = unweighted mean of SSA economies scored in 2018
c = chart("s2-lpi-components")
nbad, ntot = 0, 0
for s in c["data"]["series"]:
    for ax, val in zip(s["x"], s["y"]):
        cd = lpi_codes[ax]
        v = {k: x for k, x in lpi66_year(f"LP.LPI.{cd}.XQ", 2018).items() if k in ECON}
        ref = statistics.mean([x for k, x in v.items() if k in SSA]) if s["iso3"] == "SSF" else v.get(s["iso3"])
        ntot += 1
        if not close(val, ref, dec=4):
            nbad += 1
            L.add(f"s2-lpi-components / {s['name']} / {ax}", val, ref, f"lpi/LP.LPI.{cd}.XQ_source66.json", False)
L.add("s2-lpi-components / all bars", f"{ntot} bars", f"{nbad} differ", "lpi/*_source66.json", nbad == 0)
v18 = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", 2018).items() if k in ECON}
tt = {k: x for k, x in lpi66_year("LP.LPI.TRAC.XQ", 2018).items() if k in ECON}
lg = {k: x for k, x in lpi66_year("LP.LPI.LOGS.XQ", 2018).items() if k in ECON}
L.add("s2-lpi-components takeaway / tracking 150 of 160, competence 149 of 160", "150/160, 149/160", f"{rank_of(tt)} , {rank_of(lg)}", "lpi", rank_of(tt) == (150, 160) and rank_of(lg) == (149, 160))
c = chart("s2-lpi-trend")
o = lpi66("LP.LPI.OVRL.XQ")
for s in c["data"]["series"]:
    s2 = {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}
    if s["iso3"] == "SSF":
        ref = {}
        for y in (2007, 2010, 2012, 2014, 2016, 2018, 2023):
            d = [v for k, v in lpi66_year("LP.LPI.OVRL.XQ", y).items() if k in SSA]
            ref[y] = statistics.mean(d)
    else:
        ref = {r.year: r.value for r in o[o.iso3 == s["iso3"]].itertuples()}
    compare_series(L, "s2-lpi-trend", s2, ref, 4, raw="lpi/LP.LPI.OVRL.XQ_source66.json")
    # nulls shown where the raw has a value?
    for x, y in zip(s["x"], s["y"]):
        if y is None and s["iso3"] != "SSF" and ref.get(int(x)) is not None:
            L.add(f"s2-lpi-trend / {s['name']} {x}", "gap", ref.get(int(x)), "lpi", False, "raw has a value where the chart has a gap")
txt = []
for y in (2007, 2010, 2012, 2014, 2016, 2018):
    v = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", y).items() if k in ECON}
    rk = ranks(v)
    txt.append((y, rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]))
exp = [(2007, 101, 150, 16, 39), (2010, 58, 155, 2, 36), (2012, 110, 155, 17, 38), (2014, 101, 160, 11, 42), (2016, 132, 160, 26, 40), (2018, 141, 160, 28, 39)]
L.add("s2-lpi-trend note / ranks by edition", exp, txt, "lpi/LP.LPI.OVRL.XQ_source66.json", txt == exp)
v23 = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", 2023).items() if k in ECON}
L.add("s2-lpi-trend note / LPI 2023 coverage", "139 economies, 26 SSA", f"{len(v23)}, {len([k for k in v23 if k in SSA])}", "lpi", (len(v23), len([k for k in v23 if k in SSA])) == (139, 26))
sen = {y: v for y, v in lpi66_year("LP.LPI.OVRL.XQ", 2018).items()}
L.add("s2-lpi-trend takeaway / peak 2.86 in 2010, 2.25 in 2018 lowest of 6", "2.86 (2010), 2.25 (2018)",
      {y: round(lpi66_year("LP.LPI.OVRL.XQ", y).get("SEN", float("nan")), 3) for y in (2007, 2010, 2012, 2014, 2016, 2018)}, "lpi",
      close(2.86, lpi66_year("LP.LPI.OVRL.XQ", 2010)["SEN"], dec=2) and close(2.25, lpi66_year("LP.LPI.OVRL.XQ", 2018)["SEN"], dec=2)
      and min((lpi66_year("LP.LPI.OVRL.XQ", y)["SEN"], y) for y in (2007, 2010, 2012, 2014, 2016, 2018))[1] == 2018
      and max((lpi66_year("LP.LPI.OVRL.XQ", y)["SEN"], y) for y in (2007, 2010, 2012, 2014, 2016, 2018))[1] == 2010)

# ---------------- index-ranks: quarter counts
c = chart("s2-index-ranks")
def place(r, n):
    q = r / n
    return "in the top quarter" if q <= 0.25 else ("in the upper half" if q <= 0.5 else ("in the lower half" if q <= 0.75 else "in the bottom quarter"))
bad = []
top_reg, mid_glob, lpi_glob = 0, 0, None
for row in c["data"]["rows"]:
    a, b = row[4].split(" of ")
    p = place(int(a), int(b))
    if p != row[5]:
        bad.append((row[0], row[5], p))
    if "Doing Business" in row[0]:
        continue
    if p == "in the top quarter":
        top_reg += 1
    ga, gb = map(int, row[3].split(" of "))
    gp = place(ga, gb)
    if gp in ("in the upper half", "in the lower half"):
        mid_glob += 1
    if "Logistics" in row[0]:
        lpi_glob = gp
L.add("s2-index-ranks / place labels", "as shown", bad or "all consistent", "computed from the table", not bad)
# row values re-derived from raw
exp_rows = {}
for nm, dm in dims.items():
    s25 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.SC", 2025).items() if k in WGI_U}
    e25 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.EST", 2025).items() if k in WGI_U}
    rk = ranks(e25, universe=WGI_U)
    exp_rows["WGI " + nm] = (f"{s25['SEN']:.1f} of 100", f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}")
v = {k: x[0] for k, x in cpi[2025].items()}
exp_rows["Corruption Perceptions Index"] = (f"{int(v['SEN'])} of 100", "%d of %d" % rank_of(v, "SEN"), "%d of %d" % rank_of(v, "SEN", True, SSA))
v = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", 2018).items() if k in ECON}
exp_rows["Logistics Performance Index (not in the 2023 edition)"] = (f"{v['SEN']:.2f} of 5", "%d of %d" % rank_of(v, "SEN", True, ECON), "%d of %d" % rank_of(v, "SEN", True, SSA))
for nm, code in (("B-READY Regulatory Framework (pillar)", "IC.BRE.P1.RF"), ("B-READY Public Services (pillar)", "IC.BRE.P2.PS"),
                 ("B-READY Operational Efficiency (pillar)", "IC.BRE.P3.OE"), ("B-READY International Trade (topic)", "IC.BRE.IT.OS")):
    d = wdi(code)
    d = d[d.year == d.year.max()]
    v = {k: x for k, x in zip(d.iso3, d.value) if k in ECON}
    rk = ranks(v)
    exp_rows[nm] = (f"{v['SEN']:.1f} of 100", f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}")
exp_rows["Doing Business 2020, ease of doing business (discontinued)"] = (f"{S19['SEN']:.1f} of 100", f"{int(R19['SEN'])} of {len(R19)}", "%d of %d" % rank_of(R19, "SEN", False, SSA))
exp_rows["Doing Business 2020, trading across borders (discontinued)"] = (f"{TS19['SEN']:.1f} of 100", f"{int(T19['SEN'])} of {len(T19)}", "%d of %d" % rank_of(T19, "SEN", False, SSA))
for row in c["data"]["rows"]:
    e = exp_rows.get(row[0])
    shown = (row[2], row[3], row[4])
    L.add(f"s2-index-ranks / {row[0]} ({row[1]})", shown, e, "re-derived from raw (wgi, ti_cpi, lpi source66, wdi IC.BRE, doing_business)", e == shown)
L.add("s2-index-ranks / top quarter regional count", "7 of 12", top_reg, "table", top_reg == 7)
L.add("s2.md / worldwide middle two quarters count; LPI bottom quarter", "11 of 12; bottom", f"{mid_glob}; {lpi_glob}", "table", mid_glob == 11 and lpi_glob == "in the bottom quarter")
L.dump()
