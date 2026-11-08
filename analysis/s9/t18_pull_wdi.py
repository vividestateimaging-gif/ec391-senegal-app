"""T1.8 quick WDI checks for the two case study options.
Pulls a small set of WDI indicators for Senegal, peers and the euro area,
saves each raw API response untouched under data/raw/worldbank/ and writes
one tidy CSV in data/clean/. Writes manifest rows to data/manifest/T1.8.csv.
"""
import json, os, sys, time, csv, datetime
import requests

REPO = "/mnt/user-data/outputs/ec391-senegal-app"
RAW = os.path.join(REPO, "data/raw/worldbank")
CLEAN = os.path.join(REPO, "data/clean")
os.makedirs(RAW, exist_ok=True)
os.makedirs(CLEAN, exist_ok=True)
TODAY = datetime.date.today().isoformat()

COUNTRIES = ["SEN", "CIV", "GHA", "MLI", "MRT", "NGA", "SSF", "EMU", "FRA", "WLD"]
INDICATORS = {
    # Option A: oil and gas, Dutch disease, real exchange rate
    "TX.VAL.FUEL.ZS.UN": "Fuel exports (% of merchandise exports)",
    "TM.VAL.FUEL.ZS.UN": "Fuel imports (% of merchandise imports)",
    "NY.GDP.PETR.RT.ZS": "Oil rents (% of GDP)",
    "NY.GDP.NGAS.RT.ZS": "Natural gas rents (% of GDP)",
    "NY.GDP.TOTL.RT.ZS": "Total natural resources rents (% of GDP)",
    "FP.CPI.TOTL.ZG": "Inflation, consumer prices (annual %)",
    "FP.CPI.TOTL": "Consumer price index (2010 = 100)",
    "PX.REX.REER": "Real effective exchange rate index (2010 = 100)",
    "PA.NUS.FCRF": "Official exchange rate (LCU per US$, period average)",
    "NE.EXP.GNFS.ZS": "Exports of goods and services (% of GDP)",
    "NE.TRD.GNFS.ZS": "Trade (% of GDP)",
    "BN.CAB.XOKA.GD.ZS": "Current account balance (% of GDP)",
    "BX.KLT.DINV.WD.GD.ZS": "Foreign direct investment, net inflows (% of GDP)",
    "BX.KLT.DINV.CD.WD": "Foreign direct investment, net inflows (BoP, current US$)",
    "NY.GDP.MKTP.KD.ZG": "GDP growth (annual %)",
    "NY.GDP.MKTP.CD": "GDP (current US$)",
    "NV.IND.MANF.ZS": "Manufacturing, value added (% of GDP)",
    "NV.AGR.TOTL.ZS": "Agriculture, forestry, and fishing, value added (% of GDP)",
    "NV.SRV.TOTL.ZS": "Services, value added (% of GDP)",
    "TX.VAL.MRCH.CD.WT": "Merchandise exports (current US$)",
    "TX.VAL.MANF.ZS.UN": "Manufactures exports (% of merchandise exports)",
    "TX.VAL.FOOD.ZS.UN": "Food exports (% of merchandise exports)",
    "GC.REV.XGRT.GD.ZS": "Revenue, excluding grants (% of GDP)",
    "SL.AGR.EMPL.ZS": "Employment in agriculture (% of total employment)",
    # Option B: fisheries and food security
    "ER.FSH.PROD.MT": "Total fisheries production (metric tons)",
    "ER.FSH.CAPT.MT": "Capture fisheries production (metric tons)",
    "ER.FSH.AQUA.MT": "Aquaculture production (metric tons)",
    "SN.ITK.DEFC.ZS": "Prevalence of undernourishment (% of population)",
    "SN.ITK.MSFI.ZS": "Prevalence of moderate or severe food insecurity in the population (%)",
    "TM.VAL.FOOD.ZS.UN": "Food imports (% of merchandise imports)",
    "AG.PRD.FOOD.XD": "Food production index (2014-2016 = 100)",
}

rows = []
manifest = []
latest = {}
for code, name in INDICATORS.items():
    url = (f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}/indicator/{code}"
           f"?format=json&date=2000:2025&per_page=2000")
    for attempt in range(3):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            data = r.json()
            break
        except Exception as e:
            print("retry", code, e, file=sys.stderr)
            time.sleep(3)
    else:
        print("FAILED", code, file=sys.stderr)
        continue
    fn = f"wdi_{code}_2000-2025.json"
    with open(os.path.join(RAW, fn), "w") as f:
        json.dump(data, f)
    n = 0
    if len(data) > 1 and data[1]:
        for obs in data[1]:
            if obs["value"] is None:
                continue
            n += 1
            iso3 = obs["countryiso3code"]
            yr = int(obs["date"])
            rows.append([iso3, obs["country"]["value"], code, name, yr, obs["value"]])
            if iso3 == "SEN":
                latest[code] = max(latest.get(code, 0), yr)
    manifest.append([f"data/raw/worldbank/{fn}", "World Bank WDI API", url, TODAY, n,
                     f"T1.8 quick check. {name}. Countries {','.join(COUNTRIES)}"])
    print(code, "obs:", n, "latest SEN year:", latest.get(code))
    time.sleep(0.5)

out = os.path.join(CLEAN, "t18_wdi_casestudy_checks.csv")
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["iso3", "country", "indicator", "indicator_name", "year", "value"])
    w.writerows(sorted(rows))
print("wrote", out, len(rows), "rows")

mf = os.path.join(REPO, "data/manifest/T1.8.csv")
new = not os.path.exists(mf)
with open(mf, "a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["file", "source", "url", "retrieved", "rows", "notes"])
    w.writerows(manifest)
print("manifest rows appended:", len(manifest))
with open("/home/claude/scratch/T1.8/wdi_latest_sen.json", "w") as f:
    json.dump(latest, f, indent=1)
