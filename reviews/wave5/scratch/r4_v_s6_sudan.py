"""T5.1 r4: effect of leaving former Sudan (UNCTAD 736) out of the SSA FDI/GDP aggregate, 2003-2011."""
import sys, json, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
eco, ssa = L.economies(), L.ssa()
U = pd.read_csv("data/raw/unctadstat/US_FdiFlowsStock.csv", encoding="latin-1", low_memory=False)
ref = json.load(open("data/raw/comtrade/t18_ref_partnerAreas.json"))["results"]
m2i = {x["PartnerCode"]: x.get("PartnerCodeIsoAlpha3") for x in ref}
m2i[412] = "XKX"
print("SDN in WB SSA:", "SDN" in ssa, "| labels:", U[U.Economy.isin([729, 736])][["Economy", "Economy Label"]].drop_duplicates().values.tolist())
gdp, _ = L.wdi_wide("NY.GDP.MKTP.CD")
c = L.chart("s6-inflows-gdp")
ssf = [s for s in c["data"]["series"] if s["iso3"] == "SSF"][0]
shown = dict(zip(ssf["x"], ssf["y"]))
for flag in (False, True):
    mm = dict(m2i); mm[736] = "SDN" if flag else None
    U["iso3"] = U.Economy.map(mm)
    d = U[(U["Flow Label"] == "Flow") & (U["Direction Label"] == "Inward") & U.iso3.isin(eco)]
    F = d.pivot_table(index="iso3", columns="Year", values="Millions of US$ at current prices", aggfunc="sum")
    out = {}
    for y in range(2003, 2013):
        both = [i for i in ssa if i in F.index and not math.isnan(F.loc[i].get(y, float("nan"))) and not math.isnan(gdp.loc[i].get(y, float("nan")))]
        out[y] = round(F.loc[both, y].sum() * 1e6 / gdp.loc[both, y].sum() * 100, 3)
    print("736->SDN" if flag else "736 unmapped", out)
    print("  SDN 2003-2012 USD m:", {y: (round(F.loc["SDN", y], 1) if "SDN" in F.index and y in F.columns and not math.isnan(F.loc["SDN", y]) else None) for y in range(2003, 2013)})
print("chart SSF 2003-2012:", {y: round(shown[y], 3) for y in range(2003, 2013)})
print("WDI SDN GDP 2003-2011 present:", {y: not math.isnan(gdp.loc["SDN"].get(y, float("nan"))) for y in range(2003, 2012)})
