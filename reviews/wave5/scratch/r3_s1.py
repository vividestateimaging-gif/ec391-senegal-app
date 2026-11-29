"""Section 1: independent re-derivation from data/raw (WDI bulk CSVs, WDI per-country JSON, UNDP HDR 2025 CSV)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *

R = Results("s1")
ECON = economies()
SSA = ssa()
rc = regions_clean()
ssa_clean = set(rc[(rc.region_code == "SSF") & (rc.is_aggregate == "0")].iso3)
R.add("lib", "SSA list: raw metadata vs data/clean/regions.csv (keep_default_na=False)", len(ssa_clean), len(SSA),
      "data/raw/wdi/country_metadata.json", "match" if ssa_clean == SSA and len(SSA) == 48 else "MISMATCH",
      f"economies={len(ECON)}; NAM in SSA: {'NAM' in SSA}")

POP = wdi("SP.POP.TOTL")
popw = POP.pivot(index="iso3", columns="year", values="value")
fp = "data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv"
srf = wb_api_json("data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json").set_index("year").value
lnd = wb_api_json("data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json").set_index("year").value
urb = wb_api_json("data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json").set_index("year").value
pop_sen_json = wb_api_json("data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json").set_index("year").value

W = "s1-facts-table / s1.md 1.1 / home.md"
R.num(W, "Area km2 2024", 196710, srf[2024], "data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json")
R.num(W, "Land km2 2024", 192530, lnd[2024], "data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json")
p25 = popw.loc["SEN", 2025]
R.num(W, "Population 2025 (millions)", 18.9, p25 / 1e6, fp)
R.num(W, "Population 2025 exact (note)", 18931966, p25, fp)
R.num(W, "Population 2025, per-country JSON equals bulk CSV", p25, pop_sen_json[2025], "data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json")
R.num(W, "Population 1960 (millions)", 3.3, popw.loc["SEN", 1960] / 1e6, fp)
R.num(W, "Population multiple 2025/1960", 5.7, p25 / popw.loc["SEN", 1960], fp)
vals = {k: v for k, v in popw[2025].dropna().items() if k in ECON}
r, n = rank_of(vals, "SEN")
R.rank(W, "Population rank world 2025 (1=largest)", 68, 217, r, n, fp)
r, n = rank_of(vals, "SEN", universe=SSA)
R.rank(W, "Population rank SSA 2025 (1=largest)", 22, 48, r, n, fp)
R.num(W, "Density people/km2 land 2024", 96, popw.loc["SEN", 2024] / lnd[2024], fp + " + AG.LND json")
R.num(W, "Urban % 2025", 55.8, urb[2025], "data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json")
R.num(W, "Urban % 1960", 22.6, urb[1960], "data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json")

# ------------------------------------------------ income timeline / growth decomposition / phases
G = wdi("NY.GDP.PCAP.KD")
gw = G.pivot(index="iso3", columns="year", values="value")
fg = "data/raw/wdi/NY.GDP.PCAP.KD/API_NY.GDP.PCAP.KD_DS2_en_csv_v2_4863.csv"
gsen = gw.loc["SEN"].dropna()
gjson = wb_api_json("data/raw/wdi/T1.6/SEN_NY.GDP.PCAP.KD.json").set_index("year").value
R.add("s1-income-timeline", "WDI bulk CSV vs per-country JSON, SEN real GDP pc (max abs gap)", 0,
      float((gsen - gjson.reindex(gsen.index)).abs().max()), fg, "match" if float((gsen - gjson.reindex(gsen.index)).abs().max()) < 1e-6 else "MISMATCH")
c = chart("s1-income-timeline")
R.ser("s1-income-timeline", "SEN real GDP per person 1960-2025", series(c, "SEN"), gsen.to_dict(), fg)
R.num("s1-income-timeline note / s1.md", "1960 level", 1151, gsen[1960], fg)
R.num("s1-income-timeline note / s1.md", "2025 level", 1582, gsen[2025], fg)
low_year = int(gsen.idxmin())
R.num("s1-income-timeline note / s1.md", "Low point year", 1994, low_year, fg)
R.num("s1-income-timeline note / s1.md", "Low point level", 935, gsen.min(), fg)
R.num("s1-income-timeline note / s1.md", "Low point % below 1960", 19, (1 - gsen.min() / gsen[1960]) * 100, fg)
R.num("s1-income-timeline / home.md / s1.md", "2025 % above 1960", 37, (gsen[2025] / gsen[1960] - 1) * 100, fg)
above = gsen[gsen.index > 1960] > gsen[1960]
first_above_after_1994 = int(above[above.index > 1994].idxmax())
R.num("s1-income-timeline", "First year back above 1960 level (after 1994)", 2010, first_above_after_1994, fg)
below_after = [int(y) for y in above.index if y >= 2010 and not above[y]]
R.add("s1-income-timeline", "Years back below 1960 after 2010", "2011, 2013", ", ".join(map(str, below_after)), fg,
      "match" if below_after == [2011, 2013] else "MISMATCH")
stay = min(y for y in above.index if all(above[z] for z in above.index if z >= y))
R.num("s1-income-timeline / home.md", "Stayed above 1960 since", 2014, stay, fg)
# event y values
ev = c.get("events", [])
for e in ev:
    R.num("s1-income-timeline events", f"event {e['id']} y ({e['x']})", e["y"], gsen[e["x"]], fg)
ncore = sum(1 for e in ev if e.get("priority") == "core")
R.add("s1-income-timeline subtitle / takeaways", "11 dated events (7 core, 4 optional)", "11 (7, 4)", f"{len(ev)} ({ncore}, {len(ev) - ncore})", "charts/s1-income-timeline.json events",
      "match" if (len(ev), ncore) == (11, 7) else "MISMATCH")
tl = pd.read_csv(os.path.join(ROOT, "data/clean/t16_timeline_events.csv"), keep_default_na=False)
kept = tl[tl.event_id != "E06"]
R.add("s1-timeline-events", "Events in t16_timeline_events.csv minus E06 (2024 election, cut per DECISIONS D9)", 11, len(kept), "data/clean/t16_timeline_events.csv", "match" if len(kept) == 11 else "MISMATCH", "12 rows in the clean file, E06 dropped by design")

# growth decomposition
c = chart("s1-growth-decomposition")
psen = popw.loc["SEN"]
realgdp = gsen * psen.reindex(gsen.index)
R.ser("s1-growth-decomposition", "Real GDP index 1960=100", series(c, "Real GDP"), (realgdp / realgdp[1960] * 100).to_dict(), fg + " x " + fp)
R.ser("s1-growth-decomposition", "Population index 1960=100", series(c, "Population"), (psen / psen[1960] * 100).to_dict(), fp)
R.ser("s1-growth-decomposition", "Real GDP per person index", series(c, "Real GDP per person"), (gsen / gsen[1960] * 100).to_dict(), fg)
yrs = 2025 - 1960
R.num("s1-growth-decomposition note", "GDP avg growth %/yr", 3.2, ((realgdp[2025] / realgdp[1960]) ** (1 / yrs) - 1) * 100, fg)
R.num("s1-growth-decomposition note", "Population avg growth %/yr", 2.7, ((psen[2025] / psen[1960]) ** (1 / yrs) - 1) * 100, fp)
R.num("s1-growth-decomposition note / s1.md", "Per person avg growth %/yr", 0.5, ((gsen[2025] / gsen[1960]) ** (1 / yrs) - 1) * 100, fg)
R.num("s1-growth-decomposition / s1.md", "Real GDP multiple", 7.8, realgdp[2025] / realgdp[1960], fg)
gr = wdi("NY.GDP.MKTP.KD.ZG").query("iso3=='SEN'").set_index("year").value
comp = float(np.prod(1 + gr[(gr.index >= 1961) & (gr.index <= 2025)] / 100))
R.num("s1-growth-decomposition note", "Compounded NY.GDP.MKTP.KD.ZG multiple 1960-2025", 7.79, comp, "data/raw/wdi/NY.GDP.MKTP.KD.ZG/...csv")
R.num("s1-growth-decomposition note", "Level multiple (pcap x pop)", 7.79, realgdp[2025] / realgdp[1960], fg)

# phases
c = chart("s1-phases-table")
phases = [(1960, 1979), (1979, 1993), (1993, 2013), (2013, 2023), (2023, 2025)]
for row, (a, b) in zip(c["data"]["rows"], phases):
    n = b - a
    g_gdp = ((realgdp[b] / realgdp[a]) ** (1 / n) - 1) * 100
    g_pop = ((psen[b] / psen[a]) ** (1 / n) - 1) * 100
    g_pc = ((gsen[b] / gsen[a]) ** (1 / n) - 1) * 100
    W2 = f"s1-phases-table {row[1]}"
    R.num(W2, "Real GDP growth %/yr", row[3], g_gdp, fg)
    R.num(W2, "Population growth %/yr", row[4], g_pop, fp)
    R.num(W2, "Per person growth %/yr", row[5], g_pc, fg)
    R.num(W2, "Per person level at end", row[6], gsen[b], fg, dec=0)
    R.num(W2, "Change over phase %", row[7], (gsen[b] / gsen[a] - 1) * 100, fg)

# timeline events table
c = chart("s1-timeline-events")
yr_of = {"1960": 1960, "18 Dec 1980": 1980, "12 Jan 1994": 1994, "1 Jan 1995": 1995, "1 Jan 1999": 1999, "Apr 2004": 2004,
         "2014": 2014, "2020": 2020, "11 Jun 2024": 2024, "12 Feb 2025": 2025, "2025": 2025}
for row in c["data"]["rows"]:
    y = yr_of[row[0]]
    R.num("s1-timeline-events", f"{row[0]} pcap", row[4], gsen[y], fg, dec=0)
    R.num("s1-timeline-events", f"{row[0]} vs 1960 %", row[5], (gsen[y] / gsen[1960] - 1) * 100, fg)
R.num("s1-timeline-events E11 / s1.md", "2020 real GDP growth %", 1.3, gr[2020], "WDI NY.GDP.MKTP.KD.ZG")
dt = wb_api_json("data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json").set_index("year").value
R.num("s1-timeline-events E04 / s1.md", "External debt % GNI 2005", 35, dt[2005], "data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json")
R.num("s1-timeline-events E04 / s1.md", "External debt % GNI 2006", 17, dt[2006], "data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json")
R.num("s1-timeline-events / s1.md", "Years between stay-above (2014) and first oil (2024)", 10, 2024 - stay, fg)

# income peers
c = chart("s1-income-peers")
for name, iso in series_list(c):
    R.ser("s1-income-peers", f"{name} real GDP pc", series(c, iso), gw.loc[iso].dropna().to_dict(), fg)
ssf = gw.loc["SSF"]
R.num("s1-income-peers / s1.md", "SEN/SSA 1960 %", 99, gsen[1960] / ssf[1960] * 100, fg)
R.num("s1-income-peers / s1.md", "SEN/SSA 2025 %", 98, gsen[2025] / ssf[2025] * 100, fg)
R.num("s1-income-peers / s1.md", "SSA gain 1960-2025 %", 39, (ssf[2025] / ssf[1960] - 1) * 100, fg)
R.num("s1-income-peers / s1.md", "CIV gain %", 67, (gw.loc["CIV", 2025] / gw.loc["CIV", 1960] - 1) * 100, fg)
R.num("s1-income-peers / s1.md", "GHA gain %", 105, (gw.loc["GHA", 2025] / gw.loc["GHA", 1960] - 1) * 100, fg)
R.num("s1-income-peers / s1.md", "MLI gain since 1967 %", 82, (gw.loc["MLI", 2025] / gw.loc["MLI", 1967] - 1) * 100, fg)
R.num("s1-income-peers", "Mali first year", 1967, int(gw.loc["MLI"].dropna().index.min()), fg)
others = [iso for _, iso in series_list(c) if iso not in ("SEN", "SSF")]
with1960 = [iso for iso in others if not np.isnan(gw.loc[iso, 1960])]
gained_more = [iso for iso in with1960 if gw.loc[iso, 2025] / gw.loc[iso, 1960] > gsen[2025] / gsen[1960]]
R.num("s1-income-peers / s1.md", "Other West African economies with 1960 data", 9, len(with1960), fg, note=",".join(with1960))
R.num("s1-income-peers / s1.md", "of which gained more than SEN", 6, len(gained_more), fg, note=",".join(gained_more))

# ------------------------------------------------ HDI (UNDP raw)
H = pd.read_csv(os.path.join(ROOT, "data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv"), encoding="latin-1", keep_default_na=False, na_values=[""])
fh = "data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv"
Hc = H[H.iso3.str.match(r"^[A-Z]{3}$")].set_index("iso3")
Hssa = H[H.iso3 == "ZZJ.SSA"].iloc[0]
c = chart("s1-hdi-trend")
for name, iso in series_list(c):
    shown = series(c, iso)
    if iso == "SSA":
        der = {y: Hssa.get(f"hdi_{y}") for y in range(1990, 2024)}
    else:
        der = {y: Hc.loc[iso].get(f"hdi_{y}") for y in range(1990, 2024)}
    der = {k: float(v) for k, v in der.items() if v is not None and not (isinstance(v, float) and np.isnan(v))}
    R.ser("s1-hdi-trend", f"{name} HDI", shown, der, fh)
hdi23 = Hc["hdi_2023"].dropna().to_dict()
r, n = rank_of(hdi23, "SEN")
R.rank("s1-hdi-trend rank / home / s1", "HDI rank world 2023", 169, 193, r, n, fh)
R.num("s1-hdi-trend", "UNDP published hdi_rank_2023 for SEN", 169, Hc.loc["SEN", "hdi_rank_2023"], fh)
# check our ranks vs UNDP published ranks for all
mism = 0
for iso, v in hdi23.items():
    rr, nn = rank_of(hdi23, iso)
    if int(Hc.loc[iso, "hdi_rank_2023"]) != rr:
        mism += 1
R.num("s1-hdi-trend note", "Rank mismatches vs UNDP published (min-method ties)", 0, mism, fh)
r, n = rank_of(hdi23, "SEN", universe=SSA)
R.rank("s1-hdi-trend rank / home / s1", "HDI rank SSA 2023", 27, 48, r, n, fh)
for y, (sr, sn) in {1990: (20, 31), 2000: (27, 40), 2010: (29, 47)}.items():
    vv = Hc[f"hdi_{y}"].dropna().to_dict()
    r, n = rank_of(vv, "SEN", universe=SSA)
    R.rank("s1.md 1.3 / takeaways", f"HDI SSA rank {y}", sr, sn, r, n, fh)
R.num("s1-hdi-trend / s1.md", "SEN HDI 2023", 0.530, Hc.loc["SEN", "hdi_2023"], fh)
R.num("s1-hdi-trend / s1.md", "SSA HDI 2023", 0.568, Hssa["hdi_2023"], fh)
R.num("s1.md", "SEN HDI 1990", 0.377, Hc.loc["SEN", "hdi_1990"], fh)
R.num("s1.md / note", "SEN change 1990-2023", 0.153, Hc.loc["SEN", "hdi_2023"] - Hc.loc["SEN", "hdi_1990"], fh)
R.num("s1.md / note", "SSA change 1990-2023", 0.163, Hssa["hdi_2023"] - Hssa["hdi_1990"], fh)
R.num("s1.md", "Gap 1990", 0.028, Hssa["hdi_1990"] - Hc.loc["SEN", "hdi_1990"], fh)
R.num("s1.md", "Gap 2023", 0.038, Hssa["hdi_2023"] - Hc.loc["SEN", "hdi_2023"], fh)

# human development table
c = chart("s1-human-development-table")
rows = {r[0]: r for r in c["data"]["rows"]}
W = "s1-human-development-table"
def undp_row(label, var, higher=True):
    rr = rows[label]
    v = Hc[f"{var}_2023"].dropna().to_dict()
    R.num(W, f"{label} SEN", rr[2], Hc.loc["SEN", f"{var}_2023"], fh)
    R.num(W, f"{label} SSA (UNDP agg)", rr[3], Hssa[f"{var}_2023"], fh)
    R.num(W, f"{label} gap", rr[4], Hc.loc["SEN", f"{var}_2023"] - Hssa[f"{var}_2023"], fh)
    r, n = rank_of(v, "SEN")
    gr_, gn_ = map(int, rr[5].split(" of "))
    R.rank(W, f"{label} world rank", gr_, gn_, r, n, fh)
    r, n = rank_of(v, "SEN", universe=SSA)
    sr_, sn_ = map(int, rr[6].split(" of "))
    R.rank(W, f"{label} SSA rank", sr_, sn_, r, n, fh)
undp_row("Human Development Index (0 to 1)", "hdi")
undp_row("Expected years of schooling", "eys")
undp_row("Mean years of schooling", "mys")
undp_row("GNI per person, 2021 PPP dollars", "gnipc")
le = Hc["le_2023"].dropna().to_dict()
R.num(W + " note / s1.md", "UNDP LE 2023 SEN", 68.7, Hc.loc["SEN", "le_2023"], fh)
r, n = rank_of(le, "SEN"); R.rank(W + " note / takeaways", "UNDP LE world rank", 138, 195, r, n, fh)
r, n = rank_of(le, "SEN", universe=SSA); R.rank(W + " note / takeaways", "UNDP LE SSA rank", 6, 48, r, n, fh)
gni = Hc["gnipc_2023"].dropna().to_dict()
for iso, shown in {"SEN": -12, "CIV": -21, "GHA": -8, "MLI": -10}.items():
    a, _ = rank_of(gni, iso)
    b, _ = rank_of(hdi23, iso)
    R.num(W + " note / s1.md", f"{iso} income rank minus HDI rank", shown, a - b, fh)
R.num("s1.md", "MYS SEN/SSA %", 48, Hc.loc["SEN", "mys_2023"] / Hssa["mys_2023"] * 100, fh)
R.num("s1.md", "EYS SEN/SSA %", 88, Hc.loc["SEN", "eys_2023"] / Hssa["eys_2023"] * 100, fh)
R.num("s1.md", "EYS SEN years", 9.1, Hc.loc["SEN", "eys_2023"], fh)
R.num("s1.md", "EYS SSA years", 10.3, Hssa["eys_2023"], fh)

def wdi_row(label, code, year, window=5):
    rr = rows[label]
    d = wdi(code)
    fpath = wdi_path(code).replace(ROOT + "/", "")
    sen = d[(d.iso3 == "SEN") & (d.year == year)].value
    ssf_ = d[(d.iso3 == "SSF") & (d.year == year)].value
    R.num(W, f"{label} SEN {year}", rr[2], float(sen.iloc[0]) if len(sen) else None, fpath)
    R.num(W, f"{label} SSA {year}", rr[3], float(ssf_.iloc[0]) if len(ssf_) else None, fpath)
    R.num(W, f"{label} gap", rr[4], float(sen.iloc[0]) - float(ssf_.iloc[0]), fpath)
    lw = latest_in_window(d, year, window, universe=ECON)
    v = {k: x[0] for k, x in lw.items()}
    r, n = rank_of(v, "SEN")
    gr_, gn_ = map(int, rr[5].split(" of "))
    R.rank(W, f"{label} world rank", gr_, gn_, r, n, fpath, note=f"latest value {year - window + 1}-{year}")
    r, n = rank_of(v, "SEN", universe=SSA)
    sr_, sn_ = map(int, rr[6].split(" of "))
    R.rank(W, f"{label} SSA rank", sr_, sn_, r, n, fpath)
    return d
LE = wdi_row("Life expectancy at birth, years", "SP.DYN.LE00.IN", 2024)
LIT = wdi_row("Adult literacy rate, % of people 15 and older", "SE.ADT.LITR.ZS", 2023)
PRI = wdi_row("Gross enrollment, primary school, %", "SE.PRM.ENRR", 2024)
SEC = wdi_row("Gross enrollment, secondary school, %", "SE.SEC.ENRR", 2023)
TER = wdi_row("Gross enrollment, tertiary education, %", "SE.TER.ENRR", 2021)

# life expectancy chart
c = chart("s1-life-expectancy")
lew = LE.pivot(index="iso3", columns="year", values="value")
fle = wdi_path("SP.DYN.LE00.IN").replace(ROOT + "/", "")
for name, iso in series_list(c):
    R.ser("s1-life-expectancy", f"{name} LE", series(c, iso), lew.loc[iso].dropna().to_dict(), fle)
R.num("s1-life-expectancy note / s1.md", "Gap 2000", 6.0, lew.loc["SEN", 2000] - lew.loc["SSF", 2000], fle)
R.num("s1-life-expectancy note / s1.md", "Gap 2024", 6.1, lew.loc["SEN", 2024] - lew.loc["SSF", 2024], fle)
lw = latest_in_window(LE, 2024, 5, universe=ECON)
r, n = rank_of({k: x[0] for k, x in lw.items()}, "SEN")
R.rank("s1-life-expectancy rank", "LE world rank", c["rank"]["global"], c["rank"]["global_n"], r, n, fle)
r, n = rank_of({k: x[0] for k, x in lw.items()}, "SEN", universe=SSA)
R.rank("s1-life-expectancy rank", "LE SSA rank", c["rank"]["regional"], c["rank"]["regional_n"], r, n, fle)

# literacy chart
c = chart("s1-literacy")
litw = LIT.pivot(index="iso3", columns="year", values="value")
flit = wdi_path("SE.ADT.LITR.ZS").replace(ROOT + "/", "")
for name, iso in series_list(c):
    der = {k: v for k, v in litw.loc[iso].dropna().to_dict().items() if 2000 <= k <= 2024}
    R.ser("s1-literacy", f"{name} literacy", series(c, iso), der, flit)
    R.num("s1-literacy", f"{name} number of points 2000-2024", len(series(c, iso)), len(der), flit)
R.num("s1-literacy / s1.md", "SEN 2011", 51.8, litw.loc["SEN", 2011], flit)
R.num("s1-literacy / s1.md", "SEN 2013", 43.5, litw.loc["SEN", 2013], flit)
R.num("s1.md", "CIV 2021 (~50%)", 50, litw.loc["CIV", 2021], flit)
R.num("s1.md", "GHA 2021 (76%)", 76, litw.loc["GHA", 2021], flit)
lw = latest_in_window(LIT, 2023, 5, universe=ECON)
m = meta().set_index("iso3")
hi = sum(1 for k in lw if m.loc[k, "income"] == "HIC")
R.num("s1-literacy note / s1.md", "High income among the 108", 16, hi, flit + " + country_metadata.json")
R.add("s1-literacy / s1.md", "Mali has no value 2019-2023", "none", str(lw.get("MLI")), flit, "match" if "MLI" not in lw else "MISMATCH")
R.num("s1.md", "Literacy gap points (68-50)", 18, rows["Adult literacy rate, % of people 15 and older"][3] - rows["Adult literacy rate, % of people 15 and older"][2], flit, tol=0.5)

# enrollment chart
c = chart("s1-enrollment")
lv = {"Primary (2024)": (PRI, 2024), "Secondary (2023)": (SEC, 2023), "Tertiary (2021)": (TER, 2021)}
for name, iso in series_list(c):
    shown = series(c, iso)
    der = {}
    for k, (d, y) in lv.items():
        if iso in ("SEN", "SSF"):
            x = d[(d.iso3 == iso) & (d.year == y)].value
            der[k] = float(x.iloc[0]) if len(x) else None
        else:
            lw = latest_in_window(d, y, 5)
            der[k] = lw[iso][0] if iso in lw else None
            if iso in lw and lw[iso][1] != y:
                R.add("s1-enrollment note", f"{iso} {k} year used", "note lists exception", lw[iso][1], "", "match" if (iso, k, lw[iso][1]) in [("GHA", "Secondary (2023)", 2022), ("MLI", "Primary (2024)", 2023)] else "MISMATCH")
    R.ser("s1-enrollment", f"{name} enrollment", shown, der, "WDI SE.PRM/SEC/TER.ENRR")
pw = PRI.pivot(index="iso3", columns="year", values="value")
sw = SEC.pivot(index="iso3", columns="year", values="value")
tw = TER.pivot(index="iso3", columns="year", values="value")
mp = [y for y in range(2003, 2025) if np.isnan(pw.loc["SEN"].get(y, np.nan))]
ms = [y for y in range(2003, 2024) if np.isnan(sw.loc["SEN"].get(y, np.nan))]
R.add("s1-enrollment note / s1.md", "SEN primary missing years 2003-2024", "2016 to 2018", ",".join(map(str, mp)), "SE.PRM.ENRR", "match" if mp == [2016, 2017, 2018] else "MISMATCH")
R.add("s1-enrollment note / s1.md", "SEN secondary missing years 2003-2023 (series ends 2023)", "2003, 2007, 2009, 2016 to 2018", ",".join(map(str, ms)), "SE.SEC.ENRR", "match" if ms == [2003, 2007, 2009, 2016, 2017, 2018] else "MISMATCH")
R.num("takeaways", "Primary 2015", 84.9, pw.loc["SEN", 2015], "SE.PRM.ENRR")
R.num("takeaways", "Primary 2019", 83.3, pw.loc["SEN", 2019], "SE.PRM.ENRR")
R.num("s1.md / takeaways", "Secondary 2015", 50.5, sw.loc["SEN", 2015], "SE.SEC.ENRR")
R.num("s1.md / takeaways", "Secondary 2019", 44.5, sw.loc["SEN", 2019], "SE.SEC.ENRR")
R.num("takeaways", "Tertiary SEN 2024", 15.3, tw.loc["SEN", 2024], "SE.TER.ENRR")
R.add("takeaways", "SSF tertiary last year", 2021, int(tw.loc["SSF"].dropna().index.max()), "SE.TER.ENRR", "match" if int(tw.loc["SSF"].dropna().index.max()) == 2021 else "MISMATCH")
R.save()
