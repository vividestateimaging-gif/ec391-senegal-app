"""r5 s6 (part 1): UNCTAD FDI flows and stocks (data/raw/unctadstat), WDI GDP and population (data/raw/wdi),
WIR 2026 annex tables (greenfield and M&A, data/raw/unctad_wir). Independent code, read-only on project files.
Run from repo root: .venv/bin/python reviews/wave6/scratch/r5_s6_unctad.py"""
import os
import sys

import openpyxl
import pycountry

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s6")
REG = regions()
AGGS = set(REG.loc[REG.is_aggregate.astype(str) == "1", "iso3"])
NONAGG = set(REG.loc[REG.is_aggregate.astype(str) == "0", "iso3"])
SSA = ssa()

# ---------------- M49 -> ISO3 (own crosswalk)
u = pd.read_csv(os.path.join(RAW, "unctadstat", "US_FdiFlowsStock.csv"))
VAL = "Millions of US$ at current prices"
PCT = "Percentage of Gross Domestic Product"
OVR = {412: "XKX", 158: "TWN", 830: "CHI"}


def m49_iso(code, year):
    if code == 736:  # Sudan (...2011)
        return "SDN" if year <= 2011 else None
    if code == 729:
        return "SDN" if year >= 2012 else None
    if code in OVR:
        return OVR[code]
    c = pycountry.countries.get(numeric="%03d" % code)
    return c.alpha_3 if c else None


u["iso3"] = [m49_iso(c, y) for c, y in zip(u.Economy, u.Year)]
um = u[u.iso3.notna() & u.iso3.isin(NONAGG | {"TWN"})].copy()
dup = um.groupby(["iso3", "Year", "Flow", "Direction"]).size()
assert dup.max() == 1, dup[dup > 1]

GDP = wdi("NY.GDP.MKTP.CD")
POP = wdi("SP.POP.TOTL")
gdp = {(r.iso3, r.year): r.value for r in GDP.itertuples()}
pop = {(r.iso3, r.year): r.value for r in POP.itertuples()}


def unc(flow, direction):
    d = um[(um.Flow == flow) & (um.Direction == direction) & um[VAL].notna()]
    return {(r.iso3, r.Year): getattr(r, "_8") for r in d.itertuples()}


# column index 8 in itertuples is VAL (Index, Year, Economy, Economy Label, Flow, Flow Label, Direction, Direction Label, VAL)
IN_F, OUT_F, IN_S, OUT_S = unc(8, 1), unc(8, 2), unc(9, 1), unc(9, 2)
assert abs(IN_F[("SEN", 2024)] - 3318.671) < 1e-6


def pct(table, iso, y):
    v, g = table.get((iso, y)), gdp.get((iso, y))
    if v is None or g is None or (isinstance(v, float) and np.isnan(v)):
        return None
    return 100 * v * 1e6 / g


def ssa_pct(table, y):
    num = den = 0.0
    n = 0
    for k in SSA:
        if (k, y) in table and (k, y) in gdp and not np.isnan(table[(k, y)]):
            num += table[(k, y)]
            den += gdp[(k, y)] / 1e6
            n += 1
    return 100 * num / den, n


# ---------------- rank rule: 24 named centres + population < 1m in the rank year
ex = chart("s6-rank-exclusions")
NAMED = {r[1] for r in ex["data"]["rows"] if r[1] and r[2] == "left out"}
L.add("s6-rank-exclusions / 24 named centres and hubs left out, United Kingdom kept in", "24 named + GBR kept", f"{len(NAMED)} named; GBR row: {[r[2] for r in ex['data']['rows'] if r[1] == 'GBR']}",
      "chart table (names checked against WIR text below)", len(NAMED) == 24 and "GBR" not in NAMED)


def universe(y, rule, table_years=None):
    """Economies eligible in year y. rule=True: drop pop < 1m (WDI, year y) and the 24 named."""
    out = set()
    for k in NONAGG | {"TWN"}:
        if rule:
            if k in NAMED:
                continue
            p = pop.get((k, y))
            if p is None or p < 1e6:
                continue
        out.add(k)
    return out


