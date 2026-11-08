"""T1.5: clean WDI tariff and trade-tax indicators (all economies, 1988-2025) into one long CSV.

Input:  data/raw/wdi_tariffs/<INDICATOR>.json  (api.worldbank.org/v2, source 2 = WDI)
        data/raw/wdi_tariffs/wdi_country_metadata.json
Output: data/clean/policy_tariffs_wdi.csv  (iso3, country, is_aggregate, region, income, indicator, indicator_name, year, value)

Usage: python3 -I scripts/t15_policy/clean_wdi_tariffs.py <repo_root>
"""
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RAW = ROOT / "data/raw/wdi_tariffs"
meta = json.load(open(RAW / "wdi_country_metadata.json"))[1]
info = {m["id"]: {"is_aggregate": m["region"]["id"] == "NA", "region": m["region"]["value"],
                  "income": m["incomeLevel"]["value"]} for m in meta}
rows = []
for f in sorted(RAW.glob("*.json")):
    if f.name == "wdi_country_metadata.json":
        continue
    d = json.load(open(f))
    for r in d[1] or []:
        if r["value"] is None:
            continue
        iso3 = r["countryiso3code"] or r["country"]["id"]
        i = info.get(iso3, {"is_aggregate": None, "region": None, "income": None})
        rows.append({"iso3": iso3, "country": r["country"]["value"], **i, "indicator": r["indicator"]["id"],
                     "indicator_name": r["indicator"]["value"], "year": int(r["date"]), "value": r["value"],
                     "source": "World Bank WDI (tariff data from WITS/TRAINS; fiscal data from IMF GFS)",
                     "source_url": f"https://api.worldbank.org/v2/country/all/indicator/{f.stem}?format=json",
                     "retrieved": "2026-11-07"})
out = pd.DataFrame(rows).sort_values(["indicator", "iso3", "year"])
out.to_csv(ROOT / "data/clean/policy_tariffs_wdi.csv", index=False)
print(len(out), "rows,", out.iso3.nunique(), "codes,", out[out.is_aggregate == False].iso3.nunique(), "economies")
s = out[(out.iso3 == "SEN") & (out.indicator.isin(["TM.TAX.MRCH.SM.AR.ZS", "TM.TAX.MRCH.WM.AR.ZS", "TM.TAX.MRCH.SM.FN.ZS", "GC.TAX.IMPT.ZS"]))]
print(s.pivot_table(index="year", columns="indicator", values="value").round(2).to_string())
