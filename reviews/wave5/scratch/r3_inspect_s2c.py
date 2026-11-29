import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *

SSA = ssa()
M = meta()
AGG = set(M.loc[M.is_agg, "iso3"])
reg = regions_clean()
print("regions.csv columns:", list(reg.columns))
print(reg.head(3).to_string())

# LPI: which SSA codes appear in raw json with blank iso3?
j = json.load(open(os.path.join(ROOT, "data/raw/lpi/LP.LPI.OVRL.XQ_source66.json")))
print(type(j), len(j))
data = j[1] if isinstance(j, list) and len(j) == 2 and isinstance(j[1], list) else None
if data is None:
    data = []
    for p in j:
        if isinstance(p, list) and len(p) == 2 and isinstance(p[1], list):
            data += p[1]
blank = set()
for d in data:
    if d.get("value") is None:
        continue
    if not d.get("countryiso3code"):
        blank.add((d["country"]["id"], d["country"]["value"], d["date"]))
print("rows with blank iso3 and a value:", sorted(blank)[:40])
df = wb_api_json("data/raw/lpi/LP.LPI.OVRL.XQ_source66.json")
d18 = df[df.year == 2018]
print("2018 rows", len(d18), "SSA present", len(set(d18.iso3) & SSA))
print("SSA missing in 2018:", sorted(SSA - set(d18.iso3)))
print("non-economy codes in 2018:", sorted(set(d18.iso3) - economies()))

# CPI: historical sheet ranks
x = read_xlsx_any("data/raw/ti_cpi/CPI2025_Results.xlsx")
h = x["CPI Historical"]; hh = list(h.iloc[3]); h = h.iloc[4:].copy(); h.columns = hh
for y in (2012, 2013, 2014, 2015, 2016):
    d = h[(h.Year == float(y)) & h["CPI score"].notna()]
    vals = dict(zip(d.ISO3, d["CPI score"].astype(float)))
    r, n = rank_of(vals, "SEN")
    rs, ns = rank_of(vals, "SEN", universe=SSA)
    pub = d[d.ISO3 == "SEN"]["Rank"].iloc[0]
    print(y, "hist N", len(d), "rank", r, "of", n, "published", pub, "SSA", rs, "of", ns, "SSA avg", round(np.mean([v for k, v in vals.items() if k in SSA]), 3))
ts = x["CPI Timeseries 2012 - 2025"]
hdr = [str(v).replace("CPI Score", "CPI score") for v in ts.iloc[3]]; ts = ts.iloc[4:].copy(); ts.columns = hdr
for y in (2012, 2013, 2014):
    d = ts[ts[f"CPI score {y}"].notna()]
    hd = h[(h.Year == float(y)) & h["CPI score"].notna()]
    print(y, "in historical not timeseries:", sorted(set(hd.ISO3) - set(d.ISO3)))