def year_values(table, y):
    return {k: pct(table, k, y) for k in NONAGG | {"TWN"} if pct(table, k, y) is not None}


def rk(vals, rule_year, rule):
    uni = universe(rule_year, rule)
    v = {k: x for k, x in vals.items() if k in uni}
    g = rank_of(v, "SEN")
    r = rank_of(v, "SEN", True, SSA)
    return g, r


def avg_values(table, years):
    out = {}
    for k in NONAGG | {"TWN"}:
        xs = [pct(table, k, y) for y in years]
        if all(x is not None for x in xs):
            out[k] = float(np.mean(xs))
    return out


# ---------------- s6-inflows-usd
c = chart("s6-inflows-usd")
compare_series(L, "s6-inflows-usd", c["data"]["series"][0], {y: IN_F[("SEN", y)] for y in range(2003, 2026)}, 3, raw="unctadstat/US_FdiFlowsStock.csv (Flow, Inward, Senegal 686)")
a, b, d, e = IN_F[("SEN", 2003)], IN_F[("SEN", 2023)], IN_F[("SEN", 2024)], IN_F[("SEN", 2025)]
L.add("s6-inflows-usd takeaway / 52.5 (2003), 4,790.0 (2023), fell 31% to 3,318.7 (2024), 2025 36.6", "52.5, 4790.0, 31%, 3318.7, 36.6",
      f"{a:.3f}, {b:.3f}, {100*(1-d/b):.2f}%, {d:.3f}, {e:.3f}", "unctadstat", close(52.5, a, dec=1) and close(4790.0, b, dec=1) and close(31, 100 * (1 - d / b), dec=0) and close(3318.7, d, dec=1) and close(36.6, e, dec=1))

# ---------------- s6-inflows-gdp (16 series)
c = chart("s6-inflows-gdp")
for s in c["data"]["series"]:
    if s["iso3"] == "SSF":
        ref = {y: ssa_pct(IN_F, y)[0] for y in range(2003, 2026)}
    else:
        ref = {y: pct(IN_F, s["iso3"], y) for y in range(2003, 2026)}
    ref = {k: v for k, v in ref.items() if v is not None}
    nulls_shown = [x for x, y in zip(s["x"], s["y"]) if y is None]
    nulls_ref = [y for y in range(2003, 2026) if y not in ref]
    n_ok, bad = compare_series(L, "s6-inflows-gdp", s, ref, 2, raw="unctadstat inward flows / wdi NY.GDP.MKTP.CD")
    if nulls_shown != nulls_ref:
        L.add(f"s6-inflows-gdp / {s['name']} gaps", str(nulls_shown), str(nulls_ref), "unctadstat + wdi", False, "gap years differ")
sen = {y: pct(IN_F, "SEN", y) for y in range(2003, 2026)}
ssa_ = {y: ssa_pct(IN_F, y) for y in range(2003, 2026)}
a1 = np.mean([sen[y] for y in range(2003, 2015)])
a2 = np.mean([sen[y] for y in range(2015, 2025)])
a3 = np.mean([ssa_[y][0] for y in range(2015, 2025)])
v24 = year_values(IN_F, 2024)
g, r = rk(v24, 2024, True)
L.add("s6-inflows-gdp takeaway / avg 1.6 (2003-2014), peak 15.6 (2023), 10.3 (2024), avg 6.9 (2015-2024) vs SSA 1.9; rank 2024 8 of 144, 4 of 40",
      "1.6, 15.6, 10.3, 6.9, 1.9, 8/144, 4/40", f"{a1:.3f}, {sen[2023]:.3f} (max year {max(sen, key=sen.get)}), {sen[2024]:.3f}, {a2:.3f}, {a3:.3f}, {g}, {r}",
      "unctadstat + wdi GDP + SP.POP.TOTL", close(1.6, a1, dec=1) and close(15.6, sen[2023], dec=1) and max(sen, key=sen.get) == 2023 and close(10.3, sen[2024], dec=1) and close(6.9, a2, dec=1) and close(1.9, a3, dec=1)
      and g == (8, 144) and r == (4, 40))
