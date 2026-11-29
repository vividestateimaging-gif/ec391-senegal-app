"""Headline numbers vs the original public sites (live APIs, checked 2026-11-29). Responses saved under
reviews/wave5/scratch/r3_live/. Compares live value, the value in the saved raw file, and the value shown on the site."""
import sys, os, json, time, datetime
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
import requests

R = Results("headline")
LIVE = os.path.join(ROOT, "reviews/wave5/scratch/r3_live"); os.makedirs(LIVE, exist_ok=True)
TODAY = datetime.date.today().isoformat()
def get(url, fn):
    try:
        r = requests.get(url, timeout=60, headers={"User-Agent": "ec391-checker"})
        open(os.path.join(LIVE, fn), "wb").write(r.content)
        return r.json()
    except Exception as e:
        return {"_error": str(e)}
def wb_live(code, year, iso="SEN"):
    j = get(f"https://api.worldbank.org/v2/country/{iso}/indicator/{code}?format=json&date={year}", f"wb_{iso}_{code}_{year}.json")
    try:
        return j[1][0]["value"], j[0].get("lastupdated")
    except Exception:
        return None, str(j)[:120]
def raw_wdi(code, year, iso="SEN"):
    try:
        d = wdi(code); q = d[(d.iso3 == iso) & (d.year == year)]
        return float(q.value.iloc[0]) if len(q) else None
    except Exception:
        return None
def add(item, shown, live, raw, scale, dec, src, note=""):
    lv = None if live is None else live / scale
    rv = None if raw is None else raw / scale
    ok_live = lv is not None and close(shown, lv, dec)
    ok_raw = rv is not None and close(shown, rv, dec)
    status = "match" if ok_live else ("MISMATCH" if lv is not None else "UNTRACEABLE")
    rev = "" if lv is None or rv is None else ("no revision since retrieval" if abs(lv - rv) < 1e-9 * max(1, abs(rv)) else f"REVISED since retrieval: raw {rv:.4f} -> live {lv:.4f}")
    R.add("headline (home page)", item, shown, None if lv is None else round(lv, 4), src, status, f"checked {TODAY}; {rev} {note}".strip())
for code, y, shown, scale, dec, lab in [("NY.GDP.MKTP.CD", 2025, 37.0, 1e9, 1, "GDP 2025, US$ bn"), ("NY.GDP.PCAP.CD", 2025, 1955, 1, 0, "GDP per capita 2025, US$"),
                                         ("NY.GDP.PCAP.PP.CD", 2025, 5463, 1, 0, "GDP per capita PPP 2025, intl $"), ("SP.POP.TOTL", 2025, 18.9, 1e6, 1, "Population 2025, million"),
                                         ("SI.POV.DDAY", 2021, 17.9, 1, 1, "Poverty $3.00 (2021 PPP) 2021, %"), ("SI.POV.GINI", 2021, 36.2, 1, 1, "Gini 2021"),
                                         ("NE.TRD.GNFS.ZS", 2025, 71.1, 1, 1, "Trade openness 2025, % of GDP"), ("NY.GDP.MKTP.KD.ZG", 2025, 6.7, 1, 1, "Real GDP growth 2025, %"),
                                         ("FP.CPI.TOTL.ZG", 2025, 1.5, 1, 1, "Inflation 2025 (WDI), %"), ("BX.KLT.DINV.CD.WD", 2025, 36.6, 1e6, 1, "FDI net inflows 2025 (prelim), US$ m"),
                                         ("NY.GDP.TOTL.RT.ZS", 2021, 4.4, 1, 1, "Natural resource rents 2021, % of GDP")]:
    v, upd = wb_live(code, y)
    add(lab, shown, v, raw_wdi(code, y), scale, dec, f"World Bank API v2 {code} (live, lastupdated {upd})")
    time.sleep(0.3)
v, upd = wb_live("NY.GDP.MKTP.CD", 2025, "SSF")
for ind, y, shown, dec, lab in [("GGXWDG_NGDP", 2025, 127.7, 1, "Government debt 2025, % of GDP (IMF WEO)"), ("PCPIPCH", 2025, 1.4, 1, "Inflation 2025 (IMF WEO), %"),
                                ("NGDP_RPCH", 2025, 6.7, 1, "Real GDP growth 2025 (IMF WEO), %"), ("BCA_NGDPD", 2025, -1.2, 1, "Current account 2025 (IMF WEO), % of GDP"),
                                ("NGDPXO_RPCH", 2025, 2.2, 1, "Non-oil growth 2025 (IMF Africa REO), %"), ("BFD_GDP", 2025, 3.3, 1, "Net FDI 2025 (IMF Africa REO), % of GDP"),
                                ("EREER", 2025, 101.1, 1, "REER 2025, 2010 = 100 (IMF Africa REO)")]:
    j = get(f"https://www.imf.org/external/datamapper/api/v1/{ind}/SEN", f"imf_{ind}_SEN.json")
    try:
        lv = float(j["values"][ind]["SEN"][str(y)])
    except Exception:
        lv = None
    rawj = json.load(open(os.path.join(ROOT, f"data/raw/imf/datamapper/imf_datamapper_{ind}.json")))
    rv = rawj["values"][ind]["SEN"].get(str(y))
    add(lab, shown, lv, rv, 1, dec, f"IMF DataMapper API {ind} (live)")
    time.sleep(0.3)
# PIP $2.15 (2017 PPP) for the archived line
j = get("https://api.worldbank.org/pip/v1/pip?country=SEN&year=2021&povline=2.15&ppp_version=2017&format=json", "pip_SEN_2021_215_ppp2017.json")
try:
    rows = j if isinstance(j, list) else j.get("data", [])
    hc = [r_ for r_ in rows if r_.get("reporting_level") in ("national", None)]
    lv = float(hc[0]["headcount"]) * 100
except Exception:
    lv = None
add("Poverty $2.15 (2017 PPP) 2021, % (PIP, original source of the archived WDI line)", 9.9, lv, None, 1, 1, "World Bank PIP API v1, ppp_version=2017 (live)", "the site uses the April 2025 WDI archive; PIP is the original")
R.save()
