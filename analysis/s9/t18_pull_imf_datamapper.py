"""T1.8: pull IMF DataMapper series (WEO Oct 2026, AFR REO Oct 2026) for Senegal and peers.
Raw JSON saved untouched to data/raw/imf/datamapper/. Tidy CSV to data/clean/. Manifest rows appended."""
import json, os, csv, time, datetime, sys
import requests

REPO = "/mnt/user-data/outputs/ec391-senegal-app"
RAW = os.path.join(REPO, "data/raw/imf/datamapper")
os.makedirs(RAW, exist_ok=True)
TODAY = datetime.date.today().isoformat()
COUNTRIES = ["SEN", "CIV", "GHA", "MLI", "MRT", "NGA"]
IND = {
    "NGDP_RPCH": "Real GDP growth (WEO)",
    "NGDPXO_RPCH": "Real non-oil GDP growth (AFR REO)",
    "PCPIPCH": "Inflation, average consumer prices (WEO)",
    "PCPIEPCH": "Inflation, end of period (WEO)",
    "BCA_NGDPD": "Current account balance, % of GDP (WEO)",
    "GGXWDG_NGDP": "General government gross debt, % of GDP (WEO)",
    "GGXCNL_NGDP": "General government net lending/borrowing, % of GDP (WEO)",
    "NGDPD": "GDP current prices, bn USD (WEO)",
    "NGDPDPC": "GDP per capita current prices, USD (WEO)",
    "EREER": "Real effective exchange rate, 2010=100 (AFR REO)",
    "ENEER": "Nominal effective exchange rate, 2010=100 (AFR REO)",
    "TTT": "Terms of trade, 2010=100 (AFR REO)",
    "BX_GDP": "Exports of goods and services, % of GDP (AFR REO)",
    "BM_GDP": "Imports of goods and services, % of GDP (AFR REO)",
    "BT_GDP": "Trade balance, % of GDP (AFR REO)",
    "BCA_GDP": "External current account incl grants, % of GDP (AFR REO)",
    "BFD_GDP": "Net FDI, % of GDP (AFR REO)",
    "GGRXG_GDP": "Government revenue excl grants, % of GDP (AFR REO)",
    "BRASS_MI": "Reserves, months of imports (AFR REO)",
    "total_theil": "Export diversification index (IMF)",
    "SITC1_total": "Export quality index (IMF)",
}
meta = json.load(open("/home/claude/scratch/T1.8/imf_dm_indicators.json"))["indicators"]
rows, manifest = [], []
for code, label in IND.items():
    url = f"https://www.imf.org/external/datamapper/api/v1/{code}/{'/'.join(COUNTRIES)}"
    for attempt in range(3):
        try:
            r = requests.get(url, timeout=60); r.raise_for_status(); d = r.json(); break
        except Exception as e:
            print("retry", code, e, file=sys.stderr); time.sleep(3)
    else:
        print("FAILED", code); continue
    fn = f"imf_datamapper_{code}.json"
    json.dump(d, open(os.path.join(RAW, fn), "w"))
    vals = d.get("values", {}).get(code, {})
    n = 0
    for iso, series in vals.items():
        for yr, v in series.items():
            rows.append([iso, code, label, meta[code].get("source", ""), int(yr), v]); n += 1
    src = meta[code].get("source", "")
    manifest.append([f"data/raw/imf/datamapper/{fn}", f"IMF DataMapper ({src})", url, TODAY, n, f"T1.8 quick check. {label}. Countries {','.join(COUNTRIES)}. WEO values after the latest actual year are IMF projections."])
    sen = vals.get("SEN", {})
    yrs = sorted(int(y) for y in sen)
    print(f"{code:14s} SEN years {yrs[0] if yrs else None}-{yrs[-1] if yrs else None} n={len(yrs)}  src={src[:40]}")
    time.sleep(0.4)
out = os.path.join(REPO, "data/clean/t18_imf_datamapper_checks.csv")
with open(out, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["iso3", "indicator", "indicator_name", "imf_source", "year", "value"]); w.writerows(sorted(rows))
with open(os.path.join(REPO, "data/manifest/T1.8.csv"), "a", newline="") as f:
    csv.writer(f).writerows(manifest)
print("wrote", out, len(rows))