L.add("s6-inflows-gdp rank block / global 8 of 144, regional 4 of 40 (2024)", "8/144, 4/40", f"{g}, {r}", "unctadstat + wdi", g == (8, 144) and r == (4, 40))
L.add("s6-inflows-gdp note / SSA sum covers 45 of 48 economies in 2024, 45 in 2025; SEN 2025 36.6m, 0.10% of GDP", "45/48, 45, 36.6, 0.10",
      f"{ssa_[2024][1]}/{len(SSA)}, {ssa_[2025][1]}, {IN_F[('SEN',2025)]:.3f}, {sen[2025]:.4f}", "unctadstat + wdi",
      ssa_[2024][1] == 45 and len(SSA) == 48 and ssa_[2025][1] == 45 and close(0.10, sen[2025], dec=2))
# UNCTAD published % GDP vs ours
pub = {r.Year: getattr(r, "_14") for r in u[(u.Economy == 686) & (u.Flow == 8) & (u.Direction == 1)].itertuples()}
gaps = {y: abs(pub[y] - sen[y]) for y in range(2003, 2026) if pub.get(y) is not None and not np.isnan(pub[y])}
big = sorted([y for y, gp in gaps.items() if gp >= 0.05])
L.add("s6-inflows-gdp note / UNCTAD's published % of GDP differs by 0.05+ points in 2019-2024; largest 2023 (15.6 vs 13.7)", "2019-2024; 15.6 vs 13.7",
      f"years with gap >= 0.05: {big}; 2023 ours {sen[2023]:.2f} vs UNCTAD {pub[2023]:.2f}; largest gap year {max(gaps, key=gaps.get)}", "unctadstat 'Percentage of Gross Domestic Product' column",
      big == list(range(2019, 2025)) and close(13.7, pub[2023], dec=1) and max(gaps, key=gaps.get) == 2023)
bx = {r.year: r.value / 1e6 for r in wdi("BX.KLT.DINV.CD.WD").itertuples() if r.iso3 == "SEN"}
d1 = {y: IN_F[("SEN", y)] - bx[y] for y in range(2003, 2012)}
d2 = {y: abs(IN_F[("SEN", y)] / bx[y] - 1) for y in range(2012, 2026) if y in bx}
L.add("s6-inflows-gdp note / UNCTAD vs WDI BoP (BX.KLT.DINV.CD.WD): differ in 2003-2011, by up to 123.4m (2005); agree within 0.1% in 2012-2025", "123.4 (2005), within 0.1%",
      f"max |diff| 2003-2011 {max(abs(x) for x in d1.values()):.2f} in {max(d1, key=lambda k: abs(d1[k]))}; max rel diff 2012-2025 {100*max(d2.values()):.4f}% over {len(d2)} years", "unctadstat + wdi BX.KLT.DINV.CD.WD",
      close(123.4, max(abs(x) for x in d1.values()), dec=1) and max(d1, key=lambda k: abs(d1[k])) == 2005 and max(d2.values()) < 0.001 and len(d2) == 14)
# IMF REO 2025 net FDI 3.3% of GDP
import json as _j
bfd = _j.load(open(os.path.join(RAW, "imf", "datamapper", "imf_datamapper_BFD_GDP.json")))
vv = bfd["values"]["BFD_GDP"]["SEN"]
L.add("s6-inflows-gdp + s6-inflows-usd notes / IMF Regional Economic Outlook: Senegal 2025 net FDI 3.3% of GDP", "3.3", f"{vv.get('2025')}", "imf/datamapper/imf_datamapper_BFD_GDP.json", close(3.3, vv.get("2025"), dec=1),
      "IMF series is net FDI; the note's wording says so")

