"""r5 s1: re-derive section 1 charts from data/raw (WDI bulk CSVs, WDI T1.6 JSON, UNDP HDR 2025 CSV)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s1")
ECON, SSA = economies() - {"TWN"}, ssa()
WA = ["BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO", "CPV", "GMB", "GHA", "GIN", "LBR", "NGA", "SLE"]


def t16(code):
    j = json.load(open(os.path.join(RAW, "wdi", "T1.6", f"SEN_{code}.json")))
    return {int(e["date"]): e["value"] for e in j[1] if e["value"] is not None}


def latest_within(code, year, window=5, universe=None):
    """latest value in [year-window+1, year] per economy"""
    d = wdi(code)
    d = d[(d.year <= year) & (d.year > year - window)].sort_values("year").groupby("iso3").tail(1)
    v = dict(zip(d.iso3, d.value))
    return {k: x for k, x in v.items() if (universe is None or k in universe)}


# ---------------- facts table
area, land = t16("AG.SRF.TOTL.K2"), t16("AG.LND.TOTL.K2")
pop = t16("SP.POP.TOTL"); urb = t16("SP.URB.TOTL.IN.ZS")
popb = wdi("SP.POP.TOTL")
L.add("s1-facts-table / area total and land 2024", "196,710 and 192,530 km2", f"{area[2024]:,.0f} and {land[2024]:,.0f}", "wdi/T1.6/SEN_AG.SRF.TOTL.K2.json, SEN_AG.LND.TOTL.K2.json", close(196710, area[2024], dec=0) and close(192530, land[2024], dec=0))
L.add("s1-facts-table / population 2025, 1960, multiple", "18.9 m, 3.3 m, 5.7x", f"{pop[2025]/1e6:.3f}, {pop[1960]/1e6:.3f}, {pop[2025]/pop[1960]:.3f}", "wdi/T1.6/SEN_SP.POP.TOTL.json", close(18.9, pop[2025] / 1e6, dec=1) and close(3.3, pop[1960] / 1e6, dec=1) and close(5.7, pop[2025] / pop[1960], dec=1))
L.add("s1-facts-table note / WDI 2025 population", "18,931,966", f"{pop[2025]:,.0f} (bulk {wdi_val('SP.POP.TOTL','SEN',2025):,.0f})", "wdi/T1.6 + wdi/SP.POP.TOTL bulk", pop[2025] == 18931966 and wdi_val("SP.POP.TOTL", "SEN", 2025) == 18931966)
v = {k: x for k, x in wdi_year_dict("SP.POP.TOTL", 2025).items() if k in ECON}
rk = ranks(v)
L.add("s1-facts-table + home / population rank 2025", "68 of 217, 22 of 48", rk, "wdi/SP.POP.TOTL bulk", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (68, 217, 22, 48))
L.add("s1-facts-table / density 2024", "96 per km2 of land", round(pop[2024] / land[2024], 2), "wdi/T1.6 SP.POP.TOTL, AG.LND.TOTL.K2", close(96, pop[2024] / land[2024], dec=0))
L.add("s1-facts-table / urban share 2025 and 1960", "55.8%, 22.6%", f"{urb[2025]:.2f}, {urb[1960]:.2f}", "wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json", close(55.8, urb[2025], dec=1) and close(22.6, urb[1960], dec=1))

# ---------------- income
pc = wdi("NY.GDP.PCAP.KD")
pcs = {r.year: r.value for r in pc[pc.iso3 == "SEN"].itertuples()}
pc16 = t16("NY.GDP.PCAP.KD")
L.add("s1-income-peers note / SEN values equal the T1.6 download", "match exactly", f"{sum(1 for y in pc16 if abs(pc16[y]-pcs.get(y, -1)) < 1e-6)} of {len(pc16)} years equal", "wdi bulk vs wdi/T1.6 json", all(abs(pc16[y] - pcs.get(y, -1)) < 1e-6 for y in pc16))
for cid in ("s1-income-peers", "s1-income-timeline"):
    c = chart(cid)
    for s in c["data"]["series"]:
        ref = {r.year: r.value for r in pc[pc.iso3 == s["iso3"]].itertuples()}
        compare_series(L, cid, {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}, ref, 1, raw="wdi/NY.GDP.PCAP.KD")
ssf = {r.year: r.value for r in pc[pc.iso3 == "SSF"].itertuples()}
gain = lambda d, a, b: 100 * (d[b] / d[a] - 1)
L.add("s1-income-peers takeaway / SEN % of SSA 1960 and 2025; SSA gain; SEN gain", "99%, 98%, 39%, 37%",
      f"{100*pcs[1960]/ssf[1960]:.2f}, {100*pcs[2025]/ssf[2025]:.2f}, {gain(ssf,1960,2025):.2f}, {gain(pcs,1960,2025):.2f}", "wdi/NY.GDP.PCAP.KD",
      close(99, 100 * pcs[1960] / ssf[1960], dec=0) and close(98, 100 * pcs[2025] / ssf[2025], dec=0) and close(39, gain(ssf, 1960, 2025), dec=0) and close(37, gain(pcs, 1960, 2025), dec=0))
p = {iso: {r.year: r.value for r in pc[pc.iso3 == iso].itertuples()} for iso in WA}
L.add("s1-income-peers takeaway / CIV +67%, GHA +105%, MLI +82% since 1967", "67, 105, 82",
      f"{gain(p['CIV'],1960,2025):.2f}, {gain(p['GHA'],1960,2025):.2f}, {gain(p['MLI'],min(p['MLI']),2025):.2f} (MLI first year {min(p['MLI'])})", "wdi/NY.GDP.PCAP.KD",
      close(67, gain(p["CIV"], 1960, 2025), dec=0) and close(105, gain(p["GHA"], 1960, 2025), dec=0) and close(82, gain(p["MLI"], 1967, 2025), dec=0) and min(p["MLI"]) == 1967)
starts = {iso: min(p[iso]) for iso in WA}
exp_st = {"GNB": 1970, "MLI": 1967, "CPV": 1980, "GMB": 1966, "GIN": 1970}
L.add("s1-income-peers note / late starts", str(exp_st), str({k: starts[k] for k in WA if starts[k] > 1960}), "wdi/NY.GDP.PCAP.KD", {k: starts[k] for k in WA if starts[k] > 1960} == exp_st)
full = [k for k in WA if starts[k] == 1960]
more = [k for k in full if gain(p[k], 1960, 2025) > gain(pcs, 1960, 2025)]
L.add("s1-income-peers note / of 9 West African economies with 1960 data, 6 gained more", "9, 6", f"{len(full)}, {len(more)} {more}", "wdi/NY.GDP.PCAP.KD", len(full) == 9 and len(more) == 6)
low = min(pcs, key=pcs.get)
first_below = min(y for y in range(1961, 2026) if pcs[y] <= pcs[1960])  # decline starts (1961 was 0.1% above 1960)
first = min(y for y in range(first_below, 2026) if pcs[y] > pcs[1960])  # first back above after the decline
below_after = [y for y in range(first, 2026) if pcs[y] <= pcs[1960]]
L.add("s1-income-timeline / 1960 1,151; 2025 1,582; low 935 in 1994, 19% below; first above 2010; below in 2011, 2013; above since 2014",
      "1151, 1582, 935 (1994), -19%, 2010, [2011, 2013], 2014",
      f"{pcs[1960]:.1f}, {pcs[2025]:.1f}, {pcs[low]:.1f} ({low}), {gain(pcs,1960,low):.2f}%, {first}, {below_after}, {max(below_after)+1}", "wdi/NY.GDP.PCAP.KD",
      close(1151, pcs[1960], dec=0) and close(1582, pcs[2025], dec=0) and close(935, pcs[low], dec=0) and low == 1994 and close(-19, gain(pcs, 1960, low), dec=0) and first == 2010 and below_after == [2011, 2013])
L.add("home + s1-income-timeline / income 2025 37% above 1960", "37%", f"{gain(pcs,1960,2025):.2f}", "wdi/NY.GDP.PCAP.KD", close(37, gain(pcs, 1960, 2025), dec=0))

# ---------------- growth decomposition
pops = {r.year: r.value for r in popb[popb.iso3 == "SEN"].itertuples()}
gdp = {y: pcs[y] * pops[y] for y in range(1960, 2026)}
c = chart("s1-growth-decomposition")
refs = {"Real GDP": {y: 100 * gdp[y] / gdp[1960] for y in gdp}, "Population": {y: 100 * pops[y] / pops[1960] for y in gdp},
        "Real GDP per person": {y: 100 * pcs[y] / pcs[1960] for y in gdp}}
for s in c["data"]["series"]:
    compare_series(L, "s1-growth-decomposition", s, refs[s["name"]], 1, raw="wdi/NY.GDP.PCAP.KD x SP.POP.TOTL")
cg = lambda d, a, b: 100 * ((d[b] / d[a]) ** (1 / (b - a)) - 1)
kz = wdi("NY.GDP.MKTP.KD.ZG"); kz = {r.year: r.value for r in kz[kz.iso3 == "SEN"].itertuples()}
comp = 1.0
for y in range(1961, 2026):
    comp *= 1 + kz[y] / 100
L.add("s1-growth-decomposition / 7.8x GDP, 5.7x pop, 3.2%, 2.7%, 0.5% a year, compounding check 7.79 vs 7.79",
      "7.8, 5.7, 3.2, 2.7, 0.5, 7.79/7.79", f"{gdp[2025]/gdp[1960]:.3f}, {pops[2025]/pops[1960]:.3f}, {cg(gdp,1960,2025):.3f}, {cg(pops,1960,2025):.3f}, {cg(pcs,1960,2025):.3f}, {comp:.3f}",
      "wdi/NY.GDP.PCAP.KD, SP.POP.TOTL, NY.GDP.MKTP.KD.ZG", close(7.8, gdp[2025] / gdp[1960], dec=1) and close(5.7, pops[2025] / pops[1960], dec=1)
      and close(3.2, cg(gdp, 1960, 2025), dec=1) and close(2.7, cg(pops, 1960, 2025), dec=1) and close(0.5, cg(pcs, 1960, 2025), dec=1) and close(7.79, comp, dec=2) and close(7.79, gdp[2025] / gdp[1960], dec=2))

# ---------------- phases table
c = chart("s1-phases-table")
bounds = [(1960, 1979), (1979, 1993), (1993, 2013), (2013, 2023), (2023, 2025)]
for row, (a, b) in zip(c["data"]["rows"], bounds):
    der = [round(cg(gdp, a, b), 1), round(cg(pops, a, b), 1), round(cg(pcs, a, b), 1), round(pcs[b]), round(gain(pcs, a, b), 1)]
    shown = [row[3], row[4], row[5], row[6], row[7]]
    ok = all(close(x, y, dec=1) for x, y in zip(shown, der))
    L.add(f"s1-phases-table / {row[0]} ({row[1]})", shown, der, "wdi/NY.GDP.PCAP.KD, SP.POP.TOTL", ok)

# ---------------- timeline events
c = chart("s1-timeline-events")
yr = {"1960": 1960, "18 Dec 1980": 1980, "12 Jan 1994": 1994, "1 Jan 1995": 1995, "1 Jan 1999": 1999, "Apr 2004": 2004, "2014": 2014, "2020": 2020,
      "11 Jun 2024": 2024, "12 Feb 2025": 2025, "2025": 2025}
bad = []
for row in c["data"]["rows"]:
    y = yr[row[0]]
    if not (close(row[4], pcs[y], dec=0) and close(row[5], gain(pcs, 1960, y), dec=1)):
        bad.append((row[0], row[4], row[5], round(pcs[y], 1), round(gain(pcs, 1960, y), 2)))
L.add("s1-timeline-events / income and vs-1960 for 11 events", "11 rows", bad or "all equal", "wdi/NY.GDP.PCAP.KD", not bad)
dt = t16("DT.DOD.DECT.GN.ZS")
L.add("s1-timeline-events / external debt 35% of GNI (2005) to 17% (2006)", "35, 17", f"{dt[2005]:.2f}, {dt[2006]:.2f}", "wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json", close(35, dt[2005], dec=0) and close(17, dt[2006], dec=0))
L.add("s1-timeline-events / growth 1.3% in 2020", "1.3", f"{kz[2020]:.3f}", "wdi/NY.GDP.MKTP.KD.ZG", close(1.3, kz[2020], dec=1))

# ---------------- UNDP HDR
h = pd.read_csv(os.path.join(RAW, "undp_hdr", "HDR25_Composite_indices_complete_time_series.csv"), encoding="latin-1", keep_default_na=False, na_values=[""])
hc = h[~h.iso3.str.startswith("ZZ")]
hs = h[h.iso3 == "ZZJ.SSA"].iloc[0]
hn = hc.set_index("iso3")


def hrank(col, iso="SEN", universe=None):
    v = {k: x for k, x in hn[col].dropna().items()}
    g = rank_of(v, iso, True)
    r = rank_of(v, iso, True, SSA)
    return g, r


c = chart("s1-hdi-trend")
for s in c["data"]["series"]:
    if s["iso3"] in ("SSF", "SSA", "ZZJ.SSA"):
        ref = {y: hs[f"hdi_{y}"] for y in range(1990, 2024)}
    else:
        ref = {y: hn.loc[s["iso3"], f"hdi_{y}"] for y in range(1990, 2024)}
    compare_series(L, "s1-hdi-trend", {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}, ref, 3, raw="undp_hdr/HDR25_Composite_indices_complete_time_series.csv")
g, r = hrank("hdi_2023")
nd = sum(1 for k, x in hn["hdi_2023"].dropna().items() if rank_of(dict(hn["hdi_2023"].dropna()), k)[0] != hn.loc[k, "hdi_rank_2023"])
L.add("s1-hdi-trend / HDI 0.530 vs SSA 0.568, 169 of 193, 27 of 48, ranks equal UNDP's for all 193", "0.530, 0.568, 169/193, 27/48, 0 diffs",
      f"{hn.loc['SEN','hdi_2023']:.3f}, {hs['hdi_2023']:.3f}, {g}, {r}, {nd} diffs", "undp_hdr", close(0.530, hn.loc["SEN", "hdi_2023"], dec=3) and close(0.568, hs["hdi_2023"], dec=3) and g == (169, 193) and r == (27, 48) and nd == 0)
L.add("s1-hdi-trend note / change 1990-2023 SEN +0.153, SSA +0.163", "0.153, 0.163", f"{hn.loc['SEN','hdi_2023']-hn.loc['SEN','hdi_1990']:.4f}, {hs['hdi_2023']-hs['hdi_1990']:.4f}", "undp_hdr",
      close(0.153, hn.loc["SEN", "hdi_2023"] - hn.loc["SEN", "hdi_1990"], dec=3) and close(0.163, hs["hdi_2023"] - hs["hdi_1990"], dec=3))
# human development table rows
c = chart("s1-human-development-table")
rows = {r[0]: r for r in c["data"]["rows"]}
for name, col in (("Expected years of schooling", "eys_2023"), ("Mean years of schooling", "mys_2023"), ("GNI per person, 2021 PPP dollars", "gnipc_2023")):
    g, r = hrank(col)
    sen, agg = hn.loc["SEN", col], hs[col]
    dec = 0 if "GNI" in name else 1
    row = rows[name]
    der = [round(sen, dec), round(agg, dec), round(sen - agg, dec), f"{g[0]} of {g[1]}", f"{r[0]} of {r[1]}"]
    ok = close(row[2], sen, dec=dec) and close(row[3], agg, dec=dec) and close(row[4], sen - agg, tol_abs=0.051 if dec else 1.01) and row[5] == der[3] and row[6] == der[4]
    L.add(f"s1-human-development-table / {name} (2023)", row[2:7], der, "undp_hdr", ok)
L.add("s1-human-development-table / GNI rank minus HDI rank", "-12", hrank("gnipc_2023")[0][0] - hrank("hdi_2023")[0][0], "undp_hdr", hrank("gnipc_2023")[0][0] - hrank("hdi_2023")[0][0] == -12)
g, r = hrank("le_2023")
L.add("s1-human-development-table note / UNDP LE 2023 68.7, 138 of 195, 6 of 48", "68.7, 138/195, 6/48", f"{hn.loc['SEN','le_2023']:.2f}, {g}, {r}", "undp_hdr", close(68.7, hn.loc["SEN", "le_2023"], dec=1) and g == (138, 195) and r == (6, 48))
# WDI rows: latest value within 5 years up to the year shown
for name, code, year in (("Life expectancy at birth, years", "SP.DYN.LE00.IN", 2024), ("Adult literacy rate, % of people 15 and older", "SE.ADT.LITR.ZS", 2023),
                         ("Gross enrollment, primary school, %", "SE.PRM.ENRR", 2024), ("Gross enrollment, secondary school, %", "SE.SEC.ENRR", 2023),
                         ("Gross enrollment, tertiary education, %", "SE.TER.ENRR", 2021)):
    v = latest_within(code, year, 5, ECON)
    rk = ranks(v)
    sen, agg = wdi_val(code, "SEN", year), wdi_val(code, "SSF", year)
    row = rows[name]
    der = [round(sen, 1), round(agg, 1), round(sen - agg, 1), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"]
    ok = row[1] == year and close(row[2], sen, dec=1) and close(row[3], agg, dec=1) and close(row[4], sen - agg, tol_abs=0.051) and row[5] == der[3] and row[6] == der[4]
    L.add(f"s1-human-development-table / {name} ({year})", row[2:7], der, f"wdi/{code}", ok, "rank universe: latest value in the 5 years up to the year shown")
row = rows["Human Development Index (0 to 1)"]
g, r = hrank("hdi_2023")
L.add("s1-human-development-table / HDI row", row[2:7], [hn.loc["SEN", "hdi_2023"], hs["hdi_2023"], round(hn.loc["SEN", "hdi_2023"] - hs["hdi_2023"], 3), g, r], "undp_hdr",
      close(row[2], hn.loc["SEN", "hdi_2023"], dec=3) and close(row[3], hs["hdi_2023"], dec=3) and close(row[4], hn.loc["SEN", "hdi_2023"] - hs["hdi_2023"], tol_abs=0.0011) and row[5] == f"{g[0]} of {g[1]}" and row[6] == f"{r[0]} of {r[1]}")

# life expectancy chart
c = chart("s1-life-expectancy")
le = wdi("SP.DYN.LE00.IN")
for s in c["data"]["series"]:
    compare_series(L, "s1-life-expectancy", s, {r.year: r.value for r in le[le.iso3 == s["iso3"]].itertuples()}, 2, raw="wdi/SP.DYN.LE00.IN")
gap00 = wdi_val("SP.DYN.LE00.IN", "SEN", 2000) - wdi_val("SP.DYN.LE00.IN", "SSF", 2000)
gap24 = wdi_val("SP.DYN.LE00.IN", "SEN", 2024) - wdi_val("SP.DYN.LE00.IN", "SSF", 2024)
v24 = {k: x for k, x in wdi_year_dict("SP.DYN.LE00.IN", 2024).items() if k in ECON}
rk = ranks(v24)
L.add("s1-life-expectancy / gaps 6.0 (2000), 6.1 (2024); rank 161 of 217, 6 of 48 among 2024 values", "6.0, 6.1, 161/217, 6/48", f"{gap00:.2f}, {gap24:.2f}, {rk}", "wdi/SP.DYN.LE00.IN",
      close(6.0, gap00, dec=1) and close(6.1, gap24, dec=1) and (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (161, 217, 6, 48))
# literacy chart
c = chart("s1-literacy")
li = wdi("SE.ADT.LITR.ZS")
for s in c["data"]["series"]:
    compare_series(L, "s1-literacy", s, {r.year: r.value for r in li[li.iso3 == s["iso3"]].itertuples()}, 1, raw="wdi/SE.ADT.LITR.ZS")
sen_li = li[(li.iso3 == "SEN") & (li.year >= 2000)].sort_values("year")  # chart window 2000-2024 (raw also has 1988)
v = latest_within("SE.ADT.LITR.ZS", 2023, 5, ECON)
reg = regions().set_index("iso3")
hi = sum(1 for k in v if reg.loc[k, "income_code"] == "HIC")
rk = ranks(v)
L.add("s1-literacy note / 11 values 2002-2023, 51.8 (2011) to 43.5 (2013), 108 and 35 economies, 16 high-income, 101 of 108, 29 of 35",
      "11, 2002-2023, 51.8, 43.5, 108, 35, 16, 101/108, 29/35",
      f"{len(sen_li)}, {sen_li.year.min()}-{sen_li.year.max()}, {wdi_val('SE.ADT.LITR.ZS','SEN',2011):.2f}, {wdi_val('SE.ADT.LITR.ZS','SEN',2013):.2f}, {len(v)}, {rk['regional_n']}, {hi}, {rk['global']}/{rk['global_n']}, {rk['regional']}/{rk['regional_n']}",
      "wdi/SE.ADT.LITR.ZS", len(sen_li) == 11 and sen_li.year.min() == 2002 and sen_li.year.max() == 2023 and close(51.8, wdi_val("SE.ADT.LITR.ZS", "SEN", 2011), dec=1)
      and close(43.5, wdi_val("SE.ADT.LITR.ZS", "SEN", 2013), dec=1) and len(v) == 108 and rk["regional_n"] == 35 and hi == 16 and (rk["global"], rk["regional"]) == (101, 29))
L.add("s1-literacy takeaway / 50% vs 68%, gap 18 points (2023)", "50, 68, 18", f"{wdi_val('SE.ADT.LITR.ZS','SEN',2023):.2f}, {wdi_val('SE.ADT.LITR.ZS','SSF',2023):.2f}", "wdi/SE.ADT.LITR.ZS",
      close(50, wdi_val("SE.ADT.LITR.ZS", "SEN", 2023), dec=0) and close(68, wdi_val("SE.ADT.LITR.ZS", "SSF", 2023), dec=0) and close(18, wdi_val("SE.ADT.LITR.ZS", "SSF", 2023) - wdi_val("SE.ADT.LITR.ZS", "SEN", 2023), dec=0))
# enrollment chart
c = chart("s1-enrollment")
codes = {"Primary": ("SE.PRM.ENRR", 2024), "Secondary": ("SE.SEC.ENRR", 2023), "Tertiary": ("SE.TER.ENRR", 2021)}
bad, used = [], {}
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        lvl = x.split(" ")[0]
        code, yr0 = codes[lvl]
        if s["iso3"] in ("SEN", "SSF"):
            ref = wdi_val(code, s["iso3"], yr0); yu = yr0
        else:
            d = wdi(code); d = d[(d.iso3 == s["iso3"]) & (d.year <= yr0) & (d.year > yr0 - 5)].sort_values("year")
            ref = d.value.iloc[-1] if len(d) else None
            yu = int(d.year.iloc[-1]) if len(d) else None
        if yu != yr0:
            used[f"{s['iso3']} {lvl}"] = yu
        if (y is None) != (ref is None) or (y is not None and not close(y, ref, dec=1)):
            bad.append((s["iso3"], x, y, ref))
L.add("s1-enrollment / all bars (latest year in 5 up to the level's year)", "15 bars", bad or "all equal", "wdi/SE.PRM.ENRR, SE.SEC.ENRR, SE.TER.ENRR", not bad)
L.add("s1-enrollment note / exceptions GHA secondary 2022, MLI primary 2023, MLI tertiary none", "GHA sec 2022, MLI prim 2023, MLI tert none", used, "wdi", used == {"GHA Secondary": 2022, "MLI Primary": 2023, "MLI Tertiary": None})
# both SEN and SSF have data in the year compared, and it is the latest such year
lat = {}
for lvl, (code, yr0) in codes.items():
    d = wdi(code)
    ys = set(d[d.iso3 == "SEN"].year) & set(d[d.iso3 == "SSF"].year)
    lat[lvl] = max(ys)
L.add("s1-enrollment / year compared = latest year with both SEN and SSF", "2024, 2023, 2021", lat, "wdi", lat == {"Primary": 2024, "Secondary": 2023, "Tertiary": 2021})
miss = {}
for lvl, (code, yr0) in (("Primary", codes["Primary"]), ("Secondary", codes["Secondary"])):
    d = wdi(code)
    have = set(d[d.iso3 == "SEN"].year)
    miss[lvl] = [y for y in range(2000, yr0 + 1) if y not in have]  # up to the year compared
L.add("s1-enrollment note / SEN gaps: primary 2016-2018; secondary 2003, 2007, 2009, 2016-2018", "as stated", miss, "wdi", miss["Primary"] == [2016, 2017, 2018] and miss["Secondary"] == [2003, 2007, 2009, 2016, 2017, 2018],
      "checked from 2000 on")
L.dump()
