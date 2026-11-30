"""T5.1 r4: find UNCTAD economies not mapped to WB iso3, and which s6 chart series differ."""
import sys, json, math
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
eco, ssa = L.economies(), L.ssa()
U = pd.read_csv("data/raw/unctadstat/US_FdiFlowsStock.csv", encoding="latin-1", low_memory=False)
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x["PartnerCode"]: x.get("PartnerCodeIsoAlpha3") for x in ref}
labs = U[["Economy", "Economy Label"]].drop_duplicates()
labs["iso3"] = labs.Economy.map(m2i)
mapped = set(labs.iso3.dropna())
print("WB economies not mapped from UNCTAD:", sorted(eco - mapped))
cand = labs[labs.Economy < 1000]
print(cand[~cand.iso3.isin(eco)].to_string())
gdp, _ = L.wdi_wide("NY.GDP.MKTP.CD")
d = U[(U["Flow Label"] == "Flow") & (U["Direction Label"] == "Inward")]
d = d.assign(iso3=d.Economy.map(m2i))
inF = d[d.iso3.isin(eco)].pivot_table(index="iso3", columns="Year", values="Millions of US$ at current prices", aggfunc="first")
c = L.chart("s6-inflows-gdp")
for se in c["data"]["series"]:
    if se["iso3"] == "SSF":
        continue
    for x, y in zip(se["x"], se["y"]):
        if y is None:
            continue
        r = inF.loc[se["iso3"], x] * 1e6 / gdp.loc[se["iso3"], x] * 100
        if abs(y - r) > 0.0005:
            print("diff", se["name"], x, y, r)