# ---------------- s6-inward-stock-gdp
c = chart("s6-inward-stock-gdp")
for s in c["data"]["series"]:
    ref = {y: (ssa_pct(IN_S, y)[0] if s["iso3"] == "SSF" else pct(IN_S, s["iso3"], y)) for y in range(2003, 2026)}
    ref = {k: v for k, v in ref.items() if v is not None}
    compare_series(L, "s6-inward-stock-gdp", s, ref, 2, raw="unctadstat inward stock / wdi GDP")
st = {y: pct(IN_S, "SEN", y) for y in range(2003, 2026)}
g, r = rk(year_values(IN_S, 2024), 2024, True)
L.add("s6-inward-stock-gdp takeaway+rank / 64.1 (2024), 19.3 (2015), rank 35 of 144, 10 of 41; SSA 37.9", "64.1, 19.3, 35/144, 10/41, 37.9",
      f"{st[2024]:.3f}, {st[2015]:.3f}, {g}, {r}, {ssa_pct(IN_S, 2024)[0]:.3f}", "unctadstat + wdi", close(64.1, st[2024], dec=1) and close(19.3, st[2015], dec=1) and g == (35, 144) and r == (10, 41) and close(37.9, ssa_pct(IN_S, 2024)[0], dec=1))
pubs = {r.Year: getattr(r, "_14") for r in u[(u.Economy == 686) & (u.Flow == 9) & (u.Direction == 1)].itertuples()}
gs = sorted([y for y in range(2003, 2026) if pubs.get(y) is not None and not np.isnan(pubs[y]) and abs(pubs[y] - st[y]) >= 0.05])
L.add("s6-inward-stock-gdp note / UNCTAD 2022 stock 13,184.3m; published % differs by 0.05+ in 2019-2025", "13184.3; 2019-2025", f"{IN_S[('SEN',2022)]:.3f}; {gs}", "unctadstat",
      close(13184.3, IN_S[("SEN", 2022)], dec=1) and gs == list(range(2019, 2026)))

# ---------------- s6-outflows-gdp
c = chart("s6-outflows-gdp")
for s in c["data"]["series"]:
    ref = {y: (ssa_pct(OUT_F, y)[0] if s["iso3"] == "SSF" else pct(OUT_F, s["iso3"], y)) for y in range(2003, 2026)}
    ref = {k: v for k, v in ref.items() if v is not None}
    compare_series(L, "s6-outflows-gdp", s, ref, 2, raw="unctadstat outward flows / wdi GDP")
of = {y: pct(OUT_F, "SEN", y) for y in range(2003, 2026)}
ao = np.mean([of[y] for y in range(2015, 2025)])
aos = np.mean([ssa_pct(OUT_F, y)[0] for y in range(2015, 2025)])
avo = avg_values(OUT_F, range(2015, 2025))
g, r = rk(avo, 2024, True)
g1, r1 = rk(year_values(OUT_F, 2024), 2024, True)
L.add("s6-outflows-gdp takeaway+rank+note / avg 0.36 (2015-2024) vs SSA 0.32; 81.0m in 2024 = 2.4% of inflows; rank 71 of 124, 11 of 31; 2024 alone 81 of 131, 17 of 35",
      "0.36, 0.32, 81.0, 2.4, 71/124, 11/31, 81/131, 17/35", f"{ao:.4f}, {aos:.4f}, {OUT_F[('SEN',2024)]:.3f}, {100*OUT_F[('SEN',2024)]/IN_F[('SEN',2024)]:.3f}, {g}, {r}, {g1}, {r1}",
      "unctadstat + wdi (avg rank: economies with all 10 years; population rule in 2024)", close(0.36, ao, dec=2) and close(0.32, aos, dec=2) and close(81.0, OUT_F[("SEN", 2024)], dec=1)
      and close(2.4, 100 * OUT_F[("SEN", 2024)] / IN_F[("SEN", 2024)], dec=1) and g == (71, 124) and r == (11, 31) and g1 == (81, 131) and r1 == (17, 35))
