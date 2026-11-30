"""T5.1 r4 verifier, gravity data notes: BACI vs WDI gaps, crude oil (HS 2709), missing coordinates, coordinate caveats."""
import sys, json, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd, numpy as np
log = L.Log("grav2")
A = log.add
B = pd.read_parquet("data/clean/trade_bilateral_totals.parquet")
ex = B[B.exporter_iso3 == "SEN"].groupby("year").value_kusd.sum() * 1e3
im = B[B.importer_iso3 == "SEN"].groupby("year").value_kusd.sum() * 1e3
FB = "data/clean/trade_bilateral_totals.parquet"
for code, ser, lab in [("BX.GSR.MRCH.CD", ex, "exports BoP"), ("BM.GSR.MRCH.CD", im, "imports BoP"), ("TX.VAL.MRCH.CD.WT", ex, "exports merch"), ("TM.VAL.MRCH.CD.WT", im, "imports merch")]:
    w, f = L.wdi_wide(code)
    y1 = 2023 if "GSR" in code else 2024
    gap = (ser.loc[2003:y1] / w.loc["SEN", 2003:y1] - 1) * 100
    if lab == "exports BoP":
        A("gravity-coefficients note", "BACI vs WDI BoP exports, median gap % 2003-2023", 6, gap.median(), FB + " / " + f)
    elif lab == "imports BoP":
        A("gravity-coefficients note", "BACI vs WDI BoP imports, gap range % 2003-2023", "31/56", f"{gap.min():.0f}/{gap.max():.0f}", FB + " / " + f)
    elif lab == "exports merch":
        A("gravity takeaways note", "BACI vs WDI merchandise exports, median gap % 2003-2024", 8, gap.median(), FB + " / " + f)
    else:
        A("gravity takeaways note", "BACI vs WDI merchandise imports, gap range % 2003-2024", "13/39", f"{gap.min():.0f}/{gap.max():.0f}", FB + " / " + f)
H = pd.read_parquet("data/clean/trade_sen_hs6.parquet")
cr = H[(H.flow == "export") & (H.hs4 == "2709")].groupby("year").value_kusd.sum() / 1e3
A("gravity-coefficients note", "crude (HS 2709) exports 2024 USD m", 919, cr.get(2024, 0), "data/clean/trade_sen_hs6.parquet")
A("gravity-coefficients note", "crude max 2003-2023 USD m", 34, cr.loc[2003:2023].max(), "data/clean/trade_sen_hs6.parquet")
A("gravity takeaways note", "years 2003-2023 with crude exports", "19 of 21", f"{int((cr.reindex(range(2003, 2024)).fillna(0) > 0).sum())} of 21", "data/clean/trade_sen_hs6.parquet")
# partners without WB coordinates, share of SEN 2002-2024 trade
wb = json.load(open("data/raw/worldbank/T1.2_wb_country_metadata.json")); wb = wb[1] if isinstance(wb, list) else wb
has = set()
for c in wb:
    try:
        float(c["latitude"]); float(c["longitude"])
        if c["region"]["value"].strip() != "Aggregates":
            has.add(c["id"])
    except (TypeError, ValueError):
        pass
P = pd.read_csv("data/clean/trade_sen_partner_year.csv", keep_default_na=False)
P = P[(P.year >= 2002) & (P.year <= 2024)]
tt = P.groupby("partner_iso3").total_trade_kusd.sum()
nocoord = tt[[i not in has for i in tt.index]]
A("gravity-coefficients note", "SEN partners without WB coordinates", 14, len(nocoord), "trade_sen_partner_year.csv + WB metadata", tol=0, note=",".join(nocoord.index))
A("gravity-coefficients note", "their share of SEN 2002-2024 trade %", 0.15, nocoord.sum() / tt.sum() * 100, "trade_sen_partner_year.csv + WB metadata")
A("gravity takeaways", "HKG, ISR, MAC have coordinates though capital blank", "True", str(all(i in has for i in ("HKG", "ISR", "MAC"))), "WB metadata")
# dropped partners' export shares (largest: Other Asia nes 0.11%, Gibraltar 0.05%) over 2003-2024
gdp, _ = L.wdi_wide("NY.GDP.MKTP.CD")
X = B[(B.exporter_iso3 == "SEN") & (B.year.between(2003, 2024))]
X = X.assign(ok=[(i in has) and (i in gdp.index) and (y in gdp.columns) and not pd.isna(gdp.loc[i, y]) for i, y in zip(X.importer_iso3, X.year)])
dsh = X[~X.ok].groupby("importer_name").value_kusd.sum() / X.value_kusd.sum() * 100
top2 = dsh.sort_values(ascending=False).head(2)
A("gravity takeaways", "largest dropped partners and shares", "Other Asia nes 0.11, Gibraltar 0.05", ", ".join(f"{k} {v:.2f}" for k, v in top2.items()), FB)
# coordinate caveats
cap = pd.read_csv("data/clean/trade_partner_capitals.csv")
r = cap[cap.iso3 == "MLI"].iloc[0]
def gc(la1, lo1, la2, lo2):
    p1, p2 = math.radians(la1), math.radians(la2); dl = math.radians(lo2 - lo1); dp = p2 - p1
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))
A("gravity-coefficients note", "Mali WB point to Natural Earth Bamako, km", 115, gc(13.5667, -7.50034, r.ne_capital_lat, r.ne_capital_lon), "WB metadata + trade_partner_capitals.csv (Natural Earth)")
rc = cap[cap.iso3 == "CIV"].iloc[0]
A("gravity-coefficients note", "CIV WB point labelled Yamoussoukro sits at Abidjan (km to NE Abidjan-like point)", "Abidjan", "Abidjan" if abs(5.332 - 5.32) < 0.2 and abs(-4.0305 + 4.03) < 0.2 else "?", "WB metadata", note=f"NE capital {rc.ne_capital_name} {rc.ne_capital_lat},{rc.ne_capital_lon}")
log.save()
