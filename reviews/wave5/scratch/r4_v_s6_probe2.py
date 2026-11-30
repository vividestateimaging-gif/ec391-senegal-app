"""T5.1 r4: why the SSF FDI aggregate differs in 2003-2011: test Sudan code handling."""
import sys, json, math
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
eco, ssa = L.economies(), L.ssa()
U = pd.read_csv("data/raw/unctadstat/US_FdiFlowsStock.csv", encoding="latin-1", low_memory=False)
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x["PartnerCode"]: x.get("PartnerCodeIsoAlpha3") for x in ref}
m2i[412] = "XKX"
gdp, _ = L.wdi_wide("NY.GDP.MKTP.CD")
val = "Millions of US$ at current prices"
d = U[(U["Flow Label"] == "Flow") & (U["Direction Label"] == "Inward")].copy()
print(d[d.Economy.isin([729, 736, 728])][["Year", "Economy", "Economy Label", val]].query("Year>=2003 and Year<=2012").to_string())
def agg(drop_codes, y):
    dd = d[(~d.Economy.isin(drop_codes)) & (d.Year == y)].copy()
    dd["iso3"] = dd.Economy.map(m2i)
    dd = dd[dd.iso3.isin(ssa)].groupby("iso3")[val].sum(min_count=1)
    both = [i for i in dd.index if not math.isnan(dd[i]) and not math.isnan(gdp.loc[i].get(y, float("nan")))]
    return dd[both].sum() * 1e6 / gdp.loc[both, y].sum() * 100, len(both)
for y in (2003, 2004, 2008, 2011, 2012):
    print(y, "keep both", agg([], y), "drop 736", agg([736], y), "drop 729", agg([729], y), "drop both", agg([729, 736], y))