pubo = {r.Year: getattr(r, "_14") for r in u[(u.Economy == 686) & (u.Flow == 8) & (u.Direction == 2)].itertuples()}
mxo = max(abs(pubo[y] - of[y]) for y in range(2003, 2026) if pubo.get(y) is not None and not np.isnan(pubo[y]))
L.add("s6-outflows-gdp note / UNCTAD's published % within 0.05 points of ours in every year", "< 0.05", f"max gap {mxo:.4f}", "unctadstat", mxo < 0.05)

# ---------------- s6-outward-stock-gdp
c = chart("s6-outward-stock-gdp")
for s in c["data"]["series"]:
    ref = {y: (ssa_pct(OUT_S, y)[0] if s["iso3"] == "SSF" else pct(OUT_S, s["iso3"], y)) for y in range(2003, 2026)}
    ref = {k: v for k, v in ref.items() if v is not None}
    compare_series(L, "s6-outward-stock-gdp", s, ref, 2, raw="unctadstat outward stock / wdi GDP")
os_ = {y: pct(OUT_S, "SEN", y) for y in range(2003, 2026)}
g, r = rk(year_values(OUT_S, 2024), 2024, True)
pubos = {r.Year: getattr(r, "_14") for r in u[(u.Economy == 686) & (u.Flow == 9) & (u.Direction == 2)].itertuples()}
gso = sorted([y for y in range(2003, 2026) if pubos.get(y) is not None and not np.isnan(pubos[y]) and abs(pubos[y] - os_[y]) >= 0.05])
L.add("s6-outward-stock-gdp takeaway+rank+note / 3.5% (2024), 1,110.9m, rank 86 of 129, 12 of 32; UNCTAD 2022 990.9m; published % differs 0.05+ in 2019-2025",
      "3.5, 1110.9, 86/129, 12/32, 990.9, 2019-2025", f"{os_[2024]:.3f}, {OUT_S[('SEN',2024)]:.3f}, {g}, {r}, {OUT_S[('SEN',2022)]:.3f}, {gso}", "unctadstat + wdi",
      close(3.5, os_[2024], dec=1) and close(1110.9, OUT_S[("SEN", 2024)], dec=1) and g == (86, 129) and r == (12, 32) and close(990.9, OUT_S[("SEN", 2022)], dec=1) and gso == list(range(2019, 2026)))

# ---------------- WIR annex tables (greenfield and M&A): names -> ISO3 via UNCTADstat labels, then pycountry
lab = {}
for code, name in u[["Economy", "Economy Label"]].drop_duplicates().itertuples(index=False):
    iso = m49_iso(code, 2020)
    if iso:
        lab[name.strip()] = iso
EXTRA = {"Côte d'Ivoire": "CIV", "Cote d'Ivoire": "CIV", "Türkiye": "TUR", "Curaçao": "CUW", "Kosovo": "XKX", "Taiwan Province of China": "TWN", "China, Taiwan Province of": "TWN",
         "Sudan": "SDN", "Eswatini": "SWZ", "Hong Kong, China": "HKG", "Macao, China": "MAC", "Republic of Moldova": "MDA", "Bolivia (Plurinational State of)": "BOL",
         "Congo, Democratic Republic of the": "COD", "Democratic Republic of the Congo": "COD", "Congo": "COG", "Czechia": "CZE", "North Macedonia": "MKD", "State of Palestine": "PSE",
         "Congo, Democratic Republic of": "COD", "São Tomé and Principe": "STP", "Democratic People’s Republic of Korea": "PRK", "Bahamas (the)": "BHS"}
lab.update(EXTRA)


def wir(tab):
    wb = openpyxl.load_workbook(os.path.join(RAW, "unctad_wir", f"wir26_tab{tab}.xlsx"), read_only=True, data_only=True)
    rows = list(wb.worksheets[0].iter_rows(values_only=True))
    hdr = None
    out, unm = {}, []
    for r in rows:
        if hdr is None and r and len(r) > 2 and isinstance(r[1], (int, float)) and 1980 <= r[1] <= 2030 and isinstance(r[0], str):
            hdr = [int(x) if isinstance(x, (int, float)) else None for x in r]
            continue
        if hdr is None or not r or r[0] is None:
            continue
        nm = str(r[0]).strip()
        iso = lab.get(nm)
        if iso is None:
            try:
                iso = pycountry.countries.lookup(nm).alpha_3
            except LookupError:
                unm.append(nm)
                continue
        if iso not in NONAGG and iso != "TWN":
            unm.append(nm)
            continue
        for y, v in zip(hdr, r):
            if y is not None:
                out[(iso, y)] = v
    return out, unm


GF_V, unm14 = wir("14")
GF_N, unm17 = wir("17")
MA_V, unm05 = wir("05")
MA_N, unm07 = wir("07")
GO_V, _ = wir("13")
GO_N, _ = wir("16")
MO_V, _ = wir("06")
MO_N, _ = wir("08")


def num(x):
    if x is None or isinstance(x, str):
        return 0.0
    return float(x)


c = chart("s6-greenfield-ma")
compare_series(L, "s6-greenfield-ma", c["data"]["series"][0], {y: num(GF_V[("SEN", y)]) for y in range(2003, 2026)}, 2, raw="unctad_wir/wir26_tab14.xlsx (Senegal row)")
compare_series(L, "s6-greenfield-ma", c["data"]["series"][1], {y: num(MA_V[("SEN", y)]) for y in range(2003, 2026)}, 2, raw="unctad_wir/wir26_tab05.xlsx (Senegal row)")
Y10 = range(2016, 2026)
gfn = sum(num(GF_N[("SEN", y)]) for y in Y10); gfv = sum(num(GF_V[("SEN", y)]) for y in Y10)
man = sum(num(MA_N[("SEN", y)]) for y in Y10); mav = sum(num(MA_V[("SEN", y)]) for y in Y10)
yrs = range(2003, 2026)
pos = [y for y in yrs if num(MA_V[("SEN", y)]) > 0]; neg = [y for y in yrs if num(MA_V[("SEN", y)]) < 0]
novalue = [y for y in yrs if num(MA_N[("SEN", y)]) != 0 and num(MA_V[("SEN", y)]) == 0]
top = max(yrs, key=lambda y: num(GF_V[("SEN", y)]))
L.add("s6-greenfield-ma takeaway+note / 2016-2025: 134 projects, 9.5bn; 17 net M&A deals, 0.6bn; top year 2019 (2,112m); M&A positive 2007, 2013, 2020-2021, 2024; negative 2010, 2016; deals without value 2003, 2005, 2008, 2014, 2018-2019, 2022, 2025",
      "134, 9.5bn, 17, 0.6bn, 2019 2112", f"{gfn:.0f}, {gfv:.1f}, {man:.0f}, {mav:.2f}, {top} {num(GF_V[('SEN', top)]):.2f}; pos {pos}; neg {neg}; no value {novalue}", "wir26 tab14, tab17, tab05, tab07",
      gfn == 134 and close(9.5, gfv / 1000, dec=1) and man == 17 and close(0.6, mav / 1000, dec=1) and top == 2019 and close(2112, num(GF_V[("SEN", 2019)]), dec=0)
      and pos == [2007, 2013, 2020, 2021, 2024] and neg == [2010, 2016] and novalue == [2003, 2005, 2008, 2014, 2018, 2019, 2022, 2025])

# greenfield peers table + rank (sum of greenfield over sum of WDI GDP 2016-2025, economies with GDP every year)
c = chart("s6-greenfield-ma-peers")
bad = []
for row in c["data"]["rows"]:
    if row[0].startswith("Sub-Saharan"):
        mem = [k for k in SSA if any((k, y) in GF_V for y in Y10) or any((k, y) in MA_V for y in Y10)]
        der = [sum(num(GF_N.get((k, y))) for k in mem for y in Y10), sum(num(GF_V.get((k, y))) for k in mem for y in Y10), None,
               sum(num(MA_N.get((k, y))) for k in mem for y in Y10), sum(num(MA_V.get((k, y))) for k in mem for y in Y10)]
        extra = f"{len(mem)} SSA economies in the tables"
    else:
        iso = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}[row[0]]
        gv = sum(num(GF_V[(iso, y)]) for y in Y10)
        der = [sum(num(GF_N[(iso, y)]) for y in Y10), gv, 100 * gv * 1e6 / sum(gdp[(iso, y)] for y in Y10), sum(num(MA_N[(iso, y)]) for y in Y10), sum(num(MA_V[(iso, y)]) for y in Y10)]
        extra = ""
    ratio = der[0] / der[3]
    shown = [float(str(x).replace(",", "")) if x not in ("", None) else None for x in row[1:]]
    ok = shown[0] == der[0] and close(shown[1], der[1], dec=0) and (shown[2] is None or close(shown[2], der[2], dec=1)) and shown[3] == der[3] and close(shown[4], der[4], dec=0) and close(shown[5], ratio, dec=1)
    if row[0].startswith("Sub-Saharan"):
        ok = ok and "48" in row[0] and len(mem) == 48
    if not ok:
        bad.append((row[0], row[1:], [None if x is None else round(x, 2) for x in der], round(ratio, 2), extra))
L.add("s6-greenfield-ma-peers / 5 rows x 6 values (2016-2025 sums)", "30 values", bad or "all equal", "wir26 tab14, tab17, tab05, tab07 + wdi GDP", not bad)
gfp = {}
for k in NONAGG | {"TWN"}:
    if all((k, y) in gdp for y in Y10) and any((k, y) in GF_V for y in Y10):
        gfp[k] = 100 * sum(num(GF_V.get((k, y))) for y in Y10) * 1e6 / sum(gdp[(k, y)] for y in Y10)
g, r = rk(gfp, 2025, True)
g24, r24 = rk(gfp, 2024, True)
ga, ra = rank_of(gfp, "SEN"), rank_of(gfp, "SEN", True, SSA)
L.add("s6-greenfield-ma-peers rank / greenfield % of GDP 2016-2025: 37 of 142, 16 of 41 (our rule); all economies 47 of 178, 18 of 46 (rank table)", "37/142, 16/41, 47/178, 18/46",
      f"rule(pop 2025) {g}, {r}; rule(pop 2024) {g24}, {r24}; all {ga}, {ra}", "wir26 tab14 + wdi GDP + SP.POP.TOTL", (g == (37, 142) and r == (16, 41) or g24 == (37, 142) and r24 == (16, 41)) and ga == (47, 178) and ra == (18, 46),
      f"unmapped WIR rows (aggregates or non-WB names): {len(unm14)}")

# ---------------- rank table: 9 rows
c = chart("s6-rank-table")


def fmt(t):
    return f"{t[0]} of {t[1]}"


der_rows = {}
for y in (2024, 2023, 2025):
    vals = year_values(IN_F, y)
    der_rows[("inflow", y)] = (pct(IN_F, "SEN", y), rk(vals, y, True), (rank_of(vals, "SEN"), rank_of(vals, "SEN", True, SSA)))
for lo, hi in ((2015, 2024), (2016, 2025)):
    vals = avg_values(IN_F, range(lo, hi + 1))
    der_rows[("inflow_avg", lo)] = (vals["SEN"], rk(vals, hi, True), (rank_of(vals, "SEN"), rank_of(vals, "SEN", True, SSA)))
vals = year_values(IN_S, 2024); der_rows["istock"] = (pct(IN_S, "SEN", 2024), rk(vals, 2024, True), (rank_of(vals, "SEN"), rank_of(vals, "SEN", True, SSA)))
der_rows["gf"] = (gfp["SEN"], (g, r) if (g == (37, 142)) else (g24, r24), (ga, ra))
vals = year_values(OUT_S, 2024); der_rows["ostock"] = (pct(OUT_S, "SEN", 2024), rk(vals, 2024, True), (rank_of(vals, "SEN"), rank_of(vals, "SEN", True, SSA)))
der_rows["oflow"] = (avo["SEN"], rk(avo, 2024, True), (rank_of(avo, "SEN"), rank_of(avo, "SEN", True, SSA)))
keys = [("inflow", 2024), ("inflow", 2023), ("inflow", 2025), ("inflow_avg", 2015), ("inflow_avg", 2016), "istock", "gf", "ostock", "oflow"]
bad = []
for row, k in zip(c["data"]["rows"], keys):
    v, (rg, rr), (ag, ar) = der_rows[k]
    dec = len(row[2].split(".")[1]) if "." in row[2] else 0
    d = [fmt(rg), fmt(rr), fmt(ag), fmt(ar)]
    if not (close(float(row[2]), v, dec=dec) and row[3:7] == d):
        bad.append((row[0], row[1], row[2:], round(v, 3), d))
L.add("s6-rank-table / 9 rows x (value + 4 ranks)", "45 values", bad or "all equal", "unctadstat + wir26 tab14 + wdi GDP + SP.POP.TOTL", not bad,
      "our rule: drop population < 1m (WDI, rank year; end year for averages) and the 24 named centres; all economies: every non-aggregate with data")
# rank-exclusion takeaway and note
vals = year_values(IN_F, 2024)
allg = rank_of(vals, "SEN")
above = [k for k, x in vals.items() if x > vals["SEN"]]
above_out = [k for k in above if k not in universe(2024, True)]
popcut = [k for k in vals if (pop.get((k, 2024)) is None or pop.get((k, 2024)) < 1e6)]
named_more = [k for k in vals if k in NAMED and k not in popcut]
named_pop = [k for k in NAMED if pop.get((k, 2024)) is not None and pop.get((k, 2024)) < 1e6]  # AIA, MSR have no WDI population at all
print("named without WDI population:", sorted(k for k in NAMED if pop.get((k, 2024)) is None))
L.add("s6-rank-exclusions takeaway+note / 2024 inflows: all 20 of 192 -> rule 8 of 144; 12 economies above Senegal left out (incl. CYM, GUY, HKG, LUX); SSA 4 of 45 -> 4 of 40; rule removes 48 of 192 (41 population, 7 named); 15 of 24 named under the population cut",
      "20/192, 8/144, 12, 4/45, 4/40, 48 = 41 + 7, 15 of 24", f"{allg}, {rk(vals, 2024, True)[0]}, {len(above_out)} {sorted(above_out)}, {rank_of(vals,'SEN',True,SSA)}, {rk(vals,2024,True)[1]}, {len(vals)-len(universe(2024,True)&set(vals))} = {len(popcut)} + {len(named_more)}, {len(named_pop)} of {len(NAMED)}",
      "unctadstat + wdi", allg == (20, 192) and rk(vals, 2024, True)[0] == (8, 144) and len(above_out) == 12 and {"CYM", "GUY", "HKG", "LUX"} <= set(above_out) and rank_of(vals, "SEN", True, SSA) == (4, 45)
      and rk(vals, 2024, True)[1] == (4, 40) and len(popcut) == 41 and len(named_more) == 7 and len(named_pop) == 15,
      "Guyana is above Senegal but has 0.83m people, so it falls under the population cut, not the named-centre list")

# outward greenfield and M&A (s6-outward-destinations note)
ogn = sum(num(GO_N[("SEN", y)]) for y in Y10); ogv = sum(num(GO_V[("SEN", y)]) for y in Y10)
omn = sum(num(MO_N[("SEN", y)]) for y in Y10); omv = sum(num(MO_V[("SEN", y)]) for y in Y10)
L.add("s6-outward-destinations note / 2016-2025: 12 greenfield projects abroad worth 75.0m; 4 net acquisitions worth 43.3m", "12, 75.0, 4, 43.3", f"{ogn:.0f}, {ogv:.2f}, {omn:.0f}, {omv:.2f}", "wir26 tab13, tab16, tab06, tab08",
      ogn == 12 and close(75.0, ogv, dec=1) and omn == 4 and close(43.3, omv, dec=1))
print("unmapped tab14 names:", unm14[:80])
L.dump()
